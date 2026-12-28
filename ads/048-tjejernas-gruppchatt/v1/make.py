#!/usr/bin/env python3
"""048 v1 – Tjejernas gruppchatt (Home) i WhatsApp-stil. Ombyggd från ChatGPT:s home_tjejernas-gruppchatt_v1.mp4 (Avraz 2026-12-28):
samma konversation, men hon hämtar flaskan hos Lina i stället för att beställa den 20 minuter före dejten.
Bara notisljud (musik läggs på i appen). Bygger på 047 v2.
Kör: python3 ads/048-tjejernas-gruppchatt/v1/make.py && tools/hyperframes/render.sh ads/048-tjejernas-gruppchatt/v1 && ads/048-tjejernas-gruppchatt/v1/ljud.sh
"""
import os, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
REL = os.path.relpath(HERE, REPO); B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
DUR = 23.7
# (tid, vem, rader, extra, klockslag)
M = [
    (0.0,  'jag',  ['Tjejer, HJÄLP.', 'Han kommer om', '20 minuter.'], None, '21:36'),
    (1.8,  'Sara', ['VEM?!'], None, '21:36'),
    (2.9,  'Lina', ['Han från i lördags?'], None, '21:36'),
    (4.4,  'jag',  ['Berättar sen.', 'Soffan luktar hund.'], None, '21:36'),
    (6.4,  'Sara', ['Är det du eller hunden', 'som har dejt?'], None, '21:37'),
    (8.6,  'jag',  ['Haha. HJÄLP MIG NU.'], None, '21:37'),
    (10.0, 'Lina', ['TESTA RESET HOME.'], None, '21:37'),
    (11.5, 'Lina', ['Tar bort dålig lukt', 'och fräschar upp.'], None, '21:37'),
    (13.5, 'jag',  ['Perfekt! Kan jag', 'hämta din flaska?'], None, '21:37'),
    (15.3, 'Lina', ['Kom ner! Den', 'står i hallen.'], None, '21:38'),
    (17.0, 'Sara', ['Men sen vill vi', 'veta ALLT.'], None, '21:38'),
    (18.8, 'Elin', ['Skicka länken. Jag', 'har också hund.'], None, '21:38'),
    (20.7, 'Lina', ['resetlabs.se'], 'link', '21:38'),
]
FS, LH, PAD, NAME, GAP, TIME = 60, 72, 20, 48, 20, 34
IMG = {}   # inga bilder i chatten (Avraz 2026-12-28)
TOP, BOTTOM = 345, 1380          # chattytan inom säker yta
CARD = 196
START = 230                      # hooken börjar mitt i bilden
TICK = '<svg class="tk" viewBox="0 0 44 24"><path d="M2 13l8 8L26 3M18 19l3 2L38 3" fill="none" stroke="#3aa7dc" stroke-width="4"/></svg>'
html, js, y, shift = [], [], 0, START
for i, (t, who, rows, extra, clock) in enumerate(M):
    me = who == 'jag'; grp = i > 0 and M[i-1][1] == who
    fs, lh = (76, 92) if i == 0 else (FS, LH)
    h = 2*PAD + lh*len(rows) + TIME + (0 if me or grp else NAME)
    if extra in IMG: h += IMG[extra] + (14 if rows else 6)
    if extra == 'link': h += CARD + 14
    if i: y += GAP - (10 if grp else 0)
    need = min(START, (BOTTOM - TOP) - (y + h))
    body = '' if me or grp else f'<div class="n {who}">{who}</div>'
    if extra in IMG: body += f'<img class="p" style="height:{IMG[extra]}px" src="assets/{extra}.jpg" />'
    if extra == 'link': body += '<div class="card"><img src="assets/home.jpg" /><div><b>RESET Home</b><span>60 dagars pengarna-<br>tillbaka-garanti</span></div></div>'
    txt = '<br>'.join(rows)
    if extra == 'link': txt = f'<span class="lk">{txt}</span>'
    html.append(f'<div id="m{i}" class="b {"me" if me else "you"}{"" if grp else " tail"}" style="top:{y}px;height:{h}px;font-size:{fs}px;line-height:{lh}px">'
                f'{body}{txt}<div class="t">{clock}{TICK if me else ""}</div></div>')
    if t > 0:
        js.append(f'tl.fromTo("#m{i}", {{opacity:0, scale:.82}}, {{opacity:1, scale:1, duration:.2, ease:"back.out(1.9)"}}, {t});')
        if not me:   # "skriver" före svaret, på svarets plats
            d0 = round(max(M[i-1][0] + 0.55, t - 0.85), 2)
            html.append(f'<div id="d{i}" class="dots" style="top:{y}px"><i></i><i></i><i></i></div>')
            js.append(f'tl.set("#d{i}", {{opacity:1}}, {d0});tl.set("#d{i}", {{opacity:0}}, {t});')
            js.append(f'tl.fromTo("#d{i} i", {{y:0}}, {{y:-12, duration:.18, stagger:.09, yoyo:true, repeat:{max(1, int((t-d0)/.18)-1)}}}, {d0});')
            dn = min(START, (BOTTOM - TOP) - (y + 100))
            if dn < shift: js.append(f'tl.to("#chat", {{y:{dn}, duration:.22, ease:"power2.out"}}, {d0});'); shift = dn
        if need < shift: js.append(f'tl.to("#chat", {{y:{need}, duration:.26, ease:"power2.out"}}, {round(t-.06, 2)});'); shift = need
    y += h
