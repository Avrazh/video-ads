#!/usr/bin/env python3
"""045 v2 (CD video runda 1) – Detaljen som inte syns (WEAR + MOVE, viral). Magnus, eleven_v4, speed 1,2.
Manus: 2026-12-25_RESET-WEAR-MOVE_Detaljen-som-inte-syns_v1.pdf. Bara Avraz klippbank 2026-12-25.
Kör: python3 ads/045-detaljen-som-inte-syns/v2/make.py && tools/hyperframes/render.sh ads/045-detaljen-som-inte-syns/v2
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

# ---- röst: fraser i röstfilen (silencedetect), "Spraya lätt," och "låt lufttorka." delas för att ge plats åt 028
VO = os.path.join(REPO, 'assets/audio/voiceover/reset-045-v1-magnus-v4.mp3')
SPEECH = [(0.04, 2.51), (2.89, 3.54), (3.95, 6.43), (6.77, 8.44), (8.71, 10.22), (10.50, 11.40), (11.46, 12.50),
          (12.80, 15.23), (15.71, 20.16), (20.53, 22.23), (22.53, 24.82)]
#        paus före frasen (s); 1,0 s utan ny röst före "låt lufttorka."
GAPS = [0, 0.2, 0.2, 0.15, 0.15, 0.15, 0.95, 0.15, 0.2, 0.15, 0.15]
PRE, POST = 0.03, 0.06
pos, end = [], 0.0
for k, (a, b) in enumerate(SPEECH):
    a1 = max(0.0, a - PRE); b1 = b + POST
    if k == 5: b1 = b           # ingen överlapp i delningen
    if k == 6: a1 = a
    t = q(end + GAPS[k] - (a - a1)) if k else 0.0
    pos.append((t, a1, b1 - a1))
    end = t + (b - a1)
T = [p[0] for p in pos]
at = lambda k, vo_t: q(pos[k][0] + vo_t - pos[k][1])
SPOKEN_END = end
ENDCARD = q(SPOKEN_END + 0.1)
DUR = q(ENDCARD + 2.1)
ins, fc = [], []
for i, (st, a1, ln) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(ln, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.015,afade=t=out:st={round(ln-0.03,3)}:d=0.03,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

# ---- bild
F = lambda n: next(f for f in os.listdir(FOOT) if f.endswith(f'-20261225-{n}.mp4'))
FULL = (1.0, 0.5, 0.5)                       # (utsnittets storlek, x-läge, y-läge)
SILENT = q(pos[5][0] + pos[5][2])            # efter "Spraya lätt,": 028 utan ny röst
ORDET_RENT, KAVAJEN, SKORNA = at(2, 4.95), at(3, 7.80), at(4, 9.72)
OCH, VET, OM = at(7, 14.38), at(8, 17.28), at(8, 18.52)
# (starttid, klipp, start i källan, utsnitt, sort: ''/push/fit/freeze)
CUTSPEC = [
    (0.0,        '045', 0.9,  (0.77, 0.5, 0.25), 'push'),   # större ansikte och kavaj i hooken
    (T[1],       '044', 2.1,  FULL, ''),
    (T[2],       '044', 0.1,  (0.75, 0.47, 0.5), ''),        # kavajknäppningen, ansiktet kvar
    (ORDET_RENT, '045', 2.5,  (0.86, 0.5, 0.2), ''),
    (T[3],       '025', 0.8,  FULL, 'fit'),                  # WEAR-etiketten, texten under flaskan
    (KAVAJEN,    '052', 0.7,  FULL, ''),
    (T[4],       '029', 1.0,  FULL, ''),
    (SKORNA,     '035', 3.2,  FULL, ''),
    (T[5],       '052', 0.0,  FULL, ''),
    (SILENT,     '028', 1.2,  FULL, ''),
    (T[6],       '052', 1.0,  FULL, ''),
    (T[7],       '056', 1.5,  FULL, ''),
    (OCH,        '057', 2.5,  FULL, ''),
    (T[8],       '035', 1.0,  FULL, ''),                     # 1,0 i stället för 1,8: huvudet går fritt från texten
    (VET,        '006', 0.5,  FULL, ''),                     # väljer beige kavaj bland plaggen
    (OM,         '039', 0.2,  FULL, ''),                     # tar av kavajen
    (T[9],       '044', 0.9,  FULL, 'push'),
    (T[10],      '057', 2.45, FULL, ''),                     # 2,45 i stället för 2,0: ansiktet går fritt från texten
    (ENDCARD,    '057', 3.1,  FULL, 'freeze'),
]
SEGS, CUTS = [], []
for i, (a, n, s, c, z) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((F(n), s, q(nxt - a), c, z)); CUTS.append(q(a))
ins, fc = [], []
for i, (f, s, d, (z, cx, cy), kind) in enumerate(SEGS):
    # högsta längd ur källan (sedan hålls sista rutan): 052 innan flaskan lyfts mot kavajen igen, 057 innan flaskorna lutas
    cap = {(T[6], 0.72), (T[10], 1.9)}
    use = next((m for c, m in cap if c == CUTS[i]), d + 0.1)
    ins += ['-ss', str(s), '-t', str(round(min(use, d + 0.1), 4)), '-i', os.path.join(FOOT, f)]
    k = d / 0.72 if CUTS[i] == T[6] else 1.0     # 052 1,0–1,72 något långsammare
    tail = f"fps={FPS},tpad=stop_mode=clone:stop_duration=3,trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p[v{i}]"
    if kind == 'freeze':
        fc.append(f"[{i}:v]scale=1080:1920,setsar=1,trim=end_frame=1,setpts=PTS-STARTPTS,{tail}")
    elif kind == 'fit':
        fc.append(f"[{i}:v]split[b{i}][f{i}];[b{i}]scale=1080:1920,boxblur=30:3,eq=brightness=-0.12[bg{i}];"
                  f"[f{i}]scale=800:1422:flags=lanczos,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':"
                  f"a='255*clip(min(min(X,W-X),H-Y)/110,0,1)'[fg{i}];[bg{i}][fg{i}]overlay=140:0,setsar=1,setpts=PTS-STARTPTS,{tail}")
    else:
        fc.append(f"[{i}:v]crop=iw*{z}:ih*{z}:(iw-iw*{z})*{cx}:(ih-ih*{z})*{cy},scale=1080:1920:flags=lanczos,setsar=1,setpts={k}*(PTS-STARTPTS),{tail}")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

# ---- text: rösten ordagrant, en rad per bild (klass = höjdläge)
PH = [
    (T[0],       'Vad syns aldrig<br>i en <span class="hl">outfitvideo?</span>', 'low hook'),
    (T[1],       '<span class="hl">Lukten.</span>', 'low big'),
    (T[2],       'Så fräschar du upp', 'y66'),
    (ORDET_RENT, 'det som redan<br>är <span class="hl">rent.</span>', 'low'),
    (T[3],       'Reset Wear för', 'y64'),
    (KAVAJEN,    'kavajen.', 'low'),
    (T[4],       'Reset Move för', 'top'),
    (SKORNA,     'skorna.', 'mid'),
    (T[5],       'Spraya lätt,', 'low'),
    (SILENT,     'Spraya lätt,', 'top moved'),
    (T[6],       'låt lufttorka.', 'low'),
    (T[7],       'Båda tar bort<br>dålig lukt', 'low'),
    (OCH,        'och <span class="hl">fräschar upp.</span>', 'top'),
    (T[8],       'Du som vårdar<br>dina favoriter', 'top'),
    (VET,        'vet att stil handlar', 'low'),
    (OM,         'om mer än<br>nya kläder.', 'low'),
    (T[9],       'Skicka till någon<br>med <span class="hl">bra stil.</span>', 'low'),
    (T[10],      'Beställ Reset Wear<br>och Move idag.', 'top'),
]
TXT = [(PH[i][0], PH[i + 1][0] if i + 1 < len(PH) else ENDCARD, PH[i][1], PH[i][2]) for i in range(len(PH))]
half = lambda x: max(0.0, round(x - 0.5 / FPS, 4))
caps, js = [], []
add = js.append
for i, (a, b, html, kind) in enumerate(TXT):
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" data-start="{half(a)}" data-duration="{round(half(b) - half(a), 4)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    if i and html != TXT[i - 1][2]:
        add(f'tl.fromTo("#p{i}", {{scale:1.18, opacity:0}}, {{scale:1, opacity:1, duration:0.18, ease:"back.out(1.8)"}}, {max(0.01, round(q(a) - 2 / FPS, 4))});')
# samma rad byter höjd mellan 052 och 028: den glider upp, så att den inte ser ut som en ny rad
moved = next(i for i, t in enumerate(TXT) if t[3] == 'top moved')
add(f'tl.fromTo("#p{moved}", {{y:924}}, {{y:0, duration:0.25, ease:"power2.inOut", immediateRender:false}}, {half(TXT[moved][0])});')
add('tl.fromTo("#p0", {scale:1.08, opacity:1}, {scale:1, opacity:1, duration:0.35, ease:"power2.out"}, 0);')
for i, c in enumerate(CUTS):
    if SEGS[i][4] == 'push':
        add(f'tl.fromTo("#base", {{scale:1.0}}, {{scale:1.05, duration:{round(CUTS[i + 1] - c - 0.04, 4)}, ease:"none", immediateRender:false}}, {half(c)});')
    else:
        add(f'tl.set("#base", {{scale:1}}, {half(c)});')
add(f'tl.fromTo("#end-top", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.3, ease:"power2.out"}}, {ENDCARD});')
add(f'tl.fromTo("#end-cta", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.3, ease:"power3.out"}}, {q(ENDCARD + 0.1)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 045 v2 "Detaljen som inte syns" (Magnus) – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ink); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 40%; z-index:0; }}
      /* säker yta: högst 68 % av bredden, lite till vänster, mellan 13 % och 72 % av höjden */
      .cap {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .top {{ top:256px; }}
      .mid {{ top:962px; }}
      .low {{ top:1180px; }}
      .y64 {{ top:1228px; }}
      .y66 {{ top:1262px; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:58px; line-height:1.12; padding:20px 28px; border-radius:24px; white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); }}
      .top .pill {{ font-size:52px; padding:16px 26px; }}
      .top.moved .pill {{ font-size:58px; padding:20px 28px; }}
      .hook .pill {{ font-size:66px; }}
      .big .pill {{ font-size:96px; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--ink); }}
      #end-top {{ position:absolute; left:130px; width:734px; top:258px; }}
      #end-name {{ display:inline-flex; align-items:center; gap:18px; padding:14px 30px; border-radius:24px; background:var(--cream); box-shadow:0 14px 40px rgba(0,0,0,.4);
                   font-family:'Archivo Black', Inter, sans-serif; font-size:44px; white-space:nowrap; }}
      #end-name img {{ width:190px; filter:brightness(0); }}
      #end-cta {{ position:absolute; left:130px; width:734px; top:1270px; }}
      #end-box {{ display:inline-block; padding:18px 24px; border-radius:30px; background:rgba(28,26,24,.94); color:var(--cream); box-shadow:0 14px 40px rgba(0,0,0,.4); }}
      #end-btn {{ font-family:'Archivo Black', Inter, sans-serif; font-size:44px; line-height:1.2; white-space:nowrap; }}
      #end-g {{ font-family:Inter, sans-serif; font-weight:600; font-size:40px; white-space:nowrap; margin-top:6px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="end" class="clip" data-start="{half(ENDCARD)}" data-duration="{round(DUR - half(ENDCARD), 4)}" data-track-index="50">
        <div id="end-top"><div id="end-name"><img src="assets/reset-logo-vit-fran-v1.png" />WEAR + MOVE</div></div>
        <div id="end-cta"><div id="end-box"><div id="end-btn">Beställ på resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div></div>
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
for (a, b, h, k) in TXT: print(f"{a:6.2f} {b:6.2f} {re.sub('<br>', ' ', re.sub('</?span[^>]*>', '', h))}")
print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
