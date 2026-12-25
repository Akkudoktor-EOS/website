% SPDX-License-Identifier: Apache-2.0
(tutorial-prices-page)=

# Strompreis und Gebühren eintragen

Mit der [Energiezentrale](energiezentrale-einrichten.md) oder mit festem Tarif brauchst du diese Seite
nicht.

<div class="steckbrief">

- **Am Ende** stimmen die Kosten im Plan. Erst dann kann EOS abwägen, ob sich Laden aus dem Netz lohnt.
- **Dauer** etwa 15 Minuten
- **Du brauchst** deine [Werte in EOS](eos-selbst-einrichten.md), eingestellt auf den Börsenpreis, und
  deine Stromrechnung oder das Preisblatt des Tarifs, den du dir ansiehst

</div>

## 1. Werte von der Rechnung holen

Auf Rechnung oder Preisblatt stehen die Werte meist unter *Preisbestandteile* oder *Arbeitspreis*.
Du brauchst:

- alle Gebühren je kWh **ohne** Mehrwertsteuer zusammengezählt: Netzentgelt, Abgaben, Umlagen und
  den Aufschlag deines Anbieters,
- die Mehrwertsteuer in Prozent.

Cent rechnest du in Euro um: 17 ct sind `0.17`. Findest du die Werte nicht, nimm zum Ausprobieren
`0.17` und `19`.

## 2. Im Setup eintragen

Im Menü **Setup**, Seite **Prices and fees**. `elecprice.provider` und `feedintariff.provider` bleiben,
wie sie sind.

1. Stelle `elecfee.provider` auf `ElecFeeFixed`. Darunter erscheinen neue Karten.
2. Karte `elecfee.elecfeefixed.consumption_amt_kwh.windows` öffnen und unter **Add window** ein Fenster
   für den ganzen Tag anlegen: Startzeit `00:00`, Dauer `24 hours`, Wert deine Gebühren, zum Beispiel
   `0.17`. Startzeit und Dauer tippst du genau so ein.
3. Karte `elecfee.elecfeefixed.consumption_percent_amt.windows` öffnen und genauso ein Fenster anlegen:
   Startzeit `00:00`, Dauer `24 hours`, Wert `19`.

EOS rechnet dann: (Börsenpreis + Gebühren) × 1,19. Hängt dein Netzentgelt von der Uhrzeit ab
([§ 14a, Modul 3](#worth-grid-fee)), legst du statt eines Fensters mehrere an.

<!-- TODO: Eingabe der Zeitfenster am laufenden Dashboard nachspielen (geprüft nur am Quelltext),
Screenshot. -->

## 3. Prüfen

Im Menü **Prediction** liegt der Strompreis jetzt um deine Gebühren plus Mehrwertsteuer über dem
Börsenpreis.

## Klappt nicht?

- **Strom viel zu teuer:** Cent statt Euro eingetragen, also `17` statt `0.17`.
- **Mehrwertsteuer doppelt:** Gebühren schon mit Mehrwertsteuer eingetragen und zusätzlich `19`.
- **Warnzeichen bei Prices and fees:** `ElecFeeFixed` ist gewählt, aber noch kein Fenster angelegt.
