#!/usr/bin/env python3
"""046 v3 (Avraz: nytt klipp vid "Nu är det din tur") – Huskurer från 0 till 10 (MOVE, viral). Evelina, eleven_v4, speed 1,2.
Kör: python3 ads/046-huskurer-0-till-10/v3/make.py && tools/hyperframes/render.sh ads/046-huskurer-0-till-10/v3
"""
import os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO); B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
A = lambda p: os.path.join(REPO, 'assets', p)
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

# ---- röst: (start, slut) i röstfilen enligt silencedetect, och pausen före frasen
VO = A('audio/voiceover/reset-046-v1-evelina-v4.mp3')
SPEECH = [(0.0, 1.97, 0), (2.19, 3.48, .12), (4.01, 5.95, .2), (6.29, 8.01, .14), (8.55, 9.16, .22), (9.39, 10.43, .14),
          (10.87, 11.76, .18), (12.32, 13.19, .3), (13.51, 14.79, .14), (15.22, 15.69, .2), (16.12, 17.15, .38), (17.39, 18.97, .14),
          (19.33, 19.83, .2), (20.19, 22.97, .38), (23.35, 23.77, .22), (24.28, 25.39, .42), (25.95, 29.18, .22), (29.55, 30.14, .18),
          (30.38, 32.97, .14), (33.41, 34.14, .2), (34.55, 37.22, .35), (37.59, 39.28, .2)]
PRE, POST = 0.04, 0.07
pos, end = [], 0.0
for a, b, gap in SPEECH:
    a1 = max(0.0, a - PRE); t = q(max(0.0, end + gap - (a - a1)))
    pos.append((t, a1, b + POST - a1)); end = t + (b - a1)
T = [p[0] for p in pos]
at = lambda k, vo_t: q(pos[k][0] + vo_t - pos[k][1])
DUR = q(end + 1.9)
ins, fc = [], []
for i, (st, a1, ln) in enumerate(pos):
    ins += ['-ss', f'{a1:.3f}', '-t', f'{ln:.3f}', '-i', VO]; ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.015,afade=t=out:st={ln-0.03:.3f}:d=0.03,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

# ---- bild: (start, fil, sekund i källan, utsnitt (storlek, x, y), inzoomning till)
FR = 'video/footage/ai-huskur-kvinna-hittar-sneakers-i-frysen.mp4'
KB = 'images/lifestyle/ai-huskur-sneakers-bredvid-kottbullar.jpg'
KB2 = 'images/lifestyle/ai-huskur-sneakers-bredvid-kottbullar-2.jpg'
TP = 'images/lifestyle/ai-move-tidningspapper-i-loparskor.jpg'
BI = 'video/footage/ai-bikarbonat-halls-i-sko.mp4'
GR = 'video/footage/stock-sneakers-vadras-i-graset.mp4'
RE = 'video/footage/stock-hand-glider-ner-regnig-ruta.mp4'
M1 = 'video/footage/stock-mormor-glasogon-tittar-ner.mp4'
M2 = 'video/footage/stock-mormor-ler-mot-kameran.mp4'
HA = 'video/footage/avraz-move-sprayar-skor-i-hallen.mp4'
VI = 'video/footage/avraz-move-grundaren-sprayar-vit-sneaker.mp4'
FULL = (1.0, .5, .5)
SMIDIGA, BETYG = at(2, 4.95), at(3, 6.88)
SVERIGE, FRASCH = at(13, 21.60), at(16, 28.22)
TA, SVAR = at(18, 31.00), at(18, 32.20)
CUTS = [
    (0.0, FR, 2.3, FULL, 1.05),
    (T[2], GR, 5.0, FULL, 1.0), (SMIDIGA, BI, 0.9, FULL, 1.0),
    (T[3], M1, 0.0, FULL, 1.0),
    (T[4], KB, 0, FULL, 1.05), (T[5], KB2, 0, FULL, 1.05), (T[6], KB2, 0, (.72, .9, .6), 1.05),
    (T[7], TP, 0, FULL, 1.05), (T[8], 'video/footage/stock-tidning-bladdras-upp.mp4', 2.5, (.5, .1, 1.0), 1.0), (T[9], TP, 0, (.62, .45, .55), 1.05),
    (T[10], BI, 3.0, FULL, 1.0), (T[11], BI, 5.1, 'rev', 1.0),   # baklänges: pulvret far upp ur skon
    (T[12], BI, 8.7, (.6, .6, 1.0), 1.05),
    (T[13], GR, 12.0, (.72, .3, .55), 1.0), (SVERIGE, RE, 2.6, FULL, 1.0),
    (T[15], 'video/footage/stock-kvinna-orange-troja-funderar.mp4', 0.2, FULL, 1.0),
    (T[16], HA, 26.7, FULL, 1.0), (FRASCH, VI, 7.2, FULL, 1.0),
    (T[17], VI, 1.6, (.88, .5, 0), 1.0), (at(18, 30.36), HA, 0.3, FULL, 1.0),
    (TA, 'video/footage/stock-tar-av-vita-sneakers.mp4', 0.6, FULL, 1.0), (SVAR, M2, 0.0, FULL, 1.0),
    (T[20], FR, 6.2, (.8, .75, .35), 1.05),
    (T[21], 'images/packshots/ai-move-rosa-staende.jpg', 0, 'end', 1.0),
]
ins, fc = [], []
for i, (a, f, s, c, z) in enumerate(CUTS):
    d = q((CUTS[i + 1][0] if i + 1 < len(CUTS) else DUR) - a)
    ins += (['-loop', '1', '-framerate', str(FPS), '-t', str(d + .2)] if f.endswith('.jpg') else ['-ss', str(s), '-t', str(d + .2)]) + ['-i', A(f)]
    tail = f"fps={FPS},tpad=stop_mode=clone:stop_duration=3,trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{i}]"
    if c == 'end':
        fc.append(f"[{i}:v]split[b{i}][f{i}];[b{i}]scale=1080:1920,boxblur=60:4[bg{i}];[f{i}]scale=480:853:flags=lanczos,format=yuva420p,"
                  f"geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*clip(min(min(X,W-X),min(Y,H-Y))/60,0,1)'[fg{i}];[bg{i}][fg{i}]overlay=257:283,{tail}")
    else:
        rev = 'reverse,' if c == 'rev' else ''
        k, cx, cy = FULL if rev else c
        fc.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,crop=iw*{k}:ih*{k}:(iw-iw*{k})*{cx}:(ih-ih*{k})*{cy},"
                  f"scale=1080:1920:flags=lanczos,{rev}setpts=PTS-STARTPTS,{tail}")
