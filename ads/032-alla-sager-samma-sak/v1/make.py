#!/usr/bin/env python3
"""032 v1 – "Alla säger samma sak" (alla produkter). Supercut av Trybe-kreatörernas egna repliker
i ett rutnät: Molly i helbild → krymper till mitten av ett 3×3-rutnät → de andra poppar in medan de pratar
(talaren lyfts fram) → 4×4 med alla → slutbild ovanpå rutnätet.
Fyllnadsrutor: Avraz (man), AI-reaktioner och fler Trybe-klipp – utan ljud.
Kör: python3 ads/032-alla-sager-samma-sak/v1/make.py && tools/hyperframes/render.sh ads/032-alla-sager-samma-sak/v1
"""
import os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REL = os.path.relpath(HERE, REPO)
B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
FOOT = os.path.join(REPO, 'assets/video/footage')
FPS = 30
q = lambda x: round(round(x * FPS) / FPS, 4)  # på bildrutegränsen → bild och ljud exakt i synk

def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)

MOLLY = 'trybe-molly-alla-fyra-sprayer.mp4'
JOHANNA = 'trybe-johanna-arets-lifehack.mp4'
EBBA = 'trybe-ebba-innan-gasterna-kommer.mp4'
SAW = 'trybe-saw-prank-pa-sambon.mp4'
CAROLINA = 'trybe-carolina-illaluktande-lopskor.mp4'

# Replikerna (fil, start, slut, text) – ordtidsstämplar (stable-ts) + kreatörernas egna undertexter
GAP = 0.15
L = [
    (MOLLY, 0.20, 2.66, 'Här kommer ett <span class="hl">lifehack</span> till din Sunday reset.'),
    (JOHANNA, 0.24, 3.16, 'Okej, det är definitivt årets <span class="hl">lifehack.</span>'),
    (EBBA, 14.84, 16.30, 'Och det här är verkligen ett <span class="hl">lifehack.</span>'),
    (MOLLY, 8.98, 9.84, 'Det luktar <span class="hl">så gott.</span>'),
    (EBBA, 13.42, 14.62, 'Det luktar <span class="hl">fräscht</span> och nystädat.'),
    (SAW, 12.42, 14.12, 'Luktar <span class="hl">nytvättat</span> och jättegott.'),
    (JOHANNA, 3.22, 5.20, 'Du behöver inte tvätta <span class="hl">lika ofta</span> längre.'),
    (CAROLINA, 13.86, 17.02, 'Oavsett vad du behöver fräscha upp så finns det en <span class="hl">Reset</span> för det.'),
]
L = [(f, q(a), q(b), t) for f, a, b, t in L]
T, t = [], 0.0
for f, a, b, _ in L:
    T.append(q(t)); t += (b - a) + GAP
END_VO = T[-1] + (L[-1][2] - L[-1][1])
ENDCARD = q(END_VO + 0.25)
DUR = q(ENDCARD + 3.6)
GRID4 = T[7]  # 3×3 → 4×4 när Carolina säger "Oavsett vad…"

