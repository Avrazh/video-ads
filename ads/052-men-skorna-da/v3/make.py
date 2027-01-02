#!/usr/bin/env python3
"""052 v3 (önskemål från appen: nytt uttal av "Reset Move" i två meningar, i övrigt v2) – Men skorna då? (MOVE). Elins röst (eleven_v4, speed 1,2, bara kortare pauser), snabba klipp, text ordagrant.
Kör: python3 ads/052-men-skorna-da/v3/make.py && tools/hyperframes/render.sh ads/052-men-skorna-da/v3
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
IMG = os.path.join(REPO, 'assets/images')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

VO = os.path.join(REPO, 'assets/audio/voiceover/reset-052-v1-elin.mp3')
# Röstens fraser (sekunder i röstfilen, efter silencedetect) och pausen före varje
PHR = [(0.08, 1.80), (2.22, 3.39), (3.79, 5.23), (5.70, 6.59), (6.96, 8.22), (8.47, 9.96), (10.55, 13.06),
       (13.43, 14.11), (14.27, 15.21), (15.68, 17.76), (17.89, 18.86), (19.29, 21.75), (21.89, 22.98),
       (23.36, 26.26), (26.64, 28.45)]
GAP = {1: 0.10, 3: 0.12, 7: 0.14, 8: 0.04, 10: 0.04, 12: 0.06, 14: 0.18}
# v3: de två fraserna med "Reset Move" tas ur en ny tagning (samma röst och inställningar, namnet skrivet "Ri-sett Moov")
VO2 = os.path.join(REPO, 'assets/audio/voiceover/reset-052-v3-elin-namnet.mp3')
SRC = [VO] * len(PHR)
PHR[9], SRC[9] = (15.643, 17.761), VO2
PHR[14], SRC[14] = (27.01, 28.76), VO2
at, t = [], 0.0
for k, (a, b) in enumerate(PHR):
    if k: t += GAP.get(k, 0.10)
    at.append(q(t)); t = at[-1] + (b - a)
def T(k, src=None):
    """Tid i annonsen för sekunden `src` i röstfilen, i fras k."""
    return at[k] if src is None else q(at[k] + src - PHR[k][0])
ENDCARD = at[14]
DUR = q(ENDCARD + PHR[14][1] - PHR[14][0] + 1.3)

ins, fc = [], []
for i, (a, b) in enumerate(PHR):
    ins += ['-ss', str(a), '-t', str(round(b - a, 3)), '-i', SRC[i]]
    ms = int(round(at[i] * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(b-a-0.04,3)}:d=0.04,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(PHR))) + f"amix=inputs={len(PHR)}:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

HALL = 'avraz-move-sprayar-skor-i-hallen.mp4'
MONT = 'ai-move-kvinna-sprayar-sko-kavaj-jeans.mp4'
BAG = 'ai-move-sprayar-gymvaska-och-skor-omkladningsrum.mp4'
MAN = 'ai-move-man-luktar-pa-sko-1080.mp4'
def c(x, y, w):                       # utsnitt 9:16 i pixlar ur 1080×1920
    return f"crop={w}:{round(w*16/9/2)*2}:{x}:{y}"
# (start i annonsen, fil, start i filen, filter, extra)
CUTS = [
    (0.0,           MAN, 1.15, c(162, 0, 756) + ",scale=1080:1920:flags=lanczos,unsharp=5:5:0.5", {}),
    (T(0, 1.04),    'stock-tvatt-hand-lagger-mork-tvatt-i-maskinen.mp4', 0.8, '', {}),
    (T(1),          MONT, 5.6, '', {}),
    (T(2),          HALL, 0.1, 'eq=gamma=1.18:contrast=1.04:saturation=1.08', {}),
    (T(3),          BAG, 4.2, c(216, 250, 864), {'rate': 0.78}),
    (T(5),          'stock-move-fotter-i-sneakers-pa-banken.mp4', 0.3, c(120, 700, 660), {}),
    (T(6),          'stock-move-knyter-loparsko-pa-banan.mp4', 0.8, '', {}),
    (T(6, 11.84),   MONT, 7.6, '', {}),
    (T(7),          'avraz-move-spray-svarta-skor-narbild-20261225-028.mp4', 1.2, c(90, 300, 900), {}),
    (T(8),          BAG, 1.0, c(100, 500, 780), {}),
    (T(9),          'avraz-move-flaska-och-skor-nara-kamera-20261225-029.mp4', 0.8, '', {}),
    (T(9, 16.37),   HALL, 13.0, 'eq=gamma=1.15:contrast=1.04:saturation=1.05', {}),
    (T(10),         'avraz-move-grundaren-luktar-pa-skor-20261225-032.mp4', 1.55, '', {'rate': 0.5, 'smooth': True}),
    (T(11),         'stock-tar-av-vita-sneakers.mp4', 0.0, '', {'fit': 2.15}),
    (T(11, 20.64),  'avraz-strumpfot-pa-taget-loafers.mp4', 0.2, '', {}),
    (T(12),         'avraz-strumpfot-pa-taget-loafers.mp4', 1.8, c(250, 330, 600), {}),
    (T(13),         os.path.join(IMG, 'lifestyle/ai-move-gymvaska-kontor.jpg'), None, 'crop=624:1108:415:250', {}),
    (T(13, 24.90),  MAN, 0.0, c(150, 250, 620) + ",scale=1080:1920:flags=lanczos,unsharp=5:5:0.5", {}),
    (ENDCARD,       None, None, '', {}),
]
ins, fc, n = [], [], 0
for i, (a, f, ss, flt, x) in enumerate(CUTS):
    if f is None: break
    d = q(CUTS[i + 1][0] - a)
    if ss is None:
        ins += ['-loop', '1', '-framerate', str(FPS), '-t', str(d + 0.1), '-i', f]; pre = ''
    else:
        rate = x.get('rate', 1.0)
        if 'fit' in x: rate = min(1.0, x['fit'] / d)     # hela klippet över hela bilden
        src = d * rate
        if x.get('reverse'):
            ins += ['-ss', str(round(ss, 3)), '-t', str(round(src + 0.05, 3)), '-i', os.path.join(FOOT, f)]; pre = 'reverse,'
        else:
            ins += ['-ss', str(round(ss, 3)), '-t', str(round(src + 0.2, 3)), '-i', os.path.join(FOOT, f)]; pre = ''
        pre += f'setpts=(PTS-STARTPTS)/{rate},'
        if x.get('smooth'): pre += f'minterpolate=fps={FPS}:mi_mode=mci,'
    flt = (flt + ',') if flt else ''
    frames = round(d * FPS)
    fc.append(f"[{n}:v]{pre}{flt}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,"
              f"fps={FPS},tpad=stop_mode=clone:stop_duration=1,trim=end_frame={frames},setpts=PTS-STARTPTS,format=yuv420p[v{n}]")
    n += 1
# svart grund under slutbilden
frames = round((DUR - ENDCARD) * FPS)
fc.append(f"color=c=0x1c1a18:s=1080x1920:r={FPS},trim=end_frame={frames},format=yuv420p,setsar=1[v{n}]"); n += 1
fc.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))
ff('-i', os.path.join(IMG, 'packshots/ai-move-narbild.jpg'), '-vf', 'crop=775:1220:187:60,scale=808:1272:flags=lanczos',
   '-frames:v', '1', os.path.join(B, 'packshot.png'))

# Texten i bild = rösten ordagrant. (start, html, klass, topp i px)
TXT = [
    (0.0,          'Tröjan tvättar<br>du direkt.', 'hook', 230),
    (T(1),         'Men <span class="hl">skorna</span> då?', 'w', 300),
    (T(2),         'De får stå kvar<br>i hallen.', 'w', 1150),
    (T(3),         'Och gymväskan?', 'w', 300),
    (T(4),         'Den drar du<br>bara igen,', 'w', 300),
    (T(5),         'och <span class="hl">lukten</span><br>får stanna.', 'w', 300),
    (T(6),         'Båda går att<br>fräscha upp', 'w', 300),
    (T(6, 11.84),  'utan <span class="hl">tvättmaskin.</span>', 'w', 320),
    (T(7),         'Spraya,', 'w', 1150),
    (T(8),         'och låt torka.', 'w', 300),
    (T(9),         'Reset Move', 'brand', 270),
    (T(9, 16.37),  'tar bort<br>dålig lukt,', 'w', 1100),
    (T(10),        'och <span class="hl">fräschar upp.</span>', 'w', 1150),
    (T(11),        'Sen kan du ta av<br>dig skorna', 'w', 300),
    (T(11, 20.64), 'var som helst,', 'w', 1150),
    (T(12),        'utan en tanke.', 'w', 1150),
    (T(13),        'Skicka till den<br>vars gymväska', 'w', 1150),
    (T(13, 24.90), 'du inte vågar<br>öppna.', 'w', 1150),
]
caps, js = [], []
add = js.append
for i, (a, html, kind, top) in enumerate(TXT):
    b = TXT[i + 1][0] if i + 1 < len(TXT) else ENDCARD
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" style="top:{top}px" data-start="{a}" data-duration="{q(b - a)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    if i: add(f'tl.fromTo("#p{i}", {{scale:1.3, opacity:0}}, {{scale:1, opacity:1, duration:0.18, ease:"back.out(2)"}}, {q(a + 0.01)});')
# zoomstöt på varje klipp, långsam inzoomning på stillbilden
for i, (a, f, ss, flt, x) in enumerate(CUTS[:-1]):
    b = CUTS[i + 1][0]
    ir = ', immediateRender:false' if i else ''
    if ss is None:
        add(f'tl.fromTo("#base", {{scale:1}}, {{scale:1.12, duration:{q(b - a - 0.02)}, ease:"none"{ir}}}, {a});')
    else:
        add(f'tl.fromTo("#base", {{scale:1.08}}, {{scale:1, duration:{min(0.35, q(b - a - 0.02))}, ease:"power2.out"{ir}}}, {a});')
E = ENDCARD
for j, sel in enumerate(['#end-logo', '#end-pack', '#end-h', '#end-s', '#end-off', '#end-btn', '#end-g']):
    add(f'tl.fromTo("{sel}", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.3, ease:"power2.out"}}, {q(E + 0.02 + j * 0.09)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 052 v3 "Men skorna då?" – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; --accent:#ead9b5; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ink); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; z-index:0; }}
      .cap {{ position:absolute; left:117px; width:760px; text-align:center; z-index:60; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:68px; line-height:1.12; padding:20px 30px; border-radius:24px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .hook .pill {{ font-size:78px; }}
      .brand .pill {{ background:var(--ink); color:var(--cream); letter-spacing:4px; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; color:var(--cream); }}
      #end > * {{ position:absolute; left:97px; width:800px; text-align:center; }}
      #end-logo {{ top:250px; }}
      #end-logo img {{ width:250px; }}
      #end-pack {{ top:350px; }}
      #end-pack img {{ width:404px; height:636px; border-radius:30px; }}
      #end-h {{ top:1012px; font-family:'Archivo Black', Inter, sans-serif; font-size:56px; }}
      #end-s {{ top:1092px; font-family:'Playfair Display', serif; font-style:italic; font-size:50px; line-height:1.12; }}
      #end-off {{ top:1218px; font-weight:700; font-size:44px; color:var(--accent); }}
      #end-btn {{ top:1284px; }}
      #end-btn span {{ display:inline-block; padding:18px 44px; border-radius:60px; background:var(--cream); color:var(--ink); font-weight:700; font-size:42px; }}
      #end-g {{ top:1394px; font-size:40px; color:#ece4d6; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <div id="end-logo"><img src="assets/reset-logo-vit-fran-v1.png" /></div>
        <div id="end-pack"><img src="assets/packshot.png" /></div>
        <div id="end-h">Beställ Reset Move idag.</div>
        <div id="end-s">Tar bort dålig lukt<br>och fräschar upp.</div>
        <div id="end-off">Spara upp till 45 % med paket</div>
        <div id="end-btn"><span>Beställ på resetlabs.se</span></div>
        <div id="end-g">60 dagars pengarna-tillbaka-garanti</div>
      </div>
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
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\n{REL}/build/packshot.png\nassets/brand/logo/reset-logo-vit-fran-v1.png\n")
print("fraser:", " ".join(f"{x:.2f}" for x in at))
print("klipp:", " ".join(f"{x[0]:.2f}" for x in CUTS), f"| längd {DUR}")
