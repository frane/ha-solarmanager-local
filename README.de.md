# Solar Manager (lokal) für Home Assistant

[English](README.md) | **Deutsch**

Dein **Solar-Manager**-Gateway in Home Assistant, lokal, ohne Cloud. Funktioniert auch mit Gateways, die unter anderem Namen verkauft werden, etwa **thermondo smart**.

[![Home Assistant öffnen und dieses Repository in HACS anzeigen.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=frane&repository=ha-solarmanager-local&category=integration)

## Was du bekommst

| | Entitäten |
|---|---|
| **Gateway** | Verbrauch, Produktion, Batterie lädt, Batterie entlädt, Ladezustand der Batterie, Firmware |
| **Jedes Gerät** des Gateways: Wärmepumpe, Wechselrichter, Batterie, Zähler, Wallbox, Haushaltsgeräte | Leistung, bezogene und abgegebene Energie (für das Energie-Dashboard), Ladezustand, Temperatur, soweit das Gerät sie meldet |
| | **Modus**, in dem das Gateway das Gerät betreibt, z. B. *Solar & Tarif* oder *Immer laden* bei der Wallbox |
| | **Verbunden:** ob das Gateway das Gerät erreicht |

Nur lesend: Über die lokale API lässt sich nichts steuern. Die Werte werden alle 10 Sekunden aktualisiert.

Getestet mit thermondo smart (Hardware SM1_3, Firmware 4.0.23).

Lieber über die Cloud, mit deinem solarmanager.ch-Login? Dafür gibt es [ha-solarmanager-ch](https://github.com/goir/ha-solarmanager-ch).

## Installation

1. In Home Assistant: **HACS** → **Solar Manager (local)** suchen → **Herunterladen**. Oder über den Button oben.
2. Home Assistant neu starten.

<details><summary>In HACS nicht gefunden?</summary>

Als benutzerdefiniertes Repository hinzufügen: **HACS** → ⋮ → **Benutzerdefinierte Repositories** → `https://github.com/frane/ha-solarmanager-local`, Typ **Integration**. Dann weiter mit Schritt 1.
</details>

<details><summary>Ohne HACS</summary>

`custom_components/solarmanager_local` in den Ordner `custom_components` deiner Home-Assistant-Konfiguration kopieren und neu starten.
</details>

## Einrichtung

**Am Gateway** (einmalig). Die lokale API ist ab Werk aus. Eingeschaltet wird sie in der **Web-Plattform**, nicht in der App.

1. Mit demselben Konto wie in der App anmelden:
   - thermondo smart: [smart.thermondo.de](https://smart.thermondo.de)
   - Solar Manager: [web.solar-manager.ch](https://web.solar-manager.ch)
2. **Zahnrad** (*Einstellungen*) → **Lokale API**: einschalten, mit **HTTP**, **HTTPS** oder beidem.
3. Empfohlen: einen **API-Schlüssel** anlegen. Ohne Schlüssel kann jeder in deinem Netz die Daten lesen.
4. Dem Gateway im Router eine feste IP-Adresse geben.

**In Home Assistant:** *Einstellungen → Geräte & Dienste → Integration hinzufügen →* **Solar Manager (local)**. IP-Adresse des Gateways eintragen, den API-Schlüssel, falls du einen angelegt hast, und **HTTPS** einschalten, wenn es am Gateway an ist. Das Zertifikat des Gateways ist selbst ausgestellt und wird nicht geprüft.

## Hilfe

- **Gateway nicht erreichbar:** Die lokale API ist aus, oder HTTP/HTTPS in Home Assistant passt nicht zum Gateway. Test von einem Rechner im selben Netz:

  ```sh
  curl -k -H "X-API-Key: DEIN_SCHLÜSSEL" https://<IP des Gateways>/v2/point
  ```

  Das liefert die aktuellen Werte als JSON.
- **API-Schlüssel abgelehnt:** den Schlüssel so verwenden, wie er in den Einstellungen der lokalen API steht.

thermondo beschreibt die lokale API in [diesem PDF](https://media.thermondo.de/media/documents/THEMS-Thermondo_smart_API.pdf) und bietet dafür keinen Support. Die Modus-Nummern sind für die lokale API nicht dokumentiert; sie sind so zugeordnet, wie die Cloud-API von Solar Manager sie festlegt. *Betriebszustand* und *Schaltzustand* erscheinen als Zahl.

## Lizenz

MIT

---

*Kein offizielles Projekt von Solar Manager oder thermondo. Solar Manager, thermondo und ihre Logos sind Marken ihrer jeweiligen Inhaber; das Logo dient nur dazu, die unterstützten Gateways zu kennzeichnen.*
