#!/usr/bin/env python3
"""047 v1 – Familjechatten (Move). Ombyggd från ChatGPT:s move_familjechatten_v1.mp4: samma repliker, snabbare,
större text, egen neutral chattdesign och kort slut. Ingen röst, bara diskreta notisljud (musik läggs på i appen).
Kör: python3 ads/047-familjechatten/v1/make.py && tools/hyperframes/render.sh ads/047-familjechatten/v1
     && ads/047-familjechatten/v1/ljud.sh   (sänker notisljuden, render.sh höjer dem till −15 LUFS)
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
REL = os.path.relpath(HERE, REPO); B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
DUR = 22.0
# (tid, vem, rader, bild)
M = [
    (0.0,  'jag',   ['Mamma, varför ligger', 'mina skor i frysen?'], None),
    (1.8,  'Mamma', ['Fråga pappa.'], None),
    (3.1,  'jag',   ['PAPPA?!'], None),
    (4.5,  'Pappa', ['Jag såg ett tips', 'på nätet.'], None),
    (6.3,  'jag',   ['Bredvid', 'köttbullarna?!'], None),
    (8.2,  'Mamma', ['Älskling, köp', 'RESET MOVE istället.'], 'pack'),
    (10.7, 'Mamma', ['Tar bort dålig lukt', 'och fräschar upp.'], None),
    (13.0, 'Pappa', ['Jaha. Ska jag', 'ta ut skorna då?'], None),
    (14.9, 'jag',   ['JA TACK.'], None),
    (16.7, 'Pappa', ['Och köttbullarna?'], None),
    (18.7, 'Mamma', ['resetlabs.se'], 'link'),
]
FS, LH, PAD, NAME, GAP, IMG = 62, 74, 26, 46, 22, 640
TOP, BOTTOM = 330, 1360          # chattytan inom säker yta
START = 300                      # hooken börjar mitt i bilden
html, js, y, shift = [], [], 0, START
for i, (t, who, rows, extra) in enumerate(M):
    me = who == 'jag'
    grp = i and M[i-1][1] == who
    fs = 76 if i == 0 else FS; lh = 90 if i == 0 else LH
    h = 2*PAD + lh*len(rows) + (0 if me or grp else NAME) + (IMG + 18 if extra == 'pack' else 0) + (52 if extra == 'link' else 0)
    if i: y += GAP - (10 if grp else 0)
    need = min(START, (BOTTOM - TOP) - (y + h))
    body = '' if me or grp else f'<div class="n {who}">{who}</div>'
    if extra == 'pack': body += f'<img src="assets/pack.jpg" />'
    txt = '<br>'.join(rows)
    if extra == 'link': txt = f'<span class="lk">{txt}</span><div class="g">60 dagars pengarna-tillbaka-garanti</div>'
    html.append(f'<div id="m{i}" class="b {"me" if me else "you"}" style="top:{y}px;height:{h}px;font-size:{fs}px;line-height:{lh}px">{body}{txt}</div>')
    if i:
        js.append(f'tl.fromTo("#m{i}", {{opacity:0, scale:.82}}, {{opacity:1, scale:1, duration:.2, ease:"back.out(1.9)"}}, {t});')
        if not me:   # "skriver" före svaret, på svarets plats
            d0 = round(max(M[i-1][0] + 0.55, t - 0.85), 2)
            html.append(f'<div id="d{i}" class="dots" style="top:{y}px"><i></i><i></i><i></i></div>')
            js.append(f'tl.set("#d{i}", {{opacity:1}}, {d0});tl.set("#d{i}", {{opacity:0}}, {t});')
            js.append(f'tl.fromTo("#d{i} i", {{y:0}}, {{y:-12, duration:.18, stagger:.09, yoyo:true, repeat:{max(1, int((t-d0)/.18)-1)}}}, {d0});')
            dn = min(START, (BOTTOM - TOP) - (y + 110))
            if dn < shift: js.append(f'tl.to("#chat", {{y:{dn}, duration:.22, ease:"power2.out"}}, {d0});'); shift = dn
        if need < shift: js.append(f'tl.to("#chat", {{y:{need}, duration:.26, ease:"power2.out"}}, {round(t-.06, 2)});'); shift = need
    y += h
js.insert(0, f'tl.set("#chat", {{y:{START}}}, 0);')
js.append('tl.to("#m2", {x:-14, duration:.05, yoyo:true, repeat:7}, 3.3);')     # PAPPA?! skakar
js.append('tl.fromTo("#m0", {scale:.94}, {scale:1, duration:.3, ease:"back.out(2)"}, 0);')
page = f"""<!doctype html>
<html lang="sv"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<!-- 047 v1 Familjechatten – genererad av make.py, ändra där. -->
<style>
 body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#e9e1d5}}
 #root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#e9e1d5;font-family:Inter,sans-serif;color:#1c1a18}}
 #head{{position:absolute;left:0;top:0;width:1080px;height:290px;background:#f8f4ed;z-index:9;box-shadow:0 4px 18px rgba(0,0,0,.10)}}
 #head b{{position:absolute;left:70px;top:138px;font-size:54px;font-weight:800;line-height:1}}
 #head span{{position:absolute;left:70px;top:208px;font-size:34px;font-weight:500;color:#6d655b;line-height:1}}
 #chat{{position:absolute;left:0;top:{TOP}px;width:1080px;height:{y}px}}
 .b{{position:absolute;box-sizing:border-box;padding:{PAD}px 36px;border-radius:40px;font-weight:600;white-space:nowrap}}
 .me{{right:170px;background:#1c1a18;color:#f8f4ed;border-bottom-right-radius:10px;transform-origin:100% 100%}}
 .you{{left:70px;background:#fff;border-bottom-left-radius:10px;transform-origin:0 100%}}
 .n{{font-size:36px;line-height:{NAME}px;height:{NAME}px;font-weight:800}} .Mamma{{color:#b0445f}} .Pappa{{color:#2c6a9c}}
 .b img{{display:block;width:640px;height:{IMG}px;object-fit:cover;object-position:50% 42%;border-radius:26px;margin-bottom:18px}}
 .lk{{color:#1f6fa8;text-decoration:underline;text-underline-offset:8px;font-weight:800}}
 .g{{font-size:36px;line-height:52px;font-weight:600;color:#4c463f}}
 .dots{{position:absolute;left:70px;height:96px;box-sizing:border-box;padding:38px 34px;background:#fff;border-radius:40px;opacity:0;display:flex;gap:14px}}
 .dots i{{width:20px;height:20px;border-radius:50%;background:#9a9187;display:block}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
 <div id="head"><b>Familjen</b><span>Påhittad chatt från RESET</span></div>
 <div id="chat">{chr(10).join(html)}</div>
 <audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 {chr(10).join(js)}
 window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>"""
open(os.path.join(HERE, 'index.html'), 'w').write(page)
inp, f = [], []
for i, (t, who, *_ ) in enumerate(M[1:]):
    inp += ['-i', os.path.join(REPO, 'assets/audio/sfx/pop.wav')]
    f.append(f'[{i}]aresample=48000,asetrate=48000*{0.9 if who=="jag" else 1.08},aresample=48000,adelay={int(t*1000)}:all=1[a{i}]')
n = len(M) - 1
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(f) + ';' + ''.join(f'[a{i}]' for i in range(n)) +
                f'amix={n}:normalize=0,apad,atrim=0:{DUR}', '-ar', '48000', '-ac', '2', os.path.join(B, 'sfx.wav')], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(REPO, 'assets/images/packshots/ai-move-narbild.jpg'), '-q:v', '2', os.path.join(B, 'pack.jpg')], check=True)
open(os.path.join(HERE, 'assets.txt'), 'w').write(f'{REL}/build/sfx.wav\n{REL}/build/pack.jpg\n')
print('höjd', y, 'scroll', shift)
