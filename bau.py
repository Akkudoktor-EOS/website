"""Baut die Seite "Akkudoktor EOS" aus den Markdown-Dateien in inhalt/.

Aufruf (aus diesem Ordner):

    pip install markdown-it-py==4.3.0 mdit-py-plugins==0.7.0
    python bau.py

Ergebnis:
    site/               eine HTML-Datei je Seite, seite.css, seite.js, bilder/  (für den Server)
    vorschau/index.html alles in einer Datei mit Hash-Navigation            (für die Vorschau)

Am Ende läuft eine Link-Prüfung. Bei einem Befund endet das Skript mit Code 1.
"""

from __future__ import annotations

import argparse
import base64
import datetime
import html
import re
import shutil
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.tasklists import tasklists_plugin

HIER = Path(__file__).resolve().parent
QUELLE_STANDARD = HIER  # Ordner mit inhalt/
ENTWICKLER_DOKU = "https://akkudoktor-eos.readthedocs.io/en/latest/"
SEITENNAME = "Akkudoktor EOS"
IMPRESSUM = "https://akkudoktor.net/pub/impressum"

# Marken und Dateien der Entwickler-Doku, auf die die Seiten verweisen: Name -> Adresse
FREMDE_MARKEN = {
    "smalldevices-page": ENTWICKLER_DOKU + "akkudoktoreos/smalldevices.html",
    "adapter-nodered-page": ENTWICKLER_DOKU + "akkudoktoreos/adapter/adapternodered.html",
    "measurement-page": ENTWICKLER_DOKU + "akkudoktoreos/measurement.html",
    "server-api-page": ENTWICKLER_DOKU + "akkudoktoreos/serverapi.html",
}
FREMDE_DATEIEN = {"resource.md": ENTWICKLER_DOKU + "akkudoktoreos/resource.html"}

# Kurzname (= Dateiname ohne .html), Markdown-Datei in inhalt/
SEITEN = [
    ("start", "start.md"),
    ("anleitungen", "anleitungen.md"),
    ("rechner-vorbereiten", "rechner-vorbereiten.md"),
    ("eos-installieren", "eos-installieren.md"),
    ("preise-eintragen", "preise-eintragen.md"),
    ("wechselrichter-einbinden", "wechselrichter-einbinden.md"),
    ("deye-einbinden", "deye-einbinden.md"),
    ("balkonkraftwerk-einbinden", "balkonkraftwerk-einbinden.md"),
    ("akku-homeassistant", "akku-homeassistant.md"),
    ("akku-nodered", "akku-nodered.md"),
    ("haeufige-fragen", "haeufige-fragen.md"),
    ("was-brauche-ich", "requirements.md"),
    ("begriffe", "terms.md"),
]

# Hauptmenü im Kopf: Kurzname oder Adresse, Name. Adressen mit https:// sind externe Punkte.
# Jede Seite gehört zu genau einem internen Punkt (siehe menuepunkt).
MENUE = [
    ("start", "Start"),
    ("anleitungen", "Anleitungen"),
    ("haeufige-fragen", "Häufige Fragen"),
    ("https://tools.akkudoktor.net/eos/#fund", "Unterstützen"),
    ("https://akkudoktor.net/c/akkudoktor-eos/131", "Forum"),
    ("https://github.com/Akkudoktor-EOS/EOS", "GitHub"),
]

# Fortschritt auf den Schrittseiten: Marke, Titel, Seiten der Gruppe (Kurzname, Name des
# Reiters), Frage vor den Reitern. Marken "Schritt N" bekommen einen Kreis mit Nummer,
# "Vorbereitung" einen kleinen Punkt.
SCHRITTE = [
    ("Vorbereitung", "Rechner vorbereiten", [("rechner-vorbereiten", "")], None),
    ("Schritt 1", "EOS installieren", [("eos-installieren", "")], None),
    ("Schritt 2", "Preise eintragen", [("preise-eintragen", "")], None),
    (
        "Vorbereitung",
        "Wechselrichter einbinden",
        [
            ("wechselrichter-einbinden", "Alle Geräte"),
            ("deye-einbinden", "Deye"),
            ("balkonkraftwerk-einbinden", "Balkonkraftwerk mit Speicher"),
        ],
        "Dein Gerät:",
    ),
    (
        "Schritt 3",
        "Akku steuern",
        [("akku-homeassistant", "mit Home Assistant"), ("akku-nodered", "mit Node-RED")],
        "Womit steuerst du?",
    ),
]
FORUM = "https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85"
BEARBEITEN = "https://github.com/Akkudoktor-EOS/website/edit/main/inhalt/"

