#!/usr/bin/env python3
"""Hur ofta varje klipp och bild i assets/ har använts i en PUBLICERAD annons (Avraz, 2026-12-27).

    python3 tools/materialanvandning.py            # allt, minst använt först
    python3 tools/materialanvandning.py kavaj      # bara filer vars namn innehåller "kavaj"
    python3 tools/materialanvandning.py --mest     # mest använt först

Utkast räknas inte. Schemalagt visas för sig, så att samma klipp inte väljs igen samma vecka.
"Okänd" är äldre annonser som registret inte säger om de gick ut. Läget läses ur annonsregistret i
results/logg.md, och bara byggfilerna i den version som gick ut räknas.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPPAR = ['assets/video/footage', 'assets/images']
ANDELSER = ('.mp4', '.mov', '.jpg', '.jpeg', '.png', '.webp')


def las(mapp):
    """All text i byggfilerna under en mapp."""
    delar = []
    for rot, _, filer in os.walk(mapp):
        for f in filer:
            if f.endswith(('.yaml', '.yml', '.py', '.txt')):
                try:
                    delar.append(open(os.path.join(rot, f), encoding='utf-8', errors='ignore').read())
                except OSError:
                    pass
    return '\n'.join(delar)


LAGEN = ('publicerad', 'schemalagd', 'okänd')


def annonsstatus():
    """{annonsnummer: (läge, version)} ur annonsregistret. Utkast och manus räknas inte."""
    ut = {}
    for rad in open(os.path.join(REPO, 'results/logg.md'), encoding='utf-8'):
        c = [x.strip() for x in rad.split('|')]
        if len(c) < 10 or not re.fullmatch(r'\d{3}', c[1]):
            continue
        status, dist = c[6].lower(), c[8].lower()
        if status.startswith('publicerad') or dist.startswith('betald'):
            lage = 'publicerad'
        elif status.startswith('schemalagd'):
            lage = 'schemalagd'
        elif status.startswith('klar') and dist == '?':
            lage = 'okänd'          # äldre annons, inte känt om den gick ut
        else:
            continue
        m = (re.search(r'\bv(\d+)\b', dist) if dist.startswith('betald') else None) or re.search(r'\bv(\d+)\b', status)
        ut[c[1]] = (lage, f'v{m.group(1)}' if m else None)
    return ut


def versionstexter():
    """{läge: {annonsnummer: text i den version som gick ut}}"""
    ut = {l: {} for l in LAGEN}
    ads = os.path.join(REPO, 'ads')
    status = annonsstatus()
    for annons in sorted(os.listdir(ads)):
        nr = annons[:3]
        if nr not in status:
            continue
        lage, ver = status[nr]
        rot = os.path.join(ads, annons)
        text = las(os.path.join(rot, ver)) if ver else ''
        ut[lage][nr] = text or las(rot)   # ingen byggfil i versionsmappen: hela annonsen
    return ut


def anvandning(namnen, texter):
    """{läge: [annonsnummer]} för ett klipp som kan finnas under flera filnamn."""
    ut = {}
    for lage, annonser in texter.items():
        ut[lage] = sorted(nr for nr, t in annonser.items() if any(
            n in t or re.search(r'\b' + re.escape(os.path.splitext(n)[0]) + r'\b', t) for n in namnen))
    return ut


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith('--')]
    filter_ = arg[0].lower() if arg else ''
    texter = versionstexter()
    rader = []
    for mapp in MAPPAR:
        for rot, _, filer in os.walk(os.path.join(REPO, mapp)):
            for f in filer:
                if not f.lower().endswith(ANDELSER) or f.startswith('_'):
                    continue
                if filter_ and filter_ not in f.lower():
                    continue
                a = anvandning([f], texter)
                rader.append((len(a['publicerad']), len(a['schemalagd']), len(a['okänd']), os.path.relpath(os.path.join(rot, f), REPO), a))
    rader.sort(key=lambda r: ((-r[0], -r[1], -r[2]) if '--mest' in sys.argv else r[:3]) + (r[3],))
    print(f'{"publ":>4} {"sche":>4} {"okänd":>5}  fil  (annonser)')
    for p, s, o, fil, a in rader:
        alla = ', '.join(f'{l}: {" ".join(v)}' for l, v in a.items() if v)
        print(f'{p:>4} {s:>4} {o:>5}  {fil}' + (f'  ({alla})' if alla else ''))


if __name__ == '__main__':
    main()
