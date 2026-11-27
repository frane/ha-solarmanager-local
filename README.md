# Solar Manager (local) for Home Assistant

[Deutsch](README.de.md)

Reads a [Solar Manager](https://www.solarmanager.ch) gateway over its **local API**, without the cloud. Works with gateways sold under other names too, such as **thermondo smart**.

Prefer the cloud, with your solarmanager.ch login? Use [ha-solarmanager-ch](https://github.com/goir/ha-solarmanager-ch).

## What you get

- **System:** consumption, production, battery charging/discharging, battery state of charge, firmware
- **Per device** the gateway manages (heat pump, inverter, battery, meters, wallbox, appliances), as far as the gateway reports it:
  - power, energy imported/exported (for the energy dashboard), state of charge, temperature
  - the mode the gateway runs it in, e.g. the charging mode of the wallbox (*Solar & tariff*, *Always charge*, …)
  - **Connected:** whether the gateway reaches the device

Read only: the local API cannot control anything.

## Setup

1. Switch on the local API: web platform of your gateway → *Settings* → *Local API*. Choose HTTP and/or HTTPS, optionally set an API key. (thermondo smart: [smart.thermondo.de](https://smart.thermondo.de), not the app.)
2. Add this repository to HACS / the Marketplace as a custom repository (category *Integration*) and install *Solar Manager (local)*. Restart Home Assistant.
3. *Settings → Devices & services → Add integration → Solar Manager (local)*: IP address of the gateway, API key, HTTPS on or off.

The gateway's HTTPS certificate is self-signed, so it is not checked.

## Notes

- The local API documents the system values, `signal`, `power` and `soc`. The mode numbers are not documented for it; they are mapped as the Solar Manager cloud API defines them. *Operation state* and *Switch state* are shown as numbers.
- Values update every 10 seconds.

## License

MIT
