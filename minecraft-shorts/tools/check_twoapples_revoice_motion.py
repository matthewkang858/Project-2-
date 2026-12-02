"""Checker's probe (Two Apples re-voice): how fast each camera move and each tracked figure moves on the screen, frame
by frame, on the NEW (am_adam x1.35) frames. One build of one sky; nothing written but stdout.

    $BPY -m tools.check_twoapples_revoice_motion --sky under --shot tu07_hall --who farmer_tu,fletcher_tu,cleric_tu,dad_tu

Columns per frame f -> f+1: the camera's travel (blocks/s), its turn (degrees/frame), the slide of the static world
at the focus distance through the frame's centre (px/frame at 540 px wide: what the background does), and for every
named cast member the screen motion of its eyes (px/frame, 540x960) and x / y %.
"""
import argparse
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    ap = argparse.ArgumentParser(prog="tools.check_twoapples_revoice_motion")
    ap.add_argument("--sky", required=True)
    ap.add_argument("--shot", action="append", default=[], help="SHOT or SHOT:a-b")
    ap.add_argument("--who", action="append", default=[], help="cast names per --shot (comma list), in order")
    ap.add_argument("--depth", type=float, default=None, help="slide depth (default: the camera's focus distance)")
    args = ap.parse_args(argv)

    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("twoapples", sky=args.sky)
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    words = {}
    nar = ses.result["narration"]
    for w in nar.words:
        words.setdefault(w.frame, []).append(w.caption)

    def cam_state(cam, f):
        scene.frame_set(f)
        m = cam.matrix_world.copy()
        dof = cam.data.dof
        if dof.focus_object is not None:
            fd = (dof.focus_object.matrix_world.translation - m.translation).length
        else:
            fd = dof.focus_distance
        return m, fd

    for i, spec in enumerate(args.shot):
        name, rng = (spec.split(":") + [None])[:2]
        s = shots[name]
        a, b = (s.frame_start, s.frame_end) if not rng else tuple(int(v) for v in rng.split("-"))
        who = [n for n in (args.who[i].split(",") if i < len(args.who) else []) if n]
        cam = s.camera
        scene.camera = cam
        print("\n[motion] %s %d-%d (sky %s) lens %.0f mm" % (name, a, b, args.sky, cam.data.lens))
        prev = None
        peak = dict(speed=0.0, turn=0.0, slide=0.0)
        rows = []
        for f in range(a, b + 1):
            m, fd = cam_state(cam, f)
            eyes = {}
            for n in who:
                c = st.cast.get(n)
                if c is None:
                    continue
                vis = not c.root.hide_render if hasattr(c, "root") else True
                p = Vector(c.eye_point(f))
                co = world_to_camera_view(scene, cam, p)
                eyes[n] = (co.x * 540.0, (1.0 - co.y) * 960.0, co.z, vis, p)
            if prev is not None:
                pm, pfd, peyes = prev
                speed = (m.translation - pm.translation).length * 24.0
                fwd0 = (pm.to_3x3() @ Vector((0, 0, -1))).normalized()
                fwd1 = (m.to_3x3() @ Vector((0, 0, -1))).normalized()
                turn = math.degrees(fwd0.angle(fwd1)) if (fwd0 - fwd1).length > 1e-9 else 0.0
                depth = args.depth or pfd or 3.0
                pt = pm.translation + fwd0 * depth          # the static point at the centre of the previous frame
                co = world_to_camera_view(scene, cam, pt)   # (scene at frame f: the camera of f)
                slide = math.hypot(co.x * 540.0 - 270.0, (1.0 - co.y) * 960.0 - 480.0)
                parts = []
                for n in who:
                    if n in eyes and n in peyes:
                        x1, y1, z1, v1, _p1 = eyes[n]
                        x0, y0, _z0, _v0, _p0 = peyes[n]
                        parts.append("%s %s%5.1f px (x %5.1f y %5.1f)" % (
                            n.split("_")[0][:7], "" if v1 else "H ", math.hypot(x1 - x0, y1 - y0),
                            x1 / 5.4, y1 / 9.6))
                w = ",".join(words.get(f, []))
                rows.append((f, speed, turn, slide, depth, " | ".join(parts), w))
                for k, v in (("speed", speed), ("turn", turn), ("slide", slide)):
                    peak[k] = max(peak[k], v)
            prev = (m, fd, eyes)
        for f, speed, turn, slide, depth, parts, w in rows:
            print("  %4d %-10s cam %5.2f b/s  turn %5.2f deg/f  slide@%.1f %5.1f px/f  %s" % (
                f, w[:10], speed, turn, depth, slide, parts))
        print("[motion] %s PEAK: cam %.2f blocks/s, turn %.2f deg/frame, slide %.1f px/frame" % (
            name, peak["speed"], peak["turn"], peak["slide"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
