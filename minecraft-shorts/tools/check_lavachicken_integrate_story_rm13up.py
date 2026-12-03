"""Checker probe (integrate pass, story lens): rm13 with its head lift (RM13_LOOK_UP) started earlier and faster.

    nice -n 15 timeout 290 $BPY -m tools.check_lavachicken_integrate_story_rm13up 872,875 [--up D,E]

In memory only (no project file is changed): films.lavachicken_room.RM13_LOOK_UP's (delay, ease) are replaced by
D,E (default 1,4: from 872 over 4 frames, so the face is up by 'farmer' 875); the target look is unchanged.
Writes out/test/check_lavachicken_integrate_story_rm13up_<frame>.png and _zones.png (540x960, 16 samples, 2 threads).
"""
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from films import lavachicken_room as RM  # noqa: E402

frames = [int(v) for v in sys.argv[1].split(",")]
d, e = (1, 4)
if "--up" in sys.argv:
    d, e = (int(v) for v in sys.argv[sys.argv.index("--up") + 1].split(","))
RM.RM13_LOOK_UP = (d, e, RM.RM13_LOOK_UP[2])
print("[rm13up] RM13_LOOK_UP =", RM.RM13_LOOK_UP)

import render  # noqa: E402
from PIL import Image  # noqa: E402

from engine import post  # noqa: E402

ses = render.Session("lavachicken", sky="under")
ses.configure((540, 960), 16, 2, True)
for f in frames:
    path = os.path.join(ROOT, "out", "test", "check_lavachicken_integrate_story_rm13up_%d.png" % f)
    t = time.time()
    ses.render_frame(f, path)
    with Image.open(path) as im:
        post.draw_zones(im).save(path[:-4] + "_zones.png")
    print("[rm13up] frame %d -> %s  %.1f s" % (f, path, time.time() - t))
