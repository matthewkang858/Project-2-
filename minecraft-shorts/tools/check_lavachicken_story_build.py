"""Checker probe (story angle): build the film strictly with one sky through render.Session and compare its real
shot table, captions, dips, sky marks and sign keys with the plan (films/lavachicken.py timeline) and the voice.

    LAVACHICKEN_STRICT=1 $BPY -m tools.check_lavachicken_story_build [sky]
"""
import math
import os
import sys
import time

os.environ.setdefault("LAVACHICKEN_STRICT", "1")
sky = sys.argv[1] if len(sys.argv) > 1 else "under"

import render  # noqa: E402
from films import lavachicken as LCF  # noqa: E402

t = time.time()
ses = render.Session("lavachicken", sky=sky)
print("[check] built %s in %.1f s" % (sky, time.time() - t))
res = ses.result
nar, st, C, film = res["narration"], res["stage"], res["context"], res["film"]
rows = LCF.timeline(nar)
bad = 0
for r, s in zip(rows, film.shots):
    ok = (r.name, r.frame_start, r.frame_end) == (s.name, s.frame_start, s.frame_end)
    if not ok:
        bad += 1
    print("%-14s plan %4d-%4d  film %4d-%4d  sky@start %-6s %s cast: %s" % (
        r.name, r.frame_start, r.frame_end, s.frame_start, s.frame_end, st.sky_at(s.frame_start),
        "" if ok else "MISMATCH", ", ".join(sorted(st.in_shot.get(s.name, ())))))
print("[check] shots %d, mismatches %d, last frame %d, nar.frames %d, scene %d-%d" % (
    len(film.shots), bad, film.shots[-1].frame_end, nar.frames, ses.scene.frame_start, ses.scene.frame_end))
print("[check] sky marks:", [(f, st.sky_at(f)) for f in (1, 133, 167, 168, 194, 195, 303, 304, 1304)])
print("[check] fades (dips):", [(round(a * 24 + 1, 2), round(b * 24 + 1, 2), g0, g1) for a, b, g0, g1 in st.fades])

# captions as the encoder shows them, against the cuts
cuts = [s.frame_start for s in film.shots]
fps = float(nar.fps)
caps = res["captions"]
frames = [(c, int(math.ceil(a * fps - 1e-6)) + 1, int(math.ceil(b * fps - 1e-6))) for c, a, b in caps]
print("[check] captions %d (words %d)" % (len(frames), len(nar.words)))
straddle = [(c, a, b) for c, a, b in frames for k in cuts[1:] if a < k <= b]
print("[check] captions straddling a cut:", straddle)
short = [(c, a, b) for c, a, b in frames if b - a + 1 < 2]
print("[check] captions under 2 frames:", short)
# caption vs voice: caption first frame minus the word's frame
early = [(w.caption, w.frame, a) for w, (c, a, b) in zip([w for w in nar.words if w.caption], frames) if a != w.frame]
print("[check] captions not on their word's frame (word, word frame, caption frame):", early)
# who speaks across each cut: the last word before and first word after, with times
for k in cuts[1:]:
    t_cut = (k - 1) / fps
    before = [w for w in nar.words if w.start < t_cut]
    after = [w for w in nar.words if w.start >= t_cut]
    wb, wa = before[-1], after[0]
    print("  cut %4d (%.3f s): '%s' ends %.3f (%+.0f ms) | '%s' starts %.3f (%+.0f ms)" % (
        k, t_cut, wb.caption, wb.end, 1000 * (wb.end - t_cut), wa.caption, wa.start, 1000 * (wa.start - t_cut)))
# the sign: hide_render of its words over time
sign = C.ck.sign
objs = sign if isinstance(sign, (list, tuple)) else [sign]
for o in objs[:3]:
    vals = []
    for f in (1, 168, 326, 640, 1051, 1052, 1076, 1116, 1304):
        ses.scene.frame_set(f)
        vals.append((f, bool(o.hide_render)))
    print("[check] sign object %s hide_render:" % getattr(o, "name", o), vals)
print("[check] eat frame", C.eat_frame, "crumbs", None if C._crumbs is None else
      (len(C._crumbs), C._crumbs[0].frame, C._crumbs[-1].frame))
print("[check] music", LCF.MUSIC, "b20 cut", nar.sentence("b20").cut, "= %.3f s" % ((nar.sentence("b20").cut - 1) / fps))
print("[check] scene res", ses.scene.render.resolution_x, ses.scene.render.resolution_y, "samples",
      ses.scene.cycles.samples)
