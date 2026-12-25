% SPDX-License-Identifier: Apache-2.0
(tutorial-manual-setup-page)=

# Werte von Hand eintragen

Mit Home Assistant macht das die [Energiezentrale](energiezentrale-einrichten.md) für dich. Diese Seite
brauchst du nur ohne sie.

<div class="steckbrief">

- **Am Ende** siehst du in EOSdash, dem Dashboard von EOS, einen Plan für deine Anlage. Geschaltet wird
  nichts.
- **Dauer** etwa 30 Minuten
- **Du brauchst** ein laufendes EOS ([Schritt 1](eos-installieren.md)) und die Werte aus der Liste unten

</div>

## Leg dir bereit

- [ ] deine Adresse
- [ ] je Dachfläche: Leistung in kWp, Neigung, Himmelsrichtung
- [ ] deinen Wechselrichter: Nennleistung in kW (Datenblatt)
- [ ] deinen Akku: Kapazität laut Datenblatt in kWh, größte Lade- und Entladeleistung in kW (Datenblatt
  von Akku und Wechselrichter, der kleinere Wert zählt)
- [ ] deinen Jahresverbrauch in kWh (steht auf der Stromrechnung)
- [ ] deine Einspeisevergütung in Cent je kWh. Bekommst du keine, zum Beispiel beim Balkonkraftwerk,
  ist sie `0`.
- [ ] bei festem Stromtarif: deinen Preis in Cent je kWh

## 1. Setup ausfüllen

Öffne EOSdash und wähle im Menü **Setup**. Das Dashboard ist englisch. Oben stehen die Seiten des
Setups: Ein Haken heißt fertig, ein Warnzeichen heißt, dass noch etwas fehlt. Jede Einstellung ist
eine Karte: anklicken, den Wert ins Feld **update** tippen und Enter drücken, oder einen Wert
auswählen und **Set** klicken. Dezimalzahlen mit Punkt: `9.6`, nicht `9,6`. EOS speichert jeden Wert
von selbst.

EOS rechnet in Watt, Wattstunden und Euro: 5 kW sind `5000`, 10 kWh sind `10000`, 8 ct sind `0.08`.
Ausnahmen: Die PV-Leistung bleibt in kWp, der Jahresverbrauch in kWh.

Du füllst sechs Seiten aus. **Weather, Measurements und Home Assistant überspringst du.** Bei Weather
und Measurements bleibt danach ein Warnzeichen stehen. Das ist normal: Wetter braucht dieser Plan
nicht.

### Location

In Google Maps mit der rechten Maustaste auf dein Haus klicken. Die zwei Zahlen oben, zum Beispiel
`48.137, 11.575`, trägst du ein: die erste in `general.latitude`, die zweite in `general.longitude`.

### Horizons and energy management

Stelle `ems.mode` auf `OPTIMIZATION`. Als App in Home Assistant steht das schon so. Mit Docker steht
dort ab Werk `DISABLED`, dann rechnet EOS keinen Plan.

### PV system

EOS rechnet die PV-Prognose selbst, aus dem Wetter für deinen Standort.

1. Stelle `pvforecast.provider` auf `PVForecastAkkudoktor`.
2. Öffne die Karte `pvforecast.planes` und klicke für **jede Dachfläche** einmal auf **Add item**.
   Trage je Fläche ein:

| Feld | Bedeutung | Süddach | Ost/West |
| --- | --- | --- | --- |
| `peakpower` | Leistung der Fläche in kWp | `9.6` | `5.0` und `5.0` |
| `surface_tilt` | Neigung in Grad, flach = 0 | `30` | `15` und `15` |
| `surface_azimuth` | Richtung: Ost 90, **Süd 180**, West 270 | `180` | `90` und `270` |
| `inverter_paco` | Leistung des Wechselrichters in **Watt** | `10000` | `10000` und `10000` |

Hängen zwei Flächen an einem Wechselrichter, bekommt jede bei `inverter_paco` dessen volle Leistung.
Die übrigen Felder lässt du, wie sie sind.

