"""Reviewer's probe (read-only): the caption on every frame of the delivered mp4 (narration_sync.caption_frames),
checked for holes (a word that vanishes and comes back), words out of script order, captions on the cut frames and
in the final black. Writes out/test/check_hello_rv_sync_caps.json.

    $BPY -m tools.check_hello_rv_sync_caps [mix.mp4]
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from tools import narration_sync as NS                               # noqa: E402
from engine import captions as cap                                   # noqa: E402

CUTS = [1, 51, 101, 150, 194, 235, 308, 357, 405, 450, 501, 538, 592, 631, 684, 704, 716, 742, 782, 827, 889, 941,
        1017, 1089, 1166]


def main(argv):
    mp4 = argv[0] if argv else os.path.join(ROOT, "out/preview/music/hello_360x640_8spp_music.mp4")
    nar = json.load(open(os.path.join(ROOT, "narration/hello.json")))
    script = [cap.PUNCT and w["caption"] for w in nar["words"]]
    seen, scores = NS.caption_frames(mp4, script)
    runs = []
    for i, w in enumerate(seen):
        f = i + 1
        if runs and runs[-1][0] == w:
            runs[-1][2] = f
        else:
            runs.append([w, f, f])
    words_runs = [r for r in runs if r[0] is not None]
    print("caption runs:", len(words_runs), "script words:", len(script))
    order = [r[0] for r in words_runs]
    if order != script:
        for k, (a, b) in enumerate(zip(order, script)):
            if a != b:
                print("ORDER differs at", k, a, b, words_runs[k])
                break
    holes = [(runs[k - 1], runs[k], runs[k + 1]) for k in range(1, len(runs) - 1)
             if runs[k][0] is None and runs[k - 1][0] == runs[k + 1][0] and runs[k - 1][0] is not None]
    print("holes:", holes)
    low = [(i + 1, seen[i], round(s, 3)) for i, s in enumerate(scores) if seen[i] is not None and s < 0.95]
    print("frames with a weak match (< 0.95):", low[:20], len(low))
    print("captions on the first frame of a shot:", [(c, seen[c - 1]) for c in CUTS if seen[c - 1] is not None])
    print("captions in 1166-1220:", [(i + 1, seen[i]) for i in range(1165, len(seen)) if seen[i] is not None])
    json.dump({"runs": runs}, open(os.path.join(ROOT, "out/test/check_hello_rv_sync_caps.json"), "w"))


if __name__ == "__main__":
    main(sys.argv[1:])
