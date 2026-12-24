#!/usr/bin/env python3
"""039 v2 – revision enligt Creative Director video runda 1 (samma röst, texter och tider; nya bilder, kortare slut).
039 – Gästen som stannade (HOME, viral). Magnus, eleven_v4, speed 1,2 (ingen uppsnabbning, bara kortare pauser).
Fraserna delas efter silencedetect (-35 dB, 0,2 s). Text i bild ordagrant rösten. Inga ansikten; bara röst.
Kör: python3 ads/039-gasten-som-stannade/v2/make.py && tools/hyperframes/render.sh ads/039-gasten-som-stannade/v2
"""
import os, re, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

VO = os.path.join(REPO, 'assets/audio/voiceover/reset-039-v1-magnus-v4.mp3')
VO_LEN = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VO],
                              capture_output=True, text=True).stdout)
log = subprocess.run(['ffmpeg', '-nostdin', '-i', VO, '-af', 'silencedetect=n=-35dB:d=0.2', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
SPEECH, t0 = [], 0.0
for a, b in zip(ss, se):
    SPEECH.append((t0, a)); t0 = b
if VO_LEN - t0 > 0.15: SPEECH.append((t0, VO_LEN))
assert len(SPEECH) == 12, SPEECH
PRE, POST = 0.05, 0.08
GAPS = {2: 0.24, 5: 0.22, 9: 0.24}      # lite längre paus före "Matoset", "Men lukten" och "Nu är soffan"
pos, t = [], 0.0
for k, (a, b) in enumerate(SPEECH):
    a1 = max(0.0, a - PRE); b1 = min(VO_LEN, b + POST)
    if k: t = pos[-1][3] + GAPS.get(k, 0.16) - (a - a1)
    pos.append((q(t), a1, b1 - a1, q(t) + (b - a1)))
T = [q(p[0] + (SPEECH[k][0] - p[1])) for k, p in enumerate(pos)]

# ordtider inom ett segment (stable-ts på rösten) – bara för text- och bildbyte mitt i en mening
def wt(seg, start): return q(T[seg] + start - SPEECH[seg][0])
T_VADRA = wt(4, 8.04)    # "vädra"
T_PUFFA = wt(4, 8.52)    # "och puffa"
T_FRAN = wt(6, 14.86)    # "från"
T_OCH = wt(8, 20.68)     # "och fräschar upp"
T_TYG = q(T[5] + 0.87)   # "sitta i tyget" – tätare beskärning

DUR = q(pos[-1][3] + 0.8)
ins, fc = [], []
for i, (st, a1, ln, _) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(ln, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(ln-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

PH = [
    (T[0],    'Alla gäster<br>gick.', 'top'),
    (T[1],    'En stannade<br><span class="hl">kvar.</span>', 'top'),
    (T[2],    '<span class="hl">Matoset.</span>', 'top'),
    (T[3],    'Så fräschar du<br>upp soffan.', 'top'),
    (T[4],    'Du kan plocka<br>undan,', 'top'),
    (T_VADRA, 'vädra', 'top'),
    (T_PUFFA, 'och puffa<br>kuddarna.', 'top'),
    (T[5],    'Men lukten kan<br>sitta i <span class="hl">tyget.</span>', 'top'),
    (T[6],    'Spraya Reset Home<br>på soffans textil,', 'top sm'),
    (T_FRAN,  'från tjugo till<br>trettio centimeter,', 'top sm'),
    (T[7],    'och låt lufttorka.', 'top sm'),
    (T[8],    'Reset Home<br>tar bort dålig lukt', 'top sm'),
    (T_OCH,   'och <span class="hl">fräschar upp.</span>', 'top sm'),
    (T[9],    'Nu är soffan redo<br>för nästa besök.', 'top sm'),
    (T[10],   'Spara till nästa<br>gång du får gäster.', 'top sm'),
]
ENDCARD = q(T[11] - 0.08)          # "Beställ Reset Home idag." – slutbilden

SPRAY = 'ai-home-hand-sprayar-soffa-och-sang.mp4'
DOOR = 'ai-home-dorr-oppnas-in-i-hemmet.mp4'
PALM = 'ai-home-hand-pa-kudde.mp4'
STILL_TYG = os.path.join(B, 'tyg.png')     # första rutan i sprayklippet, beskuren så att flaskan inte syns
ff('-i', os.path.join(FOOT, SPRAY), '-frames:v', '1', '-vf', 'crop=760:1351:0:330,scale=1080:1920:flags=lanczos', STILL_TYG)
STILL_TYG2 = os.path.join(B, 'tyg-nara.png')
ff('-i', os.path.join(FOOT, SPRAY), '-frames:v', '1', '-vf', 'crop=540:960:40:560,scale=1080:1920:flags=lanczos', STILL_TYG2)
# hooken: dörrklippet baklänges (1,3 → 0,0 s) = dörren stängs om samma vardagsrum
T_DORR = q(0.7)
DOOR_REV = os.path.join(B, 'dorr-stangs.mp4')
ff('-t', '1.3', '-i', os.path.join(FOOT, DOOR), '-vf', f'reverse,setpts=PTS*{(T[1] - T_DORR) / 1.3}', '-an',
   '-c:v', 'libx264', '-crf', '14', '-r', str(FPS), DOOR_REV)
# 16,9–20,0: sprayklippet i ett svep 0,25 → 2,85 s, lätt saktat så att kameran inte hinner lämna kudden
SPRAY_SVEP = os.path.join(B, 'spray-svep.mp4')
SVEP = 2.6 / (T[9] - T[8])      # källsekunder per annonssekund
ff('-ss', '0.25', '-t', '2.75', '-i', os.path.join(FOOT, SPRAY), '-vf', f'setpts=PTS/{SVEP},minterpolate=fps={FPS}:mi_mode=blend', '-an',
   '-c:v', 'libx264', '-crf', '14', SPRAY_SVEP)
FULL = (0.0, 1.0, 0.5)
# (starttid i annonsen, fil, start i filen, beskärning (y0, h, cx))
CUTSPEC = [
    (0.0,     'stock-gaster-man-vinkar-gar-fran-dorren-bakifran.mp4', 0.2, FULL),
    (T_DORR,  DOOR_REV, 0.0, FULL),
    (T[1],    DOOR, 3.1, FULL),
    (T[2],    'stock-mat-stekpanna-anga-pa-spisen.mp4', 1.2, (0.22, 0.74, 0.40)),
    (T[3],    DOOR, 3.0, (0.33, 0.64, 0.55)),
    (T[4],    'stock-tallrikar-hander-staller-i-diskmaskinen.mp4', 0.9, FULL),
    (T_VADRA, 'stock-fonster-kvinna-oppnar-bakifran-gardiner.mp4', 0.7, (0.22, 0.72, 0.62)),
    (T_PUFFA, 'stock-soffa-hand-lagger-kudde-pa-plats.mp4', 1.4, (0.14, 0.76, 0.62)),
    (T[5],    STILL_TYG, 0.0, FULL),
    (T_TYG,   STILL_TYG2, 0.0, FULL),
    (T[6],    SPRAY, 0.45, FULL),
    (T_FRAN,  SPRAY, 0.55, (0.08, 0.75, 0.78)),
    (T[7],    DOOR, 4.82, FULL),
    (T[8],    SPRAY_SVEP, 0.0, FULL),
    (T_OCH,   SPRAY_SVEP, round(T_OCH - T[8], 3), (0.0, 0.89, 0.55)),
    (T[9],    DOOR, 0.0, FULL),
    (T[10],   'stock-middag-dukat-bord-med-tanda-ljus.mp4', 0.3, FULL),
    (ENDCARD, 'stock-middag-dukat-bord-med-tanda-ljus.mp4', 2.3, FULL),
]
SEGS, CUTS = [], []
for i, (at, f, s, c) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, s, q(nxt - at), c)); CUTS.append(q(at))

ins, fc = [], []
for i, (f, s, d, (y0, h, cx)) in enumerate(SEGS):
    if f.endswith(('.jpg', '.png')):
        crop = "scale=1080:1920:flags=lanczos,setsar=1"
        ins += ['-loop', '1', '-framerate', str(FPS), '-t', str(d + 0.1), '-i', f]
        fc.append(f"[{i}:v]{crop},fps={FPS},trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    else:
        crop = f"crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale=1080:1920:flags=lanczos,setsar=1"
        ins += ['-ss', str(s), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f)]
        fc.append(f"[{i}:v]{crop},fps={FPS},tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))
# slutbildens produktbild: HOME-flaskan, skarp etikett (den suddiga flaskan i ai-home-kudde-narbild valdes bort)
ff('-i', os.path.join(REPO, 'assets/images/lifestyle/ai-home-hand-sprayar-kudde.jpg'), '-vf', 'crop=680:732:550:140,scale=1040:1120:flags=lanczos',
   '-q:v', '2', os.path.join(B, 'packshot.jpg'))

TXT = [(PH[i][0], PH[i + 1][0] if i + 1 < len(PH) else ENDCARD, PH[i][1], PH[i][2]) for i in range(len(PH))]
# v3: starttiderna läggs en halv bildruta före rutans tid – annars avrundas t.ex. 14,4667 till rutan EFTER klippbytet
# och den gamla texten ligger kvar en ruta in i nästa klipp. Animationen börjar två rutor tidigare så att texten syns på bytesrutan.
half = lambda x: max(0.0, round(x - 0.5 / FPS, 4))
caps, js = [], []
add = js.append
for i, (a, b, html, kind) in enumerate(TXT):
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" data-start="{half(a)}" data-duration="{round(half(b) - half(a), 4)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    add(f'tl.fromTo("#p{i}", {{scale:1.35, opacity:0}}, {{scale:1, opacity:1, duration:0.22, ease:"back.out(2.2)"}}, {max(0.01, round(q(a) - 2 / FPS, 4))});')
js[0] = 'tl.fromTo("#p0", {scale:1.12, opacity:1}, {scale:1, opacity:1, duration:0.3, ease:"power2.out"}, 0);'   # hooktexten syns från första bildrutan
add('tl.fromTo("#p0", {rotation:-3}, {rotation:0, duration:0.4, ease:"power2.out"}, 0.01);')
for i, c in enumerate(CUTS[:-1]):
    f = SEGS[i][0]
    if f.endswith(('.jpg', '.png')):   # stillbilder: jämn, långsam inzoomning
        add(f'tl.fromTo("#base", {{scale:1.0}}, {{scale:1.08, duration:{round(CUTS[i + 1] - c - 0.04, 4)}, ease:"none", immediateRender:false}}, {half(c)});')
    else:
        add(f'tl.fromTo("#base", {{scale:1.07}}, {{scale:1, duration:0.35, ease:"power2.out"{", immediateRender:false" if i else ""}}}, {half(c)});')
add(f'tl.set("#base", {{scale:1}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end", {{opacity:0}}, {{opacity:1, duration:0.15}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.35, ease:"power2.out"}}, {q(ENDCARD + 0.05)});')
add(f'tl.fromTo("#end-pack", {{scale:1.06}}, {{scale:1, duration:{round(DUR - ENDCARD - 0.05, 4)}, ease:"none"}}, {ENDCARD});')
add(f'tl.fromTo("#end-s", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, {q(ENDCARD + 0.35)});')
add(f'tl.fromTo("#end-cta", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.35, ease:"power3.out"}}, {q(ENDCARD + 0.1)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 039 v2 "Gästen som stannade" (Magnus) – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; --accent:#ead9b5; --night:#1c1a18; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--night); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; z-index:0; }}
      #veil {{ position:absolute; inset:0; z-index:40; background:linear-gradient(180deg, rgba(24,21,18,.9) 0%, rgba(24,21,18,.82) 32%, rgba(24,21,18,0) 42%); }}
      /* säker yta: högst 68 % av bredden, lite till vänster, mellan 13 % och 72 % av höjden */
      .cap {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .cap.hook {{ top:290px; }}
      .cap.top {{ top:270px; }}
      .cap.w {{ top:1110px; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:72px; line-height:1.1; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .sm .pill {{ font-size:62px; }}
      .hook .pill {{ font-size:70px; padding:24px 30px; }}
      .num {{ display:inline-block; background:var(--ink); color:var(--cream); border-radius:50%; width:1.25em; height:1.25em; line-height:1.25em;
              font-size:.8em; vertical-align:.1em; margin-right:.25em; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--ink); background:var(--cream); }}
      #end-logo {{ position:absolute; left:347px; top:270px; width:300px; filter:brightness(0); }}
      #end-name {{ position:absolute; left:130px; width:734px; top:398px; font-family:'Archivo Black', Inter, sans-serif; font-size:52px; letter-spacing:10px; }}
      #end-frame {{ position:absolute; left:237px; top:485px; width:520px; height:560px; overflow:hidden; border-radius:30px; box-shadow:0 14px 40px rgba(0,0,0,.18); }}
      #end-pack {{ width:100%; height:100%; object-fit:cover; }}
      #end-s {{ position:absolute; left:130px; width:734px; top:1064px; font-family:'Playfair Display', serif; font-style:italic; font-size:50px; line-height:1.15; }}
      #end-cta {{ position:absolute; left:130px; width:734px; top:1194px; }}
      #end-btn {{ display:inline-block; padding:16px 36px; border-radius:60px; background:var(--ink); color:var(--cream); font-family:Inter, sans-serif; font-weight:700; font-size:40px; }}
      #end-url {{ font-family:Inter, sans-serif; font-weight:700; font-size:36px; margin-top:10px; }}
      #end-g {{ font-family:Inter, sans-serif; font-weight:600; font-size:30px; margin-top:6px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-name">HOME</div>
        <div id="end-frame"><img id="end-pack" src="assets/packshot.jpg" /></div>
        <div id="end-s">Tar bort dålig lukt<br>och fräschar upp.</div>
        <div id="end-cta"><div id="end-btn">Beställ Reset Home idag.</div><div id="end-url">resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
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
open(os.path.join(HERE, 'assets.txt'), 'w').write(f"{REL}/build/base.mp4\n{REL}/build/voice.wav\n{REL}/build/packshot.jpg\nassets/brand/logo/reset-logo-vit-fran-v1.png\n")
print("T_VADRA", T_VADRA, T_PUFFA, T_FRAN, T_OCH, T_TYG)
print("tal:", " ".join(f"{x:.2f}" for x in T)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
