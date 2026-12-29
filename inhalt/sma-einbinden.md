% SPDX-License-Identifier: Apache-2.0
(inverter-sma-page)=

# SMA einbinden

Die Energiezentrale spricht SMA-Geräte direkt über das Heimnetz an. Ob EOS nur mitliest oder auch steuert,
hängt vom Gerät ab.

<div class="steckbrief">

- **Am Ende** kennt EOS Ladestand und Leistung deiner Anlage und kann, wenn dein Gerät es zulässt, den Akku
  steuern.
- **Dauer** etwa eine halbe Stunde, dazu eventuell ein Termin mit dem Installateur
- **Du brauchst** die Energiezentrale **ab 1.4.0**

</div>

## Geht es mit deinem Gerät?

Am echten Gerät ausprobiert ist bisher nur **ein** Modell, der Sunny Tripower 10.0 Smart Energy
mit Firmware 4.08.39.R. „Nur simuliert“ heißt: Nach den Unterlagen von SMA und Tests mit nachgebauten
Geräten sollte es gehen, sicher ist es nicht.

| Dein Gerät | Mitlesen | Akku steuern |
| --- | --- | --- |
| Sunny Tripower Smart Energy (STP SE) | <span class="stand halb">im Praxistest</span> am Modell 10.0 | <span class="stand halb">im Praxistest</span> am Modell 10.0 |
| Sunny Boy Storage | <span class="stand offen">nur simuliert</span> | <span class="stand offen">nur simuliert</span> |
| Sunny Boy Smart Energy | <span class="stand offen">nur simuliert</span> | <span class="stand nein">geht wohl nicht</span> laut Berichten von Nutzern lehnt er die Befehle ab |
| Sunny Island | <span class="stand offen">nur simuliert</span> | <span class="stand nein">offen</span> unbekannt, ob er die Befehle annimmt |
| Sunny Boy und Sunny Tripower ohne Akku | <span class="stand offen">nur simuliert</span> | kein Akku, nichts zu steuern |