Hast du eine Version vor 0.4.1, stell zusätzlich im Menü **Config** bei
`pvforecast.akkudoktor.backend` den Wert `local` ein. Sonst fragt EOS den überlasteten
Akkudoktor-Server. Noch genauer wird die Prognose später mit Messwerten, siehe
[Häufige Fragen](#tutorial-faq-pv-genauer).

### Prices and fees

EOS braucht für den Plan einen Strompreis und eine Einspeisevergütung.

1. Strompreis, je nach Tarif:
   - **Dynamischer Tarif**, oder du willst sehen, was er bringen würde: Stelle `elecprice.provider`
     auf `ElecPriceEnergyCharts`. Das ist der Börsenpreis von Energy-Charts, er gilt für Tibber,
     aWATTar und ähnliche Tarife. Bei `elecprice.energycharts.bidding_zone` lässt du für Deutschland
     `DE-LU` stehen, in Österreich wählst du `AT`. Ein Konto oder Zugangsschlüssel ist nicht nötig.
   - **Fester Tarif:** Stelle `elecprice.provider` auf `ElecPriceFixed`. Öffne dann die Karte
     `elecprice.elecpricefixed.elecprice_marketprice_amt_kwh.windows` und lege unter **Add window**
     ein Fenster für den ganzen Tag an: Startzeit `00:00`, Dauer `24 hours`, Wert dein Preis je kWh
     mit allen Abgaben. 32 ct sind `0.32`.
2. Einspeisevergütung: Stelle `feedintariff.provider` auf `FeedInTariffFixed`. Öffne die Karte
   `feedintariff.feedintarifffixed.feed_in_tariff_amt_kwh.windows` und lege genauso ein Fenster für
   den ganzen Tag an. 8 ct sind `0.08`. Verkaufst du deinen Solarstrom über
   [Direktvermarktung](#worth-market), stellst du stattdessen `FeedInTariffEnergyCharts` ein, das ist
   der Börsenpreis.

Startzeit und Dauer tippst du genau so ein, wie sie hier stehen.

### Load

Stelle `load.provider` auf `LoadAkkudoktor` und trage deinen Jahresverbrauch in
`load.loadakkudoktor.loadakkudoktor_year_energy_kwh` ein, zum Beispiel `4000`.

### Devices

EOS braucht **Akku und Wechselrichter**. Ohne Wechselrichter rechnet es keinen Plan. Die Einheiten
sind **Wattstunden und Watt**.

1. Karte `devices.batteries` öffnen, bei *Entry name / key* den Namen `battery1` eintragen und
   **Add entry** klicken. Im neuen Eintrag:

   | Feld | Bedeutung | Beispiel |
   | --- | --- | --- |
   | `profile_adjustment.nominal_capacity_wh` | Kapazität laut Datenblatt | 10 kWh = `10000` |
   | `profile_adjustment.max_charge_power_w` | größte Ladeleistung | 5 kW = `5000` |
   | `profile_adjustment.max_discharge_power_w` | größte Entladeleistung | 5 kW = `5000` |
   | `min_soc_percentage` | Mindest-Ladestand, falls dein Wechselrichter einen hat | 15 % = `15` |

   Nennt das Datenblatt Ampere statt Watt, rechne Strom mal Akkuspannung: 100 A bei 51,2 V sind rund
   5 kW. Der Mindest-Ladestand ist der Wert, unter den dein Akku im Alltag nicht entladen soll.

   Balkonkraftwerk mit Speicher? Die passenden Werte stehen unter
   [Werte für EOS prüfen](#inverter-ha-balcony-values).

2. Karte `devices.inverters` öffnen, den Namen `inverter1` eintragen und **Add entry** klicken. Im
   neuen Eintrag:

   | Feld | Bedeutung | Beispiel |
   | --- | --- | --- |
   | `profile_adjustment.nominal_power_w` | Nennleistung des Wechselrichters | 10 kW = `10000` |
   | `battery_id` | der Name deines Akkus | `battery1` |

Die Seite **Finish** zeigt dir, ob auf einer Seite noch etwas fehlt. Den Wechselrichter prüft sie
nicht: Fehlt er oder seine `battery_id`, zeigt Finish Haken, aber es kommt kein Plan.

<!-- TODO: Klicks und Feldnamen am laufenden Dashboard nachspielen (geprüft nur am Quelltext:
wizard.py, mapcard.py, itemscard.py), Screenshots je Seite. -->

## 2. Plan ansehen

- Menü **Prediction**: PV-Prognose und Strompreis für die nächsten Stunden.
- Menü **Plan**: Etwa 5 Minuten nach deinem letzten Eintrag steht hier der Plan. *Total costs* und
  *Total revenues* sind Kosten und Einnahmen im Planungszeitraum. Das Diagramm zeigt, wann der Akku
  lädt, hält oder entlädt.

Geschafft. Mit festem Tarif zeigt der Plan, was deine Anlage ohnehin tut. Mit dem Börsenpreis siehst
du, wann EOS den Akku aus dem Netz laden würde.

Zwei Dinge fehlen dem Plan noch: EOS kennt deinen Ladestand nicht und rechnet mit leerem Akku. Und
mit dem Börsenpreis sind die Kosten zu niedrig, weil Netzentgelte und Abgaben fehlen.

## Klappt nicht?

- **Plan bleibt leer:** `ems.mode` steht auf `DISABLED`, es fehlt der Wechselrichter mit `battery_id`,
  oder es fehlt die Einspeisevergütung. Die ersten beiden zeigt die Seite **Finish** nicht an.
- **Kein Plan, im Dashboard steht „Can not retrieve optimization solution … 404“:** Meist fehlt die
  PV-Prognose, siehe [Häufige Fragen](#tutorial-faq-kein-plan).
- **Keine PV-Prognose:** Bei einer Dachfläche fehlt `inverter_paco`. Vor Version 0.4.1 steht oft auch
  `pvforecast.akkudoktor.backend` noch auf `remote`, siehe Abschnitt *PV system*.
- **PV zur falschen Tageszeit:** Richtung falsch. Süden ist `180`, nicht `0`.
- **Akku wirkt winzig:** kWh statt Wh eingetragen. 10 kWh sind `10000`.
