"""Review probe (Minecraft truth lens): what the lens sees through given pixels of a frame (read-only).

    nice -n 15 timeout 290 $BPY -m tools.check_twentyminutes_review_truth_ray SHOT:FRAME:x%,y%[;x%,y%...] ...
        (x / y in % of the 9:16 frame, y from the top). Prints, per pixel, the first 4 camera-visible objects along
        the ray (glass and everything) with their distance and hit point, plus their material names.
    --dump SHOT:FRAME   the camera's position, lens, and every visible object whose name matches --grep
Nothing is written.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import bpy
    from mathutils import Vector

    import render
    ses = render.Session("twentyminutes", sky="gold")
    scene = ses.scene
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    grep = None
    if "--grep" in argv:
        i = argv.index("--grep")
        grep = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    for q in argv:
        parts = q.split(":")
        sname, f = parts[0], int(parts[1])
        s = shots[sname]
        scene.frame_set(f)
        cam = s.camera
        scene.camera = cam
        dg = bpy.context.evaluated_depsgraph_get()
        cp = cam.matrix_world.translation.copy()
        print("\n[ray] %s %d camera (%.2f, %.2f, %.2f) lens %.1f" % (sname, f, cp.x, cp.y, cp.z, cam.data.lens))
        if grep:
            for ob in scene.objects:
                if grep in ob.name and not ob.hide_render:
                    print("   obj %s at %s vis_cam=%s" % (ob.name, tuple(round(v, 2) for v in ob.matrix_world.translation),
                                                         ob.visible_camera))
        if len(parts) < 3:
            continue
        fr = cam.data.view_frame(scene=scene)        # 4 corners in camera space (tr, br, bl, tl)
        tr, br, bl, tl = [cam.matrix_world @ v for v in fr]
        for px in parts[2].split(";"):
            xs, ys = [float(v) / 100.0 for v in px.split(",")]
            top = tl + (tr - tl) * xs
            bot = bl + (br - bl) * xs
            p = top + (bot - top) * ys
            d = (p - cp).normalized()
            o = cp.copy()
            hits = []
            for _ in range(40):
                hit, loc, nrm, _i, ob, _m = scene.ray_cast(dg, o, d, distance=500.0)
                if not hit:
                    break
                orig = ob.original if hasattr(ob, "original") else ob
                if orig.hide_render or not orig.visible_camera:
                    o = loc + d * 0.005
                    continue
                mats = [m.name for m in getattr(orig.data, "materials", []) if m] if orig.data else []
                hits.append("%s @%.2f (%.2f,%.2f,%.2f) n(%.1f,%.1f,%.1f) %s" % (
                    orig.name, (loc - cp).length, loc.x, loc.y, loc.z, nrm.x, nrm.y, nrm.z, mats[:3]))
                if len(hits) >= 4:
                    break
                o = loc + d * 0.005
            print("  px %s:" % px)
            for h in hits:
                print("      " + h)


if __name__ == "__main__":
    main(sys.argv[1:])
