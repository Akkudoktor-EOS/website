% SPDX-License-Identifier: Apache-2.0
(terms-page)=

# Begriffe

Die wichtigsten Wörter aus den Anleitungen, je in ein bis zwei Sätzen erklärt.

- **Adapter**: Der Teil von EOS, der mit Home Assistant oder Node-RED spricht: Er holt Messwerte und gibt den
  Plan weiter.
- **Add-on**: Ein Zusatzprogramm, das du in Home Assistant mit einem Klick installierst. Gibt es nur bei Home
  Assistant OS.
- **Aktion**: Ein Befehl, den Home Assistant an ein Gerät schickt, zum Beispiel „Akku laden“. Automationen rufen
  Aktionen auf.
- **Anbieter (Provider)**: Im Setup wählst du je Prognose aus, woher EOS die Daten nimmt, zum Beispiel
  `ElecPriceEnergyCharts` für den Börsenpreis.
- **Automation**: Eine Regel in Home Assistant nach dem Muster „wenn X passiert, tu Y“, zum Beispiel „wenn EOS
  Laden sagt, stell den Wechselrichter auf Laden“.
- **Betriebsart**: Was EOS für den Akku vorgibt: `forced_charge` (aus dem Netz laden), `non_export` (Akku
  halten) oder `self_consumption` (normaler Eigenverbrauch). Je nach Stelle groß oder klein geschrieben.
- **BMS**: Batteriemanagementsystem: die Elektronik im Akku, die ihn schützt und den Ladestand kennt.
- **Börsenpreis**: Der Strompreis an der Strombörse. Er ändert sich stündlich oder viertelstündlich und
  enthält noch keine Netzentgelte, Abgaben und Steuern.
- **Dashboard (EOSdash)**: Die Webseite von EOS, die du im Browser öffnest, standardmäßig auf Port 8504.
- **Docker**: Ein Programm, das andere Programme in einem abgeschlossenen Paket startet. So läuft EOS, ohne
  dass du Python & Co. installieren musst.
- **Docker Compose**: Eine Textdatei (`docker-compose.yaml`), in der steht, wie Docker EOS starten soll;
  `docker compose up -d` startet es.
- **Dynamischer Tarif**: Ein Stromtarif, dessen Preis sich stündlich oder viertelstündlich mit der Strombörse
  ändert, zum Beispiel Tibber, aWATTar oder Rabot.
- **Einspeisevergütung**: Was du je kWh bekommst, die du ins Netz einspeist.
- **Entität**: Ein einzelner Wert oder Schalter in Home Assistant, zum Beispiel der Ladestand oder die
  Betriebsart des Wechselrichters.
- **Flow**: Ein Ablauf in Node-RED, den du aus Kästchen und Linien zusammensteckst.
- **Haken und Warnzeichen**: Im Setup von EOS zeigt ein Haken, dass eine Seite fertig ist, ein Warnzeichen,
  dass dort noch etwas fehlt.
- **Helfer**: Eine Entität in Home Assistant, die du selbst anlegst, zum Beispiel um einen Wert umzurechnen.
- **Home Assistant**: Eine kostenlose Hausautomation, die viele Geräte kennt und sie schalten kann.
- **Horizont**: Wie weit EOS in die Zukunft plant, voreingestellt 24 Stunden.
- **HACS**: Ein Zusatz für Home Assistant, mit dem du Integrationen aus der Community installierst. Ab Home
  Assistant 2026.11 übernimmt das der Marketplace.
- **Integration**: Ein Baustein in Home Assistant, der ein Gerät anbindet, zum Beispiel deinen Wechselrichter.
- **Karte**: Ein Kästchen im Dashboard für genau eine Einstellung. Anklicken öffnet sie.
- **kWp**: Kilowatt-Peak: die Nennleistung deiner PV-Module laut Datenblatt.
- **Ladestand (SoC)**: Wie voll der Akku ist. EOS will ihn als Wert von 0 bis 1, also `0.85` statt 85 %.
- **Lastprofil**: Ein typischer Tagesverlauf des Stromverbrauchs. Ohne eigene Messwerte rechnet EOS damit.
- **Marketplace**: Der Ort in Home Assistant, an dem du Integrationen aus der Community installierst, ab Version
  2026.11 unter *Einstellungen → Marketplace*. Davor ging das über das Zusatzprogramm HACS.
- **Modbus**: Eine Schnittstelle, über die viele Wechselrichter Werte liefern und Befehle annehmen.
- **Node-RED**: Ein Werkzeug, mit dem du Geräte und Dienste über Flows verbindest.
- **Plan**: Das Ergebnis von EOS: für jeden Zeitabschnitt, was jedes Gerät tun soll.
- **Planlauf**: Eine Berechnung des Plans. EOS rechnet alle fünf Minuten neu.
- **Port**: Die Nummer hinter der Adresse eines Rechners, unter der ein Programm erreichbar ist, zum Beispiel
  `:8504`.
- **Prognose**: Was EOS für die nächsten Stunden erwartet: PV-Ertrag, Verbrauch, Strompreis.
- **RS485**: Eine Zweidraht-Leitung am Wechselrichter, über die Modbus läuft. Ein Adapter bringt sie ins Heimnetz.
- **Setup**: Der Einrichtungsassistent im Dashboard von EOS, im Menü unter **Setup**.
- **Steuerweg**: Das, was den Plan in Schaltbefehle umsetzt: Home Assistant oder Node-RED.
- **Template**: Eine kleine Formel in Home Assistant, die einen Wert umrechnet, zum Beispiel Prozent in einen
  Wert von 0 bis 1.
- **Time of Use**: Ein Zeitplan im Wechselrichter: je Zeitfenster ein Ziel-Ladestand und ob aus dem Netz geladen
  wird. So schaltet zum Beispiel der Deye.
- **YAML**: Ein Textformat für Einstellungen. Home Assistant zeigt Automationen auf Wunsch so an. Die
  Einrückung mit Leerzeichen gehört dazu, kopiere Beispiele deshalb unverändert.
- **Wechselrichter (Hybrid)**: Das Gerät, das PV, Akku und Hausnetz verbindet. Ein Hybrid-Wechselrichter
  steuert auch den Akku.
