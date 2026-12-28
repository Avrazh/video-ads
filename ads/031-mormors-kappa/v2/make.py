#!/usr/bin/env python3
"""031 v2 – Mormors kappa, hooktest B: som v1 men med en fråga först ("Vad visste mormor om kläder som vi har glömt?").
Inget annat ändrat (regler.md §4, Testa en sak i taget). Bygger voice.mp3 och index.html (Hyperframes).
Kör: python3 ads/031-mormors-kappa/v2/make.py && tools/hyperframes/render.sh ads/031-mormors-kappa/v2
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(REPO, 'assets/audio/voiceover/reset-031-mormor-elin.mp3')
T = 1.12  # tempo
QSRC = os.path.join(REPO, 'assets/audio/voiceover/reset-031-v2-fraga-elin.mp3')
Q_END, Q_GAP = 3.38, 0.18

# (start, slut, paus efter) i originalrösten – silencedetect + tal-till-text (lite marginal läggs på nedan)
P = [
    (0.00, 2.79, 0.10),   # 0 Mormor tvättade aldrig sin vinterkappa.
    (3.28, 4.49, 0.22),   # 1 På trettio år.
    (5.20, 7.17, 0.12),   # 2 Ändå luktade den aldrig illa.
    (7.79, 9.14, 0.25),   # 3 Hon hade tre knep.
    (9.73, 10.16, 0.10),  # 4 Ett:
    (10.68, 12.69, 0.22), # 5 Efter varje gång borstade hon den.
    (13.30, 13.68, 0.10), # 6 Två:
    (14.26, 16.19, 0.06), # 7 Hon hängde den på en bred galge –
    (16.62, 17.68, 0.32), # 8 aldrig på en krok.
    (18.54, 18.90, 0.10), # 9 Tre:
    (19.42, 22.29, 0.30), # 10 När den behövde fräschas upp fick den ligga ute i snön.
    (22.90, 23.18, 0.04), # 11 Men
    (23.42, 25.94, 0.25), # 12 alla har inte en trädgård full av snö.
    (26.48, 28.39, 0.15), # 13 Därför finns Reset Wear.
    (28.85, 30.12, 0.04), # 14 Tar bort dålig lukt…
    (30.49, 31.06, 0.45), # 15 och fräschar upp.
    (31.82, 32.36, 0.04), # 16 Spraya.
    (32.74, 33.63, 0.04), # 17 Häng över natten.
    (34.00, 34.55, 0.25), # 18 Klart.
    (35.10, 36.15, 0.06), # 19 För mormor visste:
    (36.63, 38.54, 0.06), # 20 när man har hittat något riktigt bra…
    (38.95, 39.96, 0.55), # 21 då tar man hand om det.
    (40.60, 42.51, 0.42), # 22 Skicka till någon som har ärvt en kappa.
    (43.00, 44.85, 0.06), # 23 Beställ Reset Wear i paket idag,
    (45.11, 47.25, 0.40), # 24 och spara upp till 45 procent.
]
P = [(max(0, round(a - 0.03, 2)), round(b + 0.06, 2), g) for a, b, g in P]
# Röstspår
QLEN = Q_END / T + Q_GAP
parts = [f"[1:a]atrim=0:{Q_END},asetpts=PTS-STARTPTS,atempo={T},aresample=44100[q];"
         f"anullsrc=r=44100:cl=mono,atrim=0:{Q_GAP}[qg];"]
labels, t, starts = ["[q][qg]"], QLEN, []
for i, (a, b, gap) in enumerate(P):
    starts.append(round(t, 3))
    parts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T}[p{i}];"
                 f"anullsrc=r=44100:cl=mono,atrim=0:{gap}[g{i}];")
    labels.append(f"[p{i}][g{i}]")
    t += (b - a) / T + gap
TOTAL_VO = t
fc = "".join(parts) + "".join(labels) + f"concat=n={2*len(P)+2}:v=0:a=1,loudnorm=I=-15:TP=-1.5[out]"
os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', SRC, '-i', QSRC, '-filter_complex', fc, '-map', '[out]',
                '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '160k', '-y',
                os.path.join(HERE, 'build', 'voice.mp3')], check=True)

S = lambda i: starts[i]
END = lambda i: starts[i] + (P[i][1] - P[i][0]) / T + P[i][2]
ENDCARD = S(23)
DUR = round(max(ENDCARD + 3.2, TOTAL_VO + 0.4), 2)

# Scener: (id, fil, start, slut, media-start)
SN = "ref-snotvatt-ull-utan-text.mp4"
clips = [
    ("cq", "stock-aldre-och-ung-kvinna-ansikte.mp4", 0, S(0), 0.5),
    ("c0", "stock-aldre-kvinna-ullkappa-vintergata.mp4", S(0), S(1), 6.6),
    ("c1", "stock-stickad-ull-narbild.mp4", S(1), S(2), 2.0),
    ("c2", "stock-kvinna-luktar-pa-skjorta.mp4", S(2), S(3), 6.0),
    ("c3", "stock-aldre-kvinna-ullkappa-vintergata.mp4", S(3), S(4), 3.0),
    ("c4", "stock-hand-haller-klader-borste.mp4", S(4), S(5) + 0.5, 1.0),
    ("c5", "stock-kvinna-luddrulle-svart-troja.mp4", S(5) + 0.5, S(6), 2.0),
    ("c6", "stock-kappor-pa-tragalgar.mp4", S(6), S(9), 1.0),
    ("c7", SN, S(9), S(11), 0.5),
    ("c8", "stock-snofall-stad-fran-balkong.mp4", S(11), S(13), 1.0),
    ("c9", "ai-vinted-kvinna-sprayar-kappa.mp4", S(13), S(14), 1.8),
    ("c10", "ai-vinted-kvinna-sprayar-kappa.mp4", S(14), S(16), 5.2),
    ("c11", "ai-vinted-kvinna-sprayar-kappa.mp4", S(16), S(17), 3.2),
    ("c12", "ai-vinted-kvinna-sprayar-kappa.mp4", S(17), S(18), 0.3),
    ("c13", "ai-vinted-kvinna-kappa-spegel.mp4", S(18), S(19), 5.0),
    ("c14", "stock-aldre-och-ung-kvinna-ansikte.mp4", S(19), S(20), 3.0),
    ("c15", "stock-hander-syr-knapp-kappa.mp4", S(20), S(21), 3.0),
    ("c16", "stock-mormor-stickar-med-barnbarn.mp4", S(21), S(22), 2.0),
    ("c17", "stock-kvinna-haller-kappa-spegel.mp4", S(22), ENDCARD, 2.0),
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
    box("q", 270, 0, S(0), '<div class="mid qbox" id="qa">Vad visste mormor<br>om kläder som<br>vi har glömt?</div>'),
    box("s0", 900, S(0), S(2), '<div class="mid" id="s0a">Mormor tvättade <span class="hl">aldrig</span> sin vinterkappa.</div><div class="serif" id="s0b">På trettio år.</div>'),
    box("s2", 900, S(2), S(3), '<div class="mid" id="s2a">Ändå luktade den aldrig illa.</div>'),
    box("s3", 900, S(3), S(4), '<div class="big" id="s3a">Hon hade tre knep.</div>'),
    box("k1", 860, S(4), S(6), '<div class="num" id="k1n">Ett:</div><div class="mid" id="k1t">Efter varje gång borstade hon den.</div>'),
    box("k2", 860, S(6), S(9), '<div class="num" id="k2n">Två:</div><div class="mid" id="k2t">Hon hängde den på en bred galge –</div><div class="small" id="k2b">aldrig på en krok.</div>'),
    box("k3", 860, S(9), S(11), '<div class="num" id="k3n">Tre:</div><div class="mid" id="k3t">När den behövde fräschas upp fick den ligga ute i snön.</div>'),
    box("s11", 900, S(11), S(13), '<div class="mid" id="s11a">Men alla har inte en trädgård full av snö.</div>'),
    box("s13", 900, S(13), S(14), '<div class="big" id="s13a">Därför finns Reset Wear.</div>'),
    box("s14", 900, S(14), S(16), '<div class="mid" id="s14a">Tar bort dålig lukt…</div><div class="small" id="s14b">och fräschar upp.</div>'),
    box("s16", 880, S(16), S(19), '<div class="big"><span class="w" id="w1">Spraya.</span><span class="w" id="w2">Häng över natten.</span><span class="w" id="w3">Klart.</span></div>'),
    box("s19", 840, S(19), S(22), '<div class="small" id="s19a" style="margin:0 0 8px">För mormor visste:</div><div class="mid" id="s19b">när man har hittat något riktigt bra…</div><div class="serif" id="s19c">då tar man hand om det.</div>'),
    box("s22", 920, S(22), ENDCARD, '<div class="mid" id="s22a">Skicka till någon som har ärvt en kappa.</div>'),
])

js = f"""
      const tl = gsap.timeline({{ paused: true }});
      const up = (sel, t, d=0.35, y=40) => tl.fromTo(sel, {{ y:y, opacity:0 }}, {{ y:0, opacity:1, duration:d, ease:"power3.out" }}, t);
      const pop = (sel, t) => tl.fromTo(sel, {{ y:80, opacity:0, scale:1.15 }}, {{ y:0, opacity:1, scale:1, duration:0.32, ease:"power4.out" }}, t);
      [{zoom}].forEach(([s,t,d]) => tl.fromTo(s, {{ scale:1.0 }}, {{ scale:1.07, duration:d, ease:"none" }}, t));
      tl.fromTo("#qa", {{ scale:1.06, opacity:1 }}, {{ scale:1.0, opacity:1, duration:0.3, ease:"power3.out" }}, 0); pop("#s0a", {S(0)}); up("#s0b", {S(1)});
      pop("#s2a", {S(2)});
      pop("#s3a", {S(3)});
      [["#k1n","#k1t",{S(4)},{S(5)}],["#k2n","#k2t",{S(6)},{S(7)}],["#k3n","#k3t",{S(9)},{S(10)}]].forEach(([n,t,a,b]) => {{
        tl.fromTo(n, {{ x:-60, opacity:0 }}, {{ x:0, opacity:1, duration:0.25, ease:"power3.out" }}, a);
        pop(t, b);
      }});
      up("#k2b", {S(8)});
      pop("#s11a", {S(11)});
      pop("#s13a", {S(13)});
      pop("#s14a", {S(14)}); up("#s14b", {S(15)});
      tl.fromTo("#w1", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(16)});
      tl.fromTo("#w2", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(17)});
      tl.fromTo("#w3", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(18)});
      up("#s19a", {S(19)}, 0.3, 30); pop("#s19b", {S(20)}); up("#s19c", {S(21)});
      pop("#s22a", {S(22)});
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
    <!-- 031 v2 "Mormors kappa" – genererad av make.py, ändra där. -->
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
      .hl {{ color:var(--accent); }}
      .qbox {{ display:inline-block; font-size:54px; white-space:nowrap; padding:22px 30px; border-radius:24px; background:rgba(28,26,24,.72); }}
      .num {{ font-family:'Playfair Display', serif; font-style:italic; font-size:96px; color:var(--accent); line-height:1; margin-bottom:8px; }}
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
          'ads/031-mormors-kappa/v2/build/voice.mp3']
open(os.path.join(HERE, 'assets.txt'), 'w').write("\n".join(paths) + "\n")
print(f"röst {TOTAL_VO:.2f} s, video {DUR} s, slutbild från {ENDCARD:.2f} s")
