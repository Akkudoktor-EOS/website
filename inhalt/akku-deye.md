% SPDX-License-Identifier: Apache-2.0
(tutorial-battery-deye-page)=

# Deye mit eigener Automation steuern

Für Fortgeschrittene, ohne Energiezentrale. Die Anleitung ergänzt
[Akku mit eigener Automation steuern](akku-homeassistant.md).

**Noch nicht am Gerät getestet:** Die Namen der Einstellungen stammen aus den Unterlagen der Integration
Solarman, Stand Dezember 2026. Der Wechselrichter muss dafür schon
[über den WLAN-Stick eingebunden](#inverter-ha-deye-solarman) sein.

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

## Klappt nicht?

- **Umschalten wirkt nicht:** `Time of Use` steht nicht auf „Week“, oder du hast nicht alle sechs
  Zeitfenster geändert.
- **Der Akku entlädt nicht mehr:** Der Ziel-Ladestand steht noch auf 100. Stell von Hand zurück, siehe
  [Zurück zum Normalbetrieb](#inverter-ha-deye-back).
