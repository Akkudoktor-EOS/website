% SPDX-License-Identifier: Apache-2.0
(tutorial-battery-marstek-page)=

# Marstek Venus mit eigener Automation steuern

Für Fortgeschrittene, ohne Energiezentrale. Die Anleitung ergänzt
[Akku mit eigener Automation steuern](akku-homeassistant.md).

**Noch nicht am Gerät getestet:** Die Namen der Einstellungen stammen aus der Anleitung der Integration,
Stand Dezember 2026.

## Was du brauchst

Für den Marstek Venus gibt es zwei Integrationen. Fang mit der Modbus-Integration an: Die Anleitung
der anderen warnt selbst vor unreifer Firmware. Du brauchst einen RS485-Adapter fürs Heimnetz, bei
Venus A, D und E v3 reicht das Netzwerkkabel. Beim Einrichten fragt die Integration nach der
Geräteversion (A, D, E v1/v2 oder E v3). Welche Adapter erprobt sind, zum Beispiel der Elfin EW11,
steht in der [Anleitung der Integration](https://github.com/ViperRNMC/marstek_venus_modbus). Klär
Version und Adapter, bevor du etwas kaufst. Wie du die Version erkennst, wissen wir noch nicht.

Du brauchst vier Entitäten. So heißen sie in Home Assistant auf Deutsch:

| Entität | Art | Wofür |
| --- | --- | --- |
| „SoC Batterie“ | Sensor | Ladestand in Prozent |
| „RS485-Steuermodus“ | Schalter | an: Der Speicher wartet auf Befehle. aus: Er regelt selbst. |
| „Erzwungener Modus“ | Auswahl | „Standby“, „Laden“ oder „Entladen“ |
| „Ladeleistung einstellen“ | Zahl | Ladeleistung in Watt |

Die Zuordnung:

| EOS sagt | „RS485-Steuermodus“ | „Erzwungener Modus“ |
| --- | --- | --- |
| `forced_charge` | an | „Laden“, dazu die Leistung in „Ladeleistung einstellen“ |
| `non_export` | an | „Standby“: Der Akku ruht. |
| `self_consumption` | aus | Der Speicher regelt wieder selbst. |

Beim Halten ruht der Venus ganz: Er speichert dann auch keinen PV-Überschuss, anders als EOS es im
Plan annimmt.

(inverter-ha-marstek-automation)=

## Die Automation

Diese Automation gehört zum Weg
[Akku mit eigener Automation steuern](akku-homeassistant.md), Abschnitt 5. Dort nimmst du sie statt des
allgemeinen Beispiels, und dort steht auch, wo du sie einfügst. **Nicht zusammen mit der
Energiezentrale.**

```yaml
alias: "EOS battery1 instruction (Marstek Venus)"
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
actions:
  - choose:
      - conditions: "{{ is_state('sensor.eos_battery1', 'forced_charge') }}"
        sequence:
          - action: switch.turn_on
            target:
              entity_id: switch.venus_rs485_control_mode
          - action: number.set_value
            target:
              entity_id: number.venus_set_charge_power
            data:
              value: "{{ (2500 * factor) | round(0) }}"
          - action: select.select_option
            target:
              entity_id: select.venus_force_mode
            data:
              option: "charge"
      - conditions: "{{ is_state('sensor.eos_battery1', 'non_export') }}"
        sequence:
          - action: switch.turn_on
            target:
              entity_id: switch.venus_rs485_control_mode
          - action: select.select_option
            target:
              entity_id: select.venus_force_mode
            data:
              option: "standby"
    default:
      - action: select.select_option
        target:
          entity_id: select.venus_force_mode
        data:
          option: "standby"
      - action: switch.turn_off
        target:
          entity_id: switch.venus_rs485_control_mode
```

Ersetze die drei Namen, die mit `switch.venus_`, `number.venus_` und `select.venus_` beginnen, durch
die Namen bei deinem Gerät: Klick die Entität an, der Name steht unter dem Zahnrad. Ersetze `2500`
durch deine Ladeleistung; EOS plant das Laden in Stufen von 10 bis 100 % davon. Die
Optionen `charge` und `standby` bleiben englisch, auch wenn Home Assistant sie deutsch anzeigt.

**Was kann schiefgehen?** Fällt EOS aus, während der Speicher aus dem Netz lädt, bleibt dieser Befehl
stehen. Der Speicher lädt dann einmal voll. Bei 5 kWh und 30 ct je kWh kostet das rund 1,50 Euro.
Schalte zum Zurückstellen die Automation aus und den „RS485-Steuermodus“ ab.

Kommst du gerade aus der Anleitung mit eigener Automation? Dann geht es dort weiter mit
[Abschnitt 6: Prüfen](#tutorial-battery-ha-check).
