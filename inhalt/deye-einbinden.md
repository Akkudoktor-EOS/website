% SPDX-License-Identifier: Apache-2.0
(inverter-ha-deye)=

# Deye einbinden

Am besten geht es mit SolarAssistant. So steuert EOS einen Deye 12K mit selbst gebautem 48-V-Akku.

<div class="steckbrief">

- **Am Ende** kennt Home Assistant den Ladestand deines Akkus und die Einstellungen deines Wechselrichters.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** Home Assistant und einen Deye-Hybrid, dazu SolarAssistant oder den WLAN-Stick des
  Wechselrichters. Zum Steuern auch die aktuelle [Vorabversion](#devices-beta) der Energiezentrale

</div>

## Geht es mit deinem Gerät?

| Weg | EOS kann damit | Stand |
| --- | --- | --- |
| [SolarAssistant](#inverter-ha-deye-sa) | planen und steuern | <span class="stand gut">erprobt</span> |
| [WLAN-Stick mit Solarman](#inverter-ha-deye-solarman) | nur planen | <span class="stand nein">noch nicht getestet</span> |
| [Kabel mit Modbus-Gateway](#inverter-ha-deye-other) | planen und steuern | <span class="stand offen">nur simuliert</span> |

## 1. Am Gerät vorbereiten

(inverter-ha-deye-sa)=

### Mit SolarAssistant

[SolarAssistant](https://solar-assistant.io/) ist eine kostenpflichtige Software. Sie läuft auf einem eigenen
kleinen Rechner, der per Kabel am Wechselrichter hängt.

**Achtung:** SolarAssistant empfiehlt inzwischen eine eigene Integration für Home Assistant. Nimm für EOS trotzdem
den Weg über MQTT, wie er hier steht: Die Einstellungen aus der eigenen Integration erkennt die Energiezentrale nicht
von selbst (Stand 1.4.0rc3).

<div class="handlungen">

1. Öffne SolarAssistant im Browser und dort die Seite **Configuration**. Starte **MQTT** und schalte die
   automatische Erkennung für Home Assistant ein (*Home Assistant discovery*).
2. Klick auf derselben Seite unter **MQTT Broker** auf **Configure** und stell **Allow setting changes**
   auf *Enabled*. Ohne das kann EOS nur lesen.
3. Öffne in Home Assistant *Einstellungen → Geräte & Dienste → Integration hinzufügen* und such nach
   „MQTT“. Als Broker trägst du die IP-Adresse von SolarAssistant ein, der Port ist 1883.
4. Schreib am Wechselrichter auf, was im Zeitplan (*Time of Use*) steht: die sechs Startzeiten und die
   Werte daneben, in Volt oder Prozent. Der Zeitplan muss eingeschaltet sein, darüber steuert EOS den Akku.

</div>

**So sieht es richtig aus:** Unter *Geräte & Dienste → MQTT* steht dein Wechselrichter mit Ladestand und
Reglern für den Ladestrom.

(inverter-ha-deye-solarman)=

### Mit dem WLAN-Stick (Solarman)

Hier liest Home Assistant die Werte über den WLAN-Stick des Wechselrichters. Das geht mit dreiphasigen
Deye-Hybriden (SG04LP3 oder SG01HP3). EOS kann damit planen, die Energiezentrale kann so aber nicht
steuern.

**Noch nicht mit EOS getestet:** Die Namen der Einstellungen stammen aus den Unterlagen der Integration,
Stand Dezember 2026. Läuft es bei dir? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<div class="handlungen">

1. Installiere die Integration [Solarman](https://github.com/davidrapan/ha-solarman) unter
   *Einstellungen → Marketplace*. Steht sie dort nicht, klick auf **Über Link hinzufügen** und trag die
   Adresse `https://github.com/davidrapan/ha-solarman` ein. Starte danach Home Assistant neu.
2. Öffne *Einstellungen → Geräte & Dienste → Integration hinzufügen* und such nach „Solarman“.
3. Der Dialog „Konfiguration der Verbindung zum Wechselrichter“ fragt nach Gerätename, Host, Port und
   Profil. Meist findet die Integration den Stick selbst und füllt die Felder aus. Bleibt der Host
   leer, trag die IP-Adresse des Sticks ein; sie steht in der Geräteliste deines Routers. Der Port ist
   normalerweise 8899. Lass „Profil“ auf „Auto“: Die Integration erkennt dein Modell dann selbst.
4. Lass den Gerätenamen auf „Inverter“. Er steht vor jedem Namen, und die Beispiele hier rechnen damit.

</div>

**So sieht es richtig aus:** Unter *Einstellungen → Geräte & Dienste* steht dein Wechselrichter. Der
Sensor „Battery“ zeigt den Ladestand in Prozent, meist als `sensor.inverter_battery`.

(inverter-ha-deye-other)=

### Kabel mit Modbus-Gateway

Ein kleines Kästchen bringt die Schnittstelle des Wechselrichters ins Heimnetz. Die Energiezentrale steuert
den Deye dann direkt. Getestet haben wir das nur mit einem nachgebauten Gerät.

## 2. In der Energiezentrale anlegen

- **SolarAssistant:** Auf der Seite *Gefunden: Speicher* wählst du deinen Deye aus.
- **WLAN-Stick:** Zum Planen reicht der Ladestand aus Home Assistant. Beim Speicher bleibt **Nur anzeigen**.
- **Modbus-Gateway:** Als Adresse trägst du die des Gateways ein, nicht die des Wechselrichters.

Wie das Schritt für Schritt geht, steht in [Schritt 2](energiezentrale-einrichten.md).

(inverter-ha-deye-control)=

## 3. Wenn EOS steuern soll

Mit SolarAssistant gehst du in [Schritt 3](#tutorial-control-battery) beim Akku auf **Steuerung** und **Steuerung einrichten**.
Dort trägst du ein:

| Feld | Dein Wert |
| --- | --- |
| *Zeitfenster arbeiten mit* | was im Zeitplan steht: **Ladestand (%)**, oder **Batteriespannung (V)** bei Akkus ohne Verbindung zum Wechselrichter, etwa vielen selbst gebauten |
| *Ladeziel im Zeitfenster* | bis hierhin darf EOS aus dem Netz laden |
| *Ruhewert der anderen Fenster* | bis hierhin darf sich der Akku entladen |
| *Beginn der sechs Zeitfenster* | die sechs Startzeiten, mit Komma getrennt |

**Achtung:** Lass Ladeziel und Ruhewert bei einem 48-V-Akku nicht leer. Sonst gelten 55,2 V und 48 V, und
das passt nicht zu jedem Akku. Nimm die Werte, mit denen dein Wechselrichter jetzt arbeitet.

Stell den Speicher danach zuerst auf **Probebetrieb** (*Einstellungen → System → Gerätesteuerung*). EOS zeigt
dann nur, was es tun würde. Passt das ein, zwei Tage lang, stellst du auf **Ein**.

**Noch nicht von Anfang an durchgespielt:** An unserer Anlage hatten wir die Einstellungen schon von Hand in
Home Assistant angelegt. Dass sie von selbst erscheinen, steht so in der Anleitung von SolarAssistant.

**Lieber selbst schalten, ohne Energiezentrale?** Für den WLAN-Stick gibt es eine
[eigene Automation](akku-deye.md), für Fortgeschrittene.

## Andere Wege zum Deye

- **Node-RED mit SolarAssistant:** Du schreibst selbst über MQTT, zum Beispiel auf
  `solar_assistant/inverter_1/capacity_point_1/set`. Auch dafür muss **Allow setting changes** an sein.
- **App [Sunsynk](https://kellerza.github.io/sunsynk/) mit RS485-Adapter:** liest per Kabel jede Sekunde und
  kennt dieselben Zeitfenster.
- **evcc:** steuert die Hausbatterie des Deye selbst, siehe
  [andere Programme mit EOS](#inverter-ha-ready).

## Weitere Anleitungen

- [Anleitung der Solarman-Integration](https://github.com/davidrapan/ha-solarman/wiki) (englisch), dort
  auch die [Liste der unterstützten Geräte](https://github.com/davidrapan/ha-solarman/wiki/Supported-Devices),
  [Beispiele für Automationen](https://github.com/davidrapan/ha-solarman/wiki/Automations) und das
  [Namensschema](https://github.com/davidrapan/ha-solarman/wiki/Naming-Scheme)
- Forum: [Deye-Akku gezielt aus dem Netz laden](https://akkudoktor.net/t/deye-hybrid-akku-gezielt-mit-netz-tibber-laden/13004)
- Forum: [Gerätevorlagen für EOS, zuerst für Deye](https://akkudoktor.net/t/mitarbeit-an-eos-einfache-einrichtung-in-home-assistant-geraetesteuerung-ohne-node-red-14a-ueber-eebus/43232)

## Klappt nicht?

- **In Home Assistant läuft schon ein anderer MQTT-Broker:** Dann brauchst du eine Brücke zwischen beiden,
  siehe [Anleitung von SolarAssistant](https://solar-assistant.io/help/home-assistant/setup) (englisch).
- **EOS zeigt nur an und steuert nicht:** Meist steht **Allow setting changes** noch auf *Disabled*, siehe
  [Einstellungen ändern](https://solar-assistant.io/help/home-assistant/adjusting-solar-settings)
  (englisch).
- **Der Deye steht nicht in der Liste:** Die Energiezentrale erkennt nur Geräte, die über MQTT kommen. Die
  neuere eigene Integration von SolarAssistant erkennt sie noch nicht.
- **Solarman findet den Stick nicht:** Er hängt in einem anderen Netz, zum Beispiel im
  Gäste-WLAN. Trag sonst die IP-Adresse von Hand als Host ein.
- **Die Namen heißen anders:** Du hast einen anderen Gerätenamen vergeben, oder die Integration hat ein
  anderes Modell erkannt. Die Namen stehen beim Gerät unter *Einstellungen → Geräte & Dienste*.
