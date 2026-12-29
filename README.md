# eos.akkudoktor.net

Hier liegen die Texte von https://eos.akkudoktor.net/, der zentralen Seite zu Akkudoktor EOS:
Anleitungen, Häufige Fragen und die Wege ins Forum und zu GitHub.

Fragen zu EOS gehören ins [Akkudoktor-Forum](https://akkudoktor.net/c/akkudoktor-eos/131),
Fehler im Programm ins [EOS-Repo](https://github.com/Akkudoktor-EOS/EOS/issues/new/choose).

## Etwas ändern

1. Unten auf jeder Seite steht **Diese Seite auf GitHub verbessern**. Der Link öffnet die passende
   Datei im Editor von GitHub.
2. Text ändern und speichern.
   - Ohne Schreibrecht wird daraus ein Pull Request. Das Team schaut drüber und übernimmt ihn.
   - Wer im Team `website` ist, darf direkt auf `main` speichern.
3. Nach jedem Speichern auf `main` baut GitHub die Seite neu. Nach etwa einer Minute ist sie online.
   Vorher prüft niemand. Größere Änderungen deshalb lieber als Pull Request.

## Aufbau der Seite

| Bereich | Seiten |
|---|---|
| Start | was EOS macht, die drei Schritte, was man braucht |
| Lohnt es sich? | Rechner und die drei Verträge, die Geld bringen, dazu „Passt EOS zu mir?“ |
| Einrichten | Schritt 1 bis 3, davor bei Bedarf „Rechner vorbereiten“ |
| Geräte | Geräteliste mit Stand, dazu je eine Seite für Wechselrichter und Speicher, Wallbox, Balkonkraftwerk und Haushaltsgeräte |
| Hilfe | Häufige Fragen, Begriffe |
| Von Hand | der Weg ohne Energiezentrale, für Fortgeschrittene |

| Ordner oder Datei | Inhalt |
|---|---|
| `inhalt/` | eine Markdown-Datei je Seite, nur die Startseite ist HTML (`start.html`) |
| `inhalt/bilder/` | Bilder |
| `vorlage/` | HTML-Rahmen, CSS, JavaScript, Symbole und Zeichnungen (`bausteine.py`) |
| `vorlage/rechner.js` | der Rechner auf „Lohnt es sich?“, seine Annahmen stehen oben in der Datei |
| `vorlage/rechner-daten.json` | seine Zahlen: Börsenpreise, Sonne, Verbrauch und Netzentgelte |
| `AGENTS.md` | Regeln für Claude und andere KI-Assistenten, mit Ablauf für neue Versionen |
| `bau.py` | baut die Seite nach `site/` und prüft Links und HTML |
| `.github/workflows/pages.yml` | baut und veröffentlicht bei jedem Speichern auf `main` |

Die Seite lädt nichts von außen: keine Schriften, keine Skripte, keine fremden Bilder.

## Bausteine in den Texten

- Absätze, die mit **So sieht es richtig aus:**, **Achtung:** oder **Noch nicht am Gerät getestet:**
  beginnen, werden zu farbigen Kästen. Folgt auf „So sieht es richtig aus“ ein Bild, steht es daneben.
- `<div class="steckbrief">` um die Liste mit **Am Ende**, **Dauer** und **Du brauchst**
- `<div class="handlungen">` um nummerierte Schritte, `<div class="handlungen galerie">` mit Bild je Schritt
- `<details class="mehr">` für alles, was nur wenige brauchen
- `<span class="stand gut">erprobt</span>` in der Geräteliste, auch `halb`, `offen` und `nein`
- Marken wie `(tutorial-faq-kein-plan)=` über einer Überschrift werden zu Ankern. Darauf verlinkst du mit
  `[Text](#tutorial-faq-kein-plan)`, auch von anderen Seiten aus.

## Neue Seite aufnehmen

1. Markdown-Datei in `inhalt/` anlegen, erste Überschrift mit `#`.
2. In `bau.py` eintragen: `SEITEN` (Name, Datei, Beschreibung), `LEISTEN` (Leiste unter dem Kopf) und
   `FUSS`. Bei Bedarf auch `WEITER` (Karte am Seitenende).
3. Lokal bauen, bis die Prüfung ohne Befund endet.

Fällt eine Seite weg oder heißt sie anders, kommt ihre alte Adresse in `UMLEITUNGEN`. Links zeigen auch
aus dem Forum, der EOS-Doku und der Energiezentrale hierher.

## Neues Gerät aufnehmen

1. Zeile in der Geräteliste (`inhalt/geraete.md`). Sie ist der Einstieg: Der Name führt zur Anleitung.
2. Reicht ein Satz wie „Modbus TCP einschalten“? Dann bleibt es bei der Zeile. Eine eigene Seite bekommt ein
   Gerät erst, wenn mehrere Schritte nötig sind.
3. Eine eigene Seite kommt in `bau.py` in `UNTERSEITEN`, nicht in `LEISTEN`: In der Leiste stehen nur Gerätearten.
4. Der Aufbau ist immer gleich: *Geht es mit deinem Gerät?*, *1. Am Gerät vorbereiten*, *2. In der
   Energiezentrale anlegen*, *3. Wenn EOS steuern soll*, *Klappt nicht?*
5. Eigene Automationen ohne Energiezentrale gehören zu „Von Hand“.

## Versionen

Es gibt nur zwei Stände:

- **Gegenwart:** die aktuelle Version, Vorabversionen eingeschlossen. Dafür steht nichts dabei.
- **Zukunft:** was darin noch fehlt. In Listen ein `*`, im Text „ab 1.4.0“.

Kommt eine neue Version, passt du sie an diesen Stellen an: `geraete.md`, `start.html`, `energiezentrale-einrichten.md` und alles, was „ab …“ sagt. Den Ablauf Schritt für Schritt beschreibt [AGENTS.md](AGENTS.md).

## Rechner aktuell halten

Der Rechner läuft im Browser des Besuchers und schickt nichts weg. Einmal im Jahr, wenn die neuen
Netzentgelte feststehen, brauchen seine Zahlen einen Blick:

- **Netzentgelte:** in `vorlage/rechner-daten.json` bei `betreiber`, netto in Cent. `nt` billig, `st` normal,
  `ht` teuer, `niedrig` und `hoch` die Uhrzeiten, `gilt` 0 ganzes Jahr, 1 April bis September, 2 Oktober bis
  März. Das Jahr steht in `netzentgelt_jahr`.
- **Börsenpreise und Sonne:** ein Jahr in Stundenwerten, Quellen und Lizenzen stehen auf der Seite selbst.
- **Gebühren und Vergütung:** oben in `vorlage/rechner.js`, dort stehen auch die Stunden des Niedertarifs.
- **Vorgaben beim Hoch- und Niedertarif:** `REGLER_ZWEI` in `vorlage/bausteine.py`.

Ändert sich etwas, passt du auch die Texte in `inhalt/lohnt-sich.md` an: Annahmen, Jahr und Quellen.

## Lokal ansehen

```
pip install markdown-it-py==4.3.0 mdit-py-plugins==0.7.0
python bau.py
```

Oder ohne Installation:

```
uv run --no-project --with markdown-it-py==4.3.0 --with mdit-py-plugins==0.7.0 python bau.py
```

Danach liegt die Seite in `site/`, eine Vorschau in einer einzigen Datei in `vorschau/index.html`. Die
Prüfung am Ende muss „ohne Befund“ melden.

## Schreibregeln

- Du-Form, kurze Sätze, einfache Wörter. Fachwörter beim ersten Mal erklären.
- Handgriffe als nummerierte Schritte, je Schritt eine Sache.
- Keine Kürzel. Titel nennen die Tätigkeit und heißen überall gleich.
- Werte und Menünamen so schreiben, wie sie im Programm stehen.
- Bilder als PNG oder JPEG und ohne private Daten: keine Adressen, Koordinaten, Namen oder Seriennummern.
