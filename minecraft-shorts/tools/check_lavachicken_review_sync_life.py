"""Review probe (sound lens): does the picture hold life in the narration's pauses and in the end hold?

    $BPY -m tools.check_lavachicken_review_sync_life

Reads the preview's source frames out/preview/lavachicken/360x640_8spp/f_####.png (no captions), downsamples each to
45x80 grey (the render grain averages out), and prints for every pause of 0.45 s or more (narration/lavachicken.json:
from a word's end to the next word's start) and for the tail: the mean absolute change per frame (0-255 grey levels)
inside the pause, the largest single-frame change, and the change from the pause's first frame to its last. A
locked frame with no motion reads about 0.1-0.3 (grain only). Writes nothing.
"""
import json
import os

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "out/preview/lavachicken/360x640_8spp")
FPS = 24


def grey(f):
    im = Image.open(os.path.join(DIR, "f_%04d.png" % f)).convert("L").resize((45, 80), Image.BOX)
    return np.asarray(im, dtype=np.float32)


def main():
    d = json.load(open(os.path.join(ROOT, "narration", "lavachicken.json")))
    words = d["words"]
    cuts = [1, 44, 80, 133, 195, 267, 304, 345, 378, 418, 501, 589, 645, 710, 781, 871, 948, 980, 1059, 1097, 1141,
            1177, 1224]
    cache = {}

    def g(f):
        if f not in cache:
            cache[f] = grey(f)
        return cache[f]

    spans = []
    for a, b in zip(words[:-1], words[1:]):
        if b["start"] - a["end"] >= 0.45:
            spans.append(("after %-9s" % a["text"], int(a["end"] * FPS) + 1, int(b["start"] * FPS) + 1))
    spans.append(("tail (after chicken)", int(words[-1]["end"] * FPS) + 1, 1305))
    print("%-22s %-11s %5s  %-28s %8s %8s %10s" % ("pause", "frames", "s", "shots", "mean/f", "max/f", "first-last"))
    for label, f0, f1 in spans:
        diffs = [float(np.mean(np.abs(g(f + 1) - g(f)))) for f in range(f0, f1) if (f + 1) not in cuts]
        shots = [c for c in cuts if f0 < c <= f1]
        span = float(np.mean(np.abs(g(f1) - g(f0)))) if not shots else float("nan")
        print("%-22s %4d-%-6d %5.2f  %-28s %8.2f %8.2f %10.2f"
              % (label, f0, f1, (f1 - f0) / float(FPS), "cut at %s" % shots if shots else "", np.mean(diffs) if diffs
                 else 0, max(diffs) if diffs else 0, span))
    # the end hold in detail: change per frame over nu20
    print("\nnu20 per-frame change (1224-1305):")
    row = []
    for f in range(1224, 1305):
        row.append("%d:%.2f" % (f + 1, float(np.mean(np.abs(g(f + 1) - g(f))))))
    for i in range(0, len(row), 10):
        print("  " + "  ".join(row[i:i + 10]))


if __name__ == "__main__":
    main()
