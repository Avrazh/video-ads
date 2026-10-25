import cv2, numpy as np, subprocess, sys
src, dst, T = sys.argv[1], sys.argv[2], float(sys.argv[3])
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 30
W, H = int(cap.get(3)), int(cap.get(4))
# (x, y, w, h, t0, t1)
boxes = [(180,318,730,175,0,99), (730,430,300,175,0,99), (100,1240,290,190,0,99),
         (290,880,490,140,10.8,22.6), (230,1200,630,150,24.5,99)]
# whole-box fills: emojis and Instagram icons (x0, y0, x1, y1, t0, t1)
solid = [(635,390,725,478,0,99), (915,438,1018,532,0,99), (105,1250,198,1340,0,99), (715,1220,815,1315,24.5,99)]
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
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    mask = np.zeros((H,W), np.uint8)
    for (x,y,w,h,t0,t1) in boxes:
        if not (t0 <= t <= t1): continue
        rg = g[y:y+h, x:x+w]
        th = cv2.morphologyEx(rg, cv2.MORPH_TOPHAT, k)
        m = ((th > 25) & (rg > 150)).astype(np.uint8)
        sat = hsv[y:y+h, x:x+w, 1]; val = hsv[y:y+h, x:x+w, 2]
        mask[y:y+h, x:x+w] |= m * 255
    for (x0,y0,x1,y1,t0,t1) in solid:
        if t0 <= t <= t1: mask[y0:y1, x0:x1] = 255
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    out = cv2.inpaint(f, mask, 6, cv2.INPAINT_TELEA) if mask.any() else f
    ff.stdin.write(out.tobytes()); n += 1
ff.stdin.close(); ff.wait(); print('frames', n)
