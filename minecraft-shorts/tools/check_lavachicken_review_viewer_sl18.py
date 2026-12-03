"""Reviewer probe (viewer lens): sl18_eating, is the farmer's face visible from the slot if he crouches or stands
further back? Builds the under sky, reads the farmer's eye point on a frame and ray-casts variants of it from the
shot's camera (tools.lavachicken_geo.first_hit). Writes nothing.

    $BPY -m tools.check_lavachicken_review_viewer_sl18 [frame]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    from tools.lavachicken_geo import first_hit
    f = int(argv[0]) if argv else 1158
    ses = render.Session("lavachicken", sky="under")
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    s = shots["sl18_eating"]
    scene.frame_set(f)
    cam = s.camera
    scene.camera = cam
    dg = bpy.context.evaluated_depsgraph_get()
    cp = cam.matrix_world.translation.copy()
    farmer = st.cast["farmer_sl"]
    eye = Vector(farmer.eye_point(f))
    root = farmer.root.matrix_world.translation.copy()
    print("camera", tuple(round(v, 3) for v in cp), "eye", tuple(round(v, 3) for v in eye),
          "root", tuple(round(v, 3) for v in root))
    away = Vector((eye.x - cp.x, eye.y - cp.y, 0.0)).normalized()

    def proj(p):
        co = world_to_camera_view(scene, cam, p)
        return co.x * 100.0, (1.0 - co.y) * 100.0

    for back in (0.0, 0.3, 0.6, 1.0, 1.5):
        for drop, label in ((0.0, "stand"), (0.35, "crouch"), (0.62, "eyes at chest")):
            p = eye + away * back - Vector((0, 0, drop))
            x, y = proj(p)
            print("  back %.1f %-14s eye at x %5.1f y %5.1f  blocked %s" % (
                back, label, x, y, first_hit(scene, dg, cp, p, own="farmer_sl")))
    # a lower camera (the same aim): what the lava hides
    for dz in (-0.1, -0.15):
        cp2 = cp + Vector((0, 0, dz))
        print("  camera %+.2f: standing eye blocked %s" % (dz, first_hit(scene, dg, cp2, eye, own="farmer_sl")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]))
