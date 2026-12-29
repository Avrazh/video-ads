#!/usr/bin/env python3
"""051 v2 – nya klipp efter CD-runda 1 (v1:s klipp rörs inte). Kör efter v1/importera.py:
python3 ads/051-svenskbiten/v2/importera.py
Kanelbullen (ny): Pexels-foto 6605197 (bulle med pärlsocker rakt ovanifrån), friställd med rembg och lagd på
tefatet i Pexels 5585341 med kontaktskugga, slagskugga och matchat ljus (bulle-lager.png, 2× upplösning).
Övrigt: Pexels 5585341 (koppen ställs fram), 5585330 (handen lyfter koppen), 5585343 (barnbarnet ler)."""
import os, subprocess, tempfile
import numpy as np, cv2
from PIL import Image, ImageEnhance
from rembg import remove, new_session
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FOOT = os.path.join(REPO, 'assets/video/footage')
TMP = tempfile.mkdtemp()
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
def get(url, name):
    p = os.path.join(TMP, name)
    if not os.path.exists(p): subprocess.run(['curl', '-sfL', '-o', p, url], check=True)
    return p
def pexels(i): return get(f'https://www.pexels.com/download/video/{i}/', f'{i}.mp4')

# ---------- bulle-lagret ----------
BUN = os.path.join(HERE, 'bulle-lager.png')
def bun_layer():
    foto = get('https://images.pexels.com/photos/6605197/pexels-photo-6605197.jpeg', 'bun.jpg')
    im = np.array(Image.open(foto).convert('RGB'))[0:1300, 1350:2850]
    pad = 90   # bullen går nästan ut i fotots överkant: fyll på och maska med en ellips
    im = cv2.copyMakeBorder(im, pad, 0, 0, 0, cv2.BORDER_REFLECT_101)
    o = remove(Image.fromarray(im), session=new_session('isnet-general-use'))
    a = np.array(o.getchannel('A')).astype(np.float32) / 255
    ell = np.zeros(a.shape, np.float32)
    cv2.ellipse(ell, (755, 690), (678, 598), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    a = cv2.erode(a * ell, np.ones((7, 7), np.uint8))
    a = cv2.GaussianBlur(a, (0, 0), 4)
    rgb = Image.fromarray(np.array(o)[..., :3])
    rgb = ImageEnhance.Color(rgb).enhance(0.82)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.04)
    f = np.array(rgb).astype(np.float32) * np.array([0.86, 0.83, 0.79], np.float32)   # dämpat, varmt som fatet
    # ljus från nedre vänster (som på fatet) och mörkare kanter så att bullen får volym
    h, w = a.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    f *= (1.0 + 0.11 * ((w / 2 - xx) / w + (yy - h / 2) / h))[..., None]
    dist = cv2.distanceTransform((a > 0.5).astype(np.uint8), cv2.DIST_L2, 5)
    f *= (0.66 + 0.34 * np.clip(dist / 170, 0, 1) ** 0.7)[..., None]
    ys, xs = np.where(a > 0.3)
    box = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    f, a = f[box].clip(0, 255), a[box]
    W = 2 * 418; H = round(a.shape[0] * W / a.shape[1])
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA); a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
    f = cv2.GaussianBlur(f, (0, 0), 0.9) + np.random.default_rng(5).normal(0, 2.2, (H, W, 1))   # samma skärpa/korn som filmen
    size = (2880, 5464)
    cx, cy = 2 * 628, 2 * 668
    x, y = cx - W // 2, cy - H // 2
    out_rgb = np.zeros(size + (3,), np.float32); out_a = np.zeros(size, np.float32)
    def over(col, al):
        nonlocal out_rgb, out_a
        na = al + out_a * (1 - al)
        out_rgb = (np.array(col, np.float32) * al[..., None] + out_rgb * (out_a * (1 - al))[..., None]) / np.maximum(na, 1e-6)[..., None]
        out_a = na
    def shadow(dx, dy, blur, op, col):
        m = np.zeros(size, np.float32); m[y + dy:y + dy + H, x + dx:x + dx + W] = a
        over(col, cv2.GaussianBlur(m, (0, 0), blur) * op)
    shadow(70, -34, 34, 0.40, (78, 62, 46))    # slagskugga mot övre höger, som fatets egen
    shadow(16, 0, 16, 0.45, (66, 48, 32))
    shadow(4, 8, 6, 0.70, (48, 30, 18))        # kontaktskugga
    full = np.zeros(size + (3,), np.float32); fa = np.zeros(size, np.float32)
    full[y:y + H, x:x + W] = f; fa[y:y + H, x:x + W] = a
    na = fa + out_a * (1 - fa)
    out_rgb = (full * fa[..., None] + out_rgb * (out_a * (1 - fa))[..., None]) / np.maximum(na, 1e-6)[..., None]
    Image.fromarray(np.dstack([out_rgb.clip(0, 255), na * 255]).astype(np.uint8), 'RGBA').save(BUN, optimize=True)
bun_layer()

SCALE = 'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1'
ENC = ['-an', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p']
def crop(cx, cy, h, k=1):
    return (f"crop=w=trunc(ih*{h}*9/16/2)*2:h=trunc(ih*{h}/2)*2:x='max(0,min(iw-ow,{cx*k}-ow/2))':"
            f"y='max(0,min(ih-oh,{cy*k}-oh/2))'")
def bulle(name, ss, dur, cx, cy, h, slow=1.0):
    ff('-ss', str(ss), '-t', str(dur), '-i', pexels(5585341), '-loop', '1', '-i', BUN, '-filter_complex',
       f'[0:v]scale=5464:2880:flags=lanczos[b];[b][1:v]overlay=shortest=1,{crop(cx, cy, h, 2)},{SCALE},setpts={slow}*PTS,fps=30',
       *ENC, os.path.join(FOOT, name + '.mp4'))
# koordinater i källans 2732×1440; tefatets mitt ca (625, 670)
bulle('stock-fika-kanelbulle-v2-hand-lamnar', 18.2, 2.0, 640, 720, 1.0, slow=1.5)   # koppen lyfts bort, bullen ligger kvar
bulle('stock-fika-kanelbulle-v2-tat', 19.4, 2.6, 628, 668, 0.70)
bulle('stock-fika-kanelbulle-v2-narbild', 20.0, 2.0, 628, 668, 0.54)

def cut(name, pid, ss, dur, cx, cy=0.5, h=1.0):
    vf = (f"crop=w=trunc(ih*{h}*9/16/2)*2:h=trunc(ih*{h}/2)*2:x='max(0,min(iw-ow,iw*{cx}-ow/2))':"
          f"y='max(0,min(ih-oh,ih*{cy}-oh/2))',{SCALE}")
    ff('-ss', str(ss), '-t', str(dur), '-i', pexels(pid), '-vf', vf, *ENC, os.path.join(FOOT, name + '.mp4'))
cut('stock-fika-mormor-stallar-fram-porslinskopp-v2', 5585341, 25.1, 4.0, 640/2732)   # koppen redan på väg ned
cut('stock-fika-mormors-hand-lyfter-koppen', 5585330, 34.9, 3.1, 0.33)
cut('stock-fika-barnbarnet-ler-langre', 5585343, 1.8, 3.6, 0.655, 0.56, 0.82)
print('klart')
