"""Reviewer probe: track the blonde hair (Kai/Zuri) centroid per frame in the climb inserts to see the bob at speed.
Usage: python3 tools/check_legday_review_viewer_bob.py A B  (frame range). Reads out/test/check_legday_review_viewer_r2/f."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
a, b = int(sys.argv[1]), int(sys.argv[2])
prev = None
for n in range(a, b + 1):
    im = np.asarray(Image.open(ROOT / f"out/test/check_legday_review_viewer_r2/f/v_{n:04d}.png").convert("RGB")).astype(int)
    r, g, bl = im[..., 0], im[..., 1], im[..., 2]
    m = (r > 150) & (g > 120) & (bl < 110) & (r - bl > 70) & (np.arange(im.shape[0])[:, None] < 0.6 * im.shape[0])
    ys, xs = np.nonzero(m)
    if len(ys) < 20:
        print(n, "none"); continue
    cy, cx = ys.mean() / im.shape[0] * 100, xs.mean() / im.shape[1] * 100
    top = np.percentile(ys, 2) / im.shape[0] * 100
    d = "" if prev is None else "dy %+5.1f" % (cy - prev)
    prev = cy
    print(n, "hair y %.1f%% top %.1f%% x %.1f%% %s" % (cy, top, cx, d))
