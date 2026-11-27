"""Base entity: the gateway itself, or one of the devices it manages."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import SolarManagerCoordinator


class SolarManagerEntity(CoordinatorEntity[SolarManagerCoordinator]):
    _attr_has_entity_name = True

    def __init__(self, coordinator: SolarManagerCoordinator, key: str, device_id: str | None = None) -> None:
        super().__init__(coordinator)
        entry = coordinator.config_entry
        self.device_id = device_id
        self.key = key
        gateway = (DOMAIN, entry.entry_id)
        self._attr_unique_id = f"{entry.entry_id}_{device_id or 'gateway'}_{key}"
        if device_id is None:
            self._attr_device_info = DeviceInfo(
                identifiers={gateway}, name="Solar Manager", manufacturer="Solar Manager",
                sw_version=coordinator.data.point.get("fw"),
            )
        else:
            dev = coordinator.data.devices.get(device_id, {})
            self._attr_device_info = DeviceInfo(
                identifiers={(DOMAIN, device_id)}, name=dev.get("name") or device_id,
                model=dev.get("description") or dev.get("type"), via_device=gateway,
            )

    @property
    def device_point(self) -> dict:
        return (self.coordinator.data.device_point(self.device_id) if self.device_id else self.coordinator.data.point) or {}