# ---- Ljud: varje replik till samma ljudnivå, placerad på sin tid ----
def lufs(f, a, b):
    r = subprocess.run(['ffmpeg', '-nostdin', '-ss', str(a), '-t', str(b - a), '-i', os.path.join(FOOT, f),
                        '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
ins, fc = [], []
for i, (f, a, b, _) in enumerate(L):
    g = -16.0 - lufs(f, a, b)
    ins += ['-ss', str(a), '-t', str(round(b - a, 4)), '-i', os.path.join(FOOT, f)]
    ms = int(round(T[i] * 1000))
    fc.append(f"[{i}:a]aresample=44100,volume={g:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={round(b-a-0.06,3)}:d=0.06,"
              f"adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(L))) + f"amix=inputs={len(L)}:normalize=0,apad=whole_dur={DUR},"
          "alimiter=limit=0.89,aresample=44100[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le',
   os.path.join(B, 'voice.wav'))

# ---- Rutorna: varje ruta är en kedja av klipp (fil, start, längd), förrenderad utan ljud ----
def chain(out, segs, size=(540, 960), crop=(0.0, 1.0, 0.5), crf=21):
    """crop = (y0, andel av höjden, x-center) – zooma bort inbrända undertexter."""
    y0, h, cx = crop
    ins, fc = [], []
    for i, (f, ss, d) in enumerate(segs):
        ins += ['-ss', str(q(ss)), '-t', str(q(d) + 0.05), '-i', os.path.join(FOOT, f)]
        fc.append(f"[{i}:v]crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale={size[0]}:{size[1]}:flags=lanczos,"
                  f"setsar=1,fps={FPS},trim=duration={q(d)},setpts=PTS-STARTPTS[v{i}]")
    fc.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[v]")
    ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', str(crf),
       '-preset', 'medium', '-pix_fmt', 'yuv420p', os.path.join(B, out))

def rest(start, appear):  # hur länge en ruta som börjar vid `appear` behöver räcka
    return DUR - appear + 0.1

# (id, fil i build/, när den syns, position i 3×3 (rad, kol) eller None, position i 4×4)
tiles = []
# Molly: helbild → mitten. Replik 1 (0,20 s), sedan sprayar jackorna så att "Det luktar så gott" (8,98 s) hamnar på T[3]
chain('t-molly.mp4', [(MOLLY, 0.20, T[1]), (MOLLY, 8.98 - (T[3] - T[1]), DUR - T[1] + 0.1)],
      size=(1080, 1920), crf=19)
tiles.append(('molly', 't-molly.mp4', 0.0, (1, 1), (1, 1)))
# Johanna: replik 2 → jeans/Move → replik 7 → fortsätter (undertexterna längst ner zoomas bort)
AJ = q(T[1] - 0.2)
J = [(JOHANNA, 0.04, T[2] - AJ), (JOHANNA, 8.0, T[6] - T[2]), (JOHANNA, 3.22, rest(0, AJ) - (T[6] - AJ))]
chain('t-johanna.mp4', J, crop=(0.0, 0.76, 0.5))
tiles.append(('johanna', 't-johanna.mp4', AJ, (0, 0), (0, 0)))
# Ebba: replik 3 → sprayar kudden → replik 5 → sonen i soffan → kartongen
AE = 4.35
E = [(EBBA, 9.5 - (T[2] - AE), T[2] - AE), (EBBA, 14.84, T[3] - T[2]), (EBBA, 9.0, T[4] - T[3]), (EBBA, 13.42, 1.20 + GAP), (EBBA, 16.3, 3.3)]
used = sum(d for *_, d in E); E.append((EBBA, 3.0, rest(0, AE) - used))
chain('t-ebba.mp4', E, crop=(0.0, 0.62, 0.5))
tiles.append(('ebba', 't-ebba.mp4', AE, (2, 2), (3, 3)))
# Saw (prank): replik 6 och fortsätter (sprayar, viker)
AS = 4.1
chain('t-saw.mp4', [(SAW, 2.0, T[5] - AS), (SAW, 12.42, rest(0, T[5]))], crop=(0.0, 0.8, 0.5))
tiles.append(('saw', 't-saw.mp4', AS, (1, 0), (1, 0)))

# Fyllnadsrutor i 3×3 – (id, när, 3×3, 4×4, segment, crop)
fill3 = [
    ('avraz', 2.85, (0, 2), (0, 3), [('avraz-wear-ler-mot-flaskan.mp4', 0, 4.0), ('avraz-wear-sprayar-och-luktar-gra-kavaj.mp4', 0, 4.5),
                                    ('avraz-wear-beige-ler-mot-kameran.mp4', 0, 3.0), ('avraz-wear-beige-luktar-och-sprayar.mp4', 0, 5.5),
                                    ('avraz-wear-beige-over-axeln-ler.mp4', 0, 3.0)], (0, 1, 0.5)),
    ('kappa', 3.1, (2, 0), (3, 0), [('ai-wear-kvinna-sprayar-svart-kappa-gar-ut.mp4', 1.5, 18.4)], (0, 1, 0.5)),
    ('carolina', 3.35, (0, 1), (0, 1), [(CAROLINA, 0.3, 2.9), (CAROLINA, 17.2, 4.2), (CAROLINA, 4.0, 8.0)], (0.2, 0.8, 0.5)),
    ('handduk', 3.6, (2, 1), (3, 1), [('ai-wear-kvinna-luktar-handduk-sprayar.mp4', 0.0, 16.0)], (0, 1, 0.5)),
    ('matilda', 3.85, (1, 2), (1, 3), [('trybe-matilda-stressad-mamma.mp4', 14.0, 11.0)], (0, 1, 0.5)),
]
# Nya rutor i 4×4 (poppar in när Carolina pratar)
fill4 = [
    ('skor', (0, 2), [('trybe-okand-svarta-skor-utdrag.mp4', 3.6, 8.0)], (0, 1, 0.5)),
    ('soffa', (1, 2), [('ai-reakt-kvinna-soffa-skrattar-med-flaskan.mp4', 10.0, 8.0)], (0, 1, 0.5)),
    ('sara', (2, 0), [('trybe-sara-fyra-sprayer.mp4', 34.6, 6.9)], (0, 0.72, 0.5)),
    ('marinbla', (2, 1), [('avraz-wear-marinbla-sprayar.mp4', 1.0, 5.0), ('avraz-wear-sprayar-jeans-motljus.mp4', 4.0, 4.0)], (0, 1, 0.5)),
    ('troja', (2, 2), [('ai-wear-kvinna-luktar-troja-visar-flaskan.mp4', 13.0, 3.0), ('ai-wear-kvinna-luktar-troja-visar-flaskan.mp4', 0.0, 5.0)], (0, 1, 0.5)),
    ('layal', (2, 3), [('trybe-layal-trott-pa-att-tvatta.mp4', 9.5, 8.0)], (0, 0.7, 0.5)),
    ('natt', (3, 2), [('trybe-saw-nybaddat-kanslan.mp4', 10.4, 4.6), ('trybe-saw-nybaddat-kanslan.mp4', 0.3, 4.0)], (0, 0.8, 0.5)),
]
for tid, at, p3, p4, segs, crop in fill3:
    need = rest(0, at); s, tot = [], 0
    for f, ss, d in segs:
        d = min(d, need - tot)
        if d <= 0: break
        s.append((f, ss, d)); tot += d
    chain(f't-{tid}.mp4', s, crop=crop); tiles.append((tid, f't-{tid}.mp4', at, p3, p4))
for k, (tid, p4, segs, crop) in enumerate(fill4):
    at = q(GRID4 + 0.25 + k * 0.12)
    chain(f't-{tid}.mp4', segs, crop=crop); tiles.append((tid, f't-{tid}.mp4', at, None, p4))

# ---- Rutnätets geometri ----
def cell(n, r, c, m=14, g=14):
    w = (1080 - 2 * m - (n - 1) * g) / n; h = (1920 - 2 * m - (n - 1) * g) / n
    return dict(left=round(m + c * (w + g), 1), top=round(m + r * (h + g), 1), width=round(w, 1), height=round(h, 1))

speaker = {0: 'molly', 1: 'johanna', 2: 'ebba', 3: 'molly', 4: 'ebba', 5: 'saw', 6: 'johanna'}
GRID3 = q(T[0] + (L[0][2] - L[0][1]))  # Molly krymper när hennes första replik är slut

def css(d): return ";".join(f"{k}:{v}px" for k, v in d.items())
vids = []
for i, (tid, f, at, p3, p4) in enumerate(tiles):
    start = cell(4, *p4) if p3 is None else cell(3, *p3)
    if tid == 'molly': start = dict(left=0, top=0, width=1080, height=1920)
    vids.append(f'      <video id="{tid}" class="clip tile" src="assets/{f}" muted style="{css(start)}" '
                f'data-start="{at}" data-duration="{q(DUR - at)}" data-media-start="0" data-track-index="{i}"></video>')

caps = []
for i, (f, a, b, txt) in enumerate(L):
    top = 1180 if i else 1240
    caps.append(f'      <div id="c{i}" class="clip cap" style="top:{top}px" data-start="{T[i]}" '
                f'data-duration="{q(b - a + GAP)}" data-track-index="{30 + i}"><div class="pill" id="p{i}">{txt}</div></div>')

js = []
add = js.append
J3 = lambda r, c: cell(3, r, c); J4 = lambda r, c: cell(4, r, c)
# Molly: lätt inzoomning i helbild, sedan krymper hon till mitten
add(f'tl.fromTo("#molly", {{scale:1.06}}, {{scale:1, duration:{GRID3}, ease:"none"}}, 0);')
add(f'tl.to("#molly", {{ {", ".join(f"{k}:{v}" for k, v in J3(1, 1).items())}, borderRadius:22, duration:0.55, ease:"power3.inOut" }}, {GRID3 - 0.1});')
# Övriga rutor poppar in
for tid, f, at, p3, p4 in tiles:
    if tid == 'molly': continue
    add(f'tl.fromTo("#{tid}", {{scale:0.4, opacity:0}}, {{scale:1, opacity:1, duration:0.42, ease:"back.out(1.6)"}}, {at});')
# Talaren lyfts fram, de andra dämpas
ids = [t[0] for t in tiles]
for i, who in speaker.items():
    a, b = T[i], q(T[i] + L[i][2] - L[i][1])
    if i == 0: continue
    app = next(t[2] for t in tiles if t[0] == who); a = max(a, q(app + 0.45))
    others = ",".join(f"#{x}" for x in ids if x != who)
    add(f'tl.to("#{who}", {{scale:1.1, zIndex:20, boxShadow:"0 0 0 6px #f3ede3, 0 18px 50px rgba(0,0,0,.55)", filter:"brightness(1)", duration:0.25, ease:"power2.out"}}, {a});')
    add(f'tl.to("{others}", {{filter:"brightness(0.62)", duration:0.25}}, {a});')
    add(f'tl.to("#{who}", {{scale:1, zIndex:1, boxShadow:"0 0 0 0px #f3ede3, 0 0 0 rgba(0,0,0,0)", duration:0.25, ease:"power2.in"}}, {b - 0.05});')
    add(f'tl.to("{",".join("#" + x for x in ids)}", {{filter:"brightness(1)", duration:0.2}}, {b - 0.05});')
# 3×3 → 4×4
for tid, f, at, p3, p4 in tiles:
    if p3 is not None:
        add(f'tl.to("#{tid}", {{ {", ".join(f"{k}:{v}" for k, v in J4(*p4).items())}, duration:0.6, ease:"power3.inOut" }}, {GRID4});')
add(f'tl.to(".tile", {{borderRadius:16, duration:0.6}}, {GRID4});')
# Slutbild: rutnätet dras ihop och dämpas, kortet kommer upp
add(f'tl.to("#grid", {{scale:0.94, duration:0.7, ease:"power2.inOut"}}, {ENDCARD - 0.1});')
add(f'tl.fromTo("#veil", {{opacity:0}}, {{opacity:1, duration:0.6, ease:"power2.out"}}, {ENDCARD - 0.1});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-30}}, {{opacity:1, y:0, duration:0.45, ease:"power2.out"}}, {ENDCARD + 0.15});')
add(f'tl.fromTo("#end-h", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.45, ease:"power3.out"}}, {ENDCARD + 0.35});')
add(f'tl.fromTo("#end-rest", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.45, ease:"power3.out"}}, {ENDCARD + 0.6});')
for i in range(len(L)):
    add(f'tl.fromTo("#p{i}", {{y:50, opacity:0, scale:1.08}}, {{y:0, opacity:1, scale:1, duration:0.3, ease:"power4.out"}}, {T[i] + 0.02});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 032 v1 "Alla säger samma sak" – genererad av make.py, ändra där. -->
    <style>
      :root {{ --ink:#1c1a18; --cream:#f3ede3; --accent:#ead9b5; --night:#1c1a18; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--night); }}
      #root {{ position:relative; width:100%; height:100%; font-family:Inter, sans-serif; }}
      #grid {{ position:absolute; inset:0; transform-origin:50% 50%; z-index:0; }}
      #veil {{ position:absolute; inset:0; z-index:40; background:radial-gradient(ellipse at 50% 45%, rgba(24,21,18,.86) 0%, rgba(24,21,18,.74) 70%, rgba(24,21,18,.6) 100%); }}
      .tile {{ position:absolute; object-fit:cover; border-radius:22px; background:#2a2622; transform-origin:50% 50%; }}
      #molly {{ border-radius:0; }}
      .cap {{ position:absolute; left:132px; width:700px; z-index:60; }}
      .pill {{ display:inline-block; background:var(--cream); color:var(--ink); font-family:'Archivo Black', Inter, sans-serif;
               font-size:52px; line-height:1.12; padding:22px 30px; border-radius:26px; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      .hl {{ background:linear-gradient(180deg, transparent 58%, #e9c98f 58%); }}
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--cream); }}
      #end-logo {{ position:absolute; left:340px; top:560px; width:400px; }}
      #end-h {{ position:absolute; left:110px; width:860px; top:780px; font-family:'Playfair Display', serif; font-style:italic; font-size:64px; line-height:1.15; }}
      #end-rest {{ position:absolute; left:140px; width:800px; top:990px; }}
      #end-p {{ font-family:Inter, sans-serif; font-weight:700; font-size:30px; letter-spacing:.28em; color:var(--accent); }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:700; font-size:38px; margin-top:34px; }}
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
      <div id="veil" class="clip" data-start="{q(ENDCARD - 0.1)}" data-duration="{q(DUR - ENDCARD + 0.1)}" data-track-index="49"></div>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-h">Tar bort dålig lukt<br>och fräschar upp.</div>
        <div id="end-rest"><div id="end-p">KLÄDER · SKOR · HEMMET</div>
          <div id="end-off">Spara upp till 45 % med paket</div>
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
print(f"repliker: " + " ".join(f"{i}:{x:.2f}" for i, x in enumerate(T)))
print(f"3×3 från {GRID3}, 4×4 från {GRID4}, slutbild {ENDCARD}, längd {DUR}")
