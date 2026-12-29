% SPDX-License-Identifier: Apache-2.0
(appliances-page)=

# Haushaltsgeräte einbinden

EOS startet Spülmaschine, Waschmaschine oder Trockner dann, wenn der Strom günstig ist. Bei Geräten
mit **Home Connect** wählt EOS auch das Programm und startet es selbst.

| Dein Gerät | So startet EOS es | Stand |
| --- | --- | --- |
| [Bosch, Siemens und andere mit Home Connect](#appliances-home-connect) | wählt das Programm und startet es | <span class="stand gut">erprobt</span> |
| [Gerät an einer schaltbaren Steckdose](#appliances-socket) | schaltet die Steckdose ein | <span class="stand offen">nur simuliert</span> |
| Gerät, das Home Assistant per Taste starten kann | drückt die Taste | <span class="stand offen">nur simuliert</span> |

(appliances-home-connect)=

## Spülmaschine & Co. mit Home Connect

### 1. In Home Assistant einbinden

<div class="handlungen">

1. Richte dein Gerät in der App **Home Connect** ein, falls es dort noch fehlt.
2. Leg dir ein Entwicklerkonto bei [Home Connect](https://developer.home-connect.com) an. Trag dabei unter
   *Default Home Connect User Account for Testing* die E-Mail-Adresse aus deiner Home-Connect-App ein, komplett
   **kleingeschrieben**.
3. Melde dort Home Assistant als Anwendung an. Was in welches Feld gehört, steht in der
   [Anleitung von Home Assistant](https://www.home-assistant.io/integrations/home_connect/) (englisch).
   Notier dir *Client ID* und *Client Secret* und **melde dich danach im Entwicklerportal ab**.
4. Öffne in Home Assistant *Einstellungen → Geräte & Dienste → Integration hinzufügen* und wähl **Home Connect**.
   Trag *Client ID* und *Client Secret* ein.
5. Melde dich mit dem Konto aus der Home-Connect-App an und erlaube den Zugriff.

</div>

**So sieht es richtig aus:** Bei deinem Gerät stehen *Aktives Programm* (*Active program*), *Fernstart*
(*Remote start*) und *Betriebszustand* (*Operation state*). Fehlt etwas, schalt das Gerät ein: Manche melden sich
nur, wenn sie an sind.

### 2. In der Energiezentrale anlegen

<div class="handlungen">

1. Öffne *Geräte & Dienste → EOS Energiezentrale* und klick auf **Haushaltsgerät hinzufügen**.
2. Wähl auf der Seite *Gefunden: Haushaltsgerät* dein Gerät aus.
3. Prüf auf der nächsten Seite die *Art* des Geräts.
4. Trag auf der Seite *Haushaltsgerät: Verbrauch* die **Dauer** deines Programms ein, aufgerundet auf 15 Minuten.
   Vorgegeben sind beim Geschirrspüler 120 Minuten, Eco läuft oft über 3 Stunden.
5. Leg auf der Seite *Haushaltsgerät: Zeitfenster* fest, wann das Gerät laufen darf.
6. Auf der Seite *Haushaltsgerät: Schalten* muss *Aktives Programm* stehen. Setz für den ersten Versuch den Haken bei
   **Probebetrieb: Start nur protokollieren** und lass *Selbst starten* aus. Dann plant EOS den Start, schaltet aber
   nichts.
7. Wähl auf der Seite *Haushaltsgerät: Programm* das **Programm**, das EOS starten soll. *Fernstart erlaubt*,
   *Betriebszustand* und *Gerät einschalten* schlägt die Energiezentrale selbst vor.

</div>

### 3. Wenn EOS starten soll

Weiter mit [Schritt 3, Abschnitt Haushaltsgerät](#tutorial-control-appliance).

Am Gerät muss der **Fernstart** an sein, sonst startet EOS nicht. Schau deshalb vor jedem Lauf nach.

**Beim Geschirrspüler:** Erst beladen, dann **Fernstart** drücken und die Tür schließen. Bei einem Gerät von Siemens
ging der Fernstart im Test aus, sobald die Tür aufging. Öffnest du sie wieder, drück die Taste noch einmal.
Ausschalten durfte man das Gerät, EOS hat es zum Start selbst eingeschaltet.

**Backofen:** Lass ihn nicht automatisch starten, auch wenn die Energiezentrale ihn anbietet. Sie startet nur das
Programm und gibt weder Temperatur noch Dauer vor.

### Klappt nicht?

- **Die Anmeldung scheitert mit „unauthorized_client“:** Melde dich im Entwicklerportal ab und versuch es noch
  einmal. Änderungen dort wirken erst nach bis zu 15 Minuten.
- **„Fernstart an der Maschine freigeben“:** Der Fernstart ist am Gerät nicht an. Drück die Taste, EOS startet dann,
  solange das Zeitfenster noch läuft.
- **„Das Gerät ist nicht bereit“:** EOS wartet und startet, sobald es bereit ist.
- **„Start nicht bestätigt“:** Das Gerät hat nicht innerhalb von zwei Minuten gemeldet, dass es läuft. Schau am Gerät
  nach. Von selbst versucht EOS es nicht noch einmal.
- **EOS schaltet das Gerät nur ein, statt es zu starten:** Dann ist der Einschalter eingetragen. Wähl auf der Seite
  **Geräte** unter **Bearbeiten** stattdessen *Aktives Programm*.

(appliances-socket)=

## Gerät an einer schaltbaren Steckdose

Die Steckdose muss in Home Assistant sein. Das Gerät muss von selbst weiterlaufen, wenn wieder Strom da ist. Tut es
das nicht, kann EOS dir nur die beste Startzeit zeigen, und du startest selbst.

Anlegen und einschalten zeigt [Schritt 3, Abschnitt Haushaltsgerät](#tutorial-control-appliance) mit einem Bild zu
jedem Klick.
