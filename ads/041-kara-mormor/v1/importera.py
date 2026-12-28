#!/usr/bin/env python3
"""Import av klippen till 041 v1 (dokumentation och återskapning).
Kör: python3 importera.py <mapp med Pexels-originalen <id>.mp4>  (018.mp4 = Drive 1T5GKMQbzbxqdDSmXouVRqlDIyrVL0_xf).
Slutbildens flaska (assets/images/packshots/avraz-wear-flaska-frilagd.png): Avraz foto 20260913_175338.jpg i
branding/bilder/original (Drive 16hNpnXuN8ccoR0uwo3FLMo3h8DGiazcT), frilagt med rembg och beskuret till flaskan."""
import os, sys, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FOOT = os.path.join(REPO, 'assets/video/footage')
SRC = sys.argv[1]
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
OUT = lambda n: os.path.join(FOOT, n + '.mp4')
ENC = ['-an', '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p']
def land(name, pid, ss, t, cx, zoom=1.0, cy=0.5):
    """liggande -> 9:16, cx/cy = beskärningens mitt, zoom > 1 = tätare"""
    vf = (f"crop=w=trunc(ih*9/16/{zoom}/2)*2:h=trunc(ih/{zoom}/2)*2:x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))',"
          "scale=1080:1920:flags=lanczos,setsar=1")
    ff('-ss', str(ss), '-t', str(t), '-i', f'{SRC}/{pid}.mp4', '-vf', vf, *ENC, OUT(name))
# höstpromenaden (hela)
ff('-i', f'{SRC}/34446322.mp4', '-vf', 'scale=1080:1920:flags=lanczos,setsar=1', *ENC, OUT('stock-wear-gra-ullkappa-knapp-hostpromenad'))
# mormor
land('stock-mormor-glasogon-tittar-ner', 5585332, 3.6, 2.6, 0.47, 1.12, 0.45)
land('stock-mormor-ler-mot-kameran', 5585332, 15.2, 2.6, 0.49, 1.12, 0.45)
land('stock-mormor-kramar-barnbarn-vid-stugan', 5590933, 0.6, 3.0, 0.47)
land('stock-mormor-kramar-barnbarn-narbild', 5590933, 7.6, 4.0, 0.51, 1.15, 0.45)
land('stock-mormor-berattar-vid-tebordet', 5585343, 14.0, 3.2, 0.33, 1.25, 0.47)
land('stock-barnbarn-dricker-kaffe-med-mormor', 5585343, 36.0, 3.2, 0.61, 1.0)
land('stock-trad-i-nalen-hander', 8526768, 1.0, 1.6, 0.61, 1.25, 0.55)
land('stock-nal-och-trad-dras-hander', 8526768, 12.6, 2.2, 0.53, 1.0)
# utomhusgalgen
ff('-ss', '4.9', '-t', '2.4', '-i', f'{SRC}/6843843.mp4', '-vf',
   'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,crop=900:1600:100:200,scale=1080:1920:flags=lanczos,setsar=1', *ENC, OUT('stock-gratt-plagg-hangs-ut-pa-galge-ute'))
# grå ullkappa på galge (fritt klipp i biblioteket)
for name, ss, c in (('fri-gra-ullkappa-lyfts-pa-galge', 10.3, '640:1138:440:130'), ('fri-gra-ullkappa-pa-galge-hand', 11.3, '600:1066:480:200')):
    ff('-ss', str(ss), '-t', '1.8', '-i', os.path.join(FOOT, 'fri-kvinna-ulltroja-kappa.mp4'), '-vf', f'crop={c},scale=1080:1920:flags=lanczos,setsar=1', *ENC, OUT(name))
# flaskan framför kläderna (Avraz egen)
ff('-ss', '0.7', '-t', '4.0', '-i', f'{SRC}/018.mp4', '-filter_complex', '[0:v]split[a][b];[a]scale=1080:1920,gblur=sigma=30,eq=brightness=-0.06[bg];'
   '[b]scale=864:1536[fg];[bg][fg]overlay=108:40,setsar=1', *ENC, OUT('avraz-wear-produkt-narbild-gra-kavaj-20261225-018'))
# sömnaden: svart tyg lyfts till grått och knappen görs mörkbrun, så att det stämmer med kappan
def grey(f):
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a, b = cv2.split(lab)
    m = np.clip((52 - L) / 22, 0, 1) * ((f.max(2).astype(int) - f.min(2)) < 30)
    m = cv2.morphologyEx(m.astype(np.float32), cv2.MORPH_OPEN, np.ones((21, 21), np.uint8))  # bort med småfläckar i träet
    m[:, 640:] = 0  # till höger finns bara bord och skugga, inget av plagget
    m = cv2.GaussianBlur(m, (0, 0), 2.0)
    tex = cv2.GaussianBlur(np.random.default_rng(1).normal(0, 1, L.shape).astype(np.float32), (0, 0), 1.2) * 14
    L2 = L * (1 - m) + (56 + L * 1.5 + tex) * m
    return cv2.cvtColor(np.clip(cv2.merge([L2, a * (1 - m) + 128 * m, b * (1 - m) + 128 * m]), 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
cap = cv2.VideoCapture(f'{SRC}/6459958.mp4'); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_MSEC, 17800)
tmpl = None; pos = (518, 918); frames = []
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
    light = ((hsv[..., 2] > 95) & (hsv[..., 1] < 90)).astype(np.float32)  # den ljusa knappen, inte fingrarna
    m = cv2.GaussianBlur(m * light, (0, 0), 1.5)[..., None]
    brown = f.astype(np.float32) * np.array([0.14, 0.21, 0.32], np.float32)
    g = (g * (1 - m) + brown * m).astype(np.uint8)
    frames.append(g[330:1610, 250:970])
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '720x1280', '-r', str(fps), '-i', '-',
                      '-vf', 'scale=1080:1920:flags=lanczos', *ENC, OUT('stock-hander-syr-knapp-pa-gratt-tyg')], stdin=subprocess.PIPE)
for f in frames: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
