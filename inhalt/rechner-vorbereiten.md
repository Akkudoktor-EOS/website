% SPDX-License-Identifier: Apache-2.0
(tutorial-prepare-page)=

# Rechner vorbereiten

**Einstieg, Vorbereitung, nur falls nötig** · [alle Schritte](anleitungen.md)

**Am Ende** läuft auf deinem Rechner Home Assistant OS oder Docker. Läuft eines davon schon, gehst du
gleich zu [Schritt 1](eos-installieren.md).

**Dauer:** 20 Minuten bis 1 Stunde · **Schwierigkeit:** leicht · Ein Wort unklar? Siehe
[Begriffe](#terms-page).

## Du brauchst

- [ ] für den Raspberry Pi: Pi 4 oder 5 (am besten mit 4 GB oder mehr), SD-Karte ab 32 GB (für den
  Dauerbetrieb besser eine SSD), Kartenleser, Netzwerkkabel, Netzteil
- [ ] einen Laptop oder PC zum Einrichten

## Welcher Weg passt?

| Deine Lage | Nimm | Dauer |
| --- | --- | --- |
| Ein Raspberry Pi 4/5 oder Mini-PC ist frei | Home Assistant OS (empfohlen) | etwa 1 Stunde |
| Du willst kein Home Assistant, aber einen Raspberry Pi nutzen | Docker auf dem Raspberry Pi | etwa 1 Stunde |
| Du willst nur heute Abend am Laptop schauen | Docker Desktop auf dem Laptop | etwa 20 Minuten |

Mit Home Assistant OS hast du gleich Home Assistant dabei. Das brauchst du in
[Schritt 3](akku-homeassistant.md), um deinen Akku zu steuern. Mit Docker bleibt für Schritt 3 nur
Node-RED, und dessen Anleitung ist noch nicht fertig.

## Home Assistant OS auf dem Raspberry Pi

1. Auf deinem Laptop den [Raspberry Pi Imager](https://www.raspberrypi.com/software/) installieren und
   starten.
2. Dein Pi-Modell wählen, als Betriebssystem *Other specific-purpose OS → Home assistants and home
   automation → Home Assistant*, dann deine SD-Karte oder SSD. Schreiben lassen.
3. Karte oder SSD in den Pi, **Netzwerkkabel** zum Router, Strom an.
4. Etwa 20 Minuten warten, dann am Laptop `http://homeassistant.local:8123` öffnen und ein Konto anlegen.

Für einen Mini-PC steht der Weg in der [Home-Assistant-Anleitung](https://www.home-assistant.io/installation/).

## Docker auf dem Raspberry Pi

1. Im [Raspberry Pi Imager](https://www.raspberrypi.com/software/) *Raspberry Pi OS Lite (64-bit)* wählen.
   In den Einstellungen des Imagers Benutzername, Passwort und, falls kein Kabel, das WLAN eintragen und
   **SSH aktivieren**.
2. Karte in den Pi, Strom an, ein paar Minuten warten.
3. Am Laptop ein Terminal öffnen (Windows: *PowerShell*) und `ssh <benutzername>@raspberrypi.local`
   eingeben. Die folgenden Befehle laufen dann auf dem Pi.
4. Docker installieren, danach mit `exit` abmelden und wieder per `ssh` anmelden:

   ```bash
   curl -fsSL https://get.docker.com | sh
   sudo usermod -aG docker $USER
   ```

Auf einem anderen Linux-Rechner oder NAS hilft die [Docker-Anleitung](https://docs.docker.com/engine/install/).

## Docker Desktop auf dem Laptop

[Docker Desktop](https://www.docker.com/products/docker-desktop/) installieren und starten. EOS läuft
dann nur, solange der Laptop an ist. Für den Dauerbetrieb nimmst du später einen der beiden Wege oben.

## Klappt nicht?

- **`homeassistant.local` oder `raspberrypi.local` geht nicht:** Die Adresse des Pi steht in deinem
  Router, zum Beispiel FRITZ!Box unter *Heimnetz → Netzwerk*. Nimm diese Zahl statt des Namens.
- **`permission denied` bei Docker:** Nach `usermod` ab- und wieder anmelden.

<!-- TODO: Imager-Menü und Home-Assistant-Menüs gegen die aktuellen Versionen prüfen, Screenshots. -->

## Weiter mit

[Schritt 1: EOS installieren und ersten Plan ansehen](eos-installieren.md)
