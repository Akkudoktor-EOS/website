% SPDX-License-Identifier: Apache-2.0
(wallbox-ha-openwb)=

# openWB einbinden

EOS steuert die openWB über Home Assistant. Dafür legst du einmal einen *Helfer* an, einen einfachen Schalter.

<div class="steckbrief">

- **Am Ende** kann EOS das Laden starten, stoppen und den Strom einstellen.
- **Dauer** etwa eine halbe Stunde
- **Du brauchst** [Schritt 2](energiezentrale-einrichten.md) und eine openWB im Heimnetz, mit Software ab 2.4

</div>

## Geht es mit deinem Gerät?

| Am echten Gerät geprüft | Noch nicht geprüft |
| --- | --- |
| nach Plan laden, Strom ändern, stoppen (openWB-Software 2.4.0, dreiphasig) | Laden mit Solarüberschuss |

**Nicht möglich:** Zwischen einer und drei Phasen umschalten kann EOS auf diesem Weg nicht.

Die openWB kennt keinen einfachen Schalter „Laden ein/aus“, sondern Lademodi. Der Helfer macht daraus einen
Schalter: Ein ist *Sofortladen*, aus ist *Stop*.

## 1. Am Gerät und in Home Assistant vorbereiten

### openWB in Home Assistant holen

<div class="handlungen">

1. Öffne *Einstellungen → Marketplace*, klick auf **Über Link hinzufügen**, trag
   `https://github.com/a529987659852/openwb2mqtt` ein und klick auf **Hinzufügen**.
   Home Assistant fragt dabei nach einem kostenlosen GitHub-Konto, falls du noch keins verbunden hast
   ([Warum?](#tutorial-faq-github)).
2. Such im Marketplace nach „openWB“, öffne **openWB2 over MQTT or API** und klick auf **Installieren**. Die Einrichtung
   öffnet sich danach von selbst, ein Neustart ist nicht nötig.
3. Lass als Schnittstelle **HTTP API** stehen, **OK**.
4. Ersetz bei **API URL** nur den Namen `openwb.local` durch die IP-Adresse deiner openWB. Das Feld *API Token* bleibt
   leer.
5. Lass den Gerätetyp auf **Ladepunkt**. Die **Geräte-ID** steht in der openWB auf der Seite *Status*, **OK**.
6. Wähl bei **Max. Ladeleistung**, ob die Wallbox 11 oder 22 kW hat. **OK**, dann **Überspringen und fertigstellen**.

</div>

### Den Schalter anlegen

<div class="handlungen">

1. Öffne *Einstellungen → Geräte & Dienste*, Reiter *Helfer*, dann **Helfer erstellen**. Wähl *Template*
   und in der Liste **Schalter**.
2. Trag als Name `openWB Laden Freigabe` ein und bei **Zustand**:

   ```text
   {{ is_state('select.openwb_chargepoint_3_lademodus', 'Instant Charging') }}
   ```

3. Klick bei **Aktionen bei Einschalten** auf **Aktion hinzufügen** und such nach „Lademodus“. Er steht zweimal da:
   Nimm den, bei dem rechts **Auswahl** steht. Klick dann bei **Option auswählen** auf das **+** und wähl bei *Option*
   **Sofortladen**.
4. Mach dasselbe bei **Aktionen bei Ausschalten**, aber mit der Option **Stop**.
5. Klapp **Zusätzliche Optionen** auf und trag bei **Verfügbarkeit** ein:

   ```text
   {{ states('select.openwb_chargepoint_3_lademodus') not in ['unknown', 'unavailable'] }}
   ```

   So meldet der Schalter nicht „aus“, wenn die openWB gerade nicht antwortet.
6. **OK**, dann **Fertigstellen**. Tipp den Schalter dabei nicht an, auch nicht den in der Vorschau.

</div>

Die `3` ist die Geräte-ID. Ist sie bei dir anders, ersetz in beiden Zeilen
`select.openwb_chargepoint_3_lademodus` durch den Namen bei dir. Du findest ihn beim Gerät openWB: *Lademodus*
anklicken, dann das Zahnrad. Schreib `Instant Charging` englisch, auch wenn Home
Assistant „Sofortladen“ anzeigt.

**Achtung:** Der neue Schalter wirkt sofort auf deine Wallbox, auch wenn du ihn von Hand antippst.

(wallbox-openwb-ez)=

## 2. In der Energiezentrale anlegen

Öffne *Geräte & Dienste → EOS Energiezentrale* und klick beim Auto auf das **Zahnrad**. Wähl unter
**Wallbox** den Eintrag **Andere Wallbox (über Home Assistant)**. Trag dann ein:

| Feld | openWB |
| --- | --- |
| *Ladeleistung* | Ladeleistung |
| *Status der Wallbox* | leer lassen |
| *Stecker verbunden* | Ladekabel |
| *Größter Ladestrom (A)* | bei 11 kW `16`, bei 22 kW `32` |
| *Das Auto lädt* | wie dein Auto an der Wallbox lädt, meist dreiphasig |
| *Laden freigeben*, unter **Erweitert** | dein Schalter `openWB Laden Freigabe` |
| *Ladestrom (A)*, unter **Erweitert** | Soll-Ladestrom (Sofortladen) |
| *Phasen*, unter **Erweitert** | Aktive Phasen |
| *Phasenumschaltung nutzen*, unter **Erweitert** | aus |

Prüf auch Felder, die schon ausgefüllt sind. Der Vorschlag kann von einem anderen Gerät stammen.

## 3. Wenn EOS steuern soll

Stell die openWB auf **Stop**. In *Eco* oder *PV* lädt sie sonst nach ihren eigenen Regeln, und EOS hält
sie dabei nicht auf. Gibst du die Steuerung später zurück, bleibt die openWB auf *Stop*. Wähl dann deinen
gewohnten Lademodus wieder selbst.

Weiter mit [Schritt 3, Abschnitt E-Auto](#tutorial-control-car).

## Läuft dein Gerät? Schreib es ins Forum

Am meisten fehlen Erfahrungen mit Solarüberschuss. Schreib ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85), was klappt und was nicht.
Dazu gehören das Modell und die Software der Wallbox, die Version der Energiezentrale und die Zahl der Phasen.
Lass Seriennummer, Adresse und Passwörter weg, auch auf Bildern.

## Klappt nicht?

- **„Die openWB kennt kein Gerät dieses Typs mit dieser Geräte-ID“:** Sieh in der openWB auf der Seite *Status* nach
  der ID deines Ladepunkts.
- **Home Assistant kann die openWB nicht abfragen:** Die nötige Schnittstelle *SimpleAPI* läuft in der openWB von selbst.
  Ist dort die *Benutzerverwaltung* eingeschaltet, kann es haken: Die openWB nennt beides noch nicht verträglich.
- **EOS zeigt die Wallbox nur an:** Unter **Erweitert** sind *Laden freigeben*, *Ladestrom* und
  *Phasen* leer. Trag alle drei ein.
- **Die Energiezentrale nimmt die Phasen nicht an:** *Phasenumschaltung nutzen* ist noch an.
- **Nach dem Einschalten passiert erst nichts:** Warte eine Minute. Im Test lud das Auto nach rund
  40 Sekunden mit voller Leistung.
- **Die Wallbox startet und stoppt von selbst:** Eine zweite Steuerung läuft mit, zum Beispiel evcc, die App
  des Herstellers oder eine Automation. Nimm nur eine.
- **Der Strom springt kurz nach dem Start:** Das ist beim Testen vorgekommen und gab sich nach spätestens
  einer Minute.
