#!/usr/bin/env python3
"""Hur ofta och hur nyligen varje klipp och bild i assets/ har använts i en annons.

    python3 tools/materialanvandning.py            # allt, minst använt först
    python3 tools/materialanvandning.py kavaj      # bara filer vars namn innehåller "kavaj"
    python3 tools/materialanvandning.py --mest     # mest använt först

Räknar annonser vars byggfiler (ad.yaml, make.py och andra .py/.yaml/.txt i ads/NNN-…/vX/)
nämner filnamnet. Ingen katalog att underhålla – svaret räknas fram från repot varje gång.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPPAR = ['assets/video/footage', 'assets/images']
ANDELSER = ('.mp4', '.mov', '.jpg', '.jpeg', '.png', '.webp')


def byggtexter():
    """{annonsnummer: all text i annonsens byggfiler}"""
    ut = {}
    ads = os.path.join(REPO, 'ads')
    for annons in sorted(os.listdir(ads)):
        m = re.match(r'(\d{3})-', annons)
        if not m:
            continue
        delar = []
        for rot, _, filer in os.walk(os.path.join(ads, annons)):
            for f in filer:
                if f.endswith(('.yaml', '.yml', '.py', '.txt')):
                    try:
                        delar.append(open(os.path.join(rot, f), encoding='utf-8', errors='ignore').read())
                    except OSError:
                        pass
        ut[m.group(1)] = '\n'.join(delar)
    return ut


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith('--')]
    filter_ = arg[0].lower() if arg else ''
    texter = byggtexter()
    rader = []
    for mapp in MAPPAR:
        for rot, _, filer in os.walk(os.path.join(REPO, mapp)):
            for f in filer:
                if not f.lower().endswith(ANDELSER) or f.startswith('_'):
                    continue
                if filter_ and filter_ not in f.lower():
                    continue
                stam = os.path.splitext(f)[0]
                anv = sorted(nr for nr, t in texter.items() if f in t or re.search(r'\b' + re.escape(stam) + r'\b', t))
                rader.append((len(anv), anv[-1] if anv else '', os.path.relpath(os.path.join(rot, f), REPO), anv))
    if '--mest' in sys.argv:
        rader.sort(key=lambda r: (-r[0], r[2]))
    else:
        rader.sort(key=lambda r: (r[0], r[1], r[2]))
    print(f'{"ggr":>3}  {"senast":>6}  fil  (annonser)')
    for n, senast, fil, anv in rader:
        print(f'{n:>3}  {senast:>6}  {fil}' + (f'  ({", ".join(anv)})' if anv else ''))


if __name__ == '__main__':
    main()
