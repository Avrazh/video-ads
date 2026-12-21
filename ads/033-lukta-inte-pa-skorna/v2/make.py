#!/usr/bin/env python3
"""033 v2 – som v1 men med Peters röst (ElevenLabs, genererad via API). Klippen följer fraserna, text i bild ordagrant.
(v1: MOVE, utan röst, snabba klipp, mest Pexels.)
Hook: man luktar på skon och grimaserar → problemmontage (svett, omklädningsrum, skåp, skor) → MOVE sprayas
→ belöning (knyter skorna, springer) → slutbild. Bara röst – ingen musik, inga ljudeffekter.
Kör: python3 ads/033-lukta-inte-pa-skorna/v2/make.py && tools/hyperframes/render.sh ads/033-lukta-inte-pa-skorna/v2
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

TEMPO = 1.10
VO = os.path.join(REPO, 'assets/audio/voiceover/reset-033-v2-peter.mp3')
# Fraser i Peters tagning (ElevenLabs-tidsstämplar, sekunder i originalfilen) – text i bild ordagrant
PH = [
    (0.00, 'Lukta <span class="hl">aldrig</span> på dina löparskor…', 'hook'),
    (2.32, 'Svett,', 'w'),
    (2.94, 'omklädningsrummet,', 'w sm'),
    (4.13, 'gymväskan…', 'w'),
    (5.35, 'och samma skor igen.', 'w'),
    (7.21, 'Lukten <span class="hl">sitter kvar.</span>', 'w'),
    (8.68, 'Reset Move.', 'brand'),
    (9.83, 'Spraya,', 'w'),
    (10.51, 'låt torka…', 'w'),
    (11.69, 'klart.', 'w'),
    (12.68, 'Tar bort dålig lukt<br>och <span class="hl">fräschar upp.</span>', 'w'),
]
P11, W_FOR, P12, VO_END = 15.12, 16.25, 19.75, 23.55
sc = lambda x: q(x / TEMPO)
PT = [sc(p[0]) for p in PH]
ENDCARD = q(sc(P11) + 0.2)
DUR = q(sc(VO_END) + 1.2)

CAR = 'trybe-carolina-illaluktande-lopskor.mp4'
HALL = 'avraz-move-sprayar-skor-i-hallen.mp4'
MAT = 'trybe-matilda-stressad-mamma.mp4'
FULL = (0.0, 1.0, 0.5)
CROP_CAR = (0.03, 0.58, 0.42)
# (starttid i annonsen, fil, start i filen, beskärning) – varje klipp varar till nästa
CUTSPEC = [
    (0.0, 'ai-move-man-luktar-pa-sko-1080.mp4', 0.0, FULL),
    (PT[1], 'stock-move-man-torkar-svett-pannan.mp4', 1.2, FULL),
    (PT[2], 'stock-move-man-omkladningsrum-tar-av-troja.mp4', 0.8, FULL),
    (PT[3], 'stock-move-oppnar-gymskap.mp4', 1.8, FULL),
    (PT[4], 'stock-move-fotter-i-sneakers-pa-banken.mp4', 0.3, FULL),
    (q(PT[4] + 0.85), CAR, 1.6, CROP_CAR),
    (PT[5], CAR, 2.45, CROP_CAR),
    (q(PT[5] + 0.75), CAR, 3.3, (0.03, 0.58, 0.45)),
    (PT[6], MAT, 27.9, FULL),
    (PT[7], MAT, 30.2, FULL),
    (PT[8], HALL, 3.6, FULL),
    (q(PT[8] + 0.55), HALL, 8.6, FULL),
    (PT[9], HALL, 12.6, FULL),
    (PT[10], 'stock-move-knyter-vita-sneakers.mp4', 1.5, FULL),
    (q(PT[10] + 0.75), 'stock-move-knyter-loparsko-pa-banan.mp4', 2.0, FULL),
    (q(PT[10] + 1.5), 'stock-move-loparskor-springer-pa-gatan.mp4', 1.0, FULL),
    (q(sc(P11) - 0.25), 'stock-move-lopare-pa-skogsvag.mp4', 0.0, FULL),
]
SEGS, CUTS = [], []
for i, (at, f, ss, c) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, ss, q(nxt - at), c)); CUTS.append(q(at))

# Ljud: Peter, 10 % snabbare, −16 LUFS (finjusteras till −15 efter rendering)
ff('-i', VO, '-af', f'atempo={TEMPO},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}',
   '-t', str(DUR), '-ac', '1', '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

ins, fc = [], []
for i, (f, ss, d, (y0, h, cx)) in enumerate(SEGS):
    ins += ['-ss', str(ss), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f)]
    fc.append(f"[{i}:v]crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=1,"
              f"trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

TXT = [(PT[i], PT[i + 1] if i + 1 < len(PT) else ENDCARD, h, k) for i, (_, h, k) in enumerate(PH)]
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
add(f'tl.fromTo("#end-h", {{opacity:0, scale:1.2}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(1.8)"}}, {ENDCARD + 0.2});')
add(f'tl.fromTo("#end-s", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {sc(W_FOR)});')
add(f'tl.fromTo("#end-off", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {sc(P12)});')
add(f'tl.fromTo("#end-cta", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {q(sc(P12) + 1.2)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 033 v2 "Lukta aldrig på dina löparskor" (Peter) – genererad av make.py, ändra där. -->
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
      .sm .pill {{ font-size:66px; }}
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
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="veil" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="49"></div>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h">MOVE</div>
        <div id="end-s">För skor, gymväskor<br>och träningskläder.</div>
        <div id="end-rest"><div id="end-off">Spara upp till 45 % med paket</div>
          <div id="end-cta"><div id="end-btn">Beställ på resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div></div>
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
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\nassets/brand/logo/reset-logo-vit-fran-v1.png\n")
print("fraser:", " ".join(f"{x:.2f}" for x in PT)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
