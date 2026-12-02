"""Leg Day, sequence ROAD: what the lens sees at given pixels of a shot's frame (nothing rendered, nothing written):
the first camera-visible object along the ray through each pixel, the hit point and its block cell. For finding
which flower or tuft fills a part of the frame before moving a camera.

    $BPY -m tools.legday_road_pick rd15_pillagers:654 "350,720;250,580"     # pixels at 540x960 (x right, y down)
    $BPY -m tools.legday_road_pick "rd15_pillagers:654:5.8,54,3>1.2,69.8,2.35>40" "350,720"   # another camera
Prefix with `nice -n 12 timeout 290`. The road director's own scouting tool (films/legday_road.py).
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    import bpy
    from mathutils import Vector

    import render
    ses = render.Session("legday", sky="gold")
    scene = ses.scene
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    parts = argv[0].split(":")
    s, f = shots[parts[0]], int(parts[1])
    if len(parts) > 2:
        bits = parts[2].split(">")
        pos = tuple(float(v) for v in bits[0].split(","))
        tgt = tuple(float(v) for v in bits[1].split(","))
        if len(bits) > 2:
            s.lens(float(bits[2]), s._fstop)
        s.move(pos, tgt)
    scene.frame_set(f)
    cam = s.camera
    scene.camera = cam
    dg = bpy.context.evaluated_depsgraph_get()
    frame = cam.data.view_frame(scene=scene)        # the four corners of the view, camera space (z negative)
    xs = [v.x for v in frame]
    ys = [v.y for v in frame]
    z = frame[0].z
    mw = cam.matrix_world
    o = mw.translation.copy()
    print("[pick] %s frame %d camera (%.2f, %.2f, %.2f) lens %.0f" % (s.name, f, o.x, o.y, o.z, cam.data.lens))
    for spec in argv[1].split(";"):
        px, py = (float(t) for t in spec.split(","))
        u, v = px / 540.0, py / 960.0
        local = Vector((min(xs) + u * (max(xs) - min(xs)), max(ys) - v * (max(ys) - min(ys)), z))
        d = (mw.to_3x3() @ local).normalized()
        p, gone = o.copy(), 0.0
        found = None
        for _ in range(60):
            hit, loc, _n, _i, ob, _m = scene.ray_cast(dg, p, d, distance=300.0 - gone)
            if not hit:
                break
            orig = ob.original if hasattr(ob, "original") else ob
            if orig.hide_render or not orig.visible_camera:
                gone += (loc - p).length + 0.01
                p = loc + d * 0.01
                continue
            found = (orig.name, loc)
            break
        if found is None:
            print("  px (%4.0f, %4.0f): sky" % (px, py))
        else:
            n, loc = found
            print("  px (%4.0f, %4.0f): %-40s at (%.2f, %.2f, %.2f) cell (%d, %d, %d) dist %.2f" % (
                px, py, n, loc.x, loc.y, loc.z, math.floor(loc.x), math.floor(loc.y), math.floor(loc.z),
                (loc - o).length))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
