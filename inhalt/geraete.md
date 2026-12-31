% SPDX-License-Identifier: Apache-2.0
(devices-page)=

# Welche Geräte gehen mit EOS?

Planen geht mit fast allem, was Home Assistant kennt. Fürs Steuern zählt, wie weit dein Gerät erprobt
ist. **Klick auf dein Gerät**, dann kommst du zur Anleitung.

<ul class="legende">
<li><span class="stand gut">erprobt</span> an einer echten Anlage bestätigt</li>
<li><span class="stand halb">im Praxistest</span> läuft gerade bei den ersten Nutzern</li>
<li><span class="stand halb">kurz getestet</span> am echten Gerät geprüft, aber noch nicht im Alltag</li>
<li><span class="stand offen">nur simuliert</span> bisher nur an nachgebauten Geräten getestet</li>
<li><span class="stand nein">nur planen</span> EOS plant es mit ein, schaltet es aber nicht</li>
</ul>

Die Listen gelten für die aktuelle Version der EOS Energiezentrale, das ist die
[Vorabversion 1.4.0rc3](#devices-beta). Ein **\*** heißt: kommt erst mit 1.4.0.

## Wechselrichter mit Akku

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| [Fronius GEN24](wechselrichter-einbinden.md) | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, am Gerät *Modbus TCP* einschalten |
| [Victron GX](wechselrichter-einbinden.md) | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, am Gerät *Modbus TCP* einschalten und zum Steuern [das Schreiben erlauben](#inverter-ha-write). Multi RS lässt sich noch nicht steuern |
| [Deye Hybrid mit SolarAssistant](#inverter-ha-deye-sa) | <span class="stand gut">erprobt</span> | läuft an einem Deye 12K mit selbst gebautem Akku |
| [Huawei SUN2000 mit LUNA2000](wechselrichter-einbinden.md) | <span class="stand halb">im Praxistest</span> | schreibt beim Laden aus dem Netz sehr oft an den Wechselrichter |
| [SMA STP SE](sma-einbinden.md) \* | <span class="stand halb">im Praxistest</span> | direkt über das Heimnetz, am Gerät *Modbus TCP* einschalten |
| [SolarEdge mit Akku](solaredge-einbinden.md) \* | <span class="stand halb">kurz getestet</span> | geprüft an einem SE10K, über die Integration *SolarEdge Modbus* aus Home Assistant |
| [SMA Sunny Boy Storage](sma-einbinden.md) \* | <span class="stand offen">nur simuliert</span> | sollte gehen, ist aber an keinem echten Gerät geprüft |
| [Deye Hybrid mit Modbus-Gateway](#inverter-ha-deye-other) | <span class="stand offen">nur simuliert</span> | das Gateway hängt per Kabel am Wechselrichter |
| [Andere Speicher](wechselrichter-einbinden.md) | <span class="stand offen">nur simuliert</span> | über Home Assistant, wenn dort Betriebsart, Lade- und Entladegrenze einstellbar sind |
| [Andere SMA-Geräte](sma-einbinden.md) | <span class="stand nein">nur planen</span> | welche, steht in der Anleitung |

## E-Auto und Wallbox

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| [go-e](wallbox-einbinden.md) | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, vorher in der go-e-App die *lokale HTTP-API v2* einschalten |
| [NRGkick Gen2](wallbox-einbinden.md) | <span class="stand gut">erprobt</span> | direkt über das Heimnetz, vorher in der NRGkick-App die *lokale JSON-API* einschalten |
| [openWB](openwb-einbinden.md) | <span class="stand gut">erprobt</span> | ab openWB-Software 2.4, über Home Assistant mit *openwb2mqtt* und einem selbst angelegten Schalter |
| [Ladeziegel an einer schaltbaren Steckdose](ladeziegel-einbinden.md) | <span class="stand gut">erprobt</span> | nur an oder aus, braucht einen Schalter für hohen Dauerstrom |
| [WARP Charger](warp-einbinden.md) | <span class="stand halb">kurz getestet</span> | geprüft an einem WARP3 Charger Pro, über Home Assistant mit *MQTT* und ein paar selbst angelegten Einträgen |
| [Shelly EV Charger](shelly-einbinden.md) \* | <span class="stand halb">kurz getestet</span> | über Home Assistant, braucht einen Helfer für die Phasen |
| [Wallbox mit OCPP](wallbox-einbinden.md) | <span class="stand offen">nur simuliert</span> | OCPP ist eine gemeinsame Sprache vieler Wallboxen |
| [Andere Wallbox](wallbox-einbinden.md) | <span class="stand offen">nur simuliert</span> | über Home Assistant |

## Balkonkraftwerk mit Speicher

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| [Marstek, Zendure, Anker und andere](balkonkraftwerk-einbinden.md) | <span class="stand nein">noch nicht getestet</span> | lohnt sich am ehesten, wenn der Speicher aus dem Netz laden kann |

## Haushaltsgeräte

| Gerät | Steuern | Gut zu wissen |
| --- | --- | --- |
| [Bosch, Siemens und andere mit Home Connect](haushaltsgeraete-einbinden.md) | <span class="stand gut">erprobt</span> | EOS startet das Gerät selbst, am Gerät muss der Fernstart an sein |
| [Gerät an einer schaltbaren Steckdose](haushaltsgeraete-einbinden.md) | <span class="stand offen">nur simuliert</span> | muss von selbst weiterlaufen, wenn wieder Strom da ist |
| [Gerät, das Home Assistant per Taste starten kann](haushaltsgeraete-einbinden.md) | <span class="stand offen">nur simuliert</span> | die Energiezentrale drückt die Taste zur geplanten Zeit |

## Wärmepumpe und Klimagerät

EOS steuert bereits eine Panasonic-Wärmepumpe. Wie schnell ein Haus auskühlt,
testet das Team noch an wenigen Anlagen. Eine Anleitung gibt es noch nicht.

Du möchtest mittesten? Nenne im [Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85)
dein Modell, die verfügbaren Messwerte und ob ein Heizstab oder eine zweite Heizung mitläuft.

(devices-beta)=

## Aktuelle Version holen

Öffne in Home Assistant *Einstellungen → Marketplace*, dort die **EOS Energiezentrale**, und wähl im Menü
**Vorabversionen einschließen**. Danach bietet Home Assistant dir 1.4.0rc3 als Update an. Eine Vorabversion ist
noch im Test. Willst du es ruhiger, warte auf die fertige Version.

## Dein Gerät fehlt?

Mehrere Speicher oder Fahrzeuge kann die Energiezentrale auch, siehe ihre
[Dokumentation](https://github.com/Akkudoktor-EOS/EOS-Energiezentrale#readme). Technische
Einzelheiten stehen in der [Geräteliste auf GitHub](https://github.com/Akkudoktor-EOS/EOS-Energiezentrale/blob/main/docs/PLUGINS.md).

**Hilf mit:** Läuft dein Gerät mit EOS, und es fehlt hier oder ist noch nicht „erprobt“? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), am besten mit Modell,
Firmware, Version der Energiezentrale und dem, was klappt oder nicht. Auch „geht nicht“ hilft.
