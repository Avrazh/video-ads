#!/usr/bin/env python3
"""037 v4 (skarpare bild, 2026-12-24) – "Tre dagar. Sju tröjor." (manus-PDF 2026-12-22_RESET-WEAR_Tre-dagar-sju-trojor_v1.pdf). Peter, eleven_v4, speed 1.2.
Klippen följer röstens fraser, text i bild ordagrant. Ingen musik, inga ljudeffekter.
Kör: python3 ads/037-tre-dagar-sju-trojor/v3/make.py && tools/hyperframes/render.sh ads/037-tre-dagar-sju-trojor/v4
De uppskärpta segmenten i skarp/ görs en gång med skarp.py.
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
half = lambda x: max(0.0, round(x - 0.5 / FPS, 4))     # text byts på samma bildruta som klippet
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

VO = os.path.join(HERE, 'röst.mp3')
# Röstbitar (mellan tystnaderna enligt silencedetect): (från, till, paus före)
CHUNKS = [(0.00, 1.08, 0), (1.50, 3.36, .16), (3.72, 6.32, .10), (6.62, 9.50, .10), (9.83, 11.66, .12),
          (11.95, 14.78, .10), (15.12, 16.93, .08), (17.10, 18.50, .06), (18.67, 20.21, .06), (20.49, 21.59, .08),
          (21.80, 24.80, .10), (25.00, 26.80, .14)]
pos, t = [], 0.0
for a, b, gap in CHUNKS:
    t = q(t + gap); pos.append((t, a, b)); t += b - a
END_VOICE = t
def at(chunk, word_t=None):
    """Tid i annonsen för en bit, eller för ett ord (tid i röstfilen) inne i biten."""
    st, a, _ = pos[chunk]
    return st if word_t is None else q(st + word_t - a)

# (start i annonsen, text i bild = rösten ordagrant, stil)
PH = [
    (at(0), 'Tre dagar.', 'hook'),
    (at(1), 'Varför packar vi<br><span class="hl">sju tröjor?</span>', 'hook dn'),
    (at(2), 'För att vi vill ha<br>något fräscht', 'w'),
    (at(2, 5.38), 'varje morgon.', 'w'),
    (at(3), 'Men måste<br>det vara', 'w'),
    (at(3, 7.74), 'ett nytt plagg<br><span class="hl">varje gång?</span>', 'w'),
    (at(4), 'Tänk deodorant<br>för kläderna.', 'w low'),
    (at(5), 'Reset Wear tar<br>bort dålig lukt', 'w low'),
    (at(5, 14.16), 'och <span class="hl">fräschar upp.</span>', 'w low'),
    (at(6), 'Spraya,<br>låt lufttorka.', 'w'),
    (at(7), 'Tvätta det som<br>är smutsigt.', 'w'),
    (at(8), 'Ge resten<br>en dag till.', 'w low'),
    (at(9), 'Gjord i Sverige.', 'w low'),
    (at(10), 'Skicka till<br>din reskompis', 'w low'),
    (at(10, 23.32), 'som alltid packar<br>för mycket.', 'w'),
]
ENDCARD = at(11)
DUR = q(END_VOICE + 1.4)

ins, fc = [], []
for i, (st, a, b) in enumerate(pos):
    ins += ['-ss', str(a), '-t', str(round(b - a, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(b-a-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-17.5:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

FULL = (0.0, 1.0, 0.5)
SPRAY = os.path.join(B, 'spray.mp4')
SKARP = os.path.join(HERE, 'skarp')
SOV_A, SOV_B, SOV_C, ERM = (os.path.join(SKARP, n + '.mp4') for n in ('sov-a', 'sov-b', 'sov-c', 'erm'))
A0, B0, C0, E0 = 7 / 24, 3.0, 217 / 24, 9 / 24    # segmentens start i källfilen (skarp.py)
FLA = 'ai-wear-kvinna-luktar-troja-visar-flaskan.mp4'
T = [p[0] for p in PH]
# (starttid i annonsen, fil, start i filen, beskärning (y0, höjd, x-mitt)) – varje klipp varar till nästa
CUTSPEC = [
    (T[0], 'stock-wear-resvaska-kvinna-packar.mp4', 0.9, FULL),
    (T[1], 'stock-wear-resvaska-uppifran-rullade-plagg.mp4', 1.2, FULL),
    (q(2.3), SOV_A, 0.3 - A0, FULL),
    (T[2], SOV_B, 3.0 - B0, FULL),
    (T[3], 'stock-wear-kvinna-drar-undan-gardiner-morgon.mp4', 1.0, FULL),
    (T[4], ERM, round(1.6 - (T[5] - T[4]) - E0, 4), FULL),   # fortsätter obrutet i nästa rad
    (T[5], ERM, 1.6 - E0, FULL),                     # ingen extra inzoomning (v4)
    (T[6], 'avraz-wear-flaska-mot-kameran.mp4', 1.25, (0.02, 0.8, 0.45)),   # ingen pratar i bild
    (T[7], SPRAY, 0.0, FULL),
    (T[8], FLA, 15.15, FULL),
    (T[9], 'ai-wear-hand-sprayar-kavaj-tshirt.mp4', 1.75, FULL),
    (at(6, 16.0), 'stock-klader-lufttorkar-pa-galge-utomhus.mp4', 3.2, FULL),
    (T[10], 'stock-tvatt-kvinna-sorterar-tvatt-i-korg.mp4', 0.0, FULL),
    (T[11], SOV_B, 5.0 - B0, FULL),                      # håller tröjan och ler
    (q(T[11] + 0.7), SOV_C, 9.05 - C0, FULL),             # har den på sig (själva påtagandet bortklippt)
    (T[12], 'stock-sverige-flaggor-mot-bla-himmel.mp4', 2.2, FULL),
    (T[13], 'stock-resor-tva-resenarer-rullar-resvaskor.mp4', 1.0, FULL),
    (T[14], 'stock-kvinna-luktar-pa-ulltroja.mp4', 12.0, FULL),
    (q(ENDCARD - 0.2), 'stock-wear-resvaska-uppifran-rullade-plagg.mp4', 3.2, FULL),
]
# sprayningen: källan 11,1–12,8 s i normal fart, sedan dimman 12,8–13,0 s i 0,4x så att den hinner synas
# (scenbyte vid exakt 13,0 s i källan)
ff('-i', os.path.join(FOOT, FLA), '-filter_complex',
   "[0:v]split[x][y];[x]trim=11.1:12.8,setpts=PTS-STARTPTS[a];[y]trim=12.8:13.0,setpts=2.5*(PTS-STARTPTS)[b];"
   f"[a][b]concat=n=2:v=1:a=0,fps={FPS}[v]", '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', SPRAY)
SEGS, CUTS = [], []
for i, (st, f, ss, c) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, ss, q(nxt - st), c)); CUTS.append(q(st))

ins, fc = [], []
for i, (f, ss, d, (y0, h, cx)) in enumerate(SEGS):
    ins += ['-ss', str(ss), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f)]
    fc.append(f"[{i}:v]crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps={FPS},"
              f"tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))
# packshot till slutbilden
ff('-i', os.path.join(REPO, 'assets/images/lifestyle/ai-wear-flaska-pa-marinbla.jpg'), '-vf', 'crop=900:1210:90:340,scale=700:942', '-frames:v', '1', '-update', '1', os.path.join(B, 'pack.jpg'))

caps, js = [], []
add = js.append
for i, (a, html, kind) in enumerate(PH):
    b = PH[i + 1][0] if i + 1 < len(PH) else ENDCARD
    caps.append(f'      <div id="c{i}" class="clip cap {kind}" data-start="{half(a)}" data-duration="{round(half(b) - half(a), 4)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    if i:   # hooken står i bild från första rutan
        add(f'tl.fromTo("#p{i}", {{scale:1.25, opacity:0}}, {{scale:1, opacity:1, duration:0.18, ease:"back.out(2)"}}, {half(a)});')
add('tl.fromTo("#p0", {scale:1.12}, {scale:1, duration:0.3, ease:"back.out(2)"}, 0.0);')
for i, c in enumerate(CUTS[:-1]):
    if c == q(T[5]):   # samma tagning fortsätter: ingen zoompuff
        continue
    add(f'tl.fromTo("#base", {{scale:1.07}}, {{scale:1, duration:0.35, ease:"power2.out"{", immediateRender:false" if i else ""}}}, {half(c)});')
add(f'tl.fromTo("#end", {{opacity:0}}, {{opacity:1, duration:0.25, ease:"power1.out"}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end-pack", {{scale:1.08}}, {{scale:1, duration:{q(DUR - ENDCARD)}, ease:"power1.out"}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end-h", {{opacity:0, scale:1.2}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(1.8)"}}, {half(ENDCARD)});')
add(f'tl.fromTo("#end-rest", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {q(ENDCARD + 0.5)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 037 v4 "Tre dagar. Sju tröjor." – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ink); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; z-index:0; }}
      .cap {{ position:absolute; left:130px; width:734px; text-align:center; z-index:60; }}
      .cap.hook {{ top:290px; }}
      .cap.dn {{ top:1140px; }}
      .cap.w {{ top:1140px; }}
      .cap.low {{ top:1210px; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:68px; line-height:1.12; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.4); }}
      .hook .pill {{ font-size:74px; }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; background:var(--cream); color:var(--ink); text-align:center; }}
      #end-logo {{ position:absolute; left:390px; top:258px; width:240px; filter:brightness(0); }}
      #end-h {{ position:absolute; left:130px; width:734px; top:338px; font-family:'Archivo Black', Inter, sans-serif; font-size:62px; line-height:1.1; }}
      #end-frame {{ position:absolute; left:251px; top:494px; width:492px; height:662px; overflow:hidden; border-radius:30px; box-shadow:0 20px 50px rgba(0,0,0,.25); }}
      #end-pack {{ position:absolute; left:0; top:0; width:492px; height:662px; }}
      #end-rest {{ position:absolute; left:130px; width:734px; top:1174px; }}
      #end-s {{ font-family:'Playfair Display', serif; font-style:italic; font-size:39px; }}
      #end-btn {{ display:inline-block; margin-top:14px; padding:15px 48px; border-radius:60px; background:var(--ink); color:var(--cream); font-weight:700; font-size:40px; }}
      #end-g {{ font-weight:700; font-size:40px; line-height:1.15; margin-top:14px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="end" class="clip" data-start="{half(ENDCARD)}" data-duration="{round(DUR - half(ENDCARD), 4)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h">Beställ Reset<br>Wear idag.</div>
        <div id="end-frame"><img id="end-pack" src="assets/pack.jpg" /></div>
        <div id="end-rest"><div id="end-s">Tar bort dålig lukt och fräschar upp.</div>
          <div id="end-btn">resetlabs.se</div><div id="end-g">60 dagars<br>pengarna-tillbaka-garanti</div></div></div>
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
print("text:", " ".join(f"{x:.2f}" for x in T)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| slutbild {ENDCARD} | längd {DUR}")
