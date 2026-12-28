#!/usr/bin/env python3
"""Nya klipp till 041 v2 (CD runda 1). Klippen från v1 återanvänds i övrigt (v1/importera.py).
Kör: python3 importera.py <mapp med Pexels-originalen <id>.mp4 + 018.mp4> <fri-4k.mp4> <WEAR-foto>
  fri-4k = Drive 1G1BB3KMzdlvBrZyx7Lm6jEc_4KP8kCJV (fri-kvinna-ulltroja-kappa i 4K)
  WEAR-foto = branding/bilder/original, Drive 13EIJcNAVc4usRs2EcGvto5Y16T8rA5P3"""
import os, sys, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FOOT = os.path.join(REPO, 'assets/video/footage')
SRC, FRI, FOTO = sys.argv[1:4]
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
OUT = lambda n: os.path.join(FOOT, n + '.mp4')
ENC = ['-an', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p']
def box(name, pid, ss, t, x, y, w):
    """utsnitt i källans pixlar, 9:16"""
    ff('-ss', str(ss), '-t', str(t), '-i', f'{SRC}/{pid}.mp4', '-vf',
       f'crop={w}:{int(w*16/9)//2*2}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1', *ENC, OUT(name))
# mormors egna händer med nål och grå tråd
box('stock-mormor-hander-nal-gra-trad-narbild', 5585332, 33.6, 1.8, 1200, 300, 900)
box('stock-mormor-hander-nal-gra-trad-sjal', 5585332, 34.9, 1.8, 1350, 160, 1124)
# mormor tätt (oanvända sekunder) och barnbarnet som ler mot mormor
box('stock-mormor-tanker-tatt', 5585332, 8.0, 2.4, 1330, 170, 1000)
box('stock-barnbarn-ler-mot-mormor', 5585343, 2.2, 2.2, 2290, 280, 860)
# mormors händer om barnbarnet
box('stock-mormor-hander-om-barnbarn', 5590933, 12.6, 3.8, 2000, 1236, 520)

# knappen på plats ur höstpromenadens 4K-original (bara de första bildrutorna, där kappan fyller utsnittet)
box('stock-wear-knapp-pa-plats-narbild-v2', 34446322, 0.0, 0.45, 0, 2560, 720)

# ---------- kappan (fritt klipp, 4K) ----------
TARGET = np.array([122.0, 128.0, 131.0])  # ungefär tonen på ullkappan i höstpromenaden (LAB)
def frames(ss, t):
    cap = cv2.VideoCapture(FRI); fps = cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_MSEC, ss * 1000)
    for _ in range(int(round(t * fps))):
        ok, f = cap.read()
        if not ok: break
        yield f
def tone(f):
    """lyft kappans ton mot den grå kappan; vägg, galge och hud lämnas"""
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    # skarp gräns mot vägg och galge; hud (rödare i LAB) undantas
    m = (np.clip((192 - lab[..., 0]) / 10, 0, 1) * (hsv[..., 1] < 85) * (lab[..., 1] < 134)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.5)
    lab[..., 0] += m * (lab[..., 0] * 0.22 + 10)
    for c in (1, 2): lab[..., c] = lab[..., c] * (1 - 0.7 * m) + TARGET[c] * 0.7 * m
    return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
def nails(f):
    """mintgrönt nagellack -> naturlig nagel"""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (65, 45, 125), (105, 255, 255))
    n, lab_, st, _ = cv2.connectedComponentsWithStats(m)  # bara nagelstora fält, inte spräckligt tyg
    m = np.isin(lab_, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 150]).astype(np.uint8) * 255
    m = cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(np.float32) / 255, (0, 0), 2)[..., None]
    v = hsv[..., 2:3].astype(np.float32) / 215
    skin = np.array([122, 138, 186], np.float32) * np.minimum(v, 0.92)
    return np.clip(f * (1 - m) + skin * m, 0, 255).astype(np.uint8)
def writer(name, fps):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(fps), '-i', '-', '-vf', 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1', *ENC, OUT(name)], stdin=subprocess.PIPE)
def clip(name, ss, t, x, y, w, extra=None, slow=1.0):
    h = int(w * 16 / 9)
    p = writer(name, 29.97 / slow)
    for f in frames(ss, t):
        if extra: f = extra(f)
        g = tone(f[y:y + h, x:x + w])
        p.stdin.write(cv2.resize(g, (1080, 1920), interpolation=cv2.INTER_LANCZOS4).tobytes())
    p.stdin.close(); p.wait()
clip('fri-gra-ullkappa-halls-upp-v2', 10.5, 0.8, 1340, 160, 840, extra=nails, slow=1.9)
clip('fri-gra-ullkappa-galge-krok-v2', 12.2, 0.42, 1480, 240, 700, extra=nails, slow=2.1)

# knapparna bruna (samma kulör som i sömnaden), följda med mallmatchning
x0, y0, w = 1440, 1300, 720
src = list(frames(11.6, 0.45))
pos = [((1748, 1893), 43), ((1557, 2274), 41)]  # knapparnas mitt och radie vid 11,6 s
def refine(g, p, tpl):
    win = g[p[1] - 110:p[1] + 110, p[0] - 110:p[0] + 110]
    _, _, _, loc = cv2.minMaxLoc(cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED))
    return (p[0] - 110 + loc[0] + 50, p[1] - 110 + loc[1] + 50)
state = []
g0 = cv2.cvtColor(src[0], cv2.COLOR_BGR2GRAY)
for c, rad in pos:
    state.append([c, rad, g0[c[1] - 50:c[1] + 50, c[0] - 50:c[0] + 50].copy()])
