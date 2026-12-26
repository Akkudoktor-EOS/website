% SPDX-License-Identifier: Apache-2.0
(worth-page)=

# Lohnt es sich bei dir?

Stell grob ein, was du hast. Der Rechner schätzt, was du damit im Jahr sparst.

<div class="weit">

{{rechner}}

</div>

**Eine grobe Schätzung, kein Versprechen.** Wie sie entsteht, steht unter
[So rechnet der Rechner](#worth-how).

## Drei Verträge, die Geld bringen

EOS verschiebt deinen Strom in günstige Stunden. Wie viel das bringt, hängt an diesen drei Verträgen.
Du kannst mit einem anfangen und die anderen später dazunehmen.

(worth-tariff)=

### 1. Dynamischer Stromtarif

Der Strompreis folgt der Börse und ändert sich über den Tag. EOS lädt Akku und E-Auto in den billigen
Stunden.

<div class="steckbrief">

- **Lohnt sich** mit Akku oder E-Auto. Der Tarif allein bringt fast nichts. Wer sein Auto abends sofort
  lädt, zahlt damit sogar mehr.
- **Du brauchst** einen intelligenten Stromzähler (Smart Meter) und einen passenden Anbieter, zum
  Beispiel Tibber, aWATTar oder Rabot.
- **Eintragen** in [Schritt 2](energiezentrale-einrichten.md) auf der Seite *Wie bezahlst du deinen
  Strom?*

</div>

(worth-two-prices)=

#### Einfacher: Hoch- und Niedertarif

Nachts gilt ein billiger Preis, sonst ein teurer. Beide stehen fest im Vertrag, zum Beispiel bei
**Octopus Go** mit dem Niedertarif von 0 bis 5 Uhr. EOS lädt den Akku nachts nur so voll, wie du es am Tag
brauchst, und lässt Platz für die Sonne.

<div class="steckbrief">

- **Lohnt sich** mit Akku. Du kennst deine Preise vorher und musst keine Börse verfolgen. Hast du nur ein
  E-Auto, reicht oft ein Zeitplan in der Wallbox.
- **Du brauchst** einen Anbieter mit so einem Tarif und meist einen Smart Meter. Die Preise hängen von
  deinem Wohnort ab. Schau auch auf die Grundgebühr.
- **Eintragen** in [Schritt 2](energiezentrale-einrichten.md) auf der Seite *Wie bezahlst du deinen
  Strom?* mit **Feste Preise je nach Uhrzeit**.

</div>

Stell im Rechner oben **Hoch- und Niedertarif** ein und trag deine Preise ein. Du siehst dann beide Tarife
im Vergleich.

(worth-grid-fee)=

### 2. Netzentgelt nach Uhrzeit (§ 14a)

Ein Teil deines Strompreises geht an den Netzbetreiber. Mit dem sogenannten **Modul 3** ist dieser Teil
meist nachts billig und abends teuer. Zwischen beidem liegen je nach Ort 4 bis 20 Cent je Kilowattstunde.

<div class="steckbrief">

- **Lohnt sich** vor allem mit Wärmepumpe oder E-Auto, und mit Akku ohne Solaranlage.
- **Du brauchst** eine Wallbox, Wärmepumpe, Klimaanlage oder einen Akku mit mehr als 4,2 kW, angemeldet
  beim Netzbetreiber, und einen Smart Meter.
- **Eintragen** in [Schritt 2](energiezentrale-einrichten.md) auf der Seite *Günstigeres Netzentgelt?*
  Preise und Uhrzeiten stehen im Preisblatt deines Netzbetreibers.

</div>

- Modul 3 gibt es nur zusammen mit **Modul 1**. Das ist eine feste Ermäßigung von rund 110 bis 180 Euro im
  Jahr, auch ohne EOS.
- Bestellen kannst du beides bei deinem Stromanbieter. Frag ihn gleich, ob er die Ermäßigung an dich
  weitergibt, er muss das nicht.
- Dafür darf der Netzbetreiber diese Geräte bei Überlast für kurze Zeit auf 4,2 kW drosseln.

**Achtung:** Bei Tibber fehlt das Netzentgelt nach Uhrzeit in den Preisen, die EOS bekommt. Hast du
Modul 3, wähl als Tarif **Börsenpreis** statt Tibber und trag den Aufschlag ein.

(worth-market)=

### 3. Direktvermarktung

Du bekommst für deinen Solarstrom keine feste Vergütung mehr, sondern den Börsenpreis und einen Zuschlag
dazu, die Marktprämie. Der Akku kann Solarstrom dann abends verkaufen, wenn er teuer ist.

<div class="steckbrief">

- **Lohnt sich** fast nur mit großem Akku. Ohne Akku kosten die Gebühren mehr, als du gewinnst.
- **Du brauchst** einen Direktvermarkter, der kleine Anlagen nimmt, und einen Smart Meter. Rechne mit
  etwa 140 Euro Gebühren im Jahr.
- **Eintragen** in [Schritt 2](energiezentrale-einrichten.md) auf der Seite *Einspeisung*.

</div>

- Den Verkauf aus dem Akku musst du zusätzlich erlauben: beim Speicher mit **Entladen ins Netz erlauben**
  und in den Optionen unter **Netz & Grenzen** mit **Speichereinspeisung erlauben**.
- Lädt dein Akku auch aus dem Netz, gelten eigene Regeln dafür, was du als Solarstrom verkaufen darfst. Sie
  ändern sich gerade. Frag vorher deinen Direktvermarkter.

**Noch nicht an einer echten Anlage geprüft:** der Verkauf aus dem Akku über die Energiezentrale. Bleib
in den ersten Tagen dabei und schreib uns im
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), wie es läuft.

