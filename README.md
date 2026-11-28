# Solar Manager (local) for Home Assistant

**English** | [Deutsch](README.de.md)

Read your **Solar Manager** gateway in Home Assistant, locally, without the cloud. Also works with gateways sold under other names, such as **thermondo smart**.

[![Open your Home Assistant instance and open this repository in HACS.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=frane&repository=ha-solarmanager-local&category=integration)

## What you get

| | Entities |
|---|---|
| **Gateway** | Consumption, production, battery charging, battery discharging, battery state of charge, firmware |
| **Each device** of the gateway: heat pump, inverter, battery, meters, wallbox, appliances | Power, energy imported and exported (for the energy dashboard), state of charge, temperature, as far as the device reports them |
| | **Mode** the gateway runs the device in, e.g. *Solar & tariff* or *Always charge* for the wallbox |
| | **Connected:** whether the gateway reaches the device |

Read only: the local API cannot control anything. Values update every 10 seconds.

Tested with thermondo smart (hardware SM1_3, firmware 4.0.23).

Prefer the cloud, with your solarmanager.ch login? Use [ha-solarmanager-ch](https://github.com/goir/ha-solarmanager-ch).

## Installation

1. In Home Assistant: **HACS** → search **Solar Manager (local)** → **Download**. Or use the button above.
2. Restart Home Assistant.

<details><summary>Not found in HACS?</summary>

Add it as a custom repository: **HACS** → ⋮ → **Custom repositories** → `https://github.com/frane/ha-solarmanager-local`, type **Integration**. Then continue with step 1.
</details>

<details><summary>Without HACS</summary>

Copy `custom_components/solarmanager_local` into the `custom_components` folder of your Home Assistant configuration and restart.
</details>

## Setup

**On the gateway** (once). The local API is off by default. It is switched on in the **web platform**, not in the app.

1. Log in with the same account as in the app:
   - thermondo smart: [smart.thermondo.de](https://smart.thermondo.de)
   - Solar Manager: [web.solar-manager.ch](https://web.solar-manager.ch)
2. **Gear icon** (*Settings*) → **Local API**: on, with **HTTP**, **HTTPS** or both.
3. Recommended: create an **API key**. Without one, anyone in your network can read the data.
4. Give the gateway a fixed IP address in your router.

**In Home Assistant:** *Settings → Devices & services → Add integration →* **Solar Manager (local)**. Enter the IP address of the gateway, the API key if you set one, and turn **HTTPS** on if you switched it on at the gateway. The gateway's certificate is self-signed and is not checked.

## Help

- **Cannot reach the gateway:** the local API is off, or HTTP/HTTPS in Home Assistant does not match the gateway. Test from a computer in the same network:

  ```sh
  curl -k -H "X-API-Key: YOUR_KEY" https://<IP of the gateway>/v2/point
  ```

  This returns the current values as JSON.
- **API key refused:** use the key as shown in the local API settings.

thermondo describes the local API in [this PDF](https://media.thermondo.de/media/documents/THEMS-Thermondo_smart_API.pdf) and offers no support for it. The mode numbers are not documented for the local API; they are mapped as the Solar Manager cloud API defines them. *Operation state* and *Switch state* are shown as numbers.

## License

MIT

---

*Not affiliated with Solar Manager or thermondo. Solar Manager, thermondo and their logos are trademarks of their respective owners; the logo is used only to identify the supported gateways.*