fc.append("".join(f"[v{i}]" for i in range(len(CUTS))) + f"concat=n={len(CUTS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

# ---- text: rösten ordagrant (talen med siffror). top = under poängraden, hi = överst, low = nedre
TOM = '<span class="tom"></span> av 10'
PH = [
    (T[0], 'Huskurer mot<br>luktande skor,', 'hi hook'), (T[1], 'från 0 till 10.', 'hi hook'),
    (T[2], 'Betyget gäller', 'hi'), (SMIDIGA, 'hur <span class="hl">smidiga</span> de är,', 'low'),
    (T[3], 'och den sista', 'top'), (BETYG, 'betygsätter <span class="hl">du.</span>', 'top'),
    (T[4], 'Frysen,', 'top'), (T[5], 'bredvid köttbullarna.', 'top'), (T[6], '2 av 10.', 'top num'),
    (T[7], 'Tidningspapper,', 'top'), (T[8], 'om du hittar<br>en tidning.', 'top'), (T[9], '4 av 10.', 'top num'),
    (T[10], 'Bikarbonat,', 'top'), (T[11], 'men du ska få<br>ut det också.', 'top'), (T[12], '5 av 10.', 'top num'),
    (T[13], 'Solen är gratis,', 'top'), (SVERIGE, 'men vi bor<br>i Sverige.', 'top'), (T[14], '7 av 10.', 'top num'),
    (T[15], 'Nu är det <span class="hl">din tur.</span>', 'low'),
    (T[16], 'Reset Move tar bort<br>dålig lukt,', 'hi'), (FRASCH, 'och <span class="hl">fräschar upp.</span>', 'lo2'),
    (T[17], 'Spraya,', 'lo2'), (at(18, 30.36), 'låt torka,', 'low'), (TA, 'och ta av dig skorna', 'hi'), (SVAR, 'hos svärmor.', 'hi'),
    (T[19], 'Vad ger du den?', 'hi'),
    (T[20], 'Skicka till den<br>som alltid har<br>ett <span class="hl">husmorstips.</span>', 'mitt'),
    (T[21], 'Beställ Reset Move idag.', 'hi'),
]
half = lambda x: max(0.0, round(x - .5 / FPS, 4))
els, js = [], []
def el(i, cls, a, b, inner, track, anim='pop'):
    els.append(f'      <div id="{i}" class="clip {cls}" data-start="{half(a)}" data-duration="{round(half(b)-half(a),4)}" data-track-index="{track}"><div class="in" id="{i}i">{inner}</div></div>')
    if anim: js.append(f'tl.fromTo("#{i}i", {{scale:{1.5 if anim=="slam" else 1.12}, opacity:0}}, {{scale:1, opacity:1, duration:{.2 if anim=="slam" else .14}, ease:"back.out(1.8)"}}, {max(.01, round(q(a)-1/FPS,4))});')
for i, (a, h, k) in enumerate(PH):
    b = PH[i + 1][0] if i + 1 < len(PH) else DUR
    el(f'c{i}', f'cap {k}', a, b, h, 10 + i, None if i == 0 else ('slam' if 'num' in k else 'pop'))
# tomt betyg: under hela frågan, och när tittaren får turen
el('t1', 'plate p1', T[15], T[16], TOM, 60, 'slam'); el('t2', 'plate p2', T[19], T[20], TOM, 61, 'slam')
# poängraden: fem rutor från "och den sista" till sista betyget
rad = "".join(f'<span class="r" id="r{n}"><b id="rb{n}">{v}</b></span>' for n, v in enumerate(['2', '4', '5', '7', '?']))
el('rad', 'rad', T[3], T[15], rad, 62)
for n, k in enumerate((6, 9, 12, 14)):
    js.append(f'tl.fromTo("#rb{n}", {{opacity:0, scale:2}}, {{opacity:1, scale:1, duration:.2}}, {T[k]});')
    js.append(f'tl.set("#r{n}", {{backgroundColor:"#e9c98f"}}, {T[k]});')
js.append(f'tl.fromTo("#r4", {{scale:1}}, {{scale:1.22, duration:.2, yoyo:true, repeat:3}}, {BETYG});')
for i, (a, f, s, c, z) in enumerate(CUTS):
    b = CUTS[i + 1][0] if i + 1 < len(CUTS) else DUR
    js.append(f'tl.fromTo("#base", {{scale:1}}, {{scale:{z}, duration:{round(b-a-.04,4)}, ease:"none", immediateRender:false}}, {half(a)});' if z > 1 else f'tl.set("#base", {{scale:1}}, {half(a)});')
E0 = T[21]
els.append(f'''      <div id="end" class="clip" data-start="{half(E0)}" data-duration="{round(DUR-half(E0),4)}" data-track-index="63"><div id="endb">
        <div class="t">Tar bort dålig lukt<br>och fräschar upp.</div><div class="o">Spara upp till 45 % med paket</div><div class="b">Beställ på resetlabs.se</div><div class="g">60 dagars pengarna-tillbaka-garanti</div></div></div>''')
js.append(f'tl.fromTo("#endb", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3}}, {q(E0+.15)});')
html = f"""<!doctype html>
<html lang="sv"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 046 v3 – genererad av make.py, ändra där. -->
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#1c1a18; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; color:#1c1a18; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 55%; }}
      .cap, .plate, .rad {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .hi {{ top:250px; }} .top {{ top:372px; }} .low {{ top:1190px; }} .mitt {{ top:1010px; }} .lo2 {{ top:1270px; }}
      .cap .in, .plate .in {{ display:inline-block; background:#f3ede3; font-family:'Archivo Black', Inter, sans-serif; font-size:56px; line-height:1.12;
        padding:18px 28px; border-radius:24px; white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); }}
      .hook .in {{ font-size:68px; }}
      .num .in, .plate .in {{ background:#1c1a18; color:#f3ede3; font-size:112px; padding:14px 40px 20px; }}
      .p1 {{ top:1316px; }} .p2 {{ top:366px; }} .p2 .in {{ font-size:84px; }}
      .tom {{ display:inline-block; width:1em; height:.86em; border:7px dashed #e9c98f; border-radius:18px; vertical-align:-.08em; }}
      .rad {{ top:250px; }} .rad .in {{ display:flex; justify-content:center; gap:16px; }}
      .r {{ width:92px; height:92px; border-radius:20px; background:rgba(243,237,227,.88); display:flex; align-items:center; justify-content:center;
        font-family:'Archivo Black', Inter, sans-serif; font-size:56px; box-shadow:0 8px 24px rgba(0,0,0,.35); }}
      #r4 {{ background:#1c1a18; color:#e9c98f; border:5px dashed #e9c98f; }}
      .r b {{ font-weight:400; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; left:110px; width:774px; top:1072px; z-index:59; text-align:center; }}
      #endb {{ display:inline-block; background:rgba(28,26,24,.95); color:#f3ede3; border-radius:30px; padding:24px 26px; white-space:nowrap; }}
      #endb .t {{ font-family:'Archivo Black'; font-size:48px; line-height:1.15; }} #endb .o {{ font-size:42px; font-weight:600; margin-top:12px; }}
      #endb .b {{ font-family:'Archivo Black'; font-size:46px; background:#e9c98f; color:#1c1a18; border-radius:20px; padding:12px 22px; margin:16px 0; }}
      #endb .g {{ font-size:40px; font-weight:600; }}
    </style></head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(els)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="70"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + '      ').join(js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body></html>
"""
open(os.path.join(HERE, 'index.html'), 'w').write(html)
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\n")
for i, (a, h, k) in enumerate(PH): print(f"{a:6.2f} {re.sub('<[^>]*>', ' ', h)}")
print('klipp', ' '.join(f'{c[0]:.2f}' for c in CUTS), 'längd', DUR)
