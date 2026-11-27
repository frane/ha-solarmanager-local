"""Sensors: power and energy of the system, and of each device the gateway manages."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import PERCENTAGE, EntityCategory, UnitOfEnergy, UnitOfPower, UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import MODES
from .coordinator import SolarManagerConfigEntry
from .entity import SolarManagerEntity


@dataclass(frozen=True, kw_only=True)
class SMSensorDescription(SensorEntityDescription):
    field: str
    value: Callable[[Any], Any] = lambda v: v


def _power(key: str, field: str) -> SMSensorDescription:
    return SMSensorDescription(key=key, translation_key=key, field=field, device_class=SensorDeviceClass.POWER,
                               native_unit_of_measurement=UnitOfPower.WATT, state_class=SensorStateClass.MEASUREMENT)


def _energy(key: str, field: str) -> SMSensorDescription:
    return SMSensorDescription(key=key, translation_key=key, field=field, device_class=SensorDeviceClass.ENERGY,
                               native_unit_of_measurement=UnitOfEnergy.WATT_HOUR,
                               suggested_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
                               state_class=SensorStateClass.TOTAL_INCREASING)


SOC = SMSensorDescription(key="soc", translation_key="soc", field="soc", device_class=SensorDeviceClass.BATTERY,
                          native_unit_of_measurement=PERCENTAGE, state_class=SensorStateClass.MEASUREMENT)

GATEWAY = (
    _power("consumption", "cW"),
    _power("production", "pW"),
    _power("battery_charging", "bcW"),
    _power("battery_discharging", "bdW"),
    SOC,
)

DEVICE = (
    _power("power", "power"),
    _energy("energy_import", "iWhTotal"),
    _energy("energy_export", "eWhTotal"),
    SOC,
    SMSensorDescription(key="temperature", translation_key="temperature", field="temperature",
                        device_class=SensorDeviceClass.TEMPERATURE, state_class=SensorStateClass.MEASUREMENT,
                        native_unit_of_measurement=UnitOfTemperature.CELSIUS),
    SMSensorDescription(key="operation_state", translation_key="operation_state", field="operationState",
                        entity_category=EntityCategory.DIAGNOSTIC),
    SMSensorDescription(key="switch_state", translation_key="switch_state", field="switchState",
                        entity_category=EntityCategory.DIAGNOSTIC),
)


def _usable(value: Any) -> bool:
    return value is not None and not (isinstance(value, (int, float)) and value < 0)


async def async_setup_entry(hass: HomeAssistant, entry: SolarManagerConfigEntry, add: AddEntitiesCallback) -> None:
    coordinator = entry.runtime_data
    data = coordinator.data
    entities: list[SensorEntity] = [
        SMSensor(coordinator, d) for d in GATEWAY if d.field in data.point
    ]
    entities.append(FirmwareSensor(coordinator))
    for point in data.point.get("devices", []):
        device_id = point.get("_id")
        if not device_id:
            continue
        for d in DEVICE:
            if d.field not in point:
                continue
            if d.state_class is SensorStateClass.TOTAL_INCREASING and not _usable(point[d.field]):
                continue  # the gateway reports -1 where it has no counter
            entities.append(SMSensor(coordinator, d, device_id))
        if "mode" in point:
            entities.append(ModeSensor(coordinator, device_id))
    add(entities)


class SMSensor(SolarManagerEntity, SensorEntity):
    entity_description: SMSensorDescription

    def __init__(self, coordinator, description: SMSensorDescription, device_id: str | None = None) -> None:
        super().__init__(coordinator, description.key, device_id)
        self.entity_description = description

    @property
    def native_value(self) -> Any:
        value = self.device_point.get(self.entity_description.field)
        if self.entity_description.state_class is SensorStateClass.TOTAL_INCREASING and not _usable(value):
            return None
        return self.entity_description.value(value)

    @property
    def available(self) -> bool:
        return super().available and (self.device_id is None or bool(self.device_point))


class ModeSensor(SolarManagerEntity, SensorEntity):
    """The operating mode the gateway runs the device in (e.g. the charging mode of a wallbox)."""

    _attr_device_class = SensorDeviceClass.ENUM

    def __init__(self, coordinator, device_id: str) -> None:
        super().__init__(coordinator, "mode", device_id)
        self._type = coordinator.data.devices.get(device_id, {}).get("type", "")
        self._modes = MODES.get(self._type, {})
        self._attr_translation_key = f"mode_{self._type}" if self._modes else "mode"
        if self._modes:
            self._attr_options = list(self._modes.values())

    @property
    def native_value(self) -> str | None:
        mode = self.device_point.get("mode")
        if mode is None:
            return None
        if self._modes:
            return self._modes.get(mode)
        return str(mode)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        return {"mode_number": self.device_point.get("mode")}


class FirmwareSensor(SolarManagerEntity, SensorEntity):
    _attr_translation_key = "firmware"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator, "firmware")

    @property
    def native_value(self) -> str | None:
        return self.coordinator.data.point.get("fw")
