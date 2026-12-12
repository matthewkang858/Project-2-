"""Review probe (captions): would tools/narration_sync.py give every film the same verdict if its 'asked' caption
frames came from the meta.json the mp4 was encoded from (the film's own captions, what render.py handed the encoder)
instead of engine.narration's default caption_frames()? Read-only: prints only.

    $BPY -m tools.check_twentyminutes_review_sync_toolfix
"""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import narration, post  # noqa: E402

CASES = [("hello", "out/hello.mp4"), ("legday", "out/legday.mp4"), ("lavachicken", "out/lavachicken.mp4"),
         ("hello", "out/preview/hello_360x640_8spp.mp4"), ("legday", "out/preview/legday_360x640_8spp.mp4"),
         ("lavachicken", "out/preview/lavachicken_360x640_8spp.mp4"),
         ("twentyminutes", "out/preview/twentyminutes_360x640_8spp.mp4"),
         ("twentyminutes", "out/preview/music/twentyminutes_360x640_8spp_music.mp4")]


def meta_beside_record(film, mp4):
    """The meta.json in the directory whose encode.json names this mp4 (and the entry's 'current'), or (None, None)."""
    rel = os.path.relpath(os.path.abspath(mp4), ROOT).replace(os.sep, "/")
    dirs = [post.frames_dir(film)]
    pre = os.path.join(ROOT, "out", "preview", film)
    if os.path.isdir(pre):
        dirs += sorted(os.path.join(pre, v) for v in os.listdir(pre))
    for d in dirs:
        try:
            with open(os.path.join(d, post.RECORD), encoding="utf-8") as f:
                entry = (json.load(f).get("outputs") or {}).get(rel)
        except (OSError, ValueError):
            continue
        if entry:
            with open(os.path.join(d, "meta.json"), encoding="utf-8") as f:
                return json.load(f), entry.get("sha1") == post.file_sha1(os.path.join(ROOT, rel))
    return None, None


def frames_of(caps, fps):
    return [(c, int(math.ceil(t0 * fps - narration.EPS)) + 1, int(math.ceil(t1 * fps - narration.EPS)))
            for c, t0, t1 in caps]


def main():
    for film, mp4 in CASES:
        path = os.path.join(ROOT, mp4)
        if not os.path.exists(path):
            print("%-14s %-55s (no file)" % (film, mp4))
            continue
        nar = narration.load(film, check=False)
        default = nar.caption_frames()
        meta, current = meta_beside_record(film, path)
        if meta is None:
            print("%-14s %-55s no encode record names it: the tool would keep nar.caption_frames()" % (film, mp4))
            continue
        asked = frames_of(meta["captions"], float(meta["fps"]))
        diff = [(a[0], a[1], b[1]) for a, b in zip(asked, default) if a[1] != b[1]]
        print("%-14s %-55s record current %s; meta captions %d, default %d; first frames differing: %d %s"
              % (film, mp4, current, len(asked), len(default), len(diff), diff[:10]))


if __name__ == "__main__":
    main()
