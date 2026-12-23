#!/usr/bin/env python3
"""Effekter på en filmad person: ord bakom, videor som skrollar framför, videovägg,
färgbakgrund, skylt runt halsen och video inuti bokstäver.

  python3 tools/effekter/effekter.py plan.yaml                 # hela videon
  python3 tools/effekter/effekter.py plan.yaml --prov 1.6 5 8  # stillbilder vid tider i originalklippet

Alla tider i planen är sekunder i ORIGINALKLIPPET. Se README.md.
"""
import argparse, hashlib, math, os, subprocess, urllib.request, wave
from multiprocessing import Process
import cv2, numpy as np, yaml
from PIL import Image, ImageColor, ImageDraw, ImageFont

cv2.setNumThreads(1)
W, H, FPS = 1080, 1920, 30
CW, CH = 300, 534                       # videokortens storlek
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
MODELL = 'https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx'
CACHE = os.path.expanduser('~/.cache/reset-effekter')


# ---------- hjälp ----------
def kor(c): subprocess.run(c, check=True)
def rgb(s): return ImageColor.getrgb(s)
def cl(x): return max(0., min(1., x))
def mjuk(x): return 1 - (1 - cl(x)) ** 3
def studs(x): x = cl(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def las(p, vf, pix, ch, w, h, ss=0, n=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', p, '-vf', vf] + (['-frames:v', str(n)] if n else [])
    b = subprocess.run(c + ['-f', 'rawvideo', '-pix_fmt', pix, '-'], stdout=subprocess.PIPE, check=True).stdout
    a = np.frombuffer(b, np.uint8); s = w * h * ch
    return a[:len(a) // s * s].reshape((-1, h, w) + ((ch,) if ch > 1 else ()))

def klistra(img, farg, m, x, y, op=1.):
    h, w = m.shape; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1: return
    a = m[y0-y:y1-y, x0-x:x1-x, None] * op
    s = farg[y0-y:y1-y, x0-x:x1-x] if getattr(farg, 'ndim', 1) == 3 else np.array(farg, np.float32)
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - a) + s * a

def ordmask(s, font, w, h=None):
    f = ImageFont.truetype(FONT % font, 400); b = f.getbbox(s)
    im = Image.new('L', (b[2] - b[0], b[3] - b[1]), 0)
    ImageDraw.Draw(im).text((-b[0], -b[1]), s, font=f, fill=255)
    return np.asarray(im.resize((w, h or int(im.height * w / im.width)), Image.LANCZOS)).astype(np.float32) / 255

def kortmask():
    m = Image.new('L', (CW * 2, CH * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((2, 2, CW * 2 - 3, CH * 2 - 3), 52, fill=255)
    return np.asarray(m.resize((CW, CH), Image.LANCZOS)).astype(np.float32) / 255
KM = kortmask()
SKUGGA = cv2.GaussianBlur(np.pad(KM, 40), (0, 0), 16)


# ---------- friläggning (sparas i arbetsmappen, görs en gång per klipp) ----------
def frilagg(src, arb):
    alfa, fgr = f'{arb}/alfa.mkv', f'{arb}/fgr.mkv'
    if os.path.exists(f'{arb}/klar'): return
    import onnxruntime as ort
    os.makedirs(CACHE, exist_ok=True); mod = f'{CACHE}/rvm.onnx'
    if not os.path.exists(mod):
        urllib.request.urlretrieve(MODELL, mod + '.tmp'); os.rename(mod + '.tmp', mod)
    s = ort.InferenceSession(mod, providers=['CPUExecutionProvider'])
    inn = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    def ut(pix, arg, p):
        return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', pix, '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *arg, p], stdin=subprocess.PIPE)
    a = ut('gray', ['-c:v', 'ffv1'], alfa)
    f = ut('rgb24', ['-c:v', 'libx264', '-crf', '10', '-preset', 'veryfast', '-pix_fmt', 'yuv444p'], fgr)
    rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; d = np.array([0.3], np.float32); n = 0
    while len(b := inn.stdout.read(W * H * 3)) == W * H * 3:
        x = np.frombuffer(b, np.uint8).reshape(1, H, W, 3).transpose(0, 3, 1, 2).astype(np.float32) / 255
        fg, al, *rec = s.run(None, dict(src=x, r1i=rec[0], r2i=rec[1], r3i=rec[2], r4i=rec[3], downsample_ratio=d))
        a.stdin.write((al[0, 0] * 255).round().astype(np.uint8).tobytes())
        f.stdin.write((fg[0].transpose(1, 2, 0) * 255).round().clip(0, 255).astype(np.uint8).tobytes())
        n += 1
        if n % 90 == 0: print(f'  frilagt {n} bilder', flush=True)
    for p in (a, f):
        p.stdin.close()
        if p.wait(): raise SystemExit('friläggningen kunde inte sparas')
    open(f'{arb}/klar', 'w').close()


# ---------- effekterna ----------
class Kort:
    """Videor som spelas (fram och tillbaka) i rundade kort."""
    def __init__(s, klipp):
        vf = f'fps=15,scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH}'
        s.v = []
        for k in klipp:
            p = k if os.path.isabs(k) else os.path.join(REPO, 'assets/video/footage', k)
            v = las(p, vf, 'rgb24', 3, CW, CH, 0.4, 45)
            if not len(v): raise SystemExit(f'kunde inte läsa {p}')
            s.v.append(v)
    def bild(s, i, t):
        c = s.v[i % len(s.v)]; n = len(c)
        if n == 1: return c[0]
        k = int(t * 15 + i * 5) % (2 * n - 2)
        return c[k if k < n else 2 * n - 2 - k]


def forbered(e, st):
    t = e['typ']
    if t == 'ord_bakom': e['_m'] = ordmask(e['text'], 'Black', e.get('bredd', 980), e.get('hojd', 400))
    elif t in ('karusell', 'videovagg'): e['_k'] = Kort(e['klipp'])
    elif t == 'skylt':
        e['_s'] = [skyltbild(e['fram'], st['ljus'], st['mork']), skyltbild(e.get('bak', e['fram']), st['mork'], st['ljus'])]
    elif t == 'bokstaver':
        L = np.zeros((H, W), np.float32); y = e.get('y', 330)
        for r in e['rader']: L[y:y+460, 70:1010] = ordmask(r, 'Black', 940, 460); y += 500
        e['_m'], e['_y'] = L, y
        if e.get('undertext'): e['_u'] = ordmask(e['undertext'], 'Bold', 700)
    elif t != 'farg': raise SystemExit(f'okänd effekt: {t}')

def skyltbild(txt, bg, fg):
    w, h = 1120, 460; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w-5, h-5), 50, fill=bg + (255,)); d.rounded_rectangle((26, 26, w-27, h-27), 34, outline=fg + (255,), width=6)
    for x in (110, w - 110): d.ellipse((x-13, 46, x+13, 72), fill=fg + (255,))
    s = 190
    while ImageFont.truetype(FONT % 'Black', s).getlength(txt) > w - 150: s -= 6
    d.text((w // 2, h // 2 + 16), txt, font=ImageFont.truetype(FONT % 'Black', s), fill=fg + (255,), anchor='mm')
    return np.asarray(im.resize((w // 2, h // 2), Image.LANCZOS))

# Bakom personen: får bakgrunden, ger ny bakgrund
def b_ord(bg, t, e, st, topp):
    p, ut = studs((t - e['fran']) / .5), mjuk((t - e['till'] + .35) / .35); h = e['_m'].shape[0]
    bg = bg * .8; y = max(170, topp + 115 - h) if e.get('y') is None else e['y']
    klistra(bg, st['ljus'], e['_m'], (W - e['_m'].shape[1]) / 2 - ut * 1150, y + (1 - p) * 500, cl((t - e['fran']) / .15))
    return bg

def b_vagg(bg, t, e, st, topp):
    d = t - e['fran']; lim = int(H * mjuk(d / .6)); g = 22; cw = (W - 3*g) // 4 + 30; ch = int(cw * CH / CW)
    v = np.full((H, W, 3), 24, np.float32); m = cv2.resize(KM, (cw, ch)); per = (ch + g) * 6
    for c in range(4):
        for r in range(6):
            y = (r * (ch + g) + d * (420 if c % 2 == 0 else 560) + c * 170) % per - ch
            if y < H: klistra(v, cv2.resize(e['_k'].bild(c * 3 + r * 5, t), (cw, ch)).astype(np.float32), m, c * (cw + g) - 60, y)
    bg = bg.copy(); bg[:lim] = v[:lim] * .72
    return bg

def b_farg(bg, t, e, st, topp):
    m = np.zeros((H, W), np.uint8)
    cv2.circle(m, tuple(e.get('centrum', (540, 560))), int(mjuk((t - e['fran']) / .5) * 2300), 255, -1, cv2.LINE_AA)
    m = m[..., None].astype(np.float32) / 255
    return bg * (1 - m) + np.array(rgb(e['farg']) if e.get('farg') else st['bak'], np.float32) * m

# Framför personen: ritar direkt på bilden
def f_karusell(o, t, e, st):
    d = t - e['fran']; y = e.get('y', 1130) + cl((t - e['till'] + .45) / .4) ** 2 * 900
    x0 = W * (1 - mjuk(d / .5)) * 1.2 + 60 - d * e.get('fart', 330); steg = CW + 44; n = len(e['klipp'])
    for i in range(max(0, int(-x0 // steg) - 1), int((W - x0) // steg) + 2):
        x = x0 + i * steg; z = 1 + .12 * math.exp(-(((x + CW/2 - W/2) / W) * 3) ** 2); w2, h2 = int(CW * z), int(CH * z)
        klistra(o, (0, 0, 0), SKUGGA, x - 40, y - 22, .5)
        klistra(o, cv2.resize(e['_k'].bild(i, t), (w2, h2)).astype(np.float32), cv2.resize(KM, (w2, h2)), x - (w2 - CW) / 2, y - (h2 - CH) / 2)

def f_skylt(o, t, e, st):
    a, v = e['fran'], e.get('vand', 1e9); X, Y = 500, 300; topp = e.get('y', 930) - (1 - studs((t - a) / .45)) * 1400; x = e.get('x', 540)
    vin = math.radians(7 * math.exp(-1.6 * max(0, t - a - .35)) * math.sin(9 * (t - a - .35)))
    if t > v: vin += math.radians(5 * math.exp(-3 * (t - v)) * math.sin(14 * (t - v)))
    q = cl((t - v) / .32); q = q * q * (3 - 2 * q); sx = abs(math.cos(math.pi * q)); w = max(4, int(560 * sx))
    s = cv2.resize(e['_s'][q > .5], (w, 230), interpolation=cv2.INTER_AREA); L = np.zeros((900, 1000, 4), np.uint8)
    for sg in (-1, 1): cv2.line(L, (X, 20), (int(X + sg * 225 * sx), Y + 29), st['mork'] + (255,), 5, cv2.LINE_AA)
    r = L[Y:Y+230, X-w//2:X-w//2+w]; r[:] = np.where(s[..., 3:] > 0, s, r)
    L = cv2.warpAffine(L, cv2.getRotationMatrix2D((X, 20), math.degrees(vin), 1), (1000, 900)); m = L[..., 3].astype(np.float32) / 255
    klistra(o, (20, 18, 40), cv2.GaussianBlur(m, (0, 0), 14), x - X + 6, topp + 2, .35)
    klistra(o, L[..., :3].astype(np.float32), m, x - X, topp - 20)

def f_bokstaver(o, t, e, st):
    y = -(1 - mjuk((t - e['fran']) / .4)) * H
    klistra(o, st['mork'], 1 - e['_m'], 0, y)
    if '_u' in e: klistra(o, st['ljus'], e['_u'], 190, e['_y'] + 45 + y)

BAK = dict(ord_bakom=b_ord, videovagg=b_vagg, farg=b_farg)
FRAM = dict(karusell=f_karusell, skylt=f_skylt, bokstaver=f_bokstaver)

def bild(t, src, fg, al, topp, eff, st):
    s = src.astype(np.float32); a = al.astype(np.float32)[..., None] / 255; bg = None
    akt = [e for e in eff if e['fran'] <= t < e['till']]
    for e in akt:
        if e['typ'] in BAK:
            bg = BAK[e['typ']](s if bg is None else bg, t, e, st, topp)
            if e['typ'] != 'ord_bakom': a = np.clip((al.astype(np.float32)[..., None] / 255 - .3) / .6, 0, 1)  # tar bort "spöken" i kanten
    o = s.copy() if bg is None else bg * (1 - a) + fg.astype(np.float32) * a
    for e in akt:
        if e['typ'] in FRAM: FRAM[e['typ']](o, t, e, st)
    return o.clip(0, 255).astype(np.uint8)


# ---------- ljud ----------
def svisch(eff, uttid, D, p):
    sr = 48000; x = np.zeros(int(sr * D) + sr); rng = np.random.default_rng(1)
    def sv(t, d, g):
        n = int(sr * d); F = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / sr); F[(f < 300) | (f > 3500)] = 0
        s = np.fft.irfft(F, n); s *= np.sin(np.pi * np.linspace(0, 1, n) ** .7) ** 2 * g / abs(s).max(); i = max(0, int(t * sr)); x[i:i+n] += s[:len(x) - i]
    def duns(t, f, g):
        k = np.arange(sr // 4) / sr; i = max(0, int(t * sr)); y = g * np.sin(2 * np.pi * f * k * (1 - k)) * np.exp(-k * 22); x[i:i+len(y)] += y[:len(x) - i]
    for e in eff:
        t = uttid(e['fran']); sv(t - .05, .55, .5)
        if e['typ'] in ('skylt', 'bokstaver', 'ord_bakom'): duns(t + .3, 110, .6)
        if 'vand' in e: sv(uttid(e['vand']) - .05, .35, .5); duns(uttid(e['vand']) + .28, 180, .5)
    x = x[:int(sr * D)]; x *= .7 / max(abs(x).max(), 1e-6)
    with wave.open(p, 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((x * 32767).astype('<i2').tobytes())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan'); ap.add_argument('--prov', nargs='+', type=float); ap.add_argument('--arbete', help='mapp för mellanfiler (standard: ~/.cache/reset-effekter)')
    A = ap.parse_args(); P = yaml.safe_load(open(A.plan)); bas = os.path.dirname(os.path.abspath(A.plan)); eff = P['effekter']
    klipp = os.path.join(bas, P['klipp']); ut = os.path.join(bas, P.get('ut', 'effekter.mp4'))
    f = P.get('farger', {}); st = dict(ljus=rgb(f.get('ljus', '#FAF6EE')), mork=rgb(f.get('mork', '#262242')), bak=rgb(f.get('bak', '#D6CEEE')))
    nyckel = hashlib.sha1(f'{os.path.realpath(klipp)}{os.path.getsize(klipp)}{os.path.getmtime(klipp)}'.encode()).hexdigest()[:10]
    arb = os.path.join(A.arbete or CACHE, nyckel); os.makedirs(arb, exist_ok=True); src = f'{arb}/src.mp4'
    if not os.path.exists(f'{arb}/klar'):
        print('Friläggning (ca 0,25 s per bild) …', flush=True)
        kor(['ffmpeg', '-v', 'error', '-y', '-i', klipp, '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1', '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', src])
        frilagg(src, arb)
    sm = las(f'{arb}/alfa.mkv', 'scale=108:192', 'gray', 1, 108, 192); N = len(sm)
    topp = np.convolve(np.pad([np.argmax((x > 128).sum(1) > 6) * 10. for x in sm], 7, 'edge'), np.ones(15) / 15, 'valid')

    start, slut = P.get('start', 0), min(P.get('slut', N / FPS), N / FPS); sak = P.get('slowmotion')
    bryt = sak['fran'] if sak else slut
    TS = [start + i / FPS for i in range(int(round((bryt - start) * FPS)))]
    if sak: n = int(sak['langd'] * FPS); TS += [bryt + i / n * (slut - bryt) for i in range(n)]
    def uttid(t): return t - start if t <= bryt else bryt - start + (t - bryt) * (sak['langd'] / (slut - bryt) if sak else 1)
    for e in eff: e.setdefault('till', slut + 1); forbered(e, st)
    if A.prov: TS = sorted(A.prov)
    provm = os.path.splitext(ut)[0] + '_prov'
    if A.prov: os.makedirs(provm, exist_ok=True)

    def jobb(k, ts):
        i0 = min(int(ts[0] * FPS + 1e-6), N - 1)
        def las_ut(p, pix): return subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'trim=start_frame={i0}', '-f', 'rawvideo', '-pix_fmt', pix, '-'], stdout=subprocess.PIPE)
        R = [(las_ut(src, 'rgb24'), 3), (las_ut(f'{arb}/fgr.mkv', 'rgb24'), 3), (las_ut(f'{arb}/alfa.mkv', 'gray'), 1)]; cur = i0 - 1; B = None
        o = None if A.prov else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', f'{arb}/del{k}.mp4'], stdin=subprocess.PIPE)
        for t in ts:
            while cur < min(int(t * FPS + 1e-6), N - 1):
                ny = [p.stdout.read(W * H * c) for p, c in R]; cur += 1
                if len(ny[2]) < W * H: break
                B = [np.frombuffer(b, np.uint8).reshape((H, W, 3) if c == 3 else (H, W)) for b, (_, c) in zip(ny, R)]
            g = bild(t, *B, topp[cur], eff, st)
            if o: o.stdin.write(g.tobytes())
            else: cv2.imwrite(f'{provm}/{t:06.2f}.jpg', g[..., ::-1])
        for p, _ in R: p.kill()
        if o: o.stdin.close(); assert o.wait() == 0
    K = min(os.cpu_count() or 1, 4, len(TS)); delar = [TS[len(TS) * k // K:len(TS) * (k + 1) // K] for k in range(K)]
    pr = [Process(target=jobb, args=x) for x in enumerate(delar)]
    for p in pr: p.start()
    for p in pr: p.join()
    if any(p.exitcode for p in pr): raise SystemExit('renderingen misslyckades')
    if A.prov: return print('stillbilder i', provm)

    D = len(TS) / FPS; svisch(eff, uttid, D, f'{arb}/fx.wav')
    with open(f'{arb}/lista.txt', 'w') as l: l.writelines(f"file 'del{k}.mp4'\n" for k in range(K))
    har = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', klipp], capture_output=True, text=True).stdout.strip()
    L = P.get('ljud', {}); d1 = bryt - start; fx = f'[1:a]volume={L.get("svisch", .5)},pan=stereo|c0=c0|c1=c0[b]'
    flt = (f'[2:a]volume={L.get("original", 1)},atrim=0:{d1},afade=t=out:st={max(0, d1 - .4):.3f}:d=0.4,aresample=48000,aformat=channel_layouts=stereo[a];{fx};[a][b]amix=inputs=2:duration=longest:normalize=0' if har else f'{fx};[b]anull') + ',loudnorm=I=-16:TP=-1.5,aresample=48000[m]'
    kor(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'{arb}/lista.txt', '-i', f'{arb}/fx.wav'] + (['-ss', str(start), '-i', klipp] if har else []) +
        ['-filter_complex', flt, '-map', '0:v', '-map', '[m]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{D:.3f}', '-movflags', '+faststart', ut])
    print('klar:', ut, f'{D:.1f} s')

if __name__ == '__main__': main()
