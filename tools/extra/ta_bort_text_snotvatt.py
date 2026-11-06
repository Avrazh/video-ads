# Tar bort Instagram-text (bildtext, @-namn, låtnamn, ikon) ur snötvätt-klippet och kapar före Instagram-slutbilden.
# python3 tools/extra/ta_bort_text_snotvatt.py in.mp4 ut.mp4 9.2
import cv2, numpy as np, subprocess, sys
src, dst, T = sys.argv[1], sys.argv[2], float(sys.argv[3])
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 30
W, H = int(cap.get(3)), int(cap.get(4))
# vit text: (x, y, w, h, t0, t1)
boxes = [(280,495,480,135,0,3.8), (670,525,410,120,0,99)]
# hela rutan fylls: Instagram-ikonen och emojis (x0, y0, x1, y1, t0, t1)
solid = [(915,445,1015,535,0,99), (625,555,755,625,0,3.8)]
ff = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
                       '-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',dst], stdin=subprocess.PIPE)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))
n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    t = n / fps
    if t > T: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    mask = np.zeros((H,W), np.uint8)
    for (x,y,w,h,t0,t1) in boxes:
        if not (t0 <= t <= t1): continue
        rg = g[y:y+h, x:x+w]
        th = cv2.morphologyEx(rg, cv2.MORPH_TOPHAT, k)
        mask[y:y+h, x:x+w] |= ((th > 20) & (rg > 140)).astype(np.uint8) * 255
    for (x0,y0,x1,y1,t0,t1) in solid:
        if t0 <= t <= t1: mask[y0:y1, x0:x1] = 255
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    out = cv2.inpaint(f, mask, 6, cv2.INPAINT_TELEA) if mask.any() else f
    ff.stdin.write(out.tobytes()); n += 1
ff.stdin.close(); ff.wait(); print('frames', n)
