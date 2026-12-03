"""Review probe (sound lens, Leg Day, round 2): the climb step-up bob re-measured on the ENCODED music preview: the top
of Kai's blond hair (R > 190, G > 150, B < 110, R - B > 100) per frame in the held-anvil inserts and the legs shots,
and its frame-to-frame jump as a share of the frame height.

    $BPY -m tools.check_legday_review_sync_r2_bob   -> out/test/check_legday_review_sync_r2/bob.json
"""
import json
import os
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP4 = os.path.join(ROOT, "out", "preview", "music", "legday_360x640_8spp_music.mp4")
W, H = 360, 640
RANGES = {"cl11_anvil": (474, 505), "cl22_anvil": (1013, 1039), "cl12_legday": (523, 559), "cl23_legday": (1062, 1098)}


def main():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", MP4, "-vf", "scale=%d:%d:flags=area" % (W, H), "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W, 3).astype(np.int16)
    out = {}
    for name, (a, b) in RANGES.items():
        tops = []
        for f in range(a, b + 1):
            im = v[f - 1]
            R, G, B = im[..., 0], im[..., 1], im[..., 2]
            m = (R > 190) & (G > 150) & (B < 110) & (R - B > 100)
            m[int(0.62 * H):] = False
            ys, xs = np.nonzero(m)
            if len(ys) < 15:
                tops.append(None)
                continue
            # the top of the largest blob: rows holding at least 3 hair pixels
            rows = np.bincount(ys, minlength=H)
            good = np.flatnonzero(rows >= 3)
            tops.append(int(good.min()) if len(good) else None)
        jumps = [None if (p is None or q is None) else round(100.0 * (q - p) / H, 2) for p, q in zip(tops, tops[1:])]
        js = [abs(j) for j in jumps if j is not None]
        out[name] = {"frames": [a, b], "hair_top_px": tops, "jump_pct": jumps,
                     "max_abs_jump_pct": max(js) if js else None, "median_abs_jump_pct": float(np.median(js)) if js else None}
        print(name, "max |jump| %.2f %%, median %.2f %%" % (out[name]["max_abs_jump_pct"], out[name]["median_abs_jump_pct"]))
        print("   ", jumps)
    dst = os.path.join(ROOT, "out", "test", "check_legday_review_sync_r2", "bob.json")
    json.dump(out, open(dst, "w"), indent=1)
    print("->", dst)


if __name__ == "__main__":
    main()
