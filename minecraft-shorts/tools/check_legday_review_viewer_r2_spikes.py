"""Reviewer probe (round 2): flag single-frame spikes inside shots of the music preview (a stale or odd frame, a pop).
For each frame n inside a shot (not on a cut), d(n) = mean |f(n) - f(n-1)| (caption band y 60-74 % masked);
prints frames whose d is > K x the median of d over the 9 frames around it, and d > 2.
Usage: python3 tools/check_legday_review_viewer_r2_spikes.py [K]. Reads out/test/check_legday_review_viewer_r2/f; prints only."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out/test/check_legday_review_viewer_r2"
K = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
tl = json.load(open(OUT / "timeline.json"))
starts = {s["frame_start"] for s in tl}
def load(n):
    a = np.asarray(Image.open(OUT / "f" / f"v_{n:04d}.png").convert("L"), dtype=np.float32)
    return np.concatenate([a[: int(0.60 * 640)], a[int(0.74 * 640):]])
d = {}
prev = load(1)
for n in range(2, 1171):
    cur = load(n); d[n] = float(np.abs(cur - prev).mean()); prev = cur
for n in range(2, 1171):
    if n in starts:
        continue
    win = [d[m] for m in range(n - 4, n + 5) if m in d and m != n and m not in starts]
    med = float(np.median(win)) if win else 0
    if d[n] > 2 and d[n] > K * med:
        sh = [s["shot"] for s in tl if s["frame_start"] <= n <= s["frame_end"]][0]
        print("%4d %-15s d %.2f  local median %.2f" % (n, sh, d[n], med))
