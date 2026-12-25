% SPDX-License-Identifier: Apache-2.0
(inverter-ha-balcony)=

# Balkonkraftwerk mit Speicher einbinden

Lohnen kann sich EOS hier, wenn dein Speicher aus dem Netz laden kann. Ohne Speicher gibt es nichts
zu steuern.

<div class="steckbrief">

- **Am Ende** weißt du, ob EOS deinen Speicher steuern kann, und Home Assistant zeigt seinen Ladestand.
- **Dauer** ein Abend, je nach Speicher
- **Du brauchst** Home Assistant, das Datenblatt deines Speichers und den Speicher im Heimnetz oder sein
  Konto beim Hersteller

</div>

**Noch nicht mit EOS getestet:** Die Namen der Einstellungen stammen aus den Anleitungen der
Integrationen, Stand Dezember 2026. Läuft es bei dir? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<!-- ENTWURF: Aus den Unterlagen der Integrationen gebaut, an keiner Anlage getestet. Vor
Veröffentlichung: Marstek Venus einmal durchspielen (Zuordnung der drei Zustände, Verhalten bei
ausgeschaltetem RS485-Steuermodus, Namen der Entitäten, Automation), Menüweg "Marketplace" prüfen. -->

## 1. Klären, was EOS bei dir steuern kann

- **Ohne Speicher** gibt es nichts zu steuern. Trag das Balkonkraftwerk in
  [Schritt 2](energiezentrale-einrichten.md) als Solaranlage ein, dann stimmt die PV-Prognose. Auslesen
  kannst du Hoymiles-Wechselrichter mit [OpenDTU](https://www.opendtu.solar/). Diese Seite brauchst du
  dann nicht weiter.
- **Speicher, der nicht aus dem Netz laden kann:** EOS kann nur verschieben, wann er entlädt. Der
  Gewinn ist klein. Richte Schritt 1 und 2 ein und schau im Plan, ob sich mehr lohnt.
- **Speicher, der aus dem Netz laden kann:** Dann lohnt sich Steuern am ehesten. Ob deiner das kann,
  steht im Datenblatt unter „AC-Laden“ oder „bidirektional“. Die Energiezentrale steuert ihn nur, wenn
  seine Integration eine Betriebsart und Lade- und Entladegrenzen anbietet. Sonst bleibt die eigene
  Automation unten.

Rechne nach, ob es sich lohnt: Ein Speicher mit 5 kWh verschiebt am Tag höchstens 5 kWh. Bei 10 ct
Preisunterschied sind das 50 ct am Tag, vor Verlusten.

## 2. Integration installieren

Such deinen Speicher in der Tabelle und installiere die Integration über ihren Link unter
*Einstellungen → Marketplace*, falls nötig mit **Über Link hinzufügen**.

<!-- pyml disable line-length -->
| Speicher | Integration | Läuft über | So schaltest du das Laden |
| --- | --- | --- | --- |
| Marstek Venus | [Marstek Venus Modbus](https://github.com/ViperRNMC/marstek_venus_modbus) | Heimnetz | Auswahl „Erzwungener Modus“, Zahl „Ladeleistung einstellen“ |
| Marstek Venus | [Marstek Local API](https://github.com/jaapp/ha-marstek-local-api) | Heimnetz | Aktion `set_passive_mode`, negative Leistung lädt |
| Zendure Hyper, SolarFlow | [Zendure](https://github.com/Zendure/Zendure-HA) | Token aus der Zendure-App | Modus „Manual Power“, negativer Wert lädt |
| Anker Solix Solarbank | [Anker Solix](https://github.com/thomluther/ha-anker-solix) | Cloud | Auswahl der Betriebsart, darunter „Backup charge“ |
| EcoFlow | [EcoFlow Cloud](https://github.com/tolwi/hassio-ecoflow-cloud) | Cloud | kein Ladebefehl gefunden |
| Growatt NOAH | [noah-mqtt](https://github.com/mtrossbach/noah-mqtt) | Cloud | kein Ladebefehl gefunden |
<!-- pyml enable line-length -->

## 3. Prüfen, was dein Speicher kann

Öffne *Einstellungen → Geräte & Dienste* und dort deinen Speicher. Zum Planen braucht EOS den
Ladestand in Prozent. Zum Steuern braucht es auch einen Weg, das Laden aus dem Netz ein- und
auszuschalten. Schreib dir die Namen und die jetzigen Werte auf. Schalte das Laden einmal von Hand
ein, schau am Speicher, ob er folgt, und stell auf die alten Werte zurück.

**So sieht es richtig aus:** Du siehst den Ladestand, und der Speicher lädt auf deinen Klick aus dem
Netz.

(inverter-ha-balcony-values)=

## 4. Werte für EOS prüfen

Hier die Werte für zwei Module mit zusammen 880 Wp und einen Speicher mit 5,12 kWh. In der
Energiezentrale trägst du die Größen in [Schritt 2](energiezentrale-einrichten.md) ein, bei der
Einspeisung wählst du **Keine Vergütung**, wenn du keine bekommst. Ohne Energiezentrale sind es diese
Felder in [Werte von Hand eintragen](eos-selbst-einrichten.md):

| Seite im Setup | Feld | Wert |
| --- | --- | --- |
| PV system | `peakpower` | Leistung der Module in kWp: `0.88` |
| PV system | `inverter_paco` | Leistung des kleinen Wechselrichters in Watt: `800` |
| Prices and fees | Einspeisevergütung | `0`, wenn du keine bekommst |
| Devices, Akku | `nominal_capacity_wh` | `5120` |
| Devices, Akku | `max_charge_power_w` | Ladeleistung aus dem Netz: `2500` |
| Devices, Akku | `max_discharge_power_w` | was dein Speicher ins Haus abgeben darf, zum Beispiel `800` |
| Devices, Wechselrichter | `nominal_power_w` | die größere der beiden Leistungen: `2500` |

EOS rechnet den Speicher wie einen Hybrid-Wechselrichter. Für einen Speicher an der Steckdose ist das
eine Näherung: Der Strom vom Modul in den Speicher wird zweimal gewandelt, EOS rechnet nur einmal. Der
Plan ist dadurch etwas zu optimistisch.

<details class="mehr"><summary>Marstek Venus mit eigener Automation, ohne Energiezentrale (für Fortgeschrittene)</summary>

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

### Eigene Automation für den Marstek Venus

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

</details>

## Weitere Anleitungen

- [Anleitung der Zendure-Integration](https://github.com/Zendure/Zendure-HA/wiki) (englisch)
- Ein ausführlicher Aufbau mit dem Marstek Venus E, allerdings mit einem anderen Optimierer:
  [Beitrag im Home-Assistant-Forum](https://community.home-assistant.io/t/marstek-venus-e-emhass-on-home-assistant-a-complete-setup-with-self-healing-214-recovery-and-pv-curtail-on-negative-prices/1011128)
  (englisch)

## Klappt nicht?

- **Die Integration findet den Speicher nicht:** Er hängt in einem anderen Netz, zum Beispiel im
  Gäste-WLAN, oder der RS485-Adapter fehlt.
- **Der Akku entlädt nicht mehr:** Der Speicher wartet auf einen Befehl. Schalte beim Marstek
  den „RS485-Steuermodus“ aus, siehe auch [Risiko und Rückweg](#requirements-risk).
- **Kein Ladebefehl in der Tabelle:** Dann kann EOS deinen Speicher auf diesem Weg nicht laden. Frag im
  Forum nach deinem Modell.
