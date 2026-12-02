"""Probe (review only): track a small patch by block matching from frame to frame (pixels at 360x640).
usage: FIRST LAST x y [half=10] [search=14]   (x, y: the patch centre on FIRST)."""
import sys
import numpy as np
from PIL import Image
SRC = "out/preview/hello/360x640_8spp/f_%04d.png"
def g(f):
    return np.asarray(Image.open(SRC % f).convert("L"), dtype=np.float32)
a, b, x, y = [int(v) for v in sys.argv[1:5]]
h = int(sys.argv[5]) if len(sys.argv) > 5 else 10
S = int(sys.argv[6]) if len(sys.argv) > 6 else 14
prev = g(a)
tot = 0.0
for f in range(a + 1, b + 1):
    cur = g(f)
    P = prev[y - h:y + h, x - h:x + h]
    best = None
    for dy in range(-S, S + 1):
        for dx in range(-S, S + 1):
            yy, xx = y + dy, x + dx
            if yy - h < 0 or xx - h < 0 or yy + h > cur.shape[0] or xx + h > cur.shape[1]:
                continue
            e = np.abs(cur[yy - h:yy + h, xx - h:xx + h] - P).mean()
            if best is None or e < best[0]:
                best = (e, dx, dy)
    e, dx, dy = best
    x, y = x + dx, y + dy
    tot += (dx * dx + dy * dy) ** 0.5
    print(f, "dx %d dy %d -> %d,%d err %.1f" % (dx, dy, x, y, e))
    prev = cur
print("path length px", round(tot, 1))
