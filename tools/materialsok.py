#!/usr/bin/env python3
"""Sök material i assets/KATALOG.md med synonymer och utan å/ä/ö-problem, och gör kontaktark av träffarna.

    python3 tools/materialsok.py tröja tvättmaskin          # träffar som nämner något av orden
    python3 tools/materialsok.py --alla man luktar tröja     # träffar som nämner alla begrepp
    python3 tools/materialsok.py tröja --ark ut.jpg          # + ett kontaktark (4 bilder per klipp) att titta på

Varje sökord vidgas med synonymer (SYNONYMER nedan) och jämförs utan å/ä/ö och utan
böjning (ord som börjar likadant räknas). Träffarna sorteras efter hur många begrepp de
täcker, sedan efter hur sällan de använts (tools/materialanvandning.py). Titta alltid på
kontaktarket – katalogtexten är kort, och klippet kan passa bättre än texten säger.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from materialanvandning import byggtexter  # noqa: E402

SYNONYMER = [
    ['tröja', 'tröjan', 'stickat', 'stickad', 'ull', 'ulltröja', 'kofta', 'sweater', 'plagg', 'kläder'],
    ['kavaj', 'blazer', 'kostym', 'jacka', 'rock', 'kappa', 'ytterplagg'],
    ['jeans', 'byxor'],
    ['tvättmaskin', 'maskin', 'trumma', 'tvätt', 'tvättar', 'tvättstuga', 'lucka'],
    ['luktar', 'lukt', 'sniffar', 'doftar', 'näsa', 'nosar'],
    ['sprayar', 'spray', 'sprejar', 'flaska', 'wear', 'move', 'home', 'night'],
    ['ler', 'leende', 'glad', 'skrattar', 'reaktion', 'nöjd'],
    ['grimas', 'äcklad', 'min', 'rynkar', 'tveksam'],
    ['man', 'kille', 'herr', 'pappa'],
    ['kvinna', 'tjej', 'dam', 'mamma'],
    ['middag', 'bord', 'måltid', 'ljus', 'dukat', 'julbord', 'mat'],
    ['par', 'partner', 'kram', 'sambo'],
    ['galge', 'hänger', 'krok', 'klädhängare', 'garderob', 'torkar', 'torka'],
    ['skor', 'sneakers', 'löparskor', 'sko'],
    ['soffa', 'kudde', 'kuddar', 'gardin', 'hemmet', 'vardagsrum'],
    ['säng', 'lakan', 'örngott', 'sängkläder', 'sovrum'],
    ['gym', 'träning', 'gymväska', 'svett'],
    ['smutsig', 'fläck', 'lera', 'smuts'],
]


def norm(t):
    t = t.lower()
    for a, b in (('å', 'a'), ('ä', 'a'), ('ö', 'o'), ('é', 'e')):
        t = t.replace(a, b)
    return t


def stam(o):
    o = norm(o)
    return o[:max(4, len(o) - 2)] if len(o) > 4 else o


def begrepp(ord_):
    """Ordet + dess synonymer, som stammar."""
    n = norm(ord_)
    grupp = {ord_}
    for g in SYNONYMER:
        if any(norm(x) == n or norm(x).startswith(stam(ord_)) for x in g):
            grupp.update(g)
    return {stam(x) for x in grupp}


def katalograder():
    """(fil, beskrivning) ur alla tabellrader i KATALOG.md."""
    ut = []
    for rad in open(os.path.join(REPO, 'assets/KATALOG.md'), encoding='utf-8'):
        m = re.match(r'\|\s*`([^`]+\.(?:mp4|mov|jpg|jpeg|png|webp))`\s*\|(.*)', rad)
        if m:
            ut.append((m.group(1), m.group(2)))
    return ut


def hitta_fil(namn):
    for rot in ('assets/video/footage', 'assets/images'):
        for d, _, filer in os.walk(os.path.join(REPO, rot)):
            if namn in filer:
                return os.path.join(d, namn)
    return None


def langd(fil):
    try:
        return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                              '-of', 'csv=p=0', fil], text=True).strip())
    except Exception:
        return 0.0


def kontaktark(traffar, ut):
    from PIL import Image, ImageDraw, ImageFont
    B, H = 160, 284
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
    except OSError:
        font = ImageFont.load_default()
    rader = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, (namn, fil) in enumerate(traffar):
            bilder = []
            if fil.lower().endswith(('.mp4', '.mov')):
                d = langd(fil) or 4
                for k in range(4):
                    p = os.path.join(tmp, f'{i}_{k}.jpg')
                    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{d * (k + 0.5) / 4:.2f}', '-i', fil,
                                    '-frames:v', '1', '-vf', f'scale={B}:{H}:force_original_aspect_ratio=decrease,pad={B}:{H}:(ow-iw)/2:(oh-ih)/2', p])
                    if os.path.exists(p):
                        bilder.append(Image.open(p).convert('RGB'))
            else:
                im = Image.open(fil).convert('RGB')
                im.thumbnail((B, H))
                bilder.append(im)
            rad = Image.new('RGB', (4 * B, H + 22), 'white')
            for k, im in enumerate(bilder):
                rad.paste(im, (k * B + (B - im.width) // 2, 22))
            ImageDraw.Draw(rad).text((4, 3), f'{i + 1}. {namn}', fill='black', font=font)
            rader.append(rad)
    if not rader:
        return
    ark = Image.new('RGB', (4 * B, sum(r.height for r in rader)), 'white')
    y = 0
    for r in rader:
        ark.paste(r, (0, y))
        y += r.height
    ark.save(ut, quality=85)


def main():
    a = argparse.ArgumentParser(description='Sök material i KATALOG.md med synonymer')
    a.add_argument('ord', nargs='+')
    a.add_argument('--alla', action='store_true', help='kräv att alla begrepp finns')
    a.add_argument('--ark', help='spara ett kontaktark av träffarna (jpg)')
    a.add_argument('--max', type=int, default=12)
    arg = a.parse_args()

    grupper = [begrepp(o) for o in arg.ord]
    anv = byggtexter()
    traffar = []
    for namn, text in katalograder():
        ord_i_text = set(re.findall(r'\w+', norm(namn.replace('-', ' ') + ' ' + text)))
        tackta = sum(1 for g in grupper if any(w.startswith(s) for s in g for w in ord_i_text))
        if tackta == 0 or (arg.alla and tackta < len(grupper)):
            continue
        fil = hitta_fil(namn)
        if not fil:
            continue
        stam_ = os.path.splitext(namn)[0]
        anvand = sorted(nr for nr, t in anv.items() if namn in t or re.search(r'\b' + re.escape(stam_) + r'\b', t))
        traffar.append((-tackta, len(anvand), namn, fil, anvand, text.strip(' |')[:110]))
    traffar.sort()
    traffar = traffar[:arg.max]
    print(f'{"begr":>4} {"ggr":>3}  fil – beskrivning')
    for neg, n, namn, fil, anvand, text in traffar:
        print(f'{-neg:>4} {n:>3}  {os.path.relpath(fil, REPO)} – {text}' + (f'  [senast {anvand[-1]}]' if anvand else ''))
    if arg.ark and traffar:
        kontaktark([(t[2], t[3]) for t in traffar], arg.ark)
        print(f'\nKontaktark: {arg.ark} – titta på det innan du väljer.')


if __name__ == '__main__':
    main()
