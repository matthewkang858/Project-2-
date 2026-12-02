"""Two Apples re-voiced: every shot's frames in the am_michael film (1568 frames, the last committed voice before the
client's narrator) against the re-voiced one (am_adam x1.35), each shot's words with their old and new frames, the
frames of silence after its last word, and how fast the shot now runs against the old one: what the sequence
directors re-time from.

    $BPY -m tools.twoapples_revoice_retime [--json]               # the committed narration/twoapples.json
    $BPY -m tools.twoapples_revoice_retime --nar out/test/narrate_twoapples_am_adam_t1.35.json
                                                                  # a LISTENING copy (no staleness check): what the
                                                                  #   plan would be with it (pauses tried before speaking)
(Blender's python: films/twoapples.py imports the engine; nothing is built or written.)

The old plan is out/test/twoapples_revoice/timeline_1568.json (tools.twoapples_timeline --json of the am_michael
narration with b23's pause at 1.15, saved before the re-voice). The plan reviews and the first stub docstrings quote
the 1557-frame version before that (b23's pause 0.7): only bx23's end and bx24 differ (bx24 1465-1557 then, 1476-1568
in the old plan here).
"""
import json
import os
import sys

from engine import narration
from films import twoapples as TA

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out", "test", "twoapples_revoice", "timeline_1568.json")


def new_plan(path=None):
    """(Narration, [ShotInfo]) of the committed voice, or of the json at `path` (unchecked: a listening copy)."""
    if path is None:
        nar = narration.load("twoapples", TA.NARRATION, fps=TA.FPS)
    else:
        with open(path) as f:
            nar = narration.Narration(json.load(f), fps=TA.FPS, film="twoapples")
    return nar, TA.timeline(nar)


def table(path=None):
    """(Narration, rows): per shot old / new frames, the ratio of lengths, its words old -> new (with offsets into the
    shot) and the frames from the end of its last word to its last frame."""
    nar, plan = new_plan(path)
    with open(OLD) as f:
        old = {r["shot"]: r for r in json.load(f)}
    rows = []
    for r in plan:
        o = old.get(r.name)
        ow = {}
        if o:
            for w, fr in o["words"]:
                ow.setdefault(w, []).append(fr)
        words, seen = [], {}
        for w, fr in r.words:
            k = seen.get(w, 0)
            seen[w] = k + 1
            of = ow.get(w, [])
            words.append({"word": w, "new": fr, "new_offset": fr - r.frame_start,
                          "old": of[k] if k < len(of) else None,
                          "old_offset": (of[k] - o["frame_start"]) if o and k < len(of) else None})
        last = r.sentence.words[-1]
        rows.append({"shot": r.name, "sequence": r.sequence, "beat": r.beat, "wall": r.wall,
                     "old": None if not o else [o["frame_start"], o["frame_end"], o["frames"], round(o["seconds"], 2)],
                     "new": [r.frame_start, r.frame_end, r.frames, round(r.seconds, 2)],
                     "ratio": None if not o else round(r.frames / float(o["frames"]), 2),
                     "spoken_to": last.frame_end, "after_words": r.frame_end - last.frame_end,
                     "words": words})
    return nar, rows


def main(argv):
    """Print the table (see the module docstring)."""
    path = argv[argv.index("--nar") + 1] if "--nar" in argv else None
    nar, rows = table(path)
    if "--json" in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print("Two Apples re-voiced%s: %d frames = %.2f s (was 1568 = 65.33 s), voice %s x%.2f" % (
        " (LISTENING COPY %s)" % path if path else "", nar.frames, nar.duration, nar.voice, nar.tape_speed))
    for r in rows:
        o = r["old"]
        print("%-13s %-8s %s  ->  %4d-%4d %3d f %.2f s  x%.2f  spoken to %d, %d f after%s" % (
            r["shot"], r["sequence"], "%4d-%4d %3d f %.2f s" % tuple(o) if o else "(new)",
            r["new"][0], r["new"][1], r["new"][2], r["new"][3], r["ratio"] or 0, r["spoken_to"], r["after_words"],
            "  [wall %s]" % r["wall"] if r["wall"] else ""))
        print("      " + "  ".join("%s %s->%d(+%d)" % (w["word"], w["old"] if w["old"] else "-", w["new"],
                                                       w["new_offset"]) for w in r["words"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
