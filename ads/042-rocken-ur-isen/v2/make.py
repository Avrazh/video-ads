#!/usr/bin/env python3
"""042 v2 (CD video runda 1) – "Den här rocken är 5 300 år gammal" (WEAR). Peters röst (eleven_v4, speed 1,2, bara kortare pauser).
Avraz Ötzi-bilder (rekonstruktionen märkt "Rekonstruktion"), pyramider, glaciär, tröja, tvättmaskin, Wear.
Klippen följer fraserna, text i bild ordagrant. Bara röst.
Kör: python3 ads/042-rocken-ur-isen/v2/make.py && tools/hyperframes/render.sh ads/042-rocken-ur-isen/v2
"""
import os, subprocess
from PIL import Image, ImageFilter, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
IMG = os.path.join(REPO, 'assets/images/lifestyle')
VO = os.path.join(REPO, 'assets/audio/voiceover/reset-042-v1-peter-v4.mp3')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

# ---- röst: fraser ur silencedetect (-35 dB, 0,2 s) på den valda tagningen ----
PHR = [(0.0, 3.64), (4.03, 5.64), (6.16, 9.15), (9.56, 11.06), (11.43, 14.47), (14.97, 17.35),
       (17.72, 20.25), (20.47, 22.63), (22.96, 25.59), (25.91, 28.53), (28.85, 30.48)]
GAP = [0.18, 0.24, 0.16, 0.14, 0.18, 0.2, 0.12, 0.18, 0.16, 0.16]   # paus efter fras i
AT, parts, t = [], [], 0.0
for i, (a, b) in enumerate(PHR):
    a0 = max(0.0, a - 0.03); b0 = b + 0.05
    AT.append(q(t)); parts.append((q(t), a0, b0 - a0))
    if i < len(GAP): t = q(t) + (b - a0) + GAP[i]
