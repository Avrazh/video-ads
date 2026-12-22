#!/usr/bin/env python3
"""035 v1 – Erkännandet: du sniffar på kläderna (WEAR, viral). Peter, eleven_v4, speed 1,2. Klippen följer röstens fraser, text i bild ordagrant.
Kör: python3 ads/035-erkannandet-sniffa/v1/make.py && tools/hyperframes/render.sh ads/035-erkannandet-sniffa/v1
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

import json
VO = os.path.join(REPO, 'assets/audio/voiceover/reset-035-v1-peter-v4.mp3')
AL = json.load(open(os.path.join(HERE, 'peter-alignment.json')))
WORDS, cur = [], None
for c, s0, e0 in zip(AL['characters'], AL['character_start_times_seconds'], AL['character_end_times_seconds']):
    if c == ' ':
        if cur: WORDS.append(cur); cur = None
        continue
    if cur is None: cur = [c, s0, e0]
    else: cur[0] += c; cur[2] = e0
if cur: WORDS.append(cur)
# Fraser: (index för första ordet, text i bild – ordagrant rösten, stil)
PHD = [
    (0, 'Du <span class="hl">sniffar</span> på kläderna<br>innan du tar på dig dem.', 'hook'),
    (10, 'Vi vet.', 'w'),
    (12, 'Tvätta?', 'w'),
    (13, 'Nej, jeansen är ju<br>inte <span class="hl">smutsiga.</span>', 'w'),
    (19, 'De luktar bara<br>inte <span class="hl">fräscht</span> längre.', 'w'),
    (25, 'Reset Wear.', 'brand'),
    (27, 'Spraya,', 'w'),
    (28, 'låt torka,', 'w'),
    (30, 'klart.', 'w'),
    (31, 'Tar bort dålig lukt,<br>och <span class="hl">fräschar upp.</span>', 'w'),
    (38, 'Och doftar<br>som <span class="hl">nytvättat.</span>', 'w'),
    (42, 'Nu sniffar du inte,', 'w'),
    (46, 'du tar bara på dig.', 'w'),
    (51, 'Tagga den som<br><span class="hl">sniffar först.</span>', 'w'),
    (56, None, 'end'),      # "Spara upp till fyrtiofem procent med paket." – slutbilden
    (59, None, 'end'),
]
NC = 14
GAPMAX = {2: 0.2, 3: 0.12, 8: 0.2, 11: 0.2}
spans = []
for k, (wi, _, _) in enumerate(PHD):
    we = (PHD[k + 1][0] if k + 1 < len(PHD) else len(WORDS)) - 1
    spans.append([WORDS[wi][1], WORDS[we][2]])
pos, t = [], 0.0
for k, (a0, b0) in enumerate(spans):
    a1 = max(0.0, a0 - 0.04)
    if k: a1 = max(a1, spans[k - 1][1] + 0.01)
    b1 = b0 + 0.12 if k + 1 == len(spans) else min(b0 + 0.12, spans[k + 1][0] - 0.02)
    if k:
        gap = min(a0 - spans[k - 1][1], GAPMAX.get(k, 0.12))
        t = spoken_end + gap - (a0 - a1)          # nästa ord börjar `gap` efter förra frasens sista ord
    pos.append((q(t), a1, q(t) + (b1 - a1)))
    spoken_end = q(t) + (b0 - a1)
ats = [p[0] for p in pos]
PH = [(None, h, k) for _, h, k in PHD[:NC]]
PT = ats[:NC]
sc = lambda x: x   # tider är redan i annonsens tidslinje
P11, P12 = ats[NC], ats[NC + 1]
ENDCARD = q(P11 + 0.2)
W_FOR = q(ENDCARD + 0.3)
def wt(wi):
    k = max(j for j in range(len(PHD)) if PHD[j][0] <= wi)
    return q(pos[k][0] + WORDS[wi][1] - pos[k][1])
DUR = q(pos[-1][2] + 0.9)
ins, fc = [], []
for i, (st, a1, e) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(e - st, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(e-st-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

FULL = (0.0, 1.0, 0.5)
SK='stock-kvinna-luktar-pa-skjorta.mp4'
# (starttid i annonsen, fil, start i filen, beskärning) – varje klipp varar till nästa
CUTSPEC = [
    (0.0, SK, 5.5, FULL),                                            # "Du sniffar på kläderna" – näsan i skjortan
    (PT[1], 'stock-kvinna-nasan-i-vit-trojan.mp4', 0.0, FULL),       # "Vi vet."
    (PT[2], 'stock-jeans-hog-olika-tvattar.mp4', 0.0, FULL),         # "Tvätta?" / "jeansen"
    (PT[4], 'stock-kvinna-luktar-pa-ulltroja.mp4', 1.0, FULL),       # "De luktar bara inte fräscht längre"
    (PT[5], 'avraz-wear-flaska-mot-kameran.mp4', 0.0, FULL),         # "Reset Wear" – flaskan
    (PT[6], 'avraz-wear-sprayar-jeans-motljus.mp4', 4.0, FULL),      # "Spraya" – jeans
    (PT[7], 'avraz-wear-sprayar-jeans-motljus.mp4', 14.0, FULL),     # "låt torka"
    (PT[8], 'avraz-wear-sprayar-och-luktar-gra-kavaj.mp4', 2.6, FULL),  # "klart" – luktar
    (PT[9], 'avraz-wear-luktar-pa-brun-rock.mp4', 0.0, FULL),        # "Tar bort dålig lukt…"
    (PT[10], 'avraz-wear-beige-over-axeln-ler.mp4', 0.0, FULL),      # "Och doftar som nytvättat"
    (PT[11], 'stock-man-tar-troja-fran-kladstallning.mp4', 4.0, FULL),  # "Nu sniffar du inte"
    (PT[12], 'stock-man-tar-troja-fran-kladstallning.mp4', 6.0, FULL),  # "du tar bara på dig"
    (PT[13], SK, 19.0, FULL),                                        # "Tagga den som sniffar först"
    (q(P11 - 0.25), 'avraz-wear-beige-over-axeln-ler.mp4', 1.0, FULL),  # bakgrund till slutbilden
]
SEGS, CUTS = [], []
for i, (at, f, ss, c) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, ss, q(nxt - at), c)); CUTS.append(q(at))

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
    <!-- 035 v1 "Erkännandet" (Peter) – genererad av make.py, ändra där. -->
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
        <div id="end-h">WEAR</div>
        <div id="end-s">Tar bort dålig lukt<br>och fräschar upp.</div>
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
