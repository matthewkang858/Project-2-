"""Reviewer's probe (viewer's eye): luminance statistics of preview source frames (out/preview/twentyminutes/
360x640_8spp/f_####.png) per region: mean / p5 / p95 luma (0-255, Rec.709), share of pixels at >= 250 (clipped) and
<= 12 (crushed), and the mean RGB of the region, for the frames given.

    python3 tools/check_twentyminutes_review_viewer_luma.py F1 F2 ... [--box x0,y0,x1,y1]  (box in % of the frame)
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(ROOT, "out", "preview", "twentyminutes", "360x640_8spp", "f_%04d.png")


def main():
    args = sys.argv[1:]
    box = (0, 0, 100, 100)
    if "--box" in args:
        i = args.index("--box")
        box = tuple(float(v) for v in args[i + 1].split(","))
        del args[i:i + 2]
    src = SRC
    if "--src" in args:
        i = args.index("--src"); src = args[i + 1]; del args[i:i + 2]
    for a in args:
        f = int(a)
        im = np.asarray(Image.open(src % f).convert("RGB")).astype(float)
        h, w, _ = im.shape
        x0, y0, x1, y1 = int(box[0] * w / 100), int(box[1] * h / 100), int(box[2] * w / 100), int(box[3] * h / 100)
        r = im[y0:y1, x0:x1]
        y = 0.2126 * r[..., 0] + 0.7152 * r[..., 1] + 0.0722 * r[..., 2]
        mx = r.max(axis=2); mn = r.min(axis=2)
        sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
        print("%5d  luma mean %5.1f  p5 %5.1f  p50 %5.1f  p95 %5.1f  clip %5.2f%%  crush %5.2f%%  sat %.2f  rgb %s" % (
            f, y.mean(), np.percentile(y, 5), np.percentile(y, 50), np.percentile(y, 95), 100 * (y >= 250).mean(),
            100 * (y <= 12).mean(), sat.mean(), tuple(int(v) for v in r.reshape(-1, 3).mean(axis=0))))


if __name__ == "__main__":
    main()