# zurück / weiter am Seitenende
BLAETTERN = {
    "start": (None, None),
    "anleitungen": (None, "rechner-vorbereiten"),
    "rechner-vorbereiten": ("anleitungen", "eos-installieren"),
    "eos-installieren": ("rechner-vorbereiten", "preise-eintragen"),
    "preise-eintragen": ("eos-installieren", "wechselrichter-einbinden"),
    "wechselrichter-einbinden": ("preise-eintragen", "akku-homeassistant"),
    "deye-einbinden": ("wechselrichter-einbinden", "akku-homeassistant"),
    "balkonkraftwerk-einbinden": ("wechselrichter-einbinden", "akku-homeassistant"),
    "akku-homeassistant": ("wechselrichter-einbinden", None),
    "akku-nodered": ("preise-eintragen", None),
    "haeufige-fragen": ("anleitungen", "eos-installieren"),
    "was-brauche-ich": ("anleitungen", "eos-installieren"),
    "begriffe": ("anleitungen", None),
}

# Aufruf zur Rückmeldung, auf jeder Seite unter der Navigation
AUFRUF = (
    '<p class="achtung aufruf"><strong>Noch nicht geprüft, Hilfe gesucht:</strong> Diese Anleitungen sind neu und noch an keiner\n'
    '  echten Anlage durchgespielt. Wir brauchen dringend deine Rückmeldung: Probier sie aus und schreib im\n'
    '  <a href="https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85">Forum</a>,\n'
    '  was geklappt hat und wo es hakt.</p>'
)

# Hilfe-Links unter jeder Seite
HILFE_UNTEN = (
    '<aside class="hilfe-unten" aria-label="Hilfe">\n'
    "<p><strong>Hat etwas nicht geklappt?</strong></p>\n"
    "<p>"
    '<a href="https://akkudoktor.net/c/akkudoktor-eos/fragen-und-hilfe/85">Im Forum fragen</a>'
    '<a href="https://github.com/Akkudoktor-EOS/EOS/issues/new/choose">Fehler in EOS melden</a>'
    '<a href="@@BEARBEITEN@@">Diese Seite auf GitHub verbessern</a>'
    "</p>\n</aside>"
)

MARKE_RE = re.compile(r"^\(([A-Za-z0-9_-]+)\)=[ \t]*$", re.M)
ORT_RE = re.compile(r"^\*\*Einstieg, ([^*]+)\*\*", re.M)


def datei(kurz: str) -> str:
    return "index.html" if kurz == "start" else f"{kurz}.html"


