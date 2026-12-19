#!/usr/bin/env python3
"""029 v2 – Vinted / second hand-lukten (Wear), Elise-röst. Bygger voice.mp3 (fraser, 18 % snabbare, −15 LUFS) och index.html (Hyperframes). v2: bara nya AI-klipp (sniff, spraya/häng, spegeln) – inga återanvända klipp.
Kör: python3 ads/029-vinted-second-hand/v2/make.py && tools/hyperframes/render.sh ads/029-vinted-second-hand/v2
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(REPO, 'assets/audio/voiceover/reset-029-vinted-elise.mp3')
T = 1.15  # tempo

# (start, slut, paus efter) i originalrösten – fraserna från silencedetect + tal-till-text
P = [
    (0.00, 1.97, 0.06),   # 0 Drömfyndet från Vinted…
    (2.30, 4.41, 0.18),   # 1 som luktar någon annans garderob.
    (4.85, 6.05, 0.04),   # 2 Och den går inte att tvätta.
    (6.25, 7.66, 0.18),   # 3 Så vad gör man?
    (8.04, 9.39, 0.06),   # 4 Vädra i tre dagar?
    (9.73, 10.40, 0.10),  # 5 Doftspray?
    (10.87, 12.13, 0.04), # 6 Nu luktar den parfym…
    (12.53, 14.10, 0.18), # 7 och någon annans garderob.
    (14.68, 16.64, 0.04), # 8 Second hand-folkets hemlighet:
    (16.98, 17.92, 0.04), # 9 en deodorant…
    (18.21, 18.96, 0.18), # 10 för kläderna.
    (19.43, 21.47, 0.04), # 11 Reset Wear tar bort dålig lukt…
    (21.72, 22.49, 0.40), # 12 och fräschar upp.
    (22.90, 23.46, 0.04), # 13 Spraya.
    (23.77, 24.66, 0.04), # 14 Häng över natten.
    (24.96, 25.46, 0.16), # 15 Klart.
    (25.75, 26.94, 0.50), # 16 Nu känns den som din.
    (27.27, 29.06, 0.30), # 17 Tagga den som köper via Vinted.
    (29.47, 33.75, 0.40), # 18 Beställ Reset Wear i paket idag, och spara upp till 45 procent.
]

# Röstspår
parts, labels, t, starts = [], [], 0.0, []
for i, (a, b, gap) in enumerate(P):
    starts.append(round(t, 3))
    parts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T}[p{i}];"
                 f"anullsrc=r=44100:cl=mono,atrim=0:{gap}[g{i}];")
    labels.append(f"[p{i}][g{i}]")
    t += (b - a) / T + gap
TOTAL_VO = t
fc = "".join(parts) + "".join(labels) + f"concat=n={2*len(P)}:v=0:a=1,loudnorm=I=-15:TP=-1.5[out]"
os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', SRC, '-filter_complex', fc, '-map', '[out]',
                '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '160k', '-y',
                os.path.join(HERE, 'build', 'voice.mp3')], check=True)

S = lambda i: starts[i]
END = lambda i: starts[i] + (P[i][1] - P[i][0]) / T + P[i][2]
ENDCARD = S(18)
DUR = round(max(ENDCARD + 3.2, TOTAL_VO + 0.4), 2)

# Scener: (id, fil, start, slut, media-start)
clips = [
    ("c1", "ai-vinted-kvinna-luktar-pa-kappa.mp4", 0, S(2), 1.8),
    ("c2", "ai-vinted-kvinna-luktar-pa-kappa.mp4", S(2), S(4), 6.0),
    ("c3a", "ai-vinted-kvinna-sprayar-kappa.mp4", S(4), S(5), 0.2),
    ("c3b", "ai-vinted-kvinna-kappa-spegel.mp4", S(5), S(6), 0.0),
    ("c4", "ai-vinted-kvinna-luktar-pa-kappa.mp4", S(6), S(8), 2.8),
    ("c5", "ai-vinted-kvinna-sprayar-kappa.mp4", S(8), S(11), 1.6),
    ("c6", "ai-vinted-kvinna-sprayar-kappa.mp4", S(11), S(13), 5.0),
    ("c7a", "ai-vinted-kvinna-sprayar-kappa.mp4", S(13), S(14), 3.2),
    ("c7b", "ai-vinted-kvinna-sprayar-kappa.mp4", S(14), S(15), 0.5),
    ("c7c", "ai-vinted-kvinna-sprayar-kappa.mp4", S(15), S(16), 7.5),
    ("c8", "ai-vinted-kvinna-kappa-spegel.mp4", S(16), S(17), 4.5),
    ("c9", "ai-vinted-kvinna-kappa-spegel.mp4", S(17), ENDCARD, 7.0),
]
def media(i, f, a, b, m):
    d = round(b - a, 3)
    if f.endswith('.jpg'):
        return f'      <img id="{i}" class="clip media" src="assets/{f}" data-start="{round(a,3)}" data-duration="{d}" data-track-index="0" />'
    return f'      <video id="{i}" class="clip media" src="assets/{f}" muted data-start="{round(a,3)}" data-duration="{d}" data-media-start="{m}" data-track-index="0"></video>'
vids = "\n".join(media(*c) for c in clips)
zoom = ",".join(f'["#{i}",{round(a,3)},{round(b-a,3)}]' for i, f, a, b, m in clips)

def box(i, top, a, b, inner):
    return f'      <div id="{i}" class="clip t" style="top:{top}px" data-start="{round(a,3)}" data-duration="{round(b-a,3)}" data-track-index="2">\n        {inner}</div>'

texts = "\n".join([
    box("s1", 900, 0, S(2), '<div class="mid" id="s1a">Drömfyndet från Vinted…</div><div class="serif" id="s1b">som luktar någon annans garderob.</div>'),
    box("s2", 920, S(2), S(4), '<div class="mid" id="s2a">Och den går inte att tvätta.</div><div class="small" id="s2b">Så vad gör man?</div>'),
    box("s3", 820, S(4), S(6),
        '<div class="row" id="r1"><span class="q">Vädra i tre dagar?<i class="strike" id="k1"></i></span></div>'
        '<div class="row" id="r2"><span class="q">Doftspray?<i class="strike" id="k2"></i></span></div>'),
    box("s4", 900, S(6), S(8), '<div class="mid" id="s4a">Nu luktar den parfym…</div><div class="serif" id="s4b">och någon annans garderob.</div>'),
    box("s5", 780, S(8), S(11), '<div class="small" id="s5a" style="margin:0 0 8px">Second hand-folkets hemlighet:</div><div class="big" id="s5b">en deodorant…</div><div class="serif" id="s5c">för kläderna.</div>'),
    box("s6", 900, S(11), S(13), '<div class="mid" id="s6a">Reset Wear tar bort dålig lukt…</div><div class="small" id="s6b">och fräschar upp.</div>'),
    box("s7", 880, S(13), S(16), '<div class="big"><span class="w" id="w1">Spraya.</span><span class="w" id="w2">Häng över natten.</span><span class="w" id="w3">Klart.</span></div>'),
    box("s8", 960, S(16), S(17), '<div class="serif" id="s8a" style="font-size:84px">Nu känns den som din.</div>'),
    box("s9", 920, S(17), ENDCARD, '<div class="mid" id="s9a">Tagga den som köper via Vinted.</div>'),
])

js = f"""
      const tl = gsap.timeline({{ paused: true }});
      const up = (sel, t, d=0.35, y=40) => tl.fromTo(sel, {{ y:y, opacity:0 }}, {{ y:0, opacity:1, duration:d, ease:"power3.out" }}, t);
      const pop = (sel, t) => tl.fromTo(sel, {{ y:80, opacity:0, scale:1.15 }}, {{ y:0, opacity:1, scale:1, duration:0.32, ease:"power4.out" }}, t);
      [{zoom}].forEach(([s,t,d]) => tl.fromTo(s, {{ scale:1.0 }}, {{ scale:1.07, duration:d, ease:"none" }}, t));
      pop("#s1a", 0.05); up("#s1b", {S(1)});
      pop("#s2a", {S(2)}); up("#s2b", {S(3)});
      [[1,{S(4)},{S(4)+0.9}],[2,{S(5)},{S(5)+0.45}]].forEach(([n,a,b]) => {{
        tl.fromTo("#r"+n, {{ x:-50, opacity:0 }}, {{ x:0, opacity:1, duration:0.22, ease:"power3.out" }}, a);
        tl.fromTo("#k"+n, {{ scaleX:0 }}, {{ scaleX:1, duration:0.2, ease:"power2.inOut" }}, b);
      }});
      pop("#s4a", {S(6)}); up("#s4b", {S(7)});
      up("#s5a", {S(8)}, 0.3, 30); pop("#s5b", {S(9)}); up("#s5c", {S(10)});
      pop("#s6a", {S(11)}); up("#s6b", {S(12)});
      tl.fromTo("#w1", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(13)});
      tl.fromTo("#w2", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(14)});
      tl.fromTo("#w3", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(15)});
      up("#s8a", {S(16)}, 0.5, 30);
      pop("#s9a", {S(17)});
      tl.fromTo("#end-logo", {{ opacity:0, y:-30 }}, {{ opacity:1, y:0, duration:0.4, ease:"power2.out" }}, {ENDCARD+0.1});
      tl.fromTo("#end-img", {{ opacity:0, scale:0.92 }}, {{ opacity:1, scale:1, duration:0.5, ease:"power3.out" }}, {ENDCARD+0.15});
      up("#end-txt", {ENDCARD+0.4}, 0.45, 40);
      window.__timelines["main"] = tl;
      tl.seek(0);
