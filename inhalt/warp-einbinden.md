% SPDX-License-Identifier: Apache-2.0
(wallbox-ha-warp)=

# WARP Charger einbinden

EOS steuert den WARP Charger von Tinkerforge über Home Assistant. Beide sprechen dafür *MQTT*, einen gemeinsamen
Nachrichtendienst im Heimnetz. Ein paar Einträge fehlen Home Assistant, die ergänzt du einmal.

<div class="steckbrief">

- **Am Ende** kann EOS das Laden starten, stoppen, den Strom einstellen und zwischen einer und drei Phasen umschalten.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** [Schritt 2](energiezentrale-einrichten.md), die Wallbox im Heimnetz und in Home Assistant die
  Integration *MQTT* mit einem laufenden Broker, zum Beispiel Mosquitto

</div>

## Geht es mit deinem Gerät?

| Am echten Gerät geprüft | Noch nicht geprüft |
| --- | --- |
| WARP3 Charger Pro, Firmware 2.15.0: nach Plan laden und stoppen, dreiphasig mit 16 A. Von Hand auf eine Phase umschalten und so laden | WARP4 Charger, Laden mit Solarüberschuss, Umschalten der Phasen durch EOS, Ladestrom unter 16 A |

Für den WARP4 Charger beschreibt der Hersteller dieselbe Schnittstelle. Die Anleitung sollte deshalb auch dort passen.

**Noch nicht Klick für Klick durchgespielt:** Einzelne Schritte können bei dir etwas anders aussehen.

## 1. Am Gerät und in Home Assistant vorbereiten

### Den WARP Charger einstellen

Öffne die Seite deiner Wallbox im Browser. Klick auf jeder Seite, die du änderst, auf **Speichern**. Fragt sie nach
einem Neustart, bestätige ihn.

<div class="handlungen">

1. Öffne *Schnittstellen → MQTT*. Schalt **MQTT aktiviert** ein und **Nur Lesezugriff** aus. Trag die Adresse und
   die Zugangsdaten deines Brokers ein.
2. Notier dir von derselben Seite den **Topic-Präfix**, zum Beispiel `warp3/AbCd`. Du brauchst ihn gleich.
3. Wähl beim **Discovery-Modus** den Eintrag **Home Assistant/openHAB/Domoticz/FHEM**. Home Assistant findet die
   Wallbox dann von selbst.
4. Öffne *Wallbox → Einstellungen* und schalt **Manuelle Ladefreigabe** ein. Sonst lädt das Auto sofort nach dem
   Einstecken.
5. Öffne *Energiemanagement → PV-Überschussladen* und schalt **Überschussladen aktiviert** aus.
6. Öffne *Energiemanagement → Wallboxen* und stell **Fremdsteuerung** auf **Deaktiviert**. Sonst nimmt die Wallbox
   die Phasenumschaltung nicht an.

</div>

**Achtung:** Schritt 5 und 6 schalten das eigene Überschussladen und das Lastmanagement der Wallbox ab. Teilen sich bei
dir mehrere Wallboxen einen Anschluss, lass das Lastmanagement an und nutz diese Anleitung nicht.

### Die fehlenden Einträge ergänzen

<div class="handlungen">

1. Öffne in Home Assistant die Datei `configuration.yaml` und füg den Text unten ein. Steht `mqtt:` oder `template:`
   dort schon, ergänz nur die Zeilen darunter.
2. Ersetz überall `warp3/AbCd` durch deinen Topic-Präfix.
3. Ersetz `binary_sensor.warp3_abcd_online` durch den Namen bei dir. Du findest ihn unter
   *Geräte & Dienste → MQTT* beim Gerät deiner Wallbox: **Wallbox verfügbar** anklicken, dann das Zahnrad.
4. Prüf die Datei unter *Entwicklerwerkzeuge → YAML* mit **Konfiguration prüfen** und starte Home Assistant neu.

</div>

```yaml
mqtt:
  - sensor:
      name: "WARP Leistung"
      unique_id: warp_leistung
      default_entity_id: sensor.warp_leistung
      state_topic: "warp3/AbCd/meter/values"
      value_template: "{{ value_json.power | float }}"
      unit_of_measurement: "W"
      device_class: power
      state_class: measurement
  - sensor:
      name: "WARP Status"
      unique_id: warp_status
      default_entity_id: sensor.warp_status
      state_topic: "warp3/AbCd/evse/state"
      value_template: >-
        {{ {0: 'disconnected', 1: 'connected', 2: 'connected', 3: 'charging', 4: 'error'}
           .get(value_json.charger_state | int(-1), 'unknown') }}
  - binary_sensor:
      name: "WARP freigegeben"
      unique_id: warp_freigegeben
      default_entity_id: binary_sensor.warp_freigegeben
      state_topic: "warp3/AbCd/evse/slots"
      value_template: "{{ 'ON' if value_json[4].max_current | int(0) > 0 else 'OFF' }}"
  - select:
      name: "WARP Phasen"
      unique_id: warp_phasen
      default_entity_id: select.warp_phasen
      state_topic: "warp3/AbCd/power_manager/external_control"
      value_template: "{{ value_json.phases_wanted }}"
      command_topic: "warp3/AbCd/power_manager/external_control_update"
      command_template: '{"phases_wanted": {{ value }}}'
      options: ["1", "3"]
  - sensor:
      name: "WARP Phasen aktuell"
      unique_id: warp_phasen_aktuell
      default_entity_id: sensor.warp_phasen_aktuell
      state_topic: "warp3/AbCd/evse/low_level_state"
      value_template: "{{ value_json.phases_current }}"

template:
  - switch:
      - name: "WARP Laden Freigabe"
        unique_id: warp_laden_freigabe
        state: "{{ is_state('binary_sensor.warp_freigegeben', 'on') }}"
        availability: "{{ has_value('binary_sensor.warp_freigegeben') }}"
        turn_on:
          - action: mqtt.publish
            data:
              topic: "warp3/AbCd/evse/start_charging"
              payload: "null"
        turn_off:
          - action: mqtt.publish
            data:
              topic: "warp3/AbCd/evse/stop_charging"
              payload: "null"
  - triggers:
      - trigger: time_pattern
        seconds: "/30"
      - trigger: state
        entity_id:
          - sensor.warp_leistung
          - binary_sensor.warp3_abcd_online
    sensor:
      - name: "WARP Ladeleistung"
        unique_id: warp_ladeleistung
        state: "{{ states('sensor.warp_leistung') }}"
        availability: >-
          {{ is_state('binary_sensor.warp3_abcd_online', 'on')
             and is_number(states('sensor.warp_leistung')) }}
        unit_of_measurement: "W"
        device_class: power
        state_class: measurement
```

