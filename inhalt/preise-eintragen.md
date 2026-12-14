% SPDX-License-Identifier: Apache-2.0
(tutorial-prices-page)=

# Strompreis und Gebühren eintragen

**Einstieg, Schritt 2 von 3** · [alle Schritte](anleitungen.md)

**Am Ende** stimmen die Kosten im Plan. Erst dann kann EOS richtig abwägen, ob sich Laden aus dem Netz
lohnt.

**Dauer:** etwa 15 Minuten · **Schwierigkeit:** leicht · Ein Wort unklar? Siehe [Begriffe](#terms-page).

## Du brauchst

- [ ] [Schritt 1](eos-installieren.md) erledigt, mit dem Börsenpreis. Mit festem Tarif brauchst du
  diese Seite nicht.
- [ ] deine Stromrechnung oder deinen Vertrag. Überlegst du erst zu wechseln: das Preisblatt des
  Tarifs, den du dir ansiehst.

## 1. Werte von der Rechnung holen

Auf Rechnung oder Preisblatt stehen die Werte meist unter *Preisbestandteile* oder *Arbeitspreis*.
Du brauchst:

- alle Gebühren je kWh **ohne** Mehrwertsteuer zusammengezählt: Netzentgelt, Abgaben, Umlagen und
  den Aufschlag deines Anbieters,
- die Mehrwertsteuer in Prozent.

Cent rechnest du in Euro um: 17 ct sind `0.17`. Findest du die Werte nicht, nimm zum Ausprobieren
`0.17` und `19`.

## 2. Im Setup eintragen

Im Menü **Setup**, Seite **Prices and fees**. `elecprice.provider` und `feedintariff.provider` aus
[Schritt 1](eos-installieren.md) bleiben, wie sie sind.

1. Stelle `elecfee.provider` auf `ElecFeeFixed`. Darunter erscheinen neue Karten.
2. Karte `elecfee.elecfeefixed.consumption_amt_kwh.windows` öffnen und unter **Add window** ein Fenster
   für den ganzen Tag anlegen: Startzeit `00:00`, Dauer `24 hours`, Wert deine Gebühren, zum Beispiel
   `0.17`. Startzeit und Dauer tippst du genau so ein.
3. Karte `elecfee.elecfeefixed.consumption_percent_amt.windows` öffnen und genauso ein Fenster anlegen:
   Startzeit `00:00`, Dauer `24 hours`, Wert `19`.

EOS rechnet dann: (Börsenpreis + Gebühren) × 1,19. Wechseln deine Netzentgelte je Tageszeit, legst du
statt eines Fensters mehrere an.

<!-- TODO: Eingabe der Zeitfenster am laufenden Dashboard nachspielen (geprüft nur am Quelltext),
Screenshot. -->

## 3. Prüfen

Im Menü **Prediction** liegt der Strompreis jetzt um deine Gebühren plus Mehrwertsteuer über dem
Börsenpreis.

## Klappt nicht?

- **Strom viel zu teuer:** Cent statt Euro eingetragen, also `17` statt `0.17`.
- **Mehrwertsteuer doppelt:** Gebühren schon mit Mehrwertsteuer eingetragen und zusätzlich `19`.
- **Warnzeichen bei Prices and fees:** `ElecFeeFixed` ist gewählt, aber noch kein Fenster angelegt.

## Weiter mit

Mit Home Assistant: erst [Wechselrichter in Home Assistant einbinden](wechselrichter-einbinden.md),
dann Schritt 3: [Akku steuern mit Home Assistant](akku-homeassistant.md). Für
[Deye](deye-einbinden.md) und das [Balkonkraftwerk mit Speicher](balkonkraftwerk-einbinden.md) gibt es
eigene Anleitungen.

Mit Node-RED: Schritt 3: [Akku steuern mit Node-RED](akku-nodered.md).
