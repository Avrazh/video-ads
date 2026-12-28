#!/usr/bin/env python3
"""038 v5 – Den ska i tvätten, Instagram-version med rabattkod (test, Avraz 2026-12-28). Som v3 fram till slutet, men
erbjudandet står som en stor fast skylt genom hela videon, och rösten slutar "Kommentera Reset, så får du tio procent rabatt."
v5: nytt slut i rösten, "Reset" uttalades fel i v4 (skrivet "Ree-set" i ElevenLabs-texten).
Bara för Instagram: TikTok använder v3.
Om v3:
Ändrat mot v2 (Avraz): jeansdemon är ny, ur klippbanken 2026-12-25 (samma jeans, samma person, grundaren med ansikte).
CD:s gärna-punkter: ingen hand eller dimma under "Låt lufttorka", raderna på slutbilden minst 40 px.
Källor: A dragkampen (Pexels 7717008), B tvätten (Pexels 4440711), J1–J4 jeansdemon (004, 005, 007, 008), D produktbilden.
Kör: python3 ads/038-den-ska-i-tvatten/v5/make.py && tools/hyperframes/render.sh ads/038-den-ska-i-tvatten/v5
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
VO2 = os.path.join(REPO, 'assets/audio/voiceover/reset-038-v5-kommentera-evelina-v4.mp3')   # bara slutet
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
SPEECH[11:] = [(3.86, 5.12), (5.29, 6.99)]   # ur VO2: "Kommentera Reset," · "så får du tio procent rabatt."
PRE, POST = 0.05, 0.08
# paus före frasen (s); längre före "Nej" (två repliker), svaret, frågan "Men luktar det bara?", exemplet och delningen
GAPS = {1: 0.22, 2: 0.2, 3: 0.2, 5: 0.24, 6: 0.22, 11: 0.3, 12: 0.16}
pos, t = [], 0.0
for k, (a, b) in enumerate(SPEECH):
    a1 = max(0.0, a - PRE); b1 = b + POST if k >= 11 else min(VO_LEN, b + POST)
    if k: t = spoken_end + GAPS.get(k, 0.15) - (a - a1)
    pos.append((q(t), a1, b1 - a1))
    spoken_end = q(t) + (b - a1)
T = [p[0] for p in pos]
DUR = q(pos[-1][0] + pos[-1][2] + 1.9)
# tid i annonsen för ett ord inne i en fras (tid i röstfilen)
at = lambda k, vo_t: q(T[k] + vo_t - pos[k][1])
ins, fc = [], []
for i, (st, a1, ln) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(ln, 3)), '-i', VO2 if i >= 11 else VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(ln-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-18:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

T_HELT = at(1, 3.05)       # "helt fin"
T_OCH = at(10, 18.40)      # "och fräschar upp"
ENDCARD = q(T[12] - 0.08)  # "så får du tio procent rabatt."

A = 'stock-tvatt-hander-drar-i-bruna-manchesterbyxor.mp4'
Bv = 'stock-tvatt-hander-lagger-in-klader-stanger-luckan.mp4'
J004 = 'avraz-wear-jeans-framifran-spray-20261225-004.mp4'
J005 = 'avraz-wear-hanging-jeans-pa-stallning-20261225-005.mp4'
J007 = 'avraz-wear-flaska-i-hand-garderob-20261225-007.mp4'
J008 = 'avraz-wear-grundaren-sprayar-jeans-20261225-008.mp4'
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
    (T[6],   J005, 0.0,  FULL, 'push'),                # "Ta jeans till exempel." – hänger upp jeansen, före flaskan
    (T[7],   J008, 0.0,  (0.80, 0.0, 0.0), 'punch'),    # "Spraya med Reset Wear" – ansikte, spray på jeansen
    (T[8],   J007, 1.5,  FULL, 'punch'),               # "deodorant för kläderna" – WEAR läsbart, jeansen bakom
    (T[9],   J005, 3.0,  (0.70, 0.0, 0.30), 'push'),   # "Låt lufttorka." – bara jeansen (handen utanför bild)
    (T[10],  J008, 1.8,  FULL, 'push'),                # "Reset Wear tar bort dålig lukt"
    (T_OCH,  J004, 1.6,  (0.58, 0.0, 0.80), 'push'),   # "och fräschar upp" – tätt på jeanstyget, ingen hand
    (T[11],  A, 12.9,  FULL, 'punch'),                 # "Kommentera Reset,"
    (ENDCARD, A, 16.0, FULL, None),                    # ligger bakom slutbilden
]
SEGS, CUTS = [], []
for i, (a, f, s, c, z) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, s, q(nxt - a), c, z)); CUTS.append(q(a))
ins, fc = [], []
for i, (f, s, d, (z, cx, cy), _) in enumerate(SEGS):
    k = max(1.0, d / 1.3) if f == J005 and s == 0.0 else 1.0
    ins += ['-ss', str(s), '-t', str(round((d + 0.1) / k, 4)), '-i', os.path.join(FOOT, f)]
    fc.append(f"[{i}:v]crop=iw*{z}:ih*{z}:(iw-iw*{z})*{cx}:(ih-ih*{z})*{cy},scale=1080:1920:flags=lanczos,setsar=1,setpts={k}*(PTS-STARTPTS),fps={FPS},"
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
    (T[8],  'deodorant för kläderna.', 'top one'),
    (T[9],  'Låt lufttorka.', 'top'),
    (T[10], 'Reset Wear tar<br>bort dålig lukt', 'top sm'),
    (T_OCH, 'och <span class="hl">fräschar upp.</span>', 'top sm'),
]
PH[1] = (PH[1][0], PH[1][1].replace('”', ''), PH[1][2])   # inga citattecken: texten exakt som rösten
TXT = [(PH[i][0], PH[i + 1][0] if i + 1 < len(PH) else T[11], PH[i][1], PH[i][2]) for i in range(len(PH))]
half = lambda x: max(0.0, round(x - 0.5 / FPS, 4))
caps, js = [], []
add = js.append
# skylten: erbjudandet, hela tiden fram till slutbilden; pulserar när rösten säger det
SKYLT = f'      <div id="skylt" class="clip" data-start="0" data-duration="{half(ENDCARD)}" data-track-index="40"><div id="sk">Kommentera RESET<br><b>få 10 % rabatt</b></div></div>'
for i, (a, b, html, kind) in enumerate(TXT):
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" data-start="{half(a)}" data-duration="{round(half(b) - half(a), 4)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    add(f'tl.fromTo("#p{i}", {{scale:1.3, opacity:0}}, {{scale:1, opacity:1, duration:0.2, ease:"back.out(2.2)"}}, {max(0.01, round(q(a) - 2 / FPS, 4))});')
caps.append(SKYLT)
add(f'tl.fromTo("#sk", {{scale:1}}, {{scale:1.1, duration:0.2, yoyo:true, repeat:3, ease:"power1.inOut"}}, {T[11]});')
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
    <!-- 038 v5 "Den ska i tvätten" (Evelina) – genererad av make.py, ändra där. -->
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
      .cap.top {{ top:424px; }}   /* jeansdemon: på väggen, under skylten */
      #skylt {{ position:absolute; left:130px; width:734px; top:250px; text-align:center; z-index:65; }}
      #sk {{ display:inline-block; background:#1c1a18; color:#f3ede3; font-family:'Archivo Black', Inter, sans-serif; font-size:56px; line-height:1.06; padding:10px 28px 14px; border-radius:22px; white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      #sk b {{ font-weight:400; color:#f0c97f; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:70px; line-height:1.1; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .sm .pill {{ font-size:60px; }}
      .cap.one {{ top:1356px; }}   /* en rad under flaskan */
      .one .pill {{ font-size:52px; white-space:nowrap; }}
      .hook .pill {{ font-size:90px; padding:26px 38px; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--ink); background:var(--cream); }}
      #end-logo {{ position:absolute; left:347px; top:250px; width:300px; filter:brightness(0); }}
      #end-name {{ position:absolute; left:130px; width:734px; top:372px; font-family:'Archivo Black', Inter, sans-serif; font-size:52px; letter-spacing:10px; }}
      #end-frame {{ position:absolute; left:237px; top:446px; width:520px; height:556px; overflow:hidden; border-radius:30px; box-shadow:0 14px 40px rgba(0,0,0,.18); }}
      #end-pack {{ width:100%; height:100%; object-fit:cover; }}
      #end-s {{ position:absolute; left:130px; width:734px; top:1020px; font-family:'Playfair Display', serif; font-style:italic; font-size:44px; line-height:1.15; }}
      #end-cta {{ position:absolute; left:130px; width:734px; top:1096px; }}
      #end-btn {{ display:inline-block; padding:16px 34px 18px; border-radius:30px; line-height:1.1; background:var(--ink); color:var(--cream); font-family:'Archivo Black', Inter, sans-serif; font-size:58px; white-space:nowrap; }}
      #end-btn b {{ font-weight:400; color:#f0c97f; }}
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
        <div id="end-cta"><div id="end-btn">Kommentera RESET<br><b>få 10 % rabatt</b></div><div id="end-off">på valfri produkt · resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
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
