"""Review probe (Minecraft truth lens): does closing the kill slot's inner (east) side under the platform rim hide the
lava-from-below and the slit to the ground? Builds the film IN MEMORY with films/twentyminutes_set.twentyminutes_set
wrapped (the file is not touched): after the farm is built, stone in x -28, y 16..24, z 5..8 (the column under the
platform's west edge, between the slot's floor and the platform). Then casts the same rays as
tools/check_twentyminutes_review_truth_ray on the frames where the slit / the lava's underside show.

    nice -n 15 timeout 290 $BPY -m tools.check_twentyminutes_review_truth_slotwall [--off] [--render FRAME]
        (--render: one 360x640 / 8-sample frame, the preview's quality, to out/test/check_twentyminutes_review_truth/)
Nothing else is written.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

WALL = [(-28, y, z) for y in range(16, 25) for z in range(5, 9)]
PIXELS = {"gm09_golem:400": "13.9,90.4;5.6,86.7", "gm24_counts:1125": "8,88;15,91;20,93",
          "sq05_wave:213": "35,5;40,2;20,3", "gp13_stairs:588": "98,33;99,34;99.5,33.5"}


def main(argv):
    import bpy
    from films import twentyminutes_set as TS
    if "--off" not in argv:
        orig = TS.twentyminutes_set

        def hooked(b):
            res = orig(b)
            b.allow((-28, 16, -28, 24))
            for c in WALL:
                if b.w.block_id(*c) is None:
                    b.w.set(c[0], c[1], c[2], "stone", {})
            return res
        TS.twentyminutes_set = hooked
    import render
    ses = render.Session("twentyminutes", sky="gold")
    scene = ses.scene
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    if "--render" in argv:
        f = int(argv[argv.index("--render") + 1])
        ses.configure((360, 640), 8, 2, True)
        out = os.path.join(ROOT, "out", "test", "check_twentyminutes_review_truth",
                           "slotwall_%s_%04d.png" % ("off" if "--off" in argv else "on", f))
        ses.render_frame(f, out)
        print("[slotwall] rendered", out)
        return
    for q, pxs in PIXELS.items():
        sname, f = q.split(":")
        f = int(f)
        s = shots[sname]
        scene.frame_set(f)
        cam = s.camera
        scene.camera = cam
        dg = bpy.context.evaluated_depsgraph_get()
        cp = cam.matrix_world.translation.copy()
        tr, br, bl, tl = [cam.matrix_world @ v for v in cam.data.view_frame(scene=scene)]
        print("[slotwall] %s %d" % (sname, f))
        for px in pxs.split(";"):
            xs, ys = [float(v) / 100.0 for v in px.split(",")]
            p = (tl + (tr - tl) * xs) + ((bl + (br - bl) * xs) - (tl + (tr - tl) * xs)) * ys
            d = (p - cp).normalized()
            o = cp.copy()
            first = None
            for _ in range(40):
                hit, loc, _n, _i, ob, _m = scene.ray_cast(dg, o, d, distance=500.0)
                if not hit:
                    break
                orig_ob = ob.original if hasattr(ob, "original") else ob
                if orig_ob.hide_render or not orig_ob.visible_camera or "glass" in orig_ob.name:
                    o = loc + d * 0.005
                    continue
                first = "%s @(%.2f,%.2f,%.2f)" % (orig_ob.name, loc.x, loc.y, loc.z)
                break
            print("   px %-12s first opaque hit: %s" % (px, first))


if __name__ == "__main__":
    main(sys.argv[1:])
