#!/usr/bin/env python3
"""Ladda upp filer till Google Drive via RESET:s Apps Script-webbapp (tools/drive-upload/).

    python3 tools/drive_upload.py <mapp-id> fil.mp4[=nytt-namn.mp4] [fil2 ...]
    python3 tools/drive_upload.py --byt-namn <drive-id>=<nytt-namn.mp4> [...]
    python3 tools/drive_upload.py --flytta <mapp-id> <drive-id> [...]

--byt-namn byter bara namn på filer under "Annonser" i Drive (samma filändelse som förut).
--flytta flyttar filer under "Annonser" till en annan mapp under "Annonser".

Webbappens länk läses från miljövariabeln DRIVE_UPLOAD_URL (eller filen ~/.reset_drive_upload_url).
Webbappen öppnar en uppladdningssession i Drive; filen skickas sedan direkt till Drive i delar
(full kvalitet, ingen 3 MB-gräns).
"""
import json, mimetypes, os, sys
import requests

DEL = 8 * 1024 * 1024  # 8 MB per del (måste vara multipel av 256 KB)


def webbapp_url():
    url = os.environ.get('DRIVE_UPLOAD_URL', '').strip()
    p = os.path.expanduser('~/.reset_drive_upload_url')
    if not url and os.path.exists(p):
        url = open(p).read().strip()
    if not url:
        sys.exit('DRIVE_UPLOAD_URL saknas (webbappens länk, se tools/drive-upload/README.md)')
    return url


def ladda_upp(url, mapp, sokvag, namn):
    storlek = os.path.getsize(sokvag)
    typ = mimetypes.guess_type(namn)[0] or 'application/octet-stream'
    # POST → 302 → GET (Apps Script-standard); requests följer omdirigeringen.
    r = requests.post(url, data=json.dumps({'name': namn, 'folder': mapp, 'mimeType': typ, 'size': storlek}),
                      headers={'Content-Type': 'application/json'}, timeout=120)
    try:
        svar = r.json()
    except ValueError:
        sys.exit(f'Oväntat svar från webbappen ({r.status_code}): {r.text[:300]}')
    if not svar.get('ok'):
        sys.exit(f'{namn}: {svar.get("fel")}')
    up = svar['uploadUrl']
    with open(sokvag, 'rb') as f:
        start = 0
        while start < storlek:
            bit = f.read(DEL)
            slut = start + len(bit) - 1
            r = requests.put(up, data=bit, timeout=600,
                             headers={'Content-Length': str(len(bit)),
                                      'Content-Range': f'bytes {start}-{slut}/{storlek}'})
            if r.status_code in (200, 201):
                info = r.json()
                print(f'✓ {namn}  ({storlek/1e6:.1f} MB)  {info.get("webViewLink", info.get("id"))}')
                return info
            if r.status_code != 308:
                sys.exit(f'{namn}: Drive svarade {r.status_code}: {r.text[:300]}')
            start = slut + 1
    sys.exit(f'{namn}: uppladdningen avslutades inte')


def byt_namn(url, fil_id, namn):
    r = requests.post(url, data=json.dumps({'action': 'rename', 'id': fil_id, 'name': namn}),
                      headers={'Content-Type': 'application/json'}, timeout=120)
    try:
        svar = r.json()
    except ValueError:
        sys.exit(f'Oväntat svar från webbappen ({r.status_code}): {r.text[:300]}')
    if not svar.get('ok'):
        fel = svar.get('fel') or ''
        if 'id och name' in fel or 'name, folder' in fel:
            fel += ' – webbappen saknar namnbyte: publicera den nya Code.gs (se tools/drive-upload/README.md)'
        print(f'✗ {fil_id}: {fel}')
        return False
    print(f'✓ {svar["gammalt"]}  →  {svar["nytt"]}')
    return True


def flytta(url, fil_id, mapp):
    r = requests.post(url, data=json.dumps({'action': 'move', 'id': fil_id, 'folder': mapp}),
                      headers={'Content-Type': 'application/json'}, timeout=120)
    try:
        svar = r.json()
    except ValueError:
        sys.exit(f'Oväntat svar från webbappen ({r.status_code}): {r.text[:300]}')
    if not svar.get('ok'):
        fel = svar.get('fel') or ''
        if 'name, folder' in fel:
            fel += ' – webbappen saknar flytt: publicera den nya Code.gs (se tools/drive-upload/README.md)'
        print(f'✗ {fil_id}: {fel}')
        return False
    print(f'✓ {svar["namn"]}  →  {svar["mapp"]}')
    return True


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    url = webbapp_url()
    if sys.argv[1] == '--byt-namn':
        ok = True
        for arg in sys.argv[2:]:
            fil_id, _, namn = arg.partition('=')
            if not namn:
                sys.exit(f'Saknar nytt namn: {arg} (skriv <drive-id>=<nytt-namn>)')
            ok = byt_namn(url, fil_id, namn) and ok
        sys.exit(0 if ok else 1)
    if sys.argv[1] == '--flytta':
        if len(sys.argv) < 4:
            sys.exit(__doc__)
        ok = True
        for fil_id in sys.argv[3:]:
            ok = flytta(url, fil_id, sys.argv[2]) and ok
        sys.exit(0 if ok else 1)
    mapp = sys.argv[1]
    for arg in sys.argv[2:]:
        sokvag, _, namn = arg.partition('=')
        ladda_upp(url, mapp, sokvag, namn or os.path.basename(sokvag))


if __name__ == '__main__':
    main()
