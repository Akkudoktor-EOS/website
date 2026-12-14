% SPDX-License-Identifier: Apache-2.0
(requirements-page)=

# Was brauche ich für EOS?

EOS rechnet einen Plan: wann der Akku lädt oder entlädt, wann das E-Auto lädt, wann die Wärmepumpe
läuft. Schalten tut EOS nichts selbst, das übernimmt deine Hausautomation.

## Kurz-Check: Passt EOS zu mir?

- [ ] Ich habe etwas, das sich zeitlich verschieben lässt: einen Akku, ein E-Auto, eine Wärmepumpe
  oder große Haushaltsgeräte.
- [ ] Ich nutze Home Assistant oder Node-RED, oder ich will eines davon einrichten.
- [ ] Bei mir kann ein Rechner rund um die Uhr laufen.

Treffen alle drei Punkte zu, passt EOS zu dir. **Geld spart die Akkusteuerung erst mit einem
dynamischen Stromtarif.** Mit festem Tarif kannst du EOS ausprobieren und sehen, was deine Anlage tut.
Zum **Ausprobieren** brauchst du nur einen Rechner mit Home Assistant OS oder Docker:
[Schritt 1: EOS installieren und ersten Plan ansehen](#tutorial-install-page). Alles Weitere auf
dieser Seite brauchst du erst, wenn EOS steuern soll.

```mermaid
flowchart LR
    M["Messwerte<br/>Ladestand, Verbrauch"] --> EOS["EOS<br/>rechnet den Plan"]
    P["Prognosen<br/>PV, Preis, Wetter"] --> EOS
    EOS --> S["Steuerweg<br/>Home Assistant oder Node-RED"]
    S --> G["Geräte<br/>Wechselrichter, Wallbox, Wärmepumpe"]
    G -. "neue Messwerte" .-> M
```

## Zum Nachschlagen

### Rechner

Geeignet sind Rechner mit 64 Bit, die immer laufen: ein Home-Assistant-Server, ein Mini-PC, ein NAS mit
Docker oder ein Raspberry Pi 4/5. Für den Raspberry Pi empfehlen wir vorläufig 4 GB Arbeitsspeicher;
ob 2 GB reichen, ist noch nicht gemessen. Zum Start reicht eine SD-Karte ab 32 GB, für den Dauerbetrieb
ist eine SSD besser. Ein Laptop reicht zum Ausprobieren. 32-Bit-Systeme (armv6, armv7) gehen nur mit
Selbstkompilieren; ob dein Rechner 64 Bit hat, zeigt `uname -m` (`aarch64` oder `x86_64`). Noch nichts
eingerichtet? Siehe [Rechner vorbereiten](#tutorial-prepare-page). Mehr unter
[EOS auf kleinen Geräten](#smalldevices-page).

<!-- TODO vor Veröffentlichung: RAM- und CPU-Bedarf auf Raspberry Pi 4 (4 GB), Raspberry Pi 5 und
einem Home-Assistant-Gerät messen und hier als Mindestwerte eintragen. -->

### Steuerweg

Der Steuerweg liest den Plan von EOS, schaltet deine Geräte und liefert EOS die Messwerte.

| Steuerweg | Passt für dich, wenn | Anleitung |
| --- | --- | --- |
| Home Assistant | du es schon nutzt oder neu anfängst | [Akku steuern mit Home Assistant](#tutorial-battery-ha-page) |
| Node-RED | du deine Anlage gern selbst verdrahtest | [Akku steuern mit Node-RED](#tutorial-battery-nodered-page) |
| Eigene Software | du programmierst | [Server-API](#server-api-page) |

Der Home-Assistant-Adapter geht nur, wenn EOS als Add-on unter **Home Assistant OS** läuft. Wer Home
Assistant selbst in Docker betreibt, nimmt Node-RED. Ein E-Auto bindest du über Home Assistant oder
Node-RED an, zum Beispiel mit evcc; einen eigenen evcc-Adapter hat EOS nicht.

### Geräte

- **Akku oder Hybrid-Wechselrichter:** Dein Steuerweg muss die Betriebsart umschalten können, mindestens
  zwischen „aus dem Netz laden“ und „Eigenverbrauch“. Mit „Akku halten“ folgt der Akku dem Plan
  genauer. Welche Integration das bei Deye, Fronius, Huawei, Sungrow und anderen kann, steht unter
  [Wechselrichter in Home Assistant einbinden](#tutorial-inverter-ha-page). Für Deye gibt es eine
  [eigene Anleitung](#inverter-ha-deye).
- **Balkonkraftwerk:** Ohne Speicher gibt es nichts zu steuern. Mit Speicher lohnt sich EOS vor allem,
  wenn er aus dem Netz laden kann, siehe
  [Balkonkraftwerk mit Speicher einbinden](#inverter-ha-balcony).
- **E-Auto:** eine Wallbox, die sich starten und stoppen lässt.
- **Haushaltsgeräte:** eine schaltbare Steckdose oder ein Gerät mit Startzeit, siehe
  [Haushaltsgeräte](resource.md#home-appliance).
- **Wärmepumpe oder Klimagerät:** für Fortgeschrittene; fang mit dem Akku an.

### Messwerte

Am wichtigsten ist der Ladestand des Akkus (SoC) als Startpunkt des Plans. Hausverbrauch, Netzbezug,
Einspeisung und der Ladestand des E-Autos machen den Plan genauer. Ohne gemessenen Verbrauch rechnet
EOS mit einem Standard-Lastprofil aus deinem Jahresverbrauch. Details unter [Messwerte](#measurement-page).

### Tarif

Dein dynamischer Tarif (zum Beispiel Tibber, aWATTar, Rabot) muss nicht eigens unterstützt werden: Er
folgt dem Börsenpreis, den EOS abruft. Aufschläge, Netzentgelte und Steuern trägst du als Gebühren ein,
siehe [Strompreis und Gebühren eintragen](#tutorial-prices-page). Einen festen Tarif trägst du als einen
Preis ein; sparen kann die Akkusteuerung damit nichts. EOS selbst ist kostenlos und braucht kein Konto.

(requirements-risk)=

## Risiko und Rückweg

- **Die Anleitungen zu Schritt 1 und 2 schalten nichts.** Erst die Automation oder der Flow aus
  Schritt 3, den du selbst einschaltest, setzt Befehle an deinen Wechselrichter.
- **Grenzen bleiben beim Gerät.** Mindestladestand, Ladestrom und Schutzabschaltungen setzen weiterhin
  dein Wechselrichter und das BMS durch.
- **Zurück zum Normalbetrieb:** Automation oder Flow ausschalten und den Wechselrichter einmal von Hand
  auf seine normale Betriebsart stellen. Sonst bleibt er in der zuletzt gesetzten Betriebsart. Für den
  Deye stehen die Schritte unter [Zurück zum Normalbetrieb](#inverter-ha-deye-back).
- **Wenn etwas ausfällt:** Schlägt ein Planlauf fehl oder fällt der Rechner aus, bleibt der letzte
  Befehl stehen, zum Beispiel Laden aus dem Netz. Ein fertiger Baustein, der dann auf Eigenverbrauch
  zurückstellt, ist in Arbeit. Bis dahin: Schau in den ersten Tagen täglich nach, ob der Plan aktuell
  ist.

<!-- TODO: Rückfall-Regel als fertigen Baustein in examples/akku-homeassistant und examples/akku-nodered. -->
