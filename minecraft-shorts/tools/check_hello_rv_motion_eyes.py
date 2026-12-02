"""Probe (review only): track the white eyes in the Hello preview frames.

usage: python3 tools/check_hello_rv_motion_eyes.py FIRST LAST [x0 y0 x1 y1 fractions]
Prints per frame the centroid (px, in 360x640) and size of near-white pixels
(R,G,B all > 225) inside the box, plus the frame-to-frame centroid step.
"""
import sys
import numpy as np
from PIL import Image

SRC = "out/preview/hello/360x640_8spp/f_%04d.png"


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    box = [float(v) for v in sys.argv[3:7]] if len(sys.argv) > 6 else [0, 0, 1, 1]
    prev = None
    for f in range(a, b + 1):
        im = np.asarray(Image.open(SRC % f).convert("RGB"), dtype=np.int16)
        H, W, _ = im.shape
        x0, y0, x1, y1 = int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)
        c = im[y0:y1, x0:x1]
        m = (c[..., 0] > 225) & (c[..., 1] > 225) & (c[..., 2] > 225)
        n = int(m.sum())
        if n:
            ys, xs = np.nonzero(m)
            cx, cy = xs.mean() + x0, ys.mean() + y0
            w = xs.max() - xs.min() + 1
            step = "" if prev is None else "step %.2f,%.2f" % (cx - prev[0], cy - prev[1])
            print(f, "n", n, "c %.1f,%.1f" % (cx, cy), "span_x", w, step)
            prev = (cx, cy)
        else:
            print(f, "n 0")
            prev = None


if __name__ == "__main__":
    main()
