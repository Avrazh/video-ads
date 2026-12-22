#!/usr/bin/env python3
"""Gör en manus-PDF av en annons README.md – samma upplägg som manusen i Drive `Annonser/Manus`.

    python3 tools/manus_pdf.py ads/NNN-kort-namn [--version v1] [--produkt WEAR] [--ladda-upp]

Titeln tas från README:ns första rubrik (texten efter "NNN – " och före en parentes),
produkten från raden "**Produkt:** Reset Wear" (eller --produkt).
Filnamn: ÅÅÅÅ-MM-DD_RESET-PRODUKT_Titel-med-bindestreck_v1.pdf, sparas i annonsmappen.
--ladda-upp lägger PDF:en i Drive-mappen Annonser/Manus med tools/drive_upload.py.
Kräver pandoc och Playwright för Node (finns i molnmiljön).
"""
import argparse
import datetime
import html
import os
import re
import subprocess
import sys
import tempfile

MANUS_MAPP = '1KLsJOrbuFCzF6Mc2t7yniCQjVbkbNSYZ'  # Drive: Annonser/Manus
PRODUKTER = ['WEAR', 'MOVE', 'HOME', 'NIGHT']
MANADER = ['JAN', 'FEB', 'MAR', 'APR', 'MAJ', 'JUN', 'JUL', 'AUG', 'SEP', 'OKT', 'NOV', 'DEC']

CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
* { box-sizing: border-box; }
body { font-family: 'Inter', 'DejaVu Sans', sans-serif; font-size: 10pt; line-height: 1.45; color: #23262a; margin: 0; }
.topp { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1px solid #d6d8d4; padding-bottom: 8px; margin-bottom: 18px; }
.topp .logga { font-size: 20pt; font-weight: 800; letter-spacing: 0.5px; }
.topp .meta { font-size: 8.5pt; color: #6b6f6a; letter-spacing: 0.6px; }
.etikett { font-size: 8pt; font-weight: 700; color: #4f6350; letter-spacing: 0.6px; text-transform: uppercase; margin: 0 0 4px; }
h1 { font-size: 24pt; line-height: 1.15; margin: 0 0 12px; font-weight: 800; }
h2 { font-size: 8.5pt; font-weight: 700; color: #4f6350; letter-spacing: 0.6px; text-transform: uppercase; margin: 18px 0 6px; break-after: avoid; }
h3 { font-size: 10pt; margin: 12px 0 4px; break-after: avoid; }
p { margin: 0 0 7px; }
ul, ol { margin: 0 0 7px; padding-left: 18px; }
li { margin-bottom: 2px; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; background: #f1f2ee; padding: 0 3px; border-radius: 3px; }
pre { background: #f1f2ee; border-radius: 6px; padding: 10px 12px; white-space: pre-wrap; font-family: 'Inter', sans-serif; font-size: 11.5pt; line-height: 1.5; margin: 0 0 8px; break-inside: avoid; }
pre code { background: none; padding: 0; font-family: inherit; font-size: inherit; }
blockquote { margin: 0 0 8px; padding: 8px 12px; background: #f1f2ee; border-radius: 6px; font-size: 11.5pt; }
table { width: 100%; border-collapse: collapse; margin: 0 0 10px; font-size: 9pt; }
thead { display: table-header-group; }
th { background: #4f6350; color: #fff; text-align: left; font-weight: 700; padding: 6px 8px; }
td { padding: 6px 8px; vertical-align: top; border-bottom: 1px solid #e3e5e0; }
tr { break-inside: avoid; }
tbody tr:nth-child(even) td { background: #f6f7f4; }
hr { border: none; border-top: 1px solid #d6d8d4; margin: 14px 0; }
"""

NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [in_, ut, fot] = process.argv.slice(1);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + in_);
  await p.pdf({ path: ut, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#6b6f6a;padding:0 16mm;display:flex;justify-content:space-between"><span>' + fot + '</span><span><span class="pageNumber"></span>/<span class="totalPages"></span></span></div>',
    margin: { top: '18mm', bottom: '20mm', left: '16mm', right: '16mm' } });
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def main():
    a = argparse.ArgumentParser(description='Gör en manus-PDF av ads/NNN-…/README.md')
    a.add_argument('annons')
    a.add_argument('--version', default='v1')
    a.add_argument('--produkt')
    a.add_argument('--datum', default=datetime.date.today().isoformat())
    a.add_argument('--ladda-upp', action='store_true')
    arg = a.parse_args()

    mapp = arg.annons.rstrip('/')
    readme = os.path.join(mapp, 'README.md')
    text = open(readme, encoding='utf-8').read()

    m = re.search(r'^#\s+(.+)$', text, re.M)
    if not m:
        sys.exit('README saknar rubrik (# …)')
    rubrik = m.group(1).strip()
    titel = re.sub(r'^\d+\s*[–-]\s*', '', rubrik)
    titel = re.sub(r'\s*\(.*\)\s*$', '', titel).strip()
    text = text.replace(m.group(0), '', 1)  # rubriken sätts i sidhuvudet nedan

    produkt = (arg.produkt or '').upper()
    if not produkt:
        pm = re.search(r'\*\*Produkt:\*\*\s*([^·\n]+)', text)
        kand = (pm.group(1) if pm else rubrik).upper()
        produkt = next((p for p in PRODUKTER if p in kand), 'RESET')
    typ = 'VIRAL' if re.search(r'\bviral\b', text, re.I) else 'VARUMÄRKE'

    d = datetime.date.fromisoformat(arg.datum)
    datum_txt = f'{d.day} {MANADER[d.month - 1]} {d.year}'
    nr = os.path.basename(mapp).split('-')[0]
    filtitel = re.sub(r'[^\wåäöÅÄÖ]+', '-', titel).strip('-')
    filnamn = f'{arg.datum}_RESET-{produkt}_{filtitel}_{arg.version}.pdf'
    ut = os.path.join(mapp, filnamn)

    kropp = subprocess.run(['pandoc', '-f', 'gfm+hard_line_breaks', '-t', 'html5'], input=text, capture_output=True,
                           text=True, check=True).stdout
    sida = f"""<!doctype html><html lang="sv"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="topp"><span class="logga">RESET</span>
<span class="meta">{produkt} / MANUS {arg.version.upper()} / ANNONS {html.escape(nr)} / {datum_txt}</span></div>
<p class="etikett">{typ} · {produkt}</p>
<h1>{html.escape(titel)}</h1>
{kropp}
</body></html>"""

    with tempfile.TemporaryDirectory() as tmp:
        sidfil = os.path.join(tmp, 'manus.html')
        open(sidfil, 'w', encoding='utf-8').write(sida)
        fot = 'UTKAST FÖR GODKÄNNANDE · Manus från Claude (repo video-ads)'
        subprocess.run(['node', '-e', NODE, sidfil, os.path.abspath(ut), fot], check=True)
    print(ut)

    if arg.ladda_upp:
        verktyg = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'drive_upload.py')
        subprocess.run([sys.executable, verktyg, MANUS_MAPP, ut], check=True)


if __name__ == '__main__':
    main()
