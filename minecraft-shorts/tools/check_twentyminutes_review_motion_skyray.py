"""Motion review probe (read-only): what the camera of a frame sees through given screen points (x, y in % of the
frame, y down): the first camera-visible object along the ray (glass and the pod's panes looked through), up to
5000 blocks; 'SKY' when nothing.

    $BPY -m tools.check_twentyminutes_review_motion_skyray FRAME x,y [x,y ...]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    os.environ["TWENTYMINUTES_STRICT"] = "1"
    import bpy  # noqa: F401  (before mathutils)
    import render
    from tools.twentyminutes_geo import first_hit

    ses = render.Session("twentyminutes")
    scene = ses.scene
    f = int(argv[0])
    scene.frame_set(f)
    cam = scene.camera
    dg = __import__("bpy").context.evaluated_depsgraph_get()
    frame = cam.data.view_frame(scene=scene)        # 4 corners in camera space (tr, br, bl, tl)
    tr, br, bl, tl = frame
    mw = cam.matrix_world
    a = mw.translation.copy()
    print("frame %d camera %s at (%.2f, %.2f, %.2f) lens %.0f" % (f, cam.name, a.x, a.y, a.z, cam.data.lens))
    for pt in argv[1:]:
        x, y = [float(v) / 100.0 for v in pt.split(",")]
        top = tl.lerp(tr, x)
        bot = bl.lerp(br, x)
        p = top.lerp(bot, y)
        w = mw @ p
        d = (w - a).normalized()
        hit = first_hit(scene, dg, a, a + d * 5000.0)
        el = __import__("math").degrees(__import__("math").asin(max(-1, min(1, d.z))))
        print("  %5.1f %5.1f  elevation %5.1f deg  -> %s" % (x * 100, y * 100, el, hit or "SKY"))


if __name__ == "__main__":
    main(sys.argv[1:])
