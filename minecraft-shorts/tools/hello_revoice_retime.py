"""The Hello re-voiced: every shot's frames in the delivered film (am_michael, 1544 frames) against the re-voiced
one (am_adam x1.35), and each shot's words with their old and new frames: what the sequence directors re-time from.

    $BPY -m tools.hello_revoice_retime [--json]     # (Blender's python: films/hello.py imports the engine)

The old plan is out/test/hello_revoice/timeline_1544.json (tools.hello_timeline --json of the delivered film,
saved before the re-voice); the new one is computed from narration/hello.json as tools.hello_timeline does.
"""
import json
import os
import sys

from engine import narration
from films import hello

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out", "test", "hello_revoice", "timeline_1544.json")


def table():
    nar = narration.load("hello", hello.NARRATION, fps=hello.FPS)
    new = {r.name: r for r in hello.timeline(nar)}
    with open(OLD) as f:
        old = {r["shot"]: r for r in json.load(f)}
    rows = []
    for name, r in new.items():
        o = old.get(name)
        ow = {}
        if o:
            for w, fr in o["words"]:
                ow.setdefault(w, []).append(fr)
        words = []
        seen = {}
        for w, fr in r.words:
            k = seen.get(w, 0)
            seen[w] = k + 1
            of = ow.get(w, [None] * (k + 1))
            words.append({"word": w, "new": fr, "new_offset": fr - r.frame_start,
                          "old": of[k] if k < len(of) else None,
                          "old_offset": (of[k] - o["frame_start"]) if o and k < len(of) and of[k] is not None else None})
        rows.append({"shot": name, "sequence": r.sequence, "beat": r.beat,
                     "old": None if not o else [o["frame_start"], o["frame_end"], o["frames"], round(o["seconds"], 2)],
                     "new": [r.frame_start, r.frame_end, r.frames, round(r.seconds, 2)],
                     "ratio": None if not o else round(r.frames / float(o["frames"]), 2),
                     "sky_change": r.change, "words": words})
    return nar, rows


def main(argv):
    nar, rows = table()
    if "--json" in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print("The Hello re-voiced: %d frames = %.2f s (was 1544 = 64.33 s)" % (nar.frames, nar.duration))
    for r in rows:
        o = r["old"]
        print("%-14s %-10s %s  ->  %4d-%4d %3d f %.2f s%s" % (
            r["shot"], r["sequence"], "%4d-%4d %3d f %.2f s" % tuple(o) if o else "(new)" + " " * 18,
            r["new"][0], r["new"][1], r["new"][2], r["new"][3], "  x%.2f" % r["ratio"] if r["ratio"] else ""))
        print("      " + "  ".join("%s %s->%d(+%d)" % (w["word"], w["old"] if w["old"] else "-", w["new"], w["new_offset"])
                                   for w in r["words"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
