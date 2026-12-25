"""Gezeichnete Bausteine der Seite: Symbole, das Tagesbild der Startseite und die drei Schrittbilder."""

from __future__ import annotations

SYMBOLE = {
    "achtung": '<path d="M12 4 2.8 19.5h18.4zM12 10v4.3M12 16.9h.01"/>',
    "akku": '<rect x="2" y="7" width="17" height="10" rx="2.5"/><path d="M22 10.7v2.6M6 10.3v3.4M9.5 10.3v3.4M13 10.3v3.4"/>',
    "auto": '<path d="M4.6 17H3.5a1 1 0 0 1-1-1v-3.2c0-.8.5-1.6 1.3-1.9L6 10l1.6-3.4a2 2 0 0 1 1.8-1.2h5.2a2 2 0 0 1 1.8 1.2L18 10l2.2.9c.8.3 1.3 1.1 1.3 1.9V16a1 1 0 0 1-1 1h-1.1M9 17h6M6.3 10h11.4"/><circle cx="6.8" cy="17" r="2"/><circle cx="17.2" cy="17" r="2"/>',
    "frage": '<circle cx="12" cy="12" r="9"/><path d="M9.3 9.2a2.8 2.8 0 0 1 5.5.8c0 1.9-2.8 2.4-2.8 4M12 17.2h.01"/>',
    "geschenk": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v7a1.8 1.8 0 0 0 1.8 1.8h10.4A1.8 1.8 0 0 0 19 19v-7M12 8v12.8M12 8C10.9 5.2 9.6 3.4 8 3.4a2.3 2.3 0 0 0 0 4.6M12 8c1.1-2.8 2.4-4.6 4-4.6A2.3 2.3 0 0 1 16 8"/>',
    "haken": '<path d="M4.5 12.5 10 18 19.5 7"/>',
    "haus": '<path d="M3.5 11.5 12 4l8.5 7.5M6 9.5V20h12V9.5M10 20v-5.5h4V20"/>',
    "herz": '<path d="M12 20s-7.8-4.7-7.8-10.3A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.8 2.5C19.8 15.3 12 20 12 20z"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.2M12 7.8h.01"/>',
    "konto": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/>',
    "liste": '<path d="M9.5 6H20M9.5 12H20M9.5 18H20M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    "netz": '<path d="M12 2.8 6.6 21M12 2.8 17.4 21M4.5 8.2h15M7.8 12.6h8.4M9.6 11.2l6.2 6M14.4 11.2l-6.2 6"/>',
    "offen": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.7 4.5l-3.4 15"/>',
    "ohne-abo": '<rect x="4" y="5" width="16" height="16" rx="2.5"/><path d="M8.5 2.8v4M15.5 2.8v4M4 10.2h16M9.8 13.4l4.4 4.4M14.2 13.4l-4.4 4.4"/>',
    "ohne-konto": '<circle cx="9.5" cy="8" r="4"/><path d="M2.5 20.5a7 7 0 0 1 11.2-5.6M16.5 15.5l5 5M21.5 15.5l-5 5"/>',
    "ohne-wolke": '<path d="M3 3l18 18M6.2 9.3A5 5 0 0 0 7.5 19h8.6M9.3 5.6a6.5 6.5 0 0 1 8.4 4.5 4.5 4.5 0 0 1 3.2 6.9"/>',
    "pfeil": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "preis": '<path d="M18.5 6.4a7.3 7.3 0 1 0 0 11.2M3.5 10.4h9.5M3.5 13.6h8.5"/>',
    "rechner": '<rect x="4" y="4" width="16" height="16" rx="2.5"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 1.8V4M15 1.8V4M9 20v2.2M15 20v2.2M1.8 9H4M1.8 15H4M20 9h2.2M20 15h2.2"/>',
    "sonne": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3 7 7M17 17l1.7 1.7M5.3 18.7 7 17M17 7l1.7-1.7"/>',
    "sprechen": '<path d="M20.5 11.8a7.6 7.6 0 0 1-7.6 7.6H4l1.9-2.9a7.6 7.6 0 1 1 14.6-4.7z"/>',
    "spuel": '<rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M4 8h16M7.4 5.5h.01M10.4 5.5h.01"/><circle cx="12" cy="14.5" r="3.4"/>',
    "uhr": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    "waerme": '<path d="M9.5 14.2V5a2.5 2.5 0 0 1 5 0v9.2a4.3 4.3 0 1 1-5 0zM12 9v7.5"/>',
    "werkzeug": '<path d="M14.6 6.4a4 4 0 0 1 5-1l-2.8 2.8 2 2 2.8-2.8a4 4 0 0 1-5.4 5.2l-7.6 7.7a2 2 0 0 1-2.9-2.9l7.7-7.6a4 4 0 0 1 1.2-3.4z"/>',
    "ziel": '<path d="M5.5 21V4M5.5 4.5h12.5l-2.6 4.2L18 13H5.5"/>',
}


