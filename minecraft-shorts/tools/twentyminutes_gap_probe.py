"""Twenty Minutes, sequence GAP: measure the gap's shots in the BUILT film, frame by frame, without a render (the gap
director's probe; one strict build of the one sky).

    $BPY -m tools.twentyminutes_gap_probe gp13_stairs[:STEP] gp14_gap:2 ...       # default step 4
    $BPY -m tools.twentyminutes_gap_probe gp22_step@1014,1020,1037 --who narrator_gp,steve_gp
    $BPY -m tools.twentyminutes_gap_probe --anchors                                   # the stairs and the gap's places

Per frame and cast member in the shot (st.in_shot): visible or not, eyes x / y (% of the 540x960 frame, y from the
top), the head's box, `off3` = the angle between where the head's nose REALLY points (the evaluated head) and the lens
(0 = facing it; past about 80 a villager's face is a blank box), the feet, and for everybody the whole body's box.
A dropped item in the shot (C.item): shown or hidden, its ground point and where it lands in the frame.
Then the camera's heading / pitch and focus distance, and the places that matter for the gap's shots projected into
the frame: the gap's middle, the plug, the top step (with its state: there / cracking / gone).
Nothing is written. Prefix with `nice -n 12 timeout 290`.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="tools.twentyminutes_gap_probe")
    ap.add_argument("queries", nargs="*", help="SHOT[:STEP] or SHOT@F1,F2,...")
    ap.add_argument("--who", help="cast names (default: everybody in the shot)")
    ap.add_argument("--anchors", action="store_true", help="print the stairs and the gap's places")
    args = ap.parse_args(argv)
    os.environ["TWENTYMINUTES_STRICT"] = "1"

    import bpy  # noqa: F401  (bpy_extras needs bpy imported first)
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("twentyminutes")
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    C = ses.result["context"]
    print("[gp] memo: %s" % {k: v for k, v in C.memo.items() if k.startswith("gp")})
    if args.anchors:
        for i, p in enumerate(C.fm.set["stairs"]):
            print("  stairs[%d] %s" % (i, tuple(round(v, 3) for v in p)))
        for k in ("stairs_foot", "stairs_target", "top_step", "top_step_baby", "one_down", "gap_in", "gap_adult",
                  "gap_side", "gap_down", "gap_target", "bed_side", "mom", "watch_22"):
            print("  %-14s %s yaw %s" % (k, tuple(round(v, 3) for v in C.A[k]), C.yaw(k)))
        print("  top step centre %s" % (tuple(C.P_.top_step.center),))

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, Vector(p))
        return co.x * 100.0, (1.0 - co.y) * 100.0, co.z

    def box(cam, obs):
        pts = []
        for ob in obs:
            for o in [ob] + list(ob.children_recursive):
                if o.type == "MESH" and not o.hide_render:
                    pts += [o.matrix_world @ Vector(cn) for cn in o.bound_box]
        if not pts:
            return None
        pr = [proj(cam, p) for p in pts]
        return (min(p[0] for p in pr), max(p[0] for p in pr), min(p[1] for p in pr), max(p[1] for p in pr))

    def visible(c):
        obs = c.objects() if callable(getattr(c, "objects", None)) else []
        meshes = [o for o in obs if o.type == "MESH"]
        return any(not o.hide_render for o in meshes) if meshes else None

    ts = C.P_.top_step
    marks = {"gap": C.A["gap_target"], "plug": (-18.5, 23.5, 11.5), "step": tuple(ts.center)}
    for q in args.queries:
        frames = None
        if "@" in q:
            name, fl = q.split("@")
            frames = [int(v) for v in fl.split(",")]
        else:
            name, _, step = q.partition(":")
            step = int(step or 4)
        s = shots[name]
        if frames is None:
            frames = list(range(s.frame_start, s.frame_end + 1, step))
            if frames[-1] != s.frame_end:
                frames.append(s.frame_end)
        names = [n.strip() for n in args.who.split(",")] if args.who else sorted(st.in_shot.get(name, ()))
        print("\n[gp] %s %d-%d  cast: %s" % (name, s.frame_start, s.frame_end, ", ".join(names)))
        for f in frames:
            scene.frame_set(f)
            cam = s.camera
            scene.camera = cam
            m = cam.matrix_world
            cp = m.translation.copy()
            d = m.to_3x3() @ Vector((0.0, 0.0, -1.0))
            fd = cam.data.dof.focus_distance if cam.data.dof.focus_object is None else \
                (cam.data.dof.focus_object.matrix_world.translation - cp).length
            mk = []
            for k, p in marks.items():
                x, y, z = proj(cam, p)
                mk.append("%s %.0f/%.0f" % (k, x, y) if z > 0 else "%s behind" % k)
            step_obs = [o for o in (ts.objects() if callable(getattr(ts, "objects", None)) else [])
                        if o.type == "MESH"]
            state = "gone" if step_obs and all(o.hide_render for o in step_obs) else "there"
            print("  f %4d  cam (%.2f, %.2f, %.2f) heading %.1f pitch %+.1f lens %.1f focus %.2f | %s | step %s" % (
                f, cp.x, cp.y, cp.z, math.degrees(math.atan2(d.y, d.x)),
                math.degrees(math.asin(max(-1.0, min(1.0, d.z)))), cam.data.lens, fd, "  ".join(mk), state))
            for n in names:
                c = st.cast.get(n)
                if c is not None and getattr(c, "head", None) is None and hasattr(c, "copies"):   # a dropped item
                    p = c.root.matrix_world.translation
                    shown = any(not o.hide_render for o in c.copies)
                    x, y, z = proj(cam, p)
                    bb = box(cam, list(c.copies))
                    print("      %-14s %s  at (%.2f, %.2f, %.2f)  frame %.0f/%.0f%s%s" % (
                        n, "shown " if shown else "hidden", p.x, p.y, p.z, x, y, "" if z > 0 else " behind",
                        "  box x %.0f..%.0f y %.0f..%.0f" % bb if bb and shown else ""))
                    continue
                if c is None or getattr(c, "head", None) is None or not hasattr(c, "eye_point"):
                    continue
                if not visible(c):
                    print("      %-14s hidden" % n)
                    continue
                eye = Vector(c.eye_point(f))
                x, y, _z = proj(cam, eye)
                hb = box(cam, [c.head])
                bb = box(cam, [c.root])
                hm = c.head.matrix_world
                nose = hm.to_3x3() @ Vector((0.0, -1.0, 0.0))
                to_cam = (cp - hm.translation)
                off3 = math.degrees(nose.angle(to_cam)) if to_cam.length > 1e-6 else 0.0
                p = c.pos_at(f)
                line = "      %-14s eyes %5.1f/%5.1f  head x %5.1f..%5.1f y %5.1f..%5.1f  off3 %5.1f  yaw %6.1f " \
                       "feet (%.2f, %.2f, %.2f) dist %.2f" % (
                           n, x, y, hb[0], hb[1], hb[2], hb[3], off3, math.degrees(c.yaw_at(f)), p.x, p.y, p.z,
                           (eye - cp).length)
                if bb:
                    line += "  body x %.0f..%.0f y %.0f..%.0f" % bb
                print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
