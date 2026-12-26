#!/usr/bin/env python3
"""040 v2, "sen slängs den": astronauten slänger tröjan ut ur bild (build/kast.mp4).
Alla lager kommer ur AI-klippet ai-wear-astronaut-troja-rymden.mp4: kast/bakgrund.jpg (ren modul, sammansatt ur flera bildrutor;
jorden i fönstret ur 9 s), kast/troja.png (tröjan ur 0 s, frilagd med rembg), kast/astronaut.png (arm och kropp ur 2,5 s, x från 560).
"""
import os, subprocess
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K = lambda f: os.path.join(HERE, 'kast', f)
W, H, FPS, DUR = 1080, 1920, 30, 1.4
bg = cv2.imread(K('bakgrund.jpg')).astype(np.float32)
sw = cv2.imread(K('troja.png'), cv2.IMREAD_UNCHANGED).astype(np.float32)
ast = np.zeros((H, W, 4), np.float32)
ast[:, 560:] = cv2.imread(K('astronaut.png'), cv2.IMREAD_UNCHANGED)
sw[:, :, :3] *= sw[:, :, 3:] / 255.0      # förmultiplicerad alfa
ast[:, :, :3] *= ast[:, :, 3:] / 255.0
xx = np.arange(W, dtype=np.float32)[None, :, None]
arm = ast * np.clip((1030 - xx) / 25, 0, 1)        # armen rör sig
body = ast * np.clip((xx - 985) / 25, 0, 1)        # kroppen står still
PIVOT = (1015.0, 1075.0)      # axeln
HAND = np.array([635.0, 1115.0])
SCALE = 0.68
sh, sw_w = sw.shape[:2]
GRIP = np.array([sw_w * 0.76, sh * 0.10])          # tröjans axel ligger i handen
smooth = lambda x: float(np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)))
def arm_angle(t):   # grader, positivt = moturs (handen nedåt), negativt = handen uppåt
    if t < 0.26: return 9 * smooth(t / 0.26)
    if t < 0.46: return 9 - 27 * smooth((t - 0.26) / 0.20)
    return -18 + 7 * smooth((t - 0.46) / 0.35)
def rot(p, deg):
    m = cv2.getRotationMatrix2D(PIVOT, deg, 1.0)
    return m @ np.array([p[0], p[1], 1.0])
REL = 0.38
def sweater(t):
    """(mittpunkt, vinkel, skala, hoptryckning i x)"""
    def held(u):
        ang = 6 * np.sin(u * 9) - arm_angle(u) * 0.8
        m = cv2.getRotationMatrix2D((0, 0), ang, SCALE)[:, :2]
        return rot(HAND, arm_angle(u)) + m @ (np.array([sw_w / 2, sh / 2]) - GRIP), ang
    if t <= REL:
        c, ang = held(t)
        return c, ang, SCALE, 1.0
    c0, a0 = held(REL)
    u = (t - REL) / 0.55
    p = u * 0.55 + u * u * 0.45
    c = c0 + (np.array([-520.0, 520.0]) - c0) * p + np.array([0, -200.0 * np.sin(np.pi * min(u, 1) * 0.8)])
    return c, a0 + 390 * u, SCALE * (1 - 0.25 * min(u, 1)), 1 - 0.45 * abs(np.sin(np.pi * u * 1.3))
def over(dst, src):
    return src[:, :, :3] + dst * (1 - src[:, :, 3:] / 255.0)
def frame(t):
    c, ang, s, squash = sweater(t)
    m = cv2.getRotationMatrix2D((0, 0), ang, s)[:, :2] @ np.diag([squash, 1.0])
    M = np.hstack([m, (c - m @ np.array([sw_w / 2, sh / 2]))[:, None]])
    out = over(bg, cv2.warpAffine(sw, M, (W, H), flags=cv2.INTER_LINEAR))
    A = cv2.getRotationMatrix2D(PIVOT, arm_angle(t), 1.0)
    out = over(out, cv2.warpAffine(arm, A, (W, H), flags=cv2.INTER_LINEAR))
    return over(out, body)
os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', os.path.join(HERE, 'build', 'kast.mp4')], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    acc = sum(frame(max(0.0, i / FPS + k / (FPS * 10))) for k in range(5)) / 5     # rörelseoskärpa
    p.stdin.write(np.clip(acc, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
