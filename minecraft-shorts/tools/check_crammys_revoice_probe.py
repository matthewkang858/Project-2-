"""Independent checker's probe (The Crammys re-voice). No render, nothing written but stdout.

    $BPY -m tools.check_crammys_revoice_probe gold            # gd06's focus keys and where the focus is at its end;
                                                              # gd05's move: totem size on "Crammys", the north post
                                                              # in frame, under the stub's clock and a hold-move
    $BPY -m tools.check_crammys_revoice_probe rd07 4.4        # rd07 with RD07_STEVE_D0 = 4.4 (in memory only):
                                                              # the memo, Steve / zombie in frame and their gap
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _proj(scene, cam, p):
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    co = world_to_camera_view(scene, cam, Vector(p))
    return co.x * 100.0, (1.0 - co.y) * 100.0, co.z


def gold():
    import bpy  # noqa: F401  (mathutils comes with it)
    import render
    from films import crammys_common as CC
    ses = render.Session("crammys", sky="gold")
    scene = ses.scene
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    st, C = ses.result["stage"], ses.result["context"]
    shots = {x.name: x for x in ses.film.shots}

    s = shots["gd06_line"]
    print("gd06 focus keys (frame, target, rack frames):")
    for f, anchor, rack in s._focus_keys:
        print("   %4d  %-40s %d" % (f, getattr(anchor, "name", anchor), rack))
    steve = st.cast["steve_gd"]
    sunny = st.cast["sunny_gd"]
    cam = s.camera
    for f in (318, 321, 326, 330, 334, 340, 350, 358):
        scene.frame_set(f)
        cp = cam.matrix_world.translation
        fd = cam.data.dof.focus_distance
        fo = cam.data.dof.focus_object
        if fo is not None:
            fd = (fo.matrix_world.translation - cp).length
        eye = steve.eye_point(f)
        d_st = math.dist(tuple(cp), tuple(eye))
        su_item = sunny.item("right", f)
        d_su = (su_item.matrix_world.translation - cp).length if su_item is not None else float("nan")
        print("   f%d focus at %.2f m: Steve's eyes %.2f, Sunny's pumpkin %.2f  (focus object %s)"
              % (f, fd, d_st, d_su, getattr(fo, "name", None)))

    s = shots["gd05_trophy"]
    t = C.bd._totem
    lantern = (-7.5, 3.5, 2.5)                       # the north post's top (-8, 3): the last lantern's cell centre
    print("gd05 (f0 %d, f1 %d, 'Crammys' %d, 'biggest' %d, 'party' %d, lantern placed %d):"
          % (s.frame_start, s.frame_end, C.at(s, "Crammys"), C.at(s, "biggest"), C.at(s, "party"),
             s.frame_start + int(round(CC.CS.CAMERAS["b05"]["place_at"] * (s.frame_end - s.frame_start)))))

    def report(label):
        print("  " + label)
        prev = None
        for f in range(s.frame_start, s.frame_end + 1, 3):
            scene.frame_set(f)
            cam = s.camera
            cp = cam.matrix_world.translation.copy()
            sp = (cp - prev).length * 24.0 if prev is not None else 0.0
            prev = cp
            xs, ys = [], []
            for cn in t.sprite.bound_box:
                x, y, _z = _proj(scene, cam, t.sprite.matrix_world @ __import__("mathutils").Vector(cn))
                xs.append(x)
                ys.append(y)
            lx, ly, lz = _proj(scene, cam, lantern)
            print("   f%d cam (%.2f, %.2f, %.2f) speed %.1f b/s  totem x %.0f-%.0f y %.0f-%.0f (%.0f %% high)  "
                  "north post top x %.0f y %.0f %s" % (f, cp.x, cp.y, cp.z, sp / 3.0, min(xs), max(xs), min(ys),
                                                     max(ys), max(ys) - min(ys), lx, ly,
                                                     "IN" if 0 <= lx <= 100 and 0 <= ly <= 100 and lz > 0 else "out"))
    report("as built (set:b05, ease_out):")
    # the lead's note: hold on the totem to "Crammys", then the move (C.timing_hold_move, 'smooth') to the cut
    timing = C.timing_hold_move(C.at(s, "Crammys"), s.frame_end, f0=s.frame_start, creep=0.0)
    s._u = lambda frame, _t=timing: min(1.0, max(0.0, float(_t(frame))))
    s._ease = "linear"
    s._bake()
    report("with the lead's fix: held to 'Crammys', then 'smooth' to the cut:")


def rd07(d0):
    import bpy  # noqa: F401
    from films import crammys_road as R
    R.RD07_STEVE_D0 = float(d0)
    import render
    ses = render.Session("crammys", sky="night")
    scene = ses.scene
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    st, C = ses.result["stage"], ses.result["context"]
    s = {x.name: x for x in ses.film.shots}["rd07_chased"]
    print("RD07_STEVE_D0 = %s: memo %s" % (d0, C.memo.get("rd07_frames")))
    print("words", C.T["rd07_chased"].words)
    steve, z = st.cast["steve_rd"], st.cast["zombie_rd"]
    for f in range(s.frame_start, s.frame_end + 1, 2):
        scene.frame_set(f)
        ps, pz = steve.pos_at(f), z.pos_at(f)
        ex, ey, _ = _proj(scene, s.camera, steve.eye_point(f))
        zx, zy, _ = _proj(scene, s.camera, z.eye_point(f))
        print("   f%d Steve (%.2f, %.2f) eyes x %.0f y %.0f | zombie (%.2f, %.2f) eyes x %.0f y %.0f | gap %.2f"
              % (f, ps.x, ps.y, ex, ey, pz.x, pz.y, zx, zy, math.dist((ps.x, ps.y), (pz.x, pz.y))))


if __name__ == "__main__":
    if sys.argv[1] == "gold":
        gold()
    else:
        rd07(sys.argv[2] if len(sys.argv) > 2 else 3.0)
