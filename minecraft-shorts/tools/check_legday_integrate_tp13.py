"""Probe (integration check): tp13's narrator at the place frames: eye point, head look vector (from the head's world
matrix), its dominant axis (Minecraft's nearest looking direction), what the ray from his eyes along the look hits,
and the twelfth piston's state. One gold build; prints only.
    $BPY -m tools.check_legday_integrate_tp13 [frames...]
"""
import math
import sys


def main(argv):
    import bpy
    import render
    from mathutils import Vector
    frames = [int(a) for a in argv] or [570, 575, 579, 580, 581]
    ses = render.Session("legday", sky="gold")
    st = ses.result["stage"]
    sc = bpy.context.scene
    efe = None
    for ob in bpy.data.objects:
        pass
    C = ses.result.get("C") or getattr(st, "C", None)
    # find the player object by name
    root = bpy.data.objects.get("efe_tp")
    head = None
    for ob in bpy.data.objects:
        if ob.name.startswith("efe_tp_") and "head" in ob.name and ob.type in ("EMPTY", "MESH") and head is None and ob.name.endswith("head"):
            head = ob
    cands = sorted(o.name for o in bpy.data.objects if o.name.startswith("efe_tp_") and "head" in o.name)
    print("head candidates:", cands[:12])
    for f in frames:
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        for name in cands[:3]:
            ob = bpy.data.objects[name]
            m = ob.matrix_world
            fwd = (m.to_3x3() @ Vector((0, -1, 0))).normalized()
            p = m.translation
            comp = {"east": fwd.x, "west": -fwd.x, "north": fwd.y, "south": -fwd.y, "up": fwd.z, "down": -fwd.z}
            dom = max(comp, key=comp.get)
            hit = sc.ray_cast(dg, p + fwd * 0.4, fwd, distance=6.0)
            hn = hit[4].name if hit[0] else None
            hl = tuple(round(v, 2) for v in hit[1]) if hit[0] else None
            print("f %d %-22s at (%.2f, %.2f, %.2f) look (%.2f, %.2f, %.2f) pitch %.1f dom %s  ray-> %s %s" % (
                f, name, p.x, p.y, p.z, fwd.x, fwd.y, fwd.z, math.degrees(math.asin(max(-1, min(1, fwd.z)))), dom, hn, hl))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
