% SPDX-License-Identifier: Apache-2.0
(tutorial-install-page)=

# EOS installieren und ersten Plan ansehen

**Einstieg, Schritt 1 von 3** · [alle Schritte](anleitungen.md)

**Am Ende** siehst du im Dashboard einen Plan für deine Anlage: wann der Akku laden oder entladen würde.
**Geschaltet wird nichts**, du kannst also nichts kaputt machen.

**Dauer:** etwa 30 Minuten, wenn Home Assistant OS oder Docker schon läuft · **Schwierigkeit:** leicht · Ein
Wort unklar? Siehe [Begriffe](#terms-page).

<!-- TODO: Screenshot des fertigen Plans hier einfügen; Dauer im Neulingstest messen. -->

## Du brauchst

- [ ] einen Rechner mit **Home Assistant OS** oder **Docker**. Noch keinen? Dann zuerst
  [Rechner vorbereiten](rechner-vorbereiten.md).
- [ ] deine Adresse
- [ ] je Dachfläche: Leistung in kWp, Neigung, Himmelsrichtung
- [ ] deinen Wechselrichter: Nennleistung in kW (Datenblatt)
- [ ] deinen Akku: Kapazität laut Datenblatt in kWh, größte Lade- und Entladeleistung in kW (Datenblatt von
  Akku und Wechselrichter, der kleinere Wert zählt)
- [ ] deinen Jahresverbrauch in kWh (steht auf der Stromrechnung)
- [ ] deine Einspeisevergütung in Cent je kWh. Bekommst du keine, zum Beispiel beim Balkonkraftwerk,
  ist sie `0`.
- [ ] bei festem Stromtarif: deinen Preis in Cent je kWh

## 1. EOS starten

### Mit Home Assistant OS

1. Klicke auf diesen Knopf. Er öffnet dein Home Assistant und trägt die Quelle für EOS ein. Beim
   ersten Mal fragt die Seite nach der Adresse deines Home Assistant, meist
   `http://homeassistant.local:8123`.

   [![EOS-Quelle zu Home Assistant hinzufügen](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FAkkudoktor-EOS%2FEOS)

   Klappt der Knopf nicht: *Einstellungen → Add-ons → Add-on-Store*, oben rechts *⋮ → Repositories*,
   dort `https://github.com/Akkudoktor-EOS/EOS` eintragen. Je nach Version heißt der Punkt *Add-ons*
   oder *Apps*.
2. Im Add-on-Store **Akkudoktor-EOS** installieren und starten, dann **Open Web UI** klicken. Das
   Installieren dauert auf einem Raspberry Pi einige Minuten.

### Mit Docker

Mit Docker kannst du den Akku später nur über Node-RED steuern, und diese Anleitung ist noch nicht
fertig. Für [Schritt 3](akku-homeassistant.md) mit Home Assistant brauchst du das Add-on.

1. Lege einen Ordner `eos` an und darin die Datei `docker-compose.yaml` mit diesem Inhalt. Ersetze
   `hier-ein-langes-zufaelliges-wort` durch ein langes Wort, das du dir ausdenkst. Damit sichert das
   Dashboard deine Anmeldung; merken musst du es dir nicht.

   ```yaml
   services:
     eos:
       image: akkudoktor/eos:latest
       container_name: akkudoktoreos
       restart: unless-stopped
       environment:
         - OPENBLAS_NUM_THREADS=1
         - OMP_NUM_THREADS=1
         - MKL_NUM_THREADS=1
         - EOS_SERVER__HOST=0.0.0.0
         - EOS_SERVER__PORT=8503
         - EOS_SERVER__EOSDASH_HOST=0.0.0.0
         - EOS_SERVER__EOSDASH_PORT=8504
         - EOS_SERVER__EOSDASH_SESSKEY=hier-ein-langes-zufaelliges-wort
       ports:
         - "8503:8503"
         - "8504:8504"
       volumes:
         - ./data:/data
   ```

   Auf dem Raspberry Pi geht das mit `mkdir eos && cd eos && nano docker-compose.yaml`: Inhalt per
   Rechtsklick einfügen, *Strg+O*, *Enter*, *Strg+X*.
2. Im Ordner `eos` den Befehl `docker compose up -d` eingeben. Beim ersten Mal dauert das ein paar Minuten.
3. Im Browser `http://<adresse-des-rechners>:8504` öffnen, auf dem Laptop selbst `http://localhost:8504`.
   Die Adresse zeigt auf dem Pi der Befehl `hostname -I`.

**So sieht es richtig aus:** Das Dashboard EOSdash öffnet sich, oben steht ein Menü.

## 2. Setup ausfüllen

Wähle im Menü **Setup**. Das Dashboard ist englisch. Oben stehen die Seiten des Setups: Ein Haken
heißt fertig, ein Warnzeichen heißt, dass noch etwas fehlt. Jede Einstellung ist eine Karte: anklicken,
den Wert ins Feld **update** tippen und Enter drücken, oder einen Wert auswählen und **Set** klicken.
Dezimalzahlen mit Punkt: `9.6`, nicht `9,6`. EOS speichert jeden Wert von selbst.

EOS rechnet in Watt, Wattstunden und Euro: 5 kW sind `5000`, 10 kWh sind `10000`, 8 ct sind `0.08`.
Ausnahmen: Die PV-Leistung bleibt in kWp, der Jahresverbrauch in kWh.

Du füllst sechs Seiten aus. **Weather, Measurements und Home Assistant überspringst du.** Bei Weather
und Measurements bleibt danach ein Warnzeichen stehen. Das ist normal: Wetter braucht dieser Plan
nicht, die Messwerte kommen in Schritt 3.

### Location

In Google Maps mit der rechten Maustaste auf dein Haus klicken. Die zwei Zahlen oben, zum Beispiel
`48.137, 11.575`, trägst du ein: die erste in `general.latitude`, die zweite in `general.longitude`.

### Horizons and energy management

Stelle `ems.mode` auf `OPTIMIZATION`. Als Home-Assistant-Add-on steht das schon so. Mit Docker steht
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

3. Öffne oben das Menü **Config** und tippe ins Suchfeld `backend`.
4. Stelle bei `pvforecast.akkudoktor.backend` den Wert `local` ein und klick auf **Set**.
5. Geh zurück ins Menü **Setup** und mach weiter mit *Prices and fees*.

`local` ist wichtig: Mit `remote` fragt EOS den Akkudoktor-Server, und der ist überlastet. Noch
genauer wird die Prognose später mit Messwerten, siehe [Häufige Fragen](#tutorial-faq-pv-genauer).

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
   den ganzen Tag an. 8 ct sind `0.08`.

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
   [Werte aus Schritt 1 prüfen](#inverter-ha-balcony-values).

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

## 3. Plan ansehen

- Menü **Prediction**: PV-Prognose und Strompreis für die nächsten Stunden.
- Menü **Plan**: Etwa 5 Minuten nach deinem letzten Eintrag steht hier der Plan. *Total costs* und *Total revenues*
  sind Kosten und Einnahmen im Planungszeitraum. Das Diagramm zeigt, wann der Akku lädt, hält oder
  entlädt.

Geschafft. Mit festem Tarif zeigt der Plan, was deine Anlage ohnehin tut. Mit dem Börsenpreis siehst
du, wann EOS den Akku aus dem Netz laden würde.

Zwei Dinge fehlen dem Plan noch: EOS kennt deinen Ladestand nicht und rechnet mit leerem Akku. Und
mit dem Börsenpreis sind die Kosten zu niedrig, weil Netzentgelte und Abgaben fehlen.

<!-- TODO: Screenshots von Prediction und Plan. -->

## Klappt nicht?

- **Add-on öffnet sich nicht (Home Assistant):** Nach dem Start ein, zwei Minuten warten. Im Add-on
  zeigt der Reiter *Protokoll*, woran es hängt.
- **„502 Bad Gateway“ beim Öffnen (Home Assistant):** Add-on auf Version 0.4.0 oder neuer
  aktualisieren, siehe [Häufige Fragen](#tutorial-faq-502).
- **Add-on startet nicht, im Protokoll steht „X86_V2“:** Bei einer virtuellen Maschine in Proxmox den
  CPU-Typ auf `host` stellen, siehe [Häufige Fragen](#tutorial-faq-x86).
- **Konfigurationsdatei nicht zu finden:** Brauchst du nicht, alles geht im Dashboard, siehe
  [Häufige Fragen](#tutorial-faq-einstellungen).
- **Dashboard geht nicht auf (Docker):** `docker ps` eingeben. Fehlt die Zeile `akkudoktoreos`, im Ordner `eos`
  noch einmal `docker compose up -d`. Ist Port 8504 belegt, in der Datei `"8506:8504"` schreiben und
  `…:8506` öffnen.
- **Plan bleibt leer:** `ems.mode` steht auf `DISABLED`, es fehlt der Wechselrichter mit `battery_id`,
  oder es fehlt die Einspeisevergütung. Die ersten beiden zeigt die Seite **Finish** nicht an.
- **Kein Plan, im Dashboard steht „Can not retrieve optimization solution … 404“:** Meist fehlt die
  PV-Prognose, siehe [Häufige Fragen](#tutorial-faq-kein-plan).
- **Keine PV-Prognose:** `pvforecast.akkudoktor.backend` steht noch auf `remote`, siehe Schritt
  *PV system*. Oder bei einer Dachfläche fehlt `inverter_paco`.
- **PV zur falschen Tageszeit:** Richtung falsch. Süden ist `180`, nicht `0`.
- **Akku wirkt winzig:** kWh statt Wh eingetragen. 10 kWh sind `10000`.

## Weiter mit

- Mit Börsenpreis: [Schritt 2: Strompreis und Gebühren eintragen](preise-eintragen.md)
- Mit festem Tarif bist du hier fertig. Die Akkusteuerung in Schritt 3 spart erst mit einem
  dynamischen Tarif Geld.
