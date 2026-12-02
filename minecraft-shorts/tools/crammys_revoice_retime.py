"""The Crammys re-voiced: every shot's frames in the planned film (am_michael, 1562 frames) against the re-voiced one
(the client's narrator, am_adam x1.35), and each shot's words with their old and new frames: what the sequence
directors re-time from.

    $BPY -m tools.crammys_revoice_retime [--json]           # narration/crammys.json (the committed voice) -> table
    $BPY -m tools.crammys_revoice_retime --nar FILE.json [--pause b14=0.9 ...] [--json]
                                                            # any narration json of this text (a listening copy:
                                                            #   out/test/narrate_crammys_am_adam_t1.35.json), with
                                                            #   pauses changed as tools/narrate.py would lay them out
                                                            #   (a pause moves no word inside its sentence: every
                                                            #   later time shifts by the difference)
(Blender's python: films/crammys.py imports the engine.)

The old plan is out/test/crammys_revoice/timeline_1562.json (tools.crammys_timeline --json of the film as planned
with am_michael, saved before the re-voice; its narration json beside it; out/test is not tracked: without it the
old plan is computed from narration/crammys.json as committed in 7a243d6, read with `git show`, through the same
films/crammys.timeline(): the shot plan SHOTS did not change); the new one is films/crammys.timeline() on the
narration given. Each word: old frame -> new frame (+offset from the shot's first frame). After the words the
silence: where the voice ends ("sound to") and how many frames the shot runs on after it.
"""
import copy
import json
import os
import subprocess
import sys

from engine import narration
from films import crammys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out", "test", "crammys_revoice", "timeline_1562.json")
OLD_COMMIT = "7a243d6"                  # the plan's commit: narration/crammys.json spoken by am_michael (1562 frames)


def old_plan():
    """{shot: row} of the film as planned with am_michael (OLD, or recomputed from the plan's commit)."""
    if os.path.exists(OLD):
        with open(OLD) as f:
            return {r["shot"]: r for r in json.load(f)}
    top = subprocess.run(["git", "rev-parse", "--show-prefix"], cwd=ROOT, capture_output=True, text=True,
                         check=True).stdout.strip()
    raw = subprocess.run(["git", "show", "%s:%snarration/crammys.json" % (OLD_COMMIT, top)], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    nar = narration.Narration(json.loads(raw), fps=crammys.FPS, film="crammys")
    return {r.name: {"shot": r.name, "frame_start": r.frame_start, "frame_end": r.frame_end, "frames": r.frames,
                     "seconds": r.seconds, "words": r.words} for r in crammys.timeline(nar)}


def shifted(data, pauses):
    """A narration json with the pauses after some sentences changed ({sentence id: seconds}), laid out as
    tools/narrate.py lays them out: the first sound of a sentence `pause` seconds after the last sound of the one
    before; every later sentence and word shifts by the difference, the tail stays."""
    d = copy.deepcopy(data)
    sents = d["sentences"]
    shift = 0.0
    for i, s in enumerate(sents):
        if shift:
            s["start"] += shift
            s["end"] += shift
            for w in d["words"]:
                if w["sentence"] == i:
                    w["start"] += shift
                    w["end"] += shift
                    if w.get("second") is not None:
                        w["second"] += shift
        if s.get("id") in pauses and i + 1 < len(sents):
            new = float(pauses[s["id"]])
            shift += new - float(s["pause_after"])
            s["pause_after"] = new
    d["duration"] = round(float(d["duration"]) + shift, 6)
    return d


def table(nar_path=None, pauses=None):
    if nar_path is None and not pauses:
        nar = narration.load("crammys", crammys.NARRATION, fps=crammys.FPS)
    else:
        with open(nar_path or narration.json_path("crammys")) as f:
            data = json.load(f)
        nar = narration.Narration(shifted(data, pauses or {}), fps=crammys.FPS, film="crammys")
    new = crammys.timeline(nar)
    old = old_plan()
    rows = []
    for r in new:
        o = old.get(r.name)
        ow = {}
        for w, fr in (o["words"] if o else []):
            ow.setdefault(w, []).append(fr)
        words, seen = [], {}
        for w, fr in r.words:
            k = seen.get(w, 0)
            seen[w] = k + 1
            of = ow.get(w, [])
            ofr = of[k] if k < len(of) else None
            words.append({"word": w, "new": fr, "new_offset": fr - r.frame_start, "old": ofr,
                          "old_offset": (ofr - o["frame_start"]) if (o and ofr is not None) else None})
        mine = [w for w in nar.words if r.frame_start <= w.frame <= r.frame_end]
        sound_to = max(w.frame_end for w in mine)
        rows.append({"shot": r.name, "sequence": r.sequence, "beat": r.beat,
                     "old": None if not o else [o["frame_start"], o["frame_end"], o["frames"], round(o["seconds"], 2)],
                     "new": [r.frame_start, r.frame_end, r.frames, round(r.seconds, 2)],
                     "ratio": None if not o else round(r.frames / float(o["frames"]), 2),
                     "sound_to": sound_to, "after_voice": r.frame_end - sound_to, "words": words})
    return nar, rows


def main(argv):
    nar_path, pauses = None, {}
    i = 0
    while i < len(argv):
        if argv[i] == "--nar":
            nar_path = argv[i + 1]
            i += 1
        elif argv[i] == "--pause":
            k, v = argv[i + 1].split("=")
            pauses[k] = float(v)
            i += 1
        i += 1
    nar, rows = table(nar_path, pauses)
    if "--json" in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print("The Crammys re-voiced: %d frames = %.2f s (was 1562 = 65.08 s)%s" % (
        nar.frames, nar.duration, ("  [pauses changed: %s]" % pauses) if pauses else ""))
    for r in rows:
        o = r["old"]
        print("%-19s %-8s %s  ->  %4d-%4d %3d f %.2f s  x%.2f   voice to %d, then %d f" % (
            r["shot"], r["sequence"], "%4d-%4d %3d f %.2f s" % tuple(o), r["new"][0], r["new"][1], r["new"][2],
            r["new"][3], r["ratio"], r["sound_to"], r["after_voice"]))
        print("      " + "  ".join("%s %s->%d(+%d)" % (w["word"], w["old"], w["new"], w["new_offset"])
                                   for w in r["words"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
