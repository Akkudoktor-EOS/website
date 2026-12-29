% SPDX-License-Identifier: Apache-2.0
(tutorial-inverter-ha-page)=

# Wechselrichter und Speicher einbinden

Siehst du in Home Assistant schon, was deine Solaranlage liefert und wie voll dein Akku ist? Dann
brauchst du diese Seite nicht, weiter mit [Schritt 2](energiezentrale-einrichten.md).

<div class="steckbrief">

- **Am Ende** zeigt Home Assistant, wie voll der Akku ist, was die Sonne liefert und was du aus dem
  Netz holst.
- **Dauer** ein Abend, je nach Gerät
- **Du brauchst** Home Assistant und deinen Wechselrichter im Heimnetz (WLAN-Stick, Netzwerkkabel oder
  RS485-Adapter)

</div>

Für [Deye](deye-einbinden.md), [SMA](sma-einbinden.md), [SolarEdge](solaredge-einbinden.md) und das
[Balkonkraftwerk mit Speicher](balkonkraftwerk-einbinden.md) gibt es eigene Anleitungen.

**Noch nicht mit EOS getestet:** Die Namen der Einstellungen stammen aus den Anleitungen der
Integrationen, Stand Dezember 2026. Läuft dein Gerät mit EOS? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<!-- ENTWURF: Aus den Unterlagen der Integrationen gebaut, an keiner Anlage getestet. Weitere Geräte als
eigene Seiten ergänzen, sobald jemand sie mit EOS betreibt. EOS connect nutzt nur die ältere
Schnittstelle /optimize von EOS: klären, bevor die alten Optimierer entfallen. -->

## 1. Integration installieren

Such dein Gerät in der Tabelle. „Enthalten“ heißt: Home Assistant bringt die Integration mit, du fügst
sie unter *Einstellungen → Geräte & Dienste → Integration hinzufügen* hinzu. Alle anderen installierst
du vorher über ihren Link unter *Einstellungen → Marketplace*. Die Links führen zur Anleitung der
jeweiligen Integration.

<!-- pyml disable line-length -->
| Gerät | Integration | So schaltest du das Netzladen |
| --- | --- | --- |
| Deye (Hybrid) | [SolarAssistant](https://solar-assistant.io/help/home-assistant/setup) oder [Solarman](https://github.com/davidrapan/ha-solarman) | eigene Anleitung: [Deye einbinden](deye-einbinden.md) |
| Fronius GEN24 | [Fronius](https://www.home-assistant.io/integrations/fronius/), enthalten | Schalter `Battery grid charging`, Zahl `Battery charge power limit` |
| Huawei SUN2000 mit LUNA | [Huawei Solar](https://github.com/wlcrs/huawei_solar/wiki) | Aktionen zum erzwungenen Laden |
| Sungrow SH | [Sungrow SHx Modbus](https://github.com/mkaiser/Sungrow-SHx-Inverter-Modbus-Home-Assistant/wiki) | `EMS mode` auf „Forced mode“, dazu „Forced charge“ |
| sonnenBatterie | [sonnenbatterie](https://github.com/weltmeyer/ha_sonnenbatterie) | Aktionen `charge_battery` und `set_operating_mode` |
| E3/DC | [E3DC RSCP](https://github.com/torbennehmer/hacs-e3dc) | Aktionen `manual_charge` und `set_power_mode` |
| Kostal Plenticore | [Kostal Plenticore](https://www.home-assistant.io/integrations/kostal_plenticore/), enthalten | Schalter `Battery manual charge` |
| Victron mit GX-Gerät | [hass-victron](https://github.com/sfstar/hass-victron) | über den Sollwert am Netzanschluss (ESS) |
| SMA | [SMA Solar](https://www.home-assistant.io/integrations/sma/), enthalten | liest nur. Steuern geht ab 1.4.0 direkt mit der Energiezentrale: [SMA einbinden](sma-einbinden.md) |
| SolarEdge | [SolarEdge Modbus](https://www.home-assistant.io/integrations/solaredge_modbus/), enthalten | eigene Anleitung: [SolarEdge einbinden](solaredge-einbinden.md) |
| Speicher fürs Balkonkraftwerk | je nach Hersteller | eigene Anleitung: [Balkonkraftwerk mit Speicher einbinden](balkonkraftwerk-einbinden.md) |
<!-- pyml enable line-length -->

(inverter-ha-write)=

Bei vier Geräten musst du das Schreiben erst erlauben: bei Fronius am Wechselrichter Modbus TCP und
„Inverter control via Modbus“ einschalten, bei Huawei beim Einrichten „Elevate permissions“ wählen, bei
Kostal mit dem Installateur-Zugang anmelden, bei Victron ab Venus OS v3.86 am GX-Gerät das Schreiben über Modbus TCP
freigeben.

Beim Victron hängt der Weg von der Oberfläche des GX-Geräts ab:

- **Neue Oberfläche:** *Einstellungen → Integrationen → Modbus TCP-Server*, dort *Zugriffsberechtigungen* auf
  **Schreiben erlaubt**.
- **Klassische Oberfläche:** *Einstellungen → Dienste → Modbus/TCP*, dort *Access permissions* auf **Write allowed**.

Fronius GEN24, Victron GX und Huawei SUN2000 kann die Energiezentrale auch **direkt** über das Heimnetz
verbinden (Modbus), den Deye nur per Kabel. Die Integration ist trotzdem sinnvoll,
damit Home Assistant die Werte deiner Anlage kennt.

Dein Gerät fehlt? Such im Forum nach deinem Modell, oder schau dir
[andere Programme mit EOS](#inverter-ha-ready) an.

## 2. Prüfen, was dein Gerät kann

Öffne *Einstellungen → Geräte & Dienste* und dort deinen Wechselrichter. Du brauchst davon:

| Was | Wofür | Pflicht? |
| --- | --- | --- |
| den Ladestand in Prozent | Startpunkt des Plans | ja |
| Netzladen ein und aus | EOS lädt, wenn Strom billig ist | nur, wenn EOS den Akku steuern soll |
| Entladen sperren | EOS hält den Akku für teure Stunden zurück | nein, macht den Plan genauer |

**So sieht es richtig aus:** Du siehst beim Wechselrichter den Ladestand in Prozent. Mehr brauchst du
für Schritt 2 nicht; geschaltet wird erst in [Schritt 3](steuerung-einschalten.md).

Entlädt dein Wechselrichter nur bis zu einem Mindest-Ladestand, zum Beispiel 15 %? Merk dir den Wert.
Du stellst ihn später in EOS ein, sonst plant EOS mit Energie, die der Wechselrichter nicht hergibt.

## Klappt nicht?

- **Die Integration findet den Wechselrichter nicht:** Stick oder Adapter hängt in einem anderen Netz,
  zum Beispiel im Gäste-WLAN. Bei Fronius ist Modbus TCP am Gerät noch aus.
- **Umschalten wirkt nicht:** Das Schreiben ist nicht erlaubt, siehe die Hinweise unter der Tabelle.
- **Der Akku entlädt nicht mehr:** Er steht noch in der Betriebsart aus deinem Test. Stell von Hand
  zurück, siehe [Risiko und Rückweg](#requirements-risk).
