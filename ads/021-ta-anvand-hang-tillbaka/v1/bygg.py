"""021 v1 – minimalistisk loop: framåt (han tar tröjan) -> tom ställning med Reset-loggan -> baklänges (han hänger tillbaka den).
Ingen röst, ingen text utom loggan. Kör: python3 ads/021-ta-anvand-hang-tillbaka/v1/bygg.py"""
import os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../../..'
SRC = f'{ROOT}/assets/video/footage/stock-man-tar-troja-fran-kladstallning.mp4'
LOGO = f'{ROOT}/assets/brand/logo/reset-logo-vit-fran-v1.png'
FONT = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
OUT = f'{ROOT}/ads/021-ta-anvand-hang-tillbaka/v1/reset-021-v1.mp4'
W, H, INK = 1080, 1920, (34, 34, 36)
START, END = 3.0, 9.6            # tröjan hänger -> han tar den -> tom ställning
FWD, REV, HOLD = 1.15, 1.35, 2.6 # hastighet framåt, baklänges (spola tillbaka), tid för loggan

# Overlay: mörk logga + rad under, ovanför ställningen
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
lg = Image.open(LOGO).convert('RGBA'); s = W * 0.44 / lg.width
lg = lg.resize((int(lg.width * s), int(lg.height * s)), Image.LANCZOS)
dark = Image.new('RGBA', lg.size, INK + (255,)); dark.putalpha(lg.getchannel('A'))
y = int(H * 0.17); ov.alpha_composite(dark, ((W - lg.width) // 2, y))
d = ImageDraw.Draw(ov); f = ImageFont.truetype(FONT, 46)
d.text((W / 2, y + lg.height + 50), 'Ta. Använd. Häng tillbaka.', font=f, fill=INK + (255,), anchor='ma')
d.text((W / 2, int(H * 0.935)), 'resetlabs.se', font=ImageFont.truetype(FONT, 34), fill=(90, 90, 92, 255), anchor='ma')
tmp = tempfile.mkdtemp(); ovp = os.path.join(tmp, 'ov.png'); ov.save(ovp)

fc = (f"[0:v]trim={START}:{END},setpts=(PTS-STARTPTS)/{FWD}[f];"
      f"[0:v]trim={END-0.08}:{END},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={HOLD}[e];"
      f"[1:v]format=rgba,fade=t=in:st=0.25:d=0.45:alpha=1,fade=t=out:st={HOLD-0.45}:d=0.35:alpha=1[o];"
      f"[e][o]overlay=0:0:shortest=1[c];"
      f"[0:v]trim={START}:{END},setpts=PTS-STARTPTS,reverse,setpts=PTS/{REV}[r];"
      f"[f][c][r]concat=n=3:v=1:a=0,fps=25,format=yuv420p[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-loop', '1', '-t', str(HOLD + 0.1), '-i', ovp,
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-filter_complex', fc, '-map', '[v]', '-map', '2:a',
                '-shortest', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-movflags', '+faststart', OUT], check=True)
print(OUT)
