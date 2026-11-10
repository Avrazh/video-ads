#!/usr/bin/env python3
"""Bygg en videoannons från en ad.yaml-fil.

    python3 tools/build_ad.py ads/001-tvatta-bort-pengar/v2/ad.yaml

Alla sökvägar i ad.yaml är relativa till repots rot. Se tools/README.md för formatet.
Kräver ffmpeg, Pillow och PyYAML.
"""
import os
import subprocess
import sys
import tempfile

import yaml
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = '/usr/share/fonts/opentype/inter'
FONTS = {
    'bold': os.path.join(FONT_DIR, 'Inter-Bold.otf'),
    'semibold': os.path.join(FONT_DIR, 'Inter-SemiBold.otf'),
    'medium': os.path.join(FONT_DIR, 'Inter-Medium.otf'),
}
FORMATS = {'9:16': (1080, 1920), '4:5': (1080, 1350), '1:1': (1080, 1080), '16:9': (1920, 1080)}


def path(p):
    return p if os.path.isabs(p) else os.path.join(ROOT, p)


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def font(style, size):
    return ImageFont.truetype(FONTS.get(style, style), size)


def wrap(draw, text, fnt, maxw):
    """Split on manual line breaks, then wrap any line that is still wider than maxw."""
    out = []
    for para in text.split('\n'):
        cur = ''
        for word in para.split():
            t = (cur + ' ' + word).strip()
            if cur and draw.textlength(t, font=fnt) > maxw:
                out.append(cur)
                cur = word
            else:
                cur = t
        out.append(cur)
    return out


def load_logo(spec):
    logo = spec.get('logo')
    return Image.open(path(logo)).convert('RGBA') if logo else None


def scaled(img, width):
    return img.resize((width, int(width * img.height / img.width)), Image.LANCZOS)


