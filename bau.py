"""Baut die Seite "Akkudoktor EOS" aus den Dateien in inhalt/.

Aufruf (aus diesem Ordner):

    pip install markdown-it-py==4.3.0 mdit-py-plugins==0.7.0
    python bau.py

Ergebnis:
    site/               eine HTML-Datei je Seite, seite.css, seite.js, rechner.js, bilder/  (für den Server)
    vorschau/index.html alles in einer Datei mit Hash-Navigation            (für die Vorschau)

Am Ende läuft eine Link-Prüfung. Bei einem Befund endet das Skript mit Code 1.
"""

from __future__ import annotations

import argparse
import base64
import datetime
import hashlib
import html
import json
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.tasklists import tasklists_plugin

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER / "vorlage"))
from bausteine import rechner, schrittbild, symbol, tagesbild  # noqa: E402

QUELLE_STANDARD = HIER  # Ordner mit inhalt/
SEITENNAME = "Akkudoktor EOS"

FORUM = "https://akkudoktor.net/c/akkudoktor-eos/131"
FORUM_HILFE = "https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85"
FORUM_ENTWICKLUNG = "https://akkudoktor.net/c/akkudoktor-eos/weiterentwicklung/132"
GITHUB = "https://github.com/Akkudoktor-EOS/EOS"
FEHLER_MELDEN = GITHUB + "/issues/new/choose"
ENTWICKLER_DOKU = "https://akkudoktor-eos.readthedocs.io/en/latest/"
UNTERSTUETZEN = "https://tools.akkudoktor.net/eos/#fund"
BEARBEITEN = "https://github.com/Akkudoktor-EOS/website/edit/main/inhalt/"
IMPRESSUM = "https://akkudoktor.net/pub/impressum"

# Kurzname (= Dateiname ohne .html), Datei in inhalt/, Beschreibung für Suchmaschinen
SEITEN = [
    (
        "start",
        "start.html",
        "EOS plant, wann dein Akku lädt, wann dein E-Auto lädt und wann deine Geräte laufen. "
        "100 % cloudfrei, kein Abo, keine Registrierung. Open Source, alle Funktionen für jeden kostenlos.",
    ),
    (
        "lohnt-sich",
        "lohnt-sich.md",
        "Rechner: Was bringt EOS bei dir im Jahr? Mit dynamischem Stromtarif oder Hoch- und Niedertarif, § 14a Modul 3 und Direktvermarktung.",
    ),
    (
        "rechner-vorbereiten",
        "rechner-vorbereiten.md",
        "Home Assistant auf einem Raspberry Pi einrichten, als Grundlage für EOS.",
    ),
    (
        "eos-installieren",
        "eos-installieren.md",
        "Schritt 1 von 3: EOS als App in Home Assistant installieren, mit einem Bild zu jedem Klick.",
    ),
    (
        "energiezentrale-einrichten",
        "energiezentrale-einrichten.md",
        "Schritt 2 von 3: Die EOS Energiezentrale in Home Assistant einrichten und den ersten Plan sehen.",
    ),
    (
        "steuerung-einschalten",
        "steuerung-einschalten.md",
        "Schritt 3 von 3: Haushaltsgerät, E-Auto und Akku nacheinander nach dem Plan laufen lassen.",
    ),
    (
        "geraete",
        "geraete.md",
        "Welche Wechselrichter, Akkus, Wallboxen und Haushaltsgeräte EOS steuern kann und was erprobt ist.",
    ),
    (
        "wechselrichter-einbinden",
        "wechselrichter-einbinden.md",
        "Wechselrichter und Speicher in Home Assistant einbinden: Fronius, Huawei, Sungrow, Victron und andere.",
    ),
    (
        "deye-einbinden",
        "deye-einbinden.md",
        "Einen Deye-Hybrid-Wechselrichter mit SolarAssistant oder Solarman in Home Assistant einbinden.",
    ),
    (
        "sma-einbinden",
        "sma-einbinden.md",
        "SMA-Wechselrichter und -Speicher mit EOS: welche Geräte gehen, Modbus einschalten, Akku steuern.",
    ),
    (
        "solaredge-einbinden",
        "solaredge-einbinden.md",
        "SolarEdge mit EOS: Modbus TCP einschalten, in Home Assistant einbinden, in der Energiezentrale anlegen.",
    ),
    (
        "sungrow-einbinden",
        "sungrow-einbinden.md",
        "Sungrow-Hybridwechselrichter mit EOS: welche Geräte gehen, Modbus TCP, Akku steuern.",
    ),
    (
        "wallbox-einbinden",
        "wallbox-einbinden.md",
        "Wallbox mit EOS steuern: go-e, NRGkick, openWB, WARP Charger, Shelly EV Charger und andere über Home Assistant.",
    ),
    (
        "openwb-einbinden",
        "openwb-einbinden.md",
        "openWB über Home Assistant mit EOS steuern: der nötige Schalter Schritt für Schritt.",
    ),
    (
        "warp-einbinden",
        "warp-einbinden.md",
        "WARP Charger von Tinkerforge über Home Assistant und MQTT mit EOS steuern, Schritt für Schritt.",
    ),
    (
        "shelly-einbinden",
        "shelly-einbinden.md",
        "Shelly EV Charger über Home Assistant mit EOS steuern: der nötige Helfer Schritt für Schritt.",
    ),
    (
        "ladeziegel-einbinden",
        "ladeziegel-einbinden.md",
        "Ladeziegel an einer schaltbaren Steckdose mit EOS steuern: welcher Schalter taugt und wie du ihn anlegst.",
    ),
    (
        "balkonkraftwerk-einbinden",
        "balkonkraftwerk-einbinden.md",
        "Balkonkraftwerk mit Speicher in Home Assistant einbinden: Marstek, Zendure, Anker und andere.",
    ),
    (
        "haushaltsgeraete-einbinden",
        "haushaltsgeraete-einbinden.md",
        "Spülmaschine, Waschmaschine und Trockner mit EOS starten: Steckdose, Taste oder Home Connect.",
    ),
    (
        "von-hand",
        "von-hand.md",
        "EOS ohne Energiezentrale einrichten und steuern, mit Node-RED oder eigener Automation.",
    ),
    (
        "eos-selbst-einrichten",
        "eos-selbst-einrichten.md",
        "Alle Werte deiner Anlage von Hand im Dashboard von EOS eintragen.",
    ),
    (
        "preise-eintragen",
        "preise-eintragen.md",
        "Strompreis, Netzentgelte und Steuern in EOS eintragen, damit die Kosten im Plan stimmen.",
    ),
    ("akku-nodered", "akku-nodered.md", "Den Akku mit Node-RED nach dem Plan von EOS steuern."),
    (
        "akku-homeassistant",
        "akku-homeassistant.md",
        "Den Akku mit einer eigenen Automation in Home Assistant nach dem Plan von EOS steuern.",
    ),
    ("akku-deye", "akku-deye.md", "Den Akku am Deye mit einer eigenen Automation in Home Assistant steuern."),
    ("akku-marstek", "akku-marstek.md", "Den Marstek Venus mit einer eigenen Automation in Home Assistant steuern."),
    (
        "haeufige-fragen",
        "haeufige-fragen.md",
        "Kurze Antworten zu EOS: Probleme lösen, einrichten, Geräte, Tarif und Kosten.",
    ),
    (
        "was-brauche-ich",
        "requirements.md",
        "Kurz-Check, ob EOS zu deiner Anlage passt: Rechner, Stromtarif, Messwerte und Risiko.",
    ),
    ("begriffe", "terms.md", "Die wichtigsten Wörter aus den Anleitungen, kurz erklärt."),
]
DATEIEN = {kurz: name for kurz, name, _ in SEITEN}

