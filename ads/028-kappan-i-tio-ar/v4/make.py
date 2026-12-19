#!/usr/bin/env python3
"""028 v4 – Kappan i flera år, CTA för paket (spara upp till 45 %), med Elise-röst. Bygger voice.mp3 (fraser, 18 % snabbare, −15 LUFS) och index.html (Hyperframes).
Kör: python3 ads/028-kappan-i-tio-ar/v4/make.py && tools/hyperframes/render.sh ads/028-kappan-i-tio-ar/v4
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(REPO, 'assets/audio/voiceover/reset-028-kappan-elise.mp3')
SRC2 = os.path.join(REPO, 'assets/audio/voiceover/reset-028-kappan-elise-v2-paket.mp3')  # ny CTA-rad
T = 1.18  # tempo

# (start, slut, paus efter) i originalrösten – fraserna från silencedetect + tal-till-text
P = [
    (0.00, 3.00, 0.06),   # 0 Det finns något speciellt med folk som har samma kappa…
    (3.15, 4.85, 0.18),   # 1 i flera år.
    (5.35, 7.30, 0.06),   # 2 Men vad gör de när den luktar mat…
    (7.60, 9.30, 0.18),   # 3 rök… bussen?
    (9.70, 11.55, 0.10),  # 4 Tvätta? Det sliter.
    (11.90, 12.75, 0.04), # 5 Kemtvätt?
    (12.99, 13.65, 0.10), # 6 Dyrt.
    (14.00, 14.62, 0.04), # 7 Frysen?
    (14.95, 16.15, 0.10), # 8 Lukten sitter kvar.
    (16.50, 17.32, 0.04), # 9 Doftspray?
    (17.62, 18.68, 0.18), # 10 Den döljer bara.
    (19.15, 20.21, 0.04), # 11 Hennes hemlighet:
    (20.49, 21.46, 0.04), # 12 en deodorant…
    (21.74, 22.50, 0.18), # 13 för kläderna.
    (22.90, 25.10, 0.08), # 14 Samma typ av ämne som i deodoranter.
    (25.44, 28.60, 0.18), # 15 Det binder lukten, i stället för att parfymera över den.
    (29.00, 29.60, 0.04), # 16 Spraya.
    (29.97, 30.41, 0.04), # 17 Häng.
    (30.72, 31.27, 0.18), # 18 Klart.
    (31.54, 32.94, 0.04), # 19 Och kappan är redo igen.
    (33.19, 34.30, 0.18), # 20 Flera år till.
    (34.67, 35.58, 0.04), # 21 Gillar du den inte?
    (35.93, 38.08, 0.18), # 22 Behåll flaskan, och få pengarna tillbaka.
    (35.73, 39.77, 0.40), # 23 Beställ Reset Wear i paket idag, och spara upp till 45 procent. (från SRC2)
]

# Röstspår
parts, labels, t, starts = [], [], 0.0, []
for i, (a, b, gap) in enumerate(P):
    starts.append(round(t, 3))
    parts.append(f"[{1 if i == 23 else 0}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T}[p{i}];"
                 f"anullsrc=r=44100:cl=mono,atrim=0:{gap}[g{i}];")
    labels.append(f"[p{i}][g{i}]")
    t += (b - a) / T + gap
TOTAL_VO = t
fc = "".join(parts) + "".join(labels) + f"concat=n={2*len(P)}:v=0:a=1,loudnorm=I=-15:TP=-1.5[out]"
os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', SRC, '-i', SRC2, '-filter_complex', fc, '-map', '[out]',
                '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '160k', '-y',
                os.path.join(HERE, 'build', 'voice.mp3')], check=True)

S = lambda i: starts[i]
END = lambda i: starts[i] + (P[i][1] - P[i][0]) / T + P[i][2]
ENDCARD = S(23)
DUR = round(max(ENDCARD + 3.2, TOTAL_VO + 0.4), 2)

# Scener: (id, fil, start, slut, media-start)
clips = [
    ("c1", "stock-kvinna-gron-kappa-stolt-stad.mp4", 0, S(2), 0.0),
    ("c2", "stock-kvinna-nasan-i-vit-trojan.mp4", S(2), S(3), 0.3),
    ("c2b", "stock-kvinna-granskar-rutig-kavaj.jpg", S(3), S(4), 0),
    ("c3", "stock-stortvatteri-tvattsackar.mp4", S(4), S(8), 1.0),
    ("c4", "stock-stortvatteri-tvattvagn-bla.mp4", S(8), S(11), 4.0),
    ("c5", "stock-kvinna-valjer-brun-kappa.mp4", S(11), S(14), 2.0),
    ("c6", "ai-sov-partiklar-vaknar-i-ull.mp4", S(14), S(16), 1.5),
    ("c7a", "ai-wear-hand-sprayar-skjortor-916.jpg", S(16), S(17), 0),
    ("c7b", "ai-wear-kavaj-pa-krok.jpg", S(17), S(18), 0),
    ("c7c", "ai-wear-kladhangare.jpg", S(18), S(19), 0),
    ("c8", "stock-kvinna-svart-kappa-stadsgata.mp4", S(19), S(21), 2.0),
    ("c9", "stock-person-vit-kappa-torg.mp4", S(21), ENDCARD, 0.5),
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
    box("s1", 880, 0, S(2), '<div class="mid" id="s1a">Det finns något speciellt med folk som har samma kappa…</div><div class="serif" id="s1b">i flera år.</div>'),
    box("s2", 900, S(2), S(4), '<div class="mid" id="s2a">Men vad gör de när den luktar mat…</div><div class="small" id="s2b">rök… bussen?</div>'),
    box("s3", 660, S(4), S(11),
        '<div class="row" id="r1"><span class="q">Tvätta?<i class="strike" id="k1"></i></span> <span class="a">Det sliter.</span></div>'
        '<div class="row" id="r2"><span class="q">Kemtvätt?<i class="strike" id="k2"></i></span> <span class="a">Dyrt.</span></div>'
        '<div class="row" id="r3"><span class="q">Frysen?<i class="strike" id="k3"></i></span> <span class="a">Lukten sitter kvar.</span></div>'
        '<div class="row" id="r4"><span class="q">Doftspray?<i class="strike" id="k4"></i></span> <span class="a">Den döljer bara.</span></div>'),
    box("s4", 880, S(11), S(14), '<div class="small" id="s4a" style="margin:0 0 8px">Hennes hemlighet:</div><div class="big" id="s4b">en deodorant…</div><div class="serif" id="s4c">för kläderna.</div>'),
    box("s5", 900, S(14), S(16), '<div class="mid" id="s5a">Samma typ av ämne som i deodoranter.</div><div class="small" id="s5b">Det binder lukten, i stället för att parfymera över den.</div>'),
    box("s6", 900, S(16), S(19), '<div class="big"><span class="w" id="w1">Spraya.</span><span class="w" id="w2">Häng.</span><span class="w" id="w3">Klart.</span></div>'),
    box("s7", 920, S(19), S(21), '<div class="mid" id="s7a">Och kappan är redo igen.</div><div class="serif" id="s7b">Flera år till.</div>'),
    box("s8", 900, S(21), ENDCARD, '<div class="mid" id="s8a">Gillar du den inte?</div><div class="small" id="s8b">Behåll flaskan, och få pengarna tillbaka.</div>'),
])

js = f"""
      const tl = gsap.timeline({{ paused: true }});
      const up = (sel, t, d=0.35, y=40) => tl.fromTo(sel, {{ y:y, opacity:0 }}, {{ y:0, opacity:1, duration:d, ease:"power3.out" }}, t);
      const pop = (sel, t) => tl.fromTo(sel, {{ y:80, opacity:0, scale:1.15 }}, {{ y:0, opacity:1, scale:1, duration:0.32, ease:"power4.out" }}, t);
      [{zoom}].forEach(([s,t,d]) => tl.fromTo(s, {{ scale:1.0 }}, {{ scale:1.07, duration:d, ease:"none" }}, t));
      pop("#s1a", 0.05); up("#s1b", {S(1)});
      pop("#s2a", {S(2)}); up("#s2b", {S(3)});
      [[1,{S(4)},{S(4)+0.55}],[2,{S(5)},{S(6)}],[3,{S(7)},{S(8)}],[4,{S(9)},{S(10)}]].forEach(([n,a,b]) => {{
        tl.fromTo("#r"+n, {{ x:-50, opacity:0 }}, {{ x:0, opacity:1, duration:0.22, ease:"power3.out" }}, a);
        tl.fromTo("#k"+n, {{ scaleX:0 }}, {{ scaleX:1, duration:0.2, ease:"power2.inOut" }}, b);
      }});
      up("#s4a", {S(11)}, 0.3, 30); pop("#s4b", {S(12)}); up("#s4c", {S(13)});
      pop("#s5a", {S(14)}); up("#s5b", {S(15)});
      tl.fromTo("#w1", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(16)});
      tl.fromTo("#w2", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(17)});
      tl.fromTo("#w3", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(18)});
      pop("#s7a", {S(19)}); up("#s7b", {S(20)});
      pop("#s8a", {S(21)}); up("#s8b", {S(22)});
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
    <!-- 028 v4 "Kappan i flera år" – genererad av make.py, ändra där. -->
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
          'ads/028-kappan-i-tio-ar/v4/build/voice.mp3']
open(os.path.join(HERE, 'assets.txt'), 'w').write("\n".join(paths) + "\n")
print(f"röst {TOTAL_VO:.2f} s, video {DUR} s, slutbild från {ENDCARD:.2f} s")
