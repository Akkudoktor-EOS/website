% SPDX-License-Identifier: Apache-2.0
(wallbox-ha-socket)=

# Ladeziegel einbinden

Keine Wallbox? Ein *Ladeziegel*, also das mobile Ladegerät für die Steckdose, geht auch. EOS schaltet ihm den Strom
ein, wenn er günstig ist. Dafür braucht es einen Schalter, der stundenlang hohen Strom verträgt.

<div class="steckbrief">

- **Am Ende** lädt dein Auto zu den Zeiten, die EOS plant.
- **Dauer** etwa eine halbe Stunde, ggf. ein Termin mit dem Elektriker
- **Du brauchst** [Schritt 2](energiezentrale-einrichten.md), einen Ladeziegel und einen Schalter, der in
  Home Assistant ist und die Leistung misst. Daran sieht EOS, ob das Auto wirklich lädt.
  [Er misst nicht?](#wallbox-ha-socket-helper)

</div>

## Geht es mit deinem Auto?

EOS kann nur **an oder aus**. Den Strom stellst du vorher fest ein, am Ladeziegel oder im Auto.

- **Lädt es von selbst los, wenn der Strom kommt?** Lass den Ladeziegel aus der Steckdose und steck ihn nur ans
  Auto. Stecke ihn nach ein paar Stunden in die Steckdose. Manche Autos laden dann nicht. Dann geht es auf diesem
  Weg nicht.
- **Laden mit Solarstrom:** EOS schaltet erst ein, wenn der Überschuss für die volle Leistung reicht. Bei 10 A und
  einer Phase sind das 2300 W.

## 1. Der richtige Schalter

**Achtung:** Brandgefahr! Beim Laden fließt viele Stunden lang hoher Strom. Dafür sind viele Steckdosen und
Schalter nicht gemacht. Lass die Steckdose und ihre Leitung vorher von einer Elektrofachkraft prüfen.

Auch für den ADAC ist die normale Steckdose nur eine Notlösung. Lies vorher, was er dazu schreibt:
[Kann man zu Hause an der Steckdose laden?](https://www.adac.de/rund-ums-fahrzeug/elektromobilitaet/laden/faq-elektroauto-laden/) und
[Ladekabel und Stecker](https://www.adac.de/rund-ums-fahrzeug/elektromobilitaet/laden/elektroauto-ladekabel-steckertypen/).

| Schalter | Geeignet? |
| --- | --- |
| Fest eingebaut im Sicherungskasten, mit Leistungsmessung, etwa Shelly Pro 1PM (16 A) oder Sonoff POWR320D (20 A) | <span class="stand halb">am ehesten</span> wenn du deutlich unter seinem höchsten Strom bleibst. Einbau nur durch eine Elektrofachkraft. Fürs Autoladen ausdrücklich freigegeben ist keiner der beiden |
| Schaltbarer Zwischenstecker | <span class="stand nein">nicht zu empfehlen</span> viele Anleitungen von Ladeziegeln verbieten Adapter an der Steckdose |
| Kleines Modul in der Unterputzdose | <span class="stand nein">nicht zu empfehlen</span> kann bei stundenlangem Laden zu heiß werden |

<div class="handlungen">

1. Lies in der Anleitung deines Ladeziegels nach, was sie zu Steckdose, Adapter und Zeitschaltuhr sagt. Verbietet
   sie das Schalten, lass es.
2. Lass den Schalter einbauen, am besten für eine eigene Leitung. Besser als eine normale Steckdose ist eine blaue
   CEE-Steckdose, falls dein Ladeziegel dafür einen Stecker hat.
3. Stell den Strom an einer normalen Steckdose auf **höchstens 10 A**. Keine Verlängerung, keine
   Mehrfachsteckdose.

   **Beispiel Fiat 500 (elektrisch):** Hier geht das nur im Auto. Tipp im Display auf *Fahrzeug → Elektrofahrzeug →
   Ladestatus* und wähl **Level 3** (etwa 8 A) oder höchstens **Level 4** (etwa 10 A). Auf Level 5 zieht er bis zu
   13 A. Die Stufe gilt auch an der Wallbox.
4. Bind den Schalter in Home Assistant ein. Du brauchst dort den Schalter und seine Leistung in Watt.
5. Lade einmal unter Aufsicht. Sieh gleich nach dem Start in Home Assistant nach der Leistung: Bei 10 A und
   einer Phase sind es etwa 2300 W. Ist es deutlich mehr, schalt ab. Prüf nach einer Stunde vorsichtig Stecker und Steckdose: Werden sie heiß, hör auf und hol die
   Elektrofachkraft.

</div>

## 2. In der Energiezentrale anlegen

Leg den Ladeziegel als **Wallbox** beim E-Auto an, nicht als Haushaltsgerät. Nur so kann EOS nach dem Ladestand
planen, etwa „bis 7 Uhr auf 80 %“.

Öffne *Geräte & Dienste → EOS Energiezentrale* und klick beim Auto auf das **Zahnrad**. Wähl unter **Wallbox** den
Eintrag **Normale Steckdose mit Schalter** und trag ein:

| Feld | Das trägst du ein |
| --- | --- |
| *Schalter der Steckdose* | dein Schalter |
| *Ladeleistung* | die Leistung, die der Schalter misst |
| *Ladestrom (A)* | der eingestellte Strom, zum Beispiel `10` |
| *Stecker verbunden (optional)* | falls dein Auto in Home Assistant ist: der Sensor fürs Ladekabel |
| *Ladestand des Autos (optional)* | falls dein Auto in Home Assistant ist: sein Ladestand. Ohne ihn gehen keine Ladeziele |
| *Phasen*, unter **Erweitert** | **Einphasig**, bei einem dreiphasigen Ladeziegel **Dreiphasig** |

Öffne danach in der Energiezentrale *Einstellungen → EOS-Assistent* und geh ihn einmal durch. Erst dann weiß EOS, dass
es nur an oder aus gibt. Wiederhol das, wenn du den Strom änderst.

(wallbox-ha-socket-helper)=

### Dein Schalter misst nicht?

Dann rechnet ein *Helfer* die Leistung aus: Schalter an heißt volle Leistung, Schalter aus heißt null.

<div class="handlungen">

1. *Einstellungen → Geräte & Dienste → Helfer*, **Helfer erstellen**, **Template**, dann **Sensor**.
2. Als *Name* `Ladeziegel Leistung`, bei *Zustand* diese Zeile. Ersetz `switch.dein_schalter` durch deinen
   Schalter und `2300` durch deine Leistung, das sind Ampere mal 230, bei drei Phasen mal 690:

   ```text
   {{ (2300 if is_state('switch.dein_schalter', 'on') else 0) + now().minute % 2 }}
   ```

3. *Geräteklasse* **Leistung**, *Maßeinheit* **W**, **OK**. Diesen Helfer trägst du oben bei *Ladeleistung* ein.

</div>

Der Teil `now().minute % 2` ändert den Wert jede Minute um 1 Watt. Lass ihn stehen: Ohne ihn hält EOS den Wert
nach ein paar Minuten für veraltet und schaltet die Steckdose immer wieder kurz aus.

**Der Nachteil:** EOS merkt nicht, ob das Auto wirklich lädt. Ist es voll oder nicht angesteckt, stimmen
Hausverbrauch und Ladekosten nicht. Besser ist ein Schalter, der misst.

## 3. Wenn EOS steuern soll

Weiter mit [Schritt 3, Abschnitt E-Auto](#tutorial-control-car).

## Klappt nicht?

- **Die Steckdose ist an, aber das Auto lädt nicht:** Es ist voll, nicht angesteckt, oder es lädt nach einer Pause
  nicht von selbst weiter.
- **Die Steckdose bleibt trotz Sonne aus:** Der Überschuss reicht nicht für die volle Leistung.
- **Die Steckdose bleibt immer aus:** Prüf, ob die Grenze für den Netzbezug die volle Leistung des Ladeziegels
  zulässt.
- **Der Schalter wird heiß oder schaltet sich ab:** Nicht weiter benutzen, bis eine Elektrofachkraft ihn geprüft hat.
