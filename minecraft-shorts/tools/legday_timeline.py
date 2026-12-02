"""Leg Day: print the shot plan with its frames and words, and prove the captions (no scene is built).

    $BPY -m tools.legday_timeline            # the table
    $BPY -m tools.legday_timeline --json     # the same as JSON (for the orchestrator)
    $BPY -m tools.legday_timeline --check    # captions: every word once, none across a cut, none too short; exit 1 if not
(run with the Blender python: films/legday.py imports the engine)

ONE-FRAME CAPTIONS (the client's fast narrator, Dec 2): engine.narration captions() gives a caption spoken in under
two frames a frame more (it starts one frame sooner), but three short words a frame apart ("and a cow": 168, 169,
170) leave one of the first two a single frame under any placement the narrator's rules allow (never late, at most
one frame early, never across a cut). unavoidable_short() proves that by trying every placement of each run of
touching captions; such a caption is printed, not counted as a problem. Any one-frame caption beyond its run's
proven minimum is a problem (exit 1).
"""
import json
import sys

from engine import narration
from films import legday


def rows():
    """(Narration, [ShotInfo]) of the committed voice."""
    nar = narration.load("legday", legday.NARRATION, fps=legday.FPS)
    return nar, legday.timeline(nar)


def unavoidable_short(nar, cuts):
    """The caption indices whose ONE frame on screen no placement under the narrator's rules can avoid (engine.
    narration RULES: a caption is never late and at most one frame early, never across a cut; it stays until the
    next one appears). Exhaustive over every run of touching captions (each caption on its own frame or one frame
    sooner), independent of engine.narration captions()' own min_frames pass: {index: (its run's first index, the
    fewest one-frame captions of that run)}. With the client's fast narrator three short words can follow one
    another a frame apart ("and a cow": 168, 169, 170): one of the first two then has a single frame whatever is
    done."""
    fps = float(nar.fps)
    natural = [(c, int(round(t0 * fps + 0.25)), int(round(t1 * fps + 0.25)))
               for c, t0, t1 in nar.captions(cuts=cuts, min_frames=1)]           # 0-based [k0, k1)
    cut0 = sorted(int(c) - 1 for c in cuts)
    floor = [max([0] + [c for c in cut0 if c <= k0]) for _c, k0, _k1 in natural]
    runs, run = [], [0]
    for i in range(1, len(natural)):
        if natural[i - 1][2] == natural[i][1]:
            run.append(i)
        else:
            runs.append(run)
            run = [i]
    runs.append(run)
    out = {}
    for run in runs:
        if all(natural[i][2] - natural[i][1] >= 2 for i in run) or len(run) > 16:
            continue
        best = None
        for mask in range(1 << len(run)):
            d = [(mask >> j) & 1 for j in range(len(run))]
            if any(d[j] and natural[i][1] - 1 < floor[i] for j, i in enumerate(run)):
                continue
            short = 0
            for j, i in enumerate(run):
                a = natural[i][1] - d[j]
                b = natural[i][2] - (d[j + 1] if j + 1 < len(run) else 0)
                short += (b - a) < 2
            best = short if best is None else min(best, short)
        if best:
            for i in run:
                out[i] = (run[0], best)
    return out


def check(nar, plan):
    """The caption list against the cuts; returns a list of problems (empty = all good)."""
    cuts = legday.caption_cuts(nar, plan)          # the plan's cuts and every sentence's own cut
    frames = nar.caption_frames(cuts=cuts)
    problems = []
    shown = [w for w in nar.words if w.caption]
    if len(frames) != len(shown):
        problems.append("captions %d, words %d" % (len(frames), len(shown)))
    forced = unavoidable_short(nar, cuts)
    short_runs = {}                                     # run -> its one-frame captions (a run no rule can avoid it in)
    for k, (cap, a, b) in enumerate(frames):
        if b - a + 1 < 2:
            short_runs.setdefault(forced.get(k, (None, 0)), []).append(k)
    for (cap, a, b), w in zip(frames, shown):
        if cap != w.caption:
            problems.append("caption %r is not word %r" % (cap, w.caption))
    for (run, need), ks in short_runs.items():
        for k in ks[need:]:                             # more one-frame captions in a run than its proven minimum
            cap, a, b = frames[k]
            problems.append("caption %r is on for %d frame(s) (%d-%d)" % (cap, b - a + 1, a, b))
        row = next(r for r in plan if r.frame_start <= w.frame <= r.frame_end)
        if a < row.frame_start or b > row.frame_end:
            problems.append("caption %r (%d-%d) leaves its shot %s (%d-%d)" % (cap, a, b, row.name, row.frame_start, row.frame_end))
        butts = w.index + 1 < len(nar.words) and nar.words[w.index + 1].frame == row.frame_end + 1
        if w.frame_end > row.frame_end + (1 if butts else 0):       # (running speech: a word may end inside the
            problems.append("word %r is still spoken on %d, after the end of %s (%d)" % (w.text, w.frame_end, row.name, row.frame_end))   # frame the next word, and the next shot, starts in)
        if a > w.frame:
            problems.append("caption %r appears on %d, after its word starts (%d)" % (cap, a, w.frame))
    for (c0, a0, b0), (c1, a1, b1) in zip(frames, frames[1:]):
        if a1 <= b0:
            problems.append("captions %r and %r overlap (%d-%d, %d-%d)" % (c0, c1, a0, b0, a1, b1))
    if plan[-1].frame_end != nar.frames:
        problems.append("the plan ends on %d, the narration on %d" % (plan[-1].frame_end, nar.frames))
    try:
        narration.prove(nar, cuts=cuts)
    except AssertionError as e:
        problems.append("narration.prove: %s" % e)
    return problems, frames


def main(argv):
    """Print the plan (see the module docstring)."""
    nar, plan = rows()
    if "--json" in argv:
        print(json.dumps([dict(shot=r.name, beat=r.beat, beats=list(r.beats), shelf=r.shelf, sequence=r.sequence, sky=r.sky, sky_change=r.change,
                               sky_after=r.sky_after, dip=r.dip, frame_start=r.frame_start, frame_end=r.frame_end,
                               frames=r.frames, seconds=round(r.seconds, 3), words=r.words) for r in plan], indent=1))
        return 0
    print("Leg Day: %d frames = %.2f s, %d shots, %d words" % (nar.frames, nar.duration, len(plan), len(nar.words)))
    for r in plan:
        note = ""
        if r.change is not None:
            note = "   [night %d-%d, %s from %d = %d frames]" % (r.frame_start, r.change - 1, r.sky_after, r.change,
                                                              r.frame_end - r.change + 1)
        if r.dip:
            note += "   [dip to black on %d]" % r.frame_start
        beats = "+".join(str(b) for b in r.beats)
        print("%-15s beat %-4s %-7s %-5s %4d-%4d  %3d f  %.2f s  shelf %-11s%s" % (
            r.name, beats, r.sequence, r.sky, r.frame_start, r.frame_end, r.frames, r.seconds, r.shelf, note))
        print("      " + "  ".join("%s %d" % (w, f) for w, f in r.words))
    problems, frames = check(nar, plan)
    short = min(b - a + 1 for _c, a, b in frames)
    ones = ["%r %d" % (c, a) for c, a, b in frames if b == a]
    print("captions: %d words, shortest on screen %d frames%s; %s" % (
        len(frames), short, (" (one frame, unavoidable under the narrator's rules: %s)" % ", ".join(ones)) if ones
        and not problems else "", "all checks passed" if not problems else "PROBLEMS:"))
    for p in problems:
        print("   " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
