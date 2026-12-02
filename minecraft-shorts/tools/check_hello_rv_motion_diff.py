"""Probe (review only): per-frame grey-level change of the Hello preview.

Reads out/preview/hello/360x640_8spp/f_####.png (1..1220) and the mp4 frames
out/test/check_hello_rv_motion/mp4/m_####.jpg, prints per frame:
mean |f(n) - f(n-1)| on the whole frame and on a 3x3 grid of zones, the mean
luma, and the mp4-vs-png luma (to check numbering). Output: a CSV in
out/test/check_hello_rv_motion/diff.csv.
"""
import sys
import numpy as np
from PIL import Image

SRC = "out/preview/hello/360x640_8spp/f_%04d.png"
MP4 = "out/test/check_hello_rv_motion/mp4/m_%04d.jpg"
OUT = "out/test/check_hello_rv_motion/diff.csv"


def load(p):
    return np.asarray(Image.open(p).convert("L"), dtype=np.float32)


def main():
    a, b = int(sys.argv[1]) if len(sys.argv) > 1 else 1, int(sys.argv[2]) if len(sys.argv) > 2 else 1220
    prev = None
    rows = []
    for f in range(a, b + 1):
        g = load(SRC % f)
        h, w = g.shape
        lum = g.mean()
        try:
            m = load(MP4 % f)
            mlum = m.mean()
        except Exception:
            mlum = -1
        if prev is None:
            d = 0.0
            zones = [0.0] * 9
        else:
            dd = np.abs(g - prev)
            d = dd.mean()
            zones = [dd[i * h // 3:(i + 1) * h // 3, j * w // 3:(j + 1) * w // 3].mean() for i in range(3) for j in range(3)]
        rows.append((f, d, lum, mlum, *zones))
        prev = g
    with open(OUT, "w") as fh:
        fh.write("frame,diff,luma,mp4luma," + ",".join("z%d" % i for i in range(9)) + "\n")
        for r in rows:
            fh.write(",".join("%d" % r[0] if i == 0 else "%.3f" % v for i, v in enumerate(r)) + "\n")
    print("wrote", OUT, len(rows))


if __name__ == "__main__":
    main()
