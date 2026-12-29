#!/usr/bin/env python3
"""051 v4 – nya Pexels-klipp. Lägg nedladdningarna (<Pexels-id>.mp4) i en mapp och kör:
python3 ads/051-svenskbiten/v4/importera.py <mapp>"""
import os, subprocess, sys
SRC = sys.argv[1]
FOOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'assets/video/footage')
HDR = 'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'
# namn: (Pexels-id, start, längd, extra filter före skalning)
CLIPS = {
    'stock-sverige-flaggor-mot-himmel':          (32316972, 5.0, 4, ''),
    'stock-sverige-rod-stuga-vid-vattnet':       (32848458, 2.0, 4, HDR),
    'stock-fika-kaffe-halls-i-blommig-kopp':     (11429925, 4.0, 4, ''),
    'stock-fika-kaffe-halls-i-porslinskoppar':   (28676844, 2.0, 5, ''),
    'stock-dukning-hand-staller-tallrik':        (7361105, 0.5, 4, ''),
    'stock-dukning-tallrikar-racks-over':        (8877780, 0.3, 4, ''),
    'stock-dukning-hand-lagger-kvist-pa-tallrik':(20714564, 0.4, 3.5, ''),
    'stock-gaster-vanner-kramas-inne':           (8058107, 0.0, 3, 'crop=ih*0.76*9/16:ih*0.76:(iw-ow)*0.23:ih*0.02,'),
    'stock-gaster-man-kramas':                   (7251365, 2.0, 4, ''),
}
for name, (pid, ss, d, pre) in CLIPS.items():
    vf = pre + "crop='min(iw,ih*9/16)':ih,scale=1080:1920:flags=lanczos,fps=30"
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', os.path.join(SRC, f'{pid}.mp4'),
                    '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', os.path.join(FOOT, name + '.mp4')], check=True)
