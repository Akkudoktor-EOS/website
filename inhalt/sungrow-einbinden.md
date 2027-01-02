% SPDX-License-Identifier: Apache-2.0
(inverter-sungrow-page)=

# Sungrow einbinden

**Entwurf zum Gegenlesen:** Diese Seite ist noch nicht freigegeben. Die Energiezentrale 1.4.0 ist noch nicht erschienen.

Die Energiezentrale spricht Sungrow-Hybridwechselrichter direkt über das Heimnetz an. EOS kann mitlesen und auf
Wunsch den Akku steuern.

<div class="steckbrief">

- **Am Ende** kennt EOS Ladestand und Leistung deiner Anlage und kann den Akku steuern, wenn du es erlaubst.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** die Energiezentrale **ab 1.4.0** und den Wechselrichter im Heimnetz, am besten per Netzwerkkabel

</div>

## Geht es mit deinem Gerät?

| Dein Gerät | Stand |
| --- | --- |
| SH10RT-20, Netzwerkkabel direkt am Wechselrichter | <span class="stand halb">kurz getestet</span> mit Akku von Pylontech: mitlesen, aus dem Netz laden, Entladen sperren |
| Andere Hybridwechselrichter der Reihen SH und MG | <span class="stand offen">nur simuliert</span> |
| Anschluss über den Stick WiNet-S | <span class="stand offen">nur simuliert</span> |
| Wechselrichter ohne Akku (Reihe SG) | <span class="stand nein">geht so nicht</span> |
| Mehrere Wechselrichter im Verbund | <span class="stand nein">geht so nicht</span> |

**Nicht möglich:** Aus dem Akku ins Netz einspeisen und die Einspeisung sperren kann EOS beim Sungrow nicht.

**Noch nicht Klick für Klick durchgespielt:** Einzelne Schritte können bei dir etwas anders aussehen.

## 1. Am Gerät vorbereiten

<div class="handlungen">

1. Verbinde den Wechselrichter mit deinem Heimnetz. Nimm möglichst den **LAN-Anschluss am Wechselrichter**
   selbst. Der Stick WiNet-S zeigt neue Werte laut Berichten von Nutzern manchmal erst nach Minuten.