p = writer('fri-gra-ullkappa-bruna-knappar-v2', 29.97 / 3.0)
for f in src:
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    t = tone(f).astype(np.float32)
    for s in state:
        s[0] = refine(g, s[0], s[2]); s[2] = g[s[0][1] - 50:s[0][1] + 50, s[0][0] - 50:s[0][0] + 50].copy()
        m = np.zeros(g.shape, np.float32); cv2.circle(m, s[0], s[1] + 3, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
        brown = (g.astype(np.float32)[..., None] * 1.15 + 18) * np.array([0.42, 0.66, 1.05], np.float32)
        t = t * (1 - m) + np.clip(brown, 0, 255) * m
    h = int(w * 16 / 9)
    p.stdin.write(cv2.resize(t.astype(np.uint8)[y0:y0 + h, x0:x0 + w], (1080, 1920), interpolation=cv2.INTER_LANCZOS4).tobytes())
p.stdin.close(); p.wait()

# ---------- sömnaden: tätare på nålen och knappen, mjukare kant och mer struktur i tyget ----------
def grey(f):
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a, b = cv2.split(lab)
    m = np.clip((52 - L) / 22, 0, 1) * ((f.max(2).astype(int) - f.min(2)) < 30)
    m = cv2.morphologyEx(m.astype(np.float32), cv2.MORPH_OPEN, np.ones((21, 21), np.uint8))
    m[:, 640:] = 0
    m = cv2.GaussianBlur(m, (0, 0), 3.5)
    rng = np.random.default_rng(1)
    tex = cv2.GaussianBlur(rng.normal(0, 1, L.shape).astype(np.float32), (0, 0), 0.8) * 20 + \
          cv2.GaussianBlur(rng.normal(0, 1, L.shape).astype(np.float32), (0, 0), 9) * 55
    shade = cv2.GaussianBlur(m, (0, 0), 30)  # mörkare mot kanten, så att tyget får volym
    L2 = L * (1 - m) + (44 + L * 1.6 + tex + 30 * shade) * m
    return cv2.cvtColor(np.clip(cv2.merge([L2, a * (1 - m) + 128 * m, b * (1 - m) + 128 * m]), 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
cap = cv2.VideoCapture(f'{SRC}/6459958.mp4'); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_MSEC, 17800)
tmpl = None; pos = (518, 918); out = []
for n in range(int(2.0 * fps)):
    ok, f = cap.read()
    if not ok: break
    if tmpl is None: tmpl = f[pos[1] - 40:pos[1] + 40, pos[0] - 40:pos[0] + 40].copy()
    else:
        win = f[pos[1] - 80:pos[1] + 80, pos[0] - 80:pos[0] + 80]
        _, _, _, loc = cv2.minMaxLoc(cv2.matchTemplate(win, tmpl, cv2.TM_CCOEFF_NORMED))
        pos = (pos[0] - 40 + loc[0], pos[1] - 40 + loc[1])
    g = grey(f)
    m = np.zeros(f.shape[:2], np.float32); cv2.ellipse(m, (pos[0], pos[1] + 5), (33, 31), 0, 0, 360, 1.0, -1)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    light = ((hsv[..., 2] > 95) & (hsv[..., 1] < 90)).astype(np.float32)
    m = cv2.GaussianBlur(m * light, (0, 0), 1.5)[..., None]
    g = (g * (1 - m) + f.astype(np.float32) * np.array([0.14, 0.21, 0.32], np.float32) * m).astype(np.uint8)
    out.append(g[470:1323, 290:770])
p = writer('stock-hander-syr-knapp-gratt-tyg-tatt-v2', fps)
for f in out: p.stdin.write(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LANCZOS4).tobytes())
p.stdin.close(); p.wait()

# ---------- flaskan i handen: helbild utan ram, flyttad 170 px upp så att texten får plats under etiketten ----------
ff('-ss', '0.9', '-t', '3.8', '-i', f'{SRC}/018.mp4', '-vf',
   'scale=1080:1920,crop=1080:1750:0:170,pad=1080:1920:0:0,fillborders=bottom=170:mode=mirror,setsar=1', *ENC, OUT('avraz-wear-flaska-hand-helbild-018-v2'))

# ---------- slutbilden: Avraz riktiga foto av WEAR på en puff (väggen och tyget förlängda i kanterna) ----------
from PIL import Image, ImageOps
im = cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open(FOTO)).convert('RGB')), cv2.COLOR_RGB2BGR)
s = 0.70
sm = cv2.resize(im, (int(im.shape[1] * s * 1080 / im.shape[1]), int(im.shape[0] * s * 1080 / im.shape[1])), interpolation=cv2.INTER_AREA)
h, w = sm.shape[:2]
# flaskan i fotot (1080x1920-skala): topp ca 212, botten ca 1610, mitt ca 550
top = 272 - int(212 * s); left = 540 - int(550 * s)
def pad(img, n, axis, start):
    """förläng med ett smalt kantband speglat fram och tillbaka (vägg och tyg, aldrig flaskan)"""
    band = img.take(range(0, 90) if start else range(img.shape[axis] - 90, img.shape[axis]), axis)
    parts, have = [], 0
    while have < n:
        band = np.flip(band, axis); parts.append(band); have += 90
    ext = np.concatenate(parts, axis)
    ext = ext.take(range(n), axis)
    return np.concatenate([np.flip(ext, axis), img] if start else [img, ext], axis)
canvas = pad(sm, top, 0, True)
canvas = pad(canvas, left, 1, True)
canvas = pad(canvas, 1080 - left - w, 1, False)
canvas = pad(canvas, 1920 - canvas.shape[0], 0, False)
cv2.imwrite(os.path.join(REPO, 'assets/images/lifestyle/avraz-wear-flaska-pa-puff-slutbild.png'), canvas[:1920])
