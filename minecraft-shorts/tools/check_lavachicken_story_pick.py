"""Checker probe: which object is at a frame position of a shot (ray cast from the shot's camera).

    $BPY -m tools.check_lavachicken_story_pick SHOT FRAME X% Y% [X% Y% ...]   (y from the top)
"""
import os
import sys

os.environ.setdefault("LAVACHICKEN_STRICT", "1")
import render  # noqa: E402

shot, frame = sys.argv[1], int(sys.argv[2])
pts = [(float(a), float(b)) for a, b in zip(sys.argv[3::2], sys.argv[4::2])]
ses = render.Session("lavachicken", sky="under")
scene = ses.scene
s = {x.name: x for x in ses.film.shots}[shot]
scene.frame_set(frame)
cam = s.camera
scene.camera = cam
dg = ses.bpy.context.evaluated_depsgraph_get()
frame_pts = cam.data.view_frame(scene=scene)            # camera-space corners: tr, br, bl, tl
tr, br, bl, tl = frame_pts
mw = cam.matrix_world
origin = mw.translation
for xp, yp in pts:
    u, v = xp / 100.0, yp / 100.0
    top = tl.lerp(tr, u)
    bot = bl.lerp(br, u)
    p = top.lerp(bot, v)
    d = (mw.to_3x3() @ p).normalized()
    o = origin.copy()
    names = []
    for _ in range(8):
        hit, loc, _n, _i, ob, _m = scene.ray_cast(dg, o, d, distance=50.0)
        if not hit:
            break
        orig = ob.original if hasattr(ob, "original") else ob
        names.append("%s%s@%.2f (%.2f, %.2f, %.2f)" % (orig.name, " [hidden]" if orig.hide_render else "",
                                                       (loc - origin).length, loc.x, loc.y, loc.z))
        if not orig.hide_render and orig.visible_camera and "glass" not in orig.name:
            break
        o = loc + d * 0.01
    print("[pick] %s@%d (%.0f%%, %.0f%%): %s" % (shot, frame, xp, yp, " -> ".join(names) or "nothing"))
