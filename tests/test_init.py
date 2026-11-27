"""Setup, config flow and entities against a gateway answering with real data."""

from __future__ import annotations

import pytest

from homeassistant import config_entries
from homeassistant.const import CONF_API_KEY, CONF_HOST
from homeassistant.data_entry_flow import FlowResultType

from custom_components.solarmanager_local.const import CONF_SSL, DOMAIN

from .conftest import KEY


def _state(hass, entity_id):
    st = hass.states.get(entity_id)
    assert st is not None, f"{entity_id} missing; have {sorted(hass.states.async_entity_ids())}"
    return st.state


async def _flow(hass, gateway, key):
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    return await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: gateway.host, CONF_API_KEY: key, CONF_SSL: False})


async def test_config_flow(hass, gateway):
    result = await _flow(hass, gateway, KEY)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Solar Manager (8 devices)"
    assert result["data"] == {CONF_HOST: gateway.host, CONF_API_KEY: KEY, CONF_SSL: False}


async def test_config_flow_wrong_key(hass, gateway):
    result = await _flow(hass, gateway, "wrong")
    assert result["type"] is FlowResultType.FORM and result["errors"] == {"base": "invalid_auth"}


async def test_config_flow_unreachable(hass, socket_enabled):
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "127.0.0.1:1", CONF_API_KEY: "", CONF_SSL: False})
    assert result["errors"] == {"base": "cannot_connect"}


async def test_entities(hass, setup_entry):
    assert float(_state(hass, "sensor.solar_manager_consumption")) == 3978
    assert float(_state(hass, "sensor.solar_manager_battery_discharging")) == 3930
    assert _state(hass, "sensor.solar_manager_firmware") == "4.0.23"
    # heat pump: connected, flow temperature, mode
    assert _state(hass, "binary_sensor.lg_therma_r_connected") == "on"
    assert float(_state(hass, "sensor.lg_therma_r_temperature")) == 40.1
    assert _state(hass, "sensor.lg_therma_r_mode") == "normal"
    # wallbox: charging mode, energy
    assert _state(hass, "sensor.elli_v2_mode") == "solar_tariff"
    assert float(_state(hass, "sensor.elli_v2_energy_imported")) == pytest.approx(53.162)
    # grid meter in kWh, battery
    assert float(_state(hass, "sensor.shelly_pro_3_em_energy_imported")) == pytest.approx(18420.071)
    assert float(_state(hass, "sensor.sigenergy_bat_state_of_charge")) == 60
    assert _state(hass, "sensor.sigenergy_bat_mode") == "standard_active"
    # no counter (-1): no sensor
    assert hass.states.get("sensor.sigenergy_inv_energy_imported") is None
    assert float(_state(hass, "sensor.sigenergy_inv_energy_exported")) == pytest.approx(2714.008, abs=1e-3)


async def test_heat_pump_losing_its_connection(hass, setup_entry, gateway):
    gateway.point["devices"][2]["signal"] = "notConnected"
    await setup_entry.runtime_data.async_refresh()
    await hass.async_block_till_done()
    assert _state(hass, "binary_sensor.lg_therma_r_connected") == "off"
