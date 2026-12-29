#!/usr/bin/env python3
"""051 v1 – Svenskbiten (HOME). Evelina, eleven_v4, speed 1,2 (pauserna kortade, ingen uppsnabbning).
Fika med mormor (Pexels, samma fotografering) → kanelbullen → omtanke → hemmet → HOME i soffan → slutbild.
Ingen musik: vi har ingen musik med rätt att använda i annonser (se README). Inga ljudeffekter.
Kör: python3 ads/051-svenskbiten/v1/importera.py   (en gång)
     python3 ads/051-svenskbiten/v1/make.py && tools/hyperframes/render.sh ads/051-svenskbiten/v1
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
VO = os.path.join(REPO, 'assets/audio/voiceover/reset-051-v1-evelina-v4.mp3')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

# Röstbitar (start, slut i källan, paus efter) – gränserna ligger i silencedetect-tystnaderna
PARTS = [(0.00, 4.43, 0.32), (5.14, 9.55, 0.28), (10.08, 12.95, 0.30), (13.50, 15.17, 0.20), (15.40, 15.90, 0.45),
         (16.52, 18.15, 0.24), (18.54, 21.12, 0.42), (21.80, 25.38, 0.18), (25.60, 27.07, 0.18), (27.38, 29.87, 0.36),
         (30.42, 31.84, 0.28), (32.26, 35.27, 0.45), (36.00, 37.02, 0.25), (37.37, 39.87, 0.30), (40.24, 41.75, 0.0)]
TAIL = 2.0   # slutbilden står kvar efter sista ordet
pos, t = [], 0.0
for a, b, gap in PARTS:
    pos.append((t, a, b)); t += (b - a) + gap
DUR = q(t + TAIL)
def at(s):
    """Källtid i rösten → tid i videon."""
    best = pos[0]
    for p in pos:
        if s >= p[1] - 0.02: best = p
    return q(best[0] + max(0.0, s - best[1]))

ins, fc = [], []
for i, (st, a, b) in enumerate(pos):
    ins += ['-ss', str(a), '-t', str(round(b - a, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(b-a-0.04,3)}:d=0.04,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

F = 'stock-fika-'
END = at(40.24)
# (källtid i rösten, fil, start i filen, zoom från, zoom till, zoomens mittpunkt)
CUTS = [
    (0.00, F + 'kanelbulle-pa-fat-tat', 0.0, 1.00, 1.09, '50% 44%'),
    (2.58, F + 'kanelbulle-pa-fat-hand-lamnar', 0.0, 1.00, 1.05, '40% 50%'),
    (5.14, F + 'ung-kvinna-tittar-ner-vid-bordet', 0.0, 1.00, 1.05, '50% 35%'),
    (6.80, F + 'mormor-och-barnbarn-vid-fonstret', 0.0, 1.14, 1.20, '40% 62%'),
    (7.88, F + 'kanelbulle-sockret-narbild', 0.0, 1.00, 1.10, '50% 45%'),
    (10.08, F + 'mormor-tittar-over-glasogonen', 0.2, 1.00, 1.06, '50% 40%'),
    (13.50, F + 'mormor-forklarar-narbild', 0.0, 1.00, 1.07, '50% 35%'),
    (15.40, F + 'kanelbulle-pa-fat-tat', 1.9, 1.12, 1.15, '50% 44%'),
    (16.52, F + 'mormors-hand-vid-tekoppen', 0.0, 1.00, 1.05, '50% 65%'),
    (18.54, F + 'ung-kvinna-ler-mot-mormor', 0.0, 1.00, 1.06, '50% 40%'),
    (21.80, F + 'mormor-stallar-fram-porslinskopp', 0.0, 1.00, 1.07, '45% 45%'),
    (25.60, 'ai-home-hand-pa-kudde', 0.3, 1.00, 1.06, '50% 55%'),
    (27.38, 'stock-fonster-kvinna-oppnar-bakifran-gardiner', 0.3, 1.02, 1.10, '55% 55%'),
    (28.66, 'ai-home-dorr-oppnas-in-i-hemmet', 0.0, 1.00, 1.04, '50% 50%'),
    (30.42, F + 'ung-kvinna-dricker-te', 0.0, 1.00, 1.05, '50% 40%'),
    (32.26, F + 'mormor-och-barnbarn-kopp-vid-fonstret', 0.0, 1.00, 1.07, '40% 65%'),
    (33.84, 'stock-mormor-kramar-barnbarn-narbild', 0.8, 1.00, 1.05, '50% 45%'),
    (36.00, 'ai-home-hand-sprayar-soffa-gron-etikett', 0.25, 1.00, 1.05, '55% 45%'),
    (38.54, 'stock-mormor-kramar-barnbarn-vid-stugan', 0.3, 1.00, 1.06, '50% 45%'),
]
starts = [0.0] + [at(c[0]) for c in CUTS[1:]] + [DUR]
ins, fc, zoom = [], [], []
for i, (_, f, ss, z0, z1, org) in enumerate(CUTS):
    a, b = starts[i], (starts[i + 1] if i + 1 < len(CUTS) else DUR)
    if i == len(CUTS) - 1: b = DUR          # sista klippet ligger kvar bakom slutbilden
    d = q(b - a)
    ins += ['-ss', str(ss), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f + '.mp4')]
    fc.append(f"[{i}:v]scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=3,trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
    zoom.append((a, min(b, DUR), z0, z1, org))
fc.append("".join(f"[v{i}]" for i in range(len(CUTS))) + f"concat=n={len(CUTS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

# Text ordagrant efter rösten: (källtid, text, överkant i px)
TXT = [
    (0.00, 'En av våra finaste<br>svenska traditioner', 330),
    (2.58, 'får plats på<br>ett kakfat.', 330),
    (5.14, 'Jag trodde länge att<br>det handlade om', 1220),
    (6.80, 'att ingen vågade ta', 520),
    (7.88, 'den sista<br>kanelbullen.', 290),
    (10.08, 'Men det var inte så<br>mormor såg på saken.', 1190),
    (13.50, '”Tänk om någon annan<br>vill ha den”,', 1190),
    (15.40, 'sa hon.', 330),
    (16.52, 'En så liten gest.', 500),
    (18.54, 'Men den säger så<br>mycket om omtanke.', 1220),
    (21.80, 'Samma omtanke<br>som får oss', 1180),
    (23.50, 'att plocka fram<br>finporslinet,', 1180),
    (25.60, 'rätta till<br>soffkuddarna', 400),
    (27.38, 'och göra<br>hemmet fräscht', 400),
    (28.66, 'innan gästerna<br>kommer.', 400),
    (30.42, 'Inte för att imponera.', 1280),
    (32.26, 'Utan för att få<br>någon annan', 500),
    (33.84, 'att känna sig<br>välkommen.', 320),
    (36.00, 'Reset Home.', 330),
    (37.37, 'För hem där<br>människor', 330),
    (38.54, 'känner sig<br>välkomna.', 1230),
]
times = [0.0] + [at(x[0]) for x in TXT[1:]] + [END]
caps, js = [], []
add = js.append
for i, (_, html, top) in enumerate(TXT):
    a, b = times[i], times[i + 1]
    caps.append(f'      <div id="c{i}" class="clip cap" style="top:{top}px" data-start="{a}" data-duration="{q(b - a)}" data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    if i:  # hooken står från första bildrutan
        add(f'tl.fromTo("#p{i}", {{y:22, opacity:0}}, {{y:0, opacity:1, duration:0.18, ease:"power2.out"}}, {a});')
for i, (a, b, z0, z1, org) in enumerate(zoom):
    add(f'tl.fromTo("#base", {{scale:{z0}, transformOrigin:"{org}"}}, {{scale:{z1}, transformOrigin:"{org}", duration:{q(b - a - 1/FPS)}, ease:"none", immediateRender:{"true" if i == 0 else "false"}}}, {a});')
add(f'tl.fromTo("#end", {{opacity:0}}, {{opacity:1, duration:0.35, ease:"power2.out"}}, {END});')
W_SV = q(END + 1.0)
add(f'tl.fromTo("#end-bottle", {{y:40, opacity:0}}, {{y:0, opacity:1, duration:0.45, ease:"power3.out"}}, {q(END + 0.05)});')
for sel, d in (('#end-name', 0.45), ('#end-line', 0.7), ('#end-btn', 0.95)):
    add(f'tl.fromTo("{sel}", {{y:24, opacity:0}}, {{y:0, opacity:1, duration:0.35, ease:"power3.out"}}, {q(END + d)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 051 v1 "Svenskbiten" – genererad av make.py, ändra där. -->
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#1c1a18; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; z-index:0; }}
      .cap {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .pill {{ display:inline-block; background:rgba(24,20,16,.72); color:#fbf6ec; font-family:Inter, sans-serif; font-weight:700;
               font-size:58px; line-height:1.22; padding:20px 30px; border-radius:22px; white-space:nowrap; }}
      #drama {{ position:absolute; left:80px; top:258px; z-index:65; font-family:Inter, sans-serif; font-weight:600; font-size:32px;
                color:#fbf6ec; background:rgba(24,20,16,.55); padding:8px 16px; border-radius:10px; }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:#1c1a18; background:linear-gradient(180deg,#f7f2e9 0%,#efe7da 100%); }}
      .row {{ position:absolute; left:90px; width:900px; }}
      #end-se {{ top:275px; font-family:'Playfair Display', serif; font-style:italic; font-size:68px; }}
      #end-bottle {{ position:absolute; left:431px; top:400px; height:790px; filter:drop-shadow(0 30px 34px rgba(60,45,30,.28)); }}
      #end-name {{ top:1225px; font-family:'Archivo Black', Inter, sans-serif; font-size:74px; letter-spacing:6px; }}
      #end-line {{ top:1325px; font-family:Inter, sans-serif; font-weight:600; font-size:42px; }}
      #end-btn {{ position:absolute; left:340px; width:400px; top:1400px; padding:16px 0; border-radius:60px; background:#1c1a18; color:#f7f2e9; font-family:Inter, sans-serif; font-weight:700; font-size:44px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
      <div id="drama" class="clip" data-start="0" data-duration="{END}" data-track-index="1">Dramatiserad berättelse</div>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="end" class="clip" data-start="{END}" data-duration="{q(DUR - END)}" data-track-index="50">
        <div id="end-se" class="row">Reset från Sverige.</div>
        <img id="end-bottle" src="assets/ai-home-flaska-gron-frilagd.png" />
        <div id="end-name" class="row">RESET HOME</div>
        <div id="end-line" class="row">Tar bort dålig lukt och fräschar upp.</div>
        <div id="end-btn">resetlabs.se</div>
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
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\nassets/images/packshots/ai-home-flaska-gron-frilagd.png\n")
print("klipp:", " ".join(f"{z[0]:.2f}" for z in zoom), f"| slutbild {END} | längd {DUR}")
