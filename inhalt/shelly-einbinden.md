% SPDX-License-Identifier: Apache-2.0
(wallbox-ha-shelly)=

# Shelly EV Charger einbinden

EOS steuert den Shelly EV Charger („Top AC Portable“) über Home Assistant. Dafür legst du einmal einen
*Helfer* an, der die Zahl der Phasen meldet.

<div class="steckbrief">

- **Am Ende** kann EOS das Laden starten, stoppen und den Strom einstellen.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** [Schritt 2](energiezentrale-einrichten.md), die Wallbox im Heimnetz und die Energiezentrale
  **ab 1.4.0**

</div>

## Geht es mit deinem Gerät?

| Am echten Gerät geprüft | Noch nicht geprüft |
| --- | --- |
| laden mit 6, 8 und 16 A, stoppen, neu starten (Firmware 2.2.0, mit einem Auto, das dreiphasig lädt) | Laden mit Solarüberschuss, Stoppen, während die Wallbox noch aufs Auto wartet |

**Nicht möglich:** Zwischen einer und drei Phasen umschalten kann EOS auf diesem Weg nicht.

**Noch nicht Klick für Klick durchgespielt:** Einzelne Schritte können bei dir etwas anders aussehen.

## 1. Am Gerät und in Home Assistant vorbereiten

Der Charger verrät Home Assistant nicht, mit wie vielen Phasen er lädt. EOS muss das wissen, sonst stimmt die
Leistung nicht. Deshalb legst du einen Helfer an, der immer „3“ meldet.

<div class="handlungen">

1. Bring die Firmware des Chargers auf den neuesten Stand, geprüft ist 2.2.0. Mit der älteren 2.0.0-beta1
   startete das Laden im Test nicht zuverlässig neu. Schalt dann in der Shelly-App
   beim Charger **Auto charge** aus, sonst lädt das Auto sofort nach dem Einstecken. Auch **Auto balance**
   und Zeitpläne müssen aus sein. Zur Kontrolle öffnest du im Browser
   `http://IP-ADRESSE/rpc/Service.GetConfig?id=0` mit der IP-Adresse des Chargers. Dort muss
   `"auto_charge": false` stehen.
2. Öffne in Home Assistant *Einstellungen → Geräte & Dienste*. Such bei den gefundenen Geräten nach
   `eve01-…` oder nach dem Namen, den der Charger bei dir hat, und klick dort auf **Hinzufügen**. Steht er
   nicht da? Dann **Integration
   hinzufügen**, **Shelly** wählen und die IP-Adresse des Chargers eintragen.
3. Öffne den Reiter *Helfer*, dann **Helfer erstellen**. Wähl *Template* und in der Liste **Sensor**.
4. Trag als Name `Wallbox Phasen` ein und bei **Zustand** nur die Zahl `3`. Die übrigen
   Felder bleiben leer.

</div>

## 2. In der Energiezentrale anlegen

Öffne *Geräte & Dienste → EOS Energiezentrale* und klick beim Auto auf das **Zahnrad**. Wähl unter
**Wallbox** den Eintrag **Andere Wallbox (über Home Assistant)** und trag ein:

| Feld | Shelly EV Charger |
| --- | --- |
| *Ladeleistung* | die Gesamtleistung, nicht die einer einzelnen Phase |
| *Status der Wallbox* | Zustand des Ladegeräts |
| *Laden freigeben*, unter **Erweitert** | Wird geladen (der Schalter) |
| *Ladestrom (A)*, unter **Erweitert** | Strombegrenzung |
| *Phasen*, unter **Erweitert** | dein Helfer `Wallbox Phasen` |
| *Phasenumschaltung nutzen*, unter **Erweitert** | aus |

## 3. Wenn EOS steuern soll

Weiter mit [Schritt 3, Abschnitt E-Auto](#tutorial-control-car).

## Läuft dein Gerät? Schreib es ins Forum

Am meisten fehlen Erfahrungen mit Solarüberschuss. Schreib ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), was klappt und was nicht.
Dazu gehören das Modell und die Software der Wallbox und die Version der Energiezentrale.
Lass Seriennummer, Adresse und Passwörter weg, auch auf Bildern.

## Klappt nicht?

- **EOS zeigt die Wallbox nur an:** Unter **Erweitert** sind *Laden freigeben*, *Ladestrom* und
  *Phasen* leer. Trag alle drei ein.
- **Die Energiezentrale nimmt die Phasen nicht an:** *Phasenumschaltung nutzen* ist noch an.
- **Die Wallbox startet und stoppt von selbst:** Eine zweite Steuerung läuft mit, zum Beispiel evcc, die App
  des Herstellers oder eine Automation. Nimm nur eine.
- **Der Strom springt kurz nach dem Start:** Das ist beim Testen vorgekommen und gab sich nach spätestens
  einer Minute.
