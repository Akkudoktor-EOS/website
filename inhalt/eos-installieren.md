% SPDX-License-Identifier: Apache-2.0
(tutorial-install-page)=

# EOS installieren

EOS ist das Programm, das deinen Plan rechnet. Du holst es als App in Home Assistant.

<div class="steckbrief">

- **Am Ende** läuft EOS. Geschaltet wird nichts.
- **Dauer** etwa 15 Minuten
- **Du brauchst** Home Assistant OS: In den *Einstellungen* gibt es dort den Punkt **Apps**. Noch
  keins? [Rechner vorbereiten](rechner-vorbereiten.md)

</div>

<div class="handlungen galerie">

1. **Öffne die Apps.** *Einstellungen → Apps*.

   ![Einstellungen mit dem markierten Punkt Apps](bilder/ha-einstellungen-apps.jpg)

2. **Öffne den App-Store.** Unten rechts auf **App installieren**. Du bist richtig, wenn oben
   **App-Store** steht.

   ![Der Knopf App installieren unten rechts](bilder/ha-app-installieren.jpg)

3. **Öffne die Quellen.** Im App-Store oben rechts auf **⋮**, dann **Repositorys**.

   ![Menü mit dem markierten Eintrag Repositorys](bilder/ha-appstore-menue.jpg "schmal")

4. **Sag Home Assistant, wo EOS liegt.** EOS wird auf github.com entwickelt, von dort holt Home
   Assistant es. Unten rechts auf **Hinzufügen**, diese Adresse einfügen, noch einmal **Hinzufügen**:

   ```text
   https://github.com/Akkudoktor-EOS/EOS
   ```

   ![Dialog Repository hinzufügen mit der Adresse](bilder/ha-repository.jpg)

5. **Such EOS.** Zurück mit **←**, oben **Akkudoktor** eintippen und auf die Karte klicken.

   ![Suchergebnis Akkudoktor-EOS](bilder/ha-eos-suchen.jpg)

6. **Installiere EOS.** Klick auf **Installieren**. Das dauert 5 bis 15 Minuten. Der Knopf dreht sich
   nur, das ist normal. Steht danach wieder **Installieren** da, lade die Seite neu (Taste F5).

   ![Seite der App Akkudoktor-EOS mit dem markierten Knopf Installieren](bilder/ha-eos-installieren.jpg)

7. **Starte EOS.** Klick auf **Starten**.

   ![Seite der App mit dem markierten Knopf Starten](bilder/ha-eos-starten.jpg)

</div>

**So sieht es richtig aus:** Oben steht **Wird ausgeführt**, und **Benutzeroberfläche öffnen** zeigt
das Dashboard von EOS. Die App nutzt Ingress. Port 8504 kann geschlossen bleiben. Eintragen musst du dort nichts, das macht Schritt 2.

![EOS wird ausgeführt, Knopf Benutzeroberfläche öffnen](bilder/ha-eos-laeuft.jpg)

(install-docker)=

<details class="mehr"><summary>Du hast Docker statt Home Assistant OS?</summary>

1. Leg einen Ordner `eos` an und darin die Datei `docker-compose.yaml`. Ersetze
   `hier-ein-langes-zufaelliges-wort` durch ein langes Wort deiner Wahl. Du brauchst es nie wieder.

   ```yaml
   services:
     eos:
       image: akkudoktor/eos:latest
       container_name: akkudoktoreos
       restart: unless-stopped
       environment:
         - OPENBLAS_NUM_THREADS=1
         - OMP_NUM_THREADS=1
         - MKL_NUM_THREADS=1
         - EOS_SERVER__HOST=0.0.0.0
         - EOS_SERVER__PORT=8503
         - EOS_SERVER__EOSDASH_HOST=0.0.0.0
         - EOS_SERVER__EOSDASH_PORT=8504
         - EOS_SERVER__EOSDASH_SESSKEY=hier-ein-langes-zufaelliges-wort
         - EOS_EMS__MODE=OPTIMIZATION
       ports:
         - "8503:8503"
         - "8504:8504"
       volumes:
         - ./data:/data
   ```

2. Im Ordner `eos` eingeben: `docker compose up -d`.
3. `http://<adresse-des-rechners>:8504` im Browser öffnet das Dashboard. Für die Energiezentrale ist
   später die Adresse mit `:8503` richtig.

Läuft EOS schon mit Docker? Dann muss `ems.mode` auf `OPTIMIZATION` stehen (Dashboard, Menü
**Config**). Ohne Home Assistant geht es danach [von Hand](von-hand.md) weiter.

</details>

<details class="mehr"><summary>Klappt nicht?</summary>

- **Der Knopf dreht sich lange:** Home Assistant baut EOS gerade. Nicht abbrechen.
- **Dashboard geht nicht auf:** ein, zwei Minuten warten, dann in der App den Reiter *Protokoll*
  ansehen. `Missing or invalid PV` ist dort normal, bis Schritt 2 fertig ist.
- **„502 Bad Gateway“:** App auf Version 0.4.0 oder neuer aktualisieren,
  [mehr dazu](#tutorial-faq-502).
- **Protokoll meldet „X86_V2“:** In Proxmox den CPU-Typ auf `host` stellen,
  [mehr dazu](#tutorial-faq-x86).
- **Docker:** Fehlt bei `docker ps` die Zeile `akkudoktoreos`, noch einmal `docker compose up -d`.

</details>