class Bau:
    def __init__(self, quelle: Path, eine_datei: bool):
        self.quelle = quelle
        self.inhalt_dir = quelle / "inhalt"
        self.eine_datei = eine_datei
        self.fehler: list[str] = []
        self.bilder: dict[str, Path] = {}  # Zielname -> Quelle
        self.pfad_zu_kurz = {(self.inhalt_dir / p).resolve(): k for k, p in SEITEN}
        self.texte = {k: self._lies(self.inhalt_dir / p) for k, p in SEITEN}
        self.titel = {k: re.search(r"^# (.+)$", t, re.M).group(1) for k, t in self.texte.items()}
        # Ortszeile der Quelle ("**Einstieg, Schritt 1 von 3** · ..."): wird zum Brotkrumen
        self.ort = {}
        for k, t in self.texte.items():
            m = ORT_RE.search(t)
            if m:
                self.ort[k] = m.group(1)
        # Marken der Nutzer-Seiten: Name -> (Kurzname, Anker oder None)
        self.marken: dict[str, tuple[str, str | None]] = {}
        for kurz, text in self.texte.items():
            kopf = text.find("\n# ")
            for m in MARKE_RE.finditer(text):
                self.marken[m.group(1)] = (kurz, None if m.start() < kopf else m.group(1))
        self.fremd = FREMDE_MARKEN
        self.md = self._markdown()

    # ---------- Quelle lesen ----------

    @staticmethod
    def _lies(pfad: Path) -> str:
        text = pfad.read_text(encoding="utf-8").replace("\r\n", "\n")
        text = re.sub(r"^%.*\n", "", text, flags=re.M)  # MyST-Kommentarzeilen
        text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)  # HTML-Kommentare
        text = re.sub(r"^```\{toctree\}.*?^```[ \t]*\n", "", text, flags=re.S | re.M)
        return text

    # ---------- Adressen ----------

    def adresse(self, kurz: str, anker: str | None = None) -> str:
        if self.eine_datei:
            return f"#{anker or kurz}"
        return datei(kurz) + (f"#{anker}" if anker else "")

    def _link(self, href: str, env: dict) -> str:
        if re.match(r"^(https?:|mailto:)", href):
            return href
        if href.startswith("#"):
            name = href[1:]
            if name in self.marken:
                return self.adresse(*self.marken[name])
            if name in self.fremd:
                return self.fremd[name]
            self.fehler.append(f"{env['kurz']}: Marke #{name} nicht gefunden")
            return href
        pfad, _, anker = href.partition("#")
        if pfad.endswith(".md"):
            ziel = (env["ordner"] / pfad).resolve()
            if ziel in self.pfad_zu_kurz:
                return self.adresse(self.pfad_zu_kurz[ziel], anker or None)
            if pfad in FREMDE_DATEIEN:
                return FREMDE_DATEIEN[pfad] + (f"#{anker}" if anker else "")
        self.fehler.append(f"{env['kurz']}: Link {href} nicht auflösbar")
        return href

    def _bild(self, src: str, env: dict) -> str | None:
        """Lokales Bild übernehmen. Fremde Bilder gibt es nicht (None)."""
        if re.match(r"^(https?:)?//", src):
            return None
        quelle = (env["ordner"] / src.split("#")[0]).resolve()
        if not quelle.is_file():
            self.fehler.append(f"{env['kurz']}: Bild {src} fehlt")
            return None
        self.bilder[quelle.name] = quelle
        return self.bild_adresse(quelle)

    def bild_adresse(self, quelle: Path) -> str:
        if not self.eine_datei:
            return f"bilder/{quelle.name}"
        art = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".gif": "gif", ".webp": "webp"}
        daten = base64.b64encode(quelle.read_bytes()).decode()
        return f"data:image/{art[quelle.suffix.lower()]};base64,{daten}"

    # ---------- Markdown ----------

    def _markdown(self) -> MarkdownIt:
        md = MarkdownIt("commonmark", {"html": True}).enable("table")
        md.use(tasklists_plugin, enabled=True, label=True)

        def links(state):
            for block in state.tokens:
                kinder = block.children or []
                for i, tok in enumerate(kinder):
                    if tok.type == "link_open":
                        tok.attrSet("href", self._link(tok.attrGet("href") or "", state.env))
                    elif tok.type == "image":
                        neu = self._bild(tok.attrGet("src") or "", state.env)
                        if neu:
                            tok.attrSet("src", neu)
                            tok.attrSet("loading", "lazy")
                            continue
                        # fremdes Bild: nur der Text bleibt; als Link wird es ein Knopf
                        text = Token("text", "", 0)
                        text.content = tok.content
                        kinder[i] = text
                        if i and kinder[i - 1].type == "link_open":
                            kinder[i - 1].attrSet("class", "knopf")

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

    def _schrittliste(self, text: str, env: dict) -> str:
        """Erste Tabelle der Startseite als Abfolge ausgeben."""
        zeilen = re.search(r"((?:^\|.*\n)+)", text, re.M)
        if not zeilen:
            return text
        punkte = []
        for zeile in zeilen.group(1).splitlines()[2:]:
            nr, was, ende = (z.strip() for z in zeile.strip().strip("|").split("|"))
            marke = f"Schritt {nr}" if nr.isdigit() else nr
            punkte.append(
                f'<li><span class="nr">{html.escape(marke)}</span>'
                f'<span class="was">{self.md.renderInline(was, env)}</span>'
                f'<span class="ende">Am Ende: {self.md.renderInline(ende, env)}</span></li>'
            )
        liste = '<ol class="abfolge">\n' + "\n".join(punkte) + "\n</ol>\n\n"
        return text[: zeilen.start()] + liste + text[zeilen.end() :]

    def inhalt(self, kurz: str) -> str:
        quelle = self.inhalt_dir / dict(SEITEN)[kurz]
        env = {"kurz": kurz, "ordner": quelle.parent}
        text = self.texte[kurz]
        if kurz == "anleitungen":
            oben, _, unten = (HIER / "vorlage" / "anleitungen-einleitung.md").read_text(encoding="utf-8").partition(
                "\n---schritte---\n"
            )
            text = self._schrittliste(text, env)
            text = re.sub(r"^(# .+\n)", lambda m: m.group(1) + "\n" + oben + "\n", text, count=1, flags=re.M)
            text = text.replace("</ol>\n\n", "</ol>\n\n" + unten + "\n\n", 1)
        text = MARKE_RE.sub(lambda m: f"\n@@MARKE:{m.group(1)}@@\n", text)
        out = self.md.render(text, env)
        # Marken an die folgende Überschrift hängen (die Marke vor der Seitenüberschrift entfällt)
        out = re.sub(r"<p>@@MARKE:[^@]+@@</p>\s*(<h1)", r"\1", out)
        out = re.sub(r"<p>@@MARKE:([^@]+)@@</p>\s*<(h[2-6])", r'<\2 id="\1"', out)
        out = re.sub(r"<p>@@MARKE:([^@]+)@@</p>", r'<span id="\1"></span>', out)
        # wiederkehrende Absätze auszeichnen
        for muster, klasse in [
            (r"(?:Noch nicht[^<]*getestet:|Noch in Arbeit:)", "hinweis"),
            (r"So sieht es richtig aus:", "richtig"),
            (r"Was kann schiefgehen\?", "achtung"),
            (r"Am Ende", "ziel"),
            (r"Dauer:", "meta"),
        ]:
            out = re.sub(rf"<p>(<strong>{muster}</strong>)", rf'<p class="{klasse}">\1', out)
        # Die Ortszeile steht jetzt als Brotkrumen über der Seite
        out = re.sub(r"<p><strong>Einstieg, [^<]*</strong>.*?</p>\n?", "", out, count=1, flags=re.S)
        out = out.replace("<p>@@KNOEPFE@@", '<p class="knoepfe">')
        return out

    # ---------- Rahmen ----------

    @staticmethod
    def menuepunkt(kurz: str) -> str:
        """Punkt des Hauptmenüs, zu dem eine Seite gehört."""
        if kurz in ("start", "haeufige-fragen"):
            return kurz
        return "anleitungen"

    def menue(self, aktiv: str | None) -> str:
        teile = ['<nav class="menue" aria-label="Hauptmenü"><ul>']
        for k, name in MENUE:
            if k.startswith("https://"):
                teile.append(f'<li><a class="extern" href="{k}">{name}</a></li>')
                continue
            hier = ' aria-current="page"' if k == aktiv else ""
            teile.append(f'<li><a href="{self.adresse(k)}" data-menue="{k}"{hier}>{name}</a></li>')
        teile.append("</ul></nav>")
        return "\n".join(teile)

    def orientierung(self, kurz: str) -> str:
        """Brotkrumen, Fortschritt und Reiter. Nur auf den Schrittseiten."""
        gruppe = next((i for i, s in enumerate(SCHRITTE) if kurz in [k for k, _ in s[2]]), None)
        if gruppe is None:
            return ""
        marke, titel, seiten, frage = SCHRITTE[gruppe]
        ort = html.escape(self.ort.get(kurz, marke))
        krumen = [f'<a href="{self.adresse("anleitungen")}">Anleitungen</a>']
        if len(seiten) > 1:
            krumen.append(f'<a href="{self.adresse(seiten[0][0])}">{ort}: {titel}</a>')
            krumen.append(f'<span aria-current="page">{dict(seiten)[kurz]}</span>')
        else:
            krumen.append(f'<span aria-current="page">{ort}: {titel}</span>')
        trenner = ' <span class="trenner" aria-hidden="true">›</span> '
        teile = [
            '<nav class="krumen" aria-label="Du bist hier">'
            f'<span class="vor">Du bist hier:</span> {trenner.join(krumen)}</nav>',
            '<nav class="fortschritt" aria-label="Schritte"><ol>',
        ]
        for i, (m, t, s, _) in enumerate(SCHRITTE):
            art = "schritt" if m.startswith("Schritt") else "vorb"
            stand = "erledigt" if i < gruppe else "aktuell" if i == gruppe else "offen"
            nummer = m.split()[-1] if art == "schritt" else ""
            hier = ' aria-current="step"' if i == gruppe else ""
            teile.append(
                f'<li class="{art} {stand}"><a href="{self.adresse(s[0][0])}"{hier}>'
                f'<span class="punkt" aria-hidden="true">{nummer}</span>'
                f'<span class="name"><small>{m}</small>{t}</span></a></li>'
            )
        teile.append("</ol>")
        if len(seiten) > 1:
            teile.append(f'<div class="reiter"><span class="frage">{frage}</span><ul>')
            for k, name in seiten:
                hier = ' aria-current="page"' if k == kurz else ""
                teile.append(f'<li><a href="{self.adresse(k)}"{hier}>{name}</a></li>')
            teile.append("</ul></div>")
        teile.append("</nav>")
        return "\n".join(teile)

    def blaettern(self, kurz: str) -> str:
        zurueck, weiter = BLAETTERN[kurz]
        if not (zurueck or weiter):
            return ""
        teile = ['<nav class="blaettern" aria-label="Zurück und weiter">']
        if zurueck:
            teile.append(
                f'<a class="zurueck" href="{self.adresse(zurueck)}"><small>Zurück</small>{self.titel[zurueck]}</a>'
            )
        if weiter:
            teile.append(
                f'<a class="weiter" href="{self.adresse(weiter)}"><small>Weiter</small>{self.titel[weiter]}</a>'
            )
        teile.append("</nav>")
        return "\n".join(teile)

    def abschnitt(self, kurz: str) -> str:
        return (
            f'<section class="seite" id="{kurz if self.eine_datei else "seite"}" '
            f'data-menue="{self.menuepunkt(kurz)}">\n'
            f"{self.orientierung(kurz)}\n"
            f"{'' if kurz == 'start' else AUFRUF}\n"
            f'<article class="text">\n{self.inhalt(kurz)}</article>\n'
            f"{'' if kurz == 'start' else HILFE_UNTEN.replace('@@BEARBEITEN@@', BEARBEITEN + dict(SEITEN)[kurz])}\n"
            f"{self.blaettern(kurz)}\n</section>\n"
        )

    def rahmen(self, titel: str, seiten: str, kopf: str, fuss: str, aktiv: str | None = None) -> str:
        vorlage = (HIER / "vorlage" / "seite.html").read_text(encoding="utf-8")
        logo = self.inhalt_dir / "bilder"
        werte = {
            "titel": html.escape(titel),
            "kopf": kopf,
            "fuss": fuss,
            "seiten": seiten,
            "modus": "eine" if self.eine_datei else "viele",
            "start": self.adresse("start"),
            "menue": self.menue(aktiv),
            "forum": FORUM,
            "impressum": IMPRESSUM,
            "logo-dunkel": self.bild_adresse(logo / "logo_dark.png"),
            "entwickler-doku": ENTWICKLER_DOKU,
            "stand": datetime.date.today().strftime("%d.%m.%Y"),
        }
        for name, wert in werte.items():
            vorlage = vorlage.replace("{{" + name + "}}", wert)
        return vorlage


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
            fern.append(f"{kurz(a)} → {kurz(b)}" + (f": {text}" if text else ""))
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
        out.append(f'<p class="schleife">Und wieder von vorn: {html.escape(f)}</p>')
    out.append("</div>\n")
    return "\n".join(out)


