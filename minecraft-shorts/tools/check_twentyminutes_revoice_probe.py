"""Checker's probe (Twenty Minutes re-voice): time-dependent staging measured on the BUILT film, no render.

    $BPY -m tools.check_twentyminutes_revoice_probe

Nothing is written. Prints the memo, and per shot the positions / boxes / camera angles that the re-voice notes
claim (or should have claimed)."""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    os.environ["TWENTYMINUTES_STRICT"] = "1"
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    ses = render.Session("twentyminutes")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    by = {s.name: s for s in ses.film.shots}

    def box(c, s, f):
        scene.frame_set(f)
        cam = s.camera
        scene.camera = cam
        pts = []
        for o in c.objects():
            if o.type == "MESH" and not o.hide_render:
                pts += [o.matrix_world @ Vector(cn) for cn in o.bound_box]
        if not pts:
            return None
        pr = [world_to_camera_view(scene, cam, p) for p in pts]
        xs = [p.x * 100 for p in pr]
        ys = [(1 - p.y) * 100 for p in pr]
        return (min(xs), max(xs), min(ys), max(ys))

    def headbox(c, s, f):
        scene.frame_set(f)
        cam = s.camera
        scene.camera = cam
        pts = []
        for o in [c.head] + list(c.head.children_recursive):
            if o.type == "MESH" and not o.hide_render:
                pts += [o.matrix_world @ Vector(cn) for cn in o.bound_box]
        if not pts:
            return None
        pr = [world_to_camera_view(scene, cam, p) for p in pts]
        xs = [p.x * 100 for p in pr]
        ys = [(1 - p.y) * 100 for p in pr]
        return (min(xs), max(xs), min(ys), max(ys))

    def fmt(b):
        return "hidden" if b is None else "x%.0f-%.0f y%.0f-%.0f" % b

    def heading(s, f):
        scene.frame_set(f)
        m = s.camera.matrix_world
        d = m.to_3x3() @ Vector((0.0, 0.0, -1.0))
        return math.degrees(math.atan2(d.y, d.x)), math.degrees(math.asin(max(-1, min(1, d.z))))

    def focus_dist(s, f):
        scene.frame_set(f)
        cd = s.camera.data
        dof = cd.dof
        if dof.focus_object is not None:
            return (dof.focus_object.matrix_world.translation - s.camera.matrix_world.translation).length
        return dof.focus_distance

    print("== memo")
    for k, v in sorted(C.memo.items()):
        print("  %s = %s" % (k, v))

    cast = st.cast
    # ---------------------------------------------------------------- sq01
    s = by["sq01_afraid"]
    steve = cast["steve_sq"]
    print("\n== sq01 (%d-%d)" % (s.frame_start, s.frame_end))
    from films import twentyminutes_square as SQ
    tgt = SQ.STEVE_IN[1]
    for f in (1, 20, 29, 35, 45, 52, 59):
        p = steve.pos_at(f)
        print("  steve %d pos (%.2f, %.2f) to mark %.2f  head %s  body %s" % (
            f, p.x, p.y, math.hypot(p.x - tgt[0], p.y - tgt[1]), fmt(headbox(steve, s, f)), fmt(box(steve, s, f))))
    p60 = steve.pos_at(60)
    p59 = steve.pos_at(59)
    print("  steve on sq02's f0 (60): (%.2f, %.2f); jump across the cut %.2f" % (p60.x, p60.y, (p60 - p59).length))
    sp = [steve.pos_at(f) for f in (57, 58, 59)]
    print("  steve speed at the cut: %.2f blocks/s" % ((sp[2] - sp[0]).length / 2 * 24))
    for n in ("armorer_sq", "shepherd_sq"):
        c = cast[n]
        rows = []
        for f in (1, 10, 20, 25, 30, 35, 40, 45, 50, 55, 59):
            p = c.pos_at(f)
            hb = headbox(c, s, f)
            rows.append("%d:(%.1f,%.1f)%s" % (f, p.x, p.y, fmt(hb)))
        print("  %s %s" % (n, "  ".join(rows)))
    baby = cast["baby_sq"]
    print("  baby head %s" % "  ".join("%d:%s" % (f, fmt(headbox(baby, s, f))) for f in (1, 30, 59)))

    # ---------------------------------------------------------------- sq02
    s = by["sq02_imnot"]
    print("\n== sq02 (%d-%d), 'not' %d" % (s.frame_start, s.frame_end, C.at(s, "not")))
    rows = []
    for f in range(s.frame_start, s.frame_start + 24, 2):
        rows.append("%d:%s" % (f, fmt(box(steve, s, f))))
    print("  steve body " + "  ".join(rows))

    # ---------------------------------------------------------------- sq03
    s = by["sq03_grownups"]
    mom = cast["mom_sq"]
    print("\n== sq03 (%d-%d)" % (s.frame_start, s.frame_end))
    for f in (s.frame_start, 115, 121, 132, s.frame_end):
        print("  %d mom head %s baby head %s steve %s" % (f, fmt(headbox(mom, s, f)), fmt(headbox(baby, s, f)),
                                                         fmt(box(steve, s, f))))

    # ---------------------------------------------------------------- sq04_tilt
    s = by["sq04_tilt"]
    print("\n== sq04_tilt (%d-%d)" % (s.frame_start, s.frame_end))
    for f in range(s.frame_start, s.frame_end + 1, 3):
        h, p = heading(s, f)
        print("  %d heading %.1f pitch %+.1f focus %.2f baby head %s mom head %s" % (
            f, h, p, focus_dist(s, f), fmt(headbox(baby, s, f)), fmt(headbox(mom, s, f))))
    f = s.frame_end
    h, p = heading(s, f)
    print("  %d heading %.1f pitch %+.1f focus %.2f" % (f, h, p, focus_dist(s, f)))

    # ---------------------------------------------------------------- sq05
    s = by["sq05_wave"]
    print("\n== sq05 (%d-%d)" % (s.frame_start, s.frame_end))
    print("  baby z " + " ".join("%d:%.2f" % (f, baby.pos_at(f).z) for f in range(s.frame_start, s.frame_end + 1, 3)))
    for f in (s.frame_start, 219, 226, 232, 245, s.frame_end):
        print("  %d baby body %s" % (f, fmt(box(baby, s, f))))

    # ---------------------------------------------------------------- ce06
    s = by["ce06_bed"]
    print("\n== ce06 (%d-%d)" % (s.frame_start, s.frame_end))
    momc = cast["mom_ce"]
    z = cast["zombie_ce"]
    for f in range(s.frame_start, s.frame_end + 1, 7):
        h, p = heading(s, f)
        print("  %d heading %.1f pitch %+.1f  mom %s zombie %s" % (f, h, p, fmt(headbox(momc, s, f)),
                                                                   fmt(headbox(z, s, f))))

    # ---------------------------------------------------------------- ce23
    s = by["ce23_afraid"]
    narr = cast["narrator_ce"]
    ze = Vector(C.zombie_eye)
    print("\n== ce23 (%d-%d): the narrator's head to the zombie (flat degrees)" % (s.frame_start, s.frame_end))
    rows = []
    for f in range(s.frame_start, s.frame_start + 14):
        scene.frame_set(f)
        m = narr.head.matrix_world
        fwd = m.to_3x3() @ Vector((0.0, -1.0, 0.0))
        fwd.z = 0
        d = ze - m.translation
        d.z = 0
        rows.append("%d:%.0f" % (f, math.degrees(fwd.angle(d))))
    print("  " + " ".join(rows))

    # ---------------------------------------------------------------- gm12
    s = by["gm12_iron"]
    st12 = cast["steve_gm"]
    print("\n== gm12 (%d-%d), 'and' %d" % (s.frame_start, s.frame_end, C.at(s, "and")))
    for f in (s.frame_start, 561, 566, 571, 576, 581, 584, s.frame_end):
        p = st12.pos_at(f)
        print("  %d steve (%.2f, %.2f) body %s head %s" % (f, p.x, p.y, fmt(box(st12, s, f)), fmt(headbox(st12, s, f))))
    bg = cast["baby_gm"]
    print("  baby head %s" % fmt(headbox(bg, s, s.frame_end)))

    # ---------------------------------------------------------------- gp14 / gp15 / gp20 / gp22
    s = by["gp14_gap"]
    bgp = cast["baby_gp"]
    print("\n== gp14 (%d-%d)" % (s.frame_start, s.frame_end))
    print("  baby z " + " ".join("%d:%.2f" % (f, bgp.pos_at(f).z) for f in range(s.frame_start, s.frame_end + 1, 2)))
    s = by["gp15_fit"]
    cl = cast["cleric_gp"]
    print("\n== gp15 (%d-%d)" % (s.frame_start, s.frame_end))
    print("  cleric y " + " ".join("%d:%.2f" % (f, cl.pos_at(f).y) for f in range(s.frame_start, s.frame_end + 1, 2)))
    print("  baby y " + " ".join("%d:%.2f" % (f, bgp.pos_at(f).y) for f in range(s.frame_start, s.frame_end + 1, 2)))
    for f in (s.frame_start, 695, 700, 705, 710, s.frame_end):
        print("  %d cleric head %s baby head %s" % (f, fmt(headbox(cl, s, f)), fmt(headbox(bgp, s, f))))
    s = by["gp22_step"]
    s22 = cast["steve_gp"]
    print("\n== gp22 (%d-%d)" % (s.frame_start, s.frame_end))
    for f in (s.frame_start, 1037, 1040, 1045, 1050, s.frame_end):
        print("  %d steve body %s" % (f, fmt(box(s22, s, f))))

    # ---------------------------------------------------------------- gr18
    s = by["gr18_bounce"]
    bgr = cast["baby_gr"]
    print("\n== gr18 (%d-%d)" % (s.frame_start, s.frame_end))
    print("  baby z " + " ".join("%d:%.2f" % (f, bgr.pos_at(f).z) for f in range(s.frame_start, s.frame_end + 1, 2)))

    # ---------------------------------------------------------------- gr21
    s = by["gr21_count"]
    sg = cast["steve_gr"]
    print("\n== gr21 (%d-%d): Steve's head heading (deg ccw from east)" % (s.frame_start, s.frame_end))
    rows = []
    for f in range(s.frame_start, s.frame_end + 1, 2):
        scene.frame_set(f)
        m = sg.head.matrix_world
        fwd = m.to_3x3() @ Vector((0.0, -1.0, 0.0))
        rows.append("%d:%.0f" % (f, math.degrees(math.atan2(fwd.y, fwd.x))))
    print("  " + " ".join(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
