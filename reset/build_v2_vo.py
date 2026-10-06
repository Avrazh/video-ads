import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; SRC = os.path.join(V, 'ad.mp4'); OUT = sys.argv[2]; B = sys.argv[3]
W, H = 1080, 1920
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
SEMI = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
REG = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'

# Logo: white-on-black crop from the original end card, luminance -> alpha
end = Image.open(os.path.join(V, 'endfull.png')).convert('RGB')
lg = end.crop((250, 390, 830, 562)).convert('L')
logo = Image.new('RGBA', lg.size, (255, 255, 255, 0)); logo.putalpha(lg.point(lambda v: min(255, int(v * 1.15))))
pack = end.crop((0, 600, 1080, 1320))

def wrap(d, text, font, maxw):
    if '\n' in text: return text.split('\n')
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def overlay(text, path, size=78):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    small = logo.resize((200, int(200 * logo.height / logo.width)), Image.LANCZOS)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); a = small.getchannel('A').point(lambda v: int(v * 0.7))
    sh.paste((0, 0, 0, 255), ((W - small.width) // 2 + 2, 253), a); sh = sh.filter(ImageFilter.GaussianBlur(6))
    im.alpha_composite(sh); im.alpha_composite(sh); im.alpha_composite(small, ((W - small.width) // 2, 250))
    if text:
        f = ImageFont.truetype(BOLD, size)
        lines = wrap(d, text, f, 860); lh = int(size * 1.22)
        tw = max(d.textlength(l, font=f) for l in lines); th = lh * len(lines)
        y0 = 520; pad = 34
        d.rounded_rectangle(((W - tw) / 2 - pad, y0 - pad + 4, (W + tw) / 2 + pad, y0 + th + pad - 8), 28, fill=(0, 0, 0, 150))
        for i, l in enumerate(lines):
            d.text((W / 2, y0 + i * lh), l, font=f, fill='white', anchor='ma')
    im.save(path)

def endcard(path):
    bg = pack.resize((int(1920 * 1.5), 1920), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, 0, (bg.width + W) // 2, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (14, 14, 16)), 0.62).convert('RGBA')
    d = ImageDraw.Draw(bg)
    big = logo.resize((560, int(560 * logo.height / logo.width)), Image.LANCZOS)
    bg.alpha_composite(big, ((W - big.width) // 2, 230))
    p = pack.resize((1080, 720)); bg.paste(p, (0, 420))
    f1 = ImageFont.truetype(BOLD, 74); f2 = ImageFont.truetype(SEMI, 56); f3 = ImageFont.truetype(BOLD, 50); f4 = ImageFont.truetype(REG, 36)
    d.text((W / 2, 1185), "Don't wash. Just reset.", font=f1, fill='white', anchor='ma')
    d.text((W / 2, 1290), 'MOVE + WEAR + NIGHT  ·  449 kr', font=f2, fill=(235, 235, 235), anchor='ma')
    bw, bh, by = 620, 110, 1390
    d.rounded_rectangle(((W - bw) / 2, by, (W + bw) / 2, by + bh), 55, fill='white')
    d.text((W / 2, by + bh / 2), 'Shoppa på resetlabs.se', font=f3, fill=(14, 14, 16), anchor='mm')
    d.text((W / 2, by + bh + 40), 'Made in Sweden', font=f4, fill=(200, 200, 200), anchor='ma')
    bg.convert('RGB').save(path)

# (src_start, src_dur, out_dur, text, crop, blur boxes) – out_dur follows the voiceover phrases
FULL = 'scale=1080:1920'
SEGS = [
    (0.00, 1.55, 1.55, 'Du tvättar\nbort pengar.', None, []),
    (3.10, 0.95, 0.95, 'El.', 'crop=750:1333:165:450', [(540, 670, 240, 60), (180, 890, 400, 360), (740, 740, 120, 120)]),
    (4.10, 0.88, 1.06, 'Vatten.', None, []),
    (5.00, 0.97, 1.29, 'Tvättmedel.', 'crop=608:1080:150:300', []),
    (6.00, 1.00, 1.00, '…och plaggen slits ut.', None, [(380, 80, 320, 90)]),
    (7.45, 0.84, 0.84, '…och plaggen slits ut.', None, []),
    (14.92, 1.40, 2.79, 'Men de flesta kläder\när inte smutsiga.', None, []),
    (11.92, 1.45, 1.45, 'De luktar bara.', None, [(330, 380, 260, 80)]),
    (10.04, 1.84, 2.93, 'Spraya.\nLukten är borta.', None, []),
    (13.42, 1.47, 2.50, 'Ingen tvätt.\nIngen torkning.', None, []),
    (16.34, 1.68, 2.99, "Don't wash.\nJust reset.", None, []),
]
END_DUR = 4.65
parts = []
for i, (ss, sdur, odur, text, crop, blurs) in enumerate(SEGS):
    ov = os.path.join(B, f'ov{i}.png'); overlay(text, ov)
    fl = []; cur = '0:v'
    for j, (x, y, w, h) in enumerate(blurs):
        fl.append(f'[{cur}]split[a{j}][b{j}];[b{j}]crop={w}:{h}:{x}:{y},boxblur=lr=14:lp=3:cr=7:cp=3[bb{j}];[a{j}][bb{j}]overlay={x}:{y}[m{j}]'); cur = f'm{j}'
    fl.append(f'[{cur}]{crop + "," if crop else ""}{FULL},setsar=1,setpts=PTS*{odur / sdur:.4f},fps=30,trim=duration={odur},format=yuv420p[v0];[v0][1:v]overlay=0:0,format=yuv420p[v]')
    out = os.path.join(B, f'p{i}.mp4'); parts.append(out)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(sdur + 0.1), '-i', SRC, '-loop', '1', '-i', ov,
                    '-filter_complex', ';'.join(fl), '-map', '[v]', '-an', '-t', str(odur), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', out], check=True)
ec = os.path.join(B, 'end.png'); endcard(ec)
out = os.path.join(B, 'pend.mp4'); parts.append(out)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', str(END_DUR), '-i', ec, '-vf',
                "zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p",
                '-c:v', 'libx264', '-crf', '18', out], check=True)
lst = os.path.join(B, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
VO = sys.argv[4]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', VO,
                '-filter_complex', '[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,pan=stereo|c0=c0|c1=c0,apad[a]',
                '-map', '0:v', '-map', '[a]', '-shortest', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
print('ok')