def symbol(name: str) -> str:
    return f'<svg class="symbol" viewBox="0 0 24 24" aria-hidden="true">{SYMBOLE[name]}</svg>'


# ---------- Tagesbild der Startseite ----------

# Erfundener Beispieltag: Strompreis je Stunde in Cent
PREISE = [27, 24, 22, 21, 22, 25, 31, 36, 37, 33, 28, 24, 21, 20, 22, 26, 32, 39, 43, 44, 41, 36, 32, 29]
BILLIG = 24
TEUER = 39

# Spur, Symbol, Blöcke: (Art, mit EOS von-bis, ohne EOS von-bis). None = Block gibt es in dieser Ansicht nicht
SPUREN = [
    (
        "Akku",
        "akku",
        [
            ("laden", (1, 5), None),
            ("abgeben", (6, 10), None),
            ("laden", (11, 15), (9, 13)),
            ("abgeben", (16, 24), (16, 20)),
        ],
    ),
    ("E-Auto", "auto", [("auto", (1, 5), (17, 21))]),
    ("Spülmaschine", "spuel", [("spuel", (12, 14), (19, 21))]),
]


def tagesbild() -> str:
    balken = "".join(
        f'<i{" class=billig" if p <= BILLIG else " class=teuer" if p >= TEUER else ""} style="--h:{p / max(PREISE):.2f}"></i>'
        for p in PREISE
    )
    spuren = []
    for name, bild, bloecke in SPUREN:
        teile = []
        for art, mit, ohne in bloecke:
            a, b = mit
            oa, ob = ohne or ((a + b) / 2, (a + b) / 2)
            nur = "" if ohne else ' data-nur="mit"'
            teile.append(f'<b class="{art}"{nur} style="--a:{a};--b:{b};--oa:{oa:g};--ob:{ob:g}"></b>')
        spuren.append(
            f'<div class="spur"><span class="spurname">{symbol(bild)}{name}</span>'
            f'<span class="bahn">{"".join(teile)}</span></div>'
        )
    return (
        '<figure class="tag" data-ansicht="mit">\n'
        '<div class="tag-kopf"><strong>Ein Beispieltag</strong>'
        '<span class="umschalter" role="group" aria-label="Vergleich">'
        '<button type="button" data-zeige="ohne" aria-pressed="false">Ohne EOS</button>'
        '<button type="button" data-zeige="mit" aria-pressed="true">Mit EOS</button></span></div>\n'
        '<div class="tag-bild" aria-hidden="true">\n'
        '<div class="fenster"><span class="guenstig" style="--a:1;--b:5">günstig</span>'
        '<span class="guenstig" style="--a:11;--b:15">günstig</span>'
        '<span class="teuer" style="--a:17;--b:21">teuer</span></div>\n'
        f'<div class="spur spur-preis"><span class="spurname">{symbol("preis")}Strompreis</span>'
        f'<span class="bahn balken">{balken}</span></div>\n'
        f'<div class="spur spur-sonne"><span class="spurname">{symbol("sonne")}Sonne</span><span class="bahn">'
        '<svg viewBox="0 0 24 10" preserveAspectRatio="none">'
        '<path d="M7.5 10C10 10 10.4 1 12.8 1S15.6 10 18 10z"/></svg></span></div>\n'
        + "\n".join(spuren)
        + '\n<div class="spur stunden"><span class="spurname"></span><span class="bahn">'
        + "".join(f'<i style="--a:{h}">{h}</i>' for h in (0, 6, 12, 18))
        + '<i style="--a:24">24 Uhr</i></span></div>\n</div>\n'
        '<ul class="tag-legende" aria-hidden="true"><li class="laden">Akku lädt</li>'
        '<li class="abgeben">Akku versorgt das Haus</li></ul>\n'
        '<figcaption><span class="nur-ohne">Auto und Spülmaschine laufen abends, wenn der Strom am teuersten '
        'ist.</span><span class="nur-mit">Alles rückt in die günstigen Stunden. Abends kommt der Strom aus dem '
        "Akku.</span></figcaption>\n</figure>"
    )