# Alte Adressen, auf die noch Links aus Forum und GitHub zeigen: Datei -> Seite und Marke
UMLEITUNGEN = {"anleitungen.html": ("start", "einrichten")}

# Hauptmenü im Kopf: Bereich, Name, Ziel (Seite und Marke, oder eine Adresse)
MENUE = [
    ("start", "Start", ("start", None)),
    ("lohnt-sich", "Lohnt es sich?", ("lohnt-sich", None)),
    ("einrichten", "Einrichten", ("start", "einrichten")),
    ("geraete", "Geräte", ("geraete", None)),
    ("hilfe", "Hilfe", ("haeufige-fragen", None)),
    ("", "Forum", FORUM),
]

# Die drei Schritte. Titel und Reihenfolge gelten überall.
SCHRITTE = ["eos-installieren", "energiezentrale-einrichten", "steuerung-einschalten"]
VORBEREITUNG = "rechner-vorbereiten"

# Leiste unter dem Kopf: Bereich -> Seiten mit kurzem Namen. Der Bereich "einrichten" zeigt SCHRITTE.
LEISTEN = {
    "lohnt-sich": [
        ("lohnt-sich", "Lohnt es sich?"),
        ("was-brauche-ich", "Passt EOS zu mir?"),
    ],
    "geraete": [
        ("geraete", "Alle Geräte"),
        ("wechselrichter-einbinden", "Wechselrichter und Speicher"),
        ("wallbox-einbinden", "Wallbox"),
        ("balkonkraftwerk-einbinden", "Balkonkraftwerk"),
        ("haushaltsgeraete-einbinden", "Haushaltsgeräte"),
    ],
    "hilfe": [
        ("haeufige-fragen", "Häufige Fragen"),
        ("begriffe", "Begriffe"),
    ],
    "von-hand": [
        ("von-hand", "Von Hand: Übersicht"),
        ("eos-selbst-einrichten", "Werte eintragen"),
        ("preise-eintragen", "Preise eintragen"),
        ("akku-nodered", "Node-RED"),
        ("akku-homeassistant", "Eigene Automation"),
    ],
}

# Seiten zu einem einzelnen Gerät: Seite -> (Seite darüber, kurzer Name). Sie stehen nicht in der Leiste, damit
# die nicht mit jeder Marke wächst. Dort ist die Seite darüber markiert, und über dem Titel steht der Weg zurück.
UNTERSEITEN = {
    "deye-einbinden": ("wechselrichter-einbinden", "Deye"),
    "sma-einbinden": ("wechselrichter-einbinden", "SMA"),
    "solaredge-einbinden": ("wechselrichter-einbinden", "SolarEdge"),
    "sungrow-einbinden": ("wechselrichter-einbinden", "Sungrow"),
    "openwb-einbinden": ("wallbox-einbinden", "openWB"),
    "warp-einbinden": ("wallbox-einbinden", "WARP Charger"),
    "shelly-einbinden": ("wallbox-einbinden", "Shelly EV Charger"),
    "ladeziegel-einbinden": ("wallbox-einbinden", "Ladeziegel"),
    "akku-deye": ("akku-homeassistant", "Deye"),
    "akku-marstek": ("akku-homeassistant", "Marstek Venus"),
}

# Zeile über dem Titel, wo sie mehr sagt als die Leiste
OBERZEILE = {
    "rechner-vorbereiten": "Vorbereitung, nur falls nötig",
    "wechselrichter-einbinden": "Vorbereitung für Schritt 2",
    "wallbox-einbinden": "Vorbereitung für Schritt 2 und 3",
    "balkonkraftwerk-einbinden": "Vorbereitung für Schritt 2",
    "haushaltsgeraete-einbinden": "Vorbereitung für Schritt 3",
    "von-hand": "Für Fortgeschrittene",
    "eos-selbst-einrichten": "Von Hand, für Fortgeschrittene",
    "preise-eintragen": "Von Hand, für Fortgeschrittene",
    "akku-nodered": "Von Hand, für Fortgeschrittene",
    "akku-homeassistant": "Von Hand, für Fortgeschrittene",
}

# Seiten zum Gegenlesen: Sie sind online, aber nirgends verlinkt, und Suchmaschinen sollen sie nicht aufnehmen.
ENTWUERFE = {"sungrow-einbinden"}

