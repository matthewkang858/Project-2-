"""Reviewer's probe (viewer's eye): frame-to-frame mean absolute difference over the music preview's extracted frames
(out/test/check_twentyminutes_review_viewer/all/v_####.jpg); prints the largest jumps that are NOT on a cut of the
shot table, with the shot and the word, so pops / flashes / glitches inside shots can be looked at.

    python3 tools/check_twentyminutes_review_viewer_pops.py [N]
"""
import json
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "out", "test", "check_twentyminutes_review_viewer")


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rows = json.load(open(os.path.join(OUT, "timeline.json")))
    cuts = {r["frame_start"] for r in rows}
    shot_of = {}
    for r in rows:
        for f in range(r["frame_start"], r["frame_end"] + 1):
            shot_of[f] = r["shot"]
    prev = None
    diffs = []
    for f in range(1, 1181):
        im = np.asarray(Image.open(os.path.join(OUT, "all", "v_%04d.jpg" % f)).convert("L").resize((135, 240))).astype(float)
        if prev is not None and f not in cuts:
            diffs.append((np.abs(im - prev).mean(), f))
        prev = im
    d = np.array([x for x, _ in diffs])
    print("median %.2f  p95 %.2f" % (np.median(d), np.percentile(d, 95)))
    for v, f in sorted(diffs, reverse=True)[:n]:
        print("%4d|%4d  %6.2f  %s" % (f - 1, f, v, shot_of[f]))


if __name__ == "__main__":
    main()
