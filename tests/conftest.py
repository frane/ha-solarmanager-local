"""Fixtures: a Solar Manager gateway on localhost, answering with real data of a thermondo smart."""

from __future__ import annotations

import copy

from aiohttp import web
import pytest

from homeassistant.const import CONF_API_KEY, CONF_HOST

from custom_components.solarmanager_local.const import CONF_SSL, DOMAIN

KEY = "secret"

DEVICES = [
    {"description": "Wärmepumpe", "deviceId": "67481f793ad4c53e55b3eb5f", "name": "LG Therma R", "type": "heatpump"},
    {"description": "", "deviceId": "6a3d22c98a6e40a89dacac19", "name": "Sigenergy Inv", "type": "inverter"},
    {"description": "Hausanschluss", "deviceId": "67481f283f5ef225e7fd5913", "name": "Shelly Pro 3 EM", "type": "smartmeter"},
    {"description": "Wärmepumpe", "deviceId": "674848fa620184d1b1f0c0d4", "name": "Eastron SDM72D RTU EM", "type": "energymeasurement"},
    {"description": "", "deviceId": "6a3d2886c6f4748d77634107", "name": "Sigenergy Bat", "type": "battery"},
    {"description": "", "deviceId": "6a4a26263bcd50e660ad621d", "name": "Bosch HC Dryer", "type": "appliances"},
    {"description": "", "deviceId": "6a4a2668693c2d3c46e98e32", "name": "Bosch HC Dishwasher", "type": "appliances"},
    {"description": "", "deviceId": "6af4c3bb1ce6170daabd23bc", "name": "Elli v2", "type": "carcharging"},
]

POINT = {
    "bcW": 0, "bcWh": 0, "bdW": 3930, "bdWh": 11.5, "cPvWh": 0.83, "cW": 3978, "cWh": 12.69,
    "devices": [
        {"_id": "6a3d22c98a6e40a89dacac19", "eWh": 0, "eWhTotal": 2714007.9189019185, "iWh": 0.83, "iWhTotal": -1,
         "power": 0, "signal": "connected"},
        {"_id": "67481f283f5ef225e7fd5913", "eWh": 0, "eWhTotal": 2880396, "iWh": 0.35, "iWhTotal": 18420071,
         "power": 48, "signal": "connected"},
        {"_id": "67481f793ad4c53e55b3eb5f", "activeDevice": 1, "heatingAdjustment": 1, "iWh": 8.54,
         "iWhTotal": 13359013, "mode": 6, "operationState": 2, "power": 3075, "signal": "connected",
         "temperature": 40.1},
        {"_id": "674848fa620184d1b1f0c0d4", "activeDevice": 0, "signal": "connected"},
        {"_id": "6a3d2886c6f4748d77634107", "activeDevice": -1, "eWh": 11.5, "iWh": 0, "iWhTotal": 1527950, "mode": 5,
         "power": -3930, "signal": "connected", "soc": 60},
        {"_id": "6a4a26263bcd50e660ad621d", "activeDevice": 0, "signal": "connected"},
        {"_id": "6a4a2668693c2d3c46e98e32", "activeDevice": 0, "signal": "connected"},
        {"_id": "6af4c3bb1ce6170daabd23bc", "activeDevice": 0, "iWh": 0, "iWhTotal": 53162, "mode": 2, "power": 0,
         "signal": "connected", "switchState": 1},
    ],
    "eWh": 0, "fw": "4.0.23", "iWh": 0.3537652777777781, "iv": 10, "pW": 0, "pWh": 0.83, "scWh": 0.83, "soc": 60,
    "t": "2026-11-27T07:33:06.428Z", "v": 3,
}


class Gateway:
    def __init__(self) -> None:
        self.point = copy.deepcopy(POINT)
        self.devices = copy.deepcopy(DEVICES)

    def _auth(self, request: web.Request) -> None:
        if request.headers.get("X-API-Key") != KEY:
            raise web.HTTPUnauthorized()

    async def get_devices(self, request: web.Request) -> web.Response:
        self._auth(request)
        return web.json_response(self.devices)

    async def get_point(self, request: web.Request) -> web.Response:
        self._auth(request)
        return web.json_response(self.point)


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    yield


@pytest.fixture
async def gateway(socket_enabled):
    gw = Gateway()
    app = web.Application()
    app.router.add_get("/v2/devices", gw.get_devices)
    app.router.add_get("/v2/point", gw.get_point)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 0)
    await site.start()
    gw.host = f"127.0.0.1:{site._server.sockets[0].getsockname()[1]}"
    yield gw
    await runner.cleanup()


@pytest.fixture
async def setup_entry(hass, gateway):
    from pytest_homeassistant_custom_component.common import MockConfigEntry

    entry = MockConfigEntry(domain=DOMAIN, unique_id=gateway.host,
                            data={CONF_HOST: gateway.host, CONF_API_KEY: KEY, CONF_SSL: False})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry
