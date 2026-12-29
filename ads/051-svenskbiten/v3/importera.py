#!/usr/bin/env python3
"""051 v3 – utsnitt ur Avraz två Gemini-klipp (Drive, 00 Inkorg/05 Kläder, se assets/KATALOG.md).
Lägg originalen som a.mp4 (kvinnan mittemot) och b.mp4 (mormor skjuter fatet) i en mapp och kör:
python3 ads/051-svenskbiten/v3/importera.py <mapp>"""
import os, subprocess, sys
SRC = sys.argv[1]
FOOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'assets/video/footage')
# namn: (källa, utsnitt b:h:x:y eller None)
CLIPS = {
    'ai-fika-kvinna-mittemot-mormor-hel':     ('a', None),
    'ai-fika-kvinnan-ler-utan-mormor':        ('a', '350:622:370:60'),
    'ai-fika-kanelbulle-pa-fat-narbild':      ('a', '360:640:232:560'),
    'ai-fika-mormor-skjuter-bullen':          ('b', None),
    'ai-fika-bulle-och-mormors-hander':       ('b', '400:712:10:500'),
    'ai-fika-mormor-halvbild':                ('b', '560:996:0:90'),
    'ai-fika-kvinnan-haller-koppen':          ('b', '405:720:315:520'),
    'ai-fika-kvinnan-ler-mot-mormor':         ('b', '350:622:370:60'),
}
for name, (k, crop) in CLIPS.items():
    vf = (f'crop={crop},' if crop else '') + 'scale=1080:1920:flags=lanczos' + (',unsharp=5:5:0.6' if crop else '')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', os.path.join(SRC, k + '.mp4'), '-vf', vf, '-an',
                    '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', os.path.join(FOOT, name + '.mp4')], check=True)
