"""Reviewer probe (viewer lens, round 2): frame-to-frame motion of the music preview.

Phase correlation between consecutive 360x640 frames extracted to
out/test/check_lavachicken_review_viewer_r2/f/v_####.png (the caption band
rows 60-74 % are left out), skipping cuts. Writes motion.json and prints a
per-shot summary. Output only under out/test/check_lavachicken_review_viewer_r2/.

usage: python3 -m tools.check_lavachicken_review_viewer_r2motion [A B]
"""
import json
import sys

import numpy as np
from PIL import Image

ROOT = 'out/test/check_lavachicken_review_viewer_r2'
R = ROOT + '/f/v_%04d.png'
CUTS = [1, 44, 80, 133, 195, 267, 304, 345, 378, 418, 501, 589, 645, 710, 781,
        871, 948, 980, 1059, 1097, 1141, 1177, 1224]


def load(f):
    return np.asarray(Image.open(R % f).convert('L'), dtype=np.float32)


def shift(a, b):
    A = np.fft.fft2(a - a.mean())
    B = np.fft.fft2(b - b.mean())
    X = A * np.conj(B)
    X /= np.abs(X) + 1e-9
    r = np.real(np.fft.ifft2(X))
    y, x = np.unravel_index(np.argmax(r), r.shape)
    if y > a.shape[0] // 2:
        y -= a.shape[0]
    if x > a.shape[1] // 2:
        x -= a.shape[1]
    return int(x), int(y)


def main():
    A, B = 2, 1305
    if len(sys.argv) > 2:
        A, B = int(sys.argv[1]), int(sys.argv[2])
    res = []
    prev = load(A - 1)
    for f in range(A, B + 1):
        cur = load(f)
        if f in CUTS:
            prev = cur
            continue
        H = cur.shape[0]
        m = np.ones(H, bool)
        m[int(H * 0.60):int(H * 0.74)] = False
        dx, dy = shift(cur[m], prev[m])
        md = float(np.median(np.abs(cur - prev)))
        res.append((f, dx, dy, md))
        prev = cur
    json.dump(res, open(ROOT + '/motion.json', 'w'))
    for i, c in enumerate(CUTS):
        e = CUTS[i + 1] - 1 if i + 1 < len(CUTS) else 1305
        rr = [r for r in res if c <= r[0] <= e]
        if not rr:
            continue
        mx = max(rr, key=lambda r: abs(r[1]) + abs(r[2]))
        big = sum(1 for r in rr if abs(r[1]) + abs(r[2]) >= 10)
        print('%4d-%4d peak f%d (%d,%d)  frames>=10px %2d  median diff max %.1f mean %.1f' % (
            c, e, mx[0], mx[1], mx[2], big, max(r[3] for r in rr),
            sum(r[3] for r in rr) / len(rr)))


if __name__ == '__main__':
    main()
