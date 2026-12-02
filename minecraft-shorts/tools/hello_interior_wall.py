"""The Hello, interior (re-voice): measure stills of in03_bed without rendering anything.

    python3 tools/hello_interior_wall.py out/test/a.png [b.png ...]
For each 540x960 still: the east cobblestone wall box (x 110-440, y 250-440: mean luma, p95, % over 235; the box of
the final QC and of hello_common.MORNING's comment), the pane box (x 240-330, y 95-225), the floor box
(x 60-480, y 760-900), the child's bed box (x 30-200, y 540-640), the red bed box (x 260-420, y 680-740) and the
whole frame. Luma = PIL "L" (ITU-R 601). With two files or more it also prints the ratio of each box against the
first file (the snap night -> gold: give the night frame first).
"""
import sys

import numpy as np
from PIL import Image

BOXES = {"wall": (110, 250, 440, 440), "pane": (240, 95, 330, 225), "floor": (60, 760, 480, 900),
         "child_bed": (30, 540, 200, 640), "red_bed": (260, 680, 420, 740), "frame": (0, 0, 540, 960)}


def measure(path):
    """{box: (mean, p95, % over 235)} of one still."""
    with Image.open(path) as im:
        y = np.asarray(im.convert("L"), dtype=np.float64)
    out = {}
    for k, (x0, y0, x1, y1) in BOXES.items():
        v = y[y0:y1, x0:x1]
        out[k] = (v.mean(), np.percentile(v, 95), 100.0 * (v > 235).mean())
    return out


def main(paths):
    """Print the table (see the module docstring)."""
    first = None
    for p in paths:
        m = measure(p)
        print(p.split("/")[-1])
        for k, (mean, p95, over) in m.items():
            ratio = "" if first is None else "  x%.2f" % (mean / max(1e-6, first[k][0]))
            print("   %-10s mean %6.1f  p95 %6.1f  over235 %5.2f %%%s" % (k, mean, p95, over, ratio))
        if first is None:
            first = m
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