def text_overlay(text, out, W, H, logo, style):
    """Transparent PNG with the watermark logo and the caption box."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if logo is not None and style.get('watermark', True):
        small = scaled(logo, style.get('watermark_width', 200))
        x, y = (W - small.width) // 2, int(H * style.get('watermark_y', 0.13))
        shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        shadow.paste((0, 0, 0, 255), (x + 2, y + 3), small.getchannel('A').point(lambda v: int(v * 0.7)))
        shadow = shadow.filter(ImageFilter.GaussianBlur(6))
        im.alpha_composite(shadow)
        im.alpha_composite(shadow)
        im.alpha_composite(small, (x, y))
    if text:
        size = style.get('text_size', 78)
        fnt = font('bold', size)
        # text_width: max share of the frame width (0.68 keeps clear of TikTok/Reels buttons); text_x: centre (0–1)
        lines = wrap(d, text, fnt, int(W * style.get('text_width', 0.8)))
        cx = W * style.get('text_x', 0.5)
        lh = int(size * 1.22)
        tw = max(d.textlength(l, font=fnt) for l in lines)
        th = lh * len(lines)
        y0, pad = int(H * style.get('text_y', 0.27)), 34
        if style.get('box_opacity', 150):
            d.rounded_rectangle((cx - tw / 2 - pad, y0 - pad + 4, cx + tw / 2 + pad, y0 + th + pad - 8), 28,
                                fill=(0, 0, 0, style.get('box_opacity', 150)))
        if style.get('text_shadow'):   # soft drop shadow instead of a box (Instagram-style caption)
            sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            sd = ImageDraw.Draw(sh)
            for i, line in enumerate(lines):
                sd.text((cx + 2, y0 + i * lh + 3), line, font=fnt, fill=(0, 0, 0, 200), anchor='ma')
            sh = sh.filter(ImageFilter.GaussianBlur(5))
            im.alpha_composite(sh)
            im.alpha_composite(sh)
        for i, line in enumerate(lines):
            d.text((cx, y0 + i * lh), line, font=fnt, fill='white', anchor='ma')
    im.save(out)


def fitted(d, text, style, size, maxw, min_size=40):
    """Largest font (<= size) at which text fits within maxw."""
    while size > min_size and d.textlength(text, font=font(style, size)) > maxw:
        size -= 2
    return font(style, size)


def endcard_minimal(ec, W, H, logo, out):
    """Clean, light end card: dark logo, packshot in a rounded frame, calm typography. Rendered still (no zoom)."""
    bgc, ink, soft = (243, 239, 234), (24, 24, 26), (110, 106, 100)
    im = Image.new('RGBA', (W, H), bgc + (255,))
    d = ImageDraw.Draw(im)
    y = int(H * 0.10)
    if logo is not None:
        lg = scaled(logo, int(W * 0.42))
        dark = Image.new('RGBA', lg.size, ink + (255,))
        dark.putalpha(lg.getchannel('A'))
        im.alpha_composite(dark, ((W - lg.width) // 2, y))
        y += lg.height + int(H * 0.04)
    pack = Image.open(path(ec['packshot'])).convert('RGB')
    pw, ph = ec.get('packshot_size', (0.62, 0.40))   # frame as share of width/height; wider for landscape packshots
    fw, fh = int(W * pw), int(H * ph)
    s = max(fw / pack.width, fh / pack.height)
    p = pack.resize((int(pack.width * s) + 1, int(pack.height * s) + 1), Image.LANCZOS)
    fx, fy = ec.get('packshot_focus', (0.5, 0.5))
    left, top = int((p.width - fw) * fx), int((p.height - fh) * fy)
    p = p.crop((left, top, left + fw, top + fh))
    mask = Image.new('L', (fw, fh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, fw - 1, fh - 1), 36, fill=255)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(((W - fw) // 2 + 6, y + 14, (W + fw) // 2 + 6, y + fh + 14), 36, fill=(0, 0, 0, 60))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    im.paste(p, ((W - fw) // 2, y), mask)
    y += fh + int(H * 0.045)
    d = ImageDraw.Draw(im)
    if ec.get('tagline'):
        d.text((W / 2, y), ec['tagline'], font=fitted(d, ec['tagline'], 'bold', 64, W * ec.get('text_width', 0.86)), fill=ink, anchor='ma')
        y += 92
    if ec.get('offer'):
        d.text((W / 2, y), ec['offer'], font=fitted(d, ec['offer'], 'medium', 42, W * ec.get('text_width', 0.86)), fill=soft, anchor='ma')
        y += 90
    if ec.get('cta'):
        f = font('semibold', 46)
        bw, bh = int(d.textlength(ec['cta'], font=f)) + 110, 100
        d.rounded_rectangle(((W - bw) / 2, y, (W + bw) / 2, y + bh), 50, fill=ink)
        d.text((W / 2, y + bh / 2), ec['cta'], font=f, fill=bgc, anchor='mm')
        y += bh + 44
    if ec.get('footer'):
        d.text((W / 2, y), ec['footer'], font=font('medium', 34), fill=soft, anchor='ma')
    im.convert('RGB').save(out)


def endcard_image(ec, W, H, logo, out):
    pack = Image.open(path(ec['packshot'])).convert('RGB')
    # Background: the packshot blown up, blurred and darkened
    s = max(W / pack.width, H / pack.height)
    bg = pack.resize((int(pack.width * s) + 1, int(pack.height * s) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width + W) // 2, (bg.height + H) // 2))
    bg = Image.blend(bg.filter(ImageFilter.GaussianBlur(40)), Image.new('RGB', (W, H), (14, 14, 16)), 0.62).convert('RGBA')
    d = ImageDraw.Draw(bg)
    y = int(H * 0.12)
    if logo is not None:
        big = scaled(logo, int(W * 0.52))
        bg.alpha_composite(big, ((W - big.width) // 2, y))
        y += big.height + int(H * 0.012)
    p = scaled(pack, W)
    max_h = int(H * 0.40)
    if p.height > max_h:
        p = pack.resize((int(pack.width * max_h / pack.height), max_h), Image.LANCZOS)
    bg.paste(p, ((W - p.width) // 2, y))
    y += p.height + int(H * 0.025)
    if ec.get('tagline'):
        d.text((W / 2, y), ec['tagline'], font=fitted(d, ec['tagline'], 'bold', 74, W * 0.9), fill='white', anchor='ma')
        y += 105
    if ec.get('offer'):
        d.text((W / 2, y), ec['offer'], font=fitted(d, ec['offer'], 'semibold', 56, W * 0.9), fill=(235, 235, 235), anchor='ma')
        y += 100
    if ec.get('cta'):
        f = font('bold', 50)
        bw, bh = max(620, int(d.textlength(ec['cta'], font=f)) + 120), 110
        d.rounded_rectangle(((W - bw) / 2, y, (W + bw) / 2, y + bh), 55, fill='white')
        d.text((W / 2, y + bh / 2), ec['cta'], font=f, fill=(14, 14, 16), anchor='mm')
        y += bh + 40
    if ec.get('footer'):
        d.text((W / 2, y), ec['footer'], font=font('medium', 36), fill=(200, 200, 200), anchor='ma')
    bg.convert('RGB').save(out)


FPS = 30   # output frame rate; set per spec with `fps:` (use 25 for 25 fps sources to avoid judder)


def build_segment(seg, i, W, H, logo, style, tmp):
    ov = os.path.join(tmp, f'ov{i}.png')
    text_overlay(seg.get('text', ''), ov, W, H, logo, {**style, **seg.get('style', {})})
    out_dur = seg.get('out', seg['dur'])
    out = os.path.join(tmp, f'p{i}.mp4')
    fx, fy = seg.get('focus', (0.5, 0.5))   # which part of the frame survives cover-cropping (0–1)
    cover = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy}'
    if 'image' in seg:
        # Still image with a slow push-in
        frames = int(round(out_dur * FPS))
        # zoom at 2x size, then scale down: avoids the 1-pixel jitter zoompan has at output size
        big = f'scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H}:(iw-{2*W})*{fx}:(ih-{2*H})*{fy}'
        ffmpeg('-loop', '1', '-framerate', str(FPS), '-t', str(out_dur), '-i', path(seg['image']), '-loop', '1', '-i', ov,
               '-filter_complex',
               f"[0:v]{big},zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={2*W}x{2*H}:fps={FPS},"
               f"scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p[v0];[v0][1:v]overlay=0:0,format=yuv420p[v]",
               '-map', '[v]', '-frames:v', str(frames), '-c:v', 'libx264', '-crf', '18', out)
        return out
    fl, cur = [], '0:v'
    for j, (x, y, w, h) in enumerate(seg.get('blur', [])):
        fl.append(f'[{cur}]split[a{j}][b{j}];[b{j}]crop={w}:{h}:{x}:{y},boxblur=lr=14:lp=3:cr=7:cp=3[bb{j}];'
                  f'[a{j}][bb{j}]overlay={x}:{y}[m{j}]')
        cur = f'm{j}'
    crop = seg.get('crop')
    speed = out_dur / seg['dur']
    if seg.get('stabilize'):
        # Two-pass vidstab on the used part of the clip (handheld footage)
        trf = os.path.join(tmp, f'st{i}.trf')
        ffmpeg('-ss', str(seg['start']), '-t', str(seg['dur'] + 0.1), '-i', path(seg['source']),
               '-vf', f'vidstabdetect=shakiness=6:accuracy=15:result={trf}', '-f', 'null', '-')
        crop = f'vidstabtransform=input={trf}:smoothing=20:zoom=4' + (',' + crop if crop else '')
    # Slow motion: interpolate new frames instead of repeating them (repeated frames look jerky)
    rate = (f'minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if speed > 1.05
            else f'fps={FPS}')
    if seg.get('fit') == 'blur':
        # Whole frame visible at full width, centred (+ offset_y) on a blurred, darkened copy of itself
        dy = int(seg.get('offset_y', 0) * H)
        frame = (f'split[s1][s2];[s1]{cover},boxblur=40:2,eq=brightness=-0.12[bg];[s2]scale={W}:-2[fg];'
                 f'[bg][fg]overlay=0:(H-h)/2+{dy}')
    else:
        frame = cover
    fl.append(f'[{cur}]{crop + "," if crop else ""}{frame},setsar=1,setpts=PTS*{speed:.4f},{rate},'
              f'trim=duration={out_dur},format=yuv420p[v0];[v0][1:v]overlay=0:0,format=yuv420p[v]')
    ffmpeg('-ss', str(seg['start']), '-t', str(seg['dur'] + 0.1), '-i', path(seg['source']), '-loop', '1', '-i', ov,
           '-filter_complex', ';'.join(fl), '-map', '[v]', '-an', '-t', str(out_dur),
           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', out)
    return out


def assemble_voiceover(parts, out):
    """Concatenate voiceover pieces: {file, start?, end?} or {silence: seconds}."""
    inputs, chains, labels = [], [], []
    for k, part in enumerate(parts):
        if 'silence' in part:
            inputs += ['-f', 'lavfi', '-t', str(part['silence']), '-i', 'anullsrc=r=48000:cl=mono']
            chains.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=mono[p{k}]')
        else:
            inputs += ['-i', path(part['file'])]
            start = part.get('start', 0)
            trim = f'atrim=start={start}' + (f':end={part["end"]}' if 'end' in part else '')
            fade = f',afade=t=out:st={part["end"] - start - 0.015}:d=0.015' if 'end' in part else ''
            chains.append(f'[{k}:a]{trim},asetpts=PTS-STARTPTS,aresample=48000,'
                          f'aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.015{fade}'
                          f'{",atempo=" + str(part["tempo"]) if "tempo" in part else ""}[p{k}]')
        labels.append(f'[p{k}]')
    chains.append(f'{"".join(labels)}concat=n={len(parts)}:v=0:a=1[out]')
    ffmpeg(*inputs, '-filter_complex', ';'.join(chains), '-map', '[out]', out)


def build(spec_file):
    global FPS
    spec = yaml.safe_load(open(spec_file))
    FPS = spec.get('fps', 30)
    W, H = FORMATS[spec.get('format', '9:16')]
    style = spec.get('style', {})
    logo = load_logo(spec)
    out_file = path(spec['output'])
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        parts = [build_segment(seg, i, W, H, logo, style, tmp) for i, seg in enumerate(spec['segments'])]
        total = sum(s.get('out', s['dur']) for s in spec['segments'])
        ec = spec.get('endcard')
        if ec:
            img = os.path.join(tmp, 'end.png')
            minimal = ec.get('style') == 'minimal'
            (endcard_minimal if minimal else endcard_image)(ec, W, H, logo, img)
            dur = ec.get('duration', 4)
            out = os.path.join(tmp, 'pend.mp4')
            # minimal: perfectly still with a short fade-in (zoompan rounds to whole pixels and looks shaky)
            vf = (f"scale={W}:{H},fps={FPS},fade=t=in:st=0:d=0.35:color=0xF3EFEA,format=yuv420p" if minimal else
                  f"zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},format=yuv420p")
            ffmpeg('-loop', '1', '-framerate', str(FPS), '-t', str(dur), '-i', img, '-vf', vf, '-c:v', 'libx264', '-crf', '18', out)
            parts.append(out)
            total += dur
        lst = os.path.join(tmp, 'list.txt')
        with open(lst, 'w') as f:
            f.writelines(f"file '{p}'\n" for p in parts)

        audio = spec.get('audio', {})
        lufs = audio.get('loudness', -16)
        inputs, chains, mix, n = ['-f', 'concat', '-safe', '0', '-i', lst], [], [], 1
        vo_file = audio.get('voiceover')
        if audio.get('voiceover_parts'):
            vo_file = os.path.join(tmp, 'vo.wav')
            assemble_voiceover(audio['voiceover_parts'], vo_file)
        if vo_file:
            inputs += ['-i', path(vo_file)]
            end = audio.get('voiceover_end')
            trim = f'atrim=end={end},afade=t=out:st={end - 0.3}:d=0.3,' if end else ''
            chains.append(f'[{n}:a]{trim}adelay={int(audio.get("voiceover_delay", 0) * 1000)}:all=1,aresample=48000,'
                          f'aformat=channel_layouts=stereo[vo]')
            mix.append('[vo]')
            n += 1
        if audio.get('music'):
            inputs += ['-stream_loop', '-1', '-i', path(audio['music'])]
            chains.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={audio.get("music_volume", -18)}dB,'
                          f'afade=t=out:st={max(0, total - 1.5)}:d=1.5[mu]')
            mix.append('[mu]')
            n += 1
        for k, fx in enumerate(audio.get('sfx', [])):
            inputs += ['-i', path(fx['file'])]
            chains.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={fx.get("volume", 0)}dB,'
                          f'adelay={int(fx["at"] * 1000)}:all=1[fx{k}]')
            mix.append(f'[fx{k}]')
            n += 1
        if mix:
            chains.append(f'{"".join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,'
                          f'loudnorm=I={lufs}:TP=-1.5:LRA=11,apad[a]')
        else:
            inputs += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
            chains.append(f'[{n}:a]anull[a]')
        ffmpeg(*inputs, '-filter_complex', ';'.join(chains), '-map', '0:v', '-map', '[a]', '-t', f'{total:.3f}',
               '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p',
               '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out_file)
    print(f'{os.path.relpath(out_file, ROOT)}  ({total:.1f} s)')


if __name__ == '__main__':
    for f in sys.argv[1:] or sys.exit(__doc__):
        build(f)
