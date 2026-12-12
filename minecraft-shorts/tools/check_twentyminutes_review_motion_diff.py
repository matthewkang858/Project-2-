"""Motion review probe (read-only): frame-to-frame differences of the Twenty Minutes preview frames.

For every frame: mean absolute difference to the previous frame (grey, 180x320) and the largest 20x20-block mean
difference (a local pop). Prints per shot the median and every frame whose difference stands out of its shot
(more than 2.5x the shot's median and above a floor), plus the cut frames themselves for reference.

    $BPY -m tools.check_twentyminutes_review_motion_diff [--csv out/test/check_twentyminutes_review_motion/diff.csv]
"""
import os
import sys

import numpy as np
from PIL import Image

SRC = "out/preview/twentyminutes/360x640_8spp"
CUTS = [1, 60, 100, 143, 180, 213, 263, 313, 349, 391, 450, 489, 543, 588, 635, 683, 722, 780, 822, 864, 917, 955,
        1014, 1058, 1115]
NAMES = ["sq01", "sq02", "sq03", "sq04t", "sq04h", "sq05", "ce06", "ce07", "ce08", "gm09", "gm10", "gm11", "gm12",
         "gp13", "gp14", "gp15", "gr16", "gr17", "gr18", "gr19", "gp20", "gr21", "gp22", "ce23", "gm24"]


def load(f):
    im = Image.open(os.path.join(SRC, "f_%04d.png" % f)).convert("L").resize((180, 320), Image.BILINEAR)
    return np.asarray(im, dtype=np.float32)


def main():
    out_csv = None
    if "--csv" in sys.argv:
        out_csv = sys.argv[sys.argv.index("--csv") + 1]
    prev = None
    rows = []
    for f in range(1, 1181):
        a = load(f)
        if prev is None:
            rows.append((f, 0.0, 0.0, 0, 0))
        else:
            d = np.abs(a - prev)
            m = float(d.mean())
            b = d[:320 // 20 * 20, :180 // 20 * 20].reshape(16, 20, 9, 20).mean(axis=(1, 3))
            iy, ix = np.unravel_index(int(b.argmax()), b.shape)
            rows.append((f, m, float(b.max()), int(ix), int(iy)))
        prev = a
    if out_csv:
        os.makedirs(os.path.dirname(out_csv), exist_ok=True)
        with open(out_csv, "w") as fh:
            fh.write("frame,mean,blockmax,bx,by\n")
            for r in rows:
                fh.write("%d,%.3f,%.3f,%d,%d\n" % r)
    ends = CUTS[1:] + [1181]
    for name, a, b in zip(NAMES, CUTS, ends):
        seg = [r for r in rows if a < r[0] < b]           # inside the shot (not the cut frame)
        if not seg:
            continue
        med = float(np.median([r[1] for r in seg]))
        medb = float(np.median([r[2] for r in seg]))
        cut = rows[a - 1] if a > 1 else None
        print("%-5s %4d-%4d  median %.2f  block median %.2f  cut-diff %s" % (
            name, a, b - 1, med, medb, ("%.1f" % cut[1]) if cut else "-"))
        for r in seg:
            if (r[1] > max(2.5 * med, med + 1.5)) or (r[2] > max(3.0 * medb, medb + 12)):
                print("      !! %4d  mean %.2f  block %.1f at block (%d,%d) = x%d%% y%d%%" % (
                    r[0], r[1], r[2], r[3], r[4], int((r[3] + 0.5) / 9 * 100), int((r[4] + 0.5) / 16 * 100)))


if __name__ == "__main__":
    main()
