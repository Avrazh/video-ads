#!/usr/bin/env python3
"""Sök material i assets/KATALOG.md (hela klippregistret, även klipp som bara finns i Drive) och gör kontaktark.

    python3 tools/materialsok.py tröja tvättmaskin          # träffar som nämner något av orden
    python3 tools/materialsok.py --alla man luktar tröja     # träffar som nämner alla begrepp
    python3 tools/materialsok.py tröja --ark ut.jpg          # + ett kontaktark (4 bilder per klipp) att titta på

Varje sökord vidgas med synonymer (SYNONYMER nedan) och jämförs utan å/ä/ö och utan
böjning (ord som börjar likadant räknas). Träffarna sorteras efter hur många begrepp de
täcker, sedan efter hur sällan de använts i publicerade annonser (tools/materialanvandning.py). Titta alltid på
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
from materialanvandning import anvandning, versionstexter  # noqa: E402

SYNONYMER = [
    ['tröja', 'tröjan', 'stickat', 'stickad', 'ull', 'ulltröja', 'kofta', 'sweater', 'plagg', 'kläder'],
    ['kavaj', 'blazer', 'kostym', 'jacka', 'rock', 'kappa', 'ytterplagg'],
    ['grundaren', 'avraz', 'egen'],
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
    """Klippregistrets rader först; övriga tabellrader för det som inte är i registret än."""
    rader = open(os.path.join(REPO, 'assets/KATALOG.md'), encoding='utf-8').read().split('\n')
    start = next((i for i, r in enumerate(rader) if r.startswith('## Klippregister')), len(rader))
    ut, tagna = [], set()
    for rad in rader[start:]:
        c = [x.strip() for x in rad.strip().strip('|').split('|')]
        if len(c) != 11 or c[0] in ('Drive-fil',) or set(c[0]) <= {'-'}:
            continue
        namn, sek, vem, sak, hand, prod, fmt, src, besk, did, lok = c
        lokala = [] if lok == '–' else lok.split()
        tagna.update([namn, did], lokala)
        ut.append(dict(namn=namn, sek=sek, did=did, lokala=lokala,
                       sokord=' '.join([vem, sak, hand, prod, fmt, src, besk, lok]),   # inte Drive-namnet: det kan vara fel
                       text=f'{vem} · {sak} · {hand} · {prod} · {fmt} · {src} – {besk}'))
    for rad in rader[:start]:
        m = re.match(r'\|\s*`([^`]+\.(?:mp4|mov|jpg|jpeg|png|webp))`\s*\|(.*)', rad)
        if not m:
            continue
        namn = os.path.basename(m.group(1))
        if namn in tagna or any(t and t in rad for t in tagna if len(t) > 20):
            continue
        d = re.search(r'\b1[A-Za-z0-9_-]{27,}', m.group(2))    # Drive-id i raden: sökbar även utan lokal fil
        ut.append(dict(namn=namn, sek='', did=d.group(0) if d else '', lokala=[namn],
                       sokord=namn.replace('-', ' ') + ' ' + m.group(2), text=m.group(2).strip(' |')))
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


def hamta(t):
    """Laddar ner ett Drive-klipp till en cache i temp-mappen, så att det kan granskas."""
    if not t['did']:
        return None
    mapp = os.path.join(tempfile.gettempdir(), 'reset-material')
    os.makedirs(mapp, exist_ok=True)
    fil = os.path.join(mapp, t['did'] + os.path.splitext(t['namn'])[1].lower())
    if not os.path.exists(fil) or os.path.getsize(fil) < 10000:
        url = f'https://drive.usercontent.google.com/download?id={t["did"]}&export=download&confirm=t'
        subprocess.run(['curl', '-sL', '-o', fil, url], check=False)
    return fil if os.path.exists(fil) and os.path.getsize(fil) >= 10000 else None


def kontaktark(traffar, ut):
    from PIL import Image, ImageDraw, ImageFont
    B, H = 160, 284
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
    except OSError:
        font = ImageFont.load_default()
    rader = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(traffar):
            namn = t['namn'] + (f' ({t["sek"]} s)' if t['sek'] not in ('', 'stillbild') else '')
            fil = t['fil'] or hamta(t)
            if not fil:
                continue
            bilder = []
            if fil.lower().endswith(('.mp4', '.mov')):
                d = langd(fil) or 4
                fran = 0.0
                m = re.match(r'(\d+)–(\d+)', t['sek'])
                if m and fil.endswith(t['namn']) or (m and not t['fil']):
                    fran, d = float(m.group(1)), max(1.0, float(m.group(2)) - float(m.group(1)))
                for k in range(4):
                    p = os.path.join(tmp, f'{i}_{k}.jpg')
                    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{fran + d * (k + 0.5) / 4:.2f}', '-i', fil,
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
    texter = versionstexter()
    traffar = []
    for r in katalograder():
        if r['namn'].startswith('ref-'):      # andra varumärkens videor: bara inspiration, klipps aldrig in
            continue
        ord_i_text = set(re.findall(r'\w+', norm(r['sokord'].replace('-', ' '))))
        tackta = sum(1 for g in grupper if any(w.startswith(s) for s in g for w in ord_i_text))
        # ett ord som står ordagrant väger tyngre än en synonym
        exakta = sum(1 for o in arg.ord if any(w.startswith(stam(o)) for w in ord_i_text))
        if tackta == 0 or (arg.alla and tackta < len(grupper)):
            continue
        fil = next((f for f in (hitta_fil(n) for n in r['lokala']) if f), None)
        if not fil and not r['did']:
            continue
        a_ = anvandning(r['lokala'] + [r['namn']], texter)
        traffar.append(dict(r, fil=fil, anv=a_, rang=(-tackta, -exakta, len(a_['publicerad']), len(a_['schemalagd']),
                                                       len(a_['okänd']), r['namn'], r['sek'])))
    traffar.sort(key=lambda t: t['rang'])
    print(f'{len(traffar)} träffar, visar {min(len(traffar), arg.max)}. Publicerat räknas; schemalagt och okänt visas för sig.')
    traffar = traffar[:arg.max]
    for i, t in enumerate(traffar, 1):
        a_ = t['anv']
        bruk = f'publicerad {len(a_["publicerad"])}' + (f' ({" ".join(a_["publicerad"])})' if a_['publicerad'] else '')
        for l in ('schemalagd', 'okänd'):
            if a_[l]:
                bruk += f' · {l} {len(a_[l])} ({" ".join(a_[l])})'
        plats = os.path.relpath(t['fil'], REPO) if t['fil'] else f'Drive {t["did"]}'
        if t['fil'] and os.path.basename(t['fil']) != t['namn'] and t['sek']:
            plats = f'redan utklippt i repot: {plats}; originalet (sekunderna ovan) är'
        print(f'{i}. {t["namn"]}' + (f'  [{t["sek"]} s]' if t['sek'] not in ('', 'stillbild') else '') + f'  — {bruk}')
        print(f'   {t["text"][:170]}')
        print(f'   {plats}' + (f'  (Drive {t["did"]})' if t['fil'] and t['did'] else ''))
    if arg.ark and traffar:
        kontaktark(traffar, arg.ark)
        print(f'\nKontaktark: {arg.ark} – titta på det innan du väljer.')


if __name__ == '__main__':
    main()
