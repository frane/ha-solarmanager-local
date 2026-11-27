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

1. Lokale API einschalten: Web-Plattform deines Gateways → *Einstellungen* → *Lokale API*. HTTP und/oder HTTPS wählen, optional einen API-Schlüssel setzen. (thermondo smart: [smart.thermondo.de](https://smart.thermondo.de), nicht die App.)
2. Dieses Repository in HACS / im Marketplace als benutzerdefiniertes Repository hinzufügen (Kategorie *Integration*) und *Solar Manager (local)* installieren. Home Assistant neu starten.
3. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Solar Manager (local)*: IP-Adresse des Gateways, API-Schlüssel, HTTPS an oder aus.

Das HTTPS-Zertifikat des Gateways ist selbst ausgestellt und wird deshalb nicht geprüft.

## Hinweise

- Für die lokale API dokumentiert sind die Systemwerte, `signal`, `power` und `soc`. Die Modus-Nummern sind dafür nicht dokumentiert; sie sind so zugeordnet, wie die Cloud-API von Solar Manager sie festlegt. *Betriebszustand* und *Schaltzustand* erscheinen als Zahl.
- Die Werte werden alle 10 Sekunden aktualisiert.

## Lizenz

MIT