# Karte "Weiter" am Seitenende: Seite -> Ziele mit einem Satz dazu. Mehr als eine Karte heißt: wählen.
WEITER = {
    "lohnt-sich": [("was-brauche-ich", "Drei Fragen, dann weißt du, ob es bei dir geht")],
    "rechner-vorbereiten": [("eos-installieren", "Etwa 15 Minuten, mit einem Bild zu jedem Klick")],
    "eos-installieren": [("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")],
    "energiezentrale-einrichten": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "wechselrichter-einbinden": [("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")],
    "deye-einbinden": [("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")],
    "sma-einbinden": [("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")],
    "solaredge-einbinden": [("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")],
    "sungrow-einbinden": [("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")],
    "wallbox-einbinden": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "openwb-einbinden": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "warp-einbinden": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "shelly-einbinden": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "ladeziegel-einbinden": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "haushaltsgeraete-einbinden": [("steuerung-einschalten", "Schau vorher ein, zwei Tage zu, ob der Plan passt")],
    "balkonkraftwerk-einbinden": [
        ("energiezentrale-einrichten", "30 bis 60 Minuten, danach siehst du deinen ersten Plan")
    ],
    "was-brauche-ich": [("eos-installieren", "Etwa 15 Minuten, geschaltet wird dabei nichts")],
    "eos-selbst-einrichten": [("preise-eintragen", "Nur mit dynamischem Tarif, etwa 15 Minuten")],
    "preise-eintragen": [
        ("akku-nodered", "Wenn du deine Anlage gern selbst verdrahtest"),
        ("akku-homeassistant", "Wenn du lieber YAML schreibst"),
    ],
}

# Fuß der Seite: Spalten mit allen Seiten und den Adressen draußen
FUSS = [
    (
        "Einrichten",
        [
            ("lohnt-sich", "Lohnt es sich?"),
            ("was-brauche-ich", "Passt EOS zu mir?"),
            ("rechner-vorbereiten", "Rechner vorbereiten"),
            ("eos-installieren", "1. EOS installieren"),
            ("energiezentrale-einrichten", "2. Energiezentrale einrichten"),
            ("steuerung-einschalten", "3. Steuerung einschalten"),
            ("von-hand", "EOS von Hand einrichten"),
        ],
    ),
    (
        "Geräte",
        [
            ("geraete", "Alle Geräte"),
            ("wechselrichter-einbinden", "Wechselrichter und Speicher"),
            ("wallbox-einbinden", "Wallbox"),
            ("balkonkraftwerk-einbinden", "Balkonkraftwerk"),
            ("haushaltsgeraete-einbinden", "Haushaltsgeräte"),
        ],
    ),
    (
        "Hilfe",
        [
            ("haeufige-fragen", "Häufige Fragen"),
            ("begriffe", "Begriffe"),
            (FORUM_HILFE, "Im Forum fragen"),
            (FEHLER_MELDEN, "Fehler melden"),
        ],
    ),
    (
        "Mitmachen",
        [
            (GITHUB, "Quelltext auf GitHub"),
            (ENTWICKLER_DOKU, "Entwickler-Doku"),
            (FORUM_ENTWICKLUNG, "Mitentwickeln"),
            (UNTERSTUETZEN, "EOS unterstützen"),
        ],
    ),
]

# Marken und Dateien der Entwickler-Doku, auf die die Seiten verweisen: Name -> Adresse
FREMDE_MARKEN = {
    "smalldevices-page": ENTWICKLER_DOKU + "akkudoktoreos/smalldevices.html",
    "adapter-nodered-page": ENTWICKLER_DOKU + "akkudoktoreos/adapter/adapternodered.html",
    "measurement-page": ENTWICKLER_DOKU + "akkudoktoreos/measurement.html",
    "server-api-page": ENTWICKLER_DOKU + "akkudoktoreos/serverapi.html",
}

# Absätze, die mit diesen fetten Worten beginnen, werden zu Kästen: Muster, Klasse, Symbol
KAESTEN = [
    (r"(?:Noch nicht[^<]*(?:getestet|geprüft|durchgespielt):|Noch in Arbeit:|Einfacher geht es[^<]*:)", "hinweis", "info"),
    (r"So sieht es richtig aus:", "richtig", "haken"),
    (r"(?:Was kann schiefgehen\?|Nicht den Knopf ganz oben:|Fällt der Rechner aus,|Achtung:)", "achtung", "achtung"),
]
# Zeilen im Steckbrief: Wort -> Symbol
STECKBRIEF = {
    "Am Ende": "ziel", "Dauer": "uhr", "Du brauchst": "liste", "Vorher anlegen": "konto",
    "Lohnt sich": "preis", "Eintragen": "werkzeug",
}

MARKE_RE = re.compile(r"^\(([A-Za-z0-9_-]+)\)=[ \t]*$", re.M)
PLATZHALTER_RE = re.compile(r"\{\{([a-z-]+)(?::([^}\s]+))?\}\}")


def rechnerdaten() -> dict:
    """Börsenpreise, Sonne, Verbrauch und Netzentgelte für den Potenzial-Rechner."""
    return json.loads((HIER / "vorlage" / "rechner-daten.json").read_text(encoding="utf-8"))


def rechnerskript() -> str:
    """Der Rechner mit seinen Daten als ein Skript."""
    daten = json.dumps(rechnerdaten(), ensure_ascii=False, separators=(",", ":"))
    return f"window.EOS_RECHNER_DATEN = {daten};\n" + (HIER / "vorlage" / "rechner.js").read_text(encoding="utf-8")


def datei(kurz: str) -> str:
    return "index.html" if kurz == "start" else f"{kurz}.html"


def bereich(kurz: str) -> str:
    """Bereich, zu dem eine Seite gehört. Er bestimmt die Leiste unter dem Kopf."""
    if kurz == "start":
        return "start"
    kurz = UNTERSEITEN.get(kurz, (kurz,))[0]
    for name, seiten in LEISTEN.items():
        if kurz in dict(seiten):
            return name
    return "einrichten"


def menuepunkt(kurz: str) -> str:
    """Punkt im Hauptmenü, der auf einer Seite markiert ist."""
    return "einrichten" if bereich(kurz) == "von-hand" else bereich(kurz)


def zusammenhalten(seite: str) -> str:
    """„E-Auto“, „Node-RED“ und „go-e“ brechen nicht am Strich um: Dahinter steht ein unsichtbarer Verbinder, außer in Code."""
    return re.sub(
        r"<(pre|code|script|style)\b.*?</\1(?=>)|>[^<]+",
        lambda m: m.group() if m.group(1) else re.sub(r"\b(E-(?=Auto)|Node-(?=RED)|go-(?=e\b))", "\\1\u2060", m.group()),
        seite,
        flags=re.S,
    )


