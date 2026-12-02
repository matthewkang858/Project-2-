"""The Crammys: print the shot plan with its frames and words, and prove the captions (no scene is built).

    $BPY -m tools.crammys_timeline            # the table
    $BPY -m tools.crammys_timeline --json     # the same as JSON (for the orchestrator)
    $BPY -m tools.crammys_timeline --check    # captions: every word once, none across a cut, none too short; exit 1 if not
(run with the Blender python: films/crammys.py imports the engine)

The captions checked are the film's own (films/crammys.py caption_plan: the narrator's rules, a short word's early
start carried one caption further back; the client's fast narrator left six one-frame captions with the engine's
own). A caption on screen for ONE frame is a problem unless no placement under the narrator's rules (never late, at
most one frame early, never across a cut) has fewer: proved here by trying every placement of each run of touching
captions (fewest_short), independently of caption_plan's own search (tools/twentyminutes_timeline.py's proof).
"""
import itertools
import json
import math
import sys

from engine import narration
from films import crammys

EPS = narration.EPS


def rows():
    """(Narration, [ShotInfo]) of the committed voice."""
    nar = narration.load("crammys", crammys.NARRATION, fps=crammys.FPS)
    return nar, crammys.timeline(nar)


def natural_spans(nar, cuts):
    """[(caption, first index, end index)] by the strict rule (every word on its own frame, engine.narration)."""
    fps = float(nar.fps)
    return [(c, int(round(t0 * fps + 0.25)), int(round(t1 * fps + 0.25)))
            for c, t0, t1 in nar.captions(cuts=cuts, min_frames=1)]


def fewest_short(nar, cuts):
    """The fewest one-frame captions any placement under the narrator's rules can have, by trying EVERY placement
    (each caption on its frame or one frame early, not onto the shot before) of each run of touching captions:
    an exhaustive proof, independent of caption_plan's dynamic programming."""
    nat = natural_spans(nar, cuts)
    cut0 = sorted(int(c) - 1 for c in cuts)
    runs, run = [], [0]
    for i in range(1, len(nat)):
        if nat[i - 1][2] == nat[i][1] and nat[i][1] not in cut0:       # touching, no cut between
            run.append(i)
        else:
            runs.append(run)
            run = [i]
    runs.append(run)
    total = 0
    for run in runs:
        best = None
        for shifts in itertools.product((0, 1), repeat=len(run)):
            ok, short = True, 0
            for j, i in enumerate(run):
                c, k0, k1 = nat[i]
                a = k0 - shifts[j]
                floor = max([0] + [x for x in cut0 if x <= k0])
                prev_end = nat[i - 1][2] if i else 0
                if shifts[j] and (a < floor or (j == 0 and a < prev_end)):
                    ok = False                                          # (a run's first caption follows a blank or a
                    break                                               #  cut: moving it up needs a free frame)
                b = min(k1, nat[run[j + 1]][1] - shifts[j + 1]) if j + 1 < len(run) else k1
                if b <= a:
                    ok = False
                    break
                short += b - a < 2
            if ok and (best is None or short < best):
                best = short
        total += best
    return total


