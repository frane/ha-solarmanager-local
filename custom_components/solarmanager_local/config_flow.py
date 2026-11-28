"""Config flow: address of the gateway, API key, HTTP or HTTPS."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_API_KEY, CONF_HOST
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType

from .api import SolarManagerAuthError, SolarManagerError, SolarManagerLocal
from .const import CONF_SSL, DOMAIN

SCHEMA = vol.Schema({
    vol.Required(CONF_HOST): str,
    vol.Optional(CONF_API_KEY, default=""): TextSelector(
        TextSelectorConfig(type=TextSelectorType.PASSWORD)
    ),
    vol.Required(CONF_SSL, default=True): bool,
})


class SolarManagerLocalConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            await self.async_set_unique_id(host.lower())
            self._abort_if_unique_id_configured()
            api = SolarManagerLocal(async_get_clientsession(self.hass), host,
                                    user_input.get(CONF_API_KEY, "").strip() or None, user_input[CONF_SSL])
            try:
                devices = await api.devices()
                await api.point()
            except SolarManagerAuthError:
                errors["base"] = "invalid_auth"
            except SolarManagerError:
                errors["base"] = "cannot_connect"
            else:
                return self.async_create_entry(
                    title=f"Solar Manager ({len(devices)} devices)" if devices else "Solar Manager",
                    data={**user_input, CONF_HOST: host, CONF_API_KEY: user_input.get(CONF_API_KEY, "").strip()},
                )
        return self.async_show_form(step_id="user", data_schema=self.add_suggested_values_to_schema(SCHEMA, user_input), errors=errors)
