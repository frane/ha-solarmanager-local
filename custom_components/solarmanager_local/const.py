"""Constants for Solar Manager (local)."""

from __future__ import annotations

from datetime import timedelta

DOMAIN = "solarmanager_local"
CONF_SSL = "ssl"
SCAN_INTERVAL = timedelta(seconds=10)  # the gateway updates its data point every 10 s
DEVICES_INTERVAL = timedelta(hours=1)

# Mode numbers per device type. Not in the local API documentation: these are the
# operating modes as the Solar Manager cloud API sets them, matching what the app shows.
MODES: dict[str, dict[int, str]] = {
    "carcharging": {
        0: "always", 1: "solar", 2: "solar_tariff", 3: "never", 4: "constant_current",
        5: "minimum_solar", 6: "target_energy", 7: "target_soc", 8: "aria",
    },
    "battery": {
        0: "standard", 1: "eco", 2: "peak_shaving", 3: "manual", 4: "tariff",
        5: "standard_active", 6: "ai",
    },
    "heatpump": {
        0: "none", 1: "on", 2: "off", 3: "solar", 4: "solar_tariff", 5: "no_control",
        6: "normal", 7: "oem", 8: "ai",
    },
    "waterheater": {
        1: "on", 2: "off", 3: "solar", 4: "solar_tariff", 5: "no_control", 6: "eco", 7: "ai",
    },
    "switch": {0: "none", 1: "on", 2: "off", 3: "solar", 4: "solar_tariff", 5: "no_control"},
    "smartplug": {1: "on", 2: "off", 3: "solar", 4: "solar_tariff", 5: "no_control"},
}
