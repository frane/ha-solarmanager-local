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

### 1. Switch on the local API on the gateway

The local API is off by default. You switch it on in the **web platform**, not in the mobile app (the app has no such setting).

1. Open the web platform and log in with the same account as in the app.
   - thermondo smart: [smart.thermondo.de](https://smart.thermondo.de)
   - Solar Manager: [web.solar-manager.ch](https://web.solar-manager.ch)
2. Click the **gear icon** (*Settings*) → **Local API**.
3. Switch it on and choose **HTTP**, **HTTPS** or both.
4. Optional, recommended: create an **API key**. It is sent as `X-API-Key` header; without a key, anyone in your network can read the data.
5. Save.

You also need the gateway's **IP address** in your network, e.g. from your router's device list. Give it a fixed address there so it does not change.

Check that it works (replace IP and key):

```sh
curl -k -H "X-API-Key: YOUR_KEY" https://192.168.1.50/v2/point
```

This returns the current values as JSON. thermondo documents the local API in [this PDF](https://media.thermondo.de/media/documents/THEMS-Thermondo_smart_API.pdf); it offers no support for it.

### 2. Install the integration

1. Add this repository to HACS / the Marketplace as a custom repository (category *Integration*) and install *Solar Manager (local)*. Restart Home Assistant.
2. *Settings → Devices & services → Add integration → Solar Manager (local)*: IP address of the gateway, API key, HTTPS on or off.

The gateway's HTTPS certificate is self-signed, so it is not checked.

## Notes

- The local API documents the system values, `signal`, `power` and `soc`. The mode numbers are not documented for it; they are mapped as the Solar Manager cloud API defines them. *Operation state* and *Switch state* are shown as numbers.
- Values update every 10 seconds.

## License

MIT

---

*Not affiliated with Solar Manager or thermondo. Solar Manager, thermondo and their logos are trademarks of their respective owners; the logo is used only to identify the supported gateways.*
