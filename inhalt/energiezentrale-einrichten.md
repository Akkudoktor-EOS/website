% SPDX-License-Identifier: Apache-2.0
(tutorial-energiezentrale-page)=

# Energiezentrale einrichten

Die **EOS Energiezentrale** ist eine Erweiterung für Home Assistant. Sie stellt ein paar Fragen, zeigt
den Plan und kann später deine Geräte schalten.

<div class="steckbrief">

- **Am Ende** siehst du in Home Assistant deinen ersten Plan. EOS schaltet dabei nichts.
- **Dauer** 30 bis 60 Minuten
- **Vorher anlegen** ein kostenloses [GitHub-Konto](https://github.com/signup), Home Assistant verlangt es
  für diesen Weg ([Warum?](#tutorial-faq-github))
- **Du brauchst** [Schritt 1](eos-installieren.md), Home Assistant ab 2026.11, deine Stromrechnung,
  die Größe von Solaranlage (kWp) und Akku (kWh)

</div>

**Kennt Home Assistant deine Solaranlage schon?** Du solltest dort sehen, was sie liefert und wie voll
der Akku ist. Sonst such erst dein Gerät in der [Geräteliste](geraete.md), von dort geht es zur Anleitung.

<p class="leise">Entwickelt hat sie Stefan (<a href="https://github.com/szech77">szech77</a>), heute gehört sie zum
<a href="https://github.com/Akkudoktor-EOS/EOS-Energiezentrale">Akkudoktor-EOS-Projekt</a>. Anleitung
und Bilder passen zu Version 1.4.0rc3. Ein Klick auf ein Bild macht es groß.</p>

## Erst herunterladen

<div class="handlungen galerie">

1. *Einstellungen → Marketplace* öffnen. Das ist der Laden für Erweiterungen in Home Assistant.

   ![Einstellungen mit der Zeile Marketplace](bilder/ha-einstellungen-marketplace.jpg)

2. Nur beim ersten Mal: Haken setzen, **Fortfahren**.

   ![Hinweis mit dem Haken „Ich bin mir der Risiken bewusst“](bilder/ha-marketplace-hinweis.jpg)

3. Oben rechts **Über Link hinzufügen**.

   ![Knopf Über Link hinzufügen](bilder/ha-ueber-link.jpg)

4. Diese Adresse einfügen, **Hinzufügen**.

   ```text
   https://github.com/Akkudoktor-EOS/EOS-Energiezentrale
   ```

   ![Fenster mit dem eingefügten GitHub-Link](bilder/ha-github-link.jpg)

5. Die Energiezentrale steht noch nicht im Katalog des Marketplace, Home Assistant holt sie direkt
   von GitHub. Dafür braucht es dein GitHub-Konto ([Warum?](#tutorial-faq-github)). Klick auf
   **Fortfahren**, dann erscheint gleich ein Code.

   ![Fenster GitHub verbinden](bilder/ha-github-verbinden.jpg)

6. Öffne [github.com/login/device](https://github.com/login/device), melde dich mit deinem
   GitHub-Konto an, gib den Code ein und bestätige. Die Seite ist englisch. Lass das Fenster in
   Home Assistant offen.

   ![Fenster mit einem Beispielcode](bilder/ha-github-code.jpg)

7. Im Marketplace nach **EOS Energiezentrale** suchen und installieren.

   **So bekommst du die Vorabversion 1.4.0rc3:** Öffne im Marketplace die **EOS Energiezentrale** und wähl **vor
   dem Installieren** im Menü **⋮** den Punkt **Vorabversionen einschließen**, dann **Einschließen**. Danach
   installierst du gleich 1.4.0rc3. Hast du schon installiert, kommt sie als Update.
   Du brauchst sie für Deye mit SolarAssistant und damit EOS Geräte mit Home Connect selbst startet. Eine
   Vorabversion ist noch im Test. Willst du es ruhiger, überspring das und warte auf die fertige Version.

8. **Öffnet sich die Einrichtung von selbst?** Dann brauchst du keinen Neustart. Mach unten bei *Dann einrichten*
   mit Schritt 3 weiter. Öffnet sie sich nicht, starte neu: *Einstellungen → System*, oben rechts **⏻**.

   ![Seite System mit dem Ausschalt-Knopf](bilder/ha-neustart.jpg)

9. **Home Assistant neu starten** wählen, bestätigen, ein paar Minuten warten.

   ![Auswahl Home Assistant neu starten](bilder/ha-neustart-wahl.jpg)

</div>

## Dann einrichten

**EOS läuft schon bei dir?** Notiere die Werte für Wechselrichter, Speicher und jede Dachfläche (kWp).
Prüfe sie nach der Einrichtung und nach jeder Fehlermeldung. Eingaben können verloren gehen.

<div class="handlungen galerie">

1. *Einstellungen → Geräte & Dienste*, unten rechts **Integration hinzufügen**.

   ![Knopf Integration hinzufügen](bilder/ha-integration-hinzufuegen.jpg)

2. **EOS Energiezentrale** suchen und anklicken. Nicht da? Dann fehlt noch der Neustart (oben,
   Schritte 8 und 9).

   ![Suche nach EOS Energiezentrale](bilder/ha-integration-suchen.jpg)

3. Trag diese Adresse ein, auch wenn im Feld schon eine andere steht. **Weiter**.

   ```text
   http://ec9bffb2-eos:8503
   ```

   Sie gilt nur innerhalb von Home Assistant, im Browser öffnet sie sich nicht. Läuft EOS mit Docker oder
   auf einem anderen Rechner? Dann nimm `http://<adresse-des-rechners>:8503`.

   ![Feld für die Adresse von EOS](bilder/ha-ez-verbinden.jpg)

4. **Messwerte:** kurz prüfen, **Weiter**. Lieferst du selbst Zählerstände an EOS?
   [So zählst du die Wallbox nur einmal.](#tutorial-faq-lastzaehler)

   ![Messwerte für Solaranlage, Stromzähler und Verbrauch](bilder/ha-ez-messwerte.jpg)

5. **Zuhause:** Scroll nach unten und trag unter der Karte deinen **Jahresverbrauch** ein, sonst
   gilt der vorgegebene Wert. Der Standort kommt aus Home Assistant; steht der Punkt falsch, schieb
   ihn auf dein Haus. Dann **Weiter**.

   ![Seite Dein Zuhause](bilder/ha-ez-zuhause.jpg)

6. **Solaranlage:** Größe in kWp (steht auf der Rechnung), Richtung, Dachneigung.

   ![Seite Deine Solaranlage](bilder/ha-ez-solar.jpg)

7. **Geräte:** anhaken, was du hast.

   ![Seite Deine Geräte mit Haken beim Speicher](bilder/ha-ez-geraete.jpg)

8. **Speicher:** Hersteller wählen, sonst *Anderer Hersteller*. Bei *Ein Gerät oder zwei?* geht auch
   *Weiß nicht*. Dann die Größe eintragen. Weiter unten bleibt **Nur anzeigen**. Fragt die Seite nach
   einer Adresse, siehe [Was bedeuten die Fragen?](#tutorial-questions)

   ![Seite Speicher mit dem Feld Größe](bilder/ha-ez-speicher.jpg)

9. **Strom:** deinen Tarif wählen, auf der nächsten Seite die Preise. Die Mehrwertsteuer (19 %)
   steht schon da.

   ![Seite Wie bezahlst du deinen Strom](bilder/ha-ez-tarif.jpg)

10. **Netzentgelt:** Hängt deins von der Uhrzeit ab ([Modul 3](#worth-grid-fee)), trag Preise und Zeiten
    ein. Im Zweifel *Nein oder weiß nicht*. **Einspeisung:** was du je kWh bekommst.

11. Alles prüfen, **OK**. EOS rechnet bis zu 3 Minuten.

    ![Zusammenfassung mit dem Knopf OK](bilder/ha-ez-zusammenfassung.jpg)

12. **OK**, danach **Überspringen und fertigstellen**.

    ![Fertig: EOS hat einen Plan](bilder/ha-ez-fertig.jpg)

</div>

**So sieht es richtig aus:** Links steht jetzt **EOS Energiezentrale**. Öffne sie. Oben steht
**Lesemodus**: Sie schaut nur zu. Den Knopf **Steuerung übernehmen** lässt du noch in Ruhe.

![Die Energiezentrale im Lesemodus](bilder/ha-ez-lesemodus.jpg)

Weiter unten, bei **Was passiert wann?**, siehst du deinen Plan. **Hält Ladestand** heißt: Der Akku
wird gerade nicht entladen, EOS hebt ihn für später auf. Das ist kein Fehler.

![Plan mit Strompreis und Speicher über 24 Stunden](bilder/ha-ez-plan.jpg)

(tutorial-questions)=

<details class="mehr"><summary>Was bedeuten die Fragen?</summary>

- **Messwerte:** Bei der Netzleistung gilt **Plus = du kaufst, Minus = du speist ein**. Fehlt etwas,
  leer lassen.
- **Ost-West-Dach:** jede Seite als eigene Dachfläche eintragen.
- **Adresse des Speichers:** Fronius, Victron, Huawei und Deye spricht EOS direkt an. Trag die Adresse
  ein, die dein Router für das Gerät zeigt, etwa `192.168.178.40`. Am Gerät muss *Modbus TCP*
  eingeschaltet sein; das geht in der App des Herstellers oder macht dein Installateur. Beim
  [Deye](deye-einbinden.md) ist es die Adresse des Modbus-Gateways. Ab 1.4.0 geht auch
  [SMA](sma-einbinden.md) direkt, die Adresse sucht die Energiezentrale dort selbst.
- **E-Auto, Woran lädt das Auto?** Wähl deine Wallbox. Bei go-e und NRGkick trägst du auch ihre Adresse
  ein und schaltest vorher in ihrer App die lokale Schnittstelle frei. Ohne Wallbox zeigt EOS das Auto
  nur an.
- **Aufschlag** (bei Börsenpreis): alles, was zum Börsenpreis dazukommt, ohne Mehrwertsteuer. Steht im
  Preisblatt deines Anbieters, in Deutschland oft etwa 15 ct.
- **Tibber:** Du brauchst den Zugangsschlüssel von developer.tibber.com. Mit Modul 3 nimm lieber
  *Börsenpreis*, denn in den Preisen von Tibber fehlt das Netzentgelt nach Uhrzeit.
- **Netzentgelt:** die Gebühr fürs Stromnetz, sie steckt in deinem Strompreis. Weniger zahlst du nur,
  wenn Wallbox, Speicher oder Wärmepumpe beim Netzbetreiber als steuerbar angemeldet sind (§ 14a), siehe
  [Netzentgelt nach Uhrzeit](#worth-grid-fee).
- **Direktvermarktung** (bei Einspeisung): nur wählen, wenn du einen Vertrag mit einem Direktvermarkter
  hast, siehe [Direktvermarktung](#worth-market).

Später ändern: *Geräte & Dienste → EOS Energiezentrale*, beim obersten Eintrag auf das Zahnrad,
*Einrichtung erneut ausführen*.

</details>

<details class="mehr"><summary>Klappt nicht?</summary>

- **Kein „Über Link hinzufügen“:** Home Assistant ist älter als 2026.11.
- **Energiezentrale fehlt bei „Integration hinzufügen“:** Home Assistant neu starten.
- **„EOS antwortet nicht“:** Läuft EOS ([Schritt 1](eos-installieren.md))? Endet die Adresse auf
  `:8503`? Unter `:8504` liegt nur das Dashboard. `ec9bffb2-eos` passt nur, wenn EOS als App läuft und
  aus der Quelle in [Schritt 1](eos-installieren.md) kommt, genau so geschrieben. Sonst steht der richtige
  Name auf der Seite der App bei **Hostname**.
- **„EOS gefunden: .“ ohne Adresse:** Adresse von Hand eintragen.
- **„EOS hat keinen Plan erstellt“:** Bei Docker im EOS-Dashboard unter **Config** `ems.mode` auf
  `OPTIMIZATION` stellen, dann **Noch einmal versuchen**.
- **„Die Konfiguration läuft bereits“:** Home Assistant neu starten und neu beginnen.
- **„Keine gültigen Messwerte für …“:** Der genannte Sensor hat eine Weile nichts Neues gemeldet.
  Prüf in Home Assistant, ob er einen aktuellen Wert zeigt. Warnt EOS vor einem fehlenden
  Ladestand? Prüfe die Messzeit in EOS und vergleiche den Plan mit dem aktuellen Ladestand am Gerät.
- **„Token nicht mehr gültig“:** unter den Reparaturen **Marketplace neu anmelden**.
- **Sonst:** im [Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85) fragen.

</details>

<details class="mehr"><summary>Du nutzt schon Node-RED, Automationen oder EOS connect?</summary>

Die Einrichtung überschreibt Einstellungen in EOS. Nimm nur **eine** Steuerung.

</details>
