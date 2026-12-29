#!/usr/bin/env python3
"""051 – importerar klippen till assets/video/footage (1080×1920). Körs en gång; make.py använder resultatet.
Pexels 5585330/333/340/341/344 (cottonbro, samma fotografering: mormor och ung kvinna vid tebordet).
Kanelbullen: urklippt ur Pexels-foto 31762658 och lagd på fatet i 5585341 (bulle-lager.png, 2732×1440).
HOME-etiketten i AI-klippet (lila = gammal färg) färgas om till grön. Flaskan till slutbilden friläggs.
Kör: python3 ads/051-svenskbiten/v1/importera.py"""
import os, subprocess, tempfile
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FOOT = os.path.join(REPO, 'assets/video/footage')
TMP = tempfile.mkdtemp()
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
def pexels(i):
    p = os.path.join(TMP, f'{i}.mp4')
    if not os.path.exists(p):
        subprocess.run(['curl', '-sL', '-o', p, f'https://www.pexels.com/download/video/{i}/'], check=True)
    return p
def cut(name, pid, ss, dur, cx, cy=0.5, h=1.0, overlay=None):
    crop = f"crop=w=trunc(ih*{h}*9/16/2)*2:h=trunc(ih*{h}/2)*2:x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))'"
    scale = 'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1'
    out = os.path.join(FOOT, name + '.mp4')
    enc = ['-an', '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-pix_fmt', 'yuv420p', out]
    if overlay:
        ff('-ss', str(ss), '-t', str(dur), '-i', pexels(pid), '-loop', '1', '-i', overlay,
           '-filter_complex', f'[0:v][1:v]overlay=shortest=1,{crop},{scale}', *enc)
    else:
        vf = scale if pid in (5585338, 5585344) else f'{crop},{scale}'
        ff('-ss', str(ss), '-t', str(dur), '-i', pexels(pid), '-vf', vf, *enc)
BUN = os.path.join(HERE, 'bulle-lager.png')
# kanelbullen på fatet: mittpunkt ca (590, 610) av 2732×1440
cut('stock-fika-kanelbulle-pa-fat-tat', 5585341, 18.6, 3.4, 590/2732, 610/1440, 0.64, BUN)
# hela fatet med handen och koppen som lämnar bullen: 1500×1440 av liggande bilden, på suddig bakgrund
ff('-ss', '18.55', '-t', '2.8', '-i', pexels(5585341), '-loop', '1', '-i', BUN, '-filter_complex',
   '[0:v][1:v]overlay=shortest=1,crop=1500:1440:220:0,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=36,eq=brightness=-0.08[bg];'
   '[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1', '-an', '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p',
   os.path.join(FOOT, 'stock-fika-kanelbulle-pa-fat-hand-lamnar.mp4'))
cut('stock-fika-kanelbulle-sockret-narbild', 5585341, 19.2, 2.4, 590/2732, 580/1440, 0.46, BUN)
cut('stock-fika-mormor-stallar-fram-porslinskopp', 5585341, 24.3, 4.0, 640/2732)
cut('stock-fika-ung-kvinna-tittar-ner-vid-bordet', 5585338, 12.0, 3.2, 0.5)
cut('stock-fika-mormor-och-barnbarn-vid-fonstret', 5585344, 2.0, 3.6, 0.5)
cut('stock-fika-mormor-tittar-over-glasogonen', 5585333, 1.0, 3.2, 0.455)
cut('stock-fika-mormor-forklarar-narbild', 5585340, 35.0, 2.6, 0.37)
cut('stock-fika-ung-kvinna-ler-mot-mormor', 5585340, 47.0, 2.6, 0.74)
cut('stock-fika-mormors-hand-vid-tekoppen', 5585330, 31.6, 2.4, 0.33)
cut('stock-fika-ung-kvinna-dricker-te', 5585338, 16.2, 2.6, 0.5)
cut('stock-fika-mormor-och-barnbarn-kopp-vid-fonstret', 5585344, 23.0, 2.6, 0.5)

# HOME-etiketten lila → grön (bara soffdelen, 0–4 s)
def recolor():
    src = os.path.join(FOOT, 'ai-home-hand-sprayar-soffa-och-sang.mp4')
    d = os.path.join(TMP, 'f'); os.makedirs(d, exist_ok=True)
    ff('-t', '3.9', '-i', src, os.path.join(d, '%04d.png'))
    for n in sorted(os.listdir(d)):
        im = cv2.imread(os.path.join(d, n))
        hsv = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2HSV)
        H, S, V = cv2.split(hsv)
        # etiketten är blekt rosalila (nyans ca 345–360°, mättnad ca 0,19); hud är 10–25° och mättnad ca 0,5
        m = (((H > 285) | (H < 7)) & (S > 0.06) & (S < 0.36) & (V > 0.2)).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        cnt, lab, st, _ = cv2.connectedComponentsWithStats(m)
        keep = np.isin(lab, [i for i in range(1, cnt) if st[i, cv2.CC_STAT_AREA] > 1500]).astype(np.uint8)
        keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        a = cv2.GaussianBlur((keep.astype(bool) & ((H > 260) | (H < 11)) & (S < 0.42) & (S > 0.03)).astype(np.float32), (5, 5), 0)[..., None]
        g = cv2.merge([np.full_like(H, 88), np.clip(S * 1.15, 0, 1), V])
        g = cv2.cvtColor(g, cv2.COLOR_HSV2BGR)
        out = im / 255 * (1 - a) + g * a
        cv2.imwrite(os.path.join(d, n), (out * 255).clip(0, 255).astype(np.uint8))
    ff('-framerate', '24', '-i', os.path.join(d, '%04d.png'), '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p',
       os.path.join(FOOT, 'ai-home-hand-sprayar-soffa-gron-etikett.mp4'))
recolor()

# flaskan till slutbilden
from rembg import remove, new_session
im = Image.open(os.path.join(REPO, 'assets/images/lifestyle/ai-home-flaska-i-handen-gron.jpg')).convert('RGB')
big = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
o = remove(big, session=new_session('isnet-general-use'))
a = np.array(o.getchannel('A'))
from PIL import ImageDraw
m = Image.new('L', big.size, 0)
# flaskans kontur (pump + rundad botten) – tar bort handen
ImageDraw.Draw(m).rounded_rectangle([152*3, 190*3, 333*3, 683*3], radius=22*3, fill=255)
ImageDraw.Draw(m).rounded_rectangle([175*3, 25*3, 304*3, 215*3], radius=8*3, fill=255)
a = np.minimum(a, np.array(m))
o.putalpha(Image.fromarray(a))
# handens hudton syns genom flaskans botten – dämpa färgen där
rgb = np.array(o).astype(float); y0 = 640 * 3
grey = rgb[y0:, :, :3].mean(axis=2, keepdims=True)
rgb[y0:, :, :3] = grey + (rgb[y0:, :, :3] - grey) * 0.3
o = Image.fromarray(rgb.astype(np.uint8), 'RGBA')
o.crop(o.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()).save(os.path.join(REPO, 'assets/images/packshots/ai-home-flaska-gron-frilagd.png'))
print('klart')
