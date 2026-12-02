"""Independent checker's probe (Six Seconds re-voice): keyed state of the CURRENT sequence code on the re-voiced
frames, for what the lead's director notes may have missed (keys of one shot landing inside another shot of the same
instance). Builds one sky through render.Session (as tools/sixseconds_geo does); writes nothing.

    $BPY tools/check_sixseconds_revoice_probe.py soul      # runner_br on br11 / br13 / br15 frames
    $BPY tools/check_sixseconds_revoice_probe.py wastes    # runner_pt in pt08 / pt09, brute_gt in gt04, pt05 stop
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import bpy  # noqa: F401,E402

from engine import characters as ch  # noqa: E402
import render  # noqa: E402

sky = sys.argv[1] if len(sys.argv) > 1 else "wastes"
if sky == "pitpatch":
    # the pit's timed constants set IN MEMORY to the lead's suggested values (nothing is written): what they key
    from films import sixseconds_pit as PIT
    PIT.RUNS6 = tuple((pts, off, drift) for (pts, _o, drift), off in zip(PIT.RUNS6, (292, 298, 304)))
    PIT.TOSS7, PIT.PEARL_THROW = int(sys.argv[2]) if len(sys.argv) > 2 else 328, 346
    PIT.PILE_LOBS = ((4, 0, 380), (5, 2, 383), (6, 1, 397))
    PIT.HIT9, PIT.AXE_DOWN = 436, 449
    PIT.THROWS20 = tuple((j, t, r, n, w) for (j, _t, r, n, w), t in zip(PIT.THROWS20, (961, 978, 988, 1003)))
ses = render.Session("sixseconds", sky="wastes" if sky == "pitpatch" else sky)
st, C = ses.result["stage"], ses.result["context"]
T = C.T


def pos(c, f):
    return tuple(round(v, 2) for v in c.pos_at(f))


def arm(c, f):
    return round(ch._val(c.arm_r, ch._ROT, 0, f), 3)


def span(name):
    return T[name].frame_start, T[name].frame_end


if sky == "pitpatch":
    r = st.cast["runner_pt"]
    print("TOSS7", PIT.TOSS7, "runner_pt head (x, z rot) 320-330:",
          [(f, round(ch._val(r.head, ch._ROT, 0, f), 3), round(ch._val(r.head, ch._ROT, 2, f), 3))
           for f in range(320, 331)])
    for tag, role in (("pt1", "piglin"), ("pt2", "piglin"), ("pt3", "piglin_xbow")):
        p = st.cast["%s_%s" % (role, tag)]
        print(tag, "admires", sorted(p._admires), "hand l", sorted(p._hand["l"], key=lambda h: h[0]))
        print("   arm_l.x on 440-452:", [(f, round(ch._val(p.arm_l, ch._ROT, 0, f), 2)) for f in range(440, 453)])
    print("lands / takes: pt_pearl_landed", C.memo.get("pt_pearl_landed"), "pt_lobs8", C.memo.get("pt_lobs8"))
if sky in ("pitpatch", "wastes"):
    # the pit piglins' admired ingot (left hand sprite) and left arm across the pt09 -> pt10 cut, as rendered
    scene = ses.scene
    for tag, role in (("pt1", "piglin"), ("pt2", "piglin"), ("pt3", "piglin_xbow")):
        p = st.cast["%s_%s" % (role, tag)]
        ob = p._items["l"].get("gold_ingot")
        row = []
        for f in (440, 444, 445, 446, 447, 448, 460, 480):
            scene.frame_set(f)
            row.append((f, "ingot" if (ob is not None and not ob.hide_render) else "-",
                        round(p.arm_l.rotation_euler[0], 2)))
        print("pt09/pt10 %s left hand:" % tag, row)
elif sky == "soul":
    r = st.cast["runner_br"]
    for shot in ("br11_boots", "br13_pillar", "br15_wait"):
        a, b = span(shot)
        print(shot, a, b)
        for f in list(range(a, b + 1, 4)) + [b]:
            print("   %4d pos %s yaw %.1f crouch %s arm_r.x %s" % (f, pos(r, f), math.degrees(r.yaw_at(f)),
                                                                r.crouching_at(f), arm(r, f)))
    ings = C.memo.get("br_ingots") or []
    for k, g in enumerate(ings, 1):
        print("ingot #%d thrown %s lands %s still %s" % (k, g["throw"], g["land"], g["still"]))
else:
    r = st.cast["runner_pt"]
    for shot in ("pt05_boots", "pt07_pearl", "pt08_gravel", "pt09_axe"):
        a, b = span(shot)
        print(shot, a, b)
        for f in list(range(a, b + 1, 3)) + [b]:
            print("   %4d pos %s yaw %.1f arm_r.x %s" % (f, pos(r, f), math.degrees(r.yaw_at(f)), arm(r, f)))
    bg = st.cast["brute_gt"]
    a, b = span("gt04_runin")
    print("gt04 brute_gt yaw", [(f, round(math.degrees(bg.yaw_at(f)), 1)) for f in range(a, b + 1, 4)])
    bp = st.cast["brute_pt"]
    for shot in ("pt09_axe", "pt10_smoke"):
        a, b = span(shot)
        print(shot, "brute_pt", [(f, pos(bp, f)) for f in range(a, b + 1, 6)])
    print("gt_wait_planted", C.memo.get("gt_wait_planted"), "gt_runner_out", C.memo.get("gt_runner_out"),
          "pt_pearl_landed", C.memo.get("pt_pearl_landed"), "pt_lobs8", C.memo.get("pt_lobs8"))
