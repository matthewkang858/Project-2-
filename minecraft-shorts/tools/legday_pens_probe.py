"""Leg Day, pens sequence: numbers for the re-timing, from ONE build of the gold sky (the pens director's own probe).

    $BPY -m tools.legday_pens_probe pn04_farms:150,170 pn06_told:270-277     # frames or ranges per shot
    $BPY -m tools.legday_pens_probe --pan pn04_farms                         # camera per frame: yaw, deg/frame,
                                                                             #   position, and Kai's / Zuri's eyes x
Per frame: the camera; for everybody in the shot the eyes (x / y % of the 9:16 frame, y from the top), the head's box,
the WHOLE BODY's box (every visible mesh of the rig: is he out of the frame yet?), the face in px at 540x960, the
degrees between the nose and the lens, what blocks the eyes; held items (their box) and the stuck arrows near the
pens (their box). Nothing is written. Prefix with `nice -n 12 timeout 290`.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _frames(spec):
    out = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return out


def main(argv):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    from tools.legday_geo import _own, first_hit, head_box

    pan = "--pan" in argv
    argv = [a for a in argv if a != "--pan"]
    ses = render.Session("legday", sky="gold")
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, p)
        return co.x * 100.0, (1.0 - co.y) * 100.0, co.z

    def box_of(cam, obs):
        pts = []
        for ob in obs:
            if ob.type != "MESH" or ob.hide_render:
                continue
            for corner in ob.bound_box:
                x, y, z = proj(cam, ob.matrix_world @ Vector(corner))
                if z > 0:
                    pts.append((x, y))
        if not pts:
            return None
        return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts))

    def fmt(b):
        return "none" if b is None else "x %5.1f..%5.1f y %5.1f..%5.1f" % b

    if pan:
        s = shots[argv[0]]
        last = None
        kai = st.cast.get("kai_pn")
        zuri = st.cast.get("zuri_pn")
        for f in range(s.frame_start, s.frame_end + 1):
            scene.frame_set(f)
            cam = s.camera
            m = cam.matrix_world
            p = m.translation
            fwd = m.to_3x3() @ Vector((0, 0, -1))
            yaw = math.degrees(math.atan2(fwd.y, fwd.x))
            pitch = math.degrees(math.asin(max(-1, min(1, fwd.z))))
            d = 0.0 if last is None else (yaw - last + 180) % 360 - 180
            last = yaw
            kx = proj(cam, Vector(kai.eye_point(f)))[0] if kai else float("nan")
            zx = proj(cam, Vector(zuri.eye_point(f)))
            print("%4d cam (%6.2f, %6.2f, %5.2f) yaw %7.2f d %+6.2f pitch %6.2f  kai x %6.1f  zuri x %6.1f y %5.1f"
                  % (f, p.x, p.y, p.z, yaw, d, pitch, kx, zx[0], zx[1]))
        return 0

    for q in argv:
        sname, fr = q.split(":")
        s = shots[sname]
        for f in _frames(fr):
            scene.frame_set(f)
            cam = s.camera
            scene.camera = cam
            dg = bpy.context.evaluated_depsgraph_get()
            cp = cam.matrix_world.translation.copy()
            print("\n[pens] %s %d  camera (%.2f, %.2f, %.2f)  lens %.0f  focus %.2f" % (
                sname, f, cp.x, cp.y, cp.z, cam.data.lens, cam.data.dof.focus_distance))
            for n in sorted(st.in_shot.get(sname, ())):
                c = st.cast.get(n)
                if c is None or not hasattr(c, "eye_point") or getattr(c, "head", None) is None:
                    continue
                eye = Vector(c.eye_point(f))
                x, y, _ = proj(cam, eye)
                hb = box_of(cam, [ob for ob in [c.head] + list(c.head.children_recursive)])
                body = box_of(cam, [ob for ob in c.objects()] + [ch for ob in c.objects() for ch in ob.children])
                d = eye - cp
                side = d.cross(Vector((0, 0, 1)))
                side = side.normalized() * 0.25 if side.length > 1e-6 else Vector((0.25, 0, 0))
                a, b = proj(cam, eye - side), proj(cam, eye + side)
                face = abs(a[0] - b[0]) / 100.0 * 540
                hy = c.head.matrix_world.to_euler().z
                nose = Vector((math.sin(hy), -math.cos(hy), 0.0))
                to_cam = Vector((cp.x - eye.x, cp.y - eye.y, 0.0))
                off = math.degrees(math.acos(max(-1.0, min(1.0, nose.dot(to_cam.normalized()))))) if to_cam.length else 0
                print("  %-16s eyes x %5.1f y %5.1f  head %s  body %s  face %3.0f px  off %5.1f  dist %5.2f  %s" % (
                    n, x, y, fmt(hb), fmt(body), face, off, d.length,
                    first_hit(scene, dg, cp, eye, own=_own(c)) or "clear"))
                for hand in ("right", "left"):
                    held = []
                    for rec in getattr(c, "_hand_items", []):
                        if not rec[0].hide_render:
                            held.append(rec[0])
                    if hand == "right":
                        for h in getattr(c, "_hands", {}).get("r", []):
                            for v in h.variants.values():
                                if not v.ob.hide_render:
                                    held.append(v.ob)
                    for ob in held:
                        print("    held %-24s %s  dist %.2f" % (ob.name, fmt(box_of(cam, [ob] + list(ob.children))),
                                                              (ob.matrix_world.translation - cp).length))
                    break
            for ob in bpy.data.objects:
                if ob.name.startswith("arrow_stuck") and not ob.hide_render:
                    w = ob.matrix_world.translation
                    if -12 < w.x < -5 and 19 < w.y < 26:
                        pts = []
                        for o in [ob] + list(ob.children_recursive):
                            if o.type == "MESH":
                                ev = o.evaluated_get(dg)
                                for v in ev.data.vertices:
                                    x, y, z = proj(cam, ev.matrix_world @ v.co)
                                    pts.append((x, y))
                        b = (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts),
                             max(p[1] for p in pts)) if pts else None
                        print("  arrow %-20s vertices %s" % (ob.name, fmt(b)))
                if ob.type == "LIGHT" and ob.name.endswith("_glow") and "efe_pn" in ob.name:
                    pass
            torch = getattr(st.cast.get("efe_pn"), "_legday_torch", None) if sname == "pn06_told" else None
            if torch is not None:
                tp = torch.matrix_world @ Vector((0, 0, 0.1))
                x, y, _ = proj(cam, tp)
                print("  torch head x %5.1f y %5.1f  box %s  blocked %s" % (
                    x, y, fmt(box_of(cam, [torch])), first_hit(scene, dg, cp, tp, own={torch.name}) or "clear"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