# ---------- Bauen ----------


def baue(quelle: Path) -> list[str]:
    vorlage = HIER / "vorlage"
    css = (vorlage / "seite.css").read_text(encoding="utf-8")
    js = (vorlage / "seite.js").read_text(encoding="utf-8")
    befunde: list[str] = []

    # 1. eine Datei je Seite
    viele = Bau(quelle, eine_datei=False)
    site = HIER / "site"
    if site.exists():
        shutil.rmtree(site)
    (site / "bilder").mkdir(parents=True)
    for kurz, _ in SEITEN:
        titel = SEITENNAME if kurz == "start" else f"{viele.titel[kurz]} | {SEITENNAME}"
        seite = viele.rahmen(
            titel,
            viele.abschnitt(kurz),
            '<link rel="stylesheet" href="seite.css">',
            '<script src="seite.js" defer></script>',
            aktiv=Bau.menuepunkt(kurz),
        )
        (site / datei(kurz)).write_text(seite, encoding="utf-8", newline="\n")
    (site / "seite.css").write_text(css, encoding="utf-8", newline="\n")
    (site / "seite.js").write_text(js, encoding="utf-8", newline="\n")
    for name in ("logo.png", "logo_dark.png"):
        shutil.copyfile(viele.inhalt_dir / "bilder" / name, site / "bilder" / name)
    for name, pfad in viele.bilder.items():
        shutil.copyfile(pfad, site / "bilder" / name)
    befunde += viele.fehler

    # 2. alles in einer Datei
    eine = Bau(quelle, eine_datei=True)
    kopf = (
        '<meta name="claude:search" content="Akkudoktor EOS auf Deutsch: Startseite, Anleitungen in '
        "drei Schritten vom ersten Plan bis zum Akku, der dem Plan folgt. Mit Hauptmenü, Fortschritt, "
        "Checklisten, Geräte-Seiten für Deye und Balkonkraftwerk, einer Seite zu den Voraussetzungen "
        'und einer Begriffsliste. Dunkler Kopf wie akkudoktor.net, Leseseite hell und dunkel.">\n'
        f"<style>\n{css}</style>"
    )
    seiten = "".join(eine.abschnitt(k) for k, _ in SEITEN)
    vorschau = HIER / "vorschau"
    vorschau.mkdir(exist_ok=True)
    (vorschau / "index.html").write_text(
        eine.rahmen(f"{SEITENNAME} (Vorschau)", seiten, kopf, f"<script>\n{js}</script>"),
        encoding="utf-8",
        newline="\n",
    )
    befunde += eine.fehler
    return befunde + pruefe(site) + pruefe(vorschau)


# ---------- Prüfen ----------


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
        if "@@" in text or re.search(r"\{\{[a-z-]+\}\}", text):
            befunde.append(f"{ort}: Platzhalter übrig")
        for src in re.findall(r'<(?:img|script|link|iframe|source)\b[^>]*?\s(?:src|href)="([^"]+)"', text):
            if src.startswith("data:"):
                continue
            if re.match(r"^(https?:)?//", src):
                befunde.append(f"{ort}: lädt von außen: {src}")
            elif not (ordner / src).is_file():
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
