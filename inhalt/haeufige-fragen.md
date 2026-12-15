% SPDX-License-Identifier: Apache-2.0
(tutorial-faq-page)=

# Häufige Fragen

Kurze Antworten auf Fragen, die oft kommen. [Alle Schritte](anleitungen.md)

## Brauche ich Programmierkenntnisse?

Nein. EOS installierst du als Add-on in Home Assistant und richtest es im Browser ein. Für die
Akkusteuerung kopierst du einen fertigen Text in Home Assistant und passt zwei, drei Namen an.

## Was kostet EOS?

Nichts. EOS ist Open Source. Du brauchst einen kleinen Rechner, der rund um die Uhr läuft, zum
Beispiel einen Raspberry Pi. Siehe [Was brauche ich?](#requirements-page)

## Welche Wechselrichter gehen?

Eine feste Liste gibt es nicht, denn EOS schaltet nicht selbst. Es geht jeder Wechselrichter, den du
über Home Assistant oder Node-RED steuern kannst. Welche das sind und was sie können, steht unter
[Wechselrichter in Home Assistant einbinden](wechselrichter-einbinden.md).

## Wie sind die Geräte verbunden? Muss ich Kabel legen?

Nein. EOS spricht nur mit Home Assistant oder Node-RED, und die erreichen deine Geräte über dein
Heimnetz. Internet braucht EOS für Wetter, PV-Prognose und Strompreise.

## Kann ich EOS erst ausprobieren, ohne dass es etwas schaltet?

Ja. Nach [Schritt 1](eos-installieren.md) und [Schritt 2](preise-eintragen.md) siehst du nur einen
Plan. Geschaltet wird erst in Schritt 3, und auch dort schaust du erst einen Tag zu.

## Brauche ich einen dynamischen Stromtarif?

Für den Plan nicht. Geld spart die Akkusteuerung aber erst mit einem dynamischen Tarif, weil EOS dann
in billigen Stunden lädt. E-Auto und Wärmepumpe profitieren auch vom eigenen PV-Strom.

## Lohnt es sich mit einem Balkonkraftwerk und kleinem Speicher?

Oft nur wenig. Es kommt darauf an, ob sich dein Speicher steuern lässt und ob du einen dynamischen
Tarif hast. Eine Beispielrechnung steht unter
[Balkonkraftwerk mit Speicher einbinden](balkonkraftwerk-einbinden.md).

## Kann EOS meinen Akku beschädigen oder Geld kosten?

Die Schutzgrenzen des Wechselrichters gelten weiter. Fällt EOS aus, bleibt der letzte Befehl stehen,
im schlechtesten Fall lädt der Akku einmal voll aus dem Netz. Mehr unter
[Risiko und Rückweg](#requirements-risk).

(tutorial-faq-502)=

## Beim Öffnen des Dashboards kommt „502 Bad Gateway“. Was tun?

Aktualisiere das Add-on auf Version 0.4.0 oder neuer und starte es neu. Mach vorher eine Sicherung:
*Einstellungen → System → Backups*. Ältere Versionen ließen das Dashboard nur innerhalb des Add-ons
erreichbar, deshalb kam Home Assistant nicht heran. Einen Umweg über SSH brauchst du nicht mehr.

Mit Docker muss in der `docker-compose.yaml` die Zeile `EOS_SERVER__EOSDASH_HOST=0.0.0.0` stehen, wie in
[Schritt 1](eos-installieren.md).

(tutorial-faq-kein-plan)=

## Es kommt kein Plan, im Dashboard steht „Can not retrieve optimization solution … 404“

Die Meldung heißt nur: Es gibt noch keinen Plan. Meist fehlt die PV-Prognose, weil EOS den
überlasteten Akkudoktor-Server fragt. So rechnet EOS sie selbst:

1. Öffne im Dashboard oben das Menü **Config**.
2. Tippe ins Suchfeld `backend`.
3. Stelle bei `pvforecast.akkudoktor.backend` den Wert `local` ein und klick auf **Set**.
4. Warte etwa fünf Minuten. Dann steht der Plan im Menü **Plan**.

Kommt immer noch kein Plan, steht der Grund im Protokoll: im Add-on im Reiter *Protokoll*, mit
Docker über `docker logs akkudoktoreos`.

Noch genauer wird die Prognose mit Messwerten, siehe die nächste Frage.

(tutorial-faq-pv-genauer)=

## Wie wird die PV-Prognose genauer?

Mit der lernenden Prognose `PVForecastAdaptiveAkkudoktor`. Sie vergleicht die Prognose mit dem, was
deine Anlage wirklich liefert, und lernt daraus, zum Beispiel Schatten. Dafür muss EOS die Leistung
deiner PV-Anlage in Watt als Messwert bekommen, zum Beispiel über Node-RED, siehe
[Messwerte](#measurement-page).

1. Öffne im Dashboard das Menü **Setup**, Seite **PV system**.
2. Stelle `pvforecast.provider` auf `PVForecastAdaptiveAkkudoktor`. Deine Dachflächen bleiben.
3. Öffne das Menü **Config** und tippe ins Suchfeld `total_measurement_key`.
4. Trag bei `pvforecast.adaptive.total_measurement_key` den Namen deines PV-Messwerts ein und klick
   auf **Set**.

Die lernende Prognose rechnet ebenfalls auf deinem Rechner, ohne Akkudoktor-Server. Nach etwa fünf
Tagen mit Messwerten passt sie sich an deine Anlage an.

(tutorial-faq-x86)=

## Das Add-on startet nicht, im Protokoll steht „X86_V2“

Dein Rechner oder deine virtuelle Maschine bietet nicht die Prozessorbefehle, die EOS braucht
(x86-64-v2). Läuft Home Assistant in Proxmox, stell bei der virtuellen Maschine den CPU-Typ auf `host`
und starte sie neu. Sehr alte Prozessoren ohne diese Befehle können EOS nicht ausführen.

(tutorial-faq-rechner)=

## Reicht mein Rechner, zum Beispiel ein Home Assistant Green?

Für den Anfang reicht ein Raspberry Pi 4 oder 5 mit 4 GB Arbeitsspeicher oder ein Mini-PC. Das Add-on
gibt es auch für 64-Bit-ARM, also für den Home Assistant Green. Wie gut es dort neben Home Assistant
läuft, haben wir noch nicht gemessen. Schreib uns im Forum, wenn du es ausprobierst.

Braucht ein Planungslauf auf einem kleinen Rechner länger als der eingestellte Takt, stell `ems.interval`
höher, zum Beispiel auf `900` Sekunden statt `300`. Mehr unter [Was brauche ich?](#requirements-page)

(tutorial-faq-einstellungen)=

## Wo liegt die Konfigurationsdatei? Im Add-on finde ich sie nicht.

Du brauchst sie nicht. Alles stellst du im Dashboard ein: die wichtigsten Werte unter **Setup**, alle
übrigen unter **Config**. EOS speichert die Werte von selbst. Die Datei im Container von Hand zu
bearbeiten ist nicht nötig.

(tutorial-faq-dashboard)=

## Wo finde ich das Dashboard aus den Videos?

EOS bringt ein eigenes Dashboard mit, EOSdash. In Home Assistant öffnest du es im Add-on mit
**Open Web UI**, mit Docker unter `http://<adresse-des-rechners>:8504`. Dort siehst du Plan, Prognosen und
Einstellungen. Manche Ansichten in den Videos hat Andreas für seine eigene Anlage gebaut, die gibt es
nicht zum Herunterladen.

(tutorial-faq-ohne-ha)=

## Geht EOS auch ohne Home Assistant, zum Beispiel mit ioBroker?

Ja. EOS läuft auch mit Docker, siehe [Schritt 1](eos-installieren.md). Messwerte schickst du dann über die
Schnittstelle von EOS, und dort holst du auch den Plan ab. Das geht aus Node-RED, ioBroker oder einem
eigenen Programm. Eine Anleitung gibt es bisher nur für [Node-RED](akku-nodered.md), und die ist noch
nicht fertig. Die Schnittstelle beschreibt die [Entwickler-Dokumentation](#server-api-page).

## Wo stelle ich Fragen, wo melde ich Fehler?

Fragen und Erfahrungen gehören ins [Akkudoktor-Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).
Fehler im Programm meldest du auf [GitHub](https://github.com/Akkudoktor-EOS/EOS/issues/new/choose).

## Ich will mitentwickeln. Wo fange ich an?

Der Quelltext liegt auf [GitHub](https://github.com/Akkudoktor-EOS/EOS), die
[Entwickler-Dokumentation](https://akkudoktor-eos.readthedocs.io/en/latest/) beschreibt Aufbau,
Schnittstellen und Konfiguration.