def als_marke(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).lower()
    for alt, neu in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        text = text.replace(alt, neu)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


class Bau:
    def __init__(self, quelle: Path, eine_datei: bool):
        self.inhalt_dir = quelle / "inhalt"
        self.eine_datei = eine_datei
        self.fehler: list[str] = []
        self.bilder: dict[str, Path] = {}  # Zielname -> Quelle
        self.pfad_zu_kurz = {(self.inhalt_dir / p).resolve(): k for k, p in DATEIEN.items()}
        self.texte = {k: self._lies(self.inhalt_dir / p) for k, p in DATEIEN.items()}
        # Marken der Seiten: Name -> (Kurzname, Anker oder None)
        self.titel: dict[str, str] = {}
        self.marken: dict[str, tuple[str, str | None]] = {}
        for kurz, text in self.texte.items():
            ueberschrift = re.search(r"^# (.+)$", text, re.M)
            if not ueberschrift:  # die Startseite ist HTML
                self.titel[kurz] = SEITENNAME
                self.marken.update({m: (kurz, m) for m in re.findall(r'\sid="([^"]+)"', text)})
                continue
            self.titel[kurz] = ueberschrift.group(1)
            for m in MARKE_RE.finditer(text):
                self.marken[m.group(1)] = (kurz, None if m.start() < ueberschrift.start() else m.group(1))
        self.md = self._markdown()

    # ---------- Quelle lesen ----------

    @staticmethod
    def _lies(pfad: Path) -> str:
        text = pfad.read_text(encoding="utf-8").replace("\r\n", "\n")
        text = re.sub(r"^%.*\n", "", text, flags=re.M)  # Kommentarzeilen am Dateianfang
        return re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)  # HTML-Kommentare

    # ---------- Adressen ----------

    def adresse(self, kurz: str, anker: str | None = None, von: str | None = None) -> str:
        if self.eine_datei:
            return f"#{anker or kurz}"
        if anker and kurz == von:
            return f"#{anker}"
        return datei(kurz) + (f"#{anker}" if anker else "")

    def _link(self, href: str, env: dict) -> str:
        if re.match(r"^(https?:|mailto:)", href):
            return href
        if href.startswith("#"):
            name = href[1:]
            if name in self.marken:
                return self.adresse(*self.marken[name], von=env["kurz"])
            if name in FREMDE_MARKEN:
                return FREMDE_MARKEN[name]
            self.fehler.append(f"{env['kurz']}: Marke #{name} nicht gefunden")
            return href
        pfad, _, anker = href.partition("#")
        ziel = (env["ordner"] / pfad).resolve()
        if ziel in self.pfad_zu_kurz:
            return self.adresse(self.pfad_zu_kurz[ziel], anker or None, von=env["kurz"])
        self.fehler.append(f"{env['kurz']}: Link {href} nicht auflösbar")
        return href

    def _bild(self, src: str, env: dict) -> str:
        quelle = (env["ordner"] / src).resolve()
        if re.match(r"^(https?:)?//", src) or not quelle.is_file():
            self.fehler.append(f"{env['kurz']}: Bild {src} fehlt")
            return ""
        self.bilder[quelle.name] = quelle
        return self.bild_adresse(quelle)

    def bild_adresse(self, quelle: Path) -> str:
        if not self.eine_datei:
            return f"bilder/{quelle.name}"
        art = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg"}
        daten = base64.b64encode(quelle.read_bytes()).decode()
        return f"data:image/{art.get(quelle.suffix.lower(), 'png')};base64,{daten}"

    def fuellen(self, text: str, env: dict) -> str:
        """Platzhalter ersetzen: {{seite:name#marke}}, {{bild:datei}}, {{icon:name}}, {{tagesbild}}, ..."""

        def ersatz(m: re.Match) -> str:
            art, wert = m.groups()
            if art == "seite":
                ziel, _, anker = wert.partition("#")
                if ziel not in DATEIEN:
                    self.fehler.append(f"{env['kurz']}: Seite {ziel} gibt es nicht")
                return self.adresse(ziel, anker or None, von=env["kurz"])
            if art == "bild":
                return self._bild("bilder/" + wert, env)
            if art == "icon":
                return symbol(wert)
            if art == "bild-schritt":
                return schrittbild(wert)
            if art == "tagesbild":
                return tagesbild()
            if art == "rechner":
                daten = rechnerdaten()
                return rechner([b["name"] for b in [daten["typisch"], *daten["betreiber"]]])
            return m.group(0)

        return PLATZHALTER_RE.sub(ersatz, text)

    # ---------- Markdown ----------

    def _markdown(self) -> MarkdownIt:
        md = MarkdownIt("commonmark", {"html": True}).enable("table")
        md.use(tasklists_plugin, enabled=True, label=True)

        def links(state):
            for block in state.tokens:
                for tok in block.children or []:
                    if tok.type == "link_open":
                        tok.attrSet("href", self._link(tok.attrGet("href") or "", state.env))
                    elif tok.type == "image":
                        if tok.attrGet("title") == "schmal":
                            tok.attrs.pop("title")
                            tok.attrSet("class", "schmal")
                        src = tok.attrGet("src") or ""
                        tok.attrSet("src", self._bild(src, state.env))
                        tok.attrSet("loading", "lazy")
                        if tok.attrGet("src"):
                            masse = bildmasse((state.env["ordner"] / src).resolve())
                            if masse:
                                tok.attrSet("width", str(masse[0]))
                                tok.attrSet("height", str(masse[1]))
                            else:
                                self.fehler.append(f"{state.env['kurz']}: Bild {src} bitte als PNG oder JPEG speichern")

        md.core.ruler.push("eos_links", links)

        def fence(renderer, tokens, idx, options, env):
            tok = tokens[idx]
            if tok.info.strip() == "mermaid":
                return diagramm(tok.content)
            return (
                '<div class="code"><button type="button" class="kopieren">Kopieren</button>'
                f"<pre><code>{html.escape(tok.content)}</code></pre></div>\n"
            )

        md.add_render_rule("fence", fence)
        md.add_render_rule("table_open", lambda *a: '<div class="tabelle"><table>\n')
        md.add_render_rule("table_close", lambda *a: "</table></div>\n")
        return md

    def inhalt(self, kurz: str) -> str:
        quelle = self.inhalt_dir / DATEIEN[kurz]
        env = {"kurz": kurz, "ordner": quelle.parent}
        text = self.fuellen(self.texte[kurz], env)
        if quelle.suffix == ".html":
            return text
        out = self.md.render(MARKE_RE.sub(lambda m: f"\n@@MARKE:{m.group(1)}@@\n", text), env)
        # Marken an die folgende Überschrift oder den folgenden Kasten hängen (die vor dem Titel entfällt)
        out = re.sub(r"<p>@@MARKE:[^@]+@@</p>\s*(<h1)", r"\1", out)
        out = re.sub(r"<p>@@MARKE:([^@]+)@@</p>\s*<(h[2-6]|details)", r'<\2 id="\1"', out)
        out = re.sub(r"<p>@@MARKE:([^@]+)@@</p>", r'<span id="\1"></span>', out)
        # wiederkehrende Absätze auszeichnen
        out = re.sub(r"(</h1>\s*)<p>", r'\1<p class="vorspann">', out, count=1)
        for muster, klasse, bild in KAESTEN:
            out = re.sub(rf"<p>(<strong>{muster}</strong>)", rf'<p class="kasten-{klasse}">{symbol(bild)}\1', out)
        for wort, bild in STECKBRIEF.items():
            out = out.replace(f"<li><strong>{wort}</strong>", f"<li><strong>{symbol(bild)}{wort}</strong>")
        # Folgt auf "So sieht es richtig aus" ein Bild, stehen beide in einem Kasten nebeneinander
        out = re.sub(
            r'<p class="kasten-richtig">((?:(?!</p>).)*)</p>\s*<p>(<img[^>]*>)</p>',
            r'<div class="erfolg"><p>\1</p>\2</div>',
            out,
            flags=re.S,
        )
        # lange Feldnamen dürfen nach _ . und / umbrechen, nicht mitten im Wort
        out = re.sub(
            r"(?<!<pre>)<code>([^<]{15,})</code>",
            lambda m: "<code>" + re.sub(r"(?<=\w)([_./])(?=[a-z])", r"\1<wbr>", m.group(1)) + "</code>",
            out,
        )
        out = re.sub(r"<table>.*?</table>", lambda m: self._tabelle(m.group()), out, flags=re.S)
        if kurz == "haeufige-fragen":
            out = self._fragen(out)
        if kurz == "begriffe":
            out = self._begriffe(out)
        return out

    @staticmethod
    def _tabelle(tabelle: str) -> str:
        """Jede Zelle kennt den Namen ihrer Spalte: Am Handy stehen die Zellen untereinander."""
        spalten = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r"<th[^>]*>(.*?)</th>", tabelle, flags=re.S)]

        def zeile(m: re.Match) -> str:
            namen = iter(spalten)
            return re.sub(r"<td", lambda _: f'<td data-spalte="{next(namen)}"', m.group())

        return re.sub(r"<tr>\s*<td.*?</tr>", zeile, tabelle, flags=re.S)

    @staticmethod
    def _fragen(out: str) -> str:
        """Jede Frage (### mit Marke) wird ein Kasten zum Aufklappen."""
        return re.sub(
            r'<h3 id="([^"]+)">(.*?)</h3>\n(.*?)(?=<h[23]|\Z)',
            r'<details class="mehr" id="\1"><summary>\2</summary>\n\3</details>\n',
            out,
            flags=re.S,
        )

    @staticmethod
    def _begriffe(out: str) -> str:
        """Aus der Liste "**Wort**: Erklärung" wird eine Wortliste."""
        out = re.sub(r"<li><strong>(.*?)</strong>: (.*?)</li>", r"<div><dt>\1</dt><dd>\2</dd></div>", out, flags=re.S)
        return out.replace("<ul>", '<dl class="wortliste">').replace("</ul>", "</dl>")

    # ---------- Rahmen ----------

    def _ziel(self, ziel, von: str | None = None) -> tuple[str, bool]:
        """Adresse und ob sie nach draußen führt."""
        if isinstance(ziel, tuple):
            return self.adresse(*ziel, von=von), False
        if ziel.startswith("https://"):
            return ziel, True
        return self.adresse(ziel, von=von), False

    def menue(self, seite: str | None) -> str:
        teile = ['<nav class="menue" aria-label="Hauptmenü"><ul>']
        for name, text, ziel in MENUE:
            href, extern = self._ziel(ziel, von=seite)
            hier = ' aria-current="page"' if seite and name == menuepunkt(seite) else ""
            klasse = ' class="extern"' if extern else f' data-menue="{name}"'
            teile.append(f'<li><a href="{href}"{klasse}{hier}>{text}</a></li>')
        teile.append("</ul></nav>")
        return "\n".join(teile)

    def fussmenue(self, seite: str | None) -> str:
        teile = ['<nav class="fussmenue" aria-label="Alle Seiten">']
        for ueberschrift, punkte in FUSS:
            teile.append(f"<div><strong>{ueberschrift}</strong><ul>")
            for ziel, text in punkte:
                href, extern = self._ziel(ziel, von=seite)
                teile.append(f'<li><a href="{href}"{" class=extern" if extern else ""}>{text}</a></li>')
            teile.append("</ul></div>")
        teile.append("</nav>")
        return "\n".join(teile)

    def leiste(self, kurz: str) -> str:
        """Leiste unter dem Kopf: im Bereich "einrichten" die drei Schritte, sonst die Seiten des Bereichs."""
        name = bereich(kurz)
        if name != "einrichten":
            oben = UNTERSEITEN.get(kurz, (None,))[0]
            punkte = "".join(
                f'<li><a href="{self.adresse(k)}"{" aria-current=page" if k == kurz else " aria-current=true" if k == oben else ""}>{text}</a></li>'
                for k, text in LEISTEN[name]
            )
            return f'<nav class="leiste" aria-label="Seiten in diesem Bereich"><ul class="breite reiter">{punkte}</ul></nav>'
        stelle = SCHRITTE.index(kurz) if kurz in SCHRITTE else -1
        teile = []
        if stelle < 0:
            teile.append(
                f'<li class="aktuell vorab"><a href="{self.adresse(kurz)}" aria-current="step">'
                '<span class="punkt" aria-hidden="true">0</span><span class="name">Vorbereitung</span></a></li>'
            )
        for n, ziel in enumerate(SCHRITTE):
            stand = "erledigt" if n < stelle else "aktuell" if n == stelle else "offen"
            hier = ' aria-current="step"' if n == stelle else ""
            punkt = symbol("haken") if n < stelle else str(n + 1)
            teile.append(
                f'<li class="{stand}"><a href="{self.adresse(ziel)}"{hier}>'
                f'<span class="punkt" aria-hidden="true">{punkt}</span><span class="name">{self.titel[ziel]}</span></a></li>'
            )
        return f'<nav class="leiste" aria-label="Schritte"><ol class="breite stufen">{"".join(teile)}</ol></nav>'

    def oberzeile(self, kurz: str) -> str:
        if kurz in SCHRITTE:
            return f"Schritt {SCHRITTE.index(kurz) + 1} von {len(SCHRITTE)}"
        if kurz in UNTERSEITEN:
            oben, name = UNTERSEITEN[kurz]
            return f'<a href="{self.adresse(oben)}">{dict(LEISTEN[bereich(kurz)])[oben]}</a> › {name}'
        return OBERZEILE.get(kurz, "")

    def weiter(self, kurz: str) -> str:
        ziele = WEITER.get(kurz)
        if not ziele:
            return ""
        karten = []
        for ziel, satz in ziele:
            schritt = f"Schritt {SCHRITTE.index(ziel) + 1}: " if ziel in SCHRITTE else ""
            karten.append(
                f'<a class="weiter" href="{self.adresse(ziel)}"><span><small>Weiter mit</small>'
                f"<strong>{schritt}{self.titel[ziel]}</strong><span>{satz}</span></span>{symbol('pfeil')}</a>"
            )
        return f'<nav class="weiter-karten" aria-label="Weiter">{"".join(karten)}</nav>\n'

    def hilfe(self, kurz: str) -> str:
        return (
            '<aside class="hilfe-unten" aria-label="Hilfe">'
            f"{symbol('sprechen')}<p><strong>Hakt es?</strong> Noch nicht jeder Weg ist an echten Anlagen erprobt. "
            "Sag uns, wo es klemmt.</p><ul>"
            f'<li><a href="{FORUM_HILFE}">Im Forum fragen</a></li>'
            f'<li><a href="{FEHLER_MELDEN}">Fehler in EOS melden</a></li>'
            f'<li><a href="{BEARBEITEN}{DATEIEN[kurz]}">Diese Seite auf GitHub verbessern</a></li></ul></aside>\n'
        )

    def _sprungziele(self, out: str, kurz: str) -> tuple[str, list[tuple[str, str]]]:
        """Jeder Abschnitt (h2) bekommt eine Marke. Abschnitte in aufklappbaren Kästen zählen nicht mit."""
        ziele: list[tuple[str, str]] = []
        tiefe = 0

        def ersatz(m: re.Match) -> str:
            nonlocal tiefe
            if m.group(0).startswith("<details"):
                tiefe += 1
            elif m.group(0) == "</details>":
                tiefe -= 1
            elif not tiefe:
                attribute, text = m.group(1), m.group(2)
                marke = re.search(r'id="([^"]+)"', attribute)
                name = marke.group(1) if marke else als_marke(text)
                if not marke:
                    if self.eine_datei:
                        name = f"{kurz}--{name}"
                    attribute += f' id="{name}"'
                ziele.append((name, text))
                return f"<h2{attribute}>{text}</h2>"
            return m.group(0)

        return re.sub(r"<details[^>]*>|</details>|<h2([^>]*)>(.*?)</h2>", ersatz, out), ziele

    def abschnitt(self, kurz: str) -> str:
        anfang = f'<section class="seite" id="{kurz if self.eine_datei else "seite"}" data-menue="{menuepunkt(kurz)}" data-seite="{kurz}">\n'
        out = self.inhalt(kurz)
        if kurz == "start":
            return f"{anfang}{out}</section>\n"
        out, ziele = self._sprungziele(out, kurz)
        ober = self.oberzeile(kurz)
        if ober:
            out = out.replace("<h1", f'<p class="oberzeile">{ober}</p>\n<h1', 1)
        punkte = "".join(f'<li><a href="#{marke}">{text}</a></li>' for marke, text in ziele)
        rand, klasse = "", "text"
        if 'class="handlungen galerie"' in out or 'class="weit"' in out:
            klasse += " breit"
            # nur unter dem Steckbrief am Seitenanfang, nicht unter einem mitten im Text
            if len(ziele) > 1 and 'class="steckbrief"' in out.split("<h2", 1)[0]:
                sprung = f'<nav class="sprungleiste" aria-label="Auf dieser Seite"><strong>Auf dieser Seite</strong><ul>{punkte}</ul></nav>'
                out = re.sub(r'(<div class="steckbrief">.*?</div>)', lambda m: m.group(1) + sprung, out, count=1, flags=re.S)
        elif len(ziele) > 2:
            rand = f'<nav class="rand" aria-label="Auf dieser Seite"><strong>Auf dieser Seite</strong><ul>{punkte}</ul></nav>\n'
        return (
            f"{anfang}{self.leiste(kurz)}\n"
            f'<div class="breite{" raster" if rand else ""}">\n'
            f'<div class="spalte">\n<article class="{klasse}">\n{out}</article>\n{self.weiter(kurz)}{self.hilfe(kurz)}</div>\n'
            f"{rand}</div>\n</section>\n"
        )

    def rahmen(self, titel: str, beschreibung: str, seiten: str, kopf: str, fuss: str, seite: str | None = None) -> str:
        env = {"kurz": seite, "ordner": self.inhalt_dir}
        vorlage = self.fuellen((HIER / "vorlage" / "seite.html").read_text(encoding="utf-8"), env)
        werte = {
            "titel": html.escape(titel),
            "beschreibung": html.escape(beschreibung),
            "kopf": kopf,
            "fuss": fuss,
            "modus": "eine" if self.eine_datei else "viele",
            "sprungziel": "#start" if self.eine_datei else "#inhalt",
            "start": self.adresse("start"),
            "menue": self.menue(seite),
            "fussmenue": self.fussmenue(seite),
            "impressum": IMPRESSUM,
            "logo-dunkel": self.bild_adresse(self.inhalt_dir / "bilder" / "logo_dark.png"),
            "stand": datetime.date.today().strftime("%d.%m.%Y"),
            "seiten": seiten,
        }
        for name, wert in werte.items():
            vorlage = vorlage.replace("{{" + name + "}}", wert)
        return zusammenhalten(vorlage)