2. Nur mit WiNet-S: Dort ist *Modbus TCP* ab Werk aus. Laut der
   [Sungrow-Integration für Home Assistant](https://github.com/mkaiser/Sungrow-SHx-Inverter-Modbus-Home-Assistant)
   schaltest du es auf der Webseite des Sticks unter **System → Forwarding Configuration** ein.
3. Stell in deinem Router ein, dass der Wechselrichter immer dieselbe IP-Adresse bekommt, und schreib sie auf.

</div>

(inverter-sungrow-proxy)=

### Liest schon ein anderes Programm mit?

Zum Beispiel evcc oder die Sungrow-Vorlage von mkaiser. Im Test mit dieser Vorlage brachen die Verbindungen beider
Programme häufig ab, auch am LAN-Anschluss. Geholfen hat ein *Modbus-Proxy*. Das ist ein kleines Programm, das die Anfragen
aller anderen sammelt, im Test die App [ha-modbusproxy](https://github.com/Akulatraxas/ha-modbusproxy) für Home
Assistant.

Trag dann in allen Programmen die Adresse des Proxys ein, nicht die des Wechselrichters. Der Proxy muss nach einem
Neustart von selbst wieder anlaufen. **Steuern** darf den Akku trotzdem nur ein Programm.

## 2. In der Energiezentrale anlegen

Leg das Gerät als **Speicher** an und wähl als Hersteller **Sungrow**. Trag die Adresse ein. Größe und Leistung des
Akkus liest die Energiezentrale dann selbst aus. Den Port änderst du nur für einen Modbus-Proxy, er steht unter
**Erweitert**.

Vergleich danach die Leistungen mit der Sungrow-App. Beim **Ladestand** darf es einen Unterschied geben: Hast du am
Wechselrichter eine Untergrenze von 5 % eingestellt, zeigt die App dort 0 % und EOS 5 %.

(inverter-sungrow-control)=

## 3. Wenn EOS steuern soll

Ab Werk liest die Energiezentrale nur. Schau erst ein, zwei Tage zu, wie in
[Schritt 3](steuerung-einschalten.md) beschrieben. Dann:

<div class="handlungen">

1. Schreib auf, welche größte Lade- und Entladeleistung am Wechselrichter eingestellt ist.
2. Schalt andere Steuerungen für den Akku aus, zum Beispiel in evcc oder eigene Automationen.
3. Öffne *Geräte & Dienste → EOS Energiezentrale*, beim Speicher das **Zahnrad**, dann **Steuerung** und
   **EOS darf steuern**. Damit darf EOS das Laden und Entladen begrenzen.
4. Lass **Laden aus dem Netz möglich** zuerst aus. Schalt es nur ein, wenn EOS den Akku auch mit billigem
   Netzstrom laden soll.
5. Weiter bei [Schritt 3, Abschnitt Akku](#tutorial-control-battery), ab Punkt 6.

</div>

**Achtung:** Fällt Home Assistant aus, während EOS das Entladen sperrt, **bleibt der Akku gesperrt**. Er versorgt das
Haus erst wieder, wenn Home Assistant läuft oder du die Entladeleistung in der Sungrow-App zurückstellst.

Lädt der Akku beim Ausfall gerade aus dem Netz, soll der Wechselrichter das nach etwa einer Minute selbst beenden.
Am echten Gerät ist das mit der Energiezentrale noch nicht geprüft.

**Vor Änderungen die Steuerung ausschalten:**

- **Neue IP-Adresse:** Sonst kennt die Energiezentrale deine ursprünglichen Leistungsgrenzen nicht mehr.
- **Leistungsgrenze in der Sungrow-App ändern:** Warte nach dem Ausschalten acht Minuten, mit WiNet-S besser dreißig.
  Home Assistant muss dabei laufen. Sonst stellt die Energiezentrale den alten Wert wieder ein.

## Läuft dein Gerät? Schreib es ins Forum

Am meisten fehlen Erfahrungen mit **WiNet-S** und mit **anderen Modellen** als dem SH10RT-20. Auch ein kurzes „läuft“
hilft, genauso wie „geht nicht“. Schreib ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85):

- **Gerät:** genaues Modell, Firmware und Akku, dazu LAN-Anschluss oder WiNet-S
- **Energiezentrale:** welche Version
- **Mitlesen:** Passen die Leistungen zur Sungrow-App?
- **Steuern**, falls du es ausprobiert hast: Was hat geklappt, was nicht?

Lass Seriennummer, Adresse und Passwörter weg, auch auf Bildern.

## Klappt nicht?

- **Keine Verbindung:** Stimmt die Adresse? Ist beim WiNet-S *Modbus TCP* eingeschaltet? Läuft der Modbus-Proxy, falls
  du einen hast?
- **Die Verbindung bricht immer wieder ab:** Meist fragt noch ein anderes Programm den Wechselrichter ab, siehe
  [Liest schon ein anderes Programm mit?](#inverter-sungrow-proxy)
- **Netz und Hausverbrauch fehlen:** Öffne *Geräte & Dienste → EOS Energiezentrale*, beim Speicher das
  **Zahnrad**, dann **Messwerte**. Klapp *Erweitert: Werte vom Speicher-Wechselrichter* auf und schalt **Misst den
  Netzanschluss** ein. Das geht nur, wenn am Wechselrichter ein Netzzähler hängt.
- **Der Akku lädt nicht aus dem Netz:** Die Energiezentrale versucht es nach 15 Minuten neu, nach drei Fehlversuchen
  alle sechs Stunden. Das kann nachts vorkommen, wenn der Akku leer ist und der Wechselrichter ruht.
- **Die Steuerung schaltet sich ab:** Prüf, ob noch ein anderes Programm den Akku steuert. Nimm nur eines.
