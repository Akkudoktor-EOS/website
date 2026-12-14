% SPDX-License-Identifier: Apache-2.0
(inverter-ha-deye)=

# Deye in Home Assistant einbinden

**Einstieg, Vorbereitung für Schritt 3** · [alle Geräte](wechselrichter-einbinden.md) ·
[alle Schritte](anleitungen.md)

**Am Ende** zeigt Home Assistant den Ladestand deines Akkus, der Zeitplan des Deye ist vorbereitet, und
du hast das Netzladen einmal von Hand geschaltet. Die Automation für
[Schritt 3](akku-homeassistant.md) steht unten fertig da, du brauchst sie erst dort.

**Dauer:** ein Abend · **Schwierigkeit:** mittel · Ein Wort unklar? Siehe [Begriffe](#terms-page).

**Noch nicht mit EOS getestet:** Die Namen der Einstellungen stammen aus den Unterlagen der
Integration, Stand Dezember 2026. Läuft es bei dir? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<!-- ENTWURF: Aus der Gerätedatei deye_p3.yaml und dem Einrichtungsdialog der Integration gebaut, an
keiner Anlage getestet. Vor Veröffentlichung einmal durchspielen: Einrichtungsdialog, die drei
Zustände von Hand, die Automation, der Rückweg. Menüweg "Marketplace" in Home Assistant 2026.11
prüfen. Screenshots ergänzen. -->

## Du brauchst

- [ ] Home Assistant OS, siehe [Rechner vorbereiten](rechner-vorbereiten.md)
- [ ] einen dreiphasigen Deye-Hybrid SUN-…-SG04LP3 oder SG01HP3 mit Akku. Bei anderen Deye-Hybriden
  können die Namen der Einstellungen abweichen.
- [ ] den WLAN-Stick des Deye im selben Heimnetz wie Home Assistant
- [ ] deine Ladeleistung aus [Schritt 1](eos-installieren.md) und die Nennspannung deines Akkus. Sie
  steht im Datenblatt des Akkus, bei Niedervolt-Akkus meist 51,2 V.

## 1. Solarman installieren

1. Installiere die Integration [Solarman](https://github.com/davidrapan/ha-solarman): ab Home
   Assistant 2026.11 unter *Einstellungen → Marketplace*, davor über [HACS](https://www.hacs.xyz/).
   Wie du HACS einrichtest, zeigt dessen [Anleitung](https://www.hacs.xyz/docs/use/) (englisch).
2. Öffne *Einstellungen → Geräte & Dienste → Integration hinzufügen* und such nach „Solarman“.
3. Der Dialog „Konfiguration der Verbindung zum Wechselrichter“ fragt nach Gerätename, Host, Port und
   Profil. Meist findet die Integration den Stick selbst und füllt die Felder aus. Bleibt der Host
   leer, trag die IP-Adresse des Sticks ein; sie steht in der Geräteliste deines Routers. Der Port ist
   normalerweise 8899. Lass „Profil“ auf „Auto“: Die Integration erkennt dein Modell dann selbst.
4. Lass den Gerätenamen auf „Inverter“. Er steht vor jedem Namen, und die Beispiele hier rechnen damit.

**So sieht es richtig aus:** Unter *Einstellungen → Geräte & Dienste* steht dein Wechselrichter. Der
Sensor „Battery“ zeigt den Ladestand in Prozent, meist als `sensor.inverter_battery`. Diesen Namen
setzt du in Schritt 3 für `sensor.battery_soc` ein.

## 2. Jetzige Einstellungen aufschreiben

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

## 3. Zeitplan vorbereiten

Stell einmal von Hand ein:

1. In der Auswahl `Time of Use` den Eintrag „Week“ wählen. Der Zeitplan gilt dann an allen Tagen.
2. Den Schalter `Battery Grid Charging` einschalten.
3. In `Battery Grid Charging Current` den Strom eintragen, der zu deiner Ladeleistung aus Schritt 1
   passt: Leistung geteilt durch Nennspannung des Akkus. 5000 W bei 51,2 V sind rund 98 A.
4. Alle sechs `Program … Charging` auf „Disabled“ und alle sechs `Program … SOC` auf deinen
   Mindest-Ladestand stellen. Das ist der Eigenverbrauch aus der Tabelle.

Trag denselben Mindest-Ladestand in EOS ein: Menü **Setup**, Seite **Devices**, bei deinem Akku
`min_soc_percentage`. Sonst plant EOS mit Energie, die der Wechselrichter nicht hergibt.

**So sieht es richtig aus:** Der Wechselrichter arbeitet wie vorher im Eigenverbrauch und lädt nicht aus
dem Netz.

## 4. Netzladen von Hand testen

1. Stell alle sechs `Program … Charging` auf „Grid“ und alle sechs `Program … SOC` auf 100.
2. Warte eine Minute und schau am Wechselrichter, ob der Akku aus dem Netz lädt.
3. Stell alle zwölf zurück auf „Disabled“ und deinen Mindest-Ladestand.

**So sieht es richtig aus:** Der Akku lädt auf deinen Klick aus dem Netz und hört nach dem
Zurückstellen wieder auf.

(inverter-ha-deye-automation)=

## Automation für Schritt 3

Diese Automation brauchst du erst in [Schritt 3](akku-homeassistant.md), Abschnitt 5. Dort nimmst du
sie statt des allgemeinen Beispiels, und dort steht auch, wo du sie einfügst. Sie stellt alle sechs
Zeitfenster gleich, so ist egal, welches gerade gilt:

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

Ersetze `15` durch deinen Mindest-Ladestand und `98` durch deinen Ladestrom aus Abschnitt 3. EOS plant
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

Kommst du gerade aus Schritt 3? Dann geht es dort weiter mit
[Abschnitt 6: Prüfen](#tutorial-battery-ha-check).

(inverter-ha-deye-back)=

## Zurück zum Normalbetrieb

1. Automation ausschalten.
2. Alle sechs `Program … Charging` und alle sechs `Program … SOC` auf die Werte stellen, die du in
   Abschnitt 2 aufgeschrieben hast.
3. `Time of Use`, `Battery Grid Charging` und `Battery Grid Charging Current` ebenso zurückstellen.

Die Schutzgrenzen des Wechselrichters, etwa `Battery Shutdown SOC`, fasst die Automation nicht an.

(inverter-ha-deye-other)=

## Andere Wege zum Deye

- **Kabel statt WLAN:** das Add-on [Sunsynk](https://kellerza.github.io/sunsynk/) mit einem
  RS485-Adapter. Es liest jede Sekunde und kennt dieselben Zeitfenster.
- **SolarAssistant:** kostenpflichtige Software auf einem eigenen Raspberry Pi, mit
  [Integration für Home Assistant](https://solar-assistant.io/help/home-assistant/integration) und
  MQTT. Für Node-RED schaltest du dort „Allow setting changes“ ein und schreibst
  zum Beispiel auf `solar_assistant/inverter_1/capacity_point_1/set`. Auf diesem Weg läuft EOS an
  einem Deye 12K.
- **evcc:** steuert die Hausbatterie des Deye selbst, siehe
  [fertige Lösungen](#inverter-ha-ready).

## Weitere Anleitungen

- [Anleitung der Solarman-Integration](https://github.com/davidrapan/ha-solarman/wiki) (englisch), dort
  auch die [Liste der unterstützten Geräte](https://github.com/davidrapan/ha-solarman/wiki/Supported-Devices),
  [Beispiele für Automationen](https://github.com/davidrapan/ha-solarman/wiki/Automations) und das
  [Namensschema](https://github.com/davidrapan/ha-solarman/wiki/Naming-Scheme)
- Forum: [Deye-Akku gezielt aus dem Netz laden](https://akkudoktor.net/t/deye-hybrid-akku-gezielt-mit-netz-tibber-laden/13004)
- Forum: [Gerätevorlagen für EOS, zuerst für Deye](https://akkudoktor.net/t/mitarbeit-an-eos-einfache-einrichtung-in-home-assistant-geraetesteuerung-ohne-node-red-14a-ueber-eebus/43232)

## Klappt nicht?

- **Die Integration findet den Stick nicht:** Er hängt in einem anderen Netz, zum Beispiel im
  Gäste-WLAN. Trag sonst die IP-Adresse von Hand als Host ein.
- **Die Namen heißen anders:** Du hast einen anderen Gerätenamen vergeben, oder die Integration hat ein
  anderes Modell erkannt. Die Namen stehen beim Gerät unter *Einstellungen → Geräte & Dienste*.
- **Umschalten wirkt nicht:** `Time of Use` steht nicht auf „Week“, oder du hast nicht alle sechs
  Zeitfenster geändert.
- **Der Akku entlädt nicht mehr:** Der Ziel-Ladestand steht noch auf 100. Stell von Hand zurück, siehe
  [Zurück zum Normalbetrieb](#inverter-ha-deye-back).

## Weiter mit

[Schritt 3: Akku steuern mit Home Assistant](akku-homeassistant.md)
