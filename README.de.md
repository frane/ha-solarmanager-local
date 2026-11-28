# Solar Manager (lokal) für Home Assistant

[English](README.md)

Liest ein [Solar-Manager](https://www.solarmanager.ch)-Gateway über seine **lokale API**, ohne Cloud. Funktioniert auch mit Gateways, die unter anderem Namen verkauft werden, etwa **thermondo smart**.

Lieber über die Cloud, mit deinem solarmanager.ch-Login? Dafür gibt es [ha-solarmanager-ch](https://github.com/goir/ha-solarmanager-ch).

## Was du bekommst

- **System:** Verbrauch, Produktion, Batterie lädt/entlädt, Ladezustand der Batterie, Firmware
- **Je Gerät**, das das Gateway verwaltet (Wärmepumpe, Wechselrichter, Batterie, Zähler, Wallbox, Haushaltsgeräte), soweit das Gateway es meldet:
  - Leistung, bezogene/abgegebene Energie (für das Energie-Dashboard), Ladezustand, Temperatur
  - der Modus, in dem das Gateway es betreibt, z. B. der Lademodus der Wallbox (*Solar & Tarif*, *Immer laden*, …)
  - **Verbunden:** ob das Gateway das Gerät erreicht

Nur lesend: Über die lokale API lässt sich nichts steuern.

## Einrichtung

### 1. Lokale API am Gateway einschalten

Die lokale API ist ab Werk aus. Eingeschaltet wird sie in der **Web-Plattform**, nicht in der App (dort gibt es die Einstellung nicht).

1. Web-Plattform öffnen und mit demselben Konto wie in der App anmelden.
   - thermondo smart: [smart.thermondo.de](https://smart.thermondo.de)
   - Solar Manager: [web.solar-manager.ch](https://web.solar-manager.ch)
2. Auf das **Zahnrad** (*Einstellungen*) → **Lokale API** klicken.
3. Einschalten und **HTTP**, **HTTPS** oder beides wählen.
4. Optional, empfohlen: einen **API-Schlüssel** anlegen. Er wird als Header `X-API-Key` mitgeschickt; ohne Schlüssel kann jeder in deinem Netz die Daten lesen.
5. Speichern.

Außerdem brauchst du die **IP-Adresse** des Gateways in deinem Netz, z. B. aus der Geräteliste deines Routers. Am besten dort eine feste Adresse vergeben, damit sie sich nicht ändert.

Prüfen, ob es klappt (IP und Schlüssel ersetzen):

```sh
curl -k -H "X-API-Key: DEIN_SCHLÜSSEL" https://192.168.1.50/v2/point
```

Das liefert die aktuellen Werte als JSON. thermondo beschreibt die lokale API in [diesem PDF](https://media.thermondo.de/media/documents/THEMS-Thermondo_smart_API.pdf); Support dafür gibt es nicht.

### 2. Integration installieren

1. Dieses Repository in HACS / im Marketplace als benutzerdefiniertes Repository hinzufügen (Kategorie *Integration*) und *Solar Manager (local)* installieren. Home Assistant neu starten.
2. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Solar Manager (local)*: IP-Adresse des Gateways, API-Schlüssel, HTTPS an oder aus.

Das HTTPS-Zertifikat des Gateways ist selbst ausgestellt und wird deshalb nicht geprüft.

## Hinweise

- Für die lokale API dokumentiert sind die Systemwerte, `signal`, `power` und `soc`. Die Modus-Nummern sind dafür nicht dokumentiert; sie sind so zugeordnet, wie die Cloud-API von Solar Manager sie festlegt. *Betriebszustand* und *Schaltzustand* erscheinen als Zahl.
- Die Werte werden alle 10 Sekunden aktualisiert.

## Lizenz

MIT

---

*Kein offizielles Projekt von Solar Manager oder thermondo. Solar Manager, thermondo und ihre Logos sind Marken ihrer jeweiligen Inhaber; das Logo dient nur dazu, die unterstützten Gateways zu kennzeichnen.*