DUR = q(AT[-1] + 2.5)
ins, fc = [], []
for i, (st, a0, d) in enumerate(parts):
    ins += ['-ss', f'{a0:.3f}', '-t', f'{d:.3f}', '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

# ---- stillbilder ----
def rek():   # rekonstruktionen: hela figuren, beskuren till 9:16
    im = Image.open(os.path.join(IMG, 'avraz-otzi-rekonstruktion-man-med-rock.jpg')).convert('RGB')
    s = 1920 / im.height; im = im.resize((round(im.width * s), 1920), Image.LANCZOS)
    x = (im.width - 1080) // 2
    im.crop((x, 0, x + 1080, 1920)).save(os.path.join(B, 'rek.png'))
def rock():  # den bevarade rocken (museibord), närbild: rocken fyller bredden och ca 60 % av höjden
    src = os.path.join(IMG, 'avraz-otzi-rocken-pa-museibord.jpg'); up = os.path.join(B, 'rock2x.png')
    subprocess.run(['/opt/tools/realesrgan/realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-n', 'realesr-animevideov3', '-s', '2'],
                   check=True, capture_output=True)
    im = Image.open(up).convert('RGB').crop((1110, 0, 1894, 1394))
    im.resize((1080, 1920), Image.LANCZOS).save(os.path.join(B, 'rock.png'))
def card():  # den randiga rocken som kort över isen
    im = Image.open(os.path.join(IMG, 'avraz-otzi-rocken-randig-fragment.jpg')).convert('RGB')
    w = 680; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    c = Image.new('RGBA', (w + 36, im.height + 36), (255, 255, 255, 255)); c.paste(im, (18, 18))
    c.save(os.path.join(B, 'card.png'))
rek(); rock(); card()

# ---- klippen ----
def still(f, z0, z1, cx, cy):
    return ('still', f, z0, z1, cx, cy)
def clip(f, ss, speed=1.0, crop=(1.0, 0.5, 0.5)):
    return ('clip', f, ss, speed, crop)      # crop = (andel, x-läge, y-läge)
S = AT
CUTSPEC = [
    (0.0, still('rek.png', 1.0, 1.16, 0.5, 0.50)),
    (1.75, still('rock.png', 1.0, 1.18, 0.5, 0.45)),
    (S[1], clip('stock-resor-pyramider-giza-med-kameler.mp4', 0.4, 1.0, (0.88, 0.35, 0.45))),
    (S[2], clip('fri-kvinna-ulltroja-kappa.mp4', 2.0, 0.56)),
    (S[3], clip('stock-natur-glaciar-pa-berg.mp4', 0.5)),
    (S[4], clip('stock-tvatt-kvinna-sorterar-tvatt-i-korg.mp4', 0.0, 0.18, (0.88, 0.0, 0.8))),   # den ljusa stickade ur korgen (före fransarna)
    (q(S[4] + 0.9), clip('stock-tvatt-hander-lagger-in-klader-stanger-luckan.mp4', 1.0)),
    (q(S[4] + 1.6), clip('stock-tvatt-vita-plagg-snurrar-i-maskinen.mp4', 0.3, 1.0, (0.9, 0.5, 0.0))),
    (q(S[4] + 2.45), clip('stock-tvatt-vita-plagg-snurrar-i-maskinen.mp4', 3.0, 1.0, (0.68, 0.5, 0.3))),
    (S[5], clip('avraz-wear-valjer-beige-kavaj-bland-plagg-20261225-006.mp4', 0.1, 1.0, (0.74, 0.1, 0.5))),
    (q(S[5] + 1.35), clip('avraz-wear-valjer-beige-kavaj-bland-plagg-20261225-006.mp4', 2.3, 1.0, (0.62, 0.22, 0.55))),
    (S[6], clip('avraz-wear-grundaren-visar-wear-kavaj-20261225-038.mp4', 0.3)),
    (q(S[6] + 1.45), clip('avraz-wear-grundaren-sprayar-vit-skjorta-20261225-009.mp4', 1.7, 1.0, (0.8, 1.0, 0.6))),
    (S[7], clip('avraz-wear-svart-kavaj-spray-synlig-dimma-20261225-013.mp4', 1.6)),
    (q(S[7] + 1.05), clip('avraz-wear-grundaren-luktar-pa-kavaj-8k-20261225-055.mp4', 0.9)),
    (S[8], clip('avraz-wear-hanging-jeans-pa-stallning-20261225-005.mp4', 3.1, 1.0, (0.76, 0.0, 0.6))),
    (q(S[8] + 1.15), clip('avraz-wear-grundaren-knapper-kavajen-ler-20261225-044.mp4', 0.3)),
    (S[9], clip('stock-vanner-60-plus-skrattar-at-mobil.mp4', 0.2)),
    (q(S[9] + 1.4), clip('stock-vanner-60-plus-skrattar-at-mobil.mp4', 1.6, 1.0, (0.78, 0.25, 0.2))),
    (q(S[10] + 0.25), clip('avraz-wear-produkt-8k-narbild-20261225-025.mp4', 0.0)),   # bakom slutbilden (efter att den tonat in)
]
SEGS, CUTS = [], []
for i, (at, spec) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((spec, q(nxt - at))); CUTS.append(q(at))
ins, fc = [], []
for i, (spec, d) in enumerate(SEGS):
    if spec[0] == 'still':
        _, f, z0, z1, cx, cy = spec
        n = int(round(d * FPS))
        ins += ['-i', os.path.join(B, f)]
        fc.append(f"[{i}:v]scale=2160:3840:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}'"
                  f":d={n}:s=1080x1920:fps={FPS},setsar=1,trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
    else:
        _, f, ss, speed, (k, x, y) = spec
        ins += ['-ss', str(ss), '-t', f'{d * speed + 0.1:.3f}', '-i', os.path.join(FOOT, f)]
        fc.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{speed},{"minterpolate=fps=60:mi_mode=mci," if speed < 0.4 else ""}crop=iw*{k}:ih*{k}:(iw-iw*{k})*{x}:(ih-ih*{k})*{y},scale=1080:1920:flags=lanczos,setsar=1,"
                  f"fps={FPS},tpad=stop_mode=clone:stop_duration=1.5,trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))
# flaskan till slutbildens ram (etiketten läsbar)
ff('-t', str(q(DUR - AT[10])), '-i', os.path.join(FOOT, 'avraz-wear-produkt-8k-narbild-20261225-025.mp4'),
   '-vf', f'crop=1000:1296:15:260,scale=540:700:flags=lanczos,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=1.5,trim=duration={q(DUR - AT[10])}',
   '-an', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', os.path.join(B, 'bottle.mp4'))

# ---- texten (ordagrant rösten) och slutbild ----
ENDCARD = AT[10]
TXT = [   # (fras, text, topp i px)
    (0, 'Den här rocken är<br><span class="hl">5 300 år</span> gammal.', 1210),
    (1, 'Den är äldre än<br><span class="hl">pyramiderna.</span>', 1150),
    (2, 'Min favorittröja<br>tappade formen<br>efter ett halvår.', 1130),
    (3, 'Rocken har<br>legat <span class="hl">i is.</span>', 1180),
    (4, 'Tröjan har åkt i<br>tvättmaskinen<br>om och om igen.', 1140),
    (5, 'Allt som är använt<br>behöver inte tvättas.', 1200),
    (6, 'Reset Wear,<br>deodorant för<br>dina kläder,', 470),
    (7, 'tar bort dålig lukt,<br>och <span class="hl">fräschar upp.</span>', 1200),
    (8, 'Tvätta mer sällan,<br>så håller kläderna<br>längre.', 1140),
    (9, 'Skicka till den vars<br>favorittröja också<br>har gett upp.', 1140),
]
caps, js = [], []
add = js.append
for k, (i, html, top) in enumerate(TXT):
    a, b = AT[i], AT[i + 1]
    # höjden byter med bilden inom frasen (tröja, ansikte och flaska ska synas)
    if i == 4: spans = [(a, q(a + 0.9), 735), (q(a + 0.9), b, top)]
    elif i == 6: spans = [(a, q(a + 1.45), 525), (q(a + 1.45), b, 1180)]
    else: spans = [(a, b, top)]
    for n, (a1, b1, tp) in enumerate(spans):
        cid = f'{k}{"b" if n else ""}'
        extra, txt = '', html
        if i == 2: extra = ';left:60px;width:600px'          # vänster, så att tröjan till höger syns
        if i == 6 and n == 0: txt = '<span style="font-size:48px">Reset Wear, deodorant<br>för dina kläder,</span>'
        caps.append(f'      <div id="c{cid}" class="clip cap" style="top:{tp}px{extra}" data-start="{a1}" data-duration="{q(b1 - a1)}" '
                    f'data-track-index="{10 + k * 2 + n}"><div class="pill" id="p{cid}">{txt}</div></div>')
        if n == 0 and k:
            add(f'tl.fromTo("#p{cid}", {{scale:1.12, opacity:0}}, {{scale:1, opacity:1, duration:0.18, ease:"power2.out"}}, {a1});')
for i, c in enumerate(CUTS):
    if i in (0, 1) or c >= ENDCARD: continue
    add(f'tl.fromTo("#base", {{scale:1.06}}, {{scale:1, duration:0.35, ease:"power2.out", immediateRender:false}}, {c});')
add(f'tl.fromTo("#card", {{opacity:0, y:60, rotation:-6, scale:0.85}}, {{opacity:1, y:0, rotation:-3, scale:1, duration:0.4, ease:"power2.out"}}, {q(AT[3] + 0.2)});')
add('tl.fromTo("#card0", {opacity:0, scale:0.85, rotation:-6}, {opacity:1, scale:1, rotation:-3, duration:0.35, ease:"power2.out"}, 0.6);')
add(f'tl.fromTo("#veil", {{opacity:0}}, {{opacity:1, duration:0.2}}, {ENDCARD});')
add(f'tl.fromTo("#end-off", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.3}}, {q(ENDCARD + 0.3)});')
add(f'tl.fromTo("#end-btn", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.3}}, {q(ENDCARD + 0.3)});')

lab = f'data-start="0" data-duration="1.7333" data-track-index="40"'
html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 042 v1 – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ink); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; z-index:0; }}
      .cap {{ position:absolute; left:110px; width:774px; text-align:center; z-index:60; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:56px; line-height:1.14; padding:20px 28px; border-radius:22px; box-shadow:0 12px 36px rgba(0,0,0,.4); }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #lab {{ position:absolute; left:80px; top:270px; z-index:61; }}
      #lab span {{ display:inline-block; padding:8px 18px; border-radius:30px; background:rgba(28,26,24,.72); color:#fff; font-weight:600; font-size:32px; }}
      #cardwrap {{ position:absolute; left:139px; top:600px; width:716px; z-index:55; }}
      #cardwrap0 {{ position:absolute; left:215px; top:735px; width:600px; z-index:55; }}
      #card0 {{ width:600px; box-shadow:0 20px 50px rgba(0,0,0,.45); }}
      #card {{ width:716px; box-shadow:0 20px 50px rgba(0,0,0,.45); }}
      #veil {{ position:absolute; inset:0; z-index:65; background:var(--cream); }}
      #end {{ position:absolute; inset:0; z-index:70; color:var(--ink); }}
      .row {{ position:absolute; left:110px; width:774px; text-align:center; }}
      #end-logo {{ position:absolute; left:357px; top:170px; width:250px; left:372px; filter:brightness(0); }}
      #end-h {{ top:262px; font-family:'Playfair Display', serif; font-style:italic; font-size:52px; line-height:1.15; }}
      #bottle {{ position:absolute; left:227px; top:400px; width:540px; height:700px; border-radius:30px; object-fit:cover; z-index:71; }}
      #end-say {{ top:1116px; }}
      #end-say span {{ font-family:'Archivo Black', Inter, sans-serif; font-size:46px; }}
      #end-off {{ top:1186px; font-weight:700; font-size:42px; }}
      #end-btn {{ top:1250px; }}
      #end-btn span {{ display:inline-block; padding:14px 44px; border-radius:60px; background:var(--ink); color:var(--cream); font-weight:700; font-size:42px; }}
      #end-g {{ top:1340px; font-size:40px; line-height:1.15; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
      <div id="lab" class="clip" {lab}><span>Rekonstruktion</span></div>
      <div id="cardwrap0" class="clip" data-start="0.6" data-duration="1.1333" data-track-index="42"><img id="card0" src="assets/card.png" /></div>
      <div id="cardwrap" class="clip" data-start="{AT[3]}" data-duration="{q(AT[4] - AT[3])}" data-track-index="41"><img id="card" src="assets/card.png" /></div>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="veil" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="49"></div>
      <video id="bottle" class="clip" src="assets/bottle.mp4" muted data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-media-start="0" data-track-index="51"></video>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h" class="row">Tar bort dålig lukt<br>och fräschar upp.</div>
        <div id="end-say" class="row"><span>Beställ Reset Wear idag.</span></div>
        <div id="end-off" class="row">Spara upp till 45 % med paket</div>
        <div id="end-btn" class="row"><span>Beställ på resetlabs.se</span></div>
        <div id="end-g" class="row">60 dagars pengarna-<br>tillbaka-garanti</div></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + '      ').join(js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, 'index.html'), 'w').write(html)
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\n{REL}/build/card.png\n{REL}/build/bottle.mp4\nassets/brand/logo/reset-logo-vit-fran-v1.png\n")
print("fraser:", " ".join(f"{x:.2f}" for x in AT)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
