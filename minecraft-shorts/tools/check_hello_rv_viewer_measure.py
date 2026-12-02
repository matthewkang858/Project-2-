"""Reviewer probe (read-only): per-frame motion and per-shot light from the preview frames.

Reads out/preview/hello/360x640_8spp/f_####.png (the film's source frames, no captions)
and out/test/check_hello_rv_viewer/timeline.json. Writes
out/test/check_hello_rv_viewer/measure.json and prints, per shot:
 - frame-to-frame mean abs difference (grey levels, 0-255): min / median / max, and
   the longest run of frames under 0.3 (a "frozen" stretch),
 - luma mean, p5, p95 and the share of pixels at >= 250 in any channel (clipped).
Usage: python3 -m tools.check_hello_rv_viewer_measure
"""
import json
import os

import numpy as np
from PIL import Image

SRC = 'out/preview/hello/360x640_8spp/f_%04d.png'
ROOT = 'out/test/check_hello_rv_viewer'


def load(f):
    return np.asarray(Image.open(SRC % f).convert('RGB'), dtype=np.float32)


def main():
    tl = json.load(open(os.path.join(ROOT, 'timeline.json')))
    res = {}
    for s in tl:
        a, b = s['frame_start'], min(s['frame_end'], 1214)
        prev = None
        diffs = []
        lum = []
        clip = []
        for f in range(a, b + 1):
            im = load(f)
            y = 0.2126 * im[..., 0] + 0.7152 * im[..., 1] + 0.0722 * im[..., 2]
            lum.append((float(y.mean()), float(np.percentile(y, 5)), float(np.percentile(y, 95))))
            clip.append(float((im.max(axis=2) >= 250).mean()))
            if prev is not None:
                diffs.append(float(np.abs(y - prev).mean()))
            prev = y
        d = np.array(diffs) if diffs else np.zeros(1)
        run = best = 0
        best_end = None
        for i, v in enumerate(diffs):
            run = run + 1 if v < 0.3 else 0
            if run > best:
                best, best_end = run, a + 1 + i
        L = np.array(lum)
        r = dict(diff_min=round(float(d.min()), 3), diff_med=round(float(np.median(d)), 3),
                 diff_max=round(float(d.max()), 3), frozen_run=best, frozen_end=best_end,
                 luma_mean=round(float(L[:, 0].mean()), 1), luma_p5=round(float(L[:, 1].mean()), 1),
                 luma_p95=round(float(L[:, 2].mean()), 1), clip_max=round(max(clip) * 100, 3),
                 diffs=[round(v, 3) for v in diffs])
        res[s['shot']] = r
        print('%-14s %4d-%4d diff %.2f/%.2f/%.2f frozen<0.3 run %2d (to %s)  luma %.0f p5 %.0f p95 %.0f clip %.3f%%' % (
            s['shot'], a, b, r['diff_min'], r['diff_med'], r['diff_max'], best, best_end,
            r['luma_mean'], r['luma_p5'], r['luma_p95'], r['clip_max']))
    json.dump(res, open(os.path.join(ROOT, 'measure.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
