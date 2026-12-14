% SPDX-License-Identifier: Apache-2.0
(tutorials-page)=

# EOS einrichten

Drei Schritte führen dich vom ersten Plan bis zum Akku, der dem Plan folgt. Jede Anleitung endet mit
einem sichtbaren Ergebnis. Fachwörter erklärt die Seite [Begriffe](#terms-page).

<!-- pyml disable line-length -->
| Schritt | Anleitung | Am Ende |
| --- | --- | --- |
| Vorbereitung, nur falls nötig | [Rechner vorbereiten](rechner-vorbereiten.md) | Home Assistant OS oder Docker läuft |
| 1 | [EOS installieren und ersten Plan ansehen](eos-installieren.md) | Plan im Dashboard, nichts geschaltet |
| 2 | [Strompreis und Gebühren eintragen](preise-eintragen.md) | Kosten im Plan stimmen |
| Vorbereitung für Schritt 3 | [Wechselrichter in Home Assistant einbinden](wechselrichter-einbinden.md) | Ladestand sichtbar, Netzladen schaltbar |
| 3 | [Akku steuern mit Home Assistant](akku-homeassistant.md), noch ungetestet | Akku folgt dem Plan |
| 3 | oder [Akku steuern mit Node-RED](akku-nodered.md), in Arbeit | Akku folgt dem Plan |
<!-- pyml enable line-length -->

**Wie lange dauert es?** Bis zum ersten Plan etwa eine halbe Stunde, mit neuem Raspberry Pi eine
Stunde mehr. Bis der Akku dem Plan folgt, rechne mit zwei Abenden und einem Tag zum Zuschauen.

**Fester Stromtarif?** Dann reicht Schritt 1: Du siehst, was deine Anlage tut. Schritt 2 und 3 lohnen
sich erst mit einem dynamischen Tarif.

**Welcher Wechselrichter?** Unter
[Wechselrichter in Home Assistant einbinden](wechselrichter-einbinden.md) stehen die passenden
Integrationen für Fronius, Huawei, Sungrow und andere. Eigene Anleitungen gibt es für
[Deye](deye-einbinden.md) und das [Balkonkraftwerk mit Speicher](balkonkraftwerk-einbinden.md).

## Danach (geplant)

- E-Auto günstig laden, zum Beispiel mit evcc
- Spül- und Waschmaschine oder Trockner verschieben
- Wärmepumpe oder Klimagerät steuern
- einen weiteren Wechselrichter oder Akku anbinden

```{toctree}
:hidden:

rechner-vorbereiten.md
eos-installieren.md
preise-eintragen.md
wechselrichter-einbinden.md
akku-homeassistant.md
akku-nodered.md
haeufige-fragen.md
```
