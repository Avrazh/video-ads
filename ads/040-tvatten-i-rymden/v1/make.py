#!/usr/bin/env python3
"""040 v1 – Ingen tvättmaskin i rymden (WEAR, viral). Manus 2026-12-24_RESET-WEAR_Ingen-tvättmaskin-i-rymden_v1.pdf, Magnus (eleven_v4, speed 1,2).
Källor: AI-klippet (Avraz, Gemini, 1UeiNKFF_a1SL5TWxZ1WuypXvsC1kYqWd, klippt före den bruna flaskan), Matilda (riktig Wear-spray på stickat),
AI-kvinnan med stickat, vänner 60+ vid mobil (Pexels). AI-klippen märks vid publicering.
Kör: python3 ads/040-tvatten-i-rymden/v1/make.py && tools/hyperframes/render.sh ads/040-tvatten-i-rymden/v1
"""
import os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

VO = os.path.join(REPO, 'assets/audio/voiceover/reset-040-v1-magnus-v4.mp3')
# fraser i röstfilen (silencedetect + ordtider)
SPEECH = [(0.0, 2.39), (2.62, 4.19), (4.53, 6.76), (7.18, 8.78), (9.07, 9.72), (10.05, 11.10), (11.54, 13.53), (13.85, 15.59),
          (15.75, 17.00), (17.25, 17.99), (18.22, 19.00), (19.41, 22.39), (22.68, 24.67), (24.99, 29.41), (29.75, 31.62)]
PRE, POST = 0.03, 0.05
GAPS = {1: 0.11, 2: 0.14, 3: 0.11, 4: 0.1, 5: 0.1, 6: 0.16, 7: 0.12, 8: 0.09, 9: 0.09, 10: 0.09, 11: 0.12, 12: 0.11, 13: 0.14, 14: 0.14}
pos, end = [], 0.0
for k, (a, b) in enumerate(SPEECH):
    a1 = max(0.0, a - PRE); b1 = b + POST
    t = q(end + GAPS[k] - (a - a1)) if k else 0.0
    pos.append((t, a1, b1 - a1))
    end = t + (b - a1)