**So sieht es richtig aus:** *WARP Ladeleistung* zeigt ohne Laden etwa 0 W, *WARP Status* zeigt `connected`, sobald das
Auto angesteckt ist, und *WARP Phasen aktuell* zeigt `1` oder `3`.

**Achtung:** Der Schalter *WARP Laden Freigabe* wirkt sofort auf deine Wallbox, auch wenn du ihn von Hand antippst.

<details class="mehr">
<summary>Warum gibt es die Leistung zweimal?</summary>

Die Wallbox schickt ihre Leistung nur, wenn sie sich ändert. Die Energiezentrale braucht aber spätestens alle zwei
Minuten einen frischen Wert. *WARP Ladeleistung* wiederholt ihn deshalb alle 30 Sekunden, solange die Wallbox
erreichbar ist.

</details>

(wallbox-warp-ez)=

## 2. In der Energiezentrale anlegen

Öffne *Geräte & Dienste → EOS Energiezentrale* und klick beim Auto auf das **Zahnrad**. Wähl unter
**Wallbox** den Eintrag **Andere Wallbox (über Home Assistant)**. Trag dann ein:

| Feld | WARP Charger |
| --- | --- |
| *Ladeleistung* | WARP Ladeleistung, nicht *WARP Leistung* |
| *Status der Wallbox* | WARP Status |
| *Stecker verbunden* | Wallbox-Ladekabel verbunden |
| *Größter Ladestrom (A)* | bei 11 kW `16`, bei 22 kW `32` |
| *Das Auto lädt* | wie dein Auto an der Wallbox lädt, meist dreiphasig |
| *Laden freigeben*, unter **Erweitert** | WARP Laden Freigabe |
| *Ladestrom (A)*, unter **Erweitert** | Ladestromlimit |
| *Phasen*, unter **Erweitert** | WARP Phasen |
| *Tatsächliche Phasen*, unter **Erweitert** | WARP Phasen aktuell |
| *Phasenumschaltung nutzen*, unter **Erweitert** | an |

Prüf auch Felder, die schon ausgefüllt sind. Der Vorschlag kann von einem anderen Gerät stammen.

## 3. Wenn EOS steuern soll

Lass *Überschussladen* und *Fremdsteuerung* in der Wallbox ausgeschaltet, sonst regeln zwei Steuerungen gleichzeitig.
Gibst du die Steuerung später zurück, stell beides und die *Manuelle Ladefreigabe* wieder so ein wie vorher.

**Steht deine Wallbox öffentlich zugänglich?** Unter *Benutzer → Benutzerverwaltung* kannst du mit **Ladefreigabe**
verlangen, dass sich erst jemand anmeldet, zum Beispiel mit einem NFC-Tag. Das geht zusammen mit EOS: Halt nach dem
Einstecken den Tag an die Wallbox. EOS lädt dann zur geplanten Zeit.

Weiter mit [Schritt 3, Abschnitt E-Auto](#tutorial-control-car).

## Läuft dein Gerät? Schreib es ins Forum

Am meisten fehlen Erfahrungen mit dem WARP4 Charger und mit Solarüberschuss. Schreib ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), was klappt und was nicht.
Dazu gehören das Modell und die Firmware der Wallbox, die Version der Energiezentrale und die Zahl der Phasen.
Lass Seriennummer, Adresse und Passwörter weg, auch auf Bildern.

## Klappt nicht?

- **Die neuen Einträge bleiben „unbekannt“:** Der Topic-Präfix stimmt nicht. Er muss genau so geschrieben sein wie in
  der Wallbox, auch bei Groß- und Kleinbuchstaben.
- **Die Werte kommen an, aber die Wallbox reagiert nicht:** In der Wallbox ist unter *Schnittstellen → MQTT* noch
  **Nur Lesezugriff** an.
- **Die Phasen lassen sich nicht umschalten:** *Überschussladen* oder *Fremdsteuerung* ist in der Wallbox noch an.
- **Die Ladeleistung fehlt nach ein paar Minuten:** In der Energiezentrale steht *WARP Leistung* statt
  *WARP Ladeleistung*.
- **EOS will laden, aber es passiert nichts:** Die Wallbox wartet auf eine Anmeldung, zum Beispiel mit dem NFC-Tag.
- **Die Wallbox startet und stoppt von selbst:** Eine zweite Steuerung läuft mit, zum Beispiel evcc oder eine
  Automation. Nimm nur eine.
