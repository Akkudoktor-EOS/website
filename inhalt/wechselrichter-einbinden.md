% SPDX-License-Identifier: Apache-2.0
(tutorial-inverter-ha-page)=

# Wechselrichter in Home Assistant einbinden

**Einstieg, Vorbereitung für Schritt 3** · [alle Schritte](anleitungen.md)

**Am Ende** zeigt Home Assistant den Ladestand deines Akkus, und du kannst von dort umschalten zwischen
„aus dem Netz laden“ und „Eigenverbrauch“. Mehr braucht [Schritt 3](akku-homeassistant.md) nicht.
Kann dein Gerät auch „Akku halten“, folgt es dem Plan genauer.

**Eigene Anleitungen** gibt es für [Deye](deye-einbinden.md) und für das
[Balkonkraftwerk mit Speicher](balkonkraftwerk-einbinden.md). Für alle anderen Geräte geht es hier
weiter.

**Dauer:** ein Abend, je nach Gerät · **Schwierigkeit:** mittel · Ein Wort unklar? Siehe
[Begriffe](#terms-page).

**Noch nicht mit EOS getestet:** Die Namen der Einstellungen stammen aus den Anleitungen der
Integrationen, Stand Dezember 2026. Läuft dein Gerät mit EOS? Schreib es ins
[Forum](https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85).

<!-- ENTWURF: Aus den Unterlagen der Integrationen gebaut, an keiner Anlage getestet. Vor
Veröffentlichung: Menüweg "Marketplace" in Home Assistant 2026.11 prüfen. Weitere Geräte als eigene
Seiten ergänzen, sobald jemand sie mit EOS betreibt. EOS connect nutzt nur die ältere Schnittstelle
/optimize von EOS: klären, bevor die alten Optimierer entfallen. -->

## Du brauchst

- [ ] Home Assistant OS, siehe [Rechner vorbereiten](rechner-vorbereiten.md)
- [ ] einen Akku, der **aus dem Netz laden** kann. Bei Hybrid-Wechselrichtern ist das üblich.
- [ ] deinen Wechselrichter im Heimnetz: per WLAN-Stick, Netzwerkkabel oder RS485-Adapter

## 1. Integration installieren

Such dein Gerät in der Tabelle. „Enthalten“ heißt: Home Assistant bringt die Integration mit, du fügst
sie unter *Einstellungen → Geräte & Dienste → Integration hinzufügen* hinzu. Alle anderen installierst
du vorher über ihren Link: ab Home Assistant 2026.11 unter *Einstellungen → Marketplace*, davor über
[HACS](https://www.hacs.xyz/). Die Links führen zur Anleitung der jeweiligen Integration.

<!-- pyml disable line-length -->
| Gerät | Integration | So schaltest du das Netzladen |
| --- | --- | --- |
| Deye (Hybrid) | [Solarman](https://github.com/davidrapan/ha-solarman) | eigene Anleitung: [Deye in Home Assistant einbinden](deye-einbinden.md) |
| Fronius GEN24 | [Fronius](https://www.home-assistant.io/integrations/fronius/), enthalten | Schalter `Battery grid charging`, Zahl `Battery charge power limit` |
| Huawei SUN2000 mit LUNA | [Huawei Solar](https://github.com/wlcrs/huawei_solar/wiki) | Aktionen zum erzwungenen Laden |
| Sungrow SH | [Sungrow SHx Modbus](https://github.com/mkaiser/Sungrow-SHx-Inverter-Modbus-Home-Assistant/wiki) | `EMS mode` auf „Forced mode“, dazu „Forced charge“ |
| sonnenBatterie | [sonnenbatterie](https://github.com/weltmeyer/ha_sonnenbatterie) | Aktionen `charge_battery` und `set_operating_mode` |
| E3/DC | [E3DC RSCP](https://github.com/torbennehmer/hacs-e3dc) | Aktionen `manual_charge` und `set_power_mode` |
| Kostal Plenticore | [Kostal Plenticore](https://www.home-assistant.io/integrations/kostal_plenticore/), enthalten | Schalter `Battery manual charge` |
| Victron mit GX-Gerät | [hass-victron](https://github.com/sfstar/hass-victron) | über den Sollwert am Netzanschluss (ESS) |
| SMA | [SMA Solar](https://www.home-assistant.io/integrations/sma/), enthalten | liest nur, schalten geht damit nicht |
| Speicher fürs Balkonkraftwerk | je nach Hersteller | eigene Anleitung: [Balkonkraftwerk mit Speicher einbinden](balkonkraftwerk-einbinden.md) |
<!-- pyml enable line-length -->

Bei drei Geräten musst du das Schreiben erst erlauben: bei Fronius am Wechselrichter Modbus TCP und
„Inverter control via Modbus“ einschalten, bei Huawei beim Einrichten „Elevate permissions“ wählen, bei
Kostal mit dem Installateur-Zugang anmelden.

Dein Gerät fehlt? Such im Forum nach deinem Modell oder schau bei den
[fertigen Lösungen](#inverter-ha-ready).

## 2. Prüfen, was dein Gerät kann

Öffne *Einstellungen → Geräte & Dienste* und dort deinen Wechselrichter. Schritt 3 braucht davon:

| Was | Wofür | Pflicht? |
| --- | --- | --- |
| den Ladestand in Prozent | Startpunkt des Plans | ja |
| Netzladen ein und aus | Zustand `forced_charge` | ja |
| Entladen sperren | Zustand `non_export` (Akku halten) | nein, macht den Plan genauer |

Schreib dir die Namen und die jetzigen Werte auf. Schalte das Netzladen dann einmal von Hand ein und
schau am Wechselrichter, ob er folgt. Stell danach auf die alten Werte zurück. Schalter und Zahlen
stellst du direkt beim Gerät. Eine Aktion rufst du unter *Entwicklerwerkzeuge → Aktionen* auf.

**So sieht es richtig aus:** Du siehst den Ladestand, und der Wechselrichter lädt auf deinen Klick aus
dem Netz.

Entlädt dein Wechselrichter nur bis zu einem Mindest-Ladestand, zum Beispiel 15 %? Trag denselben Wert
in EOS ein: Menü **Setup**, Seite **Devices**, bei deinem Akku `min_soc_percentage`. Sonst plant EOS mit
Energie, die der Wechselrichter nicht hergibt.

(inverter-ha-ready)=

## Fertige Lösungen aus der Community

Du brauchst sie nicht, wenn du Schritt 3 gehst. Sie sind eine Alternative für alle, die lieber ein
fertiges Paket nehmen, das Messwerte und Steuerung mitbringt. Nimm entweder Schritt 3 oder eine
dieser Lösungen: Zwei Steuerungen am selben Akku stören sich.

- [EOS connect](https://github.com/ohAnd/EOS_connect): ein eigenes Add-on. Es holt die Daten aus Home
  Assistant oder openHAB, lässt EOS rechnen und steuert Fronius GEN24 und Victron direkt, andere
  Wechselrichter über Home Assistant oder evcc.
- [EOS Energiezentrale](https://github.com/szech77/HA_EOS_Akkodoktor_Energiezentrale): eine Integration
  für Home Assistant mit Steuerung für Victron und Fronius GEN24. Der Autor nennt den Stand „Alpha“.

[evcc](https://docs.evcc.io/de/features/battery) steuert die Hausbatterie vieler Wechselrichter selbst,
auch beim Deye. An EOS kommt es über EOS connect.

## Klappt nicht?

- **Die Integration findet den Wechselrichter nicht:** Stick oder Adapter hängt in einem anderen Netz,
  zum Beispiel im Gäste-WLAN. Bei Fronius ist Modbus TCP am Gerät noch aus.
- **Umschalten wirkt nicht:** Das Schreiben ist nicht erlaubt, siehe die Hinweise unter der Tabelle.
- **Der Akku entlädt nicht mehr:** Er steht noch in der Betriebsart aus deinem Test. Stell von Hand
  zurück, siehe [Risiko und Rückweg](#requirements-risk).

## Weiter mit

[Schritt 3: Akku steuern mit Home Assistant](akku-homeassistant.md)

```{toctree}
:hidden:

deye-einbinden.md
balkonkraftwerk-einbinden.md
```
