"""Review probe (motion lens): consecutive-frame difference series, read-only.

Usage: $BPY -m tools.check_legday_review_motion_diff [--src DIR] [--out out/test/check_legday_review_motion/diff.json]

For every frame f, mean abs diff (0-255) to f-1 over the whole frame and over a
4x4 block grid (max block), on a 2x down-sampled grey image (grain softened).
Prints the per-shot median and every frame whose diff is > 2.5x its shot's
median (spikes = possible pops/jumps inside a shot).
"""
import argparse
import json
import os
import numpy as np
from PIL import Image

SRC = "out/preview/legday/360x640_8spp"


def load(src, f):
    im = Image.open(os.path.join(src, "f_%04d.png" % f)).convert("L")
    im = im.resize((im.width // 2, im.height // 2), Image.BILINEAR)
    return np.asarray(im, dtype=np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=SRC)
    ap.add_argument("--out", default="out/test/check_legday_review_motion/diff.json")
    ap.add_argument("--last", type=int, default=1170)
    a = ap.parse_args()
    shots = None
    try:
        import subprocess, sys
        js = subprocess.run([sys.executable, "-m", "tools.legday_timeline", "--json"],
                            capture_output=True, text=True).stdout
        data = json.loads(js)
        shots = data.get("shots", data)
    except Exception as e:  # pragma: no cover
        print("timeline json failed", e)
    prev = load(a.src, 1)
    res = {}
    for f in range(2, a.last + 1):
        cur = load(a.src, f)
        d = np.abs(cur - prev)
        h, w = d.shape
        blocks = [d[i * h // 4:(i + 1) * h // 4, j * w // 4:(j + 1) * w // 4].mean()
                  for i in range(4) for j in range(4)]
        res[f] = (float(d.mean()), float(max(blocks)))
        prev = cur
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump({"diff": res}, open(a.out, "w"))
    if shots:
        for s in shots:
            name = s["shot"]
            f0, f1 = s["frame_start"], s["frame_end"]
            vals = [res[f][0] for f in range(max(f0 + 1, 2), f1 + 1)]
            if not vals:
                continue
            med = float(np.median(vals))
            spikes = [(f, round(res[f][0], 2), round(res[f][1], 2)) for f in range(max(f0 + 1, 2), f1 + 1)
                      if res[f][0] > 2.5 * med and res[f][0] > 1.5]
            cut = res.get(f0, (0, 0))
            print("%-15s %4d-%4d med %.2f max %.2f cutdiff %.1f spikes %s" % (
                name, f0, f1, med, max(vals), cut[0], spikes))
    else:
        for f in sorted(res):
            print(f, res[f])


if __name__ == "__main__":
    main()
