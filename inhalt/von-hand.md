% SPDX-License-Identifier: Apache-2.0
(manual-page)=

# EOS von Hand einrichten

Für alle ohne Home Assistant, zum Beispiel mit ioBroker, und für alle, die lieber selbst einstellen und
schalten. Leichter geht es mit der Energiezentrale, [in drei Schritten](#einrichten).

<ol class="weg">
<li><strong><a href="{{seite:eos-installieren#install-docker}}">EOS installieren</a></strong>
Mit Docker auf einem kleinen Rechner, oder als App in Home Assistant. Etwa 15 Minuten.</li>
<li><strong><a href="{{seite:eos-selbst-einrichten}}">Werte von Hand eintragen</a></strong>
Alle Daten deiner Anlage im Dashboard von EOS. Danach siehst du deinen ersten Plan. Etwa 30 Minuten.</li>
<li><strong><a href="{{seite:preise-eintragen}}">Strompreis und Gebühren eintragen</a></strong>
Nur mit dynamischem Tarif, damit die Kosten im Plan stimmen. Etwa 15 Minuten.</li>
<li><strong>Akku steuern, auf einem dieser Wege</strong>
Nimm nur einen: Zwei Steuerungen am selben Akku stören sich.
<ul class="karten">
<li><a class="karte" href="{{seite:akku-nodered}}">{{icon:werkzeug}}<strong>Mit Node-RED</strong><span>Geht auch ohne Home Assistant. Die Anleitung ist noch in Arbeit.</span></a></li>
<li><a class="karte" href="{{seite:akku-homeassistant}}">{{icon:haus}}<strong>Mit eigener Automation</strong><span>In Home Assistant, mit eigenem YAML. Noch nicht am Gerät getestet.</span></a></li>
</ul></li>
</ol>

<details class="mehr">
<summary>Was haben andere selbst angebunden?</summary>

Diese Beispiele nutzen eigene Lösungen. Den Stand der Energiezentrale findest du in der [Geräteliste](geraete.md).

- E3/DC mit [eos-ha-bridge](https://github.com/blockwatcher/eos-ha-bridge)
- SigenStor mit Wattpilot und Tesla Model S, noch ohne Langzeittest
- Zwei Marstek Venus E 3.0 und eine per MQTT gesteuerte openWB 1.9

</details>

(inverter-ha-ready)=

## Andere Programme mit EOS

- **[EOS connect](https://github.com/ohAnd/EOS_connect):** ein eigenes Programm, auch als App für Home
  Assistant. Es holt die Daten aus Home Assistant oder openHAB, lässt EOS rechnen und steuert Fronius
  GEN24 und Victron direkt, andere Wechselrichter über Home Assistant oder evcc.
- **[evcc](https://docs.evcc.io/de/features/battery):** steuert die Hausbatterie vieler Wechselrichter
  selbst, auch beim Deye. An EOS kommt es über EOS connect.
- **Eigene Software:** Alles, was EOS kann, geht auch über seine [Schnittstelle](#server-api-page).
