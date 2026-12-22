#!/usr/bin/env python3
"""036 v3 (Avraz feedback 2026-12-22: ny middag, "Tagga någon" = gäng som skrattar åt mobilen, text och klipp byts på samma ruta) – Varför tvättar jag ens den här? (WEAR, viral). Peter, eleven_v4, speed 1,2 (ingen uppsnabbning, bara kortare pauser).
Fraserna delas efter silencedetect (-35 dB, 0,2 s) på rösten, pauserna kortas till 0,16 s. Text i bild ordagrant rösten.
Kör: python3 ads/036-varfor-tvattar-jag-ens/v3/make.py && tools/hyperframes/render.sh ads/036-varfor-tvattar-jag-ens/v3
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

VO = os.path.join(REPO, 'assets/audio/voiceover/reset-036-v1-peter-v4.mp3')
VO_LEN = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VO],
                              capture_output=True, text=True).stdout)
# Talsegment mellan tystnaderna
log = subprocess.run(['ffmpeg', '-nostdin', '-i', VO, '-af', 'silencedetect=n=-35dB:d=0.2', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
SPEECH, t0 = [], 0.0
for a, b in zip(ss, se):
    SPEECH.append((t0, a)); t0 = b
if VO_LEN - t0 > 0.15: SPEECH.append((t0, VO_LEN))
assert len(SPEECH) == 18, SPEECH   # 18 talsegment: se kommentarerna i PH nedan
PRE, POST, GAP = 0.05, 0.08, 0.16
pos, t = [], 0.0            # (start i annonsen, start i rösten, längd)
for k, (a, b) in enumerate(SPEECH):
    a1 = max(0.0, a - PRE); b1 = min(VO_LEN, b + POST)
    if k: t = pos[-1][3] + GAP - (a - a1)
    pos.append((q(t), a1, b1 - a1, q(t) + (b - a1)))   # sista = när talet slutar i annonsen
T = [p[0] + (SPEECH[k][0] - p[1]) for k, p in enumerate(pos)]   # när talsegment k hörs i annonsen
T = [q(x) for x in T]

# ordtid inom ett segment (ElevenLabs teckentider, bara för en bildväxling mitt i en mening)
AL = json.load(open(os.path.join(HERE, 'peter-alignment.json')))
WORDS, cur = [], None
for c, s0, e0 in zip(AL['characters'], AL['character_start_times_seconds'], AL['character_end_times_seconds']):
    if c == ' ':
        if cur: WORDS.append(cur); cur = None
        continue
    if cur is None: cur = [c, s0, e0]
    else: cur[0] += c; cur[2] = e0
if cur: WORDS.append(cur)
def wt(seg, wi): return q(T[seg] + WORDS[wi][1] - SPEECH[seg][0])
assert WORDS[49][0] == 'och'
T_OCH = wt(13, 49)
assert WORDS[73][0] == 'tvättar'
T_TVATT = wt(16, 73)

DUR = q(pos[-1][3] + 1.2)
ins, fc = [], []
for i, (st, a1, ln, _) in enumerate(pos):
    ins += ['-ss', str(round(a1, 3)), '-t', str(round(ln, 3)), '-i', VO]
    ms = int(round(st * 1000))
    fc.append(f"[{i}:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={round(ln-0.05,3)}:d=0.05,adelay={ms}|{ms}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(pos))) + f"amix=inputs={len(pos)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={DUR}[ao]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[ao]', '-ac', '1', '-t', str(DUR), '-c:a', 'pcm_s16le', os.path.join(B, 'voice.wav'))

# Text i bild (starttid, html, stil) – ordagrant rösten. top = överst (över tom yta), w = mitten.
PH = [
    (T[0],  'Varför tvättar<br>jag ens <span class="hl">den här?</span>', 'hook'),   # seg 0
    (T[1],  'Burit den i<br>fyra timmar.', 'w'),       # v2: mitten – ansiktet i sniff-klippet är överst                                    # seg 1
    (T[2],  'Den är inte<br><span class="hl">smutsig,</span>', 'top'),               # seg 2
    (T[3],  'den luktar bara<br>inte fräscht längre.', 'top sm'),                     # seg 3
    (T[4],  'Det finns ett<br>enklare sätt,<br><span class="hl">tre steg.</span>', 'top'),  # seg 4–5
    (T[6],  'Ett, häng upp<br>tröjan.', 'top'),            # seg 6–7
    (T[8],  'Två, spraya med<br>Reset Wear,', 'w'),        # seg 8–9
    (T[10], 'deodorant för<br>kläderna.', 'w'),                                        # seg 10
    (T[11], 'Tre, låt torka.', 'top'),                     # seg 11–12
    (T[13], 'Reset Wear<br>tar bort<br>dålig lukt,', 'w'),                               # seg 13
    (T_OCH, 'och<br><span class="hl">fräschar upp.</span>', 'w'),                         # seg 13, från "och"
    (T[14], 'I kväll på middagen<br>doftar den som<br><span class="hl">nytvättat.</span>', 'top sm'),  # v3: överst, över hyllan – ansikten och tröja under  # seg 14
    (T[15], 'Tvätta när det<br>är smutsigt,<br>inte när det<br>bara luktar.', 'top sm'),  # seg 15
    (T[16], 'Tagga någon som<br>tvättar allt<br>efter en gång.', 'w sm'),              # seg 16
]
ENDCARD = q(T[17] + 0.15)          # seg 17 "Beställ Reset Wear idag." – slutbilden
P_OFF = q(ENDCARD + 0.5)

A = 'ai-kavaj-laggs-i-tvattmaskin.mp4'            # Drive 1XjuySEA6RvKk9xcFch30grmnsn7fWrtQ
BH = 'ai-wear-kvinna-luktar-handduk-sprayar.mp4'   # Drive 1QTmCOWmvGpA0zabsL3LGM02TLWjWytYF
RACK = 'stock-man-tar-troja-fran-kladstallning.mp4'
TF = 'ai-wear-kvinna-luktar-troja-visar-flaskan.mp4'
PACK = os.path.join(REPO, 'assets/images/lifestyle/ai-wear-flaska-pa-marinbla.jpg')   # 1080×1920, inte använd förut
FULL = (0.0, 1.0, 0.5)
CROP_M = (440 / 1920, 2 / 3, 1.0)   # middagen: crop=720:1280:360:440 (120 px högre upp än CD:s förslag, plats för texten ovanför ansiktena)
CROP_B = (0.0, 0.52, 0.56)    # överdelen: ansiktet och tröjan, flaskan på bordet (y > 0,54) syns inte före "Två"
# (starttid i annonsen, fil, start i filen, beskärning, baklänges-slut)
CUTSPEC = [
    (0.0,   A, 0.0, FULL, None),                                   # "Varför tvättar jag…" / "Burit den…" – kavajen in i maskinen
    (T[1],  'avraz-wear-luktar-pa-brun-rock.mp4', 2.0, FULL, None),  # v2 (CD 2): "Burit den i fyra timmar" – ansiktet, luktar på kavajen
    (T[2],  BH, 1.8, CROP_B, None),                                # "Den är inte smutsig, den luktar bara…" – luktar, min
    (T[4],  A, 4.6, FULL, None),                                   # "Det finns ett enklare sätt" – kavajen tas ut igen
    (T[6],  RACK, 7.2, FULL, 5.0),                                 # "Ett, häng upp tröjan." – baklänges: tröjan hängs på ställningen
    (T[8],  BH, 11.0, FULL, None),                                 # "Två, spraya med Reset Wear" – sprayar den upphängda tröjan
    (T[10], TF, 10.2, FULL, None),                                 # "deodorant för kläderna" – sprayar tröjan på galgen
    (T[11], RACK, 0.2, FULL, None),                                # "Tre, låt torka." – tröjan hänger stilla
    (T[13], BH, 13.7, FULL, None),                                 # "Reset Wear tar bort dålig lukt" – ler med flaskan
    (T_OCH, 'ai-sov-kvinna-luktar-pa-ermen.mp4', 7.9, FULL, None), # "och fräschar upp" – ler i ulltröjan
    (T[14], 'stock-middag-vanner-man-stickad-troja-ler.mp4', 0.3, CROP_M, None),  # v3: man i stickad tröja vid middagsbordet, Pexels 5866485
    (T[15], 'stock-tvatt-hander-lagger-in-klader-stanger-luckan.mp4', 0.8, FULL, None),  # "Tvätta när det är smutsigt…"
    (T[16], 'stock-vanner-60-plus-skrattar-at-mobil.mp4', 0.0, FULL, None),  # v3: "Tagga någon som" – gänget skrattar åt mobilen
    (T_TVATT, 'stock-tvattstuga-kille-lakan.mp4', 0.0, FULL, None),  # "tvättar allt efter en gång." – famnen med tvätt
    (q(ENDCARD - 0.25), PACK, 0.0, FULL, None),                   # v2 (CD 4): tydligt WEAR-packshot, etiketten läsbar
]
SEGS, CUTS = [], []
for i, (at, f, s, c, rev) in enumerate(CUTSPEC):
    nxt = CUTSPEC[i + 1][0] if i + 1 < len(CUTSPEC) else DUR
    SEGS.append((f, s, q(nxt - at), c, rev)); CUTS.append(q(at))

ins, fc = [], []
for i, (f, s, d, (y0, h, cx), rev) in enumerate(SEGS):
    crop = f"crop=iw*{h}:ih*{h}:(iw-iw*{h})*{cx}:ih*{y0},scale=1080:1920:flags=lanczos,setsar=1"
    if f.endswith('.jpg'):   # stillbild (slutbilden)
        ins += ['-loop', '1', '-framerate', str(FPS), '-t', str(d + 0.1), '-i', f]
        fc.append(f"[{i}:v]{crop},fps={FPS},trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    elif rev is None:
        ins += ['-ss', str(s), '-t', str(d + 0.1), '-i', os.path.join(FOOT, f)]
        fc.append(f"[{i}:v]{crop},fps={FPS},tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
    else:   # baklänges från s till rev, anpassat till d
        src = s - rev
        ins += ['-ss', str(rev), '-t', str(src), '-i', os.path.join(FOOT, f)]
        fc.append(f"[{i}:v]{crop},reverse,setpts=(PTS-STARTPTS)*{d / src:.4f},fps={FPS},tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[v]")
ff(*ins, '-filter_complex', ";".join(fc), '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
   '-pix_fmt', 'yuv420p', os.path.join(B, 'base.mp4'))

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
add('tl.fromTo("#p0", {rotation:-3}, {rotation:0, duration:0.4, ease:"power2.out"}, 0.01);')
for i, c in enumerate(CUTS):
    if i == len(CUTS) - 1:
        add(f'tl.fromTo("#base", {{scale:1.07}}, {{scale:1, duration:{q(DUR - c)}, ease:"none", immediateRender:false}}, {half(c)});')
    else:
        add(f'tl.fromTo("#base", {{scale:1.07}}, {{scale:1, duration:0.35, ease:"power2.out"{", immediateRender:false" if i else ""}}}, {half(c)});')
add(f'tl.fromTo("#veil", {{opacity:0}}, {{opacity:1, duration:0.5, ease:"power2.out"}}, {ENDCARD});')
add(f'tl.fromTo("#end-logo", {{opacity:0, y:-30}}, {{opacity:1, y:0, duration:0.4, ease:"power2.out"}}, {ENDCARD + 0.1});')
add(f'tl.fromTo("#end-s", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {q(ENDCARD + 0.3)});')
add(f'tl.fromTo("#end-rest", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {P_OFF});')
add(f'tl.fromTo("#end-cta", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {q(P_OFF + 0.5)});')

html = f"""<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <!-- 036 v3 "Varför tvättar jag ens den här?" (Peter) – genererad av make.py, ändra där. -->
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
      #end {{ position:absolute; inset:0; z-index:70; text-align:center; color:var(--cream); }}
      #end-logo {{ position:absolute; left:367px; top:250px; width:300px; }}
      #end-s {{ position:absolute; left:130px; width:734px; top:350px; font-family:'Playfair Display', serif; font-style:italic; font-size:54px; line-height:1.15; }}
      #end-rest {{ position:absolute; left:130px; width:734px; top:500px; }}
      #end-off {{ font-family:Inter, sans-serif; font-weight:700; font-size:38px; color:var(--accent); }}
      #end-g {{ font-family:Inter, sans-serif; font-weight:700; font-size:38px; color:var(--cream); margin-top:10px; }}
      #end-cta {{ position:absolute; left:130px; width:734px; top:1280px; }}
      #end-btn {{ display:inline-block; padding:18px 48px; border-radius:60px; background:var(--cream); color:var(--night); font-family:Inter, sans-serif; font-weight:700; font-size:40px; box-shadow:0 10px 30px rgba(0,0,0,.4); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/base.mp4" muted data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
{chr(10).join(caps)}
      <audio id="vo" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
      <div id="veil" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="49"></div>
      <div id="end" class="clip" data-start="{ENDCARD}" data-duration="{q(DUR - ENDCARD)}" data-track-index="50">
        <img id="end-logo" src="assets/reset-logo-vit-fran-v1.png" />
        <div id="end-s">Tar bort dålig lukt<br>och fräschar upp.</div>
        <div id="end-rest"><div id="end-off">Spara upp till 45 % med paket</div><div id="end-g">60 dagars pengarna-tillbaka-garanti</div></div>
        <div id="end-cta"><div id="end-btn">Beställ på resetlabs.se</div></div></div>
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
print("tal:", " ".join(f"{x:.2f}" for x in T)); print("klipp:", " ".join(f"{c:.2f}" for c in CUTS), f"| och {T_OCH} | slutbild {ENDCARD} | längd {DUR}")