def check(nar, plan):
    """The film's caption list (build()'s: crammys.captions) against the cuts and the narrator's rules; returns a
    list of problems (empty = all good), the captions in frame numbers and the one-frame ones."""
    cuts = crammys.caption_cuts(nar, plan)          # the plan's cuts and every sentence's own cut
    fps = float(nar.fps)
    caps = crammys.captions(nar, cuts)
    frames = [(c, int(math.ceil(t0 * fps - EPS)) + 1, int(math.ceil(t1 * fps - EPS))) for c, t0, t1 in caps]
    problems = []
    cut_set = set(cuts)
    shown = [w for w in nar.words if w.caption]
    if len(frames) != len(shown):
        problems.append("captions %d, words %d" % (len(frames), len(shown)))
    for (cap, a, b), w in zip(frames, shown):
        if cap != w.caption:
            problems.append("caption %r is not word %r" % (cap, w.caption))
        if not (w.frame - 1 <= a <= w.frame):
            problems.append("caption %r appears on %d, not on or one frame before its word's frame %d" % (cap, a, w.frame))
        if any(a < c <= b for c in cut_set):
            problems.append("caption %r (%d-%d) is on across a cut" % (cap, a, b))
        row = next(r for r in plan if r.frame_start <= w.frame <= r.frame_end)
        if a < row.frame_start or b > row.frame_end:
            problems.append("caption %r (%d-%d) leaves its shot %s (%d-%d)" % (cap, a, b, row.name, row.frame_start, row.frame_end))
        butts = w.index + 1 < len(nar.words) and nar.words[w.index + 1].frame == row.frame_end + 1
        if w.frame_end > row.frame_end + (1 if butts else 0):       # (running speech: a word may end inside the
            problems.append("word %r is still spoken on %d, after the end of %s (%d)" % (w.text, w.frame_end, row.name, row.frame_end))   # frame the next word, and the next shot, starts in)
    for (c0, a0, b0), (c1, a1, b1) in zip(frames, frames[1:]):
        if a1 <= b0:
            problems.append("captions %r and %r overlap (%d-%d, %d-%d)" % (c0, c1, a0, b0, a1, b1))
    shorts = [(c, a, b) for c, a, b in frames if b - a + 1 < 2]
    least = fewest_short(nar, cuts)
    if len(shorts) > least:
        problems.append("%d captions are on for one frame, %d would do under the narrator's rules: %s"
                        % (len(shorts), least, ", ".join("%r %d" % (c, a) for c, a, _b in shorts)))
    if plan[-1].frame_end != nar.frames:
        problems.append("the plan ends on %d, the narration on %d" % (plan[-1].frame_end, nar.frames))
    try:
        narration.prove(nar, cuts=cuts)
    except AssertionError as e:
        problems.append("narration.prove: %s" % e)
    return problems, frames, shorts


def main(argv):
    """Print the plan (see the module docstring)."""
    nar, plan = rows()
    if "--json" in argv:
        print(json.dumps([dict(shot=r.name, beat=r.beat, beats=list(r.beats), sequence=r.sequence, sky=r.sky, sky_change=r.change,
                               sky_after=r.sky_after, dip=r.dip, frame_start=r.frame_start, frame_end=r.frame_end,
                               frames=r.frames, seconds=round(r.seconds, 3), words=r.words) for r in plan], indent=1))
        return 0
    print("The Crammys: %d frames = %.2f s, %d shots, %d words" % (nar.frames, nar.duration, len(plan), len(nar.words)))
    for r in plan:
        note = ""
        if r.change is not None:
            note = "   [night %d-%d, %s from %d = %d frames]" % (r.frame_start, r.change - 1, r.sky_after, r.change,
                                                              r.frame_end - r.change + 1)
        if r.dip:
            note += "   [dip to black on %d]" % r.frame_start
        beats = "+".join(str(b) for b in r.beats)
        print("%-19s beat %-6s %-8s %-5s %4d-%4d  %3d f  %.2f s%s" % (
            r.name, beats, r.sequence, r.sky, r.frame_start, r.frame_end, r.frames, r.seconds, note))
        print("      " + "  ".join("%s %d" % (w, f) for w, f in r.words))
    problems, frames, shorts = check(nar, plan)
    short = min(b - a + 1 for _c, a, b in frames)
    print("captions: %d words, shortest on screen %d frames%s; %s" % (
        len(frames), short, (" (%d on for one frame, the fewest possible under the narrator's rules: %s)"
                             % (len(shorts), ", ".join("%r %d" % (c, a) for c, a, _b in shorts))) if shorts else "",
        "all checks passed" if not problems else "PROBLEMS:"))
    for p in problems:
        print("   " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
