"""Twenty Minutes, sequence CELL: measure the cell's shots in the BUILT film, frame by frame, without a render (the
cell director's probe; one strict build of the one sky).

    $BPY -m tools.twentyminutes_cell_probe ce06_bed[:STEP] ce07_reach:2 ...     # default step 4
    $BPY -m tools.twentyminutes_cell_probe ce06_bed@263,275,287,296,312          # chosen frames

Per frame: the camera (heading ccw from east / pitch, the pan since the frame before in degrees and in % of the
frame's width, the focus distance), then per cast member in the shot (st.in_shot): eyes x / y and the head's box (%
of the 540x960 frame, y from the top: safe area x 8-82, y 14-60; the caption band y 62-72), `off3` = degrees between
where the head's nose REALLY points and the lens, `zomb` = degrees between where it points and the zombie's eyes
(C.zombie_eye: Mom's head is on it in every frame), and for the zombie its arms' box. ce06 adds the red bed's box
(Mom's bed: x -21..-20, y 21..23) and the cell's window (x -18, y 19..20, z 11..12). Nothing is written. Prefix with
`nice -n 12 timeout 290`. CE_LOOSE=1 builds without TWENTYMINUTES_STRICT (another director's file that is mid-edit
then gets its stand-in: scouting only; the hand-in numbers come from a strict build).
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="tools.twentyminutes_cell_probe")
    ap.add_argument("queries", nargs="+", help="SHOT[:STEP] or SHOT@F1,F2,...")
    args = ap.parse_args(argv)
    if os.environ.get("CE_LOOSE") != "1":
        os.environ["TWENTYMINUTES_STRICT"] = "1"

    import bpy  # noqa: F401  (bpy_extras needs it imported first)
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("twentyminutes")
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    C = ses.result["context"]
    zeye = Vector(C.zombie_eye)

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, Vector(p))
        return co.x * 100.0, (1.0 - co.y) * 100.0, co.z

    def box_pts(cam, pts):
        pr = [proj(cam, p) for p in pts]
        pr = [p for p in pr if p[2] > 0]
        if not pr:
            return None
        return (min(p[0] for p in pr), max(p[0] for p in pr), min(p[1] for p in pr), max(p[1] for p in pr))

    def box(cam, obs):
        pts = []
        for ob in obs:
            for o in [ob] + list(ob.children_recursive):
                if o.type == "MESH" and not o.hide_render:
                    pts += [o.matrix_world @ Vector(cn) for cn in o.bound_box]
        return box_pts(cam, pts) if pts else None

    def corners(lo, hi):
        return [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]

    def visible(c):
        obs = c.objects() if callable(getattr(c, "objects", None)) else []
        meshes = [o for o in obs if o.type == "MESH"]
        return any(not o.hide_render for o in meshes) if meshes else None

    def fmt(b):
        return "x %5.1f..%5.1f y %5.1f..%5.1f" % b if b else "behind"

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
        words = dict((f, w) for w, f in C.T[name].words)
        names = sorted(st.in_shot.get(name, ()))
        print("\n[ce] %s %d-%d  cast: %s" % (name, s.frame_start, s.frame_end, ", ".join(names)))
        print("     words: %s" % "  ".join("%s %d" % (w, f) for w, f in C.T[name].words))
        cam = s.camera
        scene.camera = cam
        prev = None
        for f in frames:
            # the pan since the frame before (always measured against f - 1, whatever the step)
            dirs = []
            for g in (f - 1, f):
                scene.frame_set(g)
                m = cam.matrix_world
                dirs.append((m.translation.copy(), m.to_3x3() @ Vector((0.0, 0.0, -1.0))))
            cp, d = dirs[1]
            pan = math.degrees(dirs[0][1].angle(d)) if g > s.frame_start else 0.0
            # the frame's width in degrees: sensor fit AUTO puts the sensor WIDTH on the larger side (the 960 high
            # one), so the width sees 540 / 960 of it (Blender's angle_x / angle_y assume a landscape frame)
            hfov = math.degrees(2 * math.atan(cam.data.sensor_width / 2.0 * 540.0 / 960.0 / cam.data.lens))
            fd = cam.data.dof.focus_distance if cam.data.dof.focus_object is None else \
                (cam.data.dof.focus_object.matrix_world.translation - cp).length
            print("  f %4d %-10s cam (%.2f, %.2f, %.2f) heading %6.1f pitch %+5.1f  pan %4.2f deg = %4.1f %%/f  "
                  "lens %.0f  focus %.2f" % (f, words.get(f, ""), cp.x, cp.y, cp.z,
                                             math.degrees(math.atan2(d.y, d.x)),
                                             math.degrees(math.asin(max(-1.0, min(1.0, d.z)))), pan,
                                             100.0 * pan / hfov, cam.data.lens, fd))
            for n in names:
                c = st.cast.get(n)
                if c is None or not hasattr(c, "eye_point") or getattr(c, "head", None) is None:
                    continue
                if not visible(c):
                    print("      %-14s hidden" % n)
                    continue
                eye = Vector(c.eye_point(f))
                x, y, z = proj(cam, eye)
                if z <= 0:
                    print("      %-14s behind the lens (eyes %.2f from it)" % (n, (eye - cp).length) + (
                        "  arms %s" % fmt(box(cam, [o for o in (getattr(c, "arm_l", None), getattr(c, "arm_r", None))
                                                    if o is not None])) if n.startswith("zombie") else ""))
                    continue
                hb = box(cam, [c.head])
                hm = c.head.matrix_world
                nose = hm.to_3x3() @ Vector((0.0, -1.0, 0.0))
                to_cam = cp - hm.translation
                off3 = math.degrees(nose.angle(to_cam)) if to_cam.length > 1e-6 else 0.0
                to_z = zeye - eye
                zomb = math.degrees(nose.angle(to_z)) if to_z.length > 1e-3 else 0.0
                line = "      %-14s eyes %5.1f/%5.1f  head %s  off3 %5.1f  zomb %5.1f  dist %.2f" % (
                    n, x, y, fmt(hb), off3, zomb, (eye - cp).length)
                if n.startswith("zombie"):
                    arms = [o for o in (getattr(c, "arm_l", None), getattr(c, "arm_r", None)) if o is not None]
                    line += "  arms %s" % fmt(box(cam, arms))
                print(line)
            if name.startswith("ce06"):
                print("      red bed        %s   window %s" % (
                    fmt(box_pts(cam, corners((-21.0, 21.0, 10.0), (-20.0, 23.0, 10.5625)))),
                    fmt(box_pts(cam, corners((-18.0, 19.0, 11.0), (-18.0, 20.0, 12.0))))))
            prev = f
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
