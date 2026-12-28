#!/usr/bin/env python3
"""041 v1 "Kära mormor" – Elins röst (eleven_v4, speed 1,2), bara pauserna justeras. Text i bild ordagrant.
Ett brev: knappen hänger löst → mormor → sömnaden → kappan vädras → knappen sitter → flaskan (först i signaturen) → slutbild.
Klippen görs av importera.py och knapp.py. Ingen musik, inga ljudeffekter.
Kör: python3 ads/041-kara-mormor/v1/make.py && tools/hyperframes/render.sh ads/041-kara-mormor/v1
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
VO = os.path.join(HERE, 'röst.mp3')
KNAPP = 'assets/images/lifestyle/stock-wear-knapp-fast-ullkappa.png'
FLASKA = 'assets/images/packshots/avraz-wear-flaska-frilagd.png'
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

# Röstbitar (tider ur silencedetect) och pausen före varje bit
CHUNKS = [('a', 0.24, 1.12, 0.10), ('b', 1.70, 3.30, 0.35), ('c', 4.03, 8.92, 0.45), ('d', 9.55, 11.42, 0.40),
          ('e', 11.92, 15.33, 0.30), ('f', 15.94, 18.26, 0.30), ('g', 18.83, 20.56, 0.45), ('h', 21.17, 24.17, 0.35),
          ('i', 24.85, 28.97, 0.35), ('j', 29.72, 34.97, 0.55), ('k', 35.99, 38.92, 0.85), ('l', 39.49, 42.40, 0.30)]
POS, t = {}, 0.0
for name, a, b, gap in CHUNKS:
    t = q(t + gap); POS[name] = (t, a, b); t += b - a
VOICE_END = q(t)
DUR = q(VOICE_END + 2.6)
T = lambda ch, src: q(POS[ch][0] + src - POS[ch][1])      # tid i annonsen för en tid i röstfilen
# Fraser: (start, text ordagrant, textens överkant i px)
PH = [
    (0.0, 'Kära mormor,', 330),
    (T('b', 1.70), 'du märkte<br>den före mig.', 1180),
    (T('c', 4.05), 'Häromdagen när jag<br>kom hem till dig', 1140),
    (T('c', 6.22), 'hade en knapp lossnat<br>från min favoritkappa.', 330),
    (T('d', 9.58), 'Du hämtade<br>nål och tråd.', 300),
    (T('e', 11.95), 'Innan vi hunnit<br>dricka upp kaffet', 1210),
    (T('e', 13.85), 'satt knappen<br>på plats igen.', 300),
    (T('f', 15.97), 'Sedan hängde du ut<br>kappan att vädra.', 1190),
    (T('g', 18.86), 'Det är så<br>typiskt dig.', 1210),
    (T('h', 21.20), 'Du ser en kappa', 1220),
    (T('h', 22.02), 'som har många<br>fina dagar kvar.', 330),
    (T('i', 24.87), 'Du påminner mig<br>om att uppskatta', 1190),
    (T('i', 27.10), 'och ta hand om det<br>jag redan har.', 330),
    (T('j', 29.74), 'Tänk att en<br>liten knapp', 330),
    (T('j', 31.63), 'kan påminna mig<br>om varför', 330),
    (T('j', 33.18), 'jag beundrar dig<br>så mycket.', 270),
    (T('k', 36.01), 'Reset Wear tar bort<br>dålig lukt och<br>fräschar upp.', 1250),
    (T('l', 39.50), 'För att vi älskar<br>att ta hand om<br>det vi har.', 252),
]
P = [p[0] for p in PH]
ENDCARD = P[17]
# Klipp: (start, fil, start i filen)
KL = 'stock-wear-knapp-los-i-trad-ullkappa.mp4'
HOST = 'stock-wear-gra-ullkappa-knapp-hostpromenad.mp4'
CUT = [
    (0.0, KL, 0.0),
    (P[1], 'stock-mormor-glasogon-tittar-ner.mp4', 0.3),
    (P[2], 'stock-mormor-kramar-barnbarn-vid-stugan.mp4', 0.2),
    (P[3], KL, 1.5),
    (T('c', 7.56), HOST, 6.0),                                          # "från min favoritkappa"
    (P[4], 'stock-trad-i-nalen-hander.mp4', 0.2),
    (T('d', 10.70), 'stock-nal-och-trad-dras-hander.mp4', 0.4),
    (P[5], 'stock-barnbarn-dricker-kaffe-med-mormor.mp4', 0.2),
    (P[6], 'stock-hander-syr-knapp-pa-gratt-tyg.mp4', 0.0),
    (T('e', 14.48), HOST + '#knapp', 0.0),                              # knappen på plats (inzoomad)
    (P[7], 'fri-gra-ullkappa-lyfts-pa-galge.mp4', 0.0),
    (T('f', 16.95), 'stock-gratt-plagg-hangs-ut-pa-galge-ute.mp4', 0.2),
    (P[8], 'stock-mormor-ler-mot-kameran.mp4', 0.0),
    (P[9], 'fri-gra-ullkappa-pa-galge-hand.mp4', 0.0),
    (P[10], HOST, 2.9),
    (P[11], 'stock-mormor-berattar-vid-tebordet.mp4', 0.2),
    (P[12], 'stock-hander-syr-knapp-pa-gratt-tyg.mp4', 0.65),          # "och ta hand om"
    (T('i', 27.82), HOST, 7.9),
    (P[13], KNAPP, 0.0),                                                # samma vinkel som öppningen, nu fastsydd
    (P[14], HOST, 7.0),
    (P[15], 'stock-mormor-kramar-barnbarn-narbild.mp4', 0.4),
    (P[16], 'avraz-wear-produkt-narbild-gra-kavaj-20261225-018.mp4', 0.3),
]

ins, fc = [], []
for i, (name, a, b, _) in enumerate(CHUNKS):
    st = POS[name][0]; ms = int(round(st * 1000))
    ins += ['-ss', str(a), '-t', str(round(b - a, 3)), '-i', VO]
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(b-a-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(CHUNKS))) + f"amix=inputs={len(CHUNKS)}:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

ins, fc = [], []
for i, (at, f, ss) in enumerate(CUT):
    d = q((CUT[i + 1][0] if i + 1 < len(CUT) else ENDCARD) - at)
    pre = ''
    if f == KNAPP:
        ins += ['-loop', '1', '-framerate', str(FPS), '-t', str(d + 0.2), '-i', os.path.join(REPO, f)]
    else:
        if f.endswith('#knapp'):
            f, pre = f.split('#')[0], 'crop=480:854:0:1066,'
        ins += ['-ss', str(ss), '-t', str(d + 0.2), '-i', os.path.join(FOOT, f)]
    fc.append(f"[{i}:v]{pre}scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},format=yuv420p,tpad=stop_mode=clone:stop_duration=1,"
              f"trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
# slutbilden: knappen på kappan (tonad) och Avraz foto av den riktiga flaskan (frilagt) bredvid
n, dend = len(CUT), q(DUR - ENDCARD)
ins += ['-loop', '1', '-framerate', str(FPS), '-t', str(dend + 0.2), '-i', os.path.join(REPO, KNAPP),
        '-loop', '1', '-framerate', str(FPS), '-t', str(dend + 0.2), '-i', os.path.join(REPO, FLASKA)]
fc.append(f"[{n}:v]scale=1080:1920,eq=brightness=-0.04:saturation=0.9,format=yuv420p[bg];"
          f"[{n+1}:v]scale=-2:650:flags=lanczos,format=rgba,split[f1][f2];[f2]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.55,pad=iw+80:ih+80:40:40:color=black@0,gblur=sigma=18[sh];"
          f"[bg][sh]overlay=625:575[b1];[b1][f1]overlay=635:540,format=yuv420p,fps={FPS},trim=duration={dend},setpts=PTS-STARTPTS[v{n}]")
fc.append("".join(f"[v{i}]" for i in range(n + 1)) + f"concat=n={n+1}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

caps, js = [], []
add = js.append
for i, (a, html, top) in enumerate(PH):
    b = PH[i + 1][0] if i + 1 < len(PH) else q(VOICE_END + 0.15)
    caps.append(f'      <div id="c{i}" class="clip cap" style="top:{top}px" data-start="{a}" data-duration="{q(b - a)}" '
                f'data-track-index="{10 + i}"><div class="pill" id="p{i}">{html}</div></div>')
    if i:
        add(f'tl.fromTo("#p{i}", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out"}}, {a});')
cuts = [c[0] for c in CUT] + [ENDCARD]
for i, c in enumerate(cuts):
    end = cuts[i + 1] if i + 1 < len(cuts) else DUR
    z = 1.035 if i == len(cuts) - 1 else 1.06
    add(f'tl.fromTo("#base", {{scale:{1.0 if i % 2 else z}}}, {{scale:{z if i % 2 else 1.0}, duration:{q(end - c)}, ease:"none"{", immediateRender:false" if i else ""}}}, {c});')
E = VOICE_END
add(f'tl.fromTo("#veil", {{opacity:0}}, {{opacity:1, duration:0.4}}, {q(E - 0.2)});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.4, ease:"power2.out"}}, {q(E + 0.2)});')
add(f'tl.fromTo("#end-h", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.4, ease:"power2.out"}}, {q(E + 0.15)});')
add(f'tl.fromTo("#end-btn", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.4, ease:"power2.out"}}, {q(E + 0.35)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 041 v1 "Kära mormor" – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#2a231d; --cream:#f6f0e6; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#1c1a18; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:Inter, sans-serif; }}
      #base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; z-index:0; }}
      .cap {{ position:absolute; left:120px; width:760px; text-align:center; z-index:60; }}
      .pill {{ display:inline-block; background:rgba(246,240,230,.94); color:var(--ink); font-family:'Playfair Display', serif; font-weight:600;
               font-size:60px; line-height:1.22; padding:20px 32px 24px; border-radius:20px; box-shadow:0 10px 32px rgba(0,0,0,.35); white-space:nowrap; }}
      #veil {{ position:absolute; inset:0; z-index:40; background:linear-gradient(180deg, rgba(20,16,12,.7) 0%, rgba(20,16,12,0) 30%, rgba(20,16,12,0) 55%, rgba(20,16,12,.82) 70%, rgba(20,16,12,.85) 100%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--cream); }}
      #end-logo {{ position:absolute; left:320px; top:290px; width:440px; }}
      #end-h {{ position:absolute; left:90px; width:900px; top:1205px; font-family:'Playfair Display', serif; font-weight:600; font-size:52px; line-height:1.22; }}
      #end-wrap {{ position:absolute; left:90px; width:900px; top:1362px; }}
      #end-btn {{ display:inline-block; padding:18px 44px; border-radius:60px; background:var(--cream); color:var(--ink); font-weight:700; font-size:42px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="veil" class="clip" data-start="{q(E - 0.2)}" data-duration="{q(DUR - E + 0.2)}" data-track-index="49"></div>
      <div id="end" class="clip" data-start="{q(E + 0.15)}" data-duration="{q(DUR - E - 0.15)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h">Tar bort dålig lukt<br>och fräschar upp.</div>
        <div id="end-wrap"><div id="end-btn">Beställ på resetlabs.se</div></div></div>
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
print("fraser:", " ".join(f"{x:.2f}" for x in P)); print("klipp:", " ".join(f"{c[0]:.2f}" for c in CUT), f"| röst slut {VOICE_END} | längd {DUR}")
