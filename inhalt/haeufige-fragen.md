% SPDX-License-Identifier: Apache-2.0
(tutorial-faq-page)=

# Häufige Fragen

<nav class="fragen-ueberblick" aria-label="Alle Fragen">
<div class="spalte">
<section class="karte karte-probleme">

Probleme und Lösungen

- [Kein Plan, Meldung „404“](#tutorial-faq-kein-plan)
- [Sensoren fehlen in Home Assistant](#tutorial-faq-sensoren)
- [„502 Bad Gateway“ im Dashboard](#tutorial-faq-502)
- [Add-on startet nicht („X86_V2“)](#tutorial-faq-x86)

</section>
<section class="karte">

Einrichten

- [PV-Prognose genauer machen](#tutorial-faq-pv-genauer)
- [Wo ist die Konfigurationsdatei?](#tutorial-faq-einstellungen)
- [Dashboard aus den Videos](#tutorial-faq-dashboard)
- [Reicht mein Rechner?](#tutorial-faq-rechner)
- [EOS ohne Home Assistant](#tutorial-faq-ohne-ha)
- [Akku mit eigenem Wechselrichter](#tutorial-faq-akku-wechselrichter)
- [Netzbezug als Messwert nötig?](#tutorial-faq-netzdaten)

</section>
</div>
<div class="spalte">
<section class="karte">

Allgemein

- [Welche Wechselrichter gehen?](#tutorial-faq-wechselrichter)
- [Dynamischer Tarif nötig?](#tutorial-faq-tarif)
- [Balkonkraftwerk mit Speicher](#tutorial-faq-balkon)
- [Risiko für Akku und Geld](#tutorial-faq-akku-risiko)
- [Erst ausprobieren, ohne zu schalten](#tutorial-faq-ausprobieren)
- [Muss ich Kabel legen?](#tutorial-faq-kabel)
- [Programmierkenntnisse nötig?](#tutorial-faq-programmieren)
- [Was kostet EOS?](#tutorial-faq-kosten)
- [Fragen stellen, Fehler melden](#tutorial-faq-fragen)
- [Mitentwickeln](#tutorial-faq-mitentwickeln)
- [Diese Seite verbessern](#tutorial-faq-seite-verbessern)

</section>
</div>
</nav>

## Probleme und Lösungen

Dein Fehler steht nicht dabei? Frag im [Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

(tutorial-faq-kein-plan)=

### Es kommt kein Plan, im Dashboard steht „Can not retrieve optimization solution … 404“

Es gibt noch keinen Plan. Meist fehlt die PV-Prognose, weil eine Version vor 0.4.1 den überlasteten
Akkudoktor-Server fragt. Aktualisiere am besten auf 0.4.1, dann rechnet EOS sie selbst. Oder stell es
von Hand um:

1. Öffne im Dashboard oben das Menü **Config** und tippe ins Suchfeld `backend`.
2. Stelle bei `pvforecast.akkudoktor.backend` den Wert `local` ein und klick auf **Set**.
3. Warte etwa fünf Minuten. Dann steht der Plan im Menü **Plan**.

Sonst steht der Grund im Protokoll: im Add-on im Reiter *Protokoll*, mit Docker über
`docker logs akkudoktoreos`.

(tutorial-faq-sensoren)=

### Die EOS-Sensoren tauchen in Home Assistant nicht auf

Sensoren wie `sensor.eos_battery1` gibt es erst nach dem ersten Plan, siehe
[Es kommt kein Plan](#tutorial-faq-kein-plan). Bei `device_measurement_entity_ids` wählst du nichts
aus, sondern trägst Name und Sensor selbst ein, zum Beispiel `battery1-soc-factor` und
`sensor.battery1_soc_factor`. Mehr unter [Akku steuern mit Home Assistant](akku-homeassistant.md).

(tutorial-faq-502)=

### Beim Öffnen des Dashboards kommt „502 Bad Gateway“

Aktualisiere das Add-on auf 0.4.0 oder neuer und starte es neu, vorher eine Sicherung unter
*Einstellungen → System → Backups*. Mit Docker muss in der `docker-compose.yaml` die Zeile
`EOS_SERVER__EOSDASH_HOST=0.0.0.0` stehen, wie in [Schritt 1](eos-installieren.md).

(tutorial-faq-x86)=

### Das Add-on startet nicht, im Protokoll steht „X86_V2“

Dem Prozessor fehlen Befehle, die EOS braucht (x86-64-v2). In Proxmox stellst du bei der virtuellen
Maschine den CPU-Typ auf `host` und startest sie neu. Sehr alte Prozessoren gehen nicht.

## Einrichten

(tutorial-faq-pv-genauer)=

### Wie wird die PV-Prognose genauer?

Mit der lernenden Prognose `PVForecastAdaptiveAkkudoktor`. Sie vergleicht die Prognose mit dem, was
deine Anlage wirklich liefert, und lernt zum Beispiel Schatten. Dafür braucht EOS die Leistung deiner
PV-Anlage in Watt als [Messwert](#measurement-page).

1. Stelle im Menü **Setup**, Seite **PV system**, `pvforecast.provider` auf
   `PVForecastAdaptiveAkkudoktor`. Deine Dachflächen bleiben.
2. Tippe im Menü **Config** ins Suchfeld `total_measurement_key`.
3. Trag bei `pvforecast.adaptive.total_measurement_key` den Namen deines PV-Messwerts ein und klick
   auf **Set**.

Sie rechnet auf deinem Rechner und passt sich nach etwa fünf Tagen an deine Anlage an.

(tutorial-faq-einstellungen)=

### Wo liegt die Konfigurationsdatei? Im Add-on finde ich sie nicht.

Du brauchst sie nicht. Alles stellst du im Dashboard ein, die wichtigsten Werte unter **Setup**, alle
übrigen unter **Config**. EOS speichert sie von selbst.

(tutorial-faq-dashboard)=

### Wo finde ich das Dashboard aus den Videos?

EOS bringt das Dashboard EOSdash mit: im Add-on über **Open Web UI**, mit Docker unter
`http://<adresse-des-rechners>:8504`. Manche Ansichten aus den Videos hat Andreas für seine eigene
Anlage gebaut, die gibt es nicht zum Herunterladen.

(tutorial-faq-rechner)=

### Reicht mein Rechner, zum Beispiel ein Home Assistant Green?

Ein Raspberry Pi 4 oder 5 mit 4 GB oder ein Mini-PC reicht. Das Add-on läuft auch auf 64-Bit-ARM wie
dem Home Assistant Green, gemessen haben wir das noch nicht. Dauert ein Planungslauf zu lange, stell
`ems.interval` höher, zum Beispiel `900` statt `300` Sekunden.

(tutorial-faq-ohne-ha)=

### Geht EOS auch ohne Home Assistant, zum Beispiel mit ioBroker?

Ja, mit Docker, siehe [Schritt 1](eos-installieren.md). Messwerte und Plan tauschst du dann über die
[Schnittstelle](#server-api-page) aus, etwa aus Node-RED oder ioBroker. Eine Anleitung gibt es bisher
nur für [Node-RED](akku-nodered.md).

(tutorial-faq-akku-wechselrichter)=

### Mein Akku hat einen eigenen Wechselrichter, zum Beispiel ein Marstek Venus. Wie trage ich das ein?

Trag beide Wechselrichter ein: den der PV-Anlage ohne Akku und den des Akkus mit Akku. EOS rechnet
den ganzen PV-Strom durch die eingetragenen Wechselrichter. Fehlt der PV-Wechselrichter, gilt alles
über der Leistung des Akku-Wechselrichters als abgeregelt.

1. Öffne im Menü **Setup** die Seite **Devices**.
2. Leg den PV-Wechselrichter an. Stell `profile_adjustment.nominal_power_w` auf seine Leistung, zum
   Beispiel `10000`, und lass `battery_id` leer.

(tutorial-faq-netzdaten)=

### Braucht EOS Netzbezug und Einspeisung als Messwert?

Nein. Für deinen Verbrauch nimmt EOS den Zählerstand deines Hausverbrauchs in kWh, eingetragen bei
`measurement.load_emr_keys`. Das Home-Assistant-Add-on trägt ihn selbst ein. Netzbezug und
Einspeisung kannst du mitschicken, für die Planung nutzt EOS sie zurzeit nicht.

## Allgemein

(tutorial-faq-wechselrichter)=

### Welche Wechselrichter gehen?

Jeder, den du über Home Assistant oder Node-RED steuern kannst, denn EOS schaltet nicht selbst. Mehr
unter [Wechselrichter in Home Assistant einbinden](wechselrichter-einbinden.md).

(tutorial-faq-tarif)=

### Brauche ich einen dynamischen Stromtarif?

Für den Plan nicht. Geld spart die Akkusteuerung aber erst damit, weil EOS dann in billigen Stunden
lädt. E-Auto und Wärmepumpe profitieren auch vom eigenen PV-Strom.

(tutorial-faq-balkon)=

### Lohnt es sich mit einem Balkonkraftwerk und kleinem Speicher?

Oft nur wenig, siehe die Beispielrechnung unter
[Balkonkraftwerk mit Speicher einbinden](balkonkraftwerk-einbinden.md).

(tutorial-faq-akku-risiko)=

### Kann EOS meinen Akku beschädigen oder Geld kosten?

Die Schutzgrenzen des Wechselrichters gelten weiter. Fällt EOS aus, bleibt der letzte Befehl stehen,
im schlechtesten Fall lädt der Akku einmal voll aus dem Netz. Mehr unter
[Risiko und Rückweg](#requirements-risk).

(tutorial-faq-ausprobieren)=

### Kann ich EOS erst ausprobieren, ohne dass es etwas schaltet?

Ja. Nach [Schritt 1](eos-installieren.md) und [Schritt 2](preise-eintragen.md) siehst du nur einen
Plan. Geschaltet wird erst in Schritt 3.

Das geht auch auf Dauer, zum Beispiel neben einem SMA Sunny Home Manager oder einer anderen
Steuerung: Lass Schritt 3 einfach weg. EOS zeigt dir dann nur, was es tun würde.

(tutorial-faq-kabel)=

### Muss ich Kabel legen?

Nein. EOS spricht nur mit Home Assistant oder Node-RED über dein Heimnetz. Internet braucht es für
Wetter und Strompreise.

(tutorial-faq-programmieren)=

### Brauche ich Programmierkenntnisse?

Nein. Du richtest alles im Browser ein. Für die Akkusteuerung kopierst du einen fertigen Text in Home
Assistant und passt ein paar Namen an.

(tutorial-faq-kosten)=

### Was kostet EOS?

Nichts, EOS ist Open Source. Du brauchst nur einen kleinen Rechner, der rund um die Uhr läuft, siehe
[Was brauche ich?](#requirements-page)

(tutorial-faq-fragen)=

### Wo stelle ich Fragen, wo melde ich Fehler?

Fragen ins [Akkudoktor-Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), Fehler im
Programm auf [GitHub](https://github.com/Akkudoktor-EOS/EOS/issues/new/choose).

(tutorial-faq-mitentwickeln)=

### Ich will mitentwickeln. Wo fange ich an?

Der Quelltext liegt auf [GitHub](https://github.com/Akkudoktor-EOS/EOS), die
[Entwickler-Dokumentation](https://akkudoktor-eos.readthedocs.io/en/latest/) beschreibt Aufbau und
Schnittstellen.

(tutorial-faq-seite-verbessern)=

### Wie kann ich diese Seite verbessern?

Unten auf jeder Seite führt **Diese Seite auf GitHub verbessern** direkt zum Text im Repo
[Akkudoktor-EOS/website](https://github.com/Akkudoktor-EOS/website). Du änderst ihn im Browser und
schickst ihn als Vorschlag, das Team stellt ihn online.