"""

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 029 v2 "Vinted / second hand-lukten" – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#fff; --accent:#ead9b5; --red:#e05a48; --night:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--night); }}
      #root {{ position:relative; width:100%; height:100%; font-family:Inter, sans-serif; }}
      .media {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
      .shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(0,0,0,0) 28%, rgba(0,0,0,.58) 60%, rgba(0,0,0,.25) 100%); }}
      .t {{ position:absolute; left:132px; width:640px; color:var(--ink); text-shadow:0 4px 26px rgba(0,0,0,.55); }}
      .big {{ font-family:'Archivo Black', Inter, sans-serif; font-size:88px; line-height:1.0; }}
      .mid {{ font-family:'Archivo Black', Inter, sans-serif; font-size:62px; line-height:1.08; }}
      .serif {{ font-family:'Playfair Display', serif; font-style:italic; font-size:76px; color:var(--accent); margin-top:10px; }}
      .small {{ font-family:Inter, sans-serif; font-weight:700; font-size:44px; line-height:1.2; color:var(--accent); margin-top:16px; }}
      .row {{ margin-bottom:14px; }}
      .q {{ font-family:'Archivo Black', Inter, sans-serif; font-size:66px; position:relative; display:inline-block; }}
      .a {{ display:block; font-family:Inter, sans-serif; font-weight:700; font-size:40px; color:var(--accent); }}
      .strike {{ position:absolute; left:-6px; right:-6px; top:52%; height:10px; background:var(--red); transform-origin:left center; }}
      .w {{ display:block; }}
      #end {{ position:absolute; inset:0; background:var(--night); }}
      #end-img {{ position:absolute; left:320px; top:360px; width:440px; height:440px; object-fit:cover; border-radius:28px; }}
      #end-logo {{ position:absolute; left:390px; top:260px; width:300px; }}
      #end-txt {{ position:absolute; left:150px; width:620px; top:820px; text-align:center; color:var(--cream); }}
      #end-h {{ font-family:'Playfair Display', serif; font-style:italic; font-size:62px; }}
      #end-p {{ font-family:Inter, sans-serif; font-weight:700; font-size:36px; letter-spacing:.3em; color:var(--accent); margin-top:12px; }}
      #end-btn {{ display:inline-block; margin-top:26px; padding:16px 44px; border-radius:60px; background:var(--cream); color:var(--night); font-family:Inter, sans-serif; font-weight:700; font-size:38px; }}
      #end-g {{ font-family:Inter, sans-serif; font-size:28px; color:#cfc6b8; margin-top:12px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:700; font-size:34px; color:var(--cream); margin-top:14px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{vids}
      <div id="shade" class="clip shade" data-start="0" data-duration="{round(ENDCARD,3)}" data-track-index="1"></div>
{texts}
      <div id="end" class="clip" data-start="{round(ENDCARD,3)}" data-duration="{round(DUR-ENDCARD,3)}" data-track-index="3">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <img id="end-img" src="assets/ai-wear-flaska-pa-kavaj.jpg" />
        <div id="end-txt"><div id="end-h">Deodorant för dina kläder.</div><div id="end-p">RESET WEAR</div><div id="end-off">Wear ingår i alla paket –<br>spara upp till 45 %</div>
          <div id="end-btn">Beställ på resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
      <audio id="vo" class="clip" src="assets/voice.mp3" data-start="0" data-duration="{round(TOTAL_VO,3)}" data-track-index="4"></audio>
    </div>
    <script>{js}    </script>
  </body>
</html>
"""
open(os.path.join(HERE, 'index.html'), 'w').write(html)
files = sorted(set(f for _, f, *_ in clips))
paths = []
for f in files:
    paths.append(('assets/images/lifestyle/' if f.endswith('.jpg') else 'assets/video/footage/') + f)
paths += ['assets/images/lifestyle/ai-wear-flaska-pa-kavaj.jpg', 'assets/brand/logo/reset-logo-vit-fran-v1.png',
          'ads/029-vinted-second-hand/v2/build/voice.mp3']
open(os.path.join(HERE, 'assets.txt'), 'w').write("\n".join(paths) + "\n")
print(f"röst {TOTAL_VO:.2f} s, video {DUR} s, slutbild från {ENDCARD:.2f} s")
