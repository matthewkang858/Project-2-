"""The Hello, door_gold sequence after the re-voice (Dec 2): the timing of every keyed action of the sequence
against the new frames and words, measured on the built film (sky gold). Nothing is rendered or written.

    $BPY -m tools.hello_door_gold_revoice [--shots dg04,dg05,dg15,dg20,dg21,dg22,dg23] [--cam23 "dist,dist1,below,east,lens"]

Per shot (all frames read from the plan, C.T):
  dg04  Steve's crouch state frame by frame, his head pitch, the second "up" against the cut
  dg05  the child's nods, head pitch, the run's start, its head box against Steve's arm box in the frame
  dg15  the child's head: degrees off the lens (12 = AWAY, 70+ = LOOK), the camera's y (the push), per frame
  dg20  the door's angle, the child at "walked", its arrival, the nods, the gap flesh-head (px) to the cut
  dg21  his crouch (head height) per frame against "crouched" / "stayed" / "down"
  dg22  his head settle; the child's head pitch / yaw (the dip in the silence) per frame
  dg23  the close-up: head box, the rendered eyes (from the face's 8x8 grid), face width, per frame; the camera
--cam23 tries another close-up camera on the same axis (CLOSEUP's keys) and prints the same.
Prefix with `nice -n 12 timeout 290`.
"""
import argparse
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    ap = argparse.ArgumentParser(prog="tools.hello_door_gold_revoice")
    ap.add_argument("--shots", default="dg04,dg05,dg15,dg20,dg21,dg22,dg23")
    ap.add_argument("--cam23", help="dist,dist1,below,east,lens[,1 = linear[,side: the lens moved east]] for dg23; several: ';'")
    ap.add_argument("--flowers", action="store_true", help="dg23: project the flowers near the door")
    args = ap.parse_args(argv)
    want = set(args.shots.split(","))

    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    from films import hello_common as HC
    from films import hello_door_gold as G
    from tools.hello_door_gold_probe import hull_gap, _verts
    ses = render.Session("hello", sky="gold")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    S = {s.name: s for s in ses.film.shots}
    T = C.T
    cast = st.cast

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, Vector(p))
        return co.x * 100.0, (1.0 - co.y) * 100.0

    def box2d(cam, obs):
        pts = [proj(cam, v) for v in _verts(obs)]
        return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts))

    def head_obs(c):
        return [c.head] + list(c.head.children_recursive)

    def off_lens(c, cam):
        eye = c.eye_point(scene.frame_current)
        hy = c.head.matrix_world.to_euler().z
        nose = Vector((math.sin(hy), -math.cos(hy), 0.0))
        cp = cam.matrix_world.translation
        to_cam = Vector((cp.x - eye.x, cp.y - eye.y, 0.0)).normalized()
        return math.degrees(math.acos(max(-1.0, min(1.0, nose.dot(to_cam)))))

    def deg(v):
        return math.degrees(v)

    def words(name):
        return "  ".join("%s %d" % w for w in T[name].words)

    def face_eyes(c):
        """World points of the centres of the two eye-pixel pairs of a player's 8x8 face (columns 2 and 6 of 8,
        row 4.5 of 8 from the top), from the inner head box in the head's own space (front = -Y)."""
        inv = c.head.matrix_world.inverted()
        pts = []
        for ob in head_obs(c):
            if ob.type == "MESH" and not ob.hide_render and "hat" not in ob.name.lower():
                mw = ob.matrix_world
                pts += [inv @ (mw @ v.co) for v in ob.data.vertices]
        xs, ys, zs = [p.x for p in pts], [p.y for p in pts], [p.z for p in pts]
        x0, x1, y0, z0, z1 = min(xs), max(xs), min(ys), min(zs), max(zs)
        w, h = x1 - x0, z1 - z0
        z = z1 - 4.5 / 8.0 * h
        return [c.head.matrix_world @ Vector((x0 + k / 8.0 * w, y0, z)) for k in (2.0, 6.0)], (w, h)

    print("[dgr] words:")
    for n in ("dg04_hello", "dg05_nod", "dg15_a", "dg15_b", "dg15_c", "dg20_walkup", "dg21_crouch", "dg22_eyes",
              "dg23_closeup"):
        r = T[n]
        print("[dgr]   %-13s %4d-%4d  %s" % (n, r.frame_start, r.frame_end, words(n)))

    if "dg04" in want:
        r, s = T["dg04_hello"], S["dg04_hello"]
        steve = cast["steve_iron_dg"]
        row = []
        for f in range(r.frame_start, r.frame_end + 1):
            scene.frame_set(f)
            row.append("%d:%s%+.0f" % (f, "C" if steve.crouching_at(f) else "-", deg(steve.head.rotation_euler[0])))
        print("[dgr] dg04 crouch state / head pitch (deg):\n   " + " ".join(row))

    if "dg05" in want:
        r, s = T["dg05_nod"], S["dg05_nod"]
        kid, steve = cast["child_dg"], cast["steve_iron_dg"]
        arm = [steve.arm_l] + list(steve.arm_l.children_recursive)
        for f in range(r.frame_start, r.frame_end + 1):
            scene.frame_set(f)
            cam = s.camera
            hb = box2d(cam, head_obs(kid))
            ab = box2d(cam, arm)
            p = kid.pos_at(f)
            gap = hull_gap([proj(cam, v) for v in _verts(head_obs(kid))], [proj(cam, v) for v in _verts(arm)])
            print("[dgr] dg05 %d root (%.2f, %.2f) head pitch %+.0f  head x %.0f..%.0f y %.0f..%.0f  arm x %.0f..%.0f"
                  "  head-arm gap %.1f %%w" % (f, p.x, p.y, deg(kid.head.rotation_euler[0]), *hb, ab[0], ab[1], gap))

    if "dg15" in want:
        kid, him = cast["child_dg"], cast["watcher_dg"]
        for n in ("dg15_a", "dg15_b", "dg15_c"):
            r, s = T[n], S[n]
            row = []
            for f in range(r.frame_start, r.frame_end + 1):
                scene.frame_set(f)
                row.append("%d:%.0f" % (f, off_lens(kid, s.camera)))
            scene.frame_set(r.frame_start)
            y0 = s.camera.matrix_world.translation.y
            scene.frame_set(r.frame_end)
            y1 = s.camera.matrix_world.translation.y
            scene.frame_set(r.frame_start)
            hb = box2d(s.camera, head_obs(him))
            print("[dgr] %s camera y %.3f -> %.3f; him head x %.0f..%.0f y %.0f..%.0f; child head deg off the lens:"
                  "\n   %s" % (n, y0, y1, *hb, " ".join(row)))

    if "dg20" in want:
        r, s = T["dg20_walkup"], S["dg20_walkup"]
        kid, flesh = cast["child_dg2"], cast["rotten_flesh_dg"]
        doors = C.v._door_sets["house_a"]
        row = []
        for f in range(r.frame_start, r.frame_end + 1):
            scene.frame_set(f)
            p = kid.pos_at(f)
            a = deg(doors[0].rotation_euler[2] - doors[0]["closed_yaw"])
            row.append("%d:(%.2f,%.2f,%.2f)d%.0f" % (f, p.x, p.y, p.z, a))
        print("[dgr] dg20 child root and door angle:\n   " + " ".join(row))
        gaps = []
        for f in range(T["dg20_walkup"].at("waited"), r.frame_end + 1):
            scene.frame_set(f)
            cam = s.camera
            px = lambda v: (proj(cam, v)[0] * 5.4, proj(cam, v)[1] * 9.6)
            gaps.append("%d:%.0f" % (f, hull_gap([px(v) for v in _verts(flesh.copies)],
                                                  [px(v) for v in _verts(head_obs(kid))])))
        print("[dgr] dg20 flesh-head gap px at 540x960 from 'waited': " + " ".join(gaps))
        here = C.P("hello_child")
        arr = next((f for f in range(r.frame_start, r.frame_end + 1)
                    if (kid.pos_at(f) - Vector(here)).length < 0.01), None)
        print("[dgr] dg20 the child at his feet from %s" % arr)
        row = []
        for f in range(r.frame_start, r.frame_end + 1, 2):
            scene.frame_set(f)
            row.append("%d:%+.0f" % (f, deg(kid.head.rotation_euler[0])))
        print("[dgr] dg20 child head pitch: " + " ".join(row))

    if "dg21" in want:
        r, s = T["dg21_crouch"], S["dg21_crouch"]
        him = cast["watcher_dg"]
        row = []
        for f in range(r.frame_start, r.frame_end + 1):
            scene.frame_set(f)
            row.append("%d:%.3f%s" % (f, him.eye_point(f).z, "C" if him.crouching_at(f) else ""))
        print("[dgr] dg21 his eye height:\n   " + " ".join(row))
        scene.frame_set(r.frame_end)
        print("[dgr] dg21 end: his head box x %.0f..%.0f y %.0f..%.0f" % box2d(s.camera, head_obs(him)))

    if "dg22" in want:
        r, s = T["dg22_eyes"], S["dg22_eyes"]
        him, kid = cast["watcher_eyes_dg"], cast["child_dg2"]
        row = []
        for f in range(r.frame_start, r.frame_end + 1):
            scene.frame_set(f)
            kb = box2d(s.camera, head_obs(kid))
            row.append("%d: him %+.1f/%+.1f kid %+.1f/%+.1f kidbox x%.0f y%.0f..%.0f" % (
                f, deg(him.head.rotation_euler[0]), deg(him.head.rotation_euler[2]), deg(kid.head.rotation_euler[0]),
                deg(kid.head.rotation_euler[2]), kb[0], kb[2], kb[3]))
        print("[dgr] dg22 head pitch / yaw (deg):\n   " + "\n   ".join(row))
        scene.frame_set(r.frame_start + 20)
        eyes, _wh = face_eyes(him)
        print("[dgr] dg22 at %d: rendered eyes at %s; head box x %.0f..%.0f y %.0f..%.0f" % (
            r.frame_start + 20, ["(%.0f, %.0f)" % proj(s.camera, e) for e in eyes], *box2d(s.camera, head_obs(him))))

    if "dg23" in want:
        r, s = T["dg23_closeup"], S["dg23_closeup"]
        him, kid = cast["watcher_eyes_dg"], cast["child_dg2"]
        flowers = []
        if args.flowers:
            w = C.v.world
            for x in range(4, 22):
                for y in range(-6, 30):
                    for z in range(-1, 4):
                        b = w.block_id(x, y, z)
                        if b and any(k in b for k in ("daisy", "poppy", "dandelion", "tulip", "cornflower", "azure",
                                                      "allium", "orchid", "lily", "flower", "rose")):
                            flowers.append(((x + 0.5, y + 0.5, z + 0.35), b))
            print("[dgr] flowers: %s" % " ".join("%s@(%.1f,%.1f,%.1f)" % (b.split(":")[-1], *p) for p, b in flowers
                                                   if p[1] < 12))
        for spec in (args.cam23 or "now").split(";"):
            if spec != "now":
                v = [float(x) for x in spec.split(",")]
                eye = Vector(him.eye_point(r.frame_start))
                axis = (Vector(HC.CAMS["two_shot"]["pos"]) - eye).normalized()
                aim = tuple(eye + Vector((v[3], 0.0, -v[2])))
                s.lens(v[4], G.CLOSEUP["fstop"])
                side = Vector((v[6] if len(v) > 6 else 0.0, 0.0, v[7] if len(v) > 7 else 0.0))
                s.move(tuple(eye + axis * v[0] + side), aim, tuple(eye + axis * v[1] + side), aim,
                       ease="linear" if len(v) > 5 and v[5] == 1 else "ease_out")
            print("[dgr] dg23 camera: %s" % spec)
            for f in (r.frame_start, r.frame_start + 24, r.frame_end - 6):
                scene.frame_set(f)
                cam = s.camera
                eyes, (w, h) = face_eyes(him)
                e = [proj(cam, p) for p in eyes]
                hb = box2d(cam, head_obs(him))
                kb = box2d(cam, head_obs(kid))
                cp = cam.matrix_world.translation
                fl = ["%s(%.0f,%.0f)" % (b.split(":")[-1][:6], *proj(cam, p)) for p, b in flowers
                      if -15 < proj(cam, p)[0] < 115 and -5 < proj(cam, p)[1] < 105]
                from PIL import Image, ImageDraw
                from tools.hello_door_gold_probe import _hull
                masks = []
                for obs in (head_obs(him), head_obs(kid)):
                    m = Image.new("1", (540, 960), 0)
                    hull = _hull([(round(proj(cam, q)[0] * 5.4, 1), round(proj(cam, q)[1] * 9.6, 1)) for q in _verts(obs)])
                    ImageDraw.Draw(m).polygon(hull, fill=1)
                    masks.append(m)
                import numpy as np
                both = np.array(masks[0]) & np.array(masks[1])
                ys, xs = np.nonzero(both)
                over = ("%d px at x %.0f..%.0f y %.0f..%.0f %%" % (both.sum(), xs.min() / 5.4, xs.max() / 5.4,
                                                                  ys.min() / 9.6, ys.max() / 9.6)) if both.any() else "none"
                print("[dgr]   %d cam (%.2f, %.2f, %.2f) %.2f: eyes x %.1f / %.1f y %.1f  head x %.1f..%.1f y %.1f..%.1f"
                      " (%.0f px)  child head x %.0f.. y %.0f..  off %.0f  flowers %s  child over his head %s" % (
                          f, cp.x, cp.y, cp.z, (cp - Vector(him.eye_point(f))).length, e[0][0], e[1][0],
                          (e[0][1] + e[1][1]) / 2, *hb, (hb[1] - hb[0]) * 5.4, kb[0], kb[2], off_lens(him, cam),
                          " ".join(fl), over))
        scene.frame_set(r.frame_start)
        cam = s.camera
        eyes, _wh = face_eyes(him)
        mid = (eyes[0] + eyes[1]) / 2.0
        inv = him.head.matrix_world.inverted()
        view = (cam.matrix_world.to_quaternion() @ Vector((0.0, 0.0, -1.0))).normalized()
        cp = cam.matrix_world.translation
        fo = cam.data.dof.focus_object
        print("[dgr] dg23 %d: the eyes' midpoint %s (head-local %s); eye_point %s; head pivot %s; depth along the "
              "view: eyes %.3f, focus %s %.3f, focus_distance %.3f; head children %s" % (
                  r.frame_start, tuple(round(v, 3) for v in mid), tuple(round(v, 4) for v in inv @ mid),
                  tuple(round(v, 3) for v in him.eye_point(r.frame_start)),
                  tuple(round(v, 3) for v in him.head.matrix_world.translation), (mid - cp).dot(view),
                  fo.name if fo else None, ((fo.matrix_world.translation - cp).dot(view) if fo else -1),
                  cam.data.dof.focus_distance, [(o.name, o.type) for o in him.head.children]))
        if args.cam23:
            return 0
        for f in list(range(r.frame_start, r.frame_end + 1, 6)) + [r.frame_end - 8, r.frame_end - 6]:
            scene.frame_set(f)
            cam = s.camera
            eyes, (w, h) = face_eyes(him)
            e = [proj(cam, p) for p in eyes]
            hb = box2d(cam, head_obs(him))
            kb = box2d(cam, head_obs(kid))
            cp = cam.matrix_world.translation
            dist = (cp - Vector(him.eye_point(f))).length
            print("[dgr] dg23 %d cam (%.3f, %.3f, %.3f) %.3f from eye_point: eyes x %.1f / %.1f y %.1f / %.1f  "
                  "head x %.1f..%.1f y %.1f..%.1f (%.0f px wide)  child head x %.0f..%.0f y %.0f..%.0f  off %.0f" % (
                      f, cp.x, cp.y, cp.z, dist, e[0][0], e[1][0], e[0][1], e[1][1], *hb, (hb[1] - hb[0]) * 5.4,
                      *kb, off_lens(him, cam)))
        scene.frame_set(r.frame_start)
        print("[dgr] dg23 head sizes w %.3f h %.3f; his head pitch %+.1f yaw %+.1f; focus distance %.3f" % (
            w, h, deg(him.head.rotation_euler[0]), deg(him.head.rotation_euler[2]),
            s.camera.data.dof.focus_distance if not s.camera.data.dof.focus_object else -1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
