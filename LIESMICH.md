# Akkudoktor EOS: zentrale Seite

Diese Seite entsteht aus den Markdown-Dateien im Ordner `inhalt/`. Sie läuft als GitHub Pages unter
eos.akkudoktor.net. Ein Bau-Skript (`bau.py`) macht daraus die fertigen Seiten.

## Text auf GitHub ändern

1. Im Ordner `inhalt/` die Markdown-Datei öffnen, zum Beispiel `haeufige-fragen.md`.
2. Auf den Stift klicken („Edit this file“), Text ändern, speichern („Commit changes“) auf `main`.
3. Nach etwa einer Minute ist die Seite neu. Der Fortschritt steht unter „Actions“.

Die Startseite ist `inhalt/start.md`, die Schrittfolge steht in `inhalt/anleitungen.md`.

## Lokal bauen

```powershell
pip install markdown-it-py==4.3.0 mdit-py-plugins==0.7.0
python bau.py
```

Oder ohne Installation: `uv run --no-project --with markdown-it-py==4.3.0 --with mdit-py-plugins==0.7.0 python bau.py`

Die fertige Seite liegt in `site\`, eine Ein-Datei-Vorschau in `vorschau\index.html`. Am Ende läuft die
Link-Prüfung. Erwartet: `Link-Prüfung: ohne Befund`. Bei einem Befund nennt das Skript Seite und Link.

## Neue Seite aufnehmen

1. Markdown-Datei in `inhalt/` anlegen (mit `# Überschrift` in der ersten Zeile). Bilder kommen nach `inhalt/bilder/`.
2. In `bau.py` oben eintragen: `SEITEN` (Kurzname und Datei), bei Bedarf `SCHRITTE` (Schrittleiste) und
   `BLAETTERN` (zurück/weiter). Das Hauptmenü steht in `MENUE`.
3. Lokal bauen, bis die Link-Prüfung ohne Befund endet, dann auf `main` hochladen.

Die Seite lädt nichts von außen: keine Schriften, keine Skripte, keine fremden Bilder. Links zwischen den
Seiten sind relativ.
