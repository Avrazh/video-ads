"""021 v3 – inga baklängessteg: hård klipp till honom vid ställningen, bara handrörelsen baklänges (han hänger upp tröjan), sedan övertoning till tröjan ensam. Loggan kvar till slutet. minimalistisk loop: framåt (han tar tröjan) -> tom ställning med Reset-loggan -> baklänges (han hänger tillbaka den).
Ingen röst, ingen text utom loggan. Kör: python3 ads/021-ta-anvand-hang-tillbaka/v1/bygg.py"""
import os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../../..'
SRC = f'{ROOT}/assets/video/footage/stock-man-tar-troja-fran-kladstallning.mp4'
LOGO = f'{ROOT}/assets/brand/logo/reset-logo-vit-fran-v1.png'
FONT = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
OUT = f'{ROOT}/ads/021-ta-anvand-hang-tillbaka/v3/reset-021-v3.mp4'
W, H, INK = 1080, 1920, (34, 34, 36)
START, END = 3.0, 9.6            # tröjan hänger -> han tar den -> tom ställning
FWD, HOLD = 1.15, 2.4             # hastighet framåt, tid för loggan på tom ställning
HANG = (5.3, 7.6)                # han står still och håller tröjan – baklänges = han hänger upp den
ALONE, XF = 3.0, 0.5              # tröjan ensam (lika långt som loopens början), övertoning

# Overlay: mörk logga + rad under, ovanför ställningen
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
lg = Image.open(LOGO).convert('RGBA'); s = W * 0.44 / lg.width
lg = lg.resize((int(lg.width * s), int(lg.height * s)), Image.LANCZOS)
dark = Image.new('RGBA', lg.size, INK + (255,)); dark.putalpha(lg.getchannel('A'))
y = int(H * 0.09); ov.alpha_composite(dark, ((W - lg.width) // 2, y))
d = ImageDraw.Draw(ov); f = ImageFont.truetype(FONT, 46)
d.text((W / 2, y + lg.height + 50), 'Ta. Använd. Häng tillbaka.', font=f, fill=INK + (255,), anchor='ma')
d.text((W / 2, int(H * 0.935)), 'resetlabs.se', font=ImageFont.truetype(FONT, 34), fill=(90, 90, 92, 255), anchor='ma')
tmp = tempfile.mkdtemp(); ovp = os.path.join(tmp, 'ov.png'); ov.save(ovp)

hang = HANG[1] - HANG[0]
fc = (f"[0:v]trim={START}:{END},setpts=(PTS-STARTPTS)/{FWD}[f];"
      f"[0:v]trim={END-0.08}:{END},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={HOLD}[e];"
      f"[0:v]trim={HANG[0]}:{HANG[1]},setpts=PTS-STARTPTS,reverse,fps=25[r];"              # hänger upp tröjan
      f"[0:v]trim=0.3:{0.3+ALONE},setpts=PTS-STARTPTS,fps=25[a];"                          # tröjan ensam
      f"[r][a]xfade=transition=fade:duration={XF}:offset={hang-XF}[ra];"                   # han "går" – mjuk övertoning
      f"[e][ra]concat=n=2:v=1:a=0[er];"
      f"[1:v]format=rgba,fade=t=in:st=0.25:d=0.45:alpha=1[o];"                              # loggan tonas in och ligger kvar
      f"[er][o]overlay=0:0:shortest=1[c];"
      f"[f][c]concat=n=2:v=1:a=0,fps=25,format=yuv420p[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-loop', '1', '-t', '30', '-i', ovp,
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-filter_complex', fc, '-map', '[v]', '-map', '2:a',
                '-shortest', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-movflags', '+faststart', OUT], check=True)
print(OUT)
