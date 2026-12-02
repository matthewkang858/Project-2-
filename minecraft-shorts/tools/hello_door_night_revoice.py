"""The Hello, door_night sequence, re-voiced (Dec 2): per-frame measurements of its shots without rendering, with
the sequence's constants optionally replaced IN MEMORY (nothing is written). One build of the night sky.

    $BPY -m tools.hello_door_night_revoice dn02_fight 51-100:3
    $BPY -m tools.hello_door_night_revoice dn19_beside 889-940:2 --set DN19_EVERY=15
    $BPY -m tools.hello_door_night_revoice dn19_beside 891,905,919,933 --arms

For each asked frame: every cast member of the shot with its root position, its head's box in the frame (x / y in
% of the frame, y from the top as the Reels zones), whether any of its body is in the frame; with --arms the
zombie's two arms' box and the lowest point of its fists in the frame against every other head (overlap in the
picture, and which is nearer the lens); the door's crack stage and shudder angle; the camera's position. The
sequence's dn_log (walk, blow, knocks, hits, stages, resets) is printed first. Prefix with `nice -n 5 timeout 290`.
"""
import ast
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _frames(spec):
    out = []
    for part in spec.split(","):
        step = 1
        if ":" in part:
            part, step = part.split(":")
            step = int(step)
        if "-" in part:
            a, b = (int(v) for v in part.split("-"))
            out += list(range(a, b + 1, step))
        else:
            out.append(int(part))
    return out


def main(argv):
    """See the module docstring."""
    import bpy  # noqa: F401
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    sets, arms = [], "--arms" in argv
    rest = [a for a in argv if a != "--arms"]
    while "--set" in rest:
        i = rest.index("--set")
        sets.append(rest[i + 1])
        del rest[i:i + 2]
    shot_name, frames = rest[0], _frames(rest[1])
    from films import hello_door_night as DN
    for spec in sets:
        name, value = spec.split("=", 1)
        setattr(DN, name, ast.literal_eval(value))
        print("[set] %s = %r" % (name, getattr(DN, name)))

    import render
    from engine import breaking
    ses = render.Session("hello", sky="night")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    s = {x.name: x for x in ses.film.shots}[shot_name]
    cam = s.camera
    scene.camera = cam
    names = sorted(st.in_shot.get(shot_name, ()))

    def proj(p):
        co = world_to_camera_view(scene, cam, p)
        return co.x * 100.0, (1.0 - co.y) * 100.0, co.z

    def box(obs):
        pts = []
        for ob in obs:
            if ob.type != "MESH" or ob.hide_render:
                continue
            for corner in ob.bound_box:
                x, y, z = proj(ob.matrix_world @ Vector(corner))
                pts.append((x, y, z))
        if not pts:
            return None
        return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts),
                min(p[2] for p in pts), max(p[2] for p in pts))

    for line in C.memo.get("dn_log", []):
        print("[dn] " + line)
    door = C.door
    for f in frames:
        scene.frame_set(f)
        cp = cam.matrix_world.translation
        out = ["%4d cam (%.2f,%.2f,%.2f)" % (f, cp.x, cp.y, cp.z)]
        heads = {}
        for n in names:
            c = st.cast[n]
            if not hasattr(c, "head"):
                continue
            hb = box([c.head] + list(c.head.children_recursive))
            root = c.parts["root"] if hasattr(c, "parts") else c.root
            body = box([root] + list(root.children_recursive))
            p = c.pos_at(f)
            inside = body is not None and body[1] > 0 and body[0] < 100 and body[3] > 0 and body[2] < 100
            heads[n] = hb
            out.append("%s @(%.2f,%.2f,%.2f) head x %5.1f..%5.1f y %5.1f..%5.1f %s" % (
                n[:8], p.x, p.y, p.z, hb[0], hb[1], hb[2], hb[3], "IN" if inside else "out") if hb else n + " -")
        out.append("crack %d rot %.4f" % (breaking.stage_at(door, f), door.rotation_euler[2]))
        print("  ".join(out))
        if arms:
            for n in names:
                c = st.cast[n]
                if not n.startswith("zombie") or getattr(c, "arm_r", None) is None:
                    continue
                for side in ("arm_r", "arm_l"):
                    arm = getattr(c, side)
                    ab = box([arm] + list(arm.children_recursive))
                    if ab is None:
                        continue
                    msg = "      %s %s x %5.1f..%5.1f y %5.1f..%5.1f depth %.2f..%.2f rot %4.0f" % (
                        n[:8], side, ab[0], ab[1], ab[2], ab[3], ab[4], ab[5], math.degrees(arm.rotation_euler.x))
                    for m, hb in heads.items():
                        if m == n or hb is None:
                            continue
                        ox = min(ab[1], hb[1]) - max(ab[0], hb[0])
                        oy = min(ab[3], hb[3]) - max(ab[2], hb[2])
                        gap = hb[2] - ab[3]                       # > 0: the arm ends above his head's top
                        msg += "  vs %s head: overlap x %.1f y %.1f, arm bottom %.1f above head top, %s" % (
                            m[:8], ox, oy, gap, "arm nearer" if ab[4] < hb[4] else "head nearer")
                    print(msg)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
