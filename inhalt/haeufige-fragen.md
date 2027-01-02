% SPDX-License-Identifier: Apache-2.0
(tutorial-faq-page)=

# Häufige Fragen

Klick auf eine Frage, dann klappt die Antwort auf.

## Probleme und Lösungen

(tutorial-faq-aus)=

### Wie schalte ich alles sofort aus?

In der Energiezentrale oben auf **Steuerung zurückgeben**, dann **Zurückgeben**. Dein Akku regelt wieder
selbst, das Auto lädt nicht weiter, und EOS startet kein Gerät mehr. Bilder dazu und was du tust, wenn
der Knopf fehlt, stehen in Schritt 3 unter [Wieder ausschalten](#tutorial-control-off).

Steuerst du mit eigener Automation oder Node-RED, schalt sie aus und stell den Wechselrichter einmal von
Hand auf seine normale Betriebsart.

(tutorial-faq-kein-plan)=

### Es kommt kein Plan

**Aktualisiere zuerst EOS auf die neueste Version** und warte etwa fünf Minuten. Versionen vor 0.4.1
holen die Solarprognose von einem Server, der oft überlastet ist, und ohne Prognose gibt es keinen Plan.

- **Die Einrichtung der Energiezentrale meldet „EOS hat keinen Plan erstellt“:** Klick auf **Noch einmal
  versuchen**. Mehr unter *Klappt nicht?* in [Schritt 2](energiezentrale-einrichten.md).
- **EOS läuft mit Docker:** Öffne das Dashboard von EOS, Menü **Config**, und such `ems.mode`. Dort muss
  `OPTIMIZATION` stehen. Solange der Plan fehlt, zeigt das Dashboard „Can not retrieve optimization
  solution … 404“.
- **Du kannst nicht aktualisieren:** Such im Menü **Config** nach `backend`, stell bei
  `pvforecast.akkudoktor.backend` den Wert `local` ein und klick auf **Set**.

Sonst steht der Grund im Protokoll: in der App im Reiter *Protokoll*, mit Docker über
`docker logs akkudoktoreos`.

(tutorial-faq-sensoren)=

### Die EOS-Sensoren tauchen in Home Assistant nicht auf

Das betrifft den Weg mit eigener Automation. Sensoren wie `sensor.eos_battery1` gibt es erst nach dem
ersten Plan, siehe
[Es kommt kein Plan](#tutorial-faq-kein-plan). Bei `device_measurement_entity_ids` wählst du nichts
aus, sondern trägst Name und Sensor selbst ein, zum Beispiel `battery1-soc-factor` und
`sensor.battery1_soc_factor`. Mehr unter [Akku mit eigener Automation steuern](akku-homeassistant.md).

(tutorial-faq-502)=

### Beim Öffnen des Dashboards kommt „502 Bad Gateway“

Aktualisiere die App auf 0.4.0 oder neuer und starte sie neu, vorher eine Sicherung unter
*Einstellungen → System → Backups*. Mit Docker muss in der `docker-compose.yaml` die Zeile
`EOS_SERVER__EOSDASH_HOST=0.0.0.0` stehen, wie in [Schritt 1](eos-installieren.md).

(tutorial-faq-x86)=

### Die App startet nicht, im Protokoll steht „X86_V2“

Dem Prozessor fehlen Befehle, die EOS braucht (x86-64-v2). In Proxmox stellst du bei der virtuellen
Maschine den CPU-Typ auf `host` und startest sie neu. Sehr alte Prozessoren gehen nicht.

## Einrichten

(tutorial-faq-marketplace)=

### Wo ist HACS hin? Eine Erweiterung fehlt nach dem Update.

Seit Home Assistant 2026.11 gibt es statt HACS den **Marketplace** unter *Einstellungen →
Marketplace*. Beim ersten Mal bestätigst du einen Hinweis. Fügst du eine Erweiterung über ihre Adresse
hinzu (**Über Link hinzufügen**), fragt Home Assistant nach einem kostenlosen GitHub-Konto. Fehlt eine
Erweiterung, such sie im Marketplace und installiere sie neu.

(tutorial-faq-github)=

### Warum brauche ich ein GitHub-Konto?

GitHub ist die Internetseite, auf der die Energiezentrale entwickelt wird und zum Herunterladen liegt. Das
Konto verlangt Home Assistant, nicht EOS. Es kostet nichts.

- **Wofür?** Erweiterungen aus dem Katalog des Marketplace installierst du ohne Konto. Die Energiezentrale steht
  dort noch nicht, deshalb fügst du sie über ihre Adresse hinzu. Das erlaubt Home Assistant nur mit einem
  verbundenen GitHub-Konto.
- **Warum ist das so?** Bei Erweiterungen außerhalb des Katalogs fragt Home Assistant direkt bei GitHub nach, auch
  nach neuen Versionen. Ohne Konto beantwortet GitHub nur wenige Anfragen pro Stunde, mit Konto deutlich mehr.
- **Was darf Home Assistant damit?** Nur lesen, was auf GitHub ohnehin öffentlich ist. Dein Passwort gibst du nur
  bei GitHub ein, nie in Home Assistant.
- **Kann ich die Verbindung wieder trennen?** Ja, jederzeit in den Einstellungen von GitHub. Dann meldet dir Home
  Assistant aber keine neuen Versionen der Energiezentrale mehr. Lass sie deshalb besser bestehen.
- **Wofür brauche ich es nicht?** Für EOS selbst (Schritt 1) und für den täglichen Betrieb.

**Ganz ohne Konto** geht es nur für Geübte: Du kopierst die Dateien der Energiezentrale selbst nach Home Assistant,
auch bei jeder neuen Version. Wie das geht, steht in der
[Dokumentation](https://github.com/Akkudoktor-EOS/EOS-Energiezentrale#readme).

(tutorial-faq-umstieg)=

### Ich steuere schon mit eigener Automation oder Node-RED. Kann ich zur Energiezentrale wechseln?

Ja. Schalte zuerst deine alte Steuerung aus, denn zwei Steuerungen stören sich. Die Einrichtung
überschreibt Einstellungen in EOS, etwa die Verbindung zu Node-RED. Sichere vorher deine
Konfiguration. Dann geh [Schritt 2](energiezentrale-einrichten.md) und
[Schritt 3](steuerung-einschalten.md) durch.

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

Sie rechnet auf deinem Rechner und passt sich nach etwa fünf Tagen an deine Anlage an. Nutzt du die
Energiezentrale, prüf nach einer erneuten Einrichtung, ob die Einstellung noch steht.

(tutorial-faq-einstellungen)=

### Wo liegt die Konfigurationsdatei? In der App finde ich sie nicht.

Du brauchst sie nicht. Mit der Energiezentrale fragt die Einrichtung das Wichtigste ab. Alles andere
stellst du im Dashboard ein, die wichtigsten Werte unter **Setup**, alle
übrigen unter **Config**. EOS speichert sie von selbst.

(tutorial-faq-token)=

### Mein Tibber-Token soll nicht im Backup der EOS-App stehen. Geht das?

Ja, mit einer EOS-Version nach 0.4.2 und der EOS-App in Home Assistant. Gibst du den Token bei der Einrichtung
ein, speichert EOS ihn lesbar in seiner Konfigurationsdatei. So bleibt er draußen:

1. Schreib den Token in die Datei `secrets.yaml` von Home Assistant:

   ```yaml
   tibber_token: "dein-token"
   ```

2. Öffne die EOS-App, Reiter *Konfiguration*, und trag bei der Option `env` das hier ein:

   ```yaml
   env:
     - name: EOS_ELECPRICE__TIBBER__ACCESS_TOKEN
       value: "!secret tibber_token"
   ```

3. Speichere und starte die App neu.
4. Lass in der Einrichtung der Energiezentrale das Feld **Tibber-Token** leer.

Hatte EOS den Token schon gespeichert, lösch ihn dort: im Dashboard, Menü **Config**, bei
`elecprice.tibber.access_token` zwei Anführungszeichen `""` eintragen, auf **Set** klicken, eine Minute warten und
die App neu starten.

Die `secrets.yaml` steht in einem Backup von Home Assistant selbst. Gib so ein Backup nicht weiter. In alten
Backups der App steht der Token weiter: Erstell bei Tibber einen neuen, wenn du sie schon weitergegeben hast.

(tutorial-faq-dashboard)=

### Wo finde ich das Dashboard aus den Videos?

EOS bringt das Dashboard EOSdash mit: in der App über **Benutzeroberfläche öffnen**, mit Docker unter
`http://<adresse-des-rechners>:8504`. Manche Ansichten aus den Videos hat Andreas für seine eigene
Anlage gebaut, die gibt es nicht zum Herunterladen.

(tutorial-faq-rechner)=

### Reicht mein Rechner, zum Beispiel ein Home Assistant Green?

Ein Raspberry Pi 4 oder 5 mit 4 GB oder ein Mini-PC reicht. Die App läuft auch auf 64-Bit-ARM wie
dem Home Assistant Green, gemessen haben wir das noch nicht. Dauert ein Planungslauf zu lange, stell
`ems.interval` höher, zum Beispiel `900` statt `300` Sekunden.

(tutorial-faq-ohne-ha)=

### Geht EOS auch ohne Home Assistant, zum Beispiel mit ioBroker?

Ja, mit Docker, siehe [Schritt 1](eos-installieren.md) und
[EOS von Hand einrichten](von-hand.md). Messwerte und Plan tauschst du dann über die
[Schnittstelle](#server-api-page) aus, etwa aus Node-RED oder ioBroker. Eine Anleitung gibt es bisher
nur für [Node-RED](akku-nodered.md).

(tutorial-faq-akku-wechselrichter)=

### Mein Akku hat einen eigenen Wechselrichter, zum Beispiel ein Marstek Venus. Wie trage ich das ein?

Trag beide Wechselrichter ein: den der PV-Anlage ohne Akku und den des Akkus mit Akku. EOS rechnet
den ganzen PV-Strom durch die eingetragenen Wechselrichter. Fehlt der PV-Wechselrichter, gilt alles
über der Leistung des Akku-Wechselrichters als abgeregelt.

Mit der Energiezentrale fügst du ihn unter **PV-Wechselrichter hinzufügen** hinzu. Ohne sie:

1. Öffne im Menü **Setup** die Seite **Devices**.
2. Leg den PV-Wechselrichter an. Stell `profile_adjustment.nominal_power_w` auf seine Leistung, zum
   Beispiel `10000`, und lass `battery_id` leer.

(tutorial-faq-netzdaten)=

### Braucht EOS Netzbezug und Einspeisung als Messwert?

Nein. Für deinen Verbrauch nimmt EOS den Zählerstand deines Hausverbrauchs in kWh, eingetragen bei
`measurement.load_emr_keys`. Hast du im Home-Assistant-Adapter von EOS einen Verbrauchszähler
eingetragen, übernimmt EOS dessen Namen automatisch. Netzbezug und
Einspeisung kannst du mitschicken, für die Planung nutzt EOS sie zurzeit nicht.

(tutorial-faq-lastzaehler)=

### Welcher Zähler passt zur Lastprognose?

Schickst du selbst Messwerte an EOS? Die Energiezentrale liefert dafür keine Zählerstände.

- **Hausverbrauch:** Zähle auch selbst genutzten Solarstrom mit.
- **Wallbox:** Zieh die Ladeenergie nur ab, wenn der Hauszähler sie mitzählt und EOS das Auto extra plant.
  Eine Wärmepumpe ohne eigenen Plan bleibt drin.
- **Messzeit:** Melde den fortlaufenden Zählerstand in kWh mit der Messzeit,
  etwa 10:55 Uhr. Runde die Uhrzeit nicht ab.

**Beispiel:** 4 kWh im Haus, davon 3 kWh fürs Auto. Der Zähler ohne Auto steigt um 1 kWh.
Stand er bei 120 kWh, meldest du **121 kWh**.

## Allgemein

(tutorial-faq-wechselrichter)=

### Welche Wechselrichter gehen?

Zum Planen jeder, dessen Werte Home Assistant oder Node-RED kennt. Zum Steuern verbindet die
Energiezentrale Fronius, Victron, Huawei und Deye direkt, ab 1.4.0 auch SMA, und andere über Home Assistant. Was davon
erprobt ist, steht unter [Welche Geräte gehen mit EOS?](geraete.md)

(tutorial-faq-tarif)=

### Brauche ich einen dynamischen Stromtarif?

Für den Plan nicht. Geld spart die Akkusteuerung aber erst, wenn dein Strom mal billig und mal teuer ist.
Dafür reicht auch ein einfacher [Hoch- und Niedertarif](#worth-two-prices) mit billigem Nachtstrom.
Wie viel das bei dir ungefähr ist, zeigt der [Rechner](lohnt-sich.md).

(tutorial-faq-14a)=

### Rechnet EOS mit § 14a und Modul 3?

Ja. Mit Modul 3 ist das Stromnetz meist nachts billig und abends teuer. Preise und Uhrzeiten trägst du bei
der Einrichtung ein, siehe [Netzentgelt nach Uhrzeit](#worth-grid-fee).

(tutorial-faq-verkaufen)=

### Kann EOS Strom aus dem Akku verkaufen?

Ja, wenn du einen Vertrag zur Direktvermarktung hast und den Verkauf erlaubst. Das lohnt sich fast nur mit
großem Akku, siehe [Direktvermarktung](#worth-market).

(tutorial-faq-balkon)=

### Lohnt es sich mit einem Balkonkraftwerk und kleinem Speicher?

Oft nur wenig, siehe die Beispielrechnung unter
[Balkonkraftwerk mit Speicher einbinden](balkonkraftwerk-einbinden.md).

(tutorial-faq-akku-risiko)=

### Kann EOS meinen Akku beschädigen oder Geld kosten?

Die Schutzgrenzen des Wechselrichters gelten weiter. Fällt alles aus, kann der letzte Befehl stehen
bleiben, im schlechtesten Fall lädt der Akku einmal voll aus dem Netz. Mehr unter
[Risiko und Rückweg](#requirements-risk).

(tutorial-faq-ausprobieren)=

### Kann ich EOS erst ausprobieren, ohne dass es etwas schaltet?

Ja. Nach [Schritt 1](eos-installieren.md) und [Schritt 2](energiezentrale-einrichten.md) siehst du nur
einen Plan. Geschaltet wird erst, wenn du in [Schritt 3](steuerung-einschalten.md) die Steuerung
einschaltest.

Das geht auch auf Dauer, zum Beispiel neben einem SMA Sunny Home Manager oder einer anderen
Steuerung: Schalte die Steuerung einfach nicht ein. EOS zeigt dir dann nur, was es tun würde.

(tutorial-faq-kabel)=

### Muss ich Kabel legen?

Meist nicht. EOS spricht über dein Heimnetz mit Home Assistant oder Node-RED. Nur manche Wechselrichter
brauchen zum Steuern ein Kabel, etwa der [Deye](deye-einbinden.md). Internet braucht es für Wetter und
Strompreise.

(tutorial-faq-programmieren)=

### Brauche ich Programmierkenntnisse?

Nein. Mit der Energiezentrale klickst du alles im Browser an. YAML brauchst du nur, wenn du lieber
eine eigene Automation schreibst.

(tutorial-faq-kosten)=

### Was kostet EOS?

Nichts. Alle Funktionen sind für jeden frei, ohne Abo und ohne Registrierung. EOS ist Open Source, die
Entwicklung finanziert die Community per [Crowdfunding](https://tools.akkudoktor.net/eos/#fund).

Du brauchst nur einen kleinen Rechner, der rund um die Uhr läuft
([Passt EOS zu mir?](#requirements-page)). Das kostenlose GitHub-Konto verlangt Home Assistant beim
Installieren der Energiezentrale, nicht EOS ([Warum?](#tutorial-faq-github)).

(tutorial-faq-cloud)=

### Läuft EOS wirklich ohne Cloud?

Ja. EOS und die Energiezentrale laufen auf deinem Rechner zu Hause, deine Messwerte und dein Plan
bleiben dort. Aus dem Internet holt EOS nur Wetter und Strompreise. Der Wetterdienst bekommt dafür
die Koordinaten deines Standorts. Andere Dienste, etwa Solcast, fragt EOS nur, wenn du sie selbst
einträgst.

Manche Geräte hängen selbst an der Cloud ihres Herstellers, zum Beispiel Home Connect oder einige
Solarbanken. Daran ändert EOS nichts.

(tutorial-faq-fragen)=

### Wo stelle ich Fragen, wo melde ich Fehler?

Fragen ins [Akkudoktor-Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), Fehler im
Programm auf [GitHub](https://github.com/Akkudoktor-EOS/EOS/issues/new/choose).
Entferne Passwörter, Zugangsschlüssel und private Daten aus Bildern und Protokollen.

### Wo melde ich eine Sicherheitslücke in EOS?

Melde sie vertraulich über [GitHub](https://github.com/Akkudoktor-EOS/EOS/security) → **Report a vulnerability**.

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
