"""Review probe: picture motion (mean absolute difference of consecutive preview frames, 0-255) inside every
silence of 0.5 s or more of Twenty Minutes, and in the end hold. Read-only: prints only.

    $BPY -m tools.check_twentyminutes_review_sync_pauses
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import narration  # noqa: E402

DIR = os.path.join(ROOT, "out", "preview", "twentyminutes", "360x640_8spp")


def frame(f):
    return np.asarray(Image.open(os.path.join(DIR, "f_%04d.png" % f)).convert("L").resize((180, 320)), dtype=np.float32)


def main():
    nar = narration.load("twentyminutes", check=False)
    spans = [(a.caption, a.frame_end, b.frame) for a, b in zip(nar.words[:-1], nar.words[1:]) if b.start - a.end >= 0.5]
    spans.append(("counts (end hold)", nar.words[-1].frame_end, nar.frames - 6))
    for label, f0, f1 in spans:
        d = [float(np.abs(frame(f + 1) - frame(f)).mean()) for f in range(f0, f1)]
        d = np.array(d)
        print("after %-18s frames %4d-%4d: motion median %.2f, min %.2f, frames under 0.3: %d of %d"
              % (label, f0, f1, float(np.median(d)), float(d.min()), int((d < 0.3).sum()), len(d)))


if __name__ == "__main__":
    main()
