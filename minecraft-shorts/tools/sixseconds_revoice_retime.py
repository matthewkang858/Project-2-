"""Six Seconds re-voiced: every shot's frames in the am_michael film (1578 frames, the last committed voice before
the client's narrator) against the re-voiced one (am_adam x1.35), each shot's words with their old and new frames,
the frames of silence after its last word, and how fast the shot now runs against the old one: what the sequence
directors re-time from.

    $BPY -m tools.sixseconds_revoice_retime [--json]              # the committed narration/sixseconds.json
    $BPY -m tools.sixseconds_revoice_retime --nar out/test/narrate_sixseconds_am_adam_t1.35.json
                                                                  # a LISTENING copy (no staleness check): what the
                                                                  #   plan would be with it
    ... --nar FILE --pause b22=3.1 [--pause b15=0.9 ...]          # the same with pauses tried BEFORE speaking: every
                                                                  #   time after that sentence moves by the change
                                                                  #   (the voice is synthesised sentence by sentence,
                                                                  #   so a pause moves no word inside a sentence)
    ... --stare                                                   # the b22 pauses that make the stare 144 frames
    ... --nar FILE [--pause ...] --fit                            # the pauses as given, each nudged by at most
                                                                  #   20 ms where a caption would be on for ONE frame
                                                                  #   (a word spoken in under a frame between two
                                                                  #   short ones: captions() cannot give it two frames;
                                                                  #   a sentence's phase against the frame grid does),
                                                                  #   then b22's pause in the middle of the window
                                                                  #   that makes the stare 144 frames
(Blender's python: films/sixseconds.py imports the engine; nothing is built or written.)

The old plan is out/test/sixseconds_revoice/timeline_1578.json (tools.sixseconds_timeline --json of the am_michael
narration, saved before the re-voice; narration_1578_am_michael.json beside it). A plan whose stare is not 144
frames is printed with the stare it has (films/sixseconds.timeline asserts it; this tool lifts the assert).
"""
import copy
import json
import math
import os
import sys

from engine import narration
from films import sixseconds as F
from films import sixseconds_common as SC

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out", "test", "sixseconds_revoice", "timeline_1578.json")


def shifted(data, pauses):
    """A copy of a narration json with the pauses after the named sentences changed ({id: seconds}): every time of
    the later sentences moves by the change, the duration too (padded to a whole frame, as the narrator does)."""
    d = copy.deepcopy(data)
    fps = d.get("fps", 24)
    ids = [s.get("id") for s in d["sentences"]]
    for sid, new in pauses.items():
        i = ids.index(sid)
        old = d["sentences"][i].get("pause_after")
        if old is None:
            raise SystemExit("sentence %s has no pause_after in this json" % sid)
        delta = float(new) - float(old)
        d["sentences"][i]["pause_after"] = float(new)
        for s in d["sentences"][i + 1:]:
            s["start"] += delta
            s["end"] += delta
        for w in d["words"]:
            if w["sentence"] > i:
                w["start"] += delta
                w["end"] += delta
                if w.get("second") is not None:
                    w["second"] += delta
        last_end = d["words"][-1]["end"]
        d["duration"] = math.ceil((last_end + d["tail"]) * fps - 1e-6) / float(fps)
    return d


def plan_of(nar):
    """(plan, stare frames) of a Narration, the stare assert lifted."""
    stare = F._start(nar, "b23")[1] - F._start(nar, "b21")[1]
    keep = SC.STARE_FRAMES
    try:
        SC.STARE_FRAMES = stare
        return F.timeline(nar), stare
    finally:
        SC.STARE_FRAMES = keep


def short_counts(nar, plan):
    """{sentence index: one-frame captions in it} of the film's own captions (films/sixseconds.py caption_plan), and
    every other problem of the caption check but the stare."""
    from tools import sixseconds_timeline as TL
    problems, frames = TL.check(nar, plan)
    shown = [w for w in nar.words if w.caption]
    bad = {}
    for (_c, a, b), w in zip(frames, shown):
        if b - a + 1 < 2:
            bad[w.sentence] = bad.get(w.sentence, 0) + 1
    other = [p for p in problems if "one frame" not in p and "stare" not in p]
    return bad, other


