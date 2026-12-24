#!/usr/bin/env python3
"""037 v4: skärper upp AI-segmenten med Real-ESRGAN (realesr-animevideov3, x2) -> skarp/*.mp4.
Varje bildruta: ned till 405x720 (källans ursprungliga upplösning), x2, lanczos till 1080x1920 och blandad 50 %
med originalet. Ansiktet (MediaPipe) är helt original, med mjuk kant.
Kör: python3 skarp.py <arbetsmapp> <blaze_face_short_range.tflite>   (ca 15 s per bildruta på CPU)
"""
import os, sys, subprocess, glob
import numpy as np, cv2, mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'assets/video/footage'))
W, MODEL = sys.argv[1], sys.argv[2]
ESR = '/opt/tools/realesrgan/realesrgan-ncnn-vulkan'
MIX = 0.5
# namn: (källfil, första bildruta, sista bildruta + 1) i 24 fps
SEG = {
    'sov-a': ('ai-sov-morgon-tar-pa-trojan.mp4', 7, 35),     # 0,29-1,46 s
    'sov-b': ('ai-sov-morgon-tar-pa-trojan.mp4', 72, 143),   # 3,00-5,96 s
    'sov-c': ('ai-sov-morgon-tar-pa-trojan.mp4', 217, 240),  # 9,04-10,00 s
    'erm':   ('ai-sov-kvinna-luktar-pa-ermen.mp4', 9, 93),   # 0,38-3,88 s
}
def ff(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
det = V.FaceDetector.create_from_options(V.FaceDetectorOptions(
    base_options=P.BaseOptions(model_asset_path=MODEL), min_detection_confidence=0.3))
for name, (src, n0, n1) in SEG.items():
    o, s, x, m = (os.path.join(W, name, d) for d in ('orig', 'small', 'x2', 'mix'))
    for d in (o, s, x, m): os.makedirs(d, exist_ok=True)
    ff('-i', os.path.join(FOOT, src), '-vf', f'trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS', '-fps_mode', 'passthrough', f'{o}/%04d.png')
    ff('-i', f'{o}/%04d.png', '-vf', 'scale=405:720:flags=area', f'{s}/%04d.png')
    if len(glob.glob(f'{x}/*.png')) < len(glob.glob(f'{s}/*.png')):
        subprocess.run([ESR, '-i', s, '-o', x, '-n', 'realesr-animevideov3', '-s', '2', '-f', 'png'], check=True, capture_output=True)
    files = sorted(glob.glob(f'{o}/*.png'))
    boxes = []
    for f in files:
        r = det.detect(mp.Image.create_from_file(f)).detections
        b = max(r, key=lambda d: d.bounding_box.width).bounding_box if r else None
        boxes.append(None if b is None else np.array([b.origin_x + b.width / 2, b.origin_y + b.height / 2, b.width, b.height], float))
    known = [i for i, b in enumerate(boxes) if b is not None]
    print(name, len(files), 'bildrutor, ansikte i', len(known), flush=True)
    for i, f in enumerate(files):
        orig = cv2.imread(f).astype(np.float32)
        up = cv2.resize(cv2.imread(f'{x}/{os.path.basename(f)}'), (1080, 1920), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
        w = np.full((1920, 1080), MIX, np.float32)
        if known:
            cx, cy, bw, bh = boxes[min(known, key=lambda k: abs(k - i))]
            mask = np.zeros((1920, 1080), np.float32)
            # rutan går från ögonbryn till haka: ta med pannan
            cv2.ellipse(mask, (int(cx), int(cy - 0.12 * bh)), (int(0.68 * bw), int(0.85 * bh)), 0, 0, 360, 1.0, -1)
            mask = cv2.GaussianBlur(mask, (0, 0), 0.08 * bw)
            w *= 1 - mask
        cv2.imwrite(f'{m}/{os.path.basename(f)}', np.clip(orig + (up - orig) * w[..., None], 0, 255).astype(np.uint8))
    ff('-framerate', '24', '-i', f'{m}/%04d.png', '-vf', 'scale=out_color_matrix=bt601:out_range=tv,format=yuv420p',
       '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-colorspace', 'smpte170m', '-color_primaries', 'bt709',
       '-color_trc', 'iec61966-2-1', os.path.join(HERE, 'skarp', name + '.mp4'))
det.close()