# ---------- Diagramme (Mermaid "flowchart LR" als HTML) ----------

KNOTEN = r'(\w+)(?:\["([^"]*)"\])?'
KANTE_RE = re.compile(
    rf'^\s*{KNOTEN}\s*(?:-->|--\s*"([^"]*)"\s*-->|-\.\s*"([^"]*)"\s*\.->|-\.->)\s*{KNOTEN}\s*$'
)


def diagramm(quelle: str) -> str:
    namen: dict[str, str] = {}
    stufe: dict[str, int] = {}
    hin: dict[int, list[str]] = {}  # zwischen Stufe i und i+1
    rueck: dict[int, list[str]] = {}
    fern: list[str] = []
    for zeile in quelle.splitlines()[1:]:
        m = KANTE_RE.match(zeile)
        if not m:
            if zeile.strip():
                raise ValueError(f"Diagrammzeile nicht verstanden: {zeile}")
            continue
        a, a_text, t1, t2, b, b_text = m.groups()
        text = t1 or t2 or ""
        for k, t in ((a, a_text), (b, b_text)):
            if t or k not in namen:
                namen[k] = t or namen.get(k, k)
        if not stufe:
            stufe[a] = 0
        if a not in stufe:
            stufe[a] = stufe.get(b, 1) - 1
        if b not in stufe:
            stufe[b] = stufe[a] + 1
        if stufe[b] > stufe[a]:
            hin.setdefault(stufe[a], []).append(text)
        elif stufe[a] - stufe[b] == 1:
            rueck.setdefault(stufe[b], []).append(text)
        else:
            kurz = lambda k: namen[k].split("<br/>")[0]  # noqa: E731
            fern.append(text)
    tiefe = max(stufe.values()) + 1
    out = [f'<div class="ablauf{" quer" if tiefe <= 4 else ""}">', '<div class="kette">']
    for i in range(tiefe):
        out.append('<div class="stufe">')
        for k, s in stufe.items():
            if s == i:
                kopf, _, rest = namen[k].partition("<br/>")
                unten = f"<span>{html.escape(rest)}</span>" if rest else ""
                out.append(f'<div class="kasten"><strong>{html.escape(kopf)}</strong>{unten}</div>')
        out.append("</div>")
        if i < tiefe - 1:
            art = "beide" if rueck.get(i) else "hin"
            texte = "".join(
                f'<span class="{richtung}">{html.escape(t)}</span>'
                for richtung, liste in (("hin", hin.get(i, [])), ("rueck", rueck.get(i, [])))
                for t in liste
                if t
            )
            out.append(f'<div class="pfeil {art}" aria-hidden="true">{texte}</div>')
    out.append("</div>")
    for f in fern:
        out.append(f'<p class="schleife">Danach beginnt es von vorn{", " + html.escape(f) if f else ""}.</p>')
    out.append("</div>\n")
    return "\n".join(out)


