% SPDX-License-Identifier: Apache-2.0
(requirements-page)=

# Passt EOS zu mir?

EOS rechnet, wann dein Akku lädt oder entlädt, wann das E-Auto lädt und wann die Spülmaschine läuft.
Diese drei Fragen klären, ob das bei dir geht.

## Kurz-Check

- [ ] Ich habe etwas, das sich zeitlich verschieben lässt: einen Akku, ein E-Auto oder große
  Haushaltsgeräte.
- [ ] Ich nutze Home Assistant, oder ich will es einrichten.
- [ ] Bei mir kann ein kleiner Rechner rund um die Uhr laufen. Läuft bei dir schon Home Assistant, ist das
  erfüllt.

**Dreimal ja? Dann passt EOS zu dir.** Leg am besten gleich ein kostenloses
[GitHub-Konto](https://github.com/signup) an, das brauchst du in Schritt 2
([Warum?](#tutorial-faq-github)). Ohne Home Assistant geht es nur [von Hand](von-hand.md).

## Lohnt es sich?

**EOS spart Geld, wenn dein Strom mal billig und mal teuer ist.** Das geht mit einem dynamischen
Stromtarif, mit einem einfachen Hoch- und Niedertarif, mit einem Netzentgelt nach Uhrzeit (§ 14a) und mit
Direktvermarktung. Was das bei dir ungefähr
bringt, zeigt der [Rechner](lohnt-sich.md). Mit festem Tarif kannst du EOS ausprobieren und sehen, was deine
Anlage tut.

Dein dynamischer Tarif, zum Beispiel Tibber, aWATTar oder Rabot, muss nicht eigens unterstützt werden: Er
folgt dem Börsenpreis, den EOS abruft. EOS selbst ist kostenlos und braucht kein Konto.

## So arbeitet EOS

```mermaid
flowchart LR
    M["Messwerte<br/>Ladestand, Verbrauch"] --> EOS["EOS<br/>rechnet den Plan"]
    P["Prognosen<br/>PV, Preis, Wetter"] --> EOS
    EOS --> S["Energiezentrale<br/>zeigt und schaltet"]
    S --> G["Geräte<br/>Wechselrichter, Wallbox, Steckdosen"]
    G -. "mit neuen Messwerten" .-> M
```

Am wichtigsten ist der Ladestand des Akkus: Damit beginnt der Plan. Hausverbrauch, Netzbezug und der
Ladestand des E-Autos machen ihn genauer. Ohne gemessenen Verbrauch rechnet EOS mit einem typischen
Tagesverlauf aus deinem Jahresverbrauch. Details stehen unter [Messwerte](#measurement-page) (englisch).

## Welcher Rechner reicht?

**Läuft bei dir schon Home Assistant OS, reicht der Rechner.** Sonst nimm einen, der immer an ist: einen
Raspberry Pi 4 oder 5 oder einen Mini-PC, siehe [Rechner vorbereiten](#tutorial-prepare-page).

<details class="mehr"><summary>Genauer</summary>

Der Rechner braucht 64 Bit. Es geht auch ein NAS mit Docker. Für den Raspberry Pi empfehlen wir vorläufig
4 GB Arbeitsspeicher; ob 2 GB reichen, ist noch nicht gemessen. Zum Start reicht eine SD-Karte ab 32 GB,
für den Dauerbetrieb ist eine SSD besser. 32-Bit-Systeme (armv6, armv7) gehen nur mit Selbstkompilieren;
ob dein Rechner 64 Bit hat, zeigt `uname -m` (`aarch64` oder `x86_64`). Mehr unter
[EOS auf kleinen Geräten](#smalldevices-page).

Die Energiezentrale braucht **Home Assistant 2026.11 oder neuer** und EOS ab Version 0.4.

</details>

## Welche Geräte gehen?

Wechselrichter, Wallboxen und Haushaltsgeräte stehen mit ihrem Stand unter
[Welche Geräte gehen mit EOS?](geraete.md)

(requirements-risk)=

## Risiko und Rückweg

- **Schritt 1 und 2 schalten nichts.** Geschaltet wird erst, wenn du selbst die Steuerung einschaltest.
- **Grenzen bleiben beim Gerät.** Mindestladestand, Ladestrom und Schutzabschaltungen setzen weiterhin
  dein Wechselrichter und das BMS durch.
- **Zurück zum Normalbetrieb:** In der Energiezentrale **Steuerung zurückgeben**. Bei eigener
  Automation oder Flow: ausschalten und den Wechselrichter einmal von Hand auf seine normale
  Betriebsart stellen. Für den Deye stehen die Schritte unter
  [Zurück zum Normalbetrieb](#inverter-ha-deye-back).
- **Wenn etwas ausfällt:** Die Energiezentrale schaltet die Steuerung bei Steuerfehlern und längerem
  Verbindungsausfall ab. Fällt der ganze Rechner aus, kann das Gerät in der letzten Einstellung
  bleiben, zum Beispiel beim Laden aus dem Netz. Das gilt auch für eigene Automationen und Flows.
  Schau in den ersten Tagen täglich nach, ob alles läuft.

<!-- TODO: Rückfall-Regel als fertigen Baustein in examples/akku-homeassistant und examples/akku-nodered. -->
