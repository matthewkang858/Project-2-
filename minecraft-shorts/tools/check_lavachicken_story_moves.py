"""Checker probe: camera motion per frame (position speed in blocks a frame, aim change in degrees a frame) over
chosen shots, from the built film (sky under; the camera keys are the same in both builds).

    $BPY -m tools.check_lavachicken_story_moves SHOT [SHOT ...]
"""
import math
import os
import sys

os.environ.setdefault("LAVACHICKEN_STRICT", "1")
import render  # noqa: E402

ses = render.Session("lavachicken", sky="under")
scene = ses.scene
shots = {x.name: x for x in ses.film.shots}
for name in sys.argv[1:]:
    s = shots[name]
    prev = None
    rows = []
    for f in range(s.frame_start, s.frame_end + 1):
        scene.frame_set(f)
        m = s.camera.matrix_world
        pos = m.translation.copy()
        fwd = (m.to_3x3() @ __import__("mathutils").Vector((0, 0, -1))).normalized()
        if prev is not None:
            dp = (pos - prev[0]).length
            da = math.degrees(fwd.angle(prev[1])) if fwd.dot(prev[1]) < 1 else 0.0
            rows.append((f, pos.z, dp, da))
        prev = (pos, fwd)
    lens = s.camera.data.lens
    print("[moves] %s %d-%d lens %.0f mm: frame z  speed(blocks/f)  aim(deg/f)" % (name, s.frame_start, s.frame_end,
                                                                                lens))
    step = max(1, len(rows) // 16)
    for r in rows[::step] + [rows[-1]]:
        print("   %4d  z %6.2f  %.3f  %.2f" % r)
    print("   max speed %.3f blocks/f at %d, max aim %.2f deg/f at %d" % (
        max(r[2] for r in rows), max(rows, key=lambda r: r[2])[0], max(r[3] for r in rows),
        max(rows, key=lambda r: r[3])[0]))
