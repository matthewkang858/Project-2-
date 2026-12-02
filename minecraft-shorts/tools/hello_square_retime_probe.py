"""The Hello, square sequence, re-voiced (Dec 2): measure the square's four shots on the new frames without
rendering: per frame, where every figure's WHOLE body (all its meshes, held item included) and head land in the
picture, its world position, and its head's angle off the lens; plus the checks the re-timing is about.

    $BPY -m tools.hello_square_retime_probe                 # the checks (sq01 scan, sq09 walkers / gap / children
                                                             #   at his feet and behind the librarian, sq10 nods
                                                             #   and looks, sq11 runner), one gold build
    $BPY -m tools.hello_square_retime_probe sq09_watches:405,415,449 sq11_stare:501-512   # boxes per frame

x / y in % of the 540x960 frame (y from the top, as the Reels zones). Writes nothing. Prefix with
`nice -n 12 timeout 290`.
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
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def main(argv):
    """See the module docstring."""
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("hello", sky="gold")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, p)
        return co.x * 100.0, (1.0 - co.y) * 100.0

    def box(cam, obs):
        pts = []
        for ob in obs:
            if ob.type != "MESH":
                continue
            for corner in ob.bound_box:
                pts.append(proj(cam, ob.matrix_world @ Vector(corner)))
        if not pts:
            return None
        return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts))

    def body_obs(c):
        obs = [ob for ob in c.objects() if ob.type == "MESH"]
        held = getattr(c, "held", None)
        if held is not None:
            obs += [held] + [ob for ob in getattr(held, "children_recursive", []) if ob.type == "MESH"]
        return obs

    def head_obs(c):
        return [c.head] + list(c.head.children_recursive)

    def off_lens(c, cp):
        eye = c.eye_point(scene.frame_current)
        hy = c.head.matrix_world.to_euler().z
        nose = Vector((math.sin(hy), -math.cos(hy), 0.0))
        to_cam = Vector((cp.x - eye.x, cp.y - eye.y, 0.0))
        return math.degrees(math.acos(max(-1.0, min(1.0, nose.dot(to_cam.normalized())))))

    def pitch(c):
        return math.degrees(-c.head.rotation_euler.x)

    def fmt(b):
        return "x %6.1f..%6.1f y %5.1f..%5.1f" % b if b else "(no mesh)"

    def at(sname, f, who=None):
        s = shots[sname]
        scene.frame_set(f)
        cam = s.camera
        scene.camera = cam
        cp = cam.matrix_world.translation.copy()
        rows = {}
        names = who or sorted(st.in_shot.get(sname, ()))
        for n in names:
            c = st.cast.get(n)
            if c is None or not hasattr(c, "eye_point"):
                continue
            p = c.pos_at(f)
            rows[n] = dict(body=box(cam, body_obs(c)), head=box(cam, head_obs(c)), pos=(p.x, p.y),
                           off=off_lens(c, cp), pitch=pitch(c), eye=proj(cam, Vector(c.eye_point(f))))
        return cp, rows

    def dump(sname, frames):
        for f in frames:
            cp, rows = at(sname, f)
            print("\n[%s %d] camera (%.3f, %.3f, %.3f)" % (sname, f, cp.x, cp.y, cp.z))
            for n, r in rows.items():
                print("  %-16s body %s  head %s  at (%5.2f, %5.2f)  off %5.1f  pitch %5.1f" % (
                    n, fmt(r["body"]), fmt(r["head"]), r["pos"][0], r["pos"][1], r["off"], r["pitch"]))

    if argv:
        for q in argv:
            sname, fr = q.split(":")
            dump(sname, _frames(fr))
        return 0

    T = C.T
    # ---- sq01: Steve's scan (degrees off the lens) and the child's pitch, per 3 frames; the camera's travel
    r = T["sq01_guard"]
    print("\n==== sq01_guard %d-%d  words %s" % (r.frame_start, r.frame_end, r.words))
    prev = None
    for f in list(range(r.frame_start, r.frame_end + 1, 3)) + [r.frame_end]:
        cp, rows = at("sq01_guard", f, ["steve_iron_sq", "child_sq"])
        s_, k_ = rows["steve_iron_sq"], rows["child_sq"]
        step = (cp - prev).length if prev is not None else float("nan")
        prev = cp.copy()
        print("  %3d  steve off %5.1f eyes x %5.1f y %5.1f head %s | child off %5.1f pitch %5.1f head %s | cam y %.3f"
              % (f, s_["off"], s_["eye"][0], s_["eye"][1], fmt(s_["head"]), k_["off"], k_["pitch"], fmt(k_["head"]),
                 cp.y))
    s = shots["sq01_guard"]
    scene.frame_set(r.frame_start)
    a = s.camera.matrix_world.translation.copy()
    scene.frame_set(r.frame_start + 1)
    b = s.camera.matrix_world.translation.copy()
    scene.frame_set(r.frame_end)
    e = s.camera.matrix_world.translation.copy()
    print("  push: %.3f block in all, %.4f block on frame 1->2 (handheld included)" % ((e - a).length, (b - a).length))

    # ---- sq09: who touches the watcher's body box, per frame (a child's box that reaches above his knees, a
    # quarter of his height up from his feet, is OVER him; below that it passes at his feet); how much of each
    # child's in-frame box the librarian's box covers (she is 5.3 blocks out, they 7.8: she hides them); the
    # farmer's last root key and his end
    r = T["sq09_watches"]
    print("\n==== sq09_watches %d-%d  words %s" % (r.frame_start, r.frame_end, r.words))

    def clip(bx):
        return (max(bx[0], 0.0), min(bx[1], 100.0), max(bx[2], 0.0), min(bx[3], 100.0))

    def area(bx):
        return max(0.0, bx[1] - bx[0]) * max(0.0, bx[3] - bx[2])

    for f in range(r.frame_start, r.frame_end + 1):
        cp, rows = at("sq09_watches", f)
        w = rows["watcher_sq"]["body"]
        knee = w[3] - 0.25 * (w[3] - w[2])
        touch = []
        for n, row in rows.items():
            if n == "watcher_sq" or row["body"] is None:
                continue
            bx = row["body"]
            if bx[1] >= w[0] and bx[0] <= w[1] and bx[3] >= w[2] and bx[2] <= w[3]:
                touch.append(n if not n.startswith("kid") else ("kid_%s@feet" % n[-1] if bx[2] >= knee
                                                                 else "kid_%s OVER" % n[-1]))
        lib = clip(rows["librarian_sq"]["body"])
        hidden = []
        for n in ("kid_sq_a", "kid_sq_b"):
            kb = clip(rows[n]["body"])
            a = area(kb)
            if a <= 0.0:
                hidden.append("%s out " % n[-1])
                continue
            ov = area((max(kb[0], lib[0]), min(kb[1], lib[1]), max(kb[2], lib[2]), min(kb[3], lib[3])))
            hidden.append("%s %3.0f%%" % (n[-1], 100.0 * ov / a))
        gap = rows["farmer_sq9"]["body"][0] - w[1]
        # the gap at the watcher's own height: the farmer's mesh VERTICES (the evaluated, posed meshes) that land in
        # the watcher's y range, against his body box's right edge (the hat brim above his head is left out)
        cam = shots["sq09_watches"].camera
        dg = bpy.context.evaluated_depsgraph_get()
        xs = []
        for ob in body_obs(st.cast["farmer_sq9"]):
            ev = ob.evaluated_get(dg)
            mw = ev.matrix_world
            for v in ev.data.vertices:
                x, y = proj(cam, mw @ v.co)
                if w[2] <= y <= w[3]:
                    xs.append(x)
        gap_level = (min(xs) - w[1]) if xs else float("nan")
        line = "  %3d  touch %-28s hidden by her %s  farmer gap %5.1f %% (at his height %5.1f %%)" % (
            f, ",".join(touch) or "-", " ".join(hidden), gap, gap_level)
        for n in ("librarian_sq", "kid_sq_a", "kid_sq_b", "farmer_sq9"):
            bx = rows[n]["body"]
            line += "  %s x %5.1f..%5.1f" % (n.split("_")[0][:3] + n[-1], bx[0], bx[1])
        print(line)
    far = st.cast["farmer_sq9"]
    from engine import shots as SH
    ks = sorted({round(k.co.x, 2) for fc in SH.fcurves_of(far.root) if fc.data_path == "location"
                 for k in fc.keyframe_points})
    print("  farmer root keys %s .. %s ; at f1 %s ; at sq10 f0 %s" % (ks[:2], ks[-4:], tuple(round(v, 2) for v in
          far.pos_at(r.frame_end)), tuple(round(v, 2) for v in far.pos_at(T["sq10_grownups"].frame_start))))
    for n in ("librarian_sq", "kid_sq_a", "kid_sq_b"):
        c = st.cast[n]
        ks = sorted({round(k.co.x, 2) for fc in SH.fcurves_of(c.root) if fc.data_path == "location"
                     for k in fc.keyframe_points if k.co.x < T["sq10_grownups"].frame_start})
        print("  %s root keys %s .. %s" % (n, ks[:2], ks[-2:]))

    # ---- sq10: head pitch of the adults (the nods) and the child's off-lens angle, per 2 frames
    r = T["sq10_grownups"]
    print("\n==== sq10_grownups %d-%d  words %s" % (r.frame_start, r.frame_end, r.words))
    for f in range(r.frame_start, r.frame_end + 1, 2):
        cp, rows = at("sq10_grownups", f, ["farmer_sq9", "toolsmith_sq", "child_sq", "watcher_sq"])
        print("  %3d  farmer pitch %6.1f  toolsmith pitch %6.1f  child off %5.1f pitch %5.1f head %s  watcher body %s"
              % (f, rows["farmer_sq9"]["pitch"], rows["toolsmith_sq"]["pitch"], rows["child_sq"]["off"],
                 rows["child_sq"]["pitch"], fmt(rows["child_sq"]["head"]), fmt(rows["watcher_sq"]["body"])))

    # ---- sq11: the runner's whole body box per frame until it is out of the frame
    r = T["sq11_stare"]
    print("\n==== sq11_stare %d-%d  words %s" % (r.frame_start, r.frame_end, r.words))
    for f in range(r.frame_start, r.frame_end + 1):
        cp, rows = at("sq11_stare", f, ["kid_sq_a", "child_sq"])
        bx = rows["kid_sq_a"]["body"]
        inside = bx[1] > 0.0 and bx[0] < 100.0 and bx[3] > 0.0 and bx[2] < 100.0
        print("  %3d  runner body %s %s  off %5.1f  at (%5.2f, %5.2f) | child off %5.1f pitch %5.1f head %s" % (
            f, fmt(bx), "IN " if inside else "out", rows["kid_sq_a"]["off"], rows["kid_sq_a"]["pos"][0],
            rows["kid_sq_a"]["pos"][1], rows["child_sq"]["off"], rows["child_sq"]["pitch"], fmt(rows["child_sq"]["head"])))
        if not inside and f > r.frame_start + 20:
            break
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
