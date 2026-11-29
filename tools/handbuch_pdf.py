#!/usr/bin/env python3
"""
Erzeugt aus README.md und docs/*.md ein druckbares Handbuch: handbuch.pdf (A4).

Benötigt: Python-Pakete `markdown` und `pypdf`, Node.js mit Playwright/Chromium.
Formeln: Ist KaTeX vorhanden (Umgebungsvariable KATEX_DIR = Ordner mit katex.min.js,
katex.min.css, contrib/auto-render.min.js), werden $$…$$-Formeln gesetzt,
sonst bleiben sie als LaTeX-Text stehen.

Aufruf:  KATEX_DIR=/pfad/zu/node_modules/katex/dist python3 tools/handbuch_pdf.py
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import markdown
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
AUSGABE = ROOT / "handbuch.pdf"

# Reihenfolge der Kapitel: (Datei, Anker)
KAPITEL = [
    ("README.md", "uebersicht"),
    ("docs/sicherheit.md", "sicherheit"),
    ("docs/stueckliste.md", "stueckliste"),
    ("docs/druck.md", "druck"),
    ("docs/schaltplan.md", "schaltplan"),
    ("docs/montage.md", "montage"),
    ("docs/berechnung.md", "berechnung"),
]
ANKER = {Path(f).name: a for f, a in KAPITEL}
KAPITEL_NR = {a: i for i, (_, a) in enumerate(KAPITEL, start=1)}

CSS = """
@page { size: A4; margin: 18mm 17mm 20mm 17mm; }
:root { --akzent: #b8321f; --linie: #d9d4cc; --hell: #f6f3ee; --text: #1d1d1b; }
* { box-sizing: border-box; }
html { font-family: 'Inter', 'DejaVu Sans', sans-serif; font-size: 10pt; color: var(--text);
       line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; }
h1 { font-size: 20pt; line-height: 1.15; margin: 0 0 4mm; padding-bottom: 2.5mm;
     border-bottom: 2.5px solid var(--akzent); font-weight: 700; letter-spacing: -0.01em; }
h1 .nr { color: var(--akzent); margin-right: 3mm; }
h2 { font-size: 13pt; margin: 6mm 0 2mm; font-weight: 650; break-after: avoid; }
h3 { font-size: 11pt; margin: 4mm 0 1.5mm; break-after: avoid; }
p, li { orphans: 3; widows: 3; }
ul, ol { padding-left: 6mm; margin: 1.5mm 0 3mm; }
li { margin: 0.6mm 0; }
a { color: inherit; text-decoration: none; border-bottom: 0.5px dotted #888; }
code { font-family: 'JetBrains Mono', 'DejaVu Sans Mono', monospace; font-size: 8.6pt;
       background: var(--hell); padding: 0.2mm 1mm; border-radius: 1mm; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.2pt; line-height: 1.25;
      background: var(--hell); border: 0.5px solid var(--linie); border-radius: 1.5mm;
      padding: 3mm 4mm; break-inside: avoid; white-space: pre; overflow: hidden; }
pre code { background: none; padding: 0; font-size: inherit; font-family: inherit; }
table { border-collapse: collapse; width: 100%; margin: 2mm 0 4mm; font-size: 9pt; break-inside: auto; }
tr { break-inside: avoid; }
th { text-align: left; background: #ece6dc; font-weight: 650; }
th, td { border: 0.5px solid var(--linie); padding: 1.3mm 2mm; vertical-align: top; }
tbody tr:nth-child(even) td { background: #faf8f4; }
img { display: block; max-width: 100%; max-height: 95mm; margin: 3mm auto; break-inside: avoid; }
.math { margin: 3mm 0; text-align: center; break-inside: avoid; }
.kapitel { break-before: page; }
hr { border: 0; border-top: 0.5px solid var(--linie); margin: 5mm 0 2mm; }
/* Deckblatt */
.deckblatt { height: 255mm; display: flex; flex-direction: column; }
.deckblatt .ueber { color: var(--akzent); font-weight: 600; letter-spacing: 0.12em;
                    text-transform: uppercase; font-size: 9pt; margin-top: 12mm; }
.deckblatt .titel { font-size: 32pt; font-weight: 750; line-height: 1.05; margin: 3mm 0 4mm;
                    letter-spacing: -0.02em; }
.deckblatt .unter { font-size: 12pt; color: #555; max-width: 150mm; }
.deckblatt img { max-height: 120mm; margin: 12mm auto 8mm; }
.deckblatt .fuss { margin-top: auto; font-size: 8.5pt; color: #666; border-top: 0.5px solid var(--linie);
                   padding-top: 3mm; }
/* Inhaltsverzeichnis */
.inhalt { break-before: page; }
.inhalt ol { list-style: none; padding: 0; margin: 6mm 0; }
.inhalt li { display: flex; align-items: baseline; font-size: 11.5pt; margin: 3mm 0; }
.inhalt li .nr { color: var(--akzent); font-weight: 700; width: 9mm; }
.inhalt li .pkt { flex: 1; border-bottom: 1px dotted #999; margin: 0 2mm; transform: translateY(-1mm); }
.inhalt li .unter { font-size: 9pt; color: #666; display: block; }
.notizen { margin-top: 10mm; }
.notizen .zeile { border-bottom: 0.5px solid var(--linie); height: 8mm; }
"""


def md_zu_html(text: str, basis: Path) -> str:
    # Formeln schützen, bevor Markdown sie verändert
    formeln = []

    def schuetzen(m):
        formeln.append(m.group(1).strip())
        return f"\n\nFORMEL{len(formeln) - 1}ENDE\n\n"

    text = re.sub(r"\$\$(.+?)\$\$", schuetzen, text, flags=re.S)
    # Python-Markdown verlangt 4 Leerzeichen für verschachtelte Listen
    text = re.sub(r"^ {2,3}(?=(?:[-*]|\d+\.) )", "    ", text, flags=re.M)
    h = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    for i, f in enumerate(formeln):
        h = h.replace(f"<p>FORMEL{i}ENDE</p>", f'<div class="math">\\[{html.escape(f)}\\]</div>')

    # Bildpfade absolut machen
    def bild(m):
        pfad = (basis / m.group(1)).resolve()
        return f'src="{pfad.as_uri()}"'

    h = re.sub(r'src="([^":]+)"', bild, h)

    # Verweise auf andere Dokumente -> interne Sprungmarken
    def link(m):
        ziel = m.group(1).split("#")[0]
        name = Path(ziel).name
        if name in ANKER:
            return f'href="#{ANKER[name]}"'
        return m.group(0)

    h = re.sub(r'href="([^"]+\.md[^"]*)"', link, h)

    # Linktext "docs/xyz.md" -> "Kapitel N"
    def linktext(m):
        name = Path(m.group(2)).name
        if name in ANKER:
            return f'{m.group(1)}Kapitel {KAPITEL_NR[ANKER[name]]}</a>'
        return m.group(0)

    h = re.sub(r'(<a href="#[^"]+">)(?:<code>)?([^<]+\.md)(?:</code>)?</a>', linktext, h)

    # Indizes wie F_H, µ_R, h_S tiefstellen (nicht in Code)
    stuecke = re.split(r"(<code>.*?</code>|<pre>.*?</pre>|<div class=\"math\">.*?</div>|<[^>]+>)", h, flags=re.S)
    for i, st in enumerate(stuecke):
        if st and not st.startswith("<"):
            stuecke[i] = re.sub(r"(?<![\w/])([A-Za-zµ])_([A-Za-zäöü]+)\b", r"\1<sub>\2</sub>", st)
    return "".join(stuecke)


def kapitel_html():
    teile, titel = [], []
    for nr, (datei, anker) in enumerate(KAPITEL, start=1):
        pfad = ROOT / datei
        text = pfad.read_text(encoding="utf-8")
        if datei == "README.md":
            # erste Überschrift + Titelbild gehören aufs Deckblatt
            text = re.sub(r"^# .*\n", "", text, count=1)
            text = re.sub(r"^!\[Baugruppe\]\(.*\)\n", "", text, count=1, flags=re.M)
            text = "# Übersicht\n" + text
        m = re.search(r"^# (.+)$", text, flags=re.M)
        name = m.group(1).strip()
        text = text.replace(m.group(0), "", 1)
        titel.append((nr, name, anker))
        inhalt = md_zu_html(text, pfad.parent)
        teile.append(f'<section class="kapitel" id="{anker}"><h1><span class="nr">{nr}</span>'
                     f'{html.escape(name)}</h1>{inhalt}</section>')
    return teile, titel


def seite_bauen(teile, titel, seiten, katex):
    titelbild = (ROOT / "bilder" / "baugruppe.png").as_uri()
    eintraege = "".join(
        f'<li><span class="nr">{nr}</span><a href="#{a}">{html.escape(n)}</a>'
        f'<span class="pkt"></span><span>{seiten.get(a, "")}</span></li>'
        for nr, n, a in titel)
    kopf = ""
    if katex:
        k = Path(katex)
        kopf = (f'<link rel="stylesheet" href="{(k / "katex.min.css").as_uri()}">'
                f'<script src="{(k / "katex.min.js").as_uri()}"></script>'
                f'<script src="{(k / "contrib" / "auto-render.min.js").as_uri()}"></script>')
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<title>Brio-E-Lok – Handbuch</title>{kopf}<style>{CSS}</style></head><body>
<section class="deckblatt">
  <div class="ueber">Bauanleitung &amp; Dokumentation</div>
  <div class="titel">Brio-kompatible E-Lok<br>„Kraftpaket“</div>
  <div class="unter">Akku-Lok mit Allradantrieb (2 × N20), 18650-Akku mit USB-C,
     3D-gedrucktem Gehäuse und stufenloser Geschwindigkeit bis ca. 0,8 m/s.</div>
  <img src="{titelbild}" alt="">
  <div class="fuss">Stand: {date.today().strftime('%d.%m.%Y')} · Alle Maße in mm ·
     BRIO ist eine Marke der BRIO AB; dieses private Bastelprojekt steht in keiner Verbindung zu BRIO.</div>
</section>
<section class="inhalt"><h1>Inhalt</h1><ol>{eintraege}</ol>
  <div class="notizen"><h2>Meine Messwerte &amp; Notizen</h2>
  <table><tr><th style="width:55%">Größe</th><th>Wert (gemessen)</th></tr>
  <tr><td>Rillenabstand Mitte–Mitte (Soll 20)</td><td></td></tr>
  <tr><td>Rillenbreite (Soll 6) / Rillentiefe (Soll 3)</td><td></td></tr>
  <tr><td>Kupplungshöhe Magnetmitte an Brio-Wagen (Soll 14)</td><td></td></tr>
  <tr><td>Ausgangsspannung MT3608 (Soll 6,0 V)</td><td></td></tr>
  <tr><td>Zeit für 1,44 m (Soll 2,9 s ≙ 0,5 m/s)</td><td></td></tr>
  </table>
  {''.join('<div class="zeile"></div>' for _ in range(6))}</div>
</section>
{''.join(teile)}
<script>
  window.addEventListener('load', () => {{
    if (window.renderMathInElement) renderMathInElement(document.body,
        {{delimiters: [{{left: '\\\\[', right: '\\\\]', display: true}}], throwOnError: false}});
    document.body.dataset.fertig = '1';
  }});
</script></body></html>"""


NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + src);
  await p.waitForSelector('body[data-fertig="1"]', { state: 'attached', timeout: 30000 });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font:7.5pt Inter,sans-serif;color:#777;padding:0 17mm;' +
      'display:flex;justify-content:space-between"><span>Brio-E-Lok „Kraftpaket“ – Handbuch</span>' +
      '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' });
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def drucken(html_text, ziel):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "handbuch.html"
        src.write_text(html_text, encoding="utf-8")
        js = Path(tmp) / "drucken.js"
        js.write_text(NODE, encoding="utf-8")
        env = dict(os.environ)
        subprocess.run(["node", str(js), str(src), str(ziel)], check=True, env=env)


def seitenzahlen(pdf, titel):
    seiten = {}
    texte = [(s.extract_text() or "") for s in PdfReader(str(pdf)).pages]
    for nr, name, anker in titel:
        for i, t in enumerate(texte[2:], start=3):          # Deckblatt + Inhalt überspringen
            if f"{nr}{name}" in t.replace(" ", "").replace("\n", "") or \
               f"{nr}{name}".replace(" ", "") in t.replace(" ", "").replace("\n", ""):
                seiten[anker] = i
                break
    return seiten


def main():
    katex = os.environ.get("KATEX_DIR")
    if katex and not (Path(katex) / "katex.min.js").exists():
        print(f"KATEX_DIR ungültig: {katex}", file=sys.stderr)
        katex = None
    teile, titel = kapitel_html()
    drucken(seite_bauen(teile, titel, {}, katex), AUSGABE)        # Durchgang 1: Seitenzahlen finden
    seiten = seitenzahlen(AUSGABE, titel)
    drucken(seite_bauen(teile, titel, seiten, katex), AUSGABE)    # Durchgang 2: mit Inhaltsverzeichnis
    print(f"{AUSGABE.relative_to(ROOT)}: {len(PdfReader(str(AUSGABE)).pages)} Seiten,"
          f" Kapitelseiten {json.dumps(seiten)}")


if __name__ == "__main__":
    main()
