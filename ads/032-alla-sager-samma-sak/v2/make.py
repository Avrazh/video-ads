#!/usr/bin/env python3
"""032 v2 – "Alla säger samma sak", v2: olika personer säger OLIKA saker (jackor, sambon, skor, gästerna,
soffan, träningen) → kör där fem röster går ihop i 4×4 (pratbubblor på rutorna) → Carolina "Oavsett vad…"
→ slutbild "Deodorant för dina kläder." Samma rutnät som v1 (Saw helbild → 3×3 → 4×4).
Kör: python3 ads/032-alla-sager-samma-sak/v2/make.py && tools/hyperframes/render.sh ads/032-alla-sager-samma-sak/v2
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
def length(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 os.path.join(FOOT, f)], capture_output=True, text=True).stdout)

MOLLY, SAW, CAROLINA = 'trybe-molly-alla-fyra-sprayer.mp4', 'trybe-saw-prank-pa-sambon.mp4', 'trybe-carolina-illaluktande-lopskor.mp4'
EBBA, SARA, JOHANNA = 'trybe-ebba-innan-gasterna-kommer.mp4', 'trybe-sara-fyra-sprayer.mp4', 'trybe-johanna-arets-lifehack.mp4'
WHO = {MOLLY: 'molly', SAW: 'saw', CAROLINA: 'carolina', EBBA: 'ebba', SARA: 'sara', JOHANNA: 'johanna'}

# Replikerna i tur och ordning (fil, start, slut, text) – stable-ts medium + kreatörernas egna undertexter
GAP = 0.15
L = [
    (SAW, 0.00, 1.40, 'Jag tänkte att jag skulle <span class="hl">lura min sambo.</span>'),
    (CAROLINA, 0.08, 2.36, 'Har din sambo också <span class="hl">illaluktande löpskor?</span>'),
    (MOLLY, 5.06, 8.45, 'Alla <span class="hl">jackor</span> som jag använder ofta men inte vill tvätta så ofta.'),
    (EBBA, 0.02, 3.20, 'Det sista jag gör innan mina <span class="hl">gäster</span> kommer är att se till att det luktar gott hemma.'),
    (SARA, 23.70, 27.58, 'Har det hänt en olycka i <span class="hl">soffan</span> och det fortfarande luktar, då är det bara att spraya på.'),
    (JOHANNA, 14.56, 18.16, 'Skorna eller <span class="hl">träningskläderna</span> kan absolut behöva fräschas upp efter ett pass.'),
    (SAW, 22.20, 24.85, 'Jag lovar, hen kommer tro att du har <span class="hl">tvättat dom.</span>'),
]
# Kören: fem röster ovanpå varandra (fil, start, slut, text i pratbubblan)
CHORUS = [
    (MOLLY, 8.98, 9.84, 'Det luktar så gott.'),
    (EBBA, 13.50, 14.62, 'Luktar fräscht och nystädat.'),
    (JOHANNA, 3.22, 5.20, 'Du behöver inte tvätta lika ofta längre.'),
    (SAW, 12.42, 14.12, 'Luktar nytvättat och jättegott.'),
    (SARA, 16.40, 17.92, 'Lukta fräscht och nytvättat.'),
]
FINAL = (CAROLINA, 13.86, 17.02, 'Oavsett vad du behöver fräscha upp så finns det en <span class="hl">Reset</span> för det.')
STAGGER = 0.32

L = [(f, q(a), q(b), t) for f, a, b, t in L]
CHORUS = [(f, q(a), q(b), t) for f, a, b, t in CHORUS]
FINAL = (FINAL[0], q(FINAL[1]), q(FINAL[2]), FINAL[3])
T, t = [], 0.0
for f, a, b, _ in L:
    T.append(q(t)); t += (b - a) + GAP
CH0 = q(t + 0.1)                                   # kören börjar (och 4×4)
CT = [q(CH0 + i * STAGGER) for i in range(len(CHORUS))]
CH_END = max(CT[i] + CHORUS[i][2] - CHORUS[i][1] for i in range(len(CHORUS)))
TF = q(CH_END + 0.25)                              # Carolina, finalen
ENDCARD = q(TF + FINAL[2] - FINAL[1] + 0.25)
DUR = q(ENDCARD + 3.8)

# ---- Ljud ----
def lufs(f, a, b):
    r = subprocess.run(['ffmpeg', '-nostdin', '-ss', str(a), '-t', str(b - a), '-i', os.path.join(FOOT, f),
                        '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
items = [(f, a, b, T[i], -16.0) for i, (f, a, b, _) in enumerate(L)]
items += [(f, a, b, CT[i], -19.5) for i, (f, a, b, _) in enumerate(CHORUS)]   # kören: lägre var för sig
items += [(FINAL[0], FINAL[1], FINAL[2], TF, -16.0)]
ins, fc = [], []
for i, (f, a, b, at, target) in enumerate(items):
    g = target - lufs(f, a, b)
    ins += ['-ss', str(a), '-t', str(round(b - a, 4)), '-i', os.path.join(FOOT, f)]
    ms = int(round(at * 1000))
    fc.append(f"[{i}:a]aresample=44100,volume={g:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={round(b-a-0.06,3)}:d=0.06,"
              f"adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(items))) + f"amix=inputs={len(items)}:normalize=0,apad=whole_dur={DUR},"
          "alimiter=limit=0.89,aresample=44100[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le',
   os.path.join(B, 'voice.wav'))

# ---- Rutor ----
def render(out, segs, size=(540, 960), crop=(0.0, 1.0, 0.5), crf=21):
    y0, h, cx = crop
    ins, fc = [], []
    for i, (f, ss, d) in enumerate(segs):
        ins += ['-ss', str(q(ss)), '-t', str(q(d) + 0.05), '-i', os.path.join(FOOT, f)]
        fc.append(f"[{i}:v]crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale={size[0]}:{size[1]}:flags=lanczos,"
                  f"setsar=1,fps={FPS},trim=duration={q(d)},setpts=PTS-STARTPTS[v{i}]")
    fc.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[v]")
    ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', str(crf),
       '-preset', 'medium', '-pix_fmt', 'yuv420p', os.path.join(B, out))

def speaker_chain(f, appear, lead, wrap):
    """Spelar klippet löpande från `lead`; hoppar till rätt ställe när personen pratar (läppsynk)."""
    ev = [(T[i], a, b - a) for i, (ff_, a, b, _) in enumerate(L) if ff_ == f]
    ev += [(CT[i], a, b - a) for i, (ff_, a, b, _) in enumerate(CHORUS) if ff_ == f]
    if FINAL[0] == f: ev.append((TF, FINAL[1], FINAL[2] - FINAL[1]))
    ev.sort()
    LEN = length(f) - 0.15
    segs, t, cur = [], appear, lead
    def play(src, d):
        while d > 0.001:
            if LEN - src < 0.4: src = wrap
            take = min(d, LEN - src); segs.append((f, src, take)); src += take; d -= take
        return src
    for te, se, de in ev:
        if te > t + 0.001: cur = play(cur, te - t)
        cur = play(se, de); t = te + de
    play(cur, DUR + 0.1 - t)
    return segs

def fill_chain(segs, appear):
    need, out, tot = DUR - appear + 0.1, [], 0
    for f, ss, d in segs * 3:
        d = min(d, need - tot)
        if d <= 0.001: break
        out.append((f, ss, d)); tot += d
    return out

tiles = []  # (id, fil, syns, 3×3, 4×4)
def add_tile(tid, segs, at, p3, p4, crop=(0, 1, 0.5), size=(540, 960), crf=21):
    render(f't-{tid}.mp4', segs, size=size, crop=crop, crf=crf); tiles.append((tid, f't-{tid}.mp4', q(at), p3, p4))

FULL = 'saw'  # v2: Saw öppnar i helbild (ansikte + "Prank på sambon!"), sedan mitten av rutnätet
A_CAR, A_MOL = q(T[1] - 0.08), q(T[2] - 0.25)
add_tile('saw', speaker_chain(SAW, 0, 0.0, 2.0), 0, (1, 1), (1, 1), size=(1080, 1920), crf=19)
add_tile('molly', speaker_chain(MOLLY, A_MOL, 5.06 - 0.25, 10.0), A_MOL, (1, 0), (1, 0))
add_tile('avraz', fill_chain([('avraz-wear-ler-mot-flaskan.mp4', 0, 4.0), ('avraz-wear-sprayar-och-luktar-gra-kavaj.mp4', 0, 4.5),
                              ('avraz-wear-beige-ler-mot-kameran.mp4', 0, 3.0), ('avraz-wear-beige-luktar-och-sprayar.mp4', 0, 5.5),
                              ('avraz-wear-beige-over-axeln-ler.mp4', 0, 3.0), ('avraz-wear-marinbla-sprayar.mp4', 0.5, 5.5)], 1.75), 1.75, (0, 2), (0, 3))
add_tile('carolina', speaker_chain(CAROLINA, A_CAR, 0.0, 4.0), A_CAR, (0, 1), (0, 1), crop=(0.2, 0.8, 0.5))
add_tile('kappa', fill_chain([('ai-wear-kvinna-sprayar-svart-kappa-gar-ut.mp4', 1.5, 18.4), ('ai-wear-kvinna-sprayar-svart-kappa-gar-ut.mp4', 2.5, 17)], 2.0), 2.0, (2, 0), (3, 0))
add_tile('ebba', speaker_chain(EBBA, 2.3, 8.0, 4.0), 2.3, (2, 2), (3, 3), crop=(0.0, 0.62, 0.5))
add_tile('sara', speaker_chain(SARA, 2.6, 6.5, 6.5), 2.6, (1, 2), (1, 3), crop=(0.0, 0.72, 0.5))
add_tile('johanna', speaker_chain(JOHANNA, 2.9, 8.0, 5.5), 2.9, (0, 0), (0, 0), crop=(0.0, 0.76, 0.5))
add_tile('handduk', fill_chain([('ai-wear-kvinna-luktar-handduk-sprayar.mp4', 0.0, 16.0), ('ai-wear-kvinna-luktar-troja-visar-flaskan.mp4', 0.0, 16.0)], 3.2), 3.2, (2, 1), (3, 1))
fill4 = [
    ('skor', (0, 2), [('trybe-okand-svarta-skor-utdrag.mp4', 3.6, 11.0)], (0, 1, 0.5)),
    ('soffa', (1, 2), [('ai-reakt-kvinna-soffa-skrattar-med-flaskan.mp4', 8.0, 12.0)], (0, 1, 0.5)),
    ('matilda', (2, 0), [('trybe-matilda-stressad-mamma.mp4', 14.0, 11.0)], (0, 1, 0.5)),
    ('marinbla', (2, 1), [('avraz-wear-sprayar-jeans-motljus.mp4', 4.0, 13.0)], (0, 1, 0.5)),
    ('troja', (2, 2), [('ai-wear-kvinna-luktar-troja-visar-flaskan.mp4', 9.0, 7.0), ('ai-wear-kvinna-luktar-troja-visar-flaskan.mp4', 0.0, 6.0)], (0, 1, 0.5)),
    ('layal', (2, 3), [('trybe-layal-trott-pa-att-tvatta.mp4', 9.5, 12.0)], (0, 0.7, 0.5)),
    ('natt', (3, 2), [('trybe-saw-nybaddat-kanslan.mp4', 10.4, 4.6), ('trybe-saw-nybaddat-kanslan.mp4', 0.3, 8.0)], (0, 0.8, 0.5)),
]
for k, (tid, p4, segs, crop) in enumerate(fill4):
    at = q(CH0 - 0.35 + k * 0.1)
    add_tile(tid, fill_chain(segs, at), at, None, p4, crop=crop)

# ---- HTML ----
def cell(n, r, c, m=14, g=14):
    w = (1080 - 2 * m - (n - 1) * g) / n; h = (1920 - 2 * m - (n - 1) * g) / n
    return dict(left=round(m + c * (w + g), 1), top=round(m + r * (h + g), 1), width=round(w, 1), height=round(h, 1))
def css(d): return ";".join(f"{k}:{v}px" for k, v in d.items())
def props(d): return ", ".join(f"{k}:{v}" for k, v in d.items())
GRID3 = q(L[0][2] - L[0][1])
pos4 = {tid: p4 for tid, _, _, _, p4 in tiles}
ids = [x[0] for x in tiles]

vids = []
for i, (tid, f, at, p3, p4) in enumerate(tiles):
    st = dict(left=0, top=0, width=1080, height=1920) if tid == FULL else (cell(4, *p4) if p3 is None else cell(3, *p3))
    vids.append(f'      <video id="{tid}" class="clip tile" src="assets/{f}" muted style="{css(st)}" '
                f'data-start="{at}" data-duration="{q(DUR - at)}" data-media-start="0" data-track-index="{i}"></video>')

caps = []
for i, (f, a, b, txt) in enumerate(L + [FINAL]):
    at = T[i] if i < len(L) else TF
    # replik 1: bred ruta exakt över Saws egen inbrända undertext (1440–1520 px)
    st, ps = ("top:1392px;left:110px;width:860px", ' style="min-width:860px;text-align:center"') if i == 0 else ("top:1180px", '')
    caps.append(f'      <div id="c{i}" class="clip cap" style="{st}" data-start="{at}" '
                f'data-duration="{q(b - a + GAP)}" data-track-index="{30 + i}"><div class="pill" id="p{i}"{ps}>{txt}</div></div>')
# Pratbubblor i kören – på respektive ruta i 4×4
bubbles = []
for i, (f, a, b, txt) in enumerate(CHORUS):
    c = cell(4, *pos4[WHO[f]])
    bubbles.append(f'      <div id="b{i}" class="clip bub" style="left:{round(c["left"]+10)}px;top:{round(c["top"]+c["height"]-150)}px;'
                   f'width:{round(c["width"]-20)}px" data-start="{CT[i]}" data-duration="{q(TF - CT[i])}" '
                   f'data-track-index="{45 + i}"><div class="bp" id="bp{i}">{txt}</div></div>')

js = []; add = js.append
add(f'tl.fromTo("#{FULL}", {{scale:1.04}}, {{scale:1, duration:{GRID3}, ease:"none"}}, 0);')
add(f'tl.to("#{FULL}", {{ {props(cell(3, 1, 1))}, borderRadius:22, duration:0.55, ease:"power3.inOut" }}, {GRID3 - 0.1});')
for tid, f, at, p3, p4 in tiles:
    if tid != FULL:
        add(f'tl.fromTo("#{tid}", {{scale:0.4, opacity:0}}, {{scale:1, opacity:1, duration:0.42, ease:"back.out(1.6)"}}, {at});')
appear = {tid: at for tid, _, at, _, _ in tiles}
def spot(who, a, b, dim=True):
    a = max(a, q(appear[who] + 0.45))
    others = ",".join(f"#{x}" for x in ids if x != who)
    add(f'tl.to("#{who}", {{scale:1.1, zIndex:20, boxShadow:"0 0 0 6px #f3ede3, 0 18px 50px rgba(0,0,0,.55)", filter:"brightness(1)", duration:0.25, ease:"power2.out"}}, {a});')
    if dim: add(f'tl.to("{others}", {{filter:"brightness(0.62)", duration:0.25}}, {a});')
    add(f'tl.to("#{who}", {{scale:1, zIndex:1, boxShadow:"0 0 0 0px #f3ede3, 0 0 0 rgba(0,0,0,0)", duration:0.25, ease:"power2.in"}}, {b - 0.05});')
    if dim: add(f'tl.to("{",".join("#" + x for x in ids)}", {{filter:"brightness(1)", duration:0.2}}, {b - 0.05});')
for i, (f, a, b, _) in enumerate(L):
    if i: spot(WHO[f], T[i], q(T[i] + b - a))
# 3×3 → 4×4 strax före kören
G4 = q(CH0 - 0.45)
for tid, f, at, p3, p4 in tiles:
    if p3 is not None:
        add(f'tl.to("#{tid}", {{ {props(cell(4, *p4))}, duration:0.6, ease:"power3.inOut" }}, {G4});')
add(f'tl.to(".tile", {{borderRadius:16, duration:0.6}}, {G4});')
for i, (f, a, b, _) in enumerate(CHORUS):
    w = WHO[f]
    add(f'tl.to("#{w}", {{boxShadow:"0 0 0 5px #f3ede3", duration:0.2}}, {CT[i]});')
    add(f'tl.fromTo("#bp{i}", {{scale:0.3, opacity:0, y:30}}, {{scale:1, opacity:1, y:0, duration:0.3, ease:"back.out(2)"}}, {CT[i]});')
add(f'tl.to(".tile", {{boxShadow:"0 0 0 0px #f3ede3", duration:0.25}}, {TF - 0.1});')
add(f'tl.to(".bp", {{opacity:0, scale:0.8, duration:0.25}}, {TF - 0.1});')
spot('carolina', TF, q(TF + FINAL[2] - FINAL[1]), dim=True)
for i in range(len(L) + 1):
    at = T[i] if i < len(L) else TF
    add(f'tl.fromTo("#p{i}", {{y:50, opacity:0, scale:1.08}}, {{y:0, opacity:1, scale:1, duration:0.3, ease:"power4.out"}}, {at + 0.02});')
add(f'tl.to("#grid", {{scale:0.94, duration:0.7, ease:"power2.inOut"}}, {ENDCARD - 0.1});')
add(f'tl.fromTo("#veil", {{opacity:0}}, {{opacity:1, duration:0.6, ease:"power2.out"}}, {ENDCARD - 0.1});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-30}}, {{opacity:1, y:0, duration:0.45, ease:"power2.out"}}, {ENDCARD + 0.1});')
add(f'tl.fromTo("#end-h", {{opacity:0, y:40, scale:1.06}}, {{opacity:1, y:0, scale:1, duration:0.5, ease:"power3.out"}}, {ENDCARD + 0.3});')
add(f'tl.fromTo("#end-s", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.45, ease:"power3.out"}}, {ENDCARD + 0.75});')
add(f'tl.fromTo("#end-rest", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.45, ease:"power3.out"}}, {ENDCARD + 1.05});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 032 v2 "Alla säger samma sak" (olika saker) – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; --accent:#ead9b5; --night:#1c1a18; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--night); }}
      #root {{ position:relative; width:100%; height:100%; font-family:Inter, sans-serif; }}
      #grid {{ position:absolute; inset:0; transform-origin:50% 50%; z-index:0; }}
      .tile {{ position:absolute; object-fit:cover; border-radius:22px; background:#2a2622; transform-origin:50% 50%; }}
      #saw {{ border-radius:0; }}
      #veil {{ position:absolute; inset:0; z-index:40; background:radial-gradient(ellipse at 50% 45%, rgba(24,21,18,.88) 0%, rgba(24,21,18,.76) 70%, rgba(24,21,18,.62) 100%); }}
      .cap {{ position:absolute; left:132px; width:720px; z-index:60; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:48px; line-height:1.12; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      .bub {{ position:absolute; z-index:55; }}
      .bp {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif; font-size:27px;
             line-height:1.1; padding:11px 14px; border-radius:18px 18px 18px 4px; box-shadow:0 10px 26px rgba(0,0,0,.5); transform-origin:0% 100%; }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--cream); }}
      #end-logo {{ position:absolute; left:360px; top:520px; width:360px; }}
      #end-h {{ position:absolute; left:90px; width:900px; top:720px; font-family:'Playfair Display', serif; font-style:italic; font-size:84px; line-height:1.08; }}
      #end-s {{ position:absolute; left:140px; width:800px; top:930px; font-family:Inter, sans-serif; font-weight:700; font-size:38px; color:var(--accent); }}
      #end-rest {{ position:absolute; left:140px; width:800px; top:1040px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:700; font-size:36px; }}
      #end-btn {{ display:inline-block; margin-top:26px; padding:18px 48px; border-radius:60px; background:var(--cream); color:var(--night); font-family:Inter, sans-serif; font-weight:700; font-size:40px; }}
      #end-g {{ font-family:Inter, sans-serif; font-size:30px; color:#ddd3c4; margin-top:16px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="grid">
{chr(10).join(vids)}
      </div>
{chr(10).join(caps)}
{chr(10).join(bubbles)}
      <div id="veil" class="clip" data-start="{q(ENDCARD - 0.1)}" data-duration="{q(DUR - ENDCARD + 0.1)}" data-track-index="49"></div>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h">Deodorant för<br>dina kläder.</div>
        <div id="end-s">Tar bort dålig lukt och fräschar upp.</div>
        <div id="end-rest"><div id="end-off">Spara upp till 45 % med paket</div>
          <div id="end-btn">Beställ på resetlabs.se</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div></div>
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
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
paths = [f'{REL}/build/{f}' for _, f, *_ in tiles] + [f'{REL}/build/voice.wav', 'assets/brand/logo/reset-logo-vit-fran-v1.png']
open(os.path.join(HERE, 'assets.txt'), 'w').write("\n".join(paths) + "\n")
print("repliker:", " ".join(f"{i}:{x:.2f}" for i, x in enumerate(T)), f"| kör {CH0}–{CH_END:.2f} | final {TF} | slutbild {ENDCARD} | längd {DUR}")
