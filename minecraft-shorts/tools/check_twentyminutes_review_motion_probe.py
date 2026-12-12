"""Motion review probe (read-only, no render): measures in the BUILT film

  drop     the dropped dirt item of gp22 (dirt_gp) frame by frame against every dirt / stone block cell of the set:
           its root location and whether it lies inside a solid block (passing through it)
  golem    the golem's root location / yaw in gm10's last frames and gm11's first (the step's sliding feet)
  objs     [names...] world locations of the named objects' roots over a frame range

    $BPY -m tools.check_twentyminutes_review_motion_probe drop
Nothing is written.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    os.environ["TWENTYMINUTES_STRICT"] = "1"
    import bpy
    import render

    ses = render.Session("twentyminutes")
    scene = ses.scene
    want = argv or ["drop"]

    if "drop" in want:
        cands = [o for o in bpy.data.objects if "dirt_gp" in o.name]
        print("dirt_gp objects:", [(o.name, o.type, o.parent.name if o.parent else None) for o in cands][:12])
        root = None
        for o in cands:
            if o.parent is None or "dirt_gp" not in (o.parent.name if o.parent else ""):
                root = o
                break
        blocks = []
        for o in bpy.data.objects:
            n = o.name
            if n.startswith("block_") and o.type == "MESH":
                parts = n.split("_")
                try:
                    x, y, z = int(parts[-3]), int(parts[-2]), int(parts[-1])
                except (ValueError, IndexError):
                    continue
                blocks.append((n, x, y, z))
        print("named block cells:", len(blocks))
        # all mesh children of the item: their world bounding boxes
        meshes = [o for o in cands if o.type == "MESH"]
        for f in range(1036, 1058):
            scene.frame_set(f)
            p = root.matrix_world.translation
            vis = any(not m.hide_render for m in meshes) if meshes else None
            lo = [1e9] * 3
            hi = [-1e9] * 3
            for m in meshes:
                for c in m.bound_box:
                    w = m.matrix_world @ __import__("mathutils").Vector(c)
                    for i in range(3):
                        lo[i] = min(lo[i], w[i])
                        hi[i] = max(hi[i], w[i])
            inside = []
            for n, x, y, z in blocks:
                if (lo[0] < x + 1 and hi[0] > x and lo[1] < y + 1 and hi[1] > y and lo[2] < z + 1 and hi[2] > z):
                    inside.append(n)
            hidden_blocks = [n for n in inside if bpy.data.objects[n].hide_render]
            print("%4d root (%.2f, %.2f, %.2f) box z %.2f-%.2f visible %s  overlaps %s %s" % (
                f, p.x, p.y, p.z, lo[2], hi[2], vis, inside, ("(hidden: %s)" % hidden_blocks) if hidden_blocks else ""))

    if "golem" in want:
        g = [o for o in bpy.data.objects if o.name.startswith("golem") and o.parent is None]
        print("golem roots:", [o.name for o in g][:6])
        for f in list(range(474, 492)):
            scene.frame_set(f)
            for o in g[:2]:
                p = o.matrix_world.translation
                print("%4d %s (%.3f, %.3f, %.3f) yaw %.1f hide %s" % (f, o.name, p.x, p.y, p.z,
                                                                   math.degrees(o.matrix_world.to_euler().z),
                                                                   o.hide_render))

    if "objs" in want:
        i = want.index("objs")
        names = want[i + 1:-2]
        a, b = int(want[-2]), int(want[-1])
        for f in range(a, b + 1):
            scene.frame_set(f)
            row = []
            for n in names:
                o = bpy.data.objects.get(n)
                if o is None:
                    row.append("%s=?" % n)
                    continue
                p = o.matrix_world.translation
                e = o.matrix_world.to_euler()
                row.append("%s (%.3f,%.3f,%.3f) rz %.1f rx %.1f h%d" % (n, p.x, p.y, p.z, math.degrees(e.z),
                                                                       math.degrees(e.x), o.hide_render))
            print(f, " | ".join(row))


if __name__ == "__main__":
    main(sys.argv[1:])
