% SPDX-License-Identifier: Apache-2.0
(devices-page)=

# Welche Geräte gehen mit EOS?

Planen geht mit fast allem, was Home Assistant kennt. Fürs Steuern zählt, wie weit dein Gerät erprobt
ist. Die Listen gelten für die EOS Energiezentrale 1.3.0. Steht **ab 1.4.0** dabei, brauchst du die
[Vorabversion](#devices-beta).

<ul class="legende">
<li><span class="stand gut">erprobt</span> an einer echten Anlage bestätigt</li>
<li><span class="stand halb">im Praxistest</span> läuft gerade bei den ersten Nutzern</li>
<li><span class="stand halb">kurz getestet</span> am echten Gerät geprüft, aber noch nicht im Alltag</li>
<li><span class="stand offen">nur simuliert</span> bisher nur an nachgebauten Geräten getestet</li>
<li><span class="stand nein">nur planen</span> EOS plant es mit ein, schaltet es aber nicht</li>
</ul>

## Wechselrichter mit Akku

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| Fronius GEN24 | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, am Gerät *Modbus TCP* einschalten |
| Victron GX | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, am Gerät *Modbus TCP* einschalten. Multi RS lässt sich noch nicht steuern |
| Huawei SUN2000 mit LUNA2000 | <span class="stand halb">im Praxistest</span> | schreibt beim Laden aus dem Netz sehr oft an den Wechselrichter |
| Deye Hybrid mit SolarAssistant | <span class="stand gut">erprobt</span> | ab 1.4.0, läuft an einem Deye 12K mit selbst gebautem Akku, siehe [Deye](deye-einbinden.md) |
| SolarEdge mit Akku | <span class="stand halb">kurz getestet</span> | kommt mit 1.4.0, in 1.4.0rc3 noch nicht dabei. Geprüft an einem SE10K, über die Integration *SolarEdge Modbus* aus Home Assistant |
| Deye Hybrid mit Modbus-Gateway | <span class="stand offen">nur simuliert</span> | das Gateway hängt per Kabel am Wechselrichter |
| Andere Speicher | <span class="stand offen">nur simuliert</span> | über Home Assistant, wenn dort Betriebsart, Lade- und Entladegrenze einstellbar sind |
| SMA | <span class="stand nein">nur planen</span> | die Integration in Home Assistant liest nur. Direktes Steuern ist in Arbeit, erste Versuche an einem Sunny Tripower Smart Energy liefen gut |

## E-Auto und Wallbox

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| NRGkick Gen2 | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, vorher in der NRGkick-App die *lokale JSON-API* einschalten |
| go-e | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, vorher in der go-e-App die *lokale HTTP-API v2* einschalten |
| openWB | <span class="stand gut">erprobt</span> | ab Software 2.4, über Home Assistant mit *openwb2mqtt* |
| Shelly EV Charger | <span class="stand nein">nur planen</span> | Steuern ist in Arbeit, am Gerät hat es schon funktioniert |
| Wallbox mit OCPP | <span class="stand offen">nur simuliert</span> | OCPP ist eine gemeinsame Sprache vieler Wallboxen |
| Andere Wallbox oder schaltbare Steckdose | <span class="stand offen">nur simuliert</span> | über Home Assistant |

## Haushaltsgeräte

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| Gerät an einer schaltbaren Steckdose | <span class="stand offen">nur simuliert</span> | muss von selbst weiterlaufen, wenn wieder Strom da ist |
| Gerät, das Home Assistant per Taste starten kann | <span class="stand offen">nur simuliert</span> | die Energiezentrale drückt die Taste zur geplanten Zeit |
| Bosch, Siemens und andere mit Home Connect | <span class="stand gut">erprobt</span> | ab 1.4.0 startet EOS das Gerät selbst, am Gerät muss der Fernstart an sein. Mit 1.3.0 nennt es nur die beste Zeit |

## Wärmepumpe und Klimagerät

Dafür gibt es noch keine Anleitung. Große Wärmepumpen sind mit EOS noch nicht geprüft.

(devices-beta)=

## Vorabversion 1.4.0 holen

Öffne in Home Assistant *Einstellungen → Marketplace*, dort die **EOS Energiezentrale**, und wähl im Menü
**Vorabversionen einschließen**. Danach bietet Home Assistant dir die Version als Update an, sie heißt
zum Beispiel 1.4.0rc3. Eine Vorabversion ist noch im Test, und manches sieht anders aus als auf den Bildern
hier. Willst du es ruhiger, warte auf die fertige Version.

## Gerät einbinden

Damit EOS richtig plant, muss Home Assistant deine Anlage kennen. So kommt sie hinein:

<div class="weit">

<ul class="karten">
<li><a class="karte" href="{{seite:wechselrichter-einbinden}}">{{icon:sonne}}<strong>Wechselrichter einbinden</strong><span>Fronius, Huawei, Sungrow, Victron, SMA und andere</span></a></li>
<li><a class="karte" href="{{seite:deye-einbinden}}">{{icon:akku}}<strong>Deye einbinden</strong><span>Dreiphasige Hybrid-Wechselrichter mit Akku</span></a></li>
<li><a class="karte" href="{{seite:balkonkraftwerk-einbinden}}">{{icon:haus}}<strong>Balkonkraftwerk einbinden</strong><span>Mit Speicher: Marstek, Zendure, Anker und andere</span></a></li>
</ul>

</div>

Mehrere Speicher oder Fahrzeuge kann die Energiezentrale auch, siehe ihre
[Dokumentation](https://github.com/Akkudoktor-EOS/EOS-Energiezentrale#readme). Technische
Einzelheiten stehen in der [Geräteliste auf GitHub](https://github.com/Akkudoktor-EOS/EOS-Energiezentrale/blob/main/docs/PLUGINS.md).
Läuft dein Gerät mit EOS, und es fehlt hier? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).