# ---------- Bauen ----------

# Symbol im Browser-Tab und auf dem Startbildschirm, dasselbe wie auf akkudoktor.net
SYMBOLE = (
    '<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">\n'
    '<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">\n'
)


def umleitung(ziel: str) -> str:
    return (
        '<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{SEITENNAME}</title>\n"
        f'<meta name="robots" content="noindex">\n<meta http-equiv="refresh" content="0; url={ziel}">\n</head>\n'
        f'<body><p>Diese Seite ist umgezogen: <a href="{ziel}">EOS einrichten</a></p></body>\n</html>\n'
    )


def mit_kennung(name: str, inhalt: str) -> str:
    """Dateiname mit Kennung aus dem Inhalt, damit der Browser nach einer Änderung nicht die alte Datei nimmt."""
    return f"{name}?{hashlib.sha256(inhalt.encode('utf-8')).hexdigest()[:8]}"


def baue(quelle: Path) -> list[str]:
    vorlage = HIER / "vorlage"
    css = (vorlage / "seite.css").read_text(encoding="utf-8")
    js = (vorlage / "seite.js").read_text(encoding="utf-8")
    rechner_js = rechnerskript()
    befunde: list[str] = []

    # 1. eine Datei je Seite
    viele = Bau(quelle, eine_datei=False)
    site = HIER / "site"
    if site.exists():
        shutil.rmtree(site)
    (site / "bilder").mkdir(parents=True)
    for kurz, _, beschreibung in SEITEN:
        titel = f"{SEITENNAME}: Strom nutzen, wenn er günstig ist" if kurz == "start" else f"{viele.titel[kurz]} | {SEITENNAME}"
        text = viele.abschnitt(kurz)
        skripte = f'<script src="{mit_kennung("seite.js", js)}" defer></script>'
        if "data-rechner" in text:
            skripte += f'\n<script src="{mit_kennung("rechner.js", rechner_js)}" defer></script>'
        stil = f'{SYMBOLE}<link rel="stylesheet" href="{mit_kennung("seite.css", css)}">'
        if kurz in ENTWUERFE:
            stil = '<meta name="robots" content="noindex">\n' + stil
        seite = viele.rahmen(titel, beschreibung, text, stil, skripte, seite=kurz)
        (site / datei(kurz)).write_text(seite, encoding="utf-8", newline="\n")
    for name, (kurz, anker) in UMLEITUNGEN.items():
        (site / name).write_text(umleitung(viele.adresse(kurz, anker)), encoding="utf-8", newline="\n")
    (site / "seite.css").write_text(css, encoding="utf-8", newline="\n")
    (site / "seite.js").write_text(js, encoding="utf-8", newline="\n")
    (site / "rechner.js").write_text(rechner_js, encoding="utf-8", newline="\n")
    for name in ("favicon.png", "apple-touch-icon.png"):
        shutil.copyfile(vorlage / name, site / name)
    viele.bilder["logo_dark.png"] = viele.inhalt_dir / "bilder" / "logo_dark.png"
    for name, pfad in viele.bilder.items():
        shutil.copyfile(pfad, site / "bilder" / name)
    befunde += viele.fehler

    # 2. alles in einer Datei
    eine = Bau(quelle, eine_datei=True)
    kopf = (
        '<meta name="claude:search" content="Akkudoktor EOS auf Deutsch: Startseite mit Beispieltag, Einrichtung in '
        "drei Schritten, Rechner für die Ersparnis, Geräteliste, Häufige Fragen, Begriffe und der Weg von Hand. "
        'Dunkler Kopf wie akkudoktor.net, Leseseite hell und dunkel.">\n'
        f"<style>\n{css}</style>"
    )
    seiten = "".join(eine.abschnitt(kurz) for kurz, _, _ in SEITEN)
    vorschau = HIER / "vorschau"
    vorschau.mkdir(exist_ok=True)
    (vorschau / "index.html").write_text(
        eine.rahmen(f"{SEITENNAME} (Vorschau)", SEITEN[0][2], seiten, kopf, f"<script>\n{js}</script>\n<script>\n{rechner_js}</script>"),
        encoding="utf-8",
        newline="\n",
    )
    befunde += eine.fehler
    return befunde + pruefe(site) + pruefe(vorschau)


