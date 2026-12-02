"""Independent checker's probe (The Crammys re-voice): build()'s captions against the narrator's rules, computed
here from the narration json and the shot plan alone (no scene). Prints stdout only.

    $BPY -m tools.check_crammys_revoice_captions
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main():
    import bpy  # noqa: F401
    from engine import narration
    from films import crammys as F
    nar = narration.load("films.crammys", F.NARRATION, fps=F.FPS)
    rows = F.timeline(nar)
    cuts = F.caption_cuts(nar, rows)
    plan = F.caption_plan(nar, cuts)
    caps = F.captions(nar, cuts)
    words = nar.words
    assert len(plan) == len(words) == len(caps), (len(plan), len(words), len(caps))
    cut0 = sorted(int(c) - 1 for c in cuts)                       # 0-based first frames of a new caption span
    bad, early, short = [], 0, []
    for i, ((c, a, b), w) in enumerate(zip(plan, words)):
        k = w.frame - 1                                           # 0-based frame the word is heard on
        if c != w.caption:
            bad.append((i, "text", c, w.caption))
        if a > k:
            bad.append((i, "late", c, a, k))
        if a < k - 1:
            bad.append((i, "more than one frame early", c, a, k))
        if a < k:
            early += 1
        if b - a < 2:
            short.append((c, a + 1, b - a))
        for cf in cut0:                                           # never across a cut (a caption ends at it)
            if a < cf < b:
                bad.append((i, "across cut", c, a, b, cf + 1))
        if i + 1 < len(plan) and b > plan[i + 1][1]:
            bad.append((i, "overlaps next", c, b, plan[i + 1][1]))
        if b <= a:
            bad.append((i, "empty", c))
    # build()'s seconds map back to the same frames (the engine's own rounding)
    for (c, t0, t1), (_c, a, b) in zip(caps, plan):
        if int(round(t0 * F.FPS + 0.25)) != a or int(round(t1 * F.FPS + 0.25)) != b:
            bad.append(("seconds", c, t0, t1, a, b))
    print("captions %d, starting one frame early %d, under 2 frames %s" % (len(plan), early, short))
    print("rule breaks:", bad if bad else "none")
    gaps = [(plan[i][0], plan[i][2] + 1, plan[i + 1][1] + 1) for i in range(len(plan) - 1)
            if plan[i + 1][1] > plan[i][2] and nar.words[i + 1].sentence == nar.words[i].sentence]
    print("gaps inside a sentence (caption off between two words):", gaps[:20])


if __name__ == "__main__":
    main()
