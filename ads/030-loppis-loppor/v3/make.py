#!/usr/bin/env python3
"""030 v3 – "Loppis kommer från ordet loppor" (Wear). Talking head (HeyGen-avatar med Elise-text) + B-roll.
Klipper bort pauserna i avatarvideon (jump cuts, bild och ljud lika snabbt → läppsynk behålls),
gör historiedelen sepia med filmkorn och bygger index.html (Hyperframes).
Kör: python3 ads/030-loppis-loppor/v3/make.py && tools/hyperframes/render.sh ads/030-loppis-loppor/v3
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
IMG = os.path.join(REPO, 'assets/images/lifestyle')
AV = os.path.join(FOOT, 'ai-loppis-avatar-berattar.mp4')
T = 1.10  # tempo för både bild och ljud

def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

# (start, slut, paus efter) i avatarvideon – silencedetect + tal-till-text
P = [
    (0.00, 2.30, 0.10),   # 0 Loppis kommer från ordet loppor.
    (2.80, 3.62, 0.18),   # 1 Men varför?
    (4.48, 6.43, 0.12),   # 2 Paris, 1800-talet.
    (7.04, 10.38, 0.16),  # 3 Lumpsamlare sålde gamla kläder utanför stadsmuren.
    (10.98, 12.94, 0.19), # 4 Det sägs att de var så fulla av loppor…
    (13.13, 16.04, 0.22), # 5 att folk kallade det loppornas marknad.
    (16.93, 18.44, 0.30), # 6 I dag är lopporna borta.
    (18.94, 22.11, 0.10), # 7 Men en sak följer fortfarande med dina Vinted-fynd…
    (22.60, 24.25, 0.20), # 8 förra ägarens lukt.
    (24.66, 26.99, 0.06), # 9 Reset Wear tar bort dålig lukt…
    (27.20, 28.09, 0.36), # 10 och fräschar upp.
    (28.58, 29.24, 0.06), # 11 Spraya.
    (29.56, 30.55, 0.06), # 12 Häng över natten.
    (30.84, 31.41, 0.24), # 13 Klart!
    (31.86, 34.46, 0.24), # 14 Skicka till någon som aldrig går förbi en loppis.
    (35.00, 37.12, 0.08), # 15 Beställ Reset Wear i paket idag,
    (37.46, 39.60, 0.00), # 16 och spara upp till 45 procent.
]

# A-roll: klipp ut fraserna med verklig paus efter, snabba upp bild + ljud lika mycket
parts, labels, starts, t = [], [], [], 0.0
for i, (a, b, g) in enumerate(P):
    a = round(round(a / 0.04) * 0.04, 2)              # v3: på bildrutegränsen (25 fps) så att bild och ljud
    e = round(round(min(b + g, 39.6) / 0.04) * 0.04, 2)  # blir exakt lika långa – ingen glidning i läppsynken
    starts.append(round(t, 3))
    parts.append(f"[0:v]trim={a}:{e},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{e},asetpts=PTS-STARTPTS[a{i}];")
    labels.append(f"[v{i}][a{i}]")
    t += (e - a) / T
TOTAL_VO = t
# v3: klipp först i originaltakt (bild och ljud exakt lika långa), snabba sedan upp hela spåret en gång
vfc = "".join(parts) + "".join(labels) + f"concat=n={len(P)}:v=1:a=1[v0][a0];[v0]setpts=PTS/{T}[v];[a0]atempo={T}[a]"
ff('-i', AV, '-filter_complex', vfc + ";[a]anullsink", '-map', '[v]', '-an', '-r', '30', '-c:v', 'libx264', '-crf', '18',
   '-preset', 'medium', '-pix_fmt', 'yuv420p', os.path.join(B, 'avatar-klippt.mp4'))
# ljudet i ett eget pass + 0,8 s tystnad efter, så att "procent" hinner klart
afc = vfc + ";[v]nullsink;[a]apad=pad_dur=0.8,loudnorm=I=-15:TP=-1.5,aresample=44100[ao]"
ff('-i', AV, '-filter_complex', afc, '-map', '[ao]', '-ac', '1', '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))
VO_LEN = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                               os.path.join(B, 'voice.wav')], capture_output=True, text=True).stdout)

S = lambda i: starts[i]
ENDCARD = S(16)  # v2: dörrscenen på "Beställ … idag," – slutbilden på "spara upp till 45 procent"
DUR = round(max(ENDCARD + 3.4, TOTAL_VO + 0.8), 2)

# Historiedelen: sepia + filmkorn + flimmer (som gammal arkivfilm)
OLD = ("scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,hue=s=0,"
       "colorchannelmixer=rr=.42:rg=.72:rb=.18:gr=.36:gg=.66:gb=.16:br=.27:bg=.52:bb=.13,"
       "eq=contrast=1.18,noise=alls=24:allf=t+u,vignette=PI/4,eq=brightness='0.03*sin(t*37)':eval=frame,format=yuv420p")
def old_video(src, out, ss, dur):
    ff('-ss', str(ss), '-i', os.path.join(FOOT, src), '-t', str(round(dur + 0.3, 2)), '-vf', OLD, '-an', '-r', '30',
       '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', os.path.join(B, out))
def old_image(src, out, dur):
    ff('-loop', '1', '-i', os.path.join(IMG, src), '-t', str(round(dur + 0.3, 2)), '-vf', OLD, '-r', '30',
       '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', os.path.join(B, out))
def color_image(src, out, dur):
    ff('-loop', '1', '-i', os.path.join(IMG, src), '-t', str(round(dur + 0.3, 2)), '-vf',
       "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,format=yuv420p", '-r', '30',
       '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', os.path.join(B, out))

HOOK = 0.95  # loppan i förstoringsglaset först
mid3 = S(3) + (S(4) - S(3)) * 0.5
mid4 = S(4) + (S(5) - S(4)) * 0.45
mid7 = S(7) + (S(8) - S(7)) * 0.42
color_image('ref-loppor-forstoringsglas.png', 'loppor-farg.mp4', HOOK)
old_video('stock-paris-eiffeltornet-gra-himmel.mp4', 'gammal-paris.mp4', 0.5, S(3) - S(2))
old_video('stock-loppis-kladstall-utomhus.mp4', 'gammal-kladstall.mp4', 1.0, mid3 - S(3))
old_video('stock-loppis-kvinna-letar-klader.mp4', 'gammal-letar.mp4', 1.5, S(4) - mid3)
old_image('ref-loppor-forstoringsglas.png', 'gammal-loppor.mp4', S(5) - mid4)
old_image('stock-paris-loppis-vinter.jpg', 'gammal-loppis-paris.mp4', S(6) - S(5))

# B-roll ovanpå avatarvideon: (id, fil, start, slut, media-start, källa) – källa 'b' = build/, 'f' = footage
broll = [
    ("b0", "loppor-farg.mp4", 0, HOOK, 0, 'b'),
    ("b2", "gammal-paris.mp4", S(2), S(3), 0, 'b'),
    ("b3a", "gammal-kladstall.mp4", S(3), mid3, 0, 'b'),
    ("b3b", "gammal-letar.mp4", mid3, S(4), 0, 'b'),
    ("b4", "gammal-loppor.mp4", mid4, S(5), 0, 'b'),
    ("b5", "gammal-loppis-paris.mp4", S(5), S(6), 0, 'b'),
    ("b6", "stock-loppis-flygbild.mp4", S(6), S(7), 1.0, 'f'),
    ("b7", "stock-mobil-scrollar-klader.mp4", mid7, S(8), 2.0, 'f'),
    ("b8", "ai-vinted-kvinna-luktar-pa-kappa.mp4", S(8), S(9), 2.7, 'f'),
    ("b9", "ai-loppis-avatar-sprayar-kappa-gar-ut.mp4", S(9), S(10), 2.8, 'f'),
    ("b10", "ai-loppis-avatar-sprayar-kappa-gar-ut.mp4", S(10), S(11), 7.6, 'f'),
    ("b11", "ai-loppis-avatar-sprayar-kappa-gar-ut.mp4", S(11), S(12), 5.4, 'f'),
    ("b12", "ai-loppis-avatar-sprayar-kappa-gar-ut.mp4", S(12), S(13), 0.3, 'f'),
    ("b13", "ai-loppis-avatar-sprayar-kappa-gar-ut.mp4", S(13), S(14), 10.2, 'f'),
    ("b15", "ai-loppis-avatar-sprayar-kappa-gar-ut.mp4", S(15), S(16), 16.6, 'f'),
]

def vid(i, f, a, b, m, track):
    return (f'      <video id="{i}" class="clip media" src="assets/{f}" muted data-start="{round(a,3)}" '
            f'data-duration="{round(b-a,3)}" data-media-start="{m}" data-track-index="{track}"></video>')
vids = vid("av", "avatar-klippt.mp4", 0, ENDCARD, 0, 0) + "\n" + "\n".join(vid(i, f, a, b, m, 1) for i, f, a, b, m, _ in broll)
zoom = ",".join(f'["#{i}",{round(a,3)},{round(b-a,3)}]' for i, f, a, b, m, _ in broll)

def box(i, top, a, b, inner):
    return (f'      <div id="{i}" class="clip t" style="top:{top}px" data-start="{round(a,3)}" '
            f'data-duration="{round(b-a,3)}" data-track-index="3">\n        {inner}</div>')

Y = 1150  # v2: under munnen
texts = "\n".join([
    box("s0", Y, 0, S(1), '<div class="mid" id="s0a">Loppis kommer från ordet <span class="hl">loppor.</span></div>'),
    box("s1", Y, S(1), S(2), '<div class="big" id="s1a">Men varför?</div>'),
    box("s2", Y, S(2), S(3), '<div class="big" id="s2a">Paris,<br><span class="hl">1800-talet.</span></div>'),
    box("s3", Y, S(3), S(4), '<div class="mid" id="s3a">Lumpsamlare sålde gamla kläder utanför stadsmuren.</div>'),
    box("s4", Y - 80, S(4), S(6), '<div class="mid" id="s4a">Det sägs att de var så fulla av loppor…</div>'
        '<div class="serif" id="s4b">att folk kallade det loppornas marknad.</div>'),
    box("s6", Y, S(6), S(7), '<div class="mid" id="s6a">I dag är lopporna borta.</div>'),
    box("s7", Y, S(7), S(8), '<div class="mid" id="s7a">Men en sak följer fortfarande med dina Vinted-fynd…</div>'),
    box("s8", Y, S(8), S(9), '<div class="serif" id="s8a" style="font-size:84px">förra ägarens lukt.</div>'),
    box("s9", Y, S(9), S(11), '<div class="mid" id="s9a">Reset Wear tar bort dålig lukt…</div><div class="small" id="s9b">och fräschar upp.</div>'),
    box("s11", Y - 60, S(11), S(14), '<div class="big"><span class="w" id="w1">Spraya.</span>'
        '<span class="w" id="w2">Häng över natten.</span><span class="w" id="w3">Klart!</span></div>'),
    box("s14", Y, S(14), S(15), '<div class="mid" id="s14a">Skicka till någon som aldrig går förbi en loppis.</div>'),
    box("s15", Y, S(15), ENDCARD, '<div class="mid" id="s15a">Beställ Reset Wear i paket idag,</div>'),
])

js = f"""
      const tl = gsap.timeline({{ paused: true }});
      const up = (sel, t, d=0.35, y=40) => tl.fromTo(sel, {{ y:y, opacity:0 }}, {{ y:0, opacity:1, duration:d, ease:"power3.out" }}, t);
      const pop = (sel, t) => tl.fromTo(sel, {{ y:80, opacity:0, scale:1.15 }}, {{ y:0, opacity:1, scale:1, duration:0.32, ease:"power4.out" }}, t);
      [{zoom}].forEach(([s,t,d]) => tl.fromTo(s, {{ scale:1.0 }}, {{ scale:1.08, duration:d, ease:"none" }}, t));
      tl.fromTo("#b0", {{ scale:1.35 }}, {{ scale:1.0, duration:{HOOK}, ease:"power2.out" }}, 0);
      pop("#s0a", 0.03);
      pop("#s1a", {S(1)});
      up("#s2a", {S(2)}, 0.5, 30);
      pop("#s3a", {S(3)});
      pop("#s4a", {S(4)}); up("#s4b", {S(5)});
      pop("#s6a", {S(6)});
      pop("#s7a", {S(7)});
      up("#s8a", {S(8)}, 0.45, 30);
      pop("#s9a", {S(9)}); up("#s9b", {S(10)});
      tl.fromTo("#w1", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(11)});
      tl.fromTo("#w2", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(12)});
      tl.fromTo("#w3", {{ y:60, opacity:0 }}, {{ y:0, opacity:1, duration:0.24, ease:"back.out(2)" }}, {S(13)});
      pop("#s14a", {S(14)}); pop("#s15a", {S(15)});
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
    <!-- 030 v3 "Loppis kommer från ordet loppor" – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#fff; --accent:#ead9b5; --red:#e05a48; --night:#1c1a18; --cream:#f3ede3; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--night); }}
      #root {{ position:relative; width:100%; height:100%; font-family:Inter, sans-serif; }}
      .media {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
      .shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(0,0,0,0) 38%, rgba(0,0,0,.55) 62%, rgba(0,0,0,.3) 100%); }}
      .t {{ position:absolute; left:132px; width:640px; color:var(--ink); text-shadow:0 4px 26px rgba(0,0,0,.6); }}
      .big {{ font-family:'Archivo Black', Inter, sans-serif; font-size:88px; line-height:1.0; }}
      .mid {{ font-family:'Archivo Black', Inter, sans-serif; font-size:60px; line-height:1.08; }}
      .serif {{ font-family:'Playfair Display', serif; font-style:italic; font-size:76px; color:var(--accent); margin-top:10px; }}
      .small {{ font-family:Inter, sans-serif; font-weight:700; font-size:44px; line-height:1.2; color:var(--accent); margin-top:16px; }}
      .hl {{ color:var(--accent); }}
      .w {{ display:block; }}
      #end {{ position:absolute; inset:0; background:var(--night); }}
      #end-img {{ position:absolute; left:320px; top:360px; width:440px; height:440px; object-fit:cover; border-radius:28px; }}
      #end-logo {{ position:absolute; left:390px; top:260px; width:300px; }}
      #end-txt {{ position:absolute; left:150px; width:620px; top:800px; text-align:center; color:var(--cream); }}
      #end-h {{ font-family:'Playfair Display', serif; font-style:italic; font-size:62px; }}
      #end-p {{ font-family:Inter, sans-serif; font-weight:700; font-size:36px; letter-spacing:.3em; color:var(--accent); margin-top:12px; }}
      #end-btn {{ display:inline-block; margin-top:26px; padding:16px 44px; border-radius:60px; background:var(--cream); color:var(--night); font-family:Inter, sans-serif; font-weight:700; font-size:38px; }}
      #end-g {{ font-family:Inter, sans-serif; font-size:28px; color:#cfc6b8; margin-top:10px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:700; font-size:34px; color:var(--cream); margin-top:14px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{vids}
      <div id="shade" class="clip shade" data-start="0" data-duration="{round(ENDCARD,3)}" data-track-index="2"></div>
{texts}
      <div id="end" class="clip" data-start="{round(ENDCARD,3)}" data-duration="{round(DUR-ENDCARD,3)}" data-track-index="4">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <img id="end-img" src="assets/ai-wear-flaska-pa-kavaj.jpg" />
        <div id="end-txt"><div id="end-h">Deodorant för dina kläder.</div><div id="end-p">RESET WEAR</div><div id="end-off">Wear ingår i alla paket –<br>spara upp till 45 %</div>
          <div id="end-btn">Beställ på resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{round(min(VO_LEN, DUR),3)}" data-track-index="5"></audio>
    </div>
    <script>{js}    </script>
  </body>
</html>
"""
open(os.path.join(HERE, 'index.html'), 'w').write(html)
paths = sorted(set((f'{REL}/build/' if s == 'b' else 'assets/video/footage/') + f for _, f, *_, s in broll))
paths += [f'{REL}/build/avatar-klippt.mp4', f'{REL}/build/voice.wav',
          'assets/images/lifestyle/ai-wear-flaska-pa-kavaj.jpg', 'assets/brand/logo/reset-logo-vit-fran-v1.png']
open(os.path.join(HERE, 'assets.txt'), 'w').write("\n".join(paths) + "\n")
print(f"röst {TOTAL_VO:.2f} s, video {DUR} s, slutbild från {ENDCARD:.2f} s")
print("starter:", " ".join(f"{i}:{s:.2f}" for i, s in enumerate(starts)))
