"""Probe (review only): mean luma of a 3x4 grid of zones per frame over a range, to spot
flicker (luma oscillating frame to frame) separate from grain. usage: FIRST LAST"""
import sys
import numpy as np
from PIL import Image
SRC = "out/preview/hello/360x640_8spp/f_%04d.png"
a, b = int(sys.argv[1]), int(sys.argv[2])
rows = []
for f in range(a, b + 1):
    g = np.asarray(Image.open(SRC % f).convert("L"), dtype=np.float32)
    H, W = g.shape
    z = [g[i*H//4:(i+1)*H//4, j*W//3:(j+1)*W//3].mean() for i in range(4) for j in range(3)]
    rows.append([f, g.mean()] + z)
R = np.array(rows)
# second difference (acceleration) of zone means: flicker shows as large |x[n+1]-2x[n]+x[n-1]|
acc = np.abs(R[2:, 1:] - 2 * R[1:-1, 1:] + R[:-2, 1:])
print("frames %d-%d  max |2nd diff| of whole-frame mean %.3f, of any zone %.3f" % (a, b, acc[:, 0].max(), acc[:, 1:].max()))
idx = np.argsort(-acc[:, 1:].max(axis=1))[:5]
for i in idx:
    print("  frame", int(R[i + 1, 0]), "zone acc %.3f" % acc[i, 1:].max(), "zone", int(np.argmax(acc[i, 1:])))
