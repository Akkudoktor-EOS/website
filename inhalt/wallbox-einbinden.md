% SPDX-License-Identifier: Apache-2.0
(wallbox-ha-page)=

# Wallbox einbinden

Such deine Wallbox in der Tabelle. Meist ist vorher nur eine Einstellung nötig.

| Wallbox | Das machst du vorher | Stand |
| --- | --- | --- |
| go-e | in der go-e-App die *lokale HTTP-API v2* einschalten | <span class="stand gut">erprobt</span> |
| NRGkick Gen2 | in der NRGkick-App die *lokale JSON-API* einschalten | <span class="stand gut">erprobt</span> |
| openWB | eigene Anleitung: [openWB einbinden](openwb-einbinden.md) | <span class="stand gut">erprobt</span> |
| Ladeziegel, ohne Wallbox | eigene Anleitung: [Ladeziegel einbinden](ladeziegel-einbinden.md) | <span class="stand gut">erprobt</span> |
| WARP Charger von Tinkerforge | eigene Anleitung: [WARP Charger einbinden](warp-einbinden.md) | <span class="stand halb">kurz getestet</span> |
| Shelly EV Charger, ab 1.4.0 | eigene Anleitung: [Shelly EV Charger einbinden](shelly-einbinden.md) | <span class="stand halb">kurz getestet</span> |
| Wallbox mit OCPP | noch keine Anleitung | <span class="stand offen">nur simuliert</span> |
| Andere Wallbox | in Home Assistant einbinden, siehe [unten](#wallbox-ha-other) | <span class="stand offen">nur simuliert</span> |

## In der Energiezentrale anlegen

In [Schritt 2](energiezentrale-einrichten.md) fragt die Einrichtung: *Woran lädt das Auto?* Wähl dort deine
Wallbox. Bei *go-e Charger* und *NRGkick Gen2 (direkt)* trägst du auch ihre Adresse ein, sie steht in deinem
Router.

Ist die Einrichtung schon fertig? Öffne in Home Assistant *Geräte & Dienste → EOS Energiezentrale* und klick
beim Auto auf das **Zahnrad**, dann auf **Wallbox**.

(wallbox-ha-other)=

## Andere Wallbox über Home Assistant

Wähl **Andere Wallbox (über Home Assistant)**. Damit EOS steuern kann, braucht es unter **Erweitert** drei
Angaben, alle drei oder keine:

- *Laden freigeben*: ein Schalter für Laden ein und aus
- *Ladestrom (A)*: ein Regler für den Strom
- *Phasen*: wie viele Phasen gerade laden. Ist das nur eine Anzeige, die nichts umschaltet, schalt
  *Phasenumschaltung nutzen* aus.

Lässt du alle drei leer, zeigt EOS die Wallbox nur an. Trägst du nur einen Teil ein, meldet die Einrichtung
einen Fehler. Manches lässt sich mit einem *Helfer* nachrüsten. Zwei Beispiele
sind die Anleitungen für [openWB](openwb-einbinden.md) und [Shelly EV Charger](shelly-einbinden.md).

## Klappt nicht?

- **EOS zeigt die Wallbox nur an:** Unter **Erweitert** sind *Laden freigeben*, *Ladestrom* und *Phasen*
  leer. Trag alle drei ein.
- **Die Energiezentrale nimmt die Phasen nicht an:** *Phasenumschaltung nutzen* ist noch an.
- **Die Wallbox startet und stoppt von selbst:** Eine zweite Steuerung läuft mit, zum Beispiel evcc, die App
  des Herstellers oder eine Automation. Nimm nur eine.
- **Der Strom springt kurz nach dem Start:** Das ist beim Testen vorgekommen und gab sich nach spätestens
  einer Minute.
