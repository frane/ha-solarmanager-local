"""Polls the gateway's data point; the device list now and then."""

from __future__ import annotations

from dataclasses import dataclass, field
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_API_KEY, CONF_HOST
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .api import SolarManagerError, SolarManagerLocal
from .const import CONF_SSL, DEVICES_INTERVAL, DOMAIN, SCAN_INTERVAL

_LOGGER = logging.getLogger(__name__)

type SolarManagerConfigEntry = ConfigEntry[SolarManagerCoordinator]


@dataclass
class Data:
    point: dict[str, Any]
    devices: dict[str, dict[str, Any]] = field(default_factory=dict)  # deviceId -> {name, type, description}

    def device_point(self, device_id: str) -> dict[str, Any] | None:
        return next((d for d in self.point.get("devices", []) if d.get("_id") == device_id), None)


class SolarManagerCoordinator(DataUpdateCoordinator[Data]):
    def __init__(self, hass: HomeAssistant, entry: SolarManagerConfigEntry) -> None:
        super().__init__(hass, _LOGGER, name=DOMAIN, update_interval=SCAN_INTERVAL, config_entry=entry)
        self.api = SolarManagerLocal(async_get_clientsession(hass), entry.data[CONF_HOST],
                                     entry.data.get(CONF_API_KEY) or None, entry.data.get(CONF_SSL, True))
        self._devices: dict[str, dict[str, Any]] = {}
        self._devices_at = None

    async def _async_update_data(self) -> Data:
        try:
            now = dt_util.utcnow()
            if self._devices_at is None or now - self._devices_at > DEVICES_INTERVAL:
                self._devices = {d["deviceId"]: d for d in await self.api.devices() if d.get("deviceId")}
                self._devices_at = now
            return Data(point=await self.api.point(), devices=self._devices)
        except SolarManagerError as err:
            raise UpdateFailed(str(err)) from err
