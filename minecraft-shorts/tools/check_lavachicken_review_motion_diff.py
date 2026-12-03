"""Motion review probe: per-frame difference and global shift between consecutive preview frames.

usage: python tools/check_lavachicken_review_motion_diff.py [a b]
Prints, per frame f (vs f-1): mean abs diff (0-255, on a blurred 90x160 grey), the phase-correlation
shift (dx, dy in 360x640 pixels) and its peak strength, and flags spikes against the shot's median.
Writes out/test/check_lavachicken_review_motion/diff.json
"""
import sys, json, os
import numpy as np
from PIL import Image, ImageFilter

SRC = 'out/preview/lavachicken/360x640_8spp'
OUT = 'out/test/check_lavachicken_review_motion'
CUTS = [1, 44, 80, 133, 195, 267, 304, 345, 378, 418, 501, 589, 645, 710, 781, 871, 948, 980, 1059, 1097, 1141, 1177, 1224, 1312]


def load(f, size=(180, 320)):
    im = Image.open(f'{SRC}/f_{f:04d}.png').convert('L').filter(ImageFilter.GaussianBlur(2)).resize(size, Image.BILINEAR)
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


def main():
    a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, 1311)
    rows = []
    prev = load(a)
    for f in range(a + 1, b + 1):
        cur = load(f)
        d = float(np.abs(cur - prev).mean())
        dx, dy, pk = phase(prev, cur)
        rows.append(dict(f=f, d=round(d, 2), dx=dx, dy=dy, pk=round(pk, 3), cut=f in CUTS))
        prev = cur
    os.makedirs(OUT, exist_ok=True)
    json.dump(rows, open(f'{OUT}/diff_{a}_{b}.json', 'w'))
    # per shot report
    for i in range(len(CUTS) - 1):
        s, e = CUTS[i], CUTS[i + 1] - 1
        rr = [r for r in rows if s < r['f'] <= e]
        if not rr: continue
        ds = np.array([r['d'] for r in rr])
        med = float(np.median(ds))
        spikes = [r for r in rr if r['d'] > max(3 * med, med + 2.0)]
        print(f'{s:5d}-{e:5d} med {med:5.2f} max {ds.max():5.2f} at {rr[int(ds.argmax())]["f"]}',
              ' spikes:', [(r['f'], r['d'], r['dx'], r['dy']) for r in spikes][:12])
    print('cuts:', [(r['f'], r['d']) for r in rows if r['cut']])


if __name__ == '__main__':
    main()
