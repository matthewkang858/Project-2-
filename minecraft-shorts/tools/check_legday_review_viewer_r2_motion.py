"""Reviewer probe (round 2): how much the picture moves, per shot, from the preview's source frames.
Mean absolute frame-to-frame difference (0-255) excluding the caption band (y 60-74 %), per shot and the longest
run of near-still frames (diff < THR). Usage: python3 tools/check_legday_review_viewer_r2_motion.py [THR]
Reads out/preview/legday/360x640_8spp/f_####.png and out/test/check_legday_review_viewer_r2/timeline.json; prints only."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
thr = float(sys.argv[1]) if len(sys.argv) > 1 else 0.8
tl = json.load(open(ROOT / "out/test/check_legday_review_viewer_r2/timeline.json"))
def load(n):
    a = np.asarray(Image.open(ROOT / f"out/preview/legday/360x640_8spp/f_{n:04d}.png").convert("L")).astype(float)
    a = np.concatenate([a[: int(0.60 * 640)], a[int(0.74 * 640):]])
    return a
for s in tl:
    a, b = s["frame_start"], s["frame_end"]
    prev = load(a); ds = []
    for n in range(a + 1, b + 1):
        cur = load(n); ds.append(np.abs(cur - prev).mean()); prev = cur
    ds = np.array(ds)
    run = best = 0; best_end = a
    for i, d in enumerate(ds):
        run = run + 1 if d < thr else 0
        if run > best: best, best_end = run, a + 1 + i
    print("%-15s mean %5.2f min %5.2f  longest still run %3d f (to %d)" % (s["shot"], ds.mean(), ds.min(), best, best_end))
