"""Twenty Minutes re-voiced: every shot's frames in the planned film (am_michael, 1542 frames) against the re-voiced
one (am_adam x1.35), and each shot's words with their old and new frames: what the sequence directors re-time from.

    $BPY -m tools.twentyminutes_revoice [--json]            # (Blender's python: films/twentyminutes.py imports the engine)
    $BPY -m tools.twentyminutes_revoice --from out/test/narrate_twentyminutes_am_adam_t1.35.json
                                                            # the same for a LISTENING copy (tools/narrate.py --voice ...),
                                                            #   before it is the film's own voice
    $BPY -m tools.twentyminutes_revoice --map 547 607 1178  # old film frames -> the same moment in the new film: the
                                                            #   frame of the same word (+ the same offset after it)

The old plan is out/test/twentyminutes_revoice/timeline_1542.json (tools.twentyminutes_timeline --json of the planned
film, saved before the re-voice), its narration out/test/twentyminutes_revoice/narration_1542.json; the new plan is
computed from narration/twentyminutes.json as tools.twentyminutes_timeline does.

Flags per shot: SHORT (under 1.3 s: one action, not two), and the shot-length ratio new / old.
"""
import json
import os
import sys

from engine import narration
from films import twentyminutes as TM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out", "test", "twentyminutes_revoice", "timeline_1542.json")
OLD_NAR = os.path.join(ROOT, "out", "test", "twentyminutes_revoice", "narration_1542.json")


def new_narration(path=None):
    """The re-voiced Narration: the film's own (checked against NARRATION) or a listening copy's json."""
    if path is None:
        return narration.load("twentyminutes", TM.NARRATION, fps=TM.FPS)
    with open(path) as f:
        return narration.Narration(json.load(f), fps=TM.FPS)


def old_narration():
    with open(OLD_NAR) as f:
        return narration.Narration(json.load(f), fps=TM.FPS)


def table(path=None):
    nar = new_narration(path)
    new = TM.timeline(nar)
    with open(OLD) as f:
        old = {r["shot"]: r for r in json.load(f)}
    rows = []
    for r in new:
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
        rows.append({"shot": r.name, "sequence": r.sequence, "beat": r.beat,
                     "old": None if not o else [o["frame_start"], o["frame_end"], o["frames"], round(o["seconds"], 2)],
                     "new": [r.frame_start, r.frame_end, r.frames, round(r.seconds, 3)],
                     "ratio": None if not o else round(r.frames / float(o["frames"]), 2),
                     "short": r.seconds < 1.3, "words": words})
    return nar, rows


def map_frames(frames, path=None):
    """Old film frame -> new film frame: the last word that started on or before it (same offset after it, capped
    at the new shot's end) in the same shot; before a shot's first word, the same offset from the shot's start."""
    old_nar, nar = old_narration(), new_narration(path)
    old_rows = {r["shot"]: r for r in json.load(open(OLD))}
    new_rows = {r.name: r for r in TM.timeline(nar)}
    out = []
    for f in frames:
        shot = next(n for n, r in old_rows.items() if r["frame_start"] <= f <= r["frame_end"])
        o, n = old_rows[shot], new_rows[shot]
        before = [w for w in old_nar.words if w.frame <= f and o["frame_start"] <= w.frame <= o["frame_end"]]
        if before:
            w = before[-1]
            nw = nar.words[w.index]
            g = min(nw.frame + (f - w.frame), n.frame_end)
            why = "%r %d+%d" % (w.caption, nw.frame, f - w.frame)
        else:
            g = min(n.frame_start + (f - o["frame_start"]), n.frame_end)
            why = "shot start %d+%d" % (n.frame_start, f - o["frame_start"])
        out.append((f, shot, g, why))
    return out


def main(argv):
    path = None
    if "--from" in argv:
        path = argv[argv.index("--from") + 1]
    if "--map" in argv:
        fr = [int(a) for a in argv[argv.index("--map") + 1:] if a.lstrip("-").isdigit()]
        for f, shot, g, why in map_frames(fr, path):
            print("%5d (%s) -> %5d   (%s)" % (f, shot, g, why))
        return 0
    nar, rows = table(path)
    if "--json" in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print("Twenty Minutes re-voiced: %d frames = %.2f s (was 1542 = 64.25 s)%s" % (
        nar.frames, nar.duration, "" if path is None else "   [listening copy %s]" % path))
    for r in rows:
        o = r["old"]
        print("%-14s %-6s %s  ->  %4d-%4d %3d f %.2f s%s%s" % (
            r["shot"], r["sequence"], "%4d-%4d %3d f %.2f s" % tuple(o) if o else "(new)" + " " * 18,
            r["new"][0], r["new"][1], r["new"][2], r["new"][3], "  x%.2f" % r["ratio"] if r["ratio"] else "",
            "   SHORT (under 1.3 s)" if r["short"] else ""))
        print("      " + "  ".join("%s %s->%d(+%d)" % (w["word"], w["old"] if w["old"] else "-", w["new"],
                                                       w["new_offset"]) for w in r["words"]))
    secs = [r["new"][3] for r in rows]
    print("shots %.2f .. %.2f s" % (min(secs), max(secs)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
