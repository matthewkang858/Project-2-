"""Lava Chicken, sequence ROOM: per-frame measurements of the room's shots (one build of the "under" sky, nothing
rendered, nothing written).

    $BPY -m tools.lavachicken_room_probe [rm13|rm15|rm16|rm17|all] [--every N]

For each frame: the camera's angular speed (degrees a frame between this frame's and the next frame's view axis:
the motion-blur budget; at the film's 0.5-frame shutter a 40 mm frame smears about 9.5 px per degree a frame at
540 wide), the farmer's eyes (x / y % of the frame, the angle of his nose off the lens, his face's width in px at
540), the narrator's position, the east board (x / y %, width in px, blocks off the focus plane), the farmer's right
arm pitch and whether the drumstick is held, his crouch. Prefix with `nice -n 15 timeout 290`.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

SHOTS = {"rm13": "rm13_face", "rm15": "rm15_inside", "rm16": "rm16_name", "rm17": "rm17_sign"}


def main(argv):
    """See the module docstring."""
    import argparse
    ap = argparse.ArgumentParser(prog="tools.lavachicken_room_probe")
    ap.add_argument("which", nargs="?", default="all")
    ap.add_argument("--every", type=int, default=2)
    args = ap.parse_args(argv)

    import bpy  # noqa: F401  (bpy_extras needs it loaded first)
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("lavachicken", sky="under")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    names = list(SHOTS.values()) if args.which == "all" else [SHOTS.get(args.which, args.which)]

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, Vector(p))
        return co.x * 100.0, (1.0 - co.y) * 100.0

    def axis(cam):
        return (cam.matrix_world.to_3x3() @ Vector((0.0, 0.0, -1.0))).normalized()

    sign = Vector(C.P("sign"))
    for name in names:
        s = shots[name]
        cam = s.camera
        scene.camera = cam
        cast = [st.cast[n] for n in sorted(st.in_shot.get(name, ()))
                if n in st.cast and hasattr(st.cast[n], "eye_point")]
        print("\n[room] %s %d-%d  lens %.0f mm" % (name, s.frame_start, s.frame_end, cam.data.lens))
        frames = list(range(s.frame_start, s.frame_end + 1, max(1, args.every)))
        if frames[-1] != s.frame_end:
            frames.append(s.frame_end)
        for f in frames:
            scene.frame_set(f + 1)
            a1 = axis(cam)
            scene.frame_set(f)
            a0 = axis(cam)
            speed = math.degrees(a0.angle(a1)) if (a0 - a1).length > 1e-9 else 0.0
            cp = cam.matrix_world.translation.copy()
            bits = ["%4d  pan %4.2f deg/f" % (f, speed)]
            for c in cast:
                eye = Vector(c.eye_point(f))
                x, y = proj(cam, eye)
                if hasattr(c, "holding_at"):                 # the farmer
                    hy = c.head.matrix_world.to_euler().z
                    nose = Vector((math.sin(hy), -math.cos(hy), 0.0))
                    to_cam = Vector((cp.x - eye.x, cp.y - eye.y, 0.0))
                    off = math.degrees(nose.angle(to_cam)) if to_cam.length > 1e-6 else 0.0
                    side = (eye - cp).cross(Vector((0, 0, 1))).normalized() * 0.25
                    w = abs(proj(cam, eye - side)[0] - proj(cam, eye + side)[0]) / 100.0 * 540
                    held = c.holding_at("right", f)
                    bits.append("%s eyes %5.1f %5.1f off %3.0f face %3.0f px arm %5.2f %s%s" % (
                        c.name, x, y, off, w, c.arm_r.rotation_euler[0], held or "-",
                        " CROUCH" if c.crouching_at(f) else ""))
                else:
                    bits.append("%s %5.1f %5.1f" % (c.name, x, y))
            if name in ("rm16_name", "rm17_sign"):
                bx, by = proj(cam, sign)
                l, r = proj(cam, sign + Vector((-0.5, 0, 0))), proj(cam, sign + Vector((0.5, 0, 0)))
                dof = cam.data.dof
                foc = dof.focus_object.matrix_world.translation if dof.focus_object else None
                off = abs((sign - cp).length - (foc - cp).length) if foc is not None else float("nan")
                bits.append("board %5.1f %5.1f %3.0f px foc %.2f" % (bx, by, abs(r[0] - l[0]) / 100 * 540, off))
            print("  " + " | ".join(bits))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
