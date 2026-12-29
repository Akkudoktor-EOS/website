% SPDX-License-Identifier: Apache-2.0
(tutorial-control-page)=

# Steuerung einschalten

Du gibst ein Gerät nach dem anderen frei. [Wieder ausschalten](#tutorial-control-off) geht jederzeit mit
einem Klick.

<div class="steckbrief">

- **Am Ende** folgt dein erstes Gerät dem Plan, und du weißt, wie du zurückkommst.
- **Dauer** ein, zwei Tage zuschauen, dann je Gerät etwa 20 Minuten
- **Du brauchst** [Schritt 2](energiezentrale-einrichten.md) und ein Gerät, das sich schalten lässt:
  [Welche Geräte gehen?](geraete.md) Ob es sich lohnt, zeigt der [Rechner](lohnt-sich.md).

</div>

**Noch nicht für Akku und Haushaltsgerät an echten Geräten geprüft:** Die Bilder zeigen nachgebaute Geräte. Welche
echten Geräte EOS schon steuert, steht unter [Welche Geräte gehen?](geraete.md)

## Erst zuschauen

Prüf im **Lesemodus** ein, zwei Tage lang:

- [ ] Die Zahlen im Energiefluss passen zur App deines Wechselrichters.
- [ ] Der Ladestand des Akkus stimmt.
- [ ] Der Strompreis passt zu deinem Tarif.
- [ ] Der Plan ergibt Sinn, etwa: laden, wenn Strom billig ist.

Passt alles? Dann ein Gerät nach dem anderen: Fang mit einem an und schau, ob alles passt, bevor du das
nächste freigibst. Eine Automation, die das Gerät schon schaltet, stellst du vorher ab.

**Nicht den Knopf ganz oben:** *Steuerung übernehmen* im Balken gibt alles auf einmal frei.

(tutorial-control-battery)=

## Akku

Größter Nutzen, größtes Risiko. Schreib vorher auf, wie dein Wechselrichter eingestellt ist.

Welche Schritte du brauchst, hängt vom Gerät ab:

| Dein Gerät | Schritte |
| --- | --- |
| Fronius, direkt verbunden | gleich mit Schritt 6 beginnen |
| Huawei, Deye mit Modbus-Gateway | 1 bis 3, dann ab Schritt 6 |
| Deye mit SolarAssistant | 1 und 2, dann [diese Werte](#inverter-ha-deye-control), danach ab Schritt 6 |
| SMA, direkt verbunden (ab 1.4.0) | erst [diese Hinweise](#inverter-sma-control), dann ab Schritt 6 |
| Victron | 1 bis 3, die Werte für die Rückgabe eintragen, dann ab Schritt 6 |
| alle anderen, über Home Assistant | alle |

Beim Fronius muss am Gerät die Steuerung über Modbus erlaubt sein, und zum Laden aus dem Netz auch
*Batterieladung aus dem öffentlichen Netz*.

Beim Victron muss ab Venus OS v3.86 am GX-Gerät [das Schreiben über Modbus TCP erlaubt](#inverter-ha-write) sein.
Prüf das auch, wenn du *Modbus TCP* aus- und wieder eingeschaltet hast.

<div class="handlungen galerie">

1. In Home Assistant: *Geräte & Dienste → EOS Energiezentrale*, beim Speicher auf das **Zahnrad**.

   ![Zahnrad beim Eintrag Hausspeicher](bilder/ha-ez-speicher-zahnrad.jpg)

2. **Steuerung** wählen.

   ![Auswahl Eckdaten, Messwerte, Steuerung](bilder/ha-ez-steuerung-menue.jpg)

3. **EOS darf steuern** wählen.

   ![Auswahl Nur anzeigen oder EOS darf steuern](bilder/ha-ez-darf-steuern.jpg)

4. Die drei Regler deines Wechselrichters wählen, **Weiter**. Fehlt ein Regler, bleibt es bei *Nur
   anzeigen*.

   ![Felder für Betriebsmodus, Ladegrenze und Entladegrenze](bilder/ha-ez-regler.jpg)

5. Sagen, welcher Modus was bedeutet, **OK**. *Normal* und *Grenzen* müssen gesetzt sein.

   ![Zuordnung der Betriebsarten](bilder/ha-ez-was-heisst.jpg)

6. In der Energiezentrale: *Einstellungen → Speicher*. **Mindest-SoC** ist der Ladestand, bis zu dem
   er sich entladen darf. Hast du etwas geändert, unten **Speichern**.

   ![Speichergrenzen in den Einstellungen](bilder/ha-ez-mindeststand.jpg)

7. Dort unter *System → Gerätesteuerung*, bei **Speicher** auf **Ein**.

   **Erst mal probieren?** Wähl **Probebetrieb**, dann **Probebetrieb starten**. EOS rechnet mit und zeigt die
   Befehle, die es gesendet hätte, schickt aber nichts an den Speicher.

   ![Schalter Aus, Probebetrieb, Ein beim Speicher](bilder/ha-ez-speicher-uebernehmen.jpg)

8. **Übernehmen**. Danach am Wechselrichter prüfen, ob er folgt.

   ![Rückfrage mit dem Knopf Übernehmen](bilder/ha-ez-speicher-bestaetigen.jpg)

</div>

**So sieht es richtig aus:** Oben steht **Steuerung aktiv** und was als Nächstes passiert.

![Balken „Steuerung aktiv“ mit dem Knopf Steuerung zurückgeben](bilder/ha-ez-steuerung-aktiv.jpg)

(tutorial-control-car)=

## E-Auto

Deine Wallbox hast du in Schritt 2 angegeben, unter *Woran lädt das Auto?* Fehlt sie noch? In Home
Assistant: *Geräte & Dienste → EOS Energiezentrale*, beim Auto auf das **Zahnrad**, dann **Wallbox**.
Was deine Wallbox vorher braucht, steht unter [Wallbox einbinden](wallbox-einbinden.md).

<div class="handlungen galerie">

1. In der Energiezentrale **Auto** öffnen, **+ Ladeziel hinzufügen**: wann soll es wie voll sein?
   **Speichern**.

   ![Ladeziel: Montag bis Freitag um 07:15 auf 50 Prozent](bilder/ez-auto-ladeziele.jpg)

2. Dort: *Einstellungen → System → Gerätesteuerung*, bei **E-Auto-Laden** auf **Ein**, dann
   **Übernehmen**. Auch hier gibt es den **Probebetrieb**.

</div>

**So sieht es richtig aus:** Oben steht **Steuerung aktiv**, auf **Auto** siehst du die Ladezeiten.

(tutorial-control-appliance)=

## Haushaltsgerät

Welche Geräte gehen und was sie vorher brauchen, steht unter
[Haushaltsgeräte einbinden](haushaltsgeraete-einbinden.md).

**Achtung:** Setzt du den Haken bei **automatisch starten**, schaltet EOS dieses Gerät ab sofort selbst.
Das gilt auch, solange oben noch **Lesemodus** steht.

### Mit Home Connect

<div class="handlungen">

1. In der Energiezentrale **Geräte** öffnen, bei deinem Gerät auf **Bearbeiten**. Haken bei **Zur geplanten Zeit
   automatisch starten**, **Speichern**.
2. Beim Gerät auf **Einplanen**.
3. Gerät beladen, **Fernstart** drücken und die Tür schließen.

</div>

**So sieht es richtig aus:** Beim Gerät steht nach dem nächsten Plan **Geplant von … bis …**. Zur geplanten Zeit
startet das Programm.

### Mit einer schaltbaren Steckdose

<div class="handlungen galerie">

1. In der Energiezentrale **Geräte** öffnen, **Gerät anlegen**. Steht dein Gerät schon da? Dann dort
   **Bearbeiten**.

   ![Seite Geräte mit dem Knopf Gerät anlegen](bilder/ha-ez-geraet-anlegen.jpg)

2. Verbrauch, Laufzeit, *Fertig bis* und die Steckdose eintragen. Haken bei **automatisch starten**,
   **Speichern**.

   ![Ausgefülltes Formular für eine Spülmaschine](bilder/ha-ez-geraet-formular.jpg)

3. Beim Gerät auf **Einplanen**.

   ![Spülmaschine mit dem Knopf Einplanen](bilder/ha-ez-einplanen.jpg)

4. Programm am Gerät starten, dann die Steckdose in Home Assistant ausschalten. Das Gerät muss von
   selbst weiterlaufen, wenn wieder Strom da ist.

</div>

**So sieht es richtig aus:** Beim Gerät steht zuerst *Eingeplant*, nach dem nächsten Plan **Geplant
von … bis …**. Zur geplanten Zeit geht die Steckdose an.

(tutorial-control-off)=

## Wieder ausschalten

Oben auf **Steuerung zurückgeben**, dann **Zurückgeben**. Der Akku regelt wieder selbst, das Laden an
der Wallbox pausiert, und Geräte starten nicht mehr automatisch.

![Rückfrage Steuerung zurückgeben](bilder/ha-ez-zurueckgeben.jpg)

**Kein solcher Knopf, oben steht Lesemodus?** Dann startet EOS höchstens noch Haushaltsgeräte. Nimm bei
**Geräte → Bearbeiten** den Haken bei *automatisch starten* heraus.

**Fällt der Rechner aus,** kann ein Gerät in der letzten Einstellung bleiben. Dann am Gerät selbst
zurückstellen.

<details class="mehr"><summary>Klappt nicht?</summary>

- **Kein Speicher oder E-Auto unter Gerätesteuerung:** Das Gerät steht auf *Nur anzeigen*, siehe
  Schritte 1 bis 4 beim Akku.
- **Steuerung schaltet sich ab:** Unter **Hinweise** steht der Grund.
- **„Warte auf Messwerte und Plan“:** ein paar Minuten warten, dann **Hinweise** ansehen.
- **Akku macht etwas anderes:** Steuerung zurückgeben und die Zuordnung prüfen.

</details>