# ---------- Bilder zu den drei Schritten ----------


def _klein(name: str, x: float, y: float) -> str:
    return (
        f'<g transform="translate({x - 13} {y - 13}) scale(1.083)" class="strich">{SYMBOLE[name]}</g>'
    )


SCHRITTBILDER = {
    "1": (
        '<rect class="fl" x="70" y="20" width="180" height="112" rx="13"/><path class="li" d="M70 42h180"/>'
        '<circle class="pu" cx="84" cy="31" r="2.8"/><circle class="pu" cx="94" cy="31" r="2.8"/>'
        '<circle class="pu" cx="104" cy="31" r="2.8"/>'
        '<g transform="translate(160 77)"><path class="ma" d="M-17.5 5A18.2 18.2 0 0 1 11-14.5"/>'
        '<path class="ma2" d="M17.5-5A18.2 18.2 0 0 1-11 14.5"/>'
        '<path class="sp" d="m8.5-22 9.5 9.2-13 2.6z"/><path class="sp2" d="m-8.5 22-9.5-9.2 13-2.6z"/></g>'
        '<rect class="ba" x="112" y="113" width="96" height="6" rx="3"/>'
        '<rect class="gr" x="112" y="113" width="66" height="6" rx="3"/>'
    ),
    "2": (
        '<rect class="fl" x="42" y="20" width="236" height="112" rx="13"/>'
        '<rect class="ba" x="60" y="44" width="200" height="14" rx="7"/>'
        '<rect class="ba" x="60" y="70" width="200" height="14" rx="7"/>'
        '<rect class="ba" x="60" y="96" width="200" height="14" rx="7"/>'
        '<rect class="gr" x="72" y="44" width="50" height="14" rx="7"/>'
        '<rect class="gz" x="186" y="44" width="68" height="14" rx="7"/>'
        '<rect class="vi" x="66" y="70" width="46" height="14" rx="7"/>'
        '<rect class="bl" x="152" y="96" width="34" height="14" rx="7"/>'
        '<path class="je" d="M138 34v84"/><circle class="jp" cx="138" cy="33" r="4.5"/>'
    ),
    "3": (
        '<path class="li" d="M160 62v18M160 80H88v14M160 80v14M160 80h72v14"/>'
        '<rect class="gr" x="121" y="20" width="78" height="40" rx="20"/><circle class="kn" cx="179" cy="40" r="15"/>'
        '<circle class="fl" cx="88" cy="114" r="21"/><circle class="fl" cx="160" cy="114" r="21"/>'
        '<circle class="fl" cx="232" cy="114" r="21"/>'
        + _klein("akku", 88, 114)
        + _klein("auto", 160, 114)
        + _klein("spuel", 232, 114)
    ),
}


def schrittbild(nummer: str) -> str:
    return f'<svg viewBox="0 0 320 150" aria-hidden="true">{SCHRITTBILDER[nummer]}</svg>'


# ---------- Potenzial-Rechner ----------

# Regler: Kurzname, Symbol, Beschriftung, Hinweis, Einheit, Text bei 0, Werte, Vorgabe
REGLER = [
    ("haus", "haus", "Strom im Haushalt", "im Jahr, ohne Auto und Wärmepumpe", "kWh", "",
     [1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 6000, 7000, 8000], 4000),
    ("sonne", "sonne", "Solaranlage", "Größe der Module", "kWp", "keine",
     [0, 0.8, 2, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30], 10),
    ("akku", "akku", "Akku", "nutzbare Größe", "kWh", "keiner",
     [0, 2, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50], 10),
    ("auto", "auto", "E-Auto", "Strecke im Jahr, die du zu Hause lädst", "km", "keins",
     [0, 3000, 5000, 8000, 10000, 12000, 15000, 20000, 25000, 30000], 0),
    ("waerme", "waerme", "Wärmepumpe", "ihr Strom im Jahr, nicht die Wärme", "kWh", "keine",
     [0, 2000, 3000, 4000, 5000, 6000, 8000], 0),
]

