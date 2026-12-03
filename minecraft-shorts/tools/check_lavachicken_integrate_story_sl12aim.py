"""Checker probe (integrate pass, story lens): sl12 with its aim held on the drumstick from the first frame.

    nice -n 15 timeout 290 $BPY -m tools.check_lavachicken_integrate_story_sl12aim 790,800 [--raise 0.0]

In memory only (no project file is changed): films.lavachicken_slot._keyed_empty is wrapped so that sl12's "aim"
empty holds a1 (the aim the shot already lands on "Smaller": the drumstick + SL12_HAND_ABOVE, SL12_AIM_X west)
from its first frame instead of sitting on his face until "back" and tilting down to "Smaller". --raise lowers the
held aim by that many blocks more (positive = the frame moves down onto the drumstick, his face rises in frame).
Writes out/test/check_lavachicken_integrate_story_sl12aim_<frame>.png and _zones.png (540x960, 16 samples, 2 threads).
"""
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from films import lavachicken_slot as SL  # noqa: E402

frames = [int(v) for v in sys.argv[1].split(",")]
extra = float(sys.argv[sys.argv.index("--raise") + 1]) if "--raise" in sys.argv else 0.0
_orig = SL._keyed_empty


def _patched(s, what, keys):
    if what == "aim" and s.name == "sl12_back":
        a1 = keys[2][1]
        held = (a1[0], a1[1], a1[2] - extra)
        keys = [(keys[0][0], held), (keys[1][0], held), (keys[2][0], held), keys[3]]
        print("[sl12aim] aim held at %s from %d (was %s until %d)" % (held, keys[0][0], keys[1][1], keys[1][0]))
    return _orig(s, what, keys)


SL._keyed_empty = _patched

import render  # noqa: E402
from PIL import Image  # noqa: E402

from engine import post  # noqa: E402

t = time.time()
ses = render.Session("lavachicken", sky="under")
print("[sl12aim] built in %.1f s" % (time.time() - t))
ses.configure((540, 960), 16, 2, True)
for f in frames:
    path = os.path.join(ROOT, "out", "test", "check_lavachicken_integrate_story_sl12aim_%d.png" % f)
    t = time.time()
    ses.render_frame(f, path)
    with Image.open(path) as im:
        post.draw_zones(im).save(path[:-4] + "_zones.png")
    print("[sl12aim] frame %d -> %s  %.1f s" % (f, path, time.time() - t))
