# Hinweise für Claude und andere KI-Assistenten

Diese Datei sagt, wie du an https://eos.akkudoktor.net/ arbeitest. Aufbau, Bausteine und Bau stehen in der
[README](README.md), lies sie zuerst.

## Regeln

- **Leser:** Menschen ohne Vorwissen. Kurze Sätze, du-Form, jeder Schritt ein Klick.
- **Nur Belegtes schreiben.** Jede neue Aussage braucht einen Beleg: Code oder Doku der Energiezentrale in der
  genannten Version, Unterlagen des Herstellers oder ein Test am Gerät. Ohne Beleg weglassen oder offen sagen, dass
  es ungeprüft ist. Belege gehören in den Pull Request, nicht auf die Seite.
- **Texte anderer nicht streichen.** Fällt dir dort etwas Falsches auf, melde es.
- **Beschriftungen wörtlich** übernehmen, aus `custom_components/eos_energiezentrale/translations/de.json` und
  `energy/i18n/de.json` im Repo [EOS-Energiezentrale](https://github.com/Akkudoktor-EOS/EOS-Energiezentrale).
- **Keine echten Daten** in Text und Bild: keine Seriennummern, Adressen, IP-Adressen, Namen oder Passwörter.

## Gerät aufnehmen oder ändern

Ablauf in der README unter „Neues Gerät aufnehmen“. Der Stand (`erprobt`, `im Praxistest`, `kurz getestet`,
`nur simuliert`, `nur planen`) ist oben in `inhalt/geraete.md` erklärt. Er muss überall gleich sein: in
`geraete.md`, in `start.html` und auf der Seite des Geräts. Als Beleg dient `docs/PLUGINS.md` der Energiezentrale.

## Neue Version der Energiezentrale

Es gibt nur Gegenwart (aktuelle Version, Vorabversionen eingeschlossen, ohne Zusatz) und Zukunft (`*` in Listen,
„ab …“ im Text).

1. **Was ist drin?** Lies die Release Notes, `CHANGELOG.md` und `docs/PLUGINS.md` am Tag der neuen Version, nicht auf
   `main`. Was erst auf `main` steht, bleibt Zukunft.
2. **Alle Stellen finden:**

   ```bash
   grep -rnE 'Vorabversion|rc[0-9]|ab 1\.|Stand 1\.' inhalt README.md
   ```

   Dazu die Sternchen in `geraete.md` (dort `\*`) und `start.html`. Versionen von EOS selbst, von Firmware und von
   anderen Programmen bleiben, wie sie sind.
3. **Zukunft wird Gegenwart:** Bei allem, was jetzt enthalten ist, `*` und „ab …“ entfernen.
4. **Versionsnummer** austauschen in `geraete.md`, `start.html`, `energiezentrale-einrichten.md` und überall, wo
   „Stand“ davorsteht. Bei „Stand …“ vorher prüfen, ob die Aussage noch stimmt.
5. **Fertige Version statt Vorabversion?** Dann entfallen die Anleitungen zum Einschalten der Vorabversionen in
   `geraete.md` (Marke `devices-beta`) und in `energiezentrale-einrichten.md`, dazu alle Links auf `devices-beta`.
   Gibt es nichts Zukünftiges mehr, entfällt auch die Erklärung des Sternchens.
6. **Bilder und Beschriftungen** mit der neuen Version vergleichen.
7. **Bauen**, bis „Link-Prüfung: ohne Befund“ erscheint. Dann Schritt 2 wiederholen und jeden Treffer erklären können.

## Bauen

```bash
uv run --no-project --with markdown-it-py==4.3.0 --with mdit-py-plugins==0.7.0 python bau.py
```

Danach `site/index.html` im Browser öffnen. `site/` und `vorschau/` gehören nicht ins Repo. Gespeichert auf `main`
ist sofort öffentlich, deshalb Änderungen als Pull Request vorlegen.