# Nur beim Hoch- und Niedertarif sichtbar, Preise brutto
REGLER_ZWEI = [
    ("nt", "uhr", "Niedertarif", "von 0 bis 5 Uhr, mit allen Steuern", "ct", "",
     [x / 2 for x in range(20, 61)], 16.5),
    ("ht", "preis", "Hochtarif", "die übrige Zeit, mit allen Steuern", "ct", "",
     [x / 2 for x in range(40, 101)], 26.5),
    ("grund", "liste", "Grundgebühr", "im Monat", "€", "keine", list(range(0, 31)), 15),
]


def rechner(betreiber: list[str]) -> str:
    """Eingaben und leere Ausgabe. vorlage/rechner.js rechnet und füllt sie."""

    def zahl(x: float) -> str:
        return f"{int(x):,}".replace(",", ".") if x == int(x) else str(x).replace(".", ",")

    def schieber(kurz: str, bild: str, name: str, hinweis: str, einheit: str, leer: str, werte: list, vorgabe: float) -> str:
        liste = " ".join(f"{w:g}" for w in werte)
        return (
            f'<div class="regler"><label for="rechner-{kurz}">{symbol(bild)}<span><strong>{name}</strong> {hinweis}</span></label>'
            f'<output for="rechner-{kurz}" id="rechner-{kurz}-wert">{zahl(vorgabe) + " " + einheit if vorgabe else leer}</output>'
            f'<input type="range" id="rechner-{kurz}" data-ein="{kurz}" data-werte="{liste}" data-einheit="{einheit}" data-leer="{leer}" '
            f'min="0" max="{len(werte) - 1}" step="1" value="{werte.index(vorgabe)}"></div>\n'
        )
    regler = "".join(schieber(*r) for r in REGLER)
    zwei = "".join(schieber(*r) for r in REGLER_ZWEI)
    wahl = "".join(f'<option value="{i}">{name}</option>' for i, name in enumerate(betreiber))
    return (
        '<div class="rechner" data-rechner>\n<div class="rechner-ein" role="group" aria-label="Deine Anlage">\n'
        f"{regler}"
        f'<div class="regler wahl"><label for="rechner-tarif">{symbol("preis")}<span><strong>Neuer Stromtarif</strong> mit dem du rechnen willst</span></label>'
        '<select id="rechner-tarif" data-tarif><option value="dynamisch">Dynamisch, folgt der Strombörse</option>'
        '<option value="zwei">Hoch- und Niedertarif, nachts billiger</option></select></div>\n'
        f'<div class="zwei-preise" data-zwei hidden>\n{zwei}</div>\n'
        f'<div class="regler wahl"><label for="rechner-netz">{symbol("netz")}<span><strong>Netzbetreiber</strong> steht auf der Stromrechnung</span></label>'
        f'<select id="rechner-netz" data-netz>{wahl}</select></div>\n'
        '<p class="rechner-kurz" aria-hidden="true">Mögliche Ersparnis <strong data-aus="kurz"></strong></p>\n</div>\n'
        '<div class="rechner-aus" role="group" aria-label="Ergebnis">\n'
        '<div class="rechner-kopf" aria-live="polite"><p>Mögliche Ersparnis im Jahr</p>'
        '<p class="summe" data-aus="summe">…</p>'
        '<p><strong class="urteil" data-aus="urteil"></strong> <span data-aus="satz"></span></p></div>\n'
        '<ol class="hebel" data-aus="hebel"></ol>\n<p class="vergleich" data-aus="vergleich"></p>\n<p class="ausserdem" data-aus="ausserdem"></p>\n'
        "<noscript><p>Der Rechner braucht JavaScript.</p></noscript>\n</div>\n</div>\n"
    )
