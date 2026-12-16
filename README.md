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

## Aufbau

| Ordner oder Datei | Inhalt |
|---|---|
| `inhalt/` | eine Markdown-Datei je Seite |
| `inhalt/bilder/` | Bilder |
| `vorlage/` | HTML-Rahmen, CSS und JavaScript |
| `bau.py` | baut die Seite nach `site/` und prüft alle Links |
| `.github/workflows/pages.yml` | baut und veröffentlicht bei jedem Speichern auf `main` |

Marken wie `(tutorial-faq-kein-plan)=` über einer Überschrift werden zu Ankern. Darauf verlinkst du
mit `[Text](#tutorial-faq-kein-plan)`, auch von anderen Seiten aus. Die Reihenfolge der Seiten steht
in `bau.py` unter `SEITEN`.

## Lokal ansehen

```
pip install markdown-it-py==4.3.0 mdit-py-plugins==0.7.0
python bau.py
```

Danach liegt die Seite in `site/`. Die Link-Prüfung am Ende muss „ohne Befund“ melden.

## Schreibregeln

- Du-Form, kurze Sätze, einfache Wörter. Fachwörter beim ersten Mal erklären.
- Handgriffe als nummerierte Schritte, je Schritt eine Sache.
- Keine Kürzel. Titel nennen die Tätigkeit und heißen überall gleich.
- Werte und Menünamen so schreiben, wie sie im Dashboard stehen.
