#!/usr/bin/env python3
"""Effekt: knappen på ullkappan (Pexels 34446322, bildrutan vid 0,5 s) hänger löst i en tråd och gungar.
Knappen klipps ut ur rutan, platsen fylls med tyg från samma kappa och knappen hängs under den.
v2: utan speglat tyg i nederkanten, mjukare tvinnad tråd.
Kör: python3 knapp.py <34446322.mp4>  -> assets/video/footage/stock-wear-knapp-los-tvinnad-trad-v2.mp4
och assets/images/lifestyle/stock-wear-knapp-fast-ullkappa-v2.png (knappen fastsydd, samma utsnitt)"""
import sys, os, subprocess, math, tempfile
import numpy as np, cv2
SRC = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
png = os.path.join(tempfile.mkdtemp(), 'ruta.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.5', '-i', SRC, '-frames:v', '1', png], check=True)
im = cv2.imread(png)
C, AX, ANG = (246, 3254), (160, 106), 12
def ellmask(c, ax, feather):
    m = np.zeros(im.shape[:2], np.float32)
    cv2.ellipse(m, c, ax, ANG, 0, 360, 1.0, -1)
    return cv2.GaussianBlur(m, (0, 0), feather)[..., None] if feather else m[..., None]
# knappen ut
bm = ellmask(C, AX, 2.0)
# tom plats: tyg från samma kappa strax under, ljuset anpassat efter omgivningen
dx, dy = 390, 130
patch = np.roll(np.roll(im, -dy, 0), -dx, 1).astype(np.float32)
hole = ellmask(C, (200, 142), 14)
ring = (ellmask(C, (270, 200), 0) - ellmask(C, (205, 148), 0))[..., 0] > 0.5
low_t = cv2.GaussianBlur(patch, (0, 0), 45)
ringimg = np.where(ring[..., None], im, 0).astype(np.float32)
w = cv2.GaussianBlur(ring.astype(np.float32), (0, 0), 90)[..., None]
low_s = cv2.GaussianBlur(ringimg, (0, 0), 90) / np.maximum(w, 1e-4)
fill = np.clip(patch - low_t + low_s, 0, 255)
base = (im * (1 - hole) + fill * hole).astype(np.uint8)
# trådstumpar där knappen satt
rng = np.random.default_rng(3)
for k in range(9):
    p = (int(C[0] + rng.integers(-24, 24)), int(C[1] + rng.integers(-14, 14)))
    q = (p[0] + int(rng.integers(-22, 22)), p[1] + int(rng.integers(8, 34)))
    cv2.line(base, p, q, (22, 30, 45), 3, cv2.LINE_AA)
X0, Y0, W, H = 0, 2540, 731, 1300   # hela utsnittet inom originalrutan, inget speglat tyg
def frame(t, n):
    # pendel: knappen släpper och gungar på tråden
    a = math.radians(17 * math.exp(-t * 0.55) * math.cos(t * 2 * math.pi / 1.15))
    L = 165 + 14 * (1 - math.exp(-t * 7))
    piv = (C[0] + 6, C[1])
    nc = (piv[0] + 55 + L * math.sin(a), piv[1] + L * math.cos(a))
    M = cv2.getRotationMatrix2D(C, math.degrees(a) * 1.4 - 14, 1.0)
    M[0, 2] += nc[0] - C[0]; M[1, 2] += nc[1] - C[1]
    size = (base.shape[1], base.shape[0])
    col = cv2.warpAffine(im, M, size, flags=cv2.INTER_CUBIC)
    al = cv2.warpAffine(bm, M, size)[..., None]
    sh = np.float32([[1, 0, 38], [0, 1, 52]])
    sha = cv2.GaussianBlur(cv2.warpAffine(al, sh, size), (0, 0), 24)[..., None]
    f = base.astype(np.float32) * (1 - 0.55 * sha)
    f = np.clip(f, 0, 255).astype(np.uint8)
    top = (int(nc[0]), int(nc[1] - 6))
    # mjuk tvinnad tråd: två tunna strängar som slingrar sig om en lätt slak mittlinje
    s = np.linspace(0, 1, 160)[:, None]
    mid = np.array(piv) * (1 - s) + np.array(top) * s
    mid[:, 0] += 26 * np.sin(np.pi * s[:, 0]) * (0.6 + 0.4 * math.sin(a * 3))
    layer = f.copy()
    for ph, colr in ((0, (26, 40, 60)), (math.pi, (48, 68, 96))):
        pts = mid.copy()
        pts[:, 0] += 3.2 * np.sin(s[:, 0] * 2 * math.pi * 7 + ph)
        cv2.polylines(layer, [np.int32(pts)], False, colr, 4, cv2.LINE_AA)
    soft = cv2.GaussianBlur(layer, (0, 0), 0.9)
    tm = cv2.dilate((cv2.absdiff(layer, f).max(2) > 0).astype(np.uint8), np.ones((3, 3), np.uint8))[..., None]
    f = np.where(tm > 0, soft, f)
    f = (f * (1 - al) + col * al).astype(np.uint8)
    for off in (-13, 9):  # stygnet genom knapphålen
        cv2.line(f, (int(nc[0]) + off, int(nc[1]) - 4), (int(nc[0]), int(nc[1]) + 3), (30, 46, 70), 4, cv2.LINE_AA)
    z = 1.0 + 0.05 * n / 100
    cw, ch = int(W / z), int(H / z)
    x0, y0 = X0 + int((W - cw) * 0.25), Y0 + int((H - ch) * 0.55)
    out = cv2.resize(f[y0:y0 + ch, x0:x0 + cw], (1080, 1920), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    g = np.clip((np.arange(1920) - 1560) / 300, 0, 1)[:, None, None]  # mörkare nederkant (under säker yta)
    return (out * (1 - 0.6 * g)).astype(np.uint8)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                      '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', os.path.join(REPO, 'assets/video/footage/stock-wear-knapp-los-tvinnad-trad-v2.mp4')], stdin=subprocess.PIPE)
for n in range(105):
    p.stdin.write(frame(n / 30, n).tobytes())
p.stdin.close(); p.wait()
cv2.imwrite(os.path.join(REPO, 'assets/images/lifestyle/stock-wear-knapp-fast-ullkappa-v2.png'), cv2.resize(im[Y0:Y0 + H, X0:X0 + W], (1080, 1920), interpolation=cv2.INTER_LANCZOS4))
os.remove(png)