(worth-how)=

## So rechnet der Rechner

Er spielt ein ganzes Jahr Stunde für Stunde durch, von November 2025 bis Oktober 2026. Alles bleibt in
deinem Browser, es wird nichts verschickt.

<details class="mehr"><summary>Annahmen</summary>

- **Vergleich:** ein fester Preis, der in jedem Monat im Schnitt so viel kostet wie der dynamische. So
  zählt nur das Verschieben.
- **Strompreis:** Börsenpreis plus 15,5 Cent Aufschlag plus 19 % Mehrwertsteuer, im Schnitt rund 33 Cent.
- **Hoch- und Niedertarif:** deine Preise mit Steuern, billig von 0 bis 5 Uhr, das ganze Jahr. Voreingestellt
  ist ein Beispiel für Octopus Go: 16,5 und 26,5 Cent, 15 Euro Grundgebühr. Verglichen wird mit
  demselben festen Preis von rund 33 Cent. Sind deine Preise im Schnitt niedriger, zählt das mit. Das
  E-Auto lädt hier auch ohne EOS schon nachts, mit einem Zeitplan.
- **Grundgebühr:** 12 Euro im Monat, heute und beim dynamischen Tarif. Beim Hoch- und Niedertarif stellst du
  sie selbst ein, der Unterschied zählt mit.
- **Solaranlage:** 950 kWh je kWp im Jahr, 8 Cent feste Vergütung. Bei Direktvermarktung der Börsenpreis
  plus Marktprämie.
- **Akku:** halbe Größe als Leistung (10 kWh laden mit 5 kW), höchstens 10 kW. Beim Laden und Entladen
  gehen je 7 % verloren. EOS nutzt ihn nur, wenn eine Kilowattstunde mehr als 2 Cent bringt.
- **E-Auto:** hängt von 18 bis 7 Uhr an der Wallbox, 11 kW, 20 kWh auf 100 km. Laden mit Sonnenstrom am
  Tag ist nicht dabei.
- **Wärmepumpe:** zählt als Verbrauch, EOS verschiebt sie hier nicht.
- **Vorhersage:** Niemand kennt Wetter und Verbrauch genau. Deshalb zählen nur 80 % von dem, was mit
  perfekter Vorhersage möglich wäre. An einer echten Anlage waren es in 17 Wintertagen 85 %.
- **Direktvermarktung:** Der Akku lädt in jedem Monat entweder aus dem Netz, oder er verkauft Solarstrom.

</details>

<details class="mehr"><summary>Was fehlt</summary>

- **Der Smart Meter** kostet je nach Anlage etwa 50 bis 110 Euro im Jahr. Mit einer Solaranlage über 7 kW,
  einer Wallbox oder einer Wärmepumpe ist er meist ohnehin Pflicht.
- **Spülmaschine und Waschmaschine** bringen noch ein paar Euro dazu.
- **Kaufpreise** für Akku, Wallbox und Rechner sind nicht eingerechnet.
- **Dein Tag** sieht anders aus als der Durchschnitt. Andere Jahre und andere Tarife ändern das Ergebnis.

</details>

<details class="mehr"><summary>Woher die Zahlen kommen</summary>

- **Börsenpreise und deutsche Solarerzeugung:** Bundesnetzagentur | [SMARD.de](https://www.smard.de/),
  Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de)
- **Sonne und Temperatur:** [Open-Meteo](https://open-meteo.com/), Lizenz CC BY 4.0, ein Ort in der Mitte
  Deutschlands
- **Netzentgelte 2027 von 27 Netzbetreibern:**
  [Kilowattheim](https://kilowattheim.com/de/netzentgelt-14a/vergleich), Stand 24. Dezember 2026, Lizenz
  CC BY 4.0. Fünf davon sind noch vorläufig: EWE NETZ, N-ERGIE, Netz Leipzig, Netze Magdeburg und
  Westfalen Weser. Es gilt das Preisblatt deines Netzbetreibers.
- **Regeln zu § 14a:**
  [Bundesnetzagentur](https://www.bundesnetzagentur.de/DE/Vportal/Energie/SteuerbareVBE/start.html)
- **Gebühren der Direktvermarktung:** Beispielrechnung von
  [enerix](https://www.enerix.de/direktvermarktung-pv-strom/)
- **Gegenprobe:** Die
  [HTW Berlin](https://solar.htw-berlin.de/wp-content/uploads/MEISSNER-2026-Poster-Einfluss-dynamischer-Stromtarife-und-zeitvariabler-Netzentgelte-auf-Haushalte-mit-PV-Batteriespeichersystem.pdf)
  hat 27 Haushalte mit Akku durchgerechnet. Mit Solaranlage kamen im Schnitt 64 Euro im Jahr heraus, ohne
  Solaranlage 233 Euro. Der Rechner hier liegt mit 10 kWh Akku ähnlich.

</details>
