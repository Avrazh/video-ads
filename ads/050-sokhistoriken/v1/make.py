#!/usr/bin/env python3
"""050 v1 – Sökhistoriken (Move). Påhittad sökhistorik som spårar ur. Ombyggd från ChatGPT:s move_google-sokhistorik_v1.mp4 (Avraz 2026-12-29).
Kör: python3 ads/050-sokhistoriken/v1/make.py && tools/hyperframes/render.sh ads/050-sokhistoriken/v1 && ads/050-sokhistoriken/v1/ljud.sh
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
REL = os.path.relpath(HERE, REPO); B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
A = REPO + '/assets/'
DUR = 18.0
ff('-i', A+'images/lifestyle/ai-move-hand-sprayar-sneakers.jpg', '-vf', 'crop=iw:iw*0.7:0:ih*0.08,scale=1200:-2', '-q:v', '2', B+'/spray.jpg')
ff('-i', A+'images/lifestyle/ai-move-sneakers-gymvaska.jpg', '-vf', 'scale=1100:-2', '-q:v', '2', B+'/flaska.jpg')
# (start, sista tecknet, sökning trycks, text, klockslag, redan skrivet från början)
Q = [
    (0.0,  1.2,  2.1,  'hur får man bort lukt ur skor', '21:38', 13),
    (2.35, 3.95, 4.75, 'kan man köra skor i diskmaskinen', '21:44', 0),
    (5.0,  7.2,  8.3,  'hur förklarar jag skorna i diskmaskinen för min sambo', '22:31', 0),
    (8.55, 9.95, 10.9, 'kan man bo hos mamma vid 34', '22:58', 0),
    (11.15, 11.7, 12.1, 'reset move', '23:04', 0),
]
TR, TE = 12.2, 14.6           # sökträffen, slutbilden
KEYS = ['qwertyuiopå', 'asdfghjklöä', 'zxcvbnm']
kid = {c: f'y{i}' for i, c in enumerate(''.join(KEYS))}; kid[' '] = 'ysp'
js, snd, fields, hist, clocks = [], [], '', '', ''
n = len(Q)
for i, (t0, t1, ts, txt, cl, pre) in enumerate(Q):
    # hela ord hålls ihop så att radbrytningen inte hoppar medan man skriver
    words, k, spans = txt.split(' '), 0, ''
    for w, word in enumerate(words):
        cs = ''
        for ch in word:
            cs += f'<i id="q{i}c{k}" style="opacity:{1 if k < pre else 0}">{ch}</i>'; k += 1
        spans += f'<span class="w">{cs}</span>'
        if w < len(words) - 1: spans += ' '; k += 1
    fields += f'<div class="q" id="q{i}" style="opacity:{0 if i else 1}">{spans}</div>'
    clocks += f'<div class="cl" id="cl{i}" style="opacity:{0 if i else 1}">{cl}</div>'
    if i:
        js.append(f'tl.set("#q{i-1}", {{opacity:0}}, {round(Q[i-1][2]+.06, 2)});tl.set("#q{i}", {{opacity:1}}, {t0});tl.set("#cl{i-1}", {{opacity:0}}, {t0});tl.set("#cl{i}", {{opacity:1}}, {t0});')
    N = len(txt) - pre; dt = (t1 - t0) / N
    for j in range(N):
        k = pre + j; t = round(t0 + dt*(j+1) - (dt*.6 if not i and not j else 0), 3); ch = txt[k]
        if ch != ' ': js.append(f'tl.set("#q{i}c{k}", {{opacity:1}}, {t});')
        if ch in kid: js.append(f'tl.set("#{kid[ch]}", {{backgroundColor:"#a9c4f5"}}, {t});tl.set("#{kid[ch]}", {{backgroundColor:"#ffffff"}}, {round(t+.075, 3)});')
        if j % 2 == 0: snd.append((t, 'tick', .5 if ch != ' ' else .4, 1 + (j*7 % 5)*.05))
    js.append(f'tl.to("#go", {{scale:.86, duration:.07, yoyo:true, repeat:1}}, {round(ts-.1, 2)});'); snd.append((ts-.05, 'pop', 1, .9))
    if i < n - 1:
        rh = {0: 1, 1: 1, 2: 2, 3: 1}[i]
        hist += f'<div class="hi" id="h{i}" style="height:{56+58*rh+20}px"><svg width="52" height="52" viewBox="0 0 48 48" fill="none" stroke="#6b7177" stroke-width="4" stroke-linecap="round"><circle cx="24" cy="24" r="19"/><path d="M24 13v12l8 5"/></svg><p>{txt}<small>{cl}</small></p></div>'
# historiken: nyast överst, äldre skjuts ner
H = [56+58*r+20 for r in (1, 1, 2, 1)]
for i in range(n - 1):
    t = round(Q[i][2] + .06, 2)
    js.append(f'tl.fromTo("#h{i}", {{opacity:0, y:-150, scale:.96}}, {{opacity:1, y:0, scale:1, duration:.26, ease:"power3.out"}}, {t});')
    for j in range(i):
        y = sum(H[j+1:i+1]); js.append(f'tl.to("#h{j}", {{y:{y}, duration:.26, ease:"power3.out"}}, {t});')
js += [f'tl.fromTo("#res", {{opacity:0, y:120}}, {{opacity:1, y:0, duration:.28, ease:"power3.out"}}, {TR});',
       f'tl.to("#kb", {{y:720, duration:.25, ease:"power2.in"}}, {TR-.05});',
       f'tl.fromTo("#ri", {{scale:1}}, {{scale:1.08, duration:{round(TE-TR, 2)}, ease:"none"}}, {TR});',
       f'tl.fromTo("#en", {{opacity:0}}, {{opacity:1, duration:.15}}, {TE});tl.fromTo("#ef img", {{scale:1.08}}, {{scale:1, duration:{round(DUR-TE, 2)}, ease:"none"}}, {TE});',
       f'tl.fromTo("#e2", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:.28}}, {TE+.2});tl.fromTo("#e3", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:.28, ease:"back.out(1.8)"}}, {TE+.5});',
       f'tl.fromTo("#e4", {{opacity:0}}, {{opacity:1, duration:.3}}, {TE+.95});']
snd += [(TR, 'ding', .8, 1), (TE, 'whoosh', .6, 1), (TE+.5, 'pop', .8, 1)]
kb = ''
for r, row in enumerate(KEYS):
    w = 82; x0 = (1080 - len(row)*(w+12) + 12)/2
    kb += ''.join(f'<div class="ky" id="{kid[c]}" style="left:{x0+j*(w+12)}px;top:{28+r*124}px;width:{w}px">{c}</div>' for j, c in enumerate(row))
kb += '<div class="ky" id="ysp" style="left:240px;top:400px;width:520px;font-size:34px;color:#6b7177">svenska</div><div class="ky" style="left:29px;top:400px;width:196px;background:#ccd3da;font-size:38px">123</div><div class="ky" id="go">Sök</div>'
G = ''.join(f'<i style="color:{c}">{l}</i>' for l, c in zip('Google', ('#4285f4', '#ea4335', '#fbbc05', '#4285f4', '#34a853', '#ea4335')))
page = f"""<!doctype html>
<html lang="sv"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<!-- 050 v1 Sökhistoriken – genererad av make.py, ändra där. -->
<style>
 *{{box-sizing:border-box;margin:0;padding:0}} i{{font-style:normal}} body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
 #root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:Inter,sans-serif;color:#202124}}
 .cl{{position:absolute;left:62px;top:104px;font-size:44px;font-weight:700;line-height:1}}
 #bat{{position:absolute;left:858px;top:108px;width:58px;height:30px;border:4px solid #202124;border-radius:9px}} #bat i{{position:absolute;left:3px;top:3px;bottom:3px;width:14px;background:#d93025;border-radius:2px}}
 #g{{position:absolute;left:0;width:970px;top:176px;text-align:center;font-size:112px;font-weight:600;letter-spacing:-6px;line-height:1.15}}
 #box{{position:absolute;left:50px;top:326px;width:870px;height:214px;border:3px solid #dadce0;border-radius:54px;box-shadow:0 6px 20px rgba(60,64,67,.16);background:#fff}}
 #box svg{{position:absolute;left:32px;top:44px}}
 .q{{position:absolute;left:102px;top:34px;width:760px;font-size:53px;font-weight:600;line-height:72px;letter-spacing:-.5px}} .w{{white-space:nowrap}}
 #hh{{position:absolute;left:62px;top:572px;font-size:36px;font-weight:700;color:#5f6368}}
 #hist{{position:absolute;left:62px;top:636px;width:850px}}
 .hi{{position:absolute;left:0;top:0;width:850px;display:flex;gap:26px;opacity:0}} .hi svg{{flex:none;margin-top:6px}} .hi p{{font-size:47px;line-height:58px;font-weight:500;letter-spacing:-.5px}} .hi small{{display:block;font-size:34px;line-height:44px;color:#5f6368;font-weight:500}}
 #kb{{position:absolute;left:0;top:1296px;width:1080px;height:624px;background:#e3e7ec;z-index:5}}
 .ky{{position:absolute;height:106px;background:#fff;border-radius:16px;box-shadow:0 3px 0 rgba(0,0,0,.18);font-size:50px;font-weight:500;display:flex;align-items:center;justify-content:center}}
 #go{{left:775px;top:400px;width:276px;background:#1a6fe0;color:#fff;font-weight:700;font-size:46px}}
 #res{{position:absolute;left:0;top:572px;width:1080px;height:1348px;background:#fff;opacity:0;z-index:4;padding:10px 0 0 60px}}
 #res small{{display:block;font-size:38px;color:#3c4043;font-weight:600}} #res b{{display:block;font-size:66px;font-weight:700;color:#1a4fc0;line-height:1.15;margin:4px 0 6px}} #res p{{font-size:52px;font-weight:500;line-height:1.2}}
 #rf{{width:850px;height:580px;overflow:hidden;border-radius:36px;margin-top:26px}} #rf img{{width:100%;height:100%;object-fit:cover}}
 #en{{position:absolute;inset:0;z-index:50;background:#f6efec;opacity:0;text-align:center}} #en>div{{position:absolute;left:60px;width:880px}}
 #ef{{top:200px;height:640px}} #ef span{{display:inline-block;width:640px;height:640px;overflow:hidden;border-radius:44px;box-shadow:0 18px 50px rgba(60,40,40,.2)}} #ef img{{width:100%;height:100%;object-fit:cover;object-position:50% 55%}}
 #e2{{top:876px}} #e2 b{{display:block;font-family:'Archivo Black',Inter,sans-serif;font-weight:400;font-size:78px;line-height:1.1}} #e2 p{{font-size:54px;font-weight:600;line-height:1.2;margin-top:10px}}
 #e3{{top:1122px}} #e3 b{{display:inline-block;background:#202124;color:#fff;border-radius:60px;padding:22px 64px;font-size:50px}} #e3 p{{font-size:34px;font-weight:600;margin-top:14px}}
 #e4{{top:1316px;font-size:46px;font-weight:700;color:#1a4fc0;line-height:1.2}}
 #fic{{position:absolute;left:60px;top:1236px;width:850px;text-align:center;font-size:30px;font-weight:600;color:#6b7177;z-index:60}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
 {clocks}<div id="bat"><i></i></div><div id="g">{G}</div>
 <div id="box"><svg width="54" height="54" viewBox="0 0 48 48" fill="none" stroke="#5f6368" stroke-width="5" stroke-linecap="round"><circle cx="20" cy="20" r="14"/><path d="M31 31l12 12"/></svg>{fields}</div>
 <div id="hh">Senaste sökningar</div><div id="hist">{hist}</div>
 <div id="res"><small>resetlabs.se</small><b>Reset Move</b><p>Tar bort dålig lukt<br>och fräschar upp.</p><div id="rf"><img id="ri" src="assets/spray.jpg" /></div></div>
 <div id="kb">{kb}</div>
 <div id="en"><div id="ef"><span><img src="assets/flaska.jpg" /></span></div>
  <div id="e2"><b>Reset Move</b><p>Tar bort dålig lukt<br>och fräschar upp.</p></div><div id="e3"><b>resetlabs.se</b><p>60 dagars pengarna-tillbaka-garanti</p></div>
  <div id="e4">Skicka till någon<br>som har googlat värre.</div></div>
 <div id="fic">Påhittad sökhistorik från RESET</div>
 <audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="60"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 tl.set("#fic", {{top:1600}}, {TR});
 {chr(10).join(js)}
 window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>"""
open(os.path.join(HERE, 'index.html'), 'w').write(page)
# tangentljud: kort, dämpat klick
ff('-f', 'lavfi', '-i', 'anoisesrc=d=0.03:c=pink:r=48000:seed=3', '-af', 'highpass=f=900,lowpass=f=4200,afade=t=out:st=0.004:d=0.026,volume=1.1', B+'/tick.wav')
inp, f = [], []
for i, (t, s, v, p) in enumerate(snd):
    inp += ['-i', B+'/tick.wav' if s == 'tick' else f'{A}audio/sfx/{s}.wav']
    f.append(f'[{i}]aresample=48000,asetrate=48000*{p},aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={max(0, int(t*1000))}:all=1[a{i}]')
ff(*inp, '-filter_complex', ';'.join(f) + ';' + ''.join(f'[a{i}]' for i in range(len(snd))) + f'amix={len(snd)}:normalize=0,alimiter=limit=.8,apad,atrim=0:{DUR}', '-ar', '48000', '-ac', '2', f'{B}/sfx.wav')
open(os.path.join(HERE, 'assets.txt'), 'w').write(''.join(f'{REL}/build/{n}\n' for n in ('sfx.wav', 'spray.jpg', 'flaska.jpg')))
