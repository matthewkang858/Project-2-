"""Lava Chicken, sequence SLOT (films/lavachicken_slot.py): numbers of a built frame without rendering it, for the
slot director: where each cast member stands and faces, where his eyes and his held item land in the picture, how
far the lens is from them and how far off the focus they are, whether the item is shown, and the chest lid's angle.

    $BPY -m tools.lavachicken_slot_probe sl08_seeds:501 sl08_seeds:504 sl12_back:807
    $BPY -m tools.lavachicken_slot_probe sl08_seeds:490-520:2          # a range with a step
    $BPY -m tools.lavachicken_slot_probe --who farmer_sl sl14_hug:948-979

Columns: pos = the root (feet) in blocks, yaw in degrees (0 faces -Y), eye x / y = the eyes in % of the frame (y from
the top, as the Reels zones), off = degrees between the head's nose and the lens (a chick: its body), focus = blocks
between the focus plane and the eyes (+ beyond it), item = the held item's middle in the picture (x / y %), and
whether it renders on that frame. Nothing is written. Prefix with `nice -n 15 timeout 290`.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _frames(spec):
    if "-" in spec:
        a, rest = spec.split("-", 1)
        b, step = (rest.split(":") + ["1"])[:2]
        return list(range(int(a), int(b) + 1, int(step)))
    return [int(spec)]


def main(argv):
    """See the module docstring."""
    import argparse
    ap = argparse.ArgumentParser(prog="tools.lavachicken_slot_probe")
    ap.add_argument("--sky", default="under")
    ap.add_argument("--who", help="cast names (default: everybody in the shot)")
    ap.add_argument("queries", nargs="+", help="SHOT:FRAME or SHOT:A-B[:STEP]")
    args = ap.parse_args(argv)

    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("lavachicken", sky=args.sky)
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, p)
        return co.x * 100.0, (1.0 - co.y) * 100.0

    for q in args.queries:
        sname, rest = q.split(":", 1)
        s = shots[sname]
        names = [n.strip() for n in args.who.split(",")] if args.who else sorted(st.in_shot.get(sname, ()))
        print("\n[slot] %s %d-%d  who %s" % (sname, s.frame_start, s.frame_end, ", ".join(names)))
        for f in _frames(rest):
            scene.frame_set(f)
            cam = s.camera
            cp = cam.matrix_world.translation.copy()
            foc = cam.data.dof.focus_object.matrix_world.translation.copy() if cam.data.dof.focus_object else None
            fdist = (foc - cp).length if foc is not None else float("nan")
            line = ["%4d cam (%.2f %.2f %.2f) %2.0fmm f/%.1f focus %.2f" % (
                f, cp.x, cp.y, cp.z, cam.data.lens, s._fstop or 0, fdist)]
            for n in names:
                c = st.cast.get(n)
                if c is None or not hasattr(c, "eye_point"):
                    continue
                root = c.root.matrix_world.translation
                yaw = c.root.matrix_world.to_euler().z
                eye = Vector(c.eye_point(f))
                ex, ey = proj(cam, eye)
                hy = c.head.matrix_world.to_euler().z
                nose = Vector((math.sin(hy), -math.cos(hy), 0.0))
                to_cam = Vector((cp.x - eye.x, cp.y - eye.y, 0.0))
                off = math.degrees(math.acos(max(-1.0, min(1.0, nose.dot(to_cam.normalized()))))) if \
                    to_cam.length else 0.0
                part = "%s pos (%.2f %.2f %.2f) yaw %4.0f eye %5.1f/%5.1f off %3.0f dist %.2f dF %+.2f" % (
                    n.split("_")[0], root.x, root.y, root.z, math.degrees(yaw), ex, ey, off, (eye - cp).length,
                    (eye - cp).length - fdist)
                items = []
                for rec in c.__dict__.get("_hand_items", []):
                    items.append(rec[0])
                held = getattr(c, "held", None)
                for ob in ([held] if isinstance(held, bpy.types.Object) else []) + items:
                    if ob is None:
                        continue
                    shown = not ob.hide_render
                    if shown:
                        p = ob.matrix_world.translation
                        ix, iy = proj(cam, p)
                        part += " | %s %5.1f/%5.1f dF %+.2f" % (ob.name[:14], ix, iy, (p - cp).length - fdist)
                line.append(part)
            lid = getattr(C.ck.chest, "lid", None)
            if lid is not None and sname.startswith("sl12"):
                line.append("lid %s" % " ".join("%.0f" % math.degrees(a) for a in lid.rotation_euler))
            print("\n   ".join(line))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
