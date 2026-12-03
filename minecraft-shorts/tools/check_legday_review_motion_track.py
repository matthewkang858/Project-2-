"""Review probe (motion lens): track a colour blob (default: Kai's blond hair) through preview frames, read-only.

Usage: $BPY -m tools.check_legday_review_motion_track --frames 474-505 [--rgb 225,190,110 --tol 45] [--box x0,y0,x1,y1]
Prints per frame: blob pixel count, centroid x, y and top y (in % of the 360x640 frame), and the frame-to-frame
change of the centroid y (px at 360x640).
"""
import argparse
import os
import numpy as np
from PIL import Image

SRC = "out/preview/legday/360x640_8spp"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", required=True)
    ap.add_argument("--rgb", default="225,190,110")
    ap.add_argument("--tol", type=float, default=45)
    ap.add_argument("--box", default=None)
    ap.add_argument("--src", default=SRC)
    a = ap.parse_args()
    f0, f1 = [int(v) for v in a.frames.split("-")]
    ref = np.array([float(v) for v in a.rgb.split(",")])
    prev = None
    for f in range(f0, f1 + 1):
        im = np.asarray(Image.open(os.path.join(a.src, "f_%04d.png" % f)).convert("RGB"), dtype=np.float32)
        H, W = im.shape[:2]
        x0, y0, x1, y1 = (0, 0, W, H)
        if a.box:
            x0, y0, x1, y1 = [int(v) for v in a.box.split(",")]
        sub = im[y0:y1, x0:x1]
        m = np.sqrt(((sub - ref) ** 2).sum(-1)) < a.tol
        n = int(m.sum())
        if n < 5:
            print("%4d  n=%d" % (f, n))
            prev = None
            continue
        ys, xs = np.nonzero(m)
        cy, cx = ys.mean() + y0, xs.mean() + x0
        top = np.percentile(ys, 2) + y0
        d = "" if prev is None else "%+6.1f" % (cy - prev)
        print("%4d  n=%5d  cx %5.1f%%  cy %5.1f%%  top %5.1f%%  dcy %s" % (f, n, 100 * cx / W, 100 * cy / H, 100 * top / H, d))
        prev = cy


if __name__ == "__main__":
    main()
