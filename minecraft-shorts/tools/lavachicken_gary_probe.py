"""Lava Chicken, sequence GARY (films/lavachicken_gary.py): where the slot's glass texels land in the picture against
the hero, without rendering. The glass (engine/chickenfarm.py, the vanilla block/glass.png on the room face y -19 of
cells x -21..-18, z -4..-3) has a 1-texel border and two short white streaks (texels (col, row) (2, 4) (3, 3) (4, 2)
top-left and (13, 12) (12, 13) bottom-right): from 0.6 off the glass one texel is about 60 px at 540 wide. This
measures, per frame, the boxes (x / y in % of the frame, y from the top) of every streak texel and border bar that
is in the picture and the gap between each and the hero's box (negative = overlap).

    $BPY -m tools.lavachicken_gary_probe ga10_gary:647 ga11_poof:726
    $BPY -m tools.lavachicken_gary_probe "ga10_gary:709:-20.55,-19.6,-3.4>-19.62,-15.89,-3.38>24"   # another camera
    $BPY -m tools.lavachicken_gary_probe ga10_gary:709 --spot -20.3,-17.5     # Gary's chick box on another spot
    $BPY -m tools.lavachicken_gary_probe ga11_poof:730 --hen                  # the grown hen's box (0.4 x 0.5 to
                                                                              # the lava's underside) at Gary's spot
Nothing is written. Prefix with `nice -n 15 timeout 290`.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

GLASS_X = (-21.0, -20.0, -19.0, -18.0)       # west edges of the four glass blocks
GLASS_Y, GLASS_TOP = -19.0, -3.0             # the room face; the top of the glass (z)
STREAK = ((2, 4), (3, 3), (4, 2), (13, 12), (12, 13))


def boxes_of_glass():
    """[(label, [8 corners])] of every streak texel and the four border bars of each glass block (thin in y)."""
    from mathutils import Vector
    out = []
    t = 1.0 / 16.0

    def box(x0, x1, z0, z1):
        return [Vector((x, GLASS_Y, z)) for x in (x0, x1) for z in (z0, z1)]

    for i, gx in enumerate(GLASS_X):
        for c, r in STREAK:
            out.append(("g%d streak(%d,%d)" % (i + 1, c, r), box(gx + c * t, gx + (c + 1) * t, GLASS_TOP - (r + 1) * t,
                                                                 GLASS_TOP - r * t)))
        out.append(("g%d bar west" % (i + 1), box(gx, gx + t, GLASS_TOP - 1.0, GLASS_TOP)))
        out.append(("g%d bar east" % (i + 1), box(gx + 1 - t, gx + 1, GLASS_TOP - 1.0, GLASS_TOP)))
        out.append(("g%d bar top" % (i + 1), box(gx, gx + 1, GLASS_TOP - t, GLASS_TOP)))
    return out


def main(argv):
    """See the module docstring."""
    import argparse
    ap = argparse.ArgumentParser(prog="tools.lavachicken_gary_probe")
    ap.add_argument("--sky", default="under")
    ap.add_argument("--spot", help="Gary's spot x,y on the slab (default: where the film puts him)")
    ap.add_argument("--hen", action="store_true", help="measure the grown hen's box instead of the chick's")
    ap.add_argument("--all", action="store_true", help="print every glass element in frame, not only the near ones")
    ap.add_argument("queries", nargs="+", help="SHOT:FRAME[:x,y,z>tx,ty,tz[>lens]]")
    args = ap.parse_args(argv)

    import bpy  # noqa: F401  (bpy_extras needs it first)
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("lavachicken", sky=args.sky)
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    glass = boxes_of_glass()

    def bbox(cam, pts):
        cs = [world_to_camera_view(scene, cam, p) for p in pts]
        if any(c.z <= 0 for c in cs):
            return None
        xs = [c.x * 100.0 for c in cs]
        ys = [(1.0 - c.y) * 100.0 for c in cs]
        return min(xs), max(xs), min(ys), max(ys)

    def gap(a, b):
        """Distance between two boxes in % (horizontal and vertical); negative in both = overlap."""
        dx = max(a[0] - b[1], b[0] - a[1])
        dy = max(a[2] - b[3], b[2] - a[3])
        return dx, dy

    for q in args.queries:
        parts = q.split(":")
        sname, f = parts[0], int(parts[1])
        s = shots[sname]
        if len(parts) > 2:
            bits = parts[2].split(">")
            pos = tuple(float(v) for v in bits[0].split(","))
            tgt = tuple(float(v) for v in bits[1].split(","))
            if len(bits) > 2:
                s.lens(float(bits[2]), s._fstop)
            s.move(pos, tgt)
        scene.frame_set(f)
        cam = s.camera
        gary = st.cast.get("gary_ga")
        here = gary.pos_at(f) if args.spot is None else Vector(tuple(float(v) for v in args.spot.split(",")) + (-3.5,))
        if args.hen:
            hw, z0, z1 = 0.2, -3.5, -3.0              # the hen to the lava's underside (her head is in the lava)
        else:
            hw, z0, z1 = 0.15, -3.5, -3.125           # the chick: 0.3 box, 0.375 tall
        hero = [Vector((here.x + sx * hw, here.y + sy * hw, z)) for sx in (-1, 1) for sy in (-1, 1) for z in (z0, z1)]
        hb = bbox(cam, hero)
        cp = cam.matrix_world.translation
        print("\n[gary_probe] %s frame %d  camera (%.2f, %.2f, %.2f)  lens %.0f  hero %s at (%.2f, %.2f): "
              "x %.1f..%.1f y %.1f..%.1f" % (sname, f, cp.x, cp.y, cp.z, cam.data.lens,
                                            "hen" if args.hen else "chick", here.x, here.y, *hb))
        rows = []
        for label, pts in glass:
            b = bbox(cam, pts)
            if b is None or b[1] < 0 or b[0] > 100 or b[3] < 0 or b[2] > 100:
                continue
            dx, dy = gap(hb, b)
            near = max(dx, dy)
            rows.append((near, label, b, dx, dy))
        for near, label, b, dx, dy in sorted(rows):
            if not args.all and near > 12.0:
                continue
            print("  %-18s x %6.1f..%6.1f y %6.1f..%6.1f   gap to hero: dx %6.1f dy %6.1f  %s" % (
                label, b[0], b[1], b[2], b[3], dx, dy, "OVERLAP" if dx < 0 and dy < 0 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
