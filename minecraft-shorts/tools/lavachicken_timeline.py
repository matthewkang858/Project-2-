"""Lava Chicken: print the shot plan with its frames and words, and prove the captions (no scene is built).

    $BPY -m tools.lavachicken_timeline            # the table
    $BPY -m tools.lavachicken_timeline --json     # the same as JSON (for the orchestrator)
    $BPY -m tools.lavachicken_timeline --check    # captions: every word once, none across a cut, none too short, and
                                                  # engine.narration.prove on the shots; exit 1 if not
    $BPY -m tools.lavachicken_timeline --docs     # every shot function's docstring against the plan: its "frames A-B
                                                  # (N f, S s)", its "Words:" list and every '"word" NNN' it quotes;
                                                  # exit 1 on a mismatch (run it after any re-speak)
(run with the Blender python: films/lavachicken.py imports the engine)
"""
import json
import sys

from engine import narration
from films import lavachicken as film


def rows():
    """(Narration, [ShotInfo]) of the committed voice."""
    nar = narration.load("lavachicken", film.NARRATION, fps=film.FPS)
    return nar, film.timeline(nar)


def check(nar, plan):
    """The caption list against the cuts; returns a list of problems (empty = all good)."""
    cuts = [r.frame_start for r in plan[1:]]
    frames = nar.caption_frames(cuts=cuts)
    problems = []
    shown = [w for w in nar.words if w.caption]
    if len(frames) != len(shown):
        problems.append("captions %d, words %d" % (len(frames), len(shown)))
    for (cap, a, b), w in zip(frames, shown):
        if cap != w.caption:
            problems.append("caption %r is not word %r" % (cap, w.caption))
        if b - a + 1 < 2:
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
        narration.prove(by_shot(nar, plan), cuts=cuts)
    except AssertionError as e:
        problems.append("narration.prove: %s" % e)
    return problems, frames


def by_shot(nar, plan):
    """The same narration with its words grouped into one 'sentence' per SHOT: engine.narration.prove takes every
    sentence start for a cut (true of The Hello, one sentence per shot), and this film has shots of several
    sentences (fa02_barn, fa03_under, ...) and a cut inside one (nu05_pop). The words, their times and therefore the
    captions are exactly the film's; only the grouping that prove() reads its cuts from follows the plan.
    A cut in RUNNING SPEECH (nu05_pop: "a machine | throws", the last sound of "machine" in the cut's own frame,
    which shows "throws": nar.cut_before's own choice) stays inside its group (prove() would call it a cut inside a
    word); check() above proves that case: the word before ends in the frame the next word and the next shot start
    in, and its caption ends at the cut."""
    groups = []                                           # [(first row, last row)] of the plan
    for i, r in enumerate(plan):
        first = [w for w in nar.words if r.frame_start <= w.frame <= r.frame_end]
        running = (i and first and first[0].index and nar.words[first[0].index - 1].frame_end >= r.frame_start)
        if running:
            groups[-1] = (groups[-1][0], i)
        else:
            groups.append((i, i))
    words = []
    for w in nar.words:
        k = next(g for g, (a, b) in enumerate(groups) if plan[a].frame_start <= w.frame <= plan[b].frame_end)
        words.append({"text": w.text, "caption": w.caption, "start": w.start, "end": w.end, "sentence": k,
                      "estimated": w.estimated, "source": w.source})
    sentences = [{"id": plan[a].name, "text": " ".join(w.text for w in nar.words
                                                       if plan[a].frame_start <= w.frame <= plan[b].frame_end)}
                 for a, b in groups]
    data = {"film": nar.film, "duration": nar.duration, "voice": nar.voice, "speed": nar.speed,
            "tape_speed": nar.tape_speed, "timing": nar.timing, "words": words, "sentences": sentences}
    out = narration.Narration(data, fps=nar.fps, film=nar.film)
    for s, (a, _b) in zip(out.sentences, groups):
        assert s.cut == plan[a].frame_start, "shot %s: its words would cut on %d, the plan on %d" % (
            plan[a].name, s.cut, plan[a].frame_start)
    return out


def docs(plan):
    """The sequence files' shot docstrings against the plan: [problem]."""
    import importlib
    import re
    problems = []
    for r in plan:
        mod = importlib.import_module(film.SEQUENCE_FILES[r.sequence])
        doc = " ".join((getattr(mod, r.name).__doc__ or "").split())
        m = re.search(r"frames (\d+)-(\d+) \((\d+) f, ([\d.]+) s", doc)
        want = (r.frame_start, r.frame_end, r.frames, "%.2f" % r.seconds)
        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)) != want:
            problems.append("%s: header says %s, the plan %d-%d (%d f, %s s)" % (r.name, m.group(0) if m else "nothing",
                                                                                 *want))
        m = re.search(r"Words: (.*)", doc)
        said = []
        if m:
            text = re.sub(r"\([^()]*\)", "", m.group(1))            # "(to about 53)", "(the line at speed 0.9 ...)"
            text = re.split(r"\. (?=[A-Z])|; ", text)[0]             # to the end of the Words sentence
            said = [(w, int(f)) for w, f in re.findall(r"([\w']+) (\d+)", text)]
        if [(w.strip('.,"'), f) for w, f in r.words] != said:
            problems.append("%s: Words line %s, the plan %s" % (r.name, said, [(w, f) for w, f in r.words]))
        frames = {}
        for w, f in r.words:
            frames.setdefault(w.strip('.,"').lower(), []).append(f)
        for w, f in re.findall(r'"([\w\']+)" (\d+)', doc):
            if w.lower() in frames and int(f) not in frames[w.lower()]:
                problems.append('%s: quotes "%s" %s, the plan %s' % (r.name, w, f, frames[w.lower()]))
    return problems


def main(argv):
    """Print the plan (see the module docstring)."""
    nar, plan = rows()
    if "--docs" in argv:
        problems = docs(plan)
        for p in problems:
            print(p)
        print("docstrings: %d shots, %s" % (len(plan), "all agree with the plan" if not problems else
                                            "%d PROBLEMS" % len(problems)))
        return 1 if problems else 0
    if "--json" in argv:
        print(json.dumps([dict(shot=r.name, beat=r.beat, sequence=r.sequence, sky=r.sky, sky_change=r.change,
                               sky_after=r.sky_after, dip=r.dip, frame_start=r.frame_start, frame_end=r.frame_end,
                               frames=r.frames, seconds=round(r.seconds, 3), words=r.words) for r in plan], indent=1))
        return 0
    print("Lava Chicken: %d frames = %.2f s, %d shots, %d words" % (nar.frames, nar.duration, len(plan), len(nar.words)))
    for r in plan:
        note = ""
        if r.change is not None:
            note = "   [%s %d-%d, %s from %d = %d frames]" % (r.sky, r.frame_start, r.change - 1, r.sky_after, r.change,
                                                              r.frame_end - r.change + 1)
        if r.dip:
            note += "   [dip to black on %d]" % r.frame_start
        print("%-14s beat %2d  %-10s %-6s  %4d-%4d  %3d f  %.2f s%s" % (r.name, r.beat, r.sequence, r.sky, r.frame_start,
                                                                       r.frame_end, r.frames, r.seconds, note))
        print("      " + "  ".join("%s %d" % (w, f) for w, f in r.words))
    problems, frames = check(nar, plan)
    short = min(b - a + 1 for _c, a, b in frames)
    print("captions: %d words, shortest on screen %d frames; %s" % (len(frames), short,
                                                                   "all checks passed" if not problems else "PROBLEMS:"))
    for p in problems:
        print("   " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
