"""Independent checker's probe for "Lava Chicken" (read-only: writes nothing but its printout and, with --render,
out/test/check_lavachicken_technical_*.png).

    $BPY -m tools.check_lavachicken_technical_probe [--sky under] [--render shot:frame,...] [--res 270x480]
                                                    [--samples 4]
"""
import argparse
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def vis(ob):
    """Rendered at the current frame (own hide_render; parents' hide_render ignored by Cycles? report both)."""
    return not ob.hide_render


def char_meshes(c):
    """Every mesh object of a cast member (Character: objects(); fixtures: objects / object)."""
    obs = []
    if hasattr(c, "objects") and callable(c.objects):
        try:
            obs = list(c.objects())
        except TypeError:
            obs = []
    elif hasattr(c, "objects"):
        obs = list(c.objects)
    if not obs and hasattr(c, "object"):
        obs = [c.object]
    return [o for o in obs if o is not None and o.type == "MESH"]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sky", default="under")
    ap.add_argument("--render", default="")
    ap.add_argument("--res", default="270x480")
    ap.add_argument("--samples", type=int, default=4)
    ap.add_argument("--checks", default="cast,helpers,cams,sign,chest,held,hidden")
    args = ap.parse_args(argv)
    import bpy
    from mathutils import Vector

    import render
    from films import lavachicken_set as LS
    t = time.time()
    ses = render.Session("lavachicken", sky=args.sky)
    print("[probe] built sky %s in %.1f s" % (args.sky, time.time() - t))
    res = ses.result
    st, C, film = res["stage"], res["context"], res["film"]
    scene = bpy.context.scene
    shots = {s.name: s for s in film.shots}
    order = sorted(film.shots, key=lambda s: s.frame_start)
    checks = set(args.checks.split(","))
    print("[probe] scene res %dx%d samples %d" % (scene.render.resolution_x, scene.render.resolution_y,
                                                  scene.cycles.samples))

    def shot_at(f):
        for s in order:
            if s.frame_start <= f <= s.frame_end:
                return s
        return None

    # ---------------------------------------------------------------- 1. the cast: distinct, registered, visibility
    if "cast" in checks:
        roots = {}
        print("\n== CAST (%d registered)" % len(st.cast))
        for name, c in sorted(st.cast.items()):
            meshes = char_meshes(c)
            root = getattr(c, "root", None) or getattr(c, "object", None)
            roots.setdefault(id(root), []).append(name)
            shots_in = [s.name for s in order if name in st.in_shot.get(s.name, ())]
            bad = []
            for s in order:
                want = s.name in shots_in
                for f in (s.frame_start, (s.frame_start + s.frame_end) // 2, s.frame_end):
                    scene.frame_set(f)
                    shown = any(vis(o) for o in meshes)
                    if shown != want:
                        bad.append("%s@%d %s" % (s.name, f, "shown" if shown else "HIDDEN"))
            print("  %-18s %3d meshes  in %s%s" % (name, len(meshes), ",".join(shots_in) or "-",
                                                  ("  VIS MISMATCH: " + "; ".join(bad[:6])) if bad else ""))
        dup = [v for v in roots.values() if len(v) > 1]
        print("  shared roots between cast names: %s" % (dup or "none"))

    # ---------------------------------------------------------------- 2. held items per frame (hold() / hand_item)
    if "held" in checks:
        print("\n== HELD ITEMS (visible item objects parented under the farmer's arms)")
        for name, frames in (("farmer_sl", (499, 520, 586, 779, 790, 804, 805, 850, 868, 946, 960, 966, 967, 977,
                                            1134, 1140, 1169)),
                             ("farmer_rm", (869, 900, 928, 945, 978, 990, 1051)),
                             ("farmer_rm2", (1052, 1066, 1089)),
                             ("farmer_fa", (80, 100, 132))):
            c = st.cast.get(name)
            if c is None:
                print("  %s: not in the cast" % name)
                continue
            arms = [c.arm_r, c.arm_l]
            items = []
            for a in arms:
                for o in a.children_recursive:
                    if o.type in ("MESH",) and not o.name.startswith(c.name + "_arm") and "sleeve" not in o.name:
                        items.append(o)
            row = []
            for f in frames:
                scene.frame_set(f)
                on = [o.name.replace(c.name + "_", "") for o in items if not o.hide_render]
                row.append("%d:%s" % (f, "+".join(sorted(set(on))) or "-"))
            print("  %s (%d item objects: %s)" % (name, len(items), ", ".join(sorted(o.name for o in items))[:200]))
            print("     " + "  ".join(row))

    # ---------------------------------------------------------------- 3. helpers read back
    if "helpers" in checks:
        print("\n== C.climb on farmer_rm2 (rm16): root location / yaw / arm swing")
        c = st.cast.get("farmer_rm2")
        if c is not None:
            for f in range(1044, 1092, 3):
                scene.frame_set(f)
                loc = c.root.matrix_world.translation
                yaw = c.root.matrix_world.to_euler().z
                print("  %4d  loc (%.2f, %.2f, %.2f)  yaw %.2f  arm_r x %.2f  leg_r x %.2f  head z %.2f" % (
                    f, loc.x, loc.y, loc.z, yaw, c.arm_r.rotation_euler.x,
                    getattr(c, "leg_r", c.arm_r).rotation_euler.x, c.head.matrix_world.translation.z))
        print("\n== cameras with C.window (fa03 crane, sl07 tilt, rm15 tilt): position / aim per frame")
        for name, frames in (("fa03_under", (133, 140, 150, 160, 163, 164, 165, 167, 168, 175, 194)),
                             ("sl07_ceiling", (416, 449, 451, 455, 465, 473, 480, 498)),
                             ("rm15_inside", (978, 1000, 1021, 1022, 1030, 1038, 1051)),
                             ("rm16_name", (1052, 1060, 1066, 1070, 1076, 1082, 1089)),
                             ("ga10_gary", (643, 660, 690, 707)), ("ga11_poof", (708, 730, 760, 778))):
            s = shots[name]
            cam = s.camera
            for f in frames:
                scene.frame_set(f)
                m = cam.matrix_world
                d = m.to_quaternion() @ Vector((0, 0, -1))
                fd = cam.data.dof.focus_distance
                fo = cam.data.dof.focus_object
                print("  %-12s %4d  pos (%.2f, %.2f, %.2f)  dir (%.2f, %.2f, %.2f)  lens %.0f  focus %s" % (
                    name, f, m.translation.x, m.translation.y, m.translation.z, d.x, d.y, d.z, cam.data.lens,
                    ("%.2f" % ((fo.matrix_world.translation - m.translation).length) if fo else "%.2f" % fd)))

    # ---------------------------------------------------------------- 4. sign words, chest lid
    if "sign" in checks:
        print("\n== SIGN words (ck.sign %s)" % C.ck.sign.name)
        row = []
        for f in (1, 168, 330, 1051, 1052, 1076, 1133, 1300):
            scene.frame_set(f)
            row.append("%d:%s" % (f, "blank" if C.ck.sign.hide_render else "WORDS"))
        print("  " + "  ".join(row))
    if "chest" in checks:
        ch = C.ck.chest
        print("\n== CHEST lid (%s)" % getattr(ch.lid, "name", None))
        row = []
        for f in (168, 779, 790, 791, 795, 803, 811, 812, 830, 869, 946, 1052, 1076, 1133):
            scene.frame_set(f)
            row.append("%d:%.2f%s" % (f, ch.lid.rotation_euler.x, "" if not ch.lid.hide_render else "(hid)"))
        print("  " + "  ".join(row))

    # ---------------------------------------------------------------- 5. cameras inside blocks / cutaways
    if "cams" in checks:
        print("\n== CAMERA POSITIONS vs blocks (first/mid/last + every 4th frame)")
        w = C.v.world
        cuts = LS.cut_cells(C.v)
        seen_by = {}
        for name, obs in C.v.cutaways.items():
            for s in order:
                scene.frame_set(s.frame_start + 1)
                if obs and not obs[0].visible_camera:
                    seen_by.setdefault(s.name, set()).add(name)
        for s in order:
            cam = s.camera
            bad = []
            for f in range(s.frame_start, s.frame_end + 1, 4):
                scene.frame_set(f)
                p = cam.matrix_world.translation
                if LS._solid(w, cuts, p.x, p.y, p.z, seen=seen_by.get(s.name, ())):
                    c = (int(math.floor(p.x)), int(math.floor(p.y)), int(math.floor(p.z)))
                    bad.append("%d in %s %s" % (f, c, LS.block_at(C.v, c)))
            scene.frame_set(s.frame_start)
            p = cam.matrix_world.translation
            print("  %-14s sees %-28s start (%.2f, %.2f, %.2f)  %s" % (
                s.name, ",".join(sorted(seen_by.get(s.name, ()))) or "-", p.x, p.y, p.z,
                ("INSIDE: " + "; ".join(bad[:4])) if bad else "clear"))

    # ---------------------------------------------------------------- 6. objects not in the cast that show
    if "hidden" in checks:
        print("\n== NON-CAST objects with animated hide_render (eggs, particles, fills, sign): shown frames")
        cast_obs = set()
        for c in st.cast.values():
            for o in char_meshes(c):
                cast_obs.add(o.name)
        anim = []
        for o in bpy.data.objects:
            ad = o.animation_data
            if o.name in cast_obs or ad is None or ad.action is None:
                continue
            from engine import shots as SH
            if any(fc.data_path == "hide_render" for fc in SH.fcurves_of(o)):
                anim.append(o)
        print("  %d objects" % len(anim))
        groups = {}
        for o in anim:
            on = []
            prev = None
            # step through keyframes of hide_render
            from engine import shots as SH
            fcs = [fc for fc in SH.fcurves_of(o) if fc.data_path == "hide_render"]
            ks = sorted({int(round(k.co.x)) for fc in fcs for k in fc.keyframe_points})
            spans = []
            for k in ks:
                v = fcs[0].evaluate(k)
                if v < 0.5 and prev is None:
                    prev = k
                elif v >= 0.5 and prev is not None:
                    spans.append((prev, k - 1))
                    prev = None
            if prev is not None:
                spans.append((prev, 10 ** 6))
            # which shots
            sh = sorted({shot_at(max(1, a)).name if shot_at(max(1, a)) else "?" for a, _b in spans})
            key = o.name.split("_")[0] + "_" + (o.name.split("_")[1] if "_" in o.name else "")
            groups.setdefault(key, []).append((o.name, spans[:4], sh))
        for key, rows in sorted(groups.items()):
            span_all = sorted({x for r in rows for x in r[2]})
            ex = rows[0]
            print("  %-28s x%-4d shots %s   e.g. %s %s" % (key, len(rows), ",".join(span_all), ex[0], ex[1]))

    # ---------------------------------------------------------------- 7. renders
    if args.render:
        W, H = (int(v) for v in args.res.split("x"))
        ses.configure((W, H), args.samples, 2, True)
        for spec in args.render.split(","):
            name, f = spec.split(":")
            path = os.path.join(ROOT, "out", "test", "check_lavachicken_technical_%s_%s_%s.png" % (name, f, args.sky))
            t = time.time()
            ses.render_frame(int(f), path)
            print("[probe] rendered %s frame %s -> %s in %.1f s" % (name, f, path, time.time() - t))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
