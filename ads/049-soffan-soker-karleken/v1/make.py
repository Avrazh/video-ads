#!/usr/bin/env python3
"""049 v1 – Soffan söker kärleken (Home). Påhittad dejtingapp. Ombyggd från ChatGPT:s home_dejtingappen_v1.mp4 (Avraz 2026-12-28).
Kör: python3 ads/049-soffan-soker-karleken/v1/make.py && tools/hyperframes/render.sh ads/049-soffan-soker-karleken/v1 && ads/049-soffan-soker-karleken/v1/ljud.sh
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
REL = os.path.relpath(HERE, REPO); B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
A = REPO + '/assets/'
DUR = 18.4
# bilder till korten (960×600)
ff('-ss', '3.5', '-i', A+'video/footage/ai-home-dorr-oppnas-in-i-hemmet.mp4', '-frames:v', '1', '-vf', 'scale=1080:1920:flags=lanczos,crop=1000:625:80:900,scale=1200:-2', '-q:v', '2', B+'/soffa.jpg')
ff('-i', A+'images/lifestyle/stock-doftljus-slocknat-rok.jpg', '-vf', 'crop=iw:iw*0.625:0:ih-iw*0.625,scale=1200:-2', '-q:v', '2', B+'/ljus.jpg')
ff('-ss', '1', '-i', A+'video/footage/ai-spargris-i-tvattmaskin.mp4', '-frames:v', '1', '-vf', 'scale=1080:1920:flags=lanczos,crop=1080:675:0:270,scale=1200:-2', '-q:v', '2', B+'/tvatt.jpg')
ff('-i', A+'images/lifestyle/ai-home-hand-sprayar-kudde-gron.jpg', '-vf', 'crop=1254:784:0:100,scale=1200:-2', '-q:v', '2', B+'/home.jpg')
ff('-i', A+'images/lifestyle/ai-home-flaska-i-handen-gron.jpg', '-q:v', '2', B+'/flaska.jpg')

HEART = 'M50 88C20 66 6 48 6 30 6 14 18 6 29 6c10 0 17 6 21 13C54 12 61 6 71 6c11 0 23 8 23 24 0 18-14 36-44 58z'
heart = lambda c, w: f'<svg width="{w}" height="{w}" viewBox="0 0 100 94"><path d="{HEART}" fill="{c}"/></svg>'
T1, T2, T3, TM, TE = 4.3, 7.4, 10.3, 13.0, 15.2      # doftljuset, tvättmaskinen, Home, match, slutbild
SW = .42
CARDS = [('k0', 'soffa', 'Soffan, 7'), ('k1', 'ljus', 'Doftljuset, 2'), ('k2', 'tvatt', 'Tvättmaskinen, 11'), ('k3', 'home', 'Reset Home, ny här')]
ROWS = {  # kort: [(tid, etikett, text)]
    'k0': [(0, 'Gillar', 'Filmkvällar, pizza, hundmys'), (1.0, 'Svaghet', 'Tar åt mig all lukt'), (2.3, 'Söker', 'Någon som fräschar upp mig')],
    'k1': [(T1, 'Om mig', 'Brinner för allt jag gör')],
    'k2': [(T2, 'Om mig', 'Gillar långa program')],
    'k3': [(T3, 'Om mig', 'Tar bort dålig lukt<br>och fräschar upp')],
}
SAY = {'k1': (T1+1.15, 'Slocknade första kvällen.'), 'k2': (T2+1.1, 'Jag får inte plats.'), 'k3': (T3+1.45, 'Äntligen!')}
OUT = {'k0': (T1, 0), 'k1': (T2, -1), 'k2': (T3, -1), 'k3': (TM, 1)}
h, js, snd = [], [], []
for z, (k, img, name) in enumerate(CARDS):
    rows = ''
    for i, (t, lab, txt) in enumerate(ROWS[k]):
        rows += f'<div class="r" id="{k}r{i}"><small>{lab}</small><p>{txt}</p></div>'
        if i:
            js.append(f'tl.fromTo("#{k}r{i}", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:.22, ease:"back.out(1.8)"}}, {t});'); snd.append((t, 'pop', .8, 1.0))
    say = ''
    if k in SAY:
        t, s = SAY[k]
        say = f'<div class="say" id="{k}s"><img src="assets/soffa.jpg" /><b>{s}</b></div>'
        js.append(f'tl.fromTo("#{k}s", {{opacity:0, scale:.7}}, {{opacity:1, scale:1, duration:.24, ease:"back.out(2)"}}, {t});'); snd.append((t, 'pop', .9, 1.12))
    st = '' if k == 'k0' else f'<div class="st {"ja" if k=="k3" else "nej"}" id="{k}st">{"JA!" if k=="k3" else "NEJ"}</div>'
    h.append(f'<div class="k" id="{k}" style="z-index:{20-z}"><div class="im"><img id="{k}i" src="assets/{img}.jpg" /></div>{st}<h2>{name}</h2>{rows}{say}</div>')
    t0 = 0 if k == 'k0' else {'k1': T1, 'k2': T2, 'k3': T3}[k]; t1, d = OUT[k]
    js.append(f'tl.fromTo("#{k}i", {{scale:1.0}}, {{scale:1.09, duration:{round(t1-t0, 2)}, ease:"none", immediateRender:false}}, {t0});')
    # nästa kort ligger bakom och växer fram; kortet sveps ut
    if k != 'k0':
        prev = CARDS[z-1][0]; tp = OUT[prev][0]
        js.append(f'tl.fromTo("#{k}", {{scale:.94, opacity:0}}, {{scale:1, opacity:1, duration:.25, ease:"power2.out"}}, {round(tp-.3, 2)});')
    if d:
        ts = round(t1-.95, 2); btn = '#bja' if d > 0 else '#bnej'
        js += [f'tl.fromTo("#{k}st", {{opacity:0, scale:1.9}}, {{opacity:1, scale:1, duration:.18, ease:"power3.in"}}, {ts});',
               f'tl.to("{btn}", {{scale:1.28, duration:.12, yoyo:true, repeat:1}}, {ts});',
               f'tl.to("#{k}", {{rotation:{3*d}, x:{40*d}, duration:.2}}, {ts+.12});',
               f'tl.to("#{k}", {{x:{1250*d}, rotation:{22*d}, duration:{SW}, ease:"power2.in"}}, {round(t1-SW, 2)});']
        snd += [(ts, 'boing' if d < 0 else 'pop', .55 if d < 0 else 1, .9 if d < 0 else 1.3), (t1-SW+.05, 'whoosh', .8, 1)]
    else:   # soffans egen profil: krymper upp till rubrikraden, "Nu letar soffan"
        js.append(f'tl.to("#k0", {{y:-900, scale:.3, opacity:0, duration:{SW}, ease:"power2.in"}}, {round(t1-SW, 2)});'); snd.append((t1-SW+.05, 'whoosh', .8, 1.1))
js += ['tl.fromTo("#k0", {scale:.965, rotation:-1.2}, {scale:1, rotation:0, duration:.35, ease:"back.out(2)"}, 0);',
       f'tl.set("#h1", {{opacity:0}}, {T1-.1});tl.fromTo("#h2", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.25}}, {T1-.1});',
       f'tl.fromTo("#btn", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.3, ease:"back.out(1.6)"}}, {T1-.1});',
       # match
       f'tl.fromTo("#ma", {{opacity:0}}, {{opacity:1, duration:.12}}, {TM-.05});',
       f'tl.fromTo("#mt", {{scale:.3, rotation:-8}}, {{scale:1, rotation:-3, duration:.45, ease:"back.out(2.4)"}}, {TM});',
       f'tl.fromTo("#c1", {{x:-700}}, {{x:0, duration:.42, ease:"back.out(1.5)"}}, {TM});tl.fromTo("#c2", {{x:700}}, {{x:0, duration:.42, ease:"back.out(1.5)"}}, {TM});',
       f'tl.fromTo("#mh", {{scale:0}}, {{scale:1, duration:.35, ease:"back.out(3)"}}, {TM+.35});tl.to("#mh", {{scale:1.16, duration:.22, yoyo:true, repeat:5}}, {TM+.75});',
       f'tl.fromTo("#mb", {{opacity:0, scale:.75}}, {{opacity:1, scale:1, duration:.25, ease:"back.out(2)"}}, {TM+.85});',
       # slutbild
       f'tl.set("#fic", {{color:"#ffe3e8"}}, {TM});tl.set("#fic", {{color:"#7d6670"}}, {TE+.08});',
       f'tl.fromTo("#en", {{opacity:0}}, {{opacity:1, duration:.15}}, {TE});tl.fromTo("#ef img", {{scale:1.08}}, {{scale:1, duration:{round(DUR-TE, 2)}, ease:"none"}}, {TE});',
       f'tl.fromTo("#e2", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:.28}}, {TE+.2});tl.fromTo("#e3", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:.28, ease:"back.out(1.8)"}}, {TE+.5});',
       f'tl.fromTo("#e4", {{opacity:0}}, {{opacity:1, duration:.3}}, {TE+.95});']
snd += [(TM, 'ding', 1, 1), (TM+.85, 'pop', .9, 1.12), (TE+.5, 'pop', .8, 1)]
for i in range(14):   # hjärtan som stiger vid matchen
    x = 60 + (i*379) % 900; d = (i*7 % 10)/14
    h.append(f'<div class="fl" id="f{i}" style="left:{x}px">{heart("#ffd9de", 50+(i*23)%60)}</div>')
    js.append(f'tl.fromTo("#f{i}", {{y:0, opacity:0}}, {{y:-1900, opacity:.75, duration:1.5, ease:"none"}}, {round(TM+d, 2)});')
kort, flygande = ''.join(h[:4]), ''.join(h[4:])
page = f"""<!doctype html>
<html lang="sv"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<!-- 049 v1 Soffan söker kärleken – genererad av make.py, ändra där. -->
<style>
 *{{box-sizing:border-box;margin:0;padding:0}} body{{width:1080px;height:1920px;overflow:hidden;background:#fbf3ee}}
 #root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fbf3ee;font-family:Inter,sans-serif;color:#2a1720}}
 #app{{position:absolute;left:60px;top:112px;display:flex;align-items:center;gap:16px;font-size:44px;font-weight:700;color:#b3264f}}
 #app span{{color:#8d7680;font-size:32px;font-weight:600;margin-left:10px}}
 .h{{position:absolute;left:60px;top:186px;width:880px;font-family:'Archivo Black',Inter,sans-serif;font-size:80px;line-height:1.04;letter-spacing:-1px}} #h2{{opacity:0}}
 .k{{position:absolute;left:50px;top:308px;width:900px;height:1040px;background:#fff;border-radius:44px;box-shadow:0 18px 50px rgba(90,30,50,.2);transform-origin:50% 100%}}
 .im{{position:absolute;left:0;top:0;width:900px;height:540px;overflow:hidden;border-radius:44px 44px 0 0}} .im img{{width:100%;height:100%;object-fit:cover}}
 .k h2{{position:absolute;left:44px;top:562px;font-size:66px;font-weight:700;line-height:1.1}}
 .r{{position:absolute;left:44px;width:820px}} .r small{{display:block;font-size:34px;font-weight:700;color:#b3264f;line-height:1.1}} .r p{{font-size:50px;font-weight:500;line-height:1.16}}
 [id$=r0]{{top:654px}} [id$=r1]{{top:776px}} [id$=r2]{{top:898px}} #k0r2 p{{font-weight:700}} #k0{{height:1048px!important}}
 .say{{position:absolute;left:34px;bottom:34px;height:132px;padding:0 44px 0 20px;display:flex;align-items:center;gap:24px;background:#b3264f;color:#fff;border-radius:66px;font-size:48px;white-space:nowrap;transform-origin:0 100%}}
 .say img{{width:96px;height:96px;border-radius:50%;object-fit:cover;border:4px solid #fff}} .say b{{font-weight:700}}
 .st{{position:absolute;top:150px;z-index:3;font-family:'Archivo Black',Inter,sans-serif;font-size:150px;line-height:1;padding:18px 40px;border:14px solid;border-radius:30px;background:rgba(255,255,255,.88);opacity:0}}
 .nej{{right:80px;color:#d6344c;rotate:12deg}} .ja{{left:70px;color:#2f8f5b;rotate:-12deg}}
 #btn{{position:absolute;left:50px;top:1376px;width:900px;display:flex;justify-content:center;gap:110px;opacity:0}}
 #btn div{{width:150px;height:150px;border-radius:50%;background:#fff;box-shadow:0 10px 28px rgba(90,30,50,.18);display:flex;align-items:center;justify-content:center}}
 #fic{{position:absolute;left:60px;bottom:286px;width:880px;text-align:center;font-size:30px;font-weight:600;color:#7d6670;z-index:60}}
 #ma{{position:absolute;inset:0;z-index:40;background:#b3264f;color:#fff;opacity:0;overflow:hidden}}
 #mt{{position:absolute;left:50px;width:900px;top:290px;text-align:center;font-family:'Archivo Black',Inter,sans-serif;font-size:122px;line-height:1.02}}
 .c{{position:absolute;top:620px;width:470px;height:470px;border-radius:50%;border:12px solid #fff;overflow:hidden}} .c img{{width:100%;height:100%;object-fit:cover}}
 #mh{{position:absolute;left:415px;top:945px;width:170px;height:170px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}}
 #mb{{position:absolute;left:80px;top:1180px;background:#fff;color:#2a1720;border-radius:44px;border-bottom-left-radius:8px;padding:30px 44px;font-size:52px;font-weight:600;line-height:1.2;transform-origin:0 100%;width:760px}} #mb small{{display:block;font-size:34px;color:#b3264f;font-weight:700}}
 .fl{{position:absolute;top:1960px;opacity:0}}
 #en{{position:absolute;inset:0;z-index:50;background:#fbf3ee;opacity:0;text-align:center}} #en>div{{position:absolute;left:60px;width:880px}}
 #ef{{top:200px;height:640px}} #ef span{{display:inline-block;width:498px;height:640px;overflow:hidden;border-radius:44px;box-shadow:0 18px 50px rgba(90,30,50,.2)}} #ef img{{width:100%;height:100%;object-fit:cover}}
 #e2{{top:876px}} #e2 b{{display:block;font-family:'Archivo Black',Inter,sans-serif;font-weight:400;font-size:78px;line-height:1.1}} #e2 p{{font-size:54px;font-weight:600;line-height:1.2;margin-top:10px}}
 #e3{{top:1122px}} #e3 b{{display:inline-block;background:#2a1720;color:#fff;border-radius:60px;padding:22px 64px;font-size:50px}} #e3 p{{font-size:34px;font-weight:600;margin-top:14px}}
 #e4{{top:1320px;font-size:46px;font-weight:700;color:#b3264f;line-height:1.2}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
 <div id="app">{heart('#b3264f', 48)}hemkär</div>
 <div id="h1" class="h">Soffan söker<br>kärleken</div><div id="h2" class="h">Vem fräschar<br>upp soffan?</div>
 {kort}
 <div id="btn"><div id="bnej"><svg width="70" height="70" viewBox="0 0 70 70"><path d="M10 10l50 50M60 10L10 60" stroke="#d6344c" stroke-width="13" stroke-linecap="round"/></svg></div><div id="bja">{heart('#2f8f5b', 84)}</div></div>
 <div id="ma">{flygande}<div id="mt">Det är en<br>match!</div><div class="c" id="c1" style="left:60px"><img src="assets/soffa.jpg" /></div><div class="c" id="c2" style="left:470px"><img src="assets/flaska.jpg" style="object-position:50% 62%" /></div>
  <div id="mh">{heart('#b3264f', 96)}</div><div id="mb"><small>Soffan</small>Hem till mig?<br>Jag är ändå alltid hemma.</div></div>
 <div id="en"><div id="ef"><span><img src="assets/flaska.jpg" /></span></div>
  <div id="e2"><b>Reset Home</b><p>Tar bort dålig lukt<br>och fräschar upp.</p></div><div id="e3"><b>resetlabs.se</b><p>60 dagars pengarna-tillbaka-garanti</p></div>
  <div id="e4">Skicka till någon vars soffa<br>behöver en dejt.</div></div>
 <div id="fic">Påhittad app från RESET</div>
 <audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 {chr(10).join(js)}
 window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>"""
page = page.replace('top:308px', 'top:384px').replace('height:1040px', 'height:1010px').replace('top:1376px', 'top:1412px')
open(os.path.join(HERE, 'index.html'), 'w').write(page)
inp, f = [], []
for i, (t, s, v, p) in enumerate(snd):
    inp += ['-i', f'{A}audio/sfx/{s}.wav']
    f.append(f'[{i}]aresample=48000,asetrate=48000*{p},aresample=48000,volume={v},adelay={int(t*1000)}:all=1[a{i}]')
ff(*inp, '-filter_complex', ';'.join(f) + ';' + ''.join(f'[a{i}]' for i in range(len(snd))) + f'amix={len(snd)}:normalize=0,alimiter=limit=.8,apad,atrim=0:{DUR}', '-ar', '48000', '-ac', '2', f'{B}/sfx.wav')
open(os.path.join(HERE, 'assets.txt'), 'w').write(''.join(f'{REL}/build/{n}\n' for n in ('sfx.wav', 'soffa.jpg', 'ljus.jpg', 'tvatt.jpg', 'home.jpg', 'flaska.jpg')))