js.append('tl.to("#m5", {x:-14, duration:.05, yoyo:true, repeat:7}, 8.8);')     # HJÄLP MIG NU skakar
js.append('tl.fromTo("#m0", {scale:.94}, {scale:1, duration:.3, ease:"back.out(2)"}, 0);')
random.seed(4)   # svagt eget mönster i bakgrunden: sko, bubbla, hjärta, stjärna
SH = ['<path d="M0 26V8l12 6 10 8 20 4v8H0z"/>', '<path d="M4 4h38v24H18l-9 8v-8H4z"/>', '<path d="M20 34C0 20 4 4 13 5c5 0 7 5 7 5s2-5 7-5c9-1 13 15-7 29z"/>', '<circle cx="18" cy="18" r="15"/><path d="M12 22q6 7 12 0"/>']
pat = ''.join(f'<g transform="translate({c*150+(r%2)*75+random.randint(-14,14)},{r*135+random.randint(-14,14)}) rotate({random.randint(-25,25)})">{random.choice(SH)}</g>' for r in range(15) for c in range(8))
ic = lambda x, y0, p, w=70, c='#fff': f'<svg style="position:absolute;left:{x}px;top:{y0}px;width:{w}px;height:{w}px" viewBox="0 0 48 48" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
page = f"""<!doctype html>
<html lang="sv"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<!-- 048 v1 Tjejernas gruppchatt – genererad av make.py, ändra där. -->
<style>
 body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#ece5dc}}
 #root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#ece5dc;font-family:Inter,sans-serif;color:#14191c}}
 #bg{{position:absolute;inset:0;width:1080px;height:1920px;opacity:.55}}
 #head{{position:absolute;left:0;top:0;width:1080px;height:250px;background:#075e54;z-index:9;color:#fff}}
 #clock{{position:absolute;left:50px;top:28px;font-size:36px;font-weight:700;line-height:1}}
 #bat{{position:absolute;right:48px;top:30px;width:52px;height:26px;border:4px solid #fff;border-radius:8px;box-sizing:border-box}} #bat i{{position:absolute;left:3px;top:3px;bottom:3px;width:30px;background:#fff;border-radius:2px}}
 #av{{position:absolute;left:104px;top:112px;width:108px;height:108px;border-radius:50%;background:#cfe3df;overflow:hidden}}
 #head b{{position:absolute;left:236px;top:120px;font-size:50px;font-weight:700;line-height:1}}
 #head span{{position:absolute;left:236px;top:180px;font-size:34px;color:#d3e6e2;line-height:1}}
 #fic{{position:absolute;z-index:8;left:0;right:0;top:250px;height:66px;background:#dcebf3;color:#37474f;font-size:34px;font-weight:600;line-height:66px;text-align:center;box-shadow:0 2px 4px rgba(0,0,0,.12)}}
 #bar{{position:absolute;z-index:9;left:0;right:0;bottom:0;height:160px;background:#ece5dc}}
 #inp{{position:absolute;left:24px;top:14px;width:890px;height:104px;border-radius:52px;background:#fff;color:#8b9499;font-size:42px;line-height:104px;text-indent:112px}}
 #mic{{position:absolute;right:28px;top:14px;width:104px;height:104px;border-radius:50%;background:#0a8a72}}
 #chat{{position:absolute;left:0;top:{TOP}px;width:1080px;height:{y}px;transform:translateY({START}px)}}
 .b{{position:absolute;box-sizing:border-box;padding:{PAD}px 28px;border-radius:24px;font-weight:500;white-space:nowrap;box-shadow:0 2px 3px rgba(0,0,0,.16)}}
 .me{{right:170px;background:#d9fdd3;transform-origin:100% 0}} .you{{left:64px;background:#fff;transform-origin:0 0}}
 .tail:before{{content:"";position:absolute;top:0;border:16px solid transparent}}
 .me.tail{{border-top-right-radius:0}} .me.tail:before{{right:-20px;border-top-color:#d9fdd3;border-left-color:#d9fdd3;border-width:14px 10px}}
 .you.tail{{border-top-left-radius:0}} .you.tail:before{{left:-20px;border-top-color:#fff;border-right-color:#fff;border-width:14px 10px}}
 .t{{position:absolute;right:24px;bottom:12px;font-size:30px;line-height:32px;color:#74808a;font-weight:500}} .tk{{width:44px;height:24px;margin-left:8px;vertical-align:-2px}}
 .n{{font-size:38px;line-height:{NAME-6}px;height:{NAME}px;font-weight:700}} .Sara{{color:#b83e8a}} .Lina{{color:#1c8068}} .Elin{{color:#c05a1c}}
 .p{{display:block;width:670px;object-fit:cover;border-radius:16px;margin:0 -10px 14px}}
 .lk{{color:#0b77b5;text-decoration:underline;text-underline-offset:8px;font-weight:700}}
 .card{{display:flex;align-items:center;gap:24px;height:{CARD}px;width:640px;margin:0 -10px 14px;background:#f1f3f2;border-radius:16px;overflow:hidden;line-height:1.2}}
 .card img{{width:{CARD}px;height:{CARD}px;object-fit:cover;object-position:78% 55%}} .card b{{display:block;font-size:44px;font-weight:700;margin-bottom:6px}} .card span{{display:block;font-size:36px;color:#4d5960}}
 .dots{{position:absolute;left:64px;height:90px;box-sizing:border-box;padding:36px 32px;background:#fff;border-radius:24px;opacity:0;display:flex;gap:14px;box-shadow:0 2px 3px rgba(0,0,0,.16)}}
 .dots i{{width:20px;height:20px;border-radius:50%;background:#98a2a8;display:block}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
 <svg id="bg" viewBox="0 0 1080 1920" fill="none" stroke="#d6ccbe" stroke-width="3">{pat}</svg>
 <div id="chat">{chr(10).join(html)}</div>
 <div id="fic">Påhittad chatt från RESET</div>
 <div id="head"><div id="clock">21:38</div><div id="bat"><i></i></div>{ic(24, 132, '<path d="M42 24H8M22 10L8 24l14 14"/>', 66)}
  <div id="av"><svg viewBox="0 0 108 108" fill="#6f9a92"><circle cx="38" cy="42" r="15"/><path d="M10 92c0-40 56-40 56 0z"/><circle cx="72" cy="46" r="13"/><path d="M56 96c0-38 46-38 46 0z"/></svg></div>
  <b>Tjejerna</b><span>Sara, Lina, Elin, du</span>
  {ic(800, 130, '<rect x="4" y="13" width="27" height="22" rx="4"/><path d="M31 22l12-7v18l-12-7"/>')}{ic(904, 132, '<path d="M9 6c-6 6 0 18 9 27s21 13 27 6l-8-8-6 4c-6-3-10-8-13-13l4-6-8-10z" fill="#fff" stroke="none"/>', 62)}{ic(996, 130, '<path d="M24 10v.1M24 24v.1M24 38v.1" stroke-width="7"/>')}</div>
 <div id="bar"><div id="inp">Meddelande</div>{ic(56, 36, '<circle cx="24" cy="24" r="19"/><path d="M15 28q9 9 18 0M17 18v.1M31 18v.1"/>', 60, '#8b9499')}<div id="mic"></div>{ic(968, 34, '<rect x="17" y="5" width="14" height="24" rx="7" fill="#fff"/><path d="M10 23c0 18 28 18 28 0M24 37v7"/>', 64)}</div>
 <audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 {chr(10).join(js)}
 window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>"""
open(os.path.join(HERE, 'index.html'), 'w').write(page)
inp, f = [], []; L = M[1:]
for i, (t, who, *_) in enumerate(L):
    inp += ['-i', os.path.join(REPO, 'assets/audio/sfx/pop.wav')]
    f.append(f'[{i}]aresample=48000,asetrate=48000*{0.9 if who=="jag" else 1.08},aresample=48000,adelay={int(t*1000)}:all=1[a{i}]')
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
ff(*inp, '-filter_complex', ';'.join(f) + ';' + ''.join(f'[a{i}]' for i in range(len(L))) + f'amix={len(L)}:normalize=0,apad,atrim=0:{DUR}', '-ar', '48000', '-ac', '2', f'{B}/sfx.wav')
ff('-i', f'{REPO}/assets/images/lifestyle/ai-home-hand-sprayar-kudde.jpg', '-vf', 'crop=iw:iw*0.836:0:ih*0.05', '-q:v', '2', f'{B}/home.jpg')
open(os.path.join(HERE, 'assets.txt'), 'w').write(''.join(f'{REL}/build/{n}\n' for n in ('sfx.wav', 'home.jpg')))
