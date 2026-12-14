% SPDX-License-Identifier: Apache-2.0
(tutorial-battery-ha-page)=

# Akku steuern mit Home Assistant

**Einstieg, Schritt 3 von 3** · [alle Schritte](anleitungen.md)

**Am Ende** liest EOS den Ladestand deines Akkus aus Home Assistant und schreibt zurück, was der Akku
gerade tun soll. Eine Automation stellt deinen Wechselrichter danach ein.

**Dauer:** etwa 2 Stunden, dazu ein Tag zum Zuschauen · **Schwierigkeit:** mittel · Ein Wort unklar?
Siehe [Begriffe](#terms-page).

**Noch nicht am Gerät getestet:** Die Beispiele stammen aus dem Setup von EOS. Geprüft sind die
Menüwege und der Ablauf in Home Assistant 2026.12, mit einem nachgebauten Deye. Die Befehle für deinen
Wechselrichter setzt du selbst ein, für Deye gibt es eine
[fertige Automation](#inverter-ha-deye-automation). Fragen beantwortet das
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<!-- ENTWURF: Beispiele aus wizard.py (Seite Home Assistant). Vor Veröffentlichung an einer echten
Anlage durchspielen: Menünamen in Home Assistant, Helfer, Automation. Screenshots, Zuordnung für zwei,
drei verbreitete Wechselrichter. -->

```mermaid
flowchart LR
    S["Home Assistant<br/>Ladestand"] --> EOS["EOS<br/>rechnet den Plan"]
    EOS --> E["sensor.eos_battery1<br/>Betriebsart"]
    E --> AU["Automation"]
    AU --> W["Wechselrichter"]
```

## Du brauchst

- [ ] einen **dynamischen Stromtarif**. Mit festem Tarif spart die Steuerung nichts. Rechnet EOS mit
  dem Börsenpreis, während du einen festen Preis zahlst, lädt es auf deine Kosten aus dem Netz.
- [ ] [Schritt 1](eos-installieren.md) erledigt, mit EOS als **Home-Assistant-Add-on**. Mit Docker
  geht dieser Weg nicht, nimm dann [Node-RED](akku-nodered.md).
- [ ] [Schritt 2](preise-eintragen.md) erledigt
- [ ] deinen Wechselrichter in Home Assistant eingebunden: Der Ladestand ist als Sensor da, und du
  kannst das Netzladen von dort schalten. Das gehört nicht zu den 2 Stunden. Wie es geht, steht unter
  [Wechselrichter in Home Assistant einbinden](wechselrichter-einbinden.md), mit eigenen Anleitungen
  für [Deye](deye-einbinden.md) und das
  [Balkonkraftwerk mit Speicher](balkonkraftwerk-einbinden.md).

Lies vorher [Risiko und Rückweg](#requirements-risk).

## 1. Ladestand für EOS umrechnen

EOS erwartet den Ladestand als Wert von 0 bis 1, also `0.85` statt 85 %. Dein Wechselrichter liefert
meist Prozent. Den Namen des Sensors findest du unter *Einstellungen → Geräte & Dienste → Entitäten*:
Such nach „SoC“ oder „Batterie“. Hier heißt er `sensor.battery_soc`, beim Deye mit Solarman meist
`sensor.inverter_battery`.

Lege einen Helfer an, der umrechnet: *Einstellungen → Geräte & Dienste*, Reiter *Helfer*, dann
*Helfer erstellen*. Tipp „Template“ ins Suchfeld, wähle *Template* und in der Liste *Sensor* (weit
unten). Als Name `Battery1 SoC Factor`, im Feld *Zustand*:

```text
{{ states('sensor.battery_soc') | float / 100 }}
```

Ersetze darin `sensor.battery_soc` durch den Namen deines Sensors. Die übrigen Felder bleiben leer.
Bestätige mit *OK* und auf der nächsten Seite mit *Fertigstellen*.

![Home Assistant: Sensor-Template mit Name und Zustand ausgefüllt](bilder/ha-helfer-template-sensor-ausgefuellt.png)

**So sieht es richtig aus:** In Home Assistant gibt es `sensor.battery1_soc_factor` mit einem Wert
zwischen 0 und 1. Fällt der Sensor deines Wechselrichters aus, zeigt der Helfer „unbekannt“. Das ist
gewollt: EOS bekommt dann keinen falschen Wert.

Wer lieber YAML schreibt, findet denselben Sensor im Setup von EOS auf der Seite **Home Assistant**.

## 2. Adapter einschalten

Im Menü **Setup** von EOS, Seite **Measurements**: Wähle in `adapter.provider` den Eintrag
`HomeAssistant`.

## 3. Sensoren und Befehle zuordnen

Im Menü **Setup**, Seite **Home Assistant**:

| Karte | Was du einträgst |
| --- | --- |
| `adapter.homeassistant.device_measurement_entity_ids` | Name `battery1-soc-factor`, Wert `sensor.battery1_soc_factor` |
| `adapter.homeassistant.device_instruction_entity_ids` | `sensor.eos_battery1` |

`battery1` ist der Name deines Akkus aus [Schritt 1](eos-installieren.md). Der Name mit Bindestrichen
gehört EOS, der mit Unterstrichen Home Assistant. `sensor.eos_battery1` tippst du nicht ein: Die Karte
bietet ihn zur Auswahl an, sobald EOS einen Plan gerechnet hat. Fehlt er, warte fünf Minuten bis zum
nächsten Planlauf.

## 4. Einen Tag zuschauen

Nach dem nächsten Planlauf gibt es in Home Assistant `sensor.eos_battery1`. Du findest ihn unter
*Einstellungen → Geräte & Dienste → Entitäten*: Tipp „eos_battery1“ ins Suchfeld, in der Liste heißt
er „eos battery1“. Ein Klick darauf zeigt den Verlauf. Sein Zustand ist die Betriebsart, klein
geschrieben:

| Zustand | Bedeutung |
| --- | --- |
| `self_consumption` | normaler Eigenverbrauch: Der Akku lädt aus PV und versorgt das Haus. |
| `non_export` | Akku halten: Er lädt aus PV-Überschuss, entlädt aber nicht. |
| `forced_charge` | aus dem Netz laden |

EOS schreibt den Sensor nach jedem Planlauf, also alle fünf Minuten. Ein Wechsel kommt deshalb bis zu
fünf Minuten nach der vollen Stunde an.

![Home Assistant: Verlauf von sensor.eos_battery1 mit wechselnden Betriebsarten](bilder/ha-verlauf-eos-battery1.png)

Schau dir einen Tag lang an, was EOS vorgibt, bevor du etwas schaltest. Im Menü **Plan** von EOS
beginnt der Plan jetzt mit deinem echten Ladestand.

## 5. Automation anlegen

Die Automation reagiert auf `sensor.eos_battery1` und stellt den Wechselrichter um. Öffne
*Einstellungen → Automatisierungen & Szenen → Automation erstellen → Neue Automation erstellen*, dann
oben rechts *⋮ → In YAML bearbeiten*. Dort steht schon ein Gerüst: Markiere alles, ersetze es durch
den Text der Automation und klick unten rechts auf *Speichern*.

![Home Assistant: Menü mit dem Eintrag „In YAML bearbeiten“](bilder/ha-automation-yaml-menue.png)

**Welcher Text?** Für zwei Geräte steht er fertig da, nimm ihn statt des Beispiels unten:
[Automation für Deye](#inverter-ha-deye-automation) und
[Automation für den Marstek Venus](#inverter-ha-marstek-automation). Für alle anderen Geräte passt du
dieses Beispiel an:

```yaml
alias: "EOS battery1 instruction"
mode: restart
triggers:
  - trigger: state
    entity_id: sensor.eos_battery1
    to: null
actions:
  - choose:
      - conditions: "{{ is_state('sensor.eos_battery1', 'forced_charge') }}"
        sequence:
          - action: select.select_option
            target:
              entity_id: select.inverter_battery_mode
            data:
              option: "Charge from grid"
    default:
      - action: select.select_option
        target:
          entity_id: select.inverter_battery_mode
        data:
          option: "Self consumption"
```

Ersetze `select.inverter_battery_mode` und die beiden Optionen durch die Namen deines Wechselrichters.
Du hast sie beim [Einbinden](wechselrichter-einbinden.md) aufgeschrieben. Hat dein Wechselrichter
keine solche Auswahl, sondern Schalter oder Aktionen, tauschst du die beiden Blöcke unter `sequence`
und `default` aus. Wie Automationen aufgebaut sind, erklärt
[Home Assistant](https://www.home-assistant.io/docs/automation/basics/) (englisch).

- **Akku halten:** Kann dein Wechselrichter das, ergänzt du einen Zweig für `non_export`. Ohne ihn
  entlädt der Akku auch dann, wenn EOS ihn aufsparen will. Die Deye-Automation hat ihn schon.
- **Wie oft:** Die Automation schreibt nur, wenn EOS die Betriebsart wechselt, also einige Male am
  Tag.
- **Ladeleistung:** EOS plant das Netzladen in Stufen von 10 bis 100 % deiner Ladeleistung und meldet
  die Stufe am Sensor als `operation_mode_factor` (0 bis 1). Das Beispiel lädt immer mit dem, was am
  Wechselrichter eingestellt ist, also oft mehr als geplant. Die Automationen für Deye und Marstek
  setzen die Stufe um.
- **Schalter statt Auswahl:** Bei Fronius zum Beispiel ersetzt du `select.select_option` durch
  `switch.turn_on` (im Zweig `forced_charge`) und `switch.turn_off` (unter `default`), jeweils mit dem
  Schalter `Battery grid charging` als `entity_id` und ohne `data`.
- **`mode: restart`:** Kommt ein neuer Befehl, während die Automation noch schreibt, fängt sie neu an.
  Ohne diese Zeile ginge der neue Befehl bei einem langsamen Gerät verloren.
- **Ausschalten:** In der Liste der Automatisierungen kannst du die Automation jederzeit abschalten.

<!-- TODO: Rückfall auf Eigenverbrauch, wenn sensor.eos_battery1 zu alt ist; fertige Dateien unter
examples/akku-homeassistant/, im CI prüfen. -->

(tutorial-battery-ha-check)=

## 6. Prüfen

- `sensor.eos_battery1` wechselt, und der Wechselrichter folgt.
- Im Menü **Setup** zeigen die Seiten Measurements und Home Assistant einen Haken.

## Klappt nicht?

- **Plan beginnt mit leerem Akku:** EOS bekommt den Ladestand nicht. Prüfe den Helfer und den Namen
  `battery1-soc-factor`.
- **`sensor.eos_battery1` fehlt in Home Assistant:** Er ist in `device_instruction_entity_ids` nicht
  ausgewählt, oder seit der Auswahl gab es noch keinen Planlauf.
- **Warnzeichen bei Home Assistant:** EOS läuft nicht als Add-on. Der Adapter geht dann nicht.
- **Wechselrichter bleibt beim Laden hängen:** Schlägt ein Planlauf fehl, bleibt der letzte Befehl
  stehen, siehe [Risiko und Rückweg](#requirements-risk).

- **Nach einem Neustart von Home Assistant fehlt `sensor.eos_battery1`:** Er erscheint wieder, sobald
  EOS den nächsten Plan schreibt, also nach bis zu fünf Minuten. Der Wechselrichter behält bis dahin
  die letzte Einstellung.

<!-- TODO: weitere Fehler aus Forum und Neulingstest. -->

## Weiter mit

Du hast den Einstieg geschafft. E-Auto, Haushaltsgeräte und Wärmepumpe folgen, siehe
[alle Schritte](anleitungen.md).