def fit(path, base):
    """The pauses `base` ({id: seconds}; the others as in the json), each nudged by at most 20 ms where the sentence
    after it would hold a one-frame caption (the film's caption_plan): the nudge in the middle of the widest run with
    the fewest such captions in that sentence, nearest to zero; then b22's pause in the middle of the window giving
    the 144-frame stare. Returns ({id: pause}, report lines)."""
    with open(path) as f:
        data = json.load(f)
    ids = [s.get("id") for s in data["sentences"]]
    given = {s.get("id"): s["pause_after"] for s in data["sentences"]}
    chosen = dict(base)
    report = []

    def bad_for(pauses):
        nar = narration.Narration(shifted(data, pauses), fps=F.FPS, film="sixseconds")
        plan, _stare = plan_of(nar)
        return short_counts(nar, plan)

    for k in range(1, len(ids)):
        prev = ids[k - 1]
        if prev == "b22":
            continue
        p0 = chosen.get(prev, given[prev])
        score = []
        for i in range(-20, 21):
            trial = dict(chosen)
            trial[prev] = round(p0 + i / 1000.0, 4)
            bad, other = bad_for(trial)
            score.append(bad.get(k, 0) + (100 if other else 0))
        least = min(score)
        if all(s == least for s in score[20 - 5:20 + 6]):
            chosen[prev] = p0
            if least:
                report.append("%s: %.4f kept: %s keeps %d one-frame caption(s) at every nudge" % (prev, p0, ids[k],
                                                                                              least))
            continue
        runs, cur = [], []
        for i, s in zip(range(-20, 21), score):
            if s == least:
                cur.append(i)
            elif cur:
                runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        runs.sort(key=lambda r: (-min(len(r), 11), min(abs(x) for x in r)))
        best = runs[0]
        mid = best[len(best) // 2]
        chosen[prev] = round(p0 + mid / 1000.0, 4)
        report.append("%s: %.4f -> %.4f (best for nudges %+d..%+d ms): %s with %d one-frame caption(s) (%d at %.4f)"
                      % (prev, p0, chosen[prev], best[0], best[-1], ids[k], least, score[20], p0))
    # b22: the stare
    win = []
    p = 1.0
    while p <= 5.0:
        trial = dict(chosen)
        trial["b22"] = round(p, 3)
        nar = narration.Narration(shifted(data, trial), fps=F.FPS, film="sixseconds")
        if F._start(nar, "b23")[1] - F._start(nar, "b21")[1] == SC.STARE_FRAMES:
            win.append(round(p, 3))
        p += 0.001
    chosen["b22"] = win[len(win) // 2]
    report.append("b22: %.3f (the stare is %d frames for %.3f .. %.3f)" % (chosen["b22"], SC.STARE_FRAMES, win[0],
                                                                         win[-1]))
    bad, other = bad_for(chosen)
    report.append("after the fit: one-frame captions per sentence %s, other problems %s"
                  % ({ids[k]: v for k, v in sorted(bad.items())}, other))
    return chosen, report


def new_plan(path=None, pauses=None):
    """(Narration, [ShotInfo], stare frames) of the committed voice, or of the json at `path` (unchecked: a listening
    copy) with `pauses` tried."""
    if path is None:
        nar = narration.load("sixseconds", F.NARRATION, fps=F.FPS)
    else:
        with open(path) as f:
            data = json.load(f)
        if pauses:
            data = shifted(data, pauses)
        nar = narration.Narration(data, fps=F.FPS, film="sixseconds")
    rw21 = F._start(nar, "b21")[1]
    rw23 = F._start(nar, "b23")[1]
    stare = rw23 - rw21
    keep = SC.STARE_FRAMES
    try:
        SC.STARE_FRAMES = stare                  # print a plan whose stare is off too (the film asserts 144)
        plan = F.timeline(nar)
    finally:
        SC.STARE_FRAMES = keep
    return nar, plan, stare


def table(path=None, pauses=None):
    """(Narration, rows, stare): per shot old / new frames, the ratio of lengths, its words old -> new (with offsets
    into the shot) and the frames from the end of its sentence's last word to the shot's last frame."""
    nar, plan, stare = new_plan(path, pauses)
    table.plan = plan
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
        rows.append({"shot": r.name, "sequence": r.sequence, "beat": r.beat, "sky": r.sky,
                     "black": list(r.black) if r.black else None,
                     "old": None if not o else [o["frame_start"], o["frame_end"], o["frames"], round(o["seconds"], 2)],
                     "old_black": o.get("black") if o else None,
                     "new": [r.frame_start, r.frame_end, r.frames, round(r.seconds, 2)],
                     "ratio": None if not o else round(r.frames / float(o["frames"]), 2),
                     "spoken_to": last.frame_end, "after_words": r.frame_end - last.frame_end,
                     "words": words})
    return nar, rows, stare


def stare_pauses(path):
    """The b22 pauses (to the millisecond) that make rw21 + rw22 exactly 144 frames on the json at `path`."""
    with open(path) as f:
        data = json.load(f)
    out = []
    p = 1.0
    while p <= 5.0:
        d = shifted(data, {"b22": p})
        nar = narration.Narration(d, fps=F.FPS, film="sixseconds")
        if F._start(nar, "b23")[1] - F._start(nar, "b21")[1] == SC.STARE_FRAMES:
            out.append(round(p, 3))
        p += 0.001
    return out


def main(argv):
    """Print the table (see the module docstring)."""
    path = argv[argv.index("--nar") + 1] if "--nar" in argv else None
    pauses = {}
    for i, a in enumerate(argv):
        if a == "--pause":
            k, v = argv[i + 1].split("=")
            pauses[k] = float(v)
    if "--fit" in argv:
        chosen, report = fit(path, pauses)
        for line in report:
            print(line)
        print("PAUSES: " + " ".join("--pause %s=%s" % (k, v) for k, v in sorted(chosen.items())))
        return 0
    if "--stare" in argv:
        ps = stare_pauses(path or narration.json_path("sixseconds"))
        print("b22 pauses giving a %d-frame stare: %s .. %s (%d values; the middle %.3f)"
              % (SC.STARE_FRAMES, ps[0], ps[-1], len(ps), ps[len(ps) // 2]) if ps else "none in 1-5 s")
        return 0
    nar, rows, stare = table(path, pauses)
    if "--json" in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print("Six Seconds re-voiced%s%s: %d frames = %.2f s (was 1578 = 65.75 s), voice %s x%.2f; stare %d frames%s" % (
        " (LISTENING COPY %s)" % path if path else "", " pauses %s" % pauses if pauses else "", nar.frames,
        nar.duration, nar.voice, nar.tape_speed, stare, "" if stare == SC.STARE_FRAMES else "  NOT 144"))
    for r in rows:
        o = r["old"]
        print("%-14s %-6s %s  ->  %4d-%4d %3d f %.2f s  x%.2f  spoken to %d, %d f after%s" % (
            r["shot"], r["sequence"], "%4d-%4d %3d f %.2f s" % tuple(o) if o else "(new)",
            r["new"][0], r["new"][1], r["new"][2], r["new"][3], r["ratio"] or 0, r["spoken_to"], r["after_words"],
            "  [black %d-%d]" % tuple(r["black"]) if r["black"] else ""))
        print("      " + "  ".join("%s %s->%d(+%d)" % (w["word"], w["old"] if w["old"] else "-", w["new"],
                                                       w["new_offset"]) for w in r["words"]))
    from tools import sixseconds_timeline as TL
    problems, frames = TL.check(nar, table.plan)
    print("caption check (tools.sixseconds_timeline.check): %d captions, shortest %d frames; %s" % (
        len(frames), min(b - a + 1 for _c, a, b in frames), "all checks passed" if not problems else "PROBLEMS:"))
    for p in problems:
        print("   " + p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
