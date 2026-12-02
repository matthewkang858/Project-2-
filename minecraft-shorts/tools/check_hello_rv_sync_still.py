"""Reviewer's probe (read-only): picture change per frame (mean |difference| in grey levels of 270x480 frames
extracted from the delivered mp4) in the film's pauses and over the whole film: runs that look frozen.

    python3 tools/check_hello_rv_sync_still.py <png dir>
"""
import json
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv):
    src = argv[0]
    prev, diffs = None, [0.0]
    for f in range(1, 1221):
        a = np.asarray(Image.open(os.path.join(src, "m_%04d.png" % f)).convert("L"), dtype=np.float32)
        # the caption band (y 60-74 %) is left out: a caption change is not life in the picture
        a = np.concatenate([a[:int(0.60 * a.shape[0])], a[int(0.74 * a.shape[0]):]])
        if prev is not None:
            diffs.append(float(np.abs(a - prev).mean()))
        prev = a
    d = np.array(diffs)
    nar = json.load(open(os.path.join(ROOT, "narration/hello.json")))
    w = nar["words"]
    print("pauses of 0.7 s or more: picture change per frame (grey levels), min / median over the pause frames")
    for a, b in zip(w[:-1], w[1:]):
        if b["start"] - a["end"] >= 0.7:
            f0, f1 = int(a["end"] * 24) + 1, int(b["start"] * 24) + 1
            seg = d[f0:f1]
            print("  %-10s -> %-6s frames %4d-%4d: min %.2f median %.2f max %.2f" % (a["text"], b["text"], f0, f1,
                                                                             seg.min(), np.median(seg), seg.max()))
    seg = d[1166:1215]
    print("  close-up 1166-1214: min %.2f median %.2f max %.2f" % (seg.min(), np.median(seg), seg.max()))
    seg = d[1154:1166]
    print("  after 'eyes' 1154-1165: min %.2f median %.2f max %.2f" % (seg.min(), np.median(seg), seg.max()))
    runs, start = [], None
    for f in range(2, 1215):
        if d[f - 1] < 0.15:
            start = f if start is None else start
        else:
            if start is not None and f - start >= 4:
                runs.append((start, f - 1))
            start = None
    print("runs of 4+ frames changing by under 0.15 grey levels:", runs)
    json.dump({"diff": d.tolist()}, open(os.path.join(ROOT, "out/test/check_hello_rv_sync_still.json"), "w"))


if __name__ == "__main__":
    main(sys.argv[1:])
