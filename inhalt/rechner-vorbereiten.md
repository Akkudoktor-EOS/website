% SPDX-License-Identifier: Apache-2.0
(tutorial-prepare-page)=

# Rechner vorbereiten

Läuft bei dir schon Home Assistant? Dann brauchst du diese Seite nicht, weiter mit
[Schritt 1](eos-installieren.md).

<div class="steckbrief">

- **Am Ende** läuft Home Assistant auf einem kleinen Rechner, der immer an ist.
- **Dauer** etwa 1 Stunde
- **Du brauchst** einen Raspberry Pi 4 oder 5 (am besten mit 4 GB oder mehr), Netzteil, Netzwerkkabel,
  Kartenleser und eine SD-Karte ab 32 GB. Für den Dauerbetrieb ist eine SSD besser.

</div>

## Home Assistant auf dem Raspberry Pi

<div class="handlungen">

1. Installiere auf deinem Laptop oder PC den
   [Raspberry Pi Imager](https://www.raspberrypi.com/software/) und starte ihn.
2. Wähle dein Pi-Modell, als Betriebssystem *Other specific-purpose OS → Home assistants and home
   automation → Home Assistant*, dann deine SD-Karte oder SSD. Lass schreiben.
   Windows fragt nach dem Formatieren? **Brich die Abfrage ab.**
3. Steck die Karte oder SSD in den Pi, das **Netzwerkkabel** zum Router, dann den Strom an.
4. Verbinde den Laptop mit demselben Heimnetz wie den Pi. Warte etwa 20 Minuten. Öffne dann am Laptop `http://homeassistant.local:8123` und leg ein Konto an.

</div>

**So sieht es richtig aus:** Home Assistant begrüßt dich mit deinem Namen.

## Andere Wege

<details class="mehr"><summary>Du hast einen Mini-PC statt eines Raspberry Pi</summary>

Den Weg zeigt die [Anleitung von Home Assistant](https://www.home-assistant.io/installation/).

</details>

<details class="mehr"><summary>Du willst nur heute Abend am Laptop schauen</summary>

Installiere und starte [Docker Desktop](https://www.docker.com/products/docker-desktop/), das dauert etwa
20 Minuten. EOS läuft dann nur, solange der Laptop an ist. In Schritt 1 nimmst du den Weg
[mit Docker](#install-docker).

</details>

<details class="mehr"><summary>Du willst kein Home Assistant, nur Docker auf dem Raspberry Pi</summary>

Zum Steuern bleibt dann nur Node-RED, und dessen Anleitung ist noch nicht fertig, siehe
[EOS von Hand einrichten](von-hand.md).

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

</details>

<details class="mehr"><summary>Klappt nicht?</summary>

- **`homeassistant.local` oder `raspberrypi.local` geht nicht:** Die Adresse des Pi steht in deinem
  Router, zum Beispiel FRITZ!Box unter *Heimnetz → Netzwerk*. Nimm diese Zahl statt des Namens.
- **`permission denied` bei Docker:** Nach `usermod` ab- und wieder anmelden.

</details>
