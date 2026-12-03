"""Checker (integration review, cuts lens): the farmer's head, body, arm and drumstick around a cut, both twins.
No render.

    $BPY -m tools.check_lavachicken_integrate_cuts_probe 866 868 870 871 873 ...

Per frame and per farmer instance in that frame's shot: body yaw, head world yaw / pitch (degrees), the angle between
the nose and the held item (3D and yaw only), the nose's angle to the shot camera (0 = facing it), eyes and item in %
of the frame, the right arm's world rotation, the root location.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import bpy  # noqa: F401  (bpy_extras needs it loaded)
    import render
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    ses = render.Session("lavachicken", sky="under")
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    frames = [int(a) for a in argv]

    def shot_of(f):
        return next(s for s in ses.film.shots if s.frame_start <= f <= s.frame_end)

    names = [k for k in st.cast if k.startswith("farmer")]
    print("farmer instances:", names)
    for f in frames:
        s = shot_of(f)
        cam = s.camera
        for who in names:
            p = st.cast[who]
            scene.frame_set(f)
            root = getattr(p, "root", None) or getattr(p, "body", None)
            vis = None
            try:
                vis = not p.head.hide_render
            except Exception:
                pass
            if not vis:
                continue
            try:
                item = p.item_point("right", f)
            except Exception as e:  # noqa
                item = None
            eye = p.eye_point(f)
            scene.frame_set(f)
            hm = p.head.matrix_world
            nose = (hm.to_3x3() @ Vector((0, -1, 0))).normalized()
            cp = cam.matrix_world.translation
            to_cam = (cp - eye).normalized()
            off = math.degrees(nose.angle(to_cam))
            hyaw = math.degrees(math.atan2(nose.y, nose.x))
            hpitch = math.degrees(math.asin(max(-1, min(1, nose.z))))
            e = world_to_camera_view(scene, cam, eye)
            line = "%-11s %4d %-10s head yaw %7.1f pitch %6.1f off-lens %5.1f eyes x %5.1f y %5.1f" % (
                s.name, f, who, hyaw, hpitch, off, 100 * e.x, 100 * (1 - e.y))
            if item is not None:
                ti = (item - eye).normalized()
                g3 = math.degrees(nose.angle(ti))
                n2 = Vector((nose.x, nose.y, 0)).normalized()
                i2 = Vector((ti.x, ti.y, 0)).normalized()
                gy = math.degrees(n2.angle(i2))
                it = world_to_camera_view(scene, cam, item)
                line += " | item (%.2f %.2f %.2f) gaze3d %5.1f yaw %5.1f item x %5.1f y %5.1f" % (
                    item.x, item.y, item.z, g3, gy, 100 * it.x, 100 * (1 - it.y))
            ar = p.arm_r.matrix_world.to_euler("XYZ")
            line += " | armR (%.0f %.0f %.0f)" % tuple(math.degrees(a) for a in ar)
            if root is not None:
                loc = root.matrix_world.translation
                line += " root (%.2f %.2f %.2f)" % tuple(loc)
            print(line, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
