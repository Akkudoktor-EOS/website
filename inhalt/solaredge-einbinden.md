% SPDX-License-Identifier: Apache-2.0
(inverter-solaredge-page)=

# SolarEdge einbinden

Home Assistant liest den Wechselrichter über das Heimnetz, die Energiezentrale holt sich die Werte dort ab.

<div class="steckbrief">

- **Am Ende** kennt EOS die Leistung deiner Solaranlage. Mit einem Akku von SolarEdge kann EOS ihn auch steuern.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** Home Assistant ab 2026.10 und den Wechselrichter im Heimnetz, am besten per Netzwerkkabel. Mit
  Akku dazu die Energiezentrale **ab 1.4.0**

</div>

## Geht es mit deinem Gerät?

| Deine Anlage | Mitlesen | Akku steuern |
| --- | --- | --- |
| ohne Akku | <span class="stand halb">kurz getestet</span> an einem SE7K, nachts ohne Sonne | kein Akku, nichts zu steuern |
| mit Akku | <span class="stand halb">kurz getestet</span> an einem SE10K mit *SolarEdge Home Battery* | <span class="stand halb">kurz getestet</span> an einem SE10K, rund 40 Minuten |

Der tägliche Betrieb mit EOS ist mit Akku noch nicht erprobt. Weitere Modelle nennt die
[Anleitung von Home Assistant](https://www.home-assistant.io/integrations/solaredge_modbus/).

## 1. Am Gerät vorbereiten

**Achtung:** Der Wechselrichter im Test ließ nur **eine** Modbus-Verbindung zu. Liest schon ein anderes Programm mit,
zum Beispiel evcc oder FHEM, schalt die Verbindung dort ab. Sonst fällt eines von beiden aus.

Schalt am Wechselrichter *Modbus TCP* ein. Hat er **kein Display**, brauchst du dafür weder App noch Installateur:

<div class="handlungen">

1. Schieb den roten Schalter am Wechselrichter für **weniger als fünf Sekunden** auf **P** und lass ihn los. Der
   Wechselrichter öffnet ein eigenes WLAN.
2. Verbinde Handy oder Laptop mit diesem WLAN. Name und Passwort stehen auf dem Aufkleber am Gerät.
3. Öffne im Browser `http://172.16.0.1`.
4. Geh auf **Site Communication** und schalt **Modbus (TCP)** ein. Der Port ist meist 1502.
5. Wechsle zurück in dein eigenes WLAN.
6. Stell in deinem Router ein, dass der Wechselrichter immer dieselbe IP-Adresse bekommt.

</div>

Hat dein Wechselrichter ein **Display**, geht es über die Tasten am Gerät. Die Schritte stehen in der
[Anleitung von Home Assistant](https://www.home-assistant.io/integrations/solaredge_modbus/#prerequisites).

## 2. In Home Assistant einbinden

<div class="handlungen">

1. Öffne *Einstellungen → Geräte & Dienste → Integration hinzufügen* und such **SolarEdge Modbus**. Die Integration
   *SolarEdge* ohne „Modbus“ ist eine andere, sie holt die Werte aus dem Internet.
2. Wähl **Modbus TCP**.
3. Trag bei **Host** die IP-Adresse des Wechselrichters ein. Der **Port** 1502 ist schon ausgefüllt.
4. Bestätige.

</div>

**So sieht es richtig aus:** Home Assistant zeigt ein Gerät mit deinem Modell, zum Beispiel „SolarEdge SE7K“, und den
Sensor **Leistung**. Nachts steht dort 0 W und beim **Status** „Ruhezustand“.

## 3. In der Energiezentrale anlegen

### Ohne Akku am SolarEdge

Das gilt auch, wenn dein Akku an einem anderen Gerät hängt.

<div class="handlungen">

1. Leg das Gerät als **PV-Wechselrichter** an und wähl **Anderer Wechselrichter über Home Assistant**.
2. Gib ihm einen Namen.
3. Wähl bei **PV-Leistung** und bei **Aktuelle Leistung des Wechselrichters** beide Male den Sensor **Leistung** deines
   SolarEdge. Die Energiezentrale schlägt hier nichts vor.

</div>

### Mit Akku am SolarEdge (ab 1.4.0)

<div class="handlungen">

1. Leg das Gerät als **Speicher** an und wähl als Hersteller **SolarEdge**.
2. Prüf die vorgeschlagenen Messwerte: **Ladestand** ist der *Energiezustand* des Akkus, **Leistung des Speichers** die
   *DC-Leistung* des Akkus, nicht die des Wechselrichters.
3. Trag die höchste Lade- und Entladeleistung aus dem Datenblatt ein.

</div>

## 4. Wenn EOS den Akku steuern soll

Schau erst ein, zwei Tage zu, wie in [Schritt 3](steuerung-einschalten.md) beschrieben. Dann:

- **Nur eine Steuerung:** Kein anderes Programm darf den Akku gleichzeitig steuern.
- **Laden aus dem Netz:** EOS kann das nur, wenn der Wechselrichter es erlaubt. In Home Assistant heißt die
  Einstellung **Speicher AC-Laderichtlinie**. Die Energiezentrale ändert sie nicht.
- Weiter bei [Schritt 3, Abschnitt Akku](#tutorial-control-battery).

## Klappt nicht?

- **„Verbindung fehlgeschlagen“:** *Modbus TCP* ist noch aus, die Adresse stimmt nicht, oder ein anderes Programm hält
  die Verbindung. Ältere Geräte mit Display nutzen teils den Port 502.
- **Ging erst und dann nicht mehr:** Prüf, ob *Modbus TCP* noch an ist. Ein Update oder ein Besuch des Installateurs
  kann es ausschalten.
- **Der Akku fehlt in Home Assistant:** Manche Geräte geben ihn über Modbus nicht heraus. Mehr dazu in der
  [Anleitung von Home Assistant](https://www.home-assistant.io/integrations/solaredge_modbus/#troubleshooting).

Läuft dein SolarEdge mit EOS? Schreib Modell, Firmware und Akku ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), auch ein kurzes „läuft“ hilft. Lass
Seriennummer und Passwörter weg, auch auf Bildern.
