#!/usr/bin/env python3
"""Claudes sida av appen RESET Videoflöde (tools/videoflode/).

    python3 tools/videoflode.py lista                    # videor per mapp, önskemål, vad som saknar förhandsversion
    python3 tools/videoflode.py forhandsvisningar [N]    # gör små förhandsversioner (högst N) av videor som saknar en
    python3 tools/videoflode.py data data.json           # siffror, titlar och tider till appen (format: README)
    python3 tools/videoflode.py onskemal <oid> byggs|klar
    python3 tools/videoflode.py ljud <oid>               # skriver ut ett inspelat önskemål som text

Länken (med ?k=…) läses från VIDEOFLODE_URL eller ~/.reset_videoflode_url. Skriv aldrig ut den.
"""
import base64, concurrent.futures as cf, json, os, subprocess, sys, tempfile
import requests

MAPPNAMN = {'u': 'Utkast', 'o': 'Organiskt – redo', 'p': 'Publicerat', 'b': 'Betalt – redo', 'm': 'I Meta'}


def lank():
    u = os.environ.get('VIDEOFLODE_URL', '').strip()
    p = os.path.expanduser('~/.reset_videoflode_url')
    if not u and os.path.exists(p):
        u = open(p).read().strip()
    if '?k=' not in u:
        sys.exit('VIDEOFLODE_URL saknas (appens länk med ?k=…, se tools/videoflode/README.md)')
    return u.split('?k=', 1)


def anropa(action, **d):
    url, k = lank()
    try:
        r = requests.post(url, data=json.dumps({'k': k, 'action': action, **d}), timeout=180)
        s = r.json()
    except (requests.RequestException, ValueError):
        raise SystemExit('Appen svarade inte som väntat')  # felet kan innehålla länken – skriv inte ut det
    if not s.get('ok'):
        raise SystemExit(f'Appen: {s.get("fel")}')
    return s['svar']


def forhandsvisning(f):
    with tempfile.TemporaryDirectory() as t:
        a, b = f'{t}/a', f'{t}/b.mp4'
        with requests.get(f'https://drive.usercontent.google.com/download?id={f["id"]}&export=download&confirm=t',
                          stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(a, 'wb') as ut:
                for bit in r.iter_content(1 << 20):
                    ut.write(bit)
        if os.path.getsize(a) != f['stl']:
            raise RuntimeError('nedladdningen blev inte hel')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a, '-map', '0:v:0', '-map', '0:a:0?',
                        '-vf', "scale='min(720,iw)':-2,format=yuv420p", '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '27', '-maxrate', '1600k', '-bufsize', '3200k', '-g', '50', '-threads', '2',
                        '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', b], check=True)
        anropa('forhandsvisning', md5=f['md5'], innehall=base64.b64encode(open(b, 'rb').read()).decode())
        return os.path.getsize(b)


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == 'lista':
        s = anropa('lista')
        for m, l in s['mappar'].items():
            print(f'== {MAPPNAMN[m]} ({len(l)})')
            for f in l:
                print(f'  {f["id"]}  {f["fil"]}{"" if f["fv"] else "  [saknar förhandsversion]"}')
        print(f'== Önskemål ({len(s["onskemal"])})')
        for o in s['onskemal']:
            print(json.dumps(o, ensure_ascii=False))
            if o.get('ljud'):
                print(f'  ^ INSPELAT: läs det först med  python3 tools/videoflode.py ljud {o["oid"]}  (gäller utöver texten)')
    elif a[0] == 'forhandsvisningar':
        s, sett = anropa('lista'), {}
        for m in 'uobpm':
            for f in s['mappar'][m]:
                if not f['fv']:
                    sett.setdefault(f['md5'], f)
        l = list(sett.values())[:int(a[1]) if len(a) > 1 else None]
        fel = 0
        with cf.ThreadPoolExecutor(3) as ex:
            for f, j in [(f, ex.submit(forhandsvisning, f)) for f in l]:
                try:
                    print(f'✓ {f["fil"]}  {f["stl"]/1e6:.0f} → {j.result()/1e6:.1f} MB', flush=True)
                except (Exception, SystemExit) as e:
                    fel += 1
                    print(f'✗ {f["fil"]}: {type(e).__name__}', flush=True)
        print(f'Klart: {len(l) - fel} av {len(l)}')
        sys.exit(1 if fel else 0)
    elif a[0] == 'data' and len(a) == 2:
        anropa('data', data=json.load(open(a[1])))
        print('✓ data skickad')
    elif a[0] == 'ljud' and len(a) == 2:
        s = anropa('ljud', oid=a[1])
        with tempfile.TemporaryDirectory() as t:
            f = os.path.join(t, 'ljud.' + s['fil'].rsplit('.', 1)[1])
            open(f, 'wb').write(base64.b64decode(s['b64']))
            import stable_whisper
            print(stable_whisper.load_model('small').transcribe(f, language='sv', verbose=None).text.strip())
    elif a[0] == 'onskemal' and len(a) == 3:
        anropa('onskemal-status', oid=a[1], status=a[2])
        print('✓ status ändrad')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