# ---------- Prüfen ----------


def bildmasse(quelle: Path) -> tuple[int, int] | None:
    """Breite und Höhe eines PNG- oder JPEG-Bildes, sonst None.

    Damit hält die Seite den Platz frei, bevor das Bild geladen ist. Sonst verrutschen Sprünge zu einer Marke.
    """
    daten = quelle.read_bytes()
    if daten.startswith(b"\x89PNG"):
        return int.from_bytes(daten[16:20], "big"), int.from_bytes(daten[20:24], "big")
    stelle = 2  # JPEG: von Abschnitt zu Abschnitt, bis der mit den Maßen kommt
    while daten.startswith(b"\xff\xd8") and stelle + 9 < len(daten):
        if daten[stelle + 1] in (0xC0, 0xC1, 0xC2):
            hoehe, breite = daten[stelle + 5 : stelle + 7], daten[stelle + 7 : stelle + 9]
            return int.from_bytes(breite, "big"), int.from_bytes(hoehe, "big")
        stelle += 2 + int.from_bytes(daten[stelle + 2 : stelle + 4], "big")
    return None


class Schachtelung(HTMLParser):
    """Findet Tags, die nicht in der richtigen Reihenfolge schließen."""

    OHNE_ENDE = {"br", "hr", "img", "input", "link", "meta", "source", "wbr"}

    def __init__(self, text: str):
        super().__init__()
        self.offen: list[str] = []
        self.fehler: list[str] = []
        self.feed(text)
        self.close()
        self.fehler += [f"<{t}> bleibt offen" for t in self.offen]

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag not in self.OHNE_ENDE:
            self.offen.append(tag)

    def handle_startendtag(self, tag: str, attrs) -> None:
        pass

    def handle_endtag(self, tag: str) -> None:
        if self.offen and self.offen[-1] == tag:
            self.offen.pop()
        else:
            self.fehler.append(f"</{tag}> in Zeile {self.getpos()[0]} passt nicht")


