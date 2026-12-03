"""Motion review, round 2: frame differences, contact sheets and cut rows on the NEW preview.

usage:
  python tools/check_lavachicken_review_motion_r2.py diff [a b]
  python tools/check_lavachicken_review_motion_r2.py sheet NAME SPEC [--scale S] [--cols N] [--crop x0,y0,x1,y1] [--mp4]
  python tools/check_lavachicken_review_motion_r2.py cuts
SPEC: comma list of frames or ranges a-b (step a-b:s).  --mp4 reads frames extracted from the music mp4
(out/test/check_lavachicken_review_motion_r2/mp4/m_####.png, 1080x1920, captions burnt in).
Everything is written under out/test/check_lavachicken_review_motion_r2/.
"""
import sys, os, json, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = 'out/preview/lavachicken/360x640_8spp'
OUT = 'out/test/check_lavachicken_review_motion_r2'
MP4 = OUT + '/mp4'
CUTS = [1, 44, 80, 133, 195, 267, 304, 345, 378, 418, 501, 589, 645, 710, 781, 871, 948, 980, 1059, 1097, 1141, 1177, 1224, 1312]


def path(f, mp4=False):
    return f'{MP4}/m_{f:04d}.png' if mp4 else f'{SRC}/f_{f:04d}.png'


def load(f, size=(180, 320)):
    im = Image.open(path(f)).convert('L').filter(ImageFilter.GaussianBlur(2)).resize(size, Image.BILINEAR)
    return np.asarray(im, np.float32)


def phase(a, b):
    a = a - a.mean(); b = b - b.mean()
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2(a * win); B = np.fft.fft2(b * win)
    R = A * np.conj(B); R /= np.abs(R) + 1e-6
    r = np.fft.ifft2(R).real
    iy, ix = np.unravel_index(np.argmax(r), r.shape)
    peak = r[iy, ix]
    if iy > a.shape[0] // 2: iy -= a.shape[0]
    if ix > a.shape[1] // 2: ix -= a.shape[1]
    return int(ix) * 2, int(iy) * 2, float(peak)


def diff(a, b):
    rows = []
    prev = load(a)
    for f in range(a + 1, b + 1):
        cur = load(f)
        d = float(np.abs(cur - prev).mean())
        dx, dy, pk = phase(prev, cur)
        rows.append(dict(f=f, d=round(d, 2), dx=dx, dy=dy, pk=round(pk, 3), cut=f in CUTS))
        prev = cur
    json.dump(rows, open(f'{OUT}/diff_{a}_{b}.json', 'w'))
    for i in range(len(CUTS) - 1):
        s, e = CUTS[i], CUTS[i + 1] - 1
        rr = [r for r in rows if s < r['f'] <= e]
        if not rr: continue
        ds = np.array([r['d'] for r in rr])
        med = float(np.median(ds))
        spikes = [r for r in rr if r['d'] > max(3 * med, med + 2.0)]
        mx = max(rr, key=lambda r: abs(r['dx']) + abs(r['dy']))
        print(f'{s:5d}-{e:5d} med {med:5.2f} max {ds.max():5.2f} at {rr[int(ds.argmax())]["f"]}  maxshift {mx["dx"]},{mx["dy"]} at {mx["f"]}',
              ' spikes:', [(r['f'], r['d'], r['dx'], r['dy']) for r in spikes][:12])
    print('cuts:', [(r['f'], r['d']) for r in rows if r['cut']])


def frames(spec):
    out = []
    for part in spec.split(','):
        step = 1
        if ':' in part:
            part, s = part.split(':'); step = int(s)
        if '-' in part:
            a, b = part.split('-'); out += list(range(int(a), int(b) + 1, step))
        else:
            out.append(int(part))
    return out


def sheet(name, spec, scale, cols, crop, mp4):
    fs = frames(spec)
    tiles = []
    for f in fs:
        im = Image.open(path(f, mp4)).convert('RGB')
        if crop:
            x0, y0, x1, y1 = [int(v) for v in crop.split(',')]
            im = im.crop((x0, y0, x1, y1))
        w, h = im.size
        im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 34, 11), fill=(0, 0, 0))
        d.text((2, 0), str(f), fill=(255, 255, 0))
        tiles.append(im)
    tw, th = tiles[0].size
    cols = min(cols, len(tiles)); rows = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (cols * (tw + 2), rows * (th + 2)), (40, 40, 40))
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % cols) * (tw + 2), (i // cols) * (th + 2)))
    p = f'{OUT}/{name}.png'
    sh.save(p)
    print(p, sh.size)


def cuts():
    W, H = 120, 213
    cs = CUTS[1:-1]
    for name, part in (('cuts_a', cs[:11]), ('cuts_b', cs[11:])):
        im = Image.new('RGB', (6 * (W + 2) + 8, len(part) * (H + 2)), (40, 40, 40))
        for r, c in enumerate(part):
            for i, f in enumerate(range(c - 3, c + 3)):
                t = Image.open(path(f)).convert('RGB').resize((W, H), Image.LANCZOS)
                d = ImageDraw.Draw(t); d.rectangle((0, 0, 30, 10), fill=(0, 0, 0)); d.text((1, 0), str(f), fill=(255, 255, 0))
                x = i * (W + 2) + (8 if i >= 3 else 0)
                im.paste(t, (x, r * (H + 2)))
        im.save(f'{OUT}/{name}.png'); print(name, im.size)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    cmd = sys.argv[1]
    if cmd == 'diff':
        a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, 1311)
        diff(a, b)
    elif cmd == 'sheet':
        ap = argparse.ArgumentParser()
        ap.add_argument('name'); ap.add_argument('spec')
        ap.add_argument('--scale', type=float, default=0.5)
        ap.add_argument('--cols', type=int, default=8)
        ap.add_argument('--crop', default=None)
        ap.add_argument('--mp4', action='store_true')
        a = ap.parse_args(sys.argv[2:])
        sheet(a.name, a.spec, a.scale, a.cols, a.crop, a.mp4)
    elif cmd == 'cuts':
        cuts()
