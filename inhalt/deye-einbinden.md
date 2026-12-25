% SPDX-License-Identifier: Apache-2.0
(inverter-ha-deye)=

# Deye in Home Assistant einbinden

Am besten geht es mit SolarAssistant. So steuert EOS einen Deye 12K mit selbst gebautem 48-V-Akku.

<div class="steckbrief">

- **Am Ende** kennt Home Assistant den Ladestand deines Akkus und die Einstellungen deines Wechselrichters.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** Home Assistant und einen Deye-Hybrid, dazu SolarAssistant oder den WLAN-Stick des
  Wechselrichters

</div>

## Welcher Weg passt?

| Weg | EOS kann damit | Stand |
| --- | --- | --- |
| [SolarAssistant](#inverter-ha-deye-sa) | planen und steuern | <span class="stand gut">erprobt</span> |
| [WLAN-Stick mit Solarman](#inverter-ha-deye-solarman) | nur planen | <span class="stand nein">noch nicht getestet</span> |
| [Kabel mit Modbus-Gateway](#inverter-ha-deye-other) | planen und steuern | <span class="stand offen">nur simuliert</span> |

(inverter-ha-deye-sa)=

## Mit SolarAssistant

[SolarAssistant](https://solar-assistant.io/) ist eine kostenpflichtige Software. Sie läuft auf einem eigenen
kleinen Rechner, der per Kabel am Wechselrichter hängt. Zum Steuern brauchst du die Energiezentrale ab
Version 1.4.0, die gibt es gerade als [Vorabversion](#devices-beta).

<div class="handlungen">

1. Öffne SolarAssistant im Browser und dort die Seite **Configuration**. Starte **MQTT** und schalte die
   automatische Erkennung für Home Assistant ein (*Home Assistant discovery*).
2. Klick auf derselben Seite unter **MQTT Broker** auf **Configure** und stell **Allow setting changes**
   auf *Enabled*. Ohne das kann EOS nur lesen.
3. Öffne in Home Assistant *Einstellungen → Geräte & Dienste → Integration hinzufügen* und such nach
   „MQTT“. Als Broker trägst du die IP-Adresse von SolarAssistant ein, der Port ist 1883.
4. Schreib am Wechselrichter auf, was im Zeitplan (*Time of Use*) steht: die sechs Startzeiten und die
   Werte daneben, in Volt oder Prozent. Der Zeitplan muss eingeschaltet sein, darüber steuert EOS den Akku.

</div>

**So sieht es richtig aus:** Unter *Geräte & Dienste → MQTT* steht dein Wechselrichter mit Ladestand und
Reglern für den Ladestrom.

Weiter mit [Schritt 2](energiezentrale-einrichten.md). Auf der Seite *Gefunden: Speicher* wählst du deinen
Deye aus.

### Wenn EOS steuern soll

In [Schritt 3](steuerung-einschalten.md) gehst du beim Akku auf **Steuerung** und **Steuerung einrichten**.
Dort trägst du ein:

| Feld | Dein Wert |
| --- | --- |
| *Zeitfenster arbeiten mit* | was im Zeitplan steht: **Ladestand (%)**, oder **Batteriespannung (V)** bei Akkus ohne Verbindung zum Wechselrichter, etwa vielen selbst gebauten |
| *Ladeziel im Zeitfenster* | bis hierhin darf EOS aus dem Netz laden |
| *Ruhewert der anderen Fenster* | bis hierhin darf sich der Akku entladen |
| *Beginn der sechs Zeitfenster* | die sechs Startzeiten, mit Komma getrennt |

**Achtung:** Lass Ladeziel und Ruhewert bei einem 48-V-Akku nicht leer. Sonst gelten 55,2 V und 48 V, und
das passt nicht zu jedem Akku. Nimm die Werte, mit denen dein Wechselrichter jetzt arbeitet.

Stell den Speicher danach zuerst auf **Probebetrieb** (*Einstellungen → System → Gerätesteuerung*). EOS zeigt
dann nur, was es tun würde. Passt das ein, zwei Tage lang, stellst du auf **Ein**.

**Noch nicht von Anfang an durchgespielt:** An unserer Anlage hatten wir die Einstellungen schon von Hand in
Home Assistant angelegt. Dass sie von selbst erscheinen, steht so in der Anleitung von SolarAssistant.

<details class="mehr"><summary>Klappt nicht?</summary>

- **In Home Assistant läuft schon ein anderer MQTT-Broker:** Dann brauchst du eine Brücke zwischen beiden,
  siehe [Anleitung von SolarAssistant](https://solar-assistant.io/help/home-assistant/setup) (englisch).
- **EOS zeigt nur an und steuert nicht:** Meist steht **Allow setting changes** noch auf *Disabled*, siehe
  [Einstellungen ändern](https://solar-assistant.io/help/home-assistant/adjusting-solar-settings)
  (englisch).
- **Der Deye steht nicht in der Liste:** Die Energiezentrale erkennt nur Geräte, die über MQTT kommen. Die
  neuere eigene Integration von SolarAssistant erkennt sie noch nicht.

</details>

(inverter-ha-deye-solarman)=

## Mit dem WLAN-Stick (Solarman)

Hier liest Home Assistant die Werte über den WLAN-Stick des Wechselrichters. Das geht mit dreiphasigen
Deye-Hybriden (SG04LP3 oder SG01HP3). EOS kann damit planen, die Energiezentrale kann so aber nicht
steuern.

**Noch nicht mit EOS getestet:** Die Namen der Einstellungen stammen aus den Unterlagen der Integration,
Stand Dezember 2026. Läuft es bei dir? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<div class="handlungen">

1. Installiere die Integration [Solarman](https://github.com/davidrapan/ha-solarman) unter
   *Einstellungen → Marketplace*. Steht sie dort nicht, klick auf **Über Link hinzufügen** und trag die
   Adresse `https://github.com/davidrapan/ha-solarman` ein. Starte danach Home Assistant neu.
2. Öffne *Einstellungen → Geräte & Dienste → Integration hinzufügen* und such nach „Solarman“.
3. Der Dialog „Konfiguration der Verbindung zum Wechselrichter“ fragt nach Gerätename, Host, Port und
   Profil. Meist findet die Integration den Stick selbst und füllt die Felder aus. Bleibt der Host
   leer, trag die IP-Adresse des Sticks ein; sie steht in der Geräteliste deines Routers. Der Port ist
   normalerweise 8899. Lass „Profil“ auf „Auto“: Die Integration erkennt dein Modell dann selbst.
4. Lass den Gerätenamen auf „Inverter“. Er steht vor jedem Namen, und die Beispiele hier rechnen damit.

</div>

**So sieht es richtig aus:** Unter *Einstellungen → Geräte & Dienste* steht dein Wechselrichter. Der
Sensor „Battery“ zeigt den Ladestand in Prozent, meist als `sensor.inverter_battery`.

Zum Planen bist du hier fertig. Weiter mit [Schritt 2](energiezentrale-einrichten.md).

<details class="mehr"><summary>Eigene Automation ohne Energiezentrale (für Fortgeschrittene)</summary>

Halte deine Ladeleistung und die Nennspannung deines Akkus bereit. Beides steht im Datenblatt, bei
Niedervolt-Akkus sind es meist 51,2 V.

## 1. Jetzige Einstellungen aufschreiben

Einen Befehl „jetzt laden“ kennt der Deye nicht. Er hat einen Zeitplan (*Time of Use*) mit sechs
Zeitfenstern. Jedes Fenster hat einen Ziel-Ladestand (`Program 1 SOC` bis `Program 6 SOC`) und die
Auswahl, ob es aus dem Netz laden darf (`Program 1 Charging` bis `Program 6 Charging`). Unter den
Ziel-Ladestand entlädt der Akku nicht. Mit „Grid“ lädt er bis dorthin aus dem Netz.

Daraus ergeben sich die drei Zustände, die EOS meldet:

| EOS sagt | Bedeutung | `Program … Charging` | `Program … SOC` |
| --- | --- | --- | --- |
| `forced_charge` | aus dem Netz laden | „Grid“ | 100 |
| `non_export` | Akku halten | „Disabled“ | 100 |
| `self_consumption` | Eigenverbrauch | „Disabled“ | dein Mindest-Ladestand, zum Beispiel 15 |

Öffne deinen Wechselrichter in Home Assistant und schreib auf, was jetzt eingestellt ist:

- die Auswahl `Time of Use`
- den Schalter `Battery Grid Charging` und die Zahl `Battery Grid Charging Current`
- alle sechs `Program … Charging` und alle sechs `Program … SOC`
- die Zahl `Battery Shutdown SOC`: Darunter schaltet der Wechselrichter den Akku ab.

Diese Werte brauchst du für den [Rückweg](#inverter-ha-deye-back).

Leg jetzt deinen **Mindest-Ladestand** fest: Tiefer soll der Akku im Alltag nicht entladen. Er muss
über `Battery Shutdown SOC` liegen. Hier im Beispiel sind es 15 %.

## 2. Zeitplan vorbereiten

Stell einmal von Hand ein:

1. In der Auswahl `Time of Use` den Eintrag „Week“ wählen. Der Zeitplan gilt dann an allen Tagen.
2. Den Schalter `Battery Grid Charging` einschalten.
3. In `Battery Grid Charging Current` den Strom eintragen, der zu deiner Ladeleistung
   passt: Leistung geteilt durch Nennspannung des Akkus. 5000 W bei 51,2 V sind rund 98 A.
4. Alle sechs `Program … Charging` auf „Disabled“ und alle sechs `Program … SOC` auf deinen
   Mindest-Ladestand stellen. Das ist der Eigenverbrauch aus der Tabelle.

Trag denselben Mindest-Ladestand in EOS ein: Menü **Setup**, Seite **Devices**, bei deinem Akku
`min_soc_percentage`. Sonst plant EOS mit Energie, die der Wechselrichter nicht hergibt.

**So sieht es richtig aus:** Der Wechselrichter arbeitet wie vorher im Eigenverbrauch und lädt nicht aus
dem Netz.

## 3. Netzladen von Hand testen

1. Stell alle sechs `Program … Charging` auf „Grid“ und alle sechs `Program … SOC` auf 100.
2. Warte eine Minute und schau am Wechselrichter, ob der Akku aus dem Netz lädt.
3. Stell alle zwölf zurück auf „Disabled“ und deinen Mindest-Ladestand.

**So sieht es richtig aus:** Der Akku lädt auf deinen Klick aus dem Netz und hört nach dem
Zurückstellen wieder auf.

(inverter-ha-deye-automation)=

## 4. Die Automation

Diese Automation gehört zum Weg
[Akku mit eigener Automation steuern](akku-homeassistant.md), Abschnitt 5. Dort nimmst du sie statt des
allgemeinen Beispiels, und dort steht auch, wo du sie einfügst. **Nicht zusammen mit der
Energiezentrale.** Sie stellt alle sechs Zeitfenster gleich, so ist egal, welches gerade gilt:

```yaml
alias: "EOS battery1 instruction (Deye)"
mode: restart
triggers:
  - trigger: state
    entity_id: sensor.eos_battery1
    to: null
  - trigger: state
    entity_id: sensor.eos_battery1
    attribute: operation_mode_factor
variables:
  factor: >-
    {{ state_attr('sensor.eos_battery1', 'operation_mode_factor')
       | float(1) }}
  charging: >-
    {{ 'Grid' if is_state('sensor.eos_battery1', 'forced_charge')
       else 'Disabled' }}
  soc: >-
    {{ 100 if states('sensor.eos_battery1') in ['forced_charge', 'non_export']
       else 15 }}
actions:
  - action: select.select_option
    target:
      entity_id:
        - select.inverter_program_1_charging
        - select.inverter_program_2_charging
        - select.inverter_program_3_charging
        - select.inverter_program_4_charging
        - select.inverter_program_5_charging
        - select.inverter_program_6_charging
    data:
      option: "{{ charging }}"
  - action: number.set_value
    target:
      entity_id:
        - number.inverter_program_1_soc
        - number.inverter_program_2_soc
        - number.inverter_program_3_soc
        - number.inverter_program_4_soc
        - number.inverter_program_5_soc
        - number.inverter_program_6_soc
    data:
      value: "{{ soc }}"
  - if: "{{ charging == 'Grid' }}"
    then:
      - action: number.set_value
        target:
          entity_id: number.inverter_battery_grid_charging_current
        data:
          value: "{{ (98 * factor) | round(0) }}"
```

Ersetze `15` durch deinen Mindest-Ladestand und `98` durch deinen Ladestrom aus Abschnitt 2. EOS plant
das Netzladen in Stufen von 10 bis 100 %, die letzte Aktion stellt den Ladestrom passend ein. Heißt
dein Gerät in Home Assistant nicht „Inverter“, beginnen die Namen anders: Klick die Einstellung beim
Gerät an, der Name steht hinter dem Zahnrad als Entitäts-ID. „Akku halten“ ist schon eingebaut. Die
Automation schreibt nur, wenn EOS die Betriebsart oder die Stufe wechselt, also einige Male am Tag. Der
Wechselrichter übernimmt die zwölf Einstellungen nacheinander, das kann bis zu einer Minute dauern.
Kommt in dieser Zeit ein neuer Befehl von EOS, fängt die Automation neu an (`mode: restart`). Sonst
ginge der neue Befehl verloren.

**Was kann schiefgehen?** Fällt EOS aus, während der Akku aus dem Netz lädt, bleibt dieser Befehl
stehen. Der Akku lädt dann einmal voll und bleibt voll, bis du zurückstellst. Bei 10 kWh und 30 ct je
kWh kostet das rund 3 Euro, und solange versorgt der Akku das Haus nicht. Über 100 % lädt er nicht,
die Schutzgrenzen des Wechselrichters gelten weiter.

Kommst du gerade aus der Anleitung mit eigener Automation? Dann geht es dort weiter mit
[Abschnitt 6: Prüfen](#tutorial-battery-ha-check).

(inverter-ha-deye-back)=

## Zurück zum Normalbetrieb

1. Automation ausschalten.
2. Alle sechs `Program … Charging` und alle sechs `Program … SOC` auf die Werte stellen, die du in
   Abschnitt 1 aufgeschrieben hast.
3. `Time of Use`, `Battery Grid Charging` und `Battery Grid Charging Current` ebenso zurückstellen.

Die Schutzgrenzen des Wechselrichters, etwa `Battery Shutdown SOC`, fasst die Automation nicht an.

</details>

(inverter-ha-deye-other)=

## Andere Wege zum Deye

- **Kabel mit Modbus-Gateway:** Ein kleines Kästchen bringt die Schnittstelle des Wechselrichters ins
  Heimnetz. Die Energiezentrale steuert den Deye dann direkt, auch schon in Version 1.3.0. Getestet haben
  wir das nur mit einem nachgebauten Gerät.
- **Node-RED mit SolarAssistant:** Du schreibst selbst über MQTT, zum Beispiel auf
  `solar_assistant/inverter_1/capacity_point_1/set`. Auch dafür muss **Allow setting changes** an sein.
- **App [Sunsynk](https://kellerza.github.io/sunsynk/) mit RS485-Adapter:** liest per Kabel jede Sekunde und
  kennt dieselben Zeitfenster.
- **evcc:** steuert die Hausbatterie des Deye selbst, siehe
  [andere Programme mit EOS](#inverter-ha-ready).

## Weitere Anleitungen

- [Anleitung der Solarman-Integration](https://github.com/davidrapan/ha-solarman/wiki) (englisch), dort
  auch die [Liste der unterstützten Geräte](https://github.com/davidrapan/ha-solarman/wiki/Supported-Devices),
  [Beispiele für Automationen](https://github.com/davidrapan/ha-solarman/wiki/Automations) und das
  [Namensschema](https://github.com/davidrapan/ha-solarman/wiki/Naming-Scheme)
- Forum: [Deye-Akku gezielt aus dem Netz laden](https://akkudoktor.net/t/deye-hybrid-akku-gezielt-mit-netz-tibber-laden/13004)
- Forum: [Gerätevorlagen für EOS, zuerst für Deye](https://akkudoktor.net/t/mitarbeit-an-eos-einfache-einrichtung-in-home-assistant-geraetesteuerung-ohne-node-red-14a-ueber-eebus/43232)

## Klappt nicht?

- **Solarman findet den Stick nicht:** Er hängt in einem anderen Netz, zum Beispiel im
  Gäste-WLAN. Trag sonst die IP-Adresse von Hand als Host ein.
- **Die Namen heißen anders:** Du hast einen anderen Gerätenamen vergeben, oder die Integration hat ein
  anderes Modell erkannt. Die Namen stehen beim Gerät unter *Einstellungen → Geräte & Dienste*.
- **Umschalten wirkt nicht:** `Time of Use` steht nicht auf „Week“, oder du hast nicht alle sechs
  Zeitfenster geändert.
- **Der Akku entlädt nicht mehr:** Der Ziel-Ladestand steht noch auf 100. Stell von Hand zurück, siehe
  [Zurück zum Normalbetrieb](#inverter-ha-deye-back).
