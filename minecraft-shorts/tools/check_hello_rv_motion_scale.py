"""Probe (review only): estimate frame-to-frame zoom (scale) and shift between
consecutive Hello preview frames by brute-force search on a downsampled grey
image (centre crop), to measure push speed. usage: FIRST LAST"""
import sys
import numpy as np
from PIL import Image

SRC = "out/preview/hello/360x640_8spp/f_%04d.png"


def grey(f):
    return Image.open(SRC % f).convert("L")


def est(a, b):
    A = np.asarray(a.resize((180, 320), Image.BILINEAR), dtype=np.float32)
    best = None
    W, H = 180, 320
    for s in np.arange(0.990, 1.0201, 0.001):
        bw, bh = int(round(W * s)), int(round(H * s))
        B = np.asarray(b.resize((bw, bh), Image.BILINEAR), dtype=np.float32)
        # centre crops of B compared to A centre region, with shifts
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                cx, cy = (bw - W) // 2 + dx, (bh - H) // 2 + dy
                y0, x0 = 40, 30
                a_c = A[y0:H - y0, x0:W - x0]
                ys, xs = cy + y0, cx + x0
                if ys < 0 or xs < 0 or ys + a_c.shape[0] > bh or xs + a_c.shape[1] > bw:
                    continue
                b_c = B[ys:ys + a_c.shape[0], xs:xs + a_c.shape[1]]
                e = np.abs(a_c - b_c).mean()
                if best is None or e < best[0]:
                    best = (e, s, dx, dy)
    return best


a, b = int(sys.argv[1]), int(sys.argv[2])
step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
prev = grey(a)
for f in range(a + step, b + 1, step):
    cur = grey(f)
    e, s, dx, dy = est(prev, cur)
    print(f, "scale %.3f dx %d dy %d err %.2f" % (s, dx, dy, e))
    prev = cur