def pruefe(ordner: Path) -> list[str]:
    """Jeder interne Link trifft eine Datei und eine Marke; nichts wird von außen geladen."""
    befunde: list[str] = []
    seiten = {p.name: p.read_text(encoding="utf-8") for p in ordner.glob("*.html")}
    marken = {}
    for name, text in seiten.items():
        ids = re.findall(r'\sid="([^"]+)"', text)
        marken[name] = set(ids)
        befunde += [f"{ordner.name}/{name}: Marke {i} doppelt" for i in set(ids) if ids.count(i) > 1]
    extern = 0
    for name, text in seiten.items():
        ort = f"{ordner.name}/{name}"
        if "@@" in text or PLATZHALTER_RE.search(text):
            befunde.append(f"{ort}: Platzhalter übrig")
        befunde += [f"{ort}: {f}" for f in Schachtelung(text).fehler[:3]]
        for src in re.findall(r'<(?:img|script|link|iframe|source)\b[^>]*?\s(?:src|href)="([^"]+)"', text):
            if src.startswith("data:"):
                continue
            if re.match(r"^(https?:)?//", src):
                befunde.append(f"{ort}: lädt von außen: {src}")
            elif not (ordner / src.partition("?")[0]).is_file():
                befunde.append(f"{ort}: Datei {src} fehlt")
        for href in re.findall(r'<a\b[^>]*?\shref="([^"]+)"', text):
            href = html.unescape(href)
            if re.match(r"^(https?:|mailto:)", href):
                extern += 1
                continue
            ziel, _, anker = href.partition("#")
            ziel = ziel or name
            if ziel not in seiten:
                befunde.append(f"{ort}: Link auf {href}, Seite fehlt")
            elif anker and anker not in marken[ziel]:
                befunde.append(f"{ort}: Link auf {href}, Marke fehlt")
        if re.search(r"url\(\s*['\"]?(https?:)?//|@import", text):
            befunde.append(f"{ort}: CSS lädt von außen")
    css = ordner / "seite.css"
    if css.is_file() and re.search(r"url\(|@import", css.read_text(encoding="utf-8")):
        befunde.append(f"{ordner.name}/seite.css: lädt Dateien nach")
    intern = sum(len(re.findall(r"<a\b", t)) for t in seiten.values()) - extern
    print(f"{ordner.name}: {len(seiten)} Seite(n), {intern} interne und {extern} externe Links geprüft")
    return befunde


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--quelle", type=Path, default=QUELLE_STANDARD, help="Ordner mit inhalt/ und vorlage/")
    quelle = parser.parse_args().quelle.resolve()
    befunde = baue(quelle)
    for b in befunde:
        print("BEFUND:", b)
    print("Link-Prüfung:", f"{len(befunde)} Befund(e)" if befunde else "ohne Befund")
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main())
