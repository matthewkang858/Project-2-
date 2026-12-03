"""Review probe (Minecraft truth, round 2): which frames changed between the round-1 preview (full-size frames the
round-1 truth review extracted to out/test/check_lavachicken_review_truth/mp4) and the new one (360x640 jpgs in
out/test/check_lavachicken_review_truth_r2/mp4s). Prints changed ranges (mean abs diff at 90x160 > threshold),
and the dark-pixel count of the lower-left corner of both versions for a frame range.
python3 tools/check_lavachicken_review_truth_r2diff.py [threshold] [--dark f0 f1]
Writes nothing.
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out/test/check_lavachicken_review_truth/mp4/f_%04d.png")
NEW = os.path.join(ROOT, "out/test/check_lavachicken_review_truth_r2/mp4s/m_%04d.jpg")


def small(p, size=(90, 160)):
    return np.asarray(Image.open(p).convert("RGB").resize(size, Image.BILINEAR)).astype(float)


def main():
    a = sys.argv[1:]
    if a and a[0] == "--dark":
        f0, f1 = int(a[1]), int(a[2])
        for f in range(f0, f1 + 1):
            out = []
            for p in (OLD % f, NEW % f):
                im = small(p, (360, 640)).mean(axis=2)
                out.append(int((im[540:, :120] < 25).sum()))
            print(f, "old", out[0], "new", out[1])
        return
    thr = float(a[0]) if a else 3.0
    changed = []
    for f in range(1, 1312):
        d = np.abs(small(OLD % f) - small(NEW % f)).mean()
        if d > thr:
            changed.append((f, d))
    runs, cur = [], None
    for f, d in changed:
        if cur and f == cur[1] + 1:
            cur[1] = f
            cur[2] = max(cur[2], d)
        else:
            cur = [f, f, d]
            runs.append(cur)
    for r in runs:
        print("%4d-%4d  max diff %.1f" % (r[0], r[1], r[2]))


if __name__ == "__main__":
    main()
