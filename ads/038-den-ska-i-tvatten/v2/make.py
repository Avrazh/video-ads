#!/usr/bin/env python3
"""038 v2 – Den ska i tvätten (WEAR, viral). Avraz manus V2. Evelina, eleven_v4, speed 1,2 (ingen uppsnabbning, bara kortare pauser).
Fraserna delas efter silencedetect (-35 dB, 0,2 s). Text i bild ordagrant rösten. Fyra källor, samma genom hela videon:
A dragkampen (Pexels 7717008), B tvätten (Pexels 4440711), C egna jeans (20261105_132230), D produktbilden.
Variationen kommer av olika sekunder och utsnitt. Bara röst.
Kör: python3 ads/038-den-ska-i-tvatten/v2/make.py && tools/hyperframes/render.sh ads/038-den-ska-i-tvatten/v2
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

VO = os.path.join(REPO, 'assets/audio/voiceover/reset-038-v2-evelina-v4.mp3')
VO_LEN = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VO],
                              capture_output=True, text=True).stdout)
log = subprocess.run(['ffmpeg', '-nostdin', '-i', VO, '-af', 'silencedetect=n=-35dB:d=0.2', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
SPEECH, t0 = [], 0.0
for a, b in zip(ss, se):
    SPEECH.append((t0, a)); t0 = b
if VO_LEN - t0 > 0.3: SPEECH.append((t0, VO_LEN))
assert len(SPEECH) == 13, SPEECH
PRE, POST = 0.05, 0.08
# paus före frasen (s); längre före "Nej" (två repliker), svaret, frågan "Men luktar det bara?", exemplet och delningen
GAPS = {1: 0.22, 2: 0.2, 3: 0.2, 5: 0.24, 6: 0.22, 11: 0.24}
pos, t = [], 0.0
for k, (a, b) in enumerate(SPEECH):
    a1 = max(0.0, a - PRE); b1 = min(VO_LEN, b + POST)
    if k: t = spoken_end + GAPS.get(k, 0.15) - (a - a1)
    pos.append((q(t), a1, b1 - a1))
    spoken_end = q(t) + (b - a1)
T = [p[0] for p in pos]
DUR = q(pos[-1][0] + pos[-1][2] + 1.3)
# tid i annonsen för ett ord inne i en fras (tid i röstfilen)
at = lambda k, vo_t: q(T[k] + vo_t - pos[k][1])
ins, fc = [], []
for i, (st, a1, ln) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(ln, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(ln-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-18:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

T_HELT = at(1, 3.05)       # "helt fin"
T_OCH = at(10, 18.40)      # "och fräschar upp"
ENDCARD = q(T[12] - 0.08)  # "Beställ Reset Wear idag."

A = 'stock-tvatt-hander-drar-i-bruna-manchesterbyxor.mp4'
Bv = 'stock-tvatt-hander-lagger-in-klader-stanger-luckan.mp4'
C = 'avraz-wear-sprayar-jeans-motljus.mp4'
FULL = (1.0, 0.5, 0.5)     # (utsnittets storlek, x-läge, y-läge)
# (starttid i annonsen, fil, start i filen, utsnitt, zoomrörelse)
CUTSPEC = [
    (0.0,    A,  3.15, FULL, 'punch'),                 # dragkampen, båda sidorna drar
    (T[1],   A, 15.3,  (0.70, 0.15, 0.22), 'punch'),   # "Nej" – tätt på händerna till vänster
    (T_HELT, A, 15.9,  (0.70, 0.90, 0.25), 'punch'),   # "helt fin" – händerna till höger
    (T[2],   A,  9.0,  FULL, 'punch'),                 # "Vem har rätt?"
    (T[3],   Bv, 0.45, FULL, 'punch'),                 # "Är det smutsigt?"
    (T[4],   Bv, 2.85, FULL, 'punch'),                 # "Tvätta." – luckan stängs
    (T[5],   A, 19.3,  (0.66, 0.5, 0.0), 'push'),      # "Men luktar det bara?" – tätt på byxorna
    (T[6],   C,  0.0,  FULL, 'push'),                  # "Ta jeans till exempel." – före sprayen
    (T[7],   C, 14.15, FULL, 'punch'),                 # "Spraya med Reset Wear"
    (T[8],   C,  5.0,  (0.66, 1.0, 0.36), 'punch'),    # "deodorant för kläderna" – tätt på flaskan och dimman
    (T[9],   C,  8.3,  FULL, 'punch'),                 # "Låt lufttorka." – ingen hand
    (T[10],  C, 11.05, FULL, 'push'),                  # "Reset Wear tar bort dålig lukt"
    (T_OCH,  C,  9.3,  (0.68, 0.12, 0.50), 'push'),    # "och fräschar upp" – tätt på jeansen, ingen hand
    (T[11],  A, 12.9,  FULL, 'punch'),                 # "Skicka till den du bråkar med."
    (at(11, 20.52), A, 13.75, (0.74, 0.5, 0.25), 'punch'),
    (ENDCARD, A, 16.0, FULL, None),                    # ligger bakom slutbilden
]
SEGS, CUTS = [], []
for i, (a, f, s, c, z) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, s, q(nxt - a), c, z)); CUTS.append(q(a))
ins, fc = [], []
for i, (f, s, d, (z, cx, cy), _) in enumerate(SEGS):
    ins += ['-ss', str(s), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f)]
    fc.append(f"[{i}:v]crop=iw*{z}:ih*{z}:(iw-iw*{z})*{cx}:(ih-ih*{z})*{cy},scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},"
              f"tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))
# slutbildens produktbild (D): aktuell WEAR-flaska ur Drive branding, beskuren runt flaskan
ff('-i', os.path.join(REPO, 'assets/images/packshots/ai-wear-flaska-ljus-bakgrund.png'), '-vf', 'crop=800:923:227:175,scale=1040:1200:flags=lanczos',
   '-q:v', '2', os.path.join(B, 'pack.jpg'))

PH = [
    (T[0],  'Den ska i<br><span class="hl">tvätten!</span>', 'hook'),
    (T[1],  '”Nej, den är ju<br><span class="hl">helt fin.</span>”', 'w'),
    (T[2],  'Vem har rätt?', 'w'),
    (T[3],  'Är det smutsigt?', 'w'),
    (T[4],  '<span class="hl">Tvätta.</span>', 'w'),
    (T[5],  'Men luktar<br>det <span class="hl">bara?</span>', 'w'),
    (T[6],  'Ta <span class="hl">jeans</span><br>till exempel.', 'top'),
    (T[7],  'Spraya med<br>Reset Wear,', 'top'),
    (T[8],  'deodorant<br>för kläderna.', 'top'),
    (T[9],  'Låt lufttorka.', 'top'),
    (T[10], 'Reset Wear tar<br>bort dålig lukt', 'top sm'),
    (T_OCH, 'och <span class="hl">fräschar upp.</span>', 'top sm'),
    (T[11], 'Skicka till den<br>du bråkar med.', 'w'),
]
PH[1] = (PH[1][0], PH[1][1].replace('”', ''), PH[1][2])   # inga citattecken: texten exakt som rösten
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
    if z == 'push':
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
    <!-- 038 v2 "Den ska i tvätten" (Evelina) – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ink); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 40%; z-index:0; }}
      /* säker yta: högst 68 % av bredden, lite till vänster, mellan 13 % och 72 % av höjden */
      .cap {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .cap.hook {{ top:1110px; }}
      .cap.w {{ top:1130px; }}
      .cap.top {{ top:280px; }}   /* jeansdemon: texten på väggen, så att flaskan aldrig täcks */
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:70px; line-height:1.1; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .sm .pill {{ font-size:60px; }}
      .hook .pill {{ font-size:90px; padding:26px 38px; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--ink); background:var(--cream); }}
      #end-logo {{ position:absolute; left:347px; top:262px; width:300px; filter:brightness(0); }}
      #end-name {{ position:absolute; left:130px; width:734px; top:390px; font-family:'Archivo Black', Inter, sans-serif; font-size:52px; letter-spacing:10px; }}
      #end-frame {{ position:absolute; left:237px; top:470px; width:520px; height:600px; overflow:hidden; border-radius:30px; box-shadow:0 14px 40px rgba(0,0,0,.18); }}
      #end-pack {{ width:100%; height:100%; object-fit:cover; }}
      #end-s {{ position:absolute; left:130px; width:734px; top:1092px; font-family:'Playfair Display', serif; font-style:italic; font-size:44px; line-height:1.15; }}
      #end-cta {{ position:absolute; left:130px; width:734px; top:1210px; }}
      #end-btn {{ display:inline-block; padding:16px 36px; border-radius:60px; background:var(--ink); color:var(--cream); font-family:Inter, sans-serif; font-weight:700; font-size:40px; }}
      #end-url {{ font-family:Inter, sans-serif; font-weight:700; font-size:36px; margin-top:8px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:600; font-size:30px; margin-top:4px; }}
      #end-g {{ font-family:Inter, sans-serif; font-weight:600; font-size:30px; margin-top:4px; }}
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
        <div id="end-cta"><div id="end-btn">Beställ Reset Wear idag.</div><div id="end-url">resetlabs.se</div><div id="end-off">Spara upp till 45 % med paket</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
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
print("tal:", " ".join(f"{x:.2f}" for x in T)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| och {T_OCH} | slutbild {ENDCARD} | längd {DUR}")
