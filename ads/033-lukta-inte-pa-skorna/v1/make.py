#!/usr/bin/env python3
"""033 v1 – "Lukta aldrig på dina löparskor" (MOVE, utan röst, snabba klipp, mest Pexels).
Hook: man luktar på skon och grimaserar → problemmontage (svett, omklädningsrum, skåp, skor) → MOVE sprayas
→ belöning (knyter skorna, springer) → slutbild. Ingen ljudspår (tyst annons, inga ljudeffekter).
Kör: python3 ads/033-lukta-inte-pa-skorna/v1/make.py && tools/hyperframes/render.sh ads/033-lukta-inte-pa-skorna/v1
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

# (fil, start i filen, längd, beskärning (y0, h, cx))
FULL = (0.0, 1.0, 0.5)
CAR = 'trybe-carolina-illaluktande-lopskor.mp4'
HALL = 'avraz-move-sprayar-skor-i-hallen.mp4'
MAT = 'trybe-matilda-stressad-mamma.mp4'
SEGS = [
    # HOOK
    ('ai-move-man-luktar-pa-sko-1080.mp4', 0.0, 2.2, FULL),
    # PROBLEM
    ('stock-move-man-torkar-svett-pannan.mp4', 1.4, 0.8, FULL),
    ('stock-move-man-omkladningsrum-tar-av-troja.mp4', 1.0, 0.8, FULL),
    ('stock-move-oppnar-gymskap.mp4', 2.0, 0.8, FULL),
    ('stock-move-fotter-i-sneakers-pa-banken.mp4', 0.5, 0.8, FULL),
    (CAR, 2.0, 0.9, (0.03, 0.58, 0.4)),          # luktar – beskuren ovanför hennes inbrända text
    (CAR, 3.3, 0.6, (0.03, 0.58, 0.45)),         # grimas
    # LÖSNING
    (MAT, 28.0, 0.8, FULL),                      # MOVE-flaskan mot kameran
    (MAT, 30.3, 0.8, FULL),
    (HALL, 3.6, 0.8, FULL),
    (HALL, 8.6, 0.8, FULL),
    (HALL, 12.6, 0.8, FULL),
    # BELÖNING
    ('stock-move-knyter-vita-sneakers.mp4', 1.5, 0.8, FULL),
    ('stock-move-knyter-loparsko-pa-banan.mp4', 2.0, 0.8, FULL),
    ('stock-move-loparskor-springer-pa-gatan.mp4', 1.0, 0.9, FULL),
    ('stock-move-lopare-pa-skogsvag.mp4', 1.0, 5.2, FULL),   # fortsätter under slutbilden
]
SEGS = [(f, ss, q(d), c) for f, ss, d, c in SEGS]
CUTS, t = [], 0.0
for _, _, d, _ in SEGS:
    CUTS.append(q(t)); t += d
ENDCARD = q(CUTS[-1] + 1.2)
DUR = q(t)

ins, fc = [], []
for i, (f, ss, d, (y0, h, cx)) in enumerate(SEGS):
    ins += ['-ss', str(ss), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f)]
    fc.append(f"[{i}:v]crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},"
              f"trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

# Texter (start, slut, html, stil)
C = CUTS
TXT = [
    (0.0, C[1], 'Lukta <span class="hl">aldrig</span> på dina löparskor.', 'hook'),
    (C[1], C[2], 'Svett.', 'w'),
    (C[2], C[3], 'Omklädningsrummet.', 'w'),
    (C[3], C[4], 'Gymväskan.', 'w'),
    (C[4], C[5], 'Samma skor igen.', 'w'),
    (C[5], C[7], '…och lukten <span class="hl">sitter kvar.</span>', 'w'),
    (C[7], C[8], 'RESET MOVE', 'brand'),
    (C[8], C[10], 'Spraya.', 'w'),
    (C[10], C[11], 'Låt torka.', 'w'),
    (C[11], C[12], 'Klart.', 'w'),
    (C[12], ENDCARD, 'Tar bort dålig lukt<br>och <span class="hl">fräschar upp.</span>', 'w'),
]
caps, js = [], []
add = js.append
for i, (a, b, html, kind) in enumerate(TXT):
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" data-start="{q(a)}" data-duration="{q(b - a)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    add(f'tl.fromTo("#p{i}", {{scale:1.35, opacity:0}}, {{scale:1, opacity:1, duration:0.22, ease:"back.out(2.2)"}}, {q(a) + 0.01});')
add('tl.fromTo("#p0", {rotation:-3}, {rotation:0, duration:0.4, ease:"power2.out"}, 0.01);')
# liten zoom-stöt på varje klipp
for i, c in enumerate(CUTS):
    if i == len(CUTS) - 1:
        add(f'tl.fromTo("#base", {{scale:1.07}}, {{scale:1, duration:{q(DUR - c)}, ease:"none", immediateRender:false}}, {c});')
    else:
        add(f'tl.fromTo("#base", {{scale:1.07}}, {{scale:1, duration:0.35, ease:"power2.out"{", immediateRender:false" if i else ""}}}, {c});')
add(f'tl.fromTo("#veil", {{opacity:0}}, {{opacity:1, duration:0.5, ease:"power2.out"}}, {ENDCARD});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-30}}, {{opacity:1, y:0, duration:0.4, ease:"power2.out"}}, {ENDCARD + 0.15});')
add(f'tl.fromTo("#end-h", {{opacity:0, scale:1.2}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(1.8)"}}, {ENDCARD + 0.35});')
add(f'tl.fromTo("#end-s", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {ENDCARD + 0.7});')
add(f'tl.fromTo("#end-rest", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {ENDCARD + 1.0});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 033 v1 "Lukta aldrig på dina löparskor" – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; --accent:#ead9b5; --night:#1c1a18; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--night); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; z-index:0; }}
      #veil {{ position:absolute; inset:0; z-index:40; background:radial-gradient(ellipse at 50% 45%, rgba(24,21,18,.86) 0%, rgba(24,21,18,.74) 70%, rgba(24,21,18,.6) 100%); }}
      .cap {{ position:absolute; left:90px; width:900px; text-align:center; z-index:60; }}
      .cap.hook {{ top:330px; }}
      .cap.w, .cap.brand {{ top:1180px; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:80px; line-height:1.08; padding:24px 38px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .hook .pill {{ font-size:92px; padding:26px 36px; }}
      .brand .pill {{ background:var(--night); color:var(--cream); letter-spacing:6px; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--cream); }}
      #end-logo {{ position:absolute; left:360px; top:500px; width:360px; }}
      #end-h {{ position:absolute; left:90px; width:900px; top:700px; font-family:'Archivo Black', Inter, sans-serif; font-size:96px; letter-spacing:8px; }}
      #end-s {{ position:absolute; left:120px; width:840px; top:850px; font-family:'Playfair Display', serif; font-style:italic; font-size:54px; line-height:1.15; }}
      #end-rest {{ position:absolute; left:140px; width:800px; top:1060px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:700; font-size:38px; color:var(--accent); }}
      #end-btn {{ display:inline-block; margin-top:26px; padding:18px 48px; border-radius:60px; background:var(--cream); color:var(--night); font-family:Inter, sans-serif; font-weight:700; font-size:40px; }}
      #end-g {{ font-family:Inter, sans-serif; font-size:30px; color:#ddd3c4; margin-top:16px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <div id="veil" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="49"></div>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h">MOVE</div>
        <div id="end-s">För skor, gymväskor<br>och träningskläder.</div>
        <div id="end-rest"><div id="end-off">Spara upp till 45 % med paket</div>
          <div id="end-btn">Beställ på resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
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
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\nassets/brand/logo/reset-logo-vit-fran-v1.png\n")
print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
