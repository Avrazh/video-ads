#!/usr/bin/env python3
"""Hitta TikTok-videor som gått mycket bättre än kontots normala nivå – inspiration till hooks.

    python3 tools/trendspaning.py                       # topp 10 från kontona i tools/trendkonton.txt
    python3 tools/trendspaning.py --hook ark.jpg        # + bilder från de första 3 s och det som sägs
    python3 tools/trendspaning.py --spara               # + rapport i results/trender/ÅÅÅÅ-MM-DD.md
    python3 tools/trendspaning.py --konton febreze downy --dagar 365

Så räknas det: visningar / medianen för kontots senaste videor ("gånger normalt"). Videor där
färre än 0,5 % av tittarna har gillat, kommenterat, sparat eller delat sorteras bort som troligen
annonserade, och lanseringar och betalda samarbeten (LANSERING) tas bort. Minst 10 000 visningar. Bara videor om lukt, tvätt, städning,
skor och kläder (AMNE) tas med; --alla-amnen visar även resten. Ordningen väger ihop gånger normalt med hur
stor andel som delat eller sparat. Högst två per konto. Videor i tidigare rapporter i results/trender
visas inte igen.

Bara inspiration: videorna klipps aldrig in i en annons (CLAUDE.md). Nedladdade videor raderas
direkt. yt-dlp installeras i ~/.cache/reset-trender första gången. Kräver att miljön tillåter
www.tiktok.com, och för --hook även v16- och v19-webapp-prime.us.tiktok.com.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import glob
import json
import math
import os
import re
import statistics
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KONTON = os.path.join(REPO, 'tools', 'trendkonton.txt')
RAPPORTER = os.path.join(REPO, 'results', 'trender')
CACHE = os.path.expanduser('~/.cache/reset-trender')
MIN_ENGAGEMANG = 0.005
MIN_VIDEOR = 10
MIN_VISNINGAR = 10000
AMNE = re.compile(
    r'\b(smell|odou?r|stink|stank|scent|laundry|wash|detergent|fresh|stain|sweat|deodorant|hygiene|'
    r'dryer|wardrobe|closet|wool|sweater|shoes?\b|sneaker|boots?\b|gym bag|sofa|couch|bedding|sheets|'
    r'pillow|mattress|towel|clothes|clothing|clean|lukt|doft|tvätt|kläder|klädsel|tröj|kavaj|skor\b|soff|'
    r'sängkläder|lakan|städ|fräsch)', re.I)
LANSERING = re.compile(
    r'sold out|waitlist|coming soon|available|link in|dropping|launch|limited.edition|giveaway|out now|'
    r'just dropped|discount|\d+% off|sale\b|campaign|\bshop\b|collection|\w*partner\b|#ad\b|finns nu|lansera|rabatt', re.I)
TOMT_TAL = re.compile(r'^\W*(thanks? (you )?for watching|thank you|you|bye|music)\W*$', re.I)


def ytdlp():
    """Sökväg till yt-dlp i en egen miljö, så att inget annat påverkas."""
    exe = os.path.join(CACHE, 'venv', 'bin', 'yt-dlp')
    if not os.path.exists(exe):
        print('Installerar yt-dlp …', file=sys.stderr)
        venv = os.path.join(CACHE, 'venv')
        subprocess.run([sys.executable, '-m', 'venv', venv], check=True)
        subprocess.run([os.path.join(venv, 'bin', 'pip'), 'install', '-q',
                        '--disable-pip-version-check', 'yt-dlp[default,curl-cffi]'], check=True)
    return exe


def las_konton(fil):
    ut = []
    with open(fil, encoding='utf-8') as f:
        for rad in f:
            delar = rad.split('#')[0].split()
            if len(delar) == 2:
                ut.append((delar[0], delar[1].lstrip('@')))
    return ut


def hamta(exe, konto, antal):
    """Senaste videorna för ett konto, eller ett felmeddelande."""
    try:
        r = subprocess.run([exe, '--flat-playlist', '--playlist-end', str(antal), '-j',
                            f'https://www.tiktok.com/@{konto}'],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return [], 'svarade inte inom 60 s'
    videor = [json.loads(rad) for rad in r.stdout.splitlines() if rad.startswith('{')]
    fel = r.stderr.strip().splitlines()
    return videor, None if videor else (fel[-1][:160] if fel else 'inga videor')


def rakna(videor, kategori, konto, sedan, sedda, alla_amnen=False):
    """Kandidater ur ett konto, samt antal bortsorterade som troligen annonserade."""
    videor = [v for v in videor if v.get('view_count')]
    if len(videor) < MIN_VIDEOR:
        return [], 0
    median = statistics.median(v['view_count'] for v in videor)
    ut, kopta = [], 0
    for v in videor:
        if (v.get('timestamp') or 0) < sedan or str(v['id']) in sedda:
            continue
        ganger = v['view_count'] / median
        if ganger < 2 or v['view_count'] < MIN_VISNINGAR:
            continue
        reaktioner = sum(v.get(k) or 0 for k in
                         ('like_count', 'comment_count', 'save_count', 'repost_count'))
        if reaktioner / v['view_count'] < MIN_ENGAGEMANG:
            kopta += 1
            continue
        text = ' '.join((v.get('description') or v.get('title') or '').split())
        # #clean och #cleantok sitter på allt möjligt och räknas inte som vårt ämne
        amne = bool(AMNE.search(re.sub(r'#clean\w*', '', text, flags=re.I)))
        if LANSERING.search(text) or not (amne or alla_amnen):
            continue
        spridning = ((v.get('repost_count') or 0) + (v.get('save_count') or 0)) / v['view_count']
        ut.append({'id': str(v['id']), 'konto': konto, 'kategori': kategori, 'text': text,
                   'url': f"https://www.tiktok.com/@{konto}/video/{v['id']}",
                   'visningar': v['view_count'], 'ganger': ganger, 'amne': amne,
                   'delningar': v.get('repost_count') or 0, 'sparningar': v.get('save_count') or 0,
                   'langd': v.get('duration') or 0,
                   'datum': dt.datetime.fromtimestamp(v['timestamp'], dt.timezone.utc).date().isoformat(),
                   # log: 100 gånger normalt ska inte väga 50 gånger tyngre än 2 gånger
                   'poang': math.log2(ganger) * (1 + 100 * min(spridning, 0.03))})
    return ut, kopta


def valj(kandidater, antal, per_konto=2):
    ut, raknat = [], {}
    for k in sorted(kandidater, key=lambda k: -k['poang']):
        if raknat.get(k['konto'], 0) < per_konto:
            raknat[k['konto']] = raknat.get(k['konto'], 0) + 1
            ut.append(k)
        if len(ut) == antal:
            break
    return ut


def redan_sedda():
    ids = set()
    for fil in glob.glob(os.path.join(RAPPORTER, '*.md')):
        with open(fil, encoding='utf-8') as f:
            ids.update(re.findall(r'/video/(\d+)', f.read()))
    return ids


def hookar(exe, topp, ark):
    """Kontaktark (0,2 / 1 / 2 / 3 s, en rad per video) och det som sägs de första 6 sekunderna."""
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as tmp:
        def ladda(k):
            mal = os.path.join(tmp, k['id'] + '.mp4')
            try:
                r = subprocess.run([exe, '-q', '--retries', '1', '-f', 'b[height<=1100]/b', '-o', mal, k['url']],
                                   capture_output=True, text=True, timeout=90)
                fel = r.stderr.strip().splitlines()
            except subprocess.TimeoutExpired:
                fel = ['svarade inte inom 90 s']
            if not os.path.exists(mal):
                k['hookfel'] = fel[-1][:160] if fel else 'kunde inte laddas ner'
                return None
            return mal
        with cf.ThreadPoolExecutor(5) as pool:
            filer = list(pool.map(ladda, topp))
        b, h = 270, 480
        bild = Image.new('RGB', (b * 4, h * len(topp)), 'black')
        rita = ImageDraw.Draw(bild)
        for rad, fil in enumerate(filer):
            for kol, t in enumerate((0.2, 1, 2, 3)):
                if not fil:
                    break
                ruta = os.path.join(tmp, 'r.png')
                if os.path.exists(ruta):
                    os.remove(ruta)
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', fil, '-frames:v', '1', '-vf',
                                f'scale={b}:{h}:force_original_aspect_ratio=decrease,pad={b}:{h}:(ow-iw)/2:(oh-ih)/2',
                                ruta], capture_output=True)
                if os.path.exists(ruta):
                    with Image.open(ruta) as im:
                        bild.paste(im.convert('RGB'), (b * kol, h * rad))
            rita.rectangle((0, h * rad, 46, h * rad + 26), fill='yellow')
            rita.text((8, h * rad + 7), f'nr {rad + 1}', fill='black')
        bild.save(ark, quality=85)
        try:
            import stable_whisper
            modell = stable_whisper.load_model('base')
        except Exception as e:  # tal-till-text är ett tillägg, siffrorna gäller ändå
            print(f'Tal-till-text gick inte att starta: {e}', file=sys.stderr)
            return
        for k, fil in zip(topp, filer):
            if not fil:
                continue
            wav = os.path.join(tmp, k['id'] + '.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', fil, '-t', '6', '-ac', '1', '-ar', '16000', wav],
                           capture_output=True)
            if os.path.exists(wav):
                r = modell.transcribe(wav, verbose=None)
                sagt = ' '.join(s.text.strip() for s in r.segments if (s.no_speech_prob or 0) < 0.6)
                if not TOMT_TAL.match(sagt):
                    k['tal'] = sagt


def tal(n):
    return f'{n:,}'.replace(',', ' ')


def rapport(topp, noter):
    rader = [f'# Trendspaning {dt.date.today().isoformat()}', '',
             'TikTok-videor som gått bättre än kontots normala nivå. Bara inspiration – klipps aldrig in.', '']
    for i, k in enumerate(topp, 1):
        text = k['text'].replace('<', '&lt;')
        ganger = f"{k['ganger']:.1f}".replace('.', ',')
        rader += [f"## {i}. @{k['konto']} ({k['kategori']}) – {ganger} × normalt",
                  f"{tal(k['visningar'])} visningar · {tal(k['delningar'])} delningar · "
                  f"{tal(k['sparningar'])} sparningar · {k['langd']} s · {k['datum']}"
                  + ('' if k['amne'] else ' · annat ämne'),
                  f"- **Beskrivning:** {text[:220]}"]
        if k.get('tal'):
            rader.append(f"- **Sägs 0–6 s (tal-till-text, kan ha fel):** {k['tal'][:300]}")
        if k.get('hookfel'):
            rader.append(f"- **Hooken gick inte att hämta:** {k['hookfel']}")
        rader += [f"- {k['url']}", '- **Idé för RESET:** ', '']
    if not topp:
        rader += ['Inga nya videor stack ut.', '']
    return '\n'.join(rader + ['## Noteringar'] + [f'- {n}' for n in noter]) + '\n'


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--konton', nargs='+', help='kontonamn i stället för tools/trendkonton.txt')
    p.add_argument('--dagar', type=int, default=90, help='hur gamla videor som tas med (90)')
    p.add_argument('--antal', type=int, default=10, help='antal i listan (10)')
    p.add_argument('--per-konto', type=int, default=60, help='videor per konto som medianen bygger på (60)')
    p.add_argument('--alla-amnen', action='store_true', help='ta med videor utanför våra ämnen')
    p.add_argument('--hook', metavar='ARK.jpg', help='hämta videorna, gör kontaktark och skriv ut talet')
    p.add_argument('--spara', action='store_true', help='spara rapporten i results/trender')
    a = p.parse_args()

    exe = ytdlp()
    konton = [('valt', k.lstrip('@')) for k in a.konton] if a.konton else las_konton(KONTON)
    sedan = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.dagar)).timestamp()
    sedda = redan_sedda()
    with cf.ThreadPoolExecutor(8) as pool:
        svar = list(pool.map(lambda k: hamta(exe, k[1], a.per_konto), konton))

    kandidater, noter, kopta, lasta = [], [], 0, 0
    for (kategori, konto), (videor, fel) in zip(konton, svar):
        if fel:
            noter.append(f'@{konto} gick inte att läsa: {fel}')
            continue
        lasta += 1
        k, n = rakna(videor, kategori, konto, sedan, sedda, a.alla_amnen)
        kandidater += k
        kopta += n
    noter.insert(0, f'{lasta} av {len(konton)} konton lästa, videor från de senaste {a.dagar} dagarna.')
    noter.append(f'{kopta} videor bortsorterade som troligen annonserade (få reaktioner).')
    if not lasta:
        sys.exit('Inget konto gick att läsa:\n' + '\n'.join(noter))

    topp = valj(kandidater, a.antal)
    if a.hook and topp:
        hookar(exe, topp, a.hook)
    text = rapport(topp, noter)
    print(text)
    if a.spara:
        os.makedirs(RAPPORTER, exist_ok=True)
        fil = os.path.join(RAPPORTER, dt.date.today().isoformat() + '.md')
        if os.path.exists(fil):
            sys.exit(f'{fil} finns redan – skriver inte över den.')
        with open(fil, 'w', encoding='utf-8') as f:
            f.write(text)
        print('Sparad:', fil)


if __name__ == '__main__':
    main()
