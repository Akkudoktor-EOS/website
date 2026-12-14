% SPDX-License-Identifier: Apache-2.0
(tutorial-battery-nodered-page)=

# Akku steuern mit Node-RED

**Einstieg, Schritt 3 von 3** · [alle Schritte](anleitungen.md)

**Am Ende** schickt ein Node-RED-Flow den Ladestand deines Akkus an EOS, empfängt nach jedem Lauf,
was der Akku tun soll, und stellt deinen Wechselrichter danach ein.

**Dauer:** etwa 3 Stunden · **Schwierigkeit:** mittel · Ein Wort unklar? Siehe [Begriffe](#terms-page).

**Noch in Arbeit:** Die Schritte stehen, der fertige Beispiel-Flow und Screenshots fehlen noch.
Bis dahin hilft das [Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<!-- ENTWURF: Beispiel-Flow und Screenshots fehlen. Vor Veröffentlichung im Neulingstest prüfen. -->

```mermaid
flowchart LR
    W["Wechselrichter, Zähler"] --> NR["Node-RED"]
    NR -- "Messwerte" --> EOS["EOS<br/>rechnet den Plan"]
    EOS -- "Gerätebefehle" --> NR
    NR --> W
```

## Du brauchst

- [ ] einen **dynamischen Stromtarif**. Mit festem Tarif spart die Steuerung nichts.
- [ ] [Schritt 1](eos-installieren.md) und [Schritt 2](preise-eintragen.md) erledigt
- [ ] eine laufende Node-RED-Instanz, die EOS im Netz erreicht
- [ ] einen Weg von Node-RED zu deinem Wechselrichter, zum Beispiel per Modbus oder MQTT, der die
  Betriebsart setzen kann. Beim Deye geht das mit SolarAssistant, siehe
  [andere Wege zum Deye](#inverter-ha-deye-other).
- [ ] den Ladestand deines Akkus als Wert in Node-RED

Lies vorher [Risiko und Rückweg](#requirements-risk).

## 1. Adapter einschalten

Im Menü **Setup** von EOS, Seite **Measurements**: Wähle in `adapter.provider` den Eintrag `NodeRED`
und trage in `adapter.nodered.host` und `adapter.nodered.port` Adresse und Port deines Node-RED ein.
Mehr dazu unter [Node-RED-Adapter](#adapter-nodered-page).

## 2. Zwei Knoten für EOS anlegen

Ein fertiger Beispiel-Flow fehlt noch. EOS ruft in Node-RED zwei Adressen auf, für jede brauchst du
einen Knoten *http in* und dahinter einen Knoten *http response*:

| Wann | Methode und Adresse | Was dein Flow tut |
| --- | --- | --- |
| vor jedem Planlauf | `GET /eos/data_aquisition` | mit einem leeren JSON-Objekt `{}` antworten |
| nach jedem Planlauf | `POST /eos/control_dispatch` | Befehl lesen, antworten, Wechselrichter stellen |

Die Schreibweise `data_aquisition` ohne „c“ ist richtig, so ruft EOS die Adresse auf. Antwortet ein
Knoten nicht innerhalb von 5 Sekunden, meldet EOS einen Fehler.

<!-- TODO: Beispiel-Flow als examples/akku-nodered/flow.json ablegen (Grundlage: ein bewährter Live-Flow,
ohne Zugangsdaten), im CI parsen und hier einbinden, dazu ein Bild des Flows. -->

## 3. Ladestand senden

Der Flow schickt den Ladestand jede Minute an EOS, als Wert von 0 bis 1 (`0.55` statt 55 %).
`battery1` ist der Name deines Akkus aus [Schritt 1](eos-installieren.md), ohne diesen Akku lehnt
EOS den Wert ab:

```text
PUT http://<adresse-von-eos>:8503/v1/measurement/value
    ?datetime=<jetzt>&key=battery1-soc-factor&value=0.55
```

Das ist eine einzige Adresse ohne Zeilenumbruch. Für `<jetzt>` setzt der Flow bei jedem Senden die
aktuelle Zeit ein, zum Beispiel
`2026-01-31T12:00:00`. Ist der letzte Wert älter als fünf Minuten, rechnet EOS mit leerem Akku.

Mehr dazu unter [Messwerte](#measurement-page).

## 4. Befehle empfangen und schalten

Nach jedem erfolgreichen Lauf schickt EOS an `/eos/control_dispatch` die Betriebsart für den
aktuellen Zeitabschnitt:

```json
{"battery1_op_mode": "FORCED_CHARGE", "battery1_op_factor": 0.5}
```

`battery1_op_factor` ist beim Netzladen der Anteil deiner Ladeleistung, hier die Hälfte. Der Flow
übersetzt beides in den Befehl für deinen Wechselrichter.

## 5. Prüfen

- Der Knoten für `/eos/control_dispatch` empfängt nach jedem Lauf eine Nachricht, und der Wechselrichter
  folgt der Betriebsart.
- Der Plan ist aktuell. Nach einem fehlgeschlagenen Lauf schickt EOS keine neuen Befehle, die alten
  bleiben stehen, siehe [Risiko und Rückweg](#requirements-risk).

## Klappt nicht?

- **EOS erreicht Node-RED nicht:** Host oder Port falsch, oder Node-RED läuft in einem anderen Netz
  als EOS.
- **Plan beginnt mit leerem Akku:** Der Ladestand kommt nicht an, ist älter als ein paar Minuten oder
  steht in Prozent statt als Wert von 0 bis 1.
- **Flow folgt einem alten Befehl:** Ein Lauf ist fehlgeschlagen. Der Flow braucht einen Rückfall auf
  Eigenverbrauch, siehe [Risiko und Rückweg](#requirements-risk).

<!-- TODO: weitere Fehler aus Forum und Neulingstest. -->

## Weiter mit

Du hast den Einstieg geschafft. E-Auto, Haushaltsgeräte und Wärmepumpe folgen, siehe
[alle Schritte](anleitungen.md).