Steht bei deinem Gerät „nur simuliert“? Lass die Steuerung zuerst aus und vergleich die Werte mit der
SMA-App. Schreib dann, ob es passt, siehe [Läuft dein Gerät?](#inverter-sma-feedback)

## 1. Am Gerät vorbereiten

Bring zuerst die Firmware auf den neuesten Stand. Du findest sie auf der Produktseite deines Geräts bei
[SMA](https://www.sma.de/). Alles hier beruht auf neueren Versionen, mit älteren kann sich das Gerät anders
verhalten.

Ab Werk ist die Schnittstelle *Modbus* aus. Je nach Gerät brauchst du dafür die Anmeldung als **Installateur**. Hast du
sie nicht, bitte deinen Installateur darum und frag ihn, ob er das aus der Ferne einschalten kann.

<div class="handlungen">

1. Öffne die Adresse des Wechselrichters im Browser. Warnt der Browser vor einer unsicheren Verbindung, liegt das
   am Zertifikat, das der Wechselrichter selbst mitbringt. Prüf, ob die Adresse stimmt. In Chrome geht es dann
   mit **Erweitert** und **Weiter zu …** zur Anmeldung.
2. Melde dich als **Installateur** an.
3. Wähl **Geräteparameter**, dann **Parameter bearbeiten**.
4. Öffne **Externe Kommunikation → Modbus → TCP-Server** und stell *Modbus TCP-Server eingeschaltet* auf
   **Ja**. Der Port bleibt 502.
5. Oben unter *Nicht gespeicherte Änderungen* siehst du, was du geändert hast. Klick auf **Alle speichern**.
6. Stell in deinem Router ein, dass der Wechselrichter immer dieselbe IP-Adresse bekommt.

</div>

Bei älteren Geräten und anderer Software können die Menüs anders heißen.

## 2. In der Energiezentrale anlegen

- **Mit Akku:** Leg das Gerät als **Speicher** an und wähl als Hersteller **SMA**. Das gilt auch, wenn Solarmodule
  und Akku am selben Gerät hängen.
- **Ohne Akku:** Leg es als **PV-Wechselrichter** an.

Die Adresse sucht die Energiezentrale selbst, Größe und Leistung des Akkus liest sie aus. Bleibt die Adresse
leer, ist Modbus meist noch aus.

Werte für Netz und Hausverbrauch gibt es nur mit einem *SMA Energy Meter* oder *Sunny Home Manager*, den der
Wechselrichter kennt. Ein Balkonkraftwerk legst du als eigenen PV-Wechselrichter an. Sonst wird der
Hausverbrauch zu niedrig angezeigt oder fehlt ganz, und EOS plant mit zu wenig Verbrauch.

(inverter-sma-control)=

## 3. Wenn EOS steuern soll

Ab Werk liest die Energiezentrale nur. Schau erst ein, zwei Tage zu, wie in
[Schritt 3](steuerung-einschalten.md) beschrieben. Dann:

<div class="handlungen">

1. Schalt im Sunny Portal **Prognosebasiertes Laden** aus. Auch andere Programme wie evcc dürfen den
   Akku nicht gleichzeitig steuern.
2. Öffne *Geräte & Dienste → EOS Energiezentrale*, beim Speicher das **Zahnrad**, dann **Steuerung** und
   **EOS darf steuern**. Damit darf EOS das Laden und Entladen begrenzen.
3. Lass **Laden aus dem Netz möglich** zuerst aus. Schalt es nur ein, wenn EOS den Akku auch mit billigem
   Netzstrom laden soll.
4. Weiter bei [Schritt 3, Abschnitt Akku](#tutorial-control-battery), ab Punkt 6.

</div>

**Achtung:** Fällt Home Assistant aus, während der Akku aus dem Netz lädt, lädt er weiter, bis er voll ist oder
Home Assistant wieder läuft. Alle anderen Vorgaben vergisst der Wechselrichter von selbst, beim Sunny Tripower
Smart Energy nach gut fünf Minuten. Danach regelt er wieder wie gewohnt.

(inverter-sma-writes)=

### Schadet das häufige Schreiben dem Gerät?

Nach den Unterlagen von SMA spricht wenig dafür. Ausdrücklich ausgeschlossen hat SMA es aber nicht.

- **Machen das andere auch so?** Ja. evcc und OpenEMS schreiben in dieselben Register und schicken die Vorgaben
  ebenfalls laufend neu, solange sie den Akku steuern. evcc zum Beispiel alle 30 Sekunden.
- **Warum so oft?** Der Wechselrichter vergisst die Vorgaben von EOS nach kurzer Zeit. Die Energiezentrale
  schickt sie deshalb alle 15 Sekunden neu.
- **Was ist die Sorge?** SMA warnt: Wer dauerhaft gespeicherte Einstellungen ständig ändert, zerstört mit der
  Zeit den Speicherbaustein im Gerät.
- **Was sagt SMA zu den Vorgaben, die EOS schickt?** In der Liste für den Sunny Boy Storage (ab Firmware
  3.12.33.R) stehen sie alle als reine Steuerwerte, ohne diese Warnung. In der Liste für den Sunny Tripower
  Smart Energy (3.01.09.R) steht nur die Hälfte davon, auch ohne Warnung. Zur anderen Hälfte fehlt dort eine
  Angabe. In Unterlagen von 2015 für ältere Geräte war das bei einem Teil der Werte noch anders. Auch
  deshalb: erst die Firmware aktualisieren.
- **Die Energiezentrale warnt trotzdem.** Im Protokoll meldet sie täglich häufige Schreibbefehle, denn sie
  zählt vorsichtshalber jeden mit. Beim SMA ist diese Meldung zu erwarten.

Ist dir das zu unsicher, lass die Steuerung aus. Planen und anzeigen geht auch so, dabei schreibt EOS nichts.

(inverter-sma-feedback)=

## Läuft dein Gerät? Schreib es ins Forum

Am meisten fehlen Erfahrungen mit **Sunny Boy Storage**, **Sunny Boy Smart Energy** und **Sunny Island**. Auch
ein kurzes „läuft“ hilft, genauso wie „geht nicht“. Schreib ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85):

- **Gerät:** genaues Modell, Firmware und Akku
- **Energiezentrale:** welche Version
- **Mitlesen:** Passen Akkustand und Leistungen zur SMA-App?
- **Steuern**, falls du es ausprobiert hast: Was hat geklappt, was nicht? Zum Beispiel Entladen sperren oder aus
  dem Netz laden.

Probier das Steuern nur aus, wenn du dabeibleiben und es wieder ausschalten kannst. Lass Seriennummer,
Adresse und Passwörter weg, auch auf Bildern.

## Klappt nicht?

- **Keine Adresse gefunden:** Modbus ist am Gerät noch aus, oder das Gerät hängt in einem anderen Netz. Du kannst
  die Adresse auch selbst eintragen, sie steht in deinem Router.
- **„Dieser Wechselrichter hat einen Akku“:** Leg ihn als **Speicher** an, sonst plant EOS den Akku nicht ein.
- **Netz und Hausverbrauch fehlen:** Öffne *Geräte & Dienste → EOS Energiezentrale*, beim Speicher das
  **Zahnrad**, dann **Messwerte**. Klapp *Erweitert: Werte vom Speicher-Wechselrichter* auf und schalt **Misst den
  Netzanschluss** ein. Das geht nur mit einem Zähler von SMA, den der Wechselrichter kennt.
- **Der Akku lädt nicht aus dem Netz:** Folgt er dem Befehl nicht, bricht die Energiezentrale ab und versucht es
  nach 15 Minuten neu. Nach drei Fehlversuchen musst du die Energiezentrale neu laden.
