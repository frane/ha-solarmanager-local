"""Whether the gateway reaches each of its devices (the API's "signal")."""

from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import SolarManagerConfigEntry
from .entity import SolarManagerEntity


async def async_setup_entry(hass: HomeAssistant, entry: SolarManagerConfigEntry, add: AddEntitiesCallback) -> None:
    coordinator = entry.runtime_data
    add(Connected(coordinator, p["_id"]) for p in coordinator.data.point.get("devices", [])
        if p.get("_id") and "signal" in p)


class Connected(SolarManagerEntity, BinarySensorEntity):
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_translation_key = "connected"

    def __init__(self, coordinator, device_id: str) -> None:
        super().__init__(coordinator, "connected", device_id)

    @property
    def is_on(self) -> bool | None:
        signal = self.device_point.get("signal")
        return None if signal is None else signal == "connected"

    @property
    def extra_state_attributes(self) -> dict:
        return {"signal": self.device_point.get("signal")}