T = [p[0] for p in pos]
at = lambda k, vo_t: q(T[k] + vo_t - pos[k][1])
ENDCARD = q(T[14] - 0.08)
DUR = q(end + 0.95)
ins, fc = [], []
for i, (st, a1, ln) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(ln, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.015,afade=t=out:st={round(ln-0.04,3)}:d=0.04,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

T_OCH = at(11, 21.16)      # "och fräschar upp"
T_SAMMA = at(13, 27.22)    # "samma tröja hela veckan"

AI = 'ai-wear-astronaut-troja-rymden.mp4'
MAT = 'trybe-matilda-stressad-mamma.mp4'
KV = 'ai-wear-kvinna-luktar-handduk-sprayar.mp4'
VAN = 'stock-vanner-60-plus-skrattar-at-mobil.mp4'
FULL = (1.0, 0.5, 0.5)     # (utsnittets storlek, x-läge, y-läge)
# (starttid i annonsen, fil, start i filen, utsnitt, rörelse, sort)   sort: '' | ('rev', längd ur källan) | 'freeze'
CUTSPEC = [
    (0.0,     AI,  0.0,  FULL, 'push',  ''),               # tröjan svävar och snurrar mot jorden, handen kommer in
    (T[1],    AI, 16.2,  FULL, 'punch', ''),               # astronauten svävar i modulen och ser sig omkring
    (T[2],    AI, 22.6,  FULL, 'push',  ''),               # luktar på tröjan, höjer ögonbrynen
    (T[3],    AI, 12.6,  FULL, 'punch', ''),               # bär tröjan med sig, länge
    (T[5],    AI,  1.8,  FULL, 'away', ('rev', 2.6)),     # baklänges: han släpper tröjan och den far iväg
    (T[6],    AI, 31.15, FULL, 'punch', ''),               # hemma i dagsljus, håller upp tröjan
    (T[7],    MAT, 16.25, FULL, 'push', ''),               # sprayar Wear på stickat
    (T[8],    MAT, 14.75, FULL, 'punch', ''),              # flaskan, etiketten läsbar
    (T[9],    MAT, 14.25, FULL, 'push', 'freeze'),         # tröjan hänger orörd
    (T[10],   AI, 34.2,  FULL, 'punch', ''),               # hänger in tröjan
    (T[11],   MAT, 18.0,  FULL, 'punch', ''),              # spray mot kläderna, flaskan tillbaka i bild
    (T_OCH,   KV, 14.7,  FULL, 'push',  ''),               # nöjd min med flaskan, tröjan hänger bredvid
    (T[12],   KV,  1.3,  FULL, 'push',  ''),               # luktar på stickat och ler
    (T[13],   VAN, 0.3,  FULL, 'punch', ''),               # visar mobilen, delar
    (T_SAMMA, AI, 25.9,  FULL, 'push',  ''),               # astronauten med samma tröja, rycker på axlarna
    (ENDCARD, AI, 28.0,  FULL, None,    ''),               # ligger bakom slutbilden
]
SEGS, CUTS = [], []
for i, (a, f, s, c, z, kind) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, s, q(nxt - a), c, z, kind)); CUTS.append(q(a))
ins, fc = [], []
for i, (f, s, d, (z, cx, cy), _, kind) in enumerate(SEGS):
    src_len = kind[1] if isinstance(kind, tuple) else (0.04 if kind == 'freeze' else d + 0.1)
    ins += ['-ss', str(s), '-t', str(round(src_len, 4)), '-i', os.path.join(FOOT, f)]
    pre_f = f"reverse,setpts={d / src_len}*(PTS-STARTPTS)," if isinstance(kind, tuple) else "setpts=PTS-STARTPTS,"
    fc.append(f"[{i}:v]{pre_f}crop=iw*{z}:ih*{z}:(iw-iw*{z})*{cx}:(ih-ih*{z})*{cy},scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},"
              f"tpad=stop_mode=clone:stop_duration=2,trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))
# slutbildens produktbild (D): aktuell WEAR-flaska ur Drive branding, beskuren runt flaskan
ff('-i', os.path.join(REPO, 'assets/images/packshots/ai-wear-flaska-ljus-bakgrund.png'), '-vf', 'crop=800:923:227:175,scale=1040:1200:flags=lanczos',
   '-q:v', '2', os.path.join(B, 'pack.jpg'))

PH = [
    (T[0],    'I rymden tvättar<br><span class="hl">ingen</span> sina kläder,', 'top hook'),
    (T[1],    'för där finns ingen<br>tvättmaskin.', 'w'),
    (T[2],    'Så vad händer<br>med en tröja<br>som börjar <span class="hl">lukta?</span>', 'w sm'),
    (T[3],    'Astronauterna<br>bär den ändå,<br>länge,', 'w sm'),
    (T[5],    'sen <span class="hl">slängs</span> den.', 'w'),
    (T[6],    'Din tröja kan få<br>ett <span class="hl">bättre öde.</span>', 'w'),
    (T[7],    'Spraya med<br>Reset Wear,', 'w'),
    (T[8],    'deodorant för<br>kläderna,', 'w'),
    (T[9],    'låt torka,', 'w'),
    (T[10],   'och häng tillbaka.', 'w'),
    (T[11],   'Reset tar bort<br>dålig lukt,', 'w'),
    (T_OCH,   'och <span class="hl">fräschar upp.</span>', 'w'),
    (T[12],   'Tröjan doftar<br>som nytvättat.', 'w'),
    (T[13],   'Skicka till den som<br>hade klarat sig som<br><span class="hl">astronaut,</span>', 'w sm'),
    (T_SAMMA, 'samma tröja<br>hela veckan.', 'w'),
]
TXT = [(PH[i][0], PH[i + 1][0] if i + 1 < len(PH) else ENDCARD, PH[i][1], PH[i][2]) for i in range(len(PH))]
half = lambda x: max(0.0, round(x - 0.5 / FPS, 4))
caps, js = [], []
add = js.append
for i, (a, b, html, kind) in enumerate(TXT):
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" data-start="{half(a)}" data-duration="{round(half(b) - half(a), 4)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    add(f'tl.fromTo("#p{i}", {{scale:1.3, opacity:0}}, {{scale:1, opacity:1, duration:0.2, ease:"back.out(2.2)"}}, {max(0.01, round(q(a) - 2 / FPS, 4))});')
js[0] = 'tl.fromTo("#p0", {scale:1.12, opacity:1, rotation:-3}, {scale:1, opacity:1, rotation:0, duration:0.35, ease:"power2.out"}, 0);'
for i, c in enumerate(CUTS[:-1]):
    z = SEGS[i][4]
    if z == 'away':   # kameran backar: tröjan ser ut att fara iväg
        add(f'tl.fromTo("#base", {{scale:1.28}}, {{scale:1, duration:{round(CUTS[i + 1] - c - 0.02, 4)}, ease:"power1.in", immediateRender:false}}, {half(c)});')
    elif z == 'push':
        add(f'tl.fromTo("#base", {{scale:1.0}}, {{scale:1.08, duration:{round(CUTS[i + 1] - c - 0.04, 4)}, ease:"none", immediateRender:false}}, {half(c)});')
    else:
        add(f'tl.fromTo("#base", {{scale:1.08}}, {{scale:1, duration:0.35, ease:"power2.out"{", immediateRender:false" if i else ""}}}, {half(c)});')
add(f'tl.set("#base", {{scale:1}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end", {{opacity:0}}, {{opacity:1, duration:0.15}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.35, ease:"power2.out"}}, {q(ENDCARD + 0.05)});')
add(f'tl.fromTo("#end-pack", {{scale:1.06}}, {{scale:1, duration:{round(DUR - ENDCARD - 0.05, 4)}, ease:"none"}}, {ENDCARD});')
add(f'tl.fromTo("#end-s", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, {q(ENDCARD + 0.3)});')
add(f'tl.fromTo("#end-cta", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, {q(ENDCARD + 0.08)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 040 v1 "Ingen tvättmaskin i rymden" (Magnus) – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ink); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 40%; z-index:0; }}
      /* säker yta: högst 68 % av bredden, lite till vänster, mellan 13 % och 72 % av höjden */
      .cap {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .cap.w {{ top:1100px; }}
      .cap.top {{ top:262px; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:68px; line-height:1.12; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .sm .pill {{ font-size:60px; }}
      .hook .pill {{ font-size:68px; padding:22px 26px; white-space:nowrap; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--ink); background:var(--cream); }}
      #end-logo {{ position:absolute; left:347px; top:250px; width:300px; filter:brightness(0); }}
      #end-name {{ position:absolute; left:130px; width:734px; top:372px; font-family:'Archivo Black', Inter, sans-serif; font-size:52px; letter-spacing:10px; }}
      #end-frame {{ position:absolute; left:237px; top:446px; width:520px; height:556px; overflow:hidden; border-radius:30px; box-shadow:0 14px 40px rgba(0,0,0,.18); }}
      #end-pack {{ width:100%; height:100%; object-fit:cover; }}
      #end-s {{ position:absolute; left:130px; width:734px; top:1020px; font-family:'Playfair Display', serif; font-style:italic; font-size:44px; line-height:1.15; }}
      #end-cta {{ position:absolute; left:130px; width:734px; top:1096px; }}
      #end-btn {{ display:inline-block; padding:16px 36px; border-radius:60px; background:var(--ink); color:var(--cream); font-family:Inter, sans-serif; font-weight:700; font-size:40px; }}
      #end-url {{ font-family:Inter, sans-serif; font-weight:700; font-size:44px; margin-top:8px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:600; font-size:40px; white-space:nowrap; margin-top:4px; }}
      #end-g {{ font-family:Inter, sans-serif; font-weight:600; font-size:40px; white-space:nowrap; margin-top:4px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-name">WEAR</div>
        <div id="end-frame"><img id="end-pack" src="assets/pack.jpg" /></div>
        <div id="end-s">Tar bort dålig lukt och fräschar upp.</div>
        <div id="end-cta"><div id="end-btn">Beställ Reset Wear idag.</div><div id="end-url">Beställ på resetlabs.se</div><div id="end-off">Spara upp till 45 % med paket</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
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
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\n{REL}/build/pack.jpg\nassets/brand/logo/reset-logo-vit-fran-v1.png\n")
print("tal:", " ".join(f"{x:.2f}" for x in T)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
