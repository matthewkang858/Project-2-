"""The Hello re-voiced: what the sequences' CURRENT code does against the new frames (the lead's notes are made
from this): the film built for one sky, then per shot the frames where keyed actions start and end, against the
words. Nothing is rendered.

    $BPY -m tools.hello_revoice_probe [--sky gold|night|meadow|dawn]     (default: gold and night, one build each)
"""
import sys


def last_key(ob, path="location"):
    ad = ob.animation_data
    if not ad or not ad.action:
        return None
    from engine import shots
    ks = [k.co.x for fc in shots.fcurves_of(ob) if fc.data_path == path for k in fc.keyframe_points]
    return max(ks) if ks else None


def keys_between(ob, a, b, path="location"):
    from engine import shots
    return sorted({round(k.co.x, 1) for fc in shots.fcurves_of(ob) if fc.data_path == path
                   for k in fc.keyframe_points if a <= k.co.x <= b})


def main(argv):
    import bpy  # noqa: F401  (mathutils comes with it)
    import render
    from mathutils import Vector
    skies = [argv[argv.index("--sky") + 1]] if "--sky" in argv else ["gold", "night"]
    for sky in skies:
        ses = render.Session("hello", sky=sky)
        C = ses.result["context"]
        cast = C.st.cast
        T = C.T
        print("==== sky", sky)
        if sky == "gold":
            r = T["sq09_watches"]
            far = cast["farmer_sq9"]
            print("sq09 %d-%d: farmer root keys %s (last %s); farmer at f1 %s, at sq10 f0 %s" % (
                r.frame_start, r.frame_end, keys_between(far.root, r.frame_start - 60, T["sq10_grownups"].frame_end)[-6:],
                last_key(far.root), tuple(round(v, 2) for v in far.pos_at(r.frame_end)),
                tuple(round(v, 2) for v in far.pos_at(T["sq10_grownups"].frame_start))))
            for k in ("kid_sq_a", "kid_sq_b", "librarian_sq"):
                c = cast[k]
                print("   %s x at f0 %.2f, at 'stands' %.2f, at f1 %.2f" % (k, c.pos_at(r.frame_start).x, c.pos_at(r.at("stands")).x,
                                                                   c.pos_at(r.frame_end).x))
            r = T["sq11_stare"]
            k1 = cast["kid_sq_a"]
            print("sq11 %d-%d: runner at f0 %s, at 'back' %d %s, at f1 %s" % (
                r.frame_start, r.frame_end, tuple(round(v, 2) for v in k1.pos_at(r.frame_start)), r.at("back"),
                tuple(round(v, 2) for v in k1.pos_at(r.at("back"))), tuple(round(v, 2) for v in k1.pos_at(r.frame_end))))
            r = T["dg20_walkup"]
            kid = cast["child_dg2"]
            here = Vector(C.P("hello_child"))
            arrive = next((f for f in range(r.frame_start, r.frame_end + 1) if (kid.pos_at(f) - here).length < 0.02), None)
            print("dg20 %d-%d: door opens %d, child at his feet on %s ('waited' %d, 'hello' %d), root keys last %s" % (
                r.frame_start, r.frame_end, r.at("morning") - 2, arrive, r.at("waited"), r.at("hello"), last_key(kid.root)))
            r = T["dg21_crouch"]
            him = cast["watcher_dg"]
            down = next((f for f in range(r.frame_start, r.frame_end + 1) if him.crouching_at(f)), None)
            print("dg21 %d-%d: down (crouching_at) from %s; 'stayed' %d, 'down' %d" % (r.frame_start, r.frame_end, down,
                                                                                    r.at("stayed"), r.at("down")))
            cam = ses.scene.camera
            for n in ("dg15_a", "dg15_c"):
                r = T[n]
                for f in (r.frame_start, r.frame_end):
                    ses.scene.frame_set(f)
                    print("%s frame %d: camera at %s" % (n, f, tuple(round(v, 3) for v in cam.matrix_world.translation)))
        if sky == "meadow":
            r = T["me06_leave"]
            st = cast["steve_diamond_me"]
            print("me06 %d-%d: Steve y at f0 %.1f, at 'woods' %d %.1f, at f1 %.1f" % (r.frame_start, r.frame_end,
                  st.pos_at(r.frame_start).y, r.at("woods"), st.pos_at(r.at("woods")).y, st.pos_at(r.frame_end).y))
            r = T["me14_pyramid"]
            k = cast["child_me3"]
            print("me14 %d-%d: child root keys first %s last %s ('in' %d)" % (r.frame_start, r.frame_end,
                  keys_between(k.root, 0, 2000)[:1], last_key(k.root), r.at("in")))
        if sky == "night":
            for line in C.memo.get("dn_log", []):
                print("  ", line)
            r = T["dn02_fight"]
            stv = cast["steve_iron_dn"]
            print("dn02 %d-%d: 'fought' %d 'zombie' %d 'knocked' %d 'door' %d; steve root keys %s" % (
                r.frame_start, r.frame_end, r.at("fought"), r.at("zombie"), r.at("knocked"), r.at("door"),
                keys_between(stv.root, 0, r.frame_end)))
            r = T["dn18_knock"]
            print("dn18 %d-%d words %s" % (r.frame_start, r.frame_end, r.words))
            r = T["dn19_beside"]
            print("dn19 %d-%d words %s" % (r.frame_start, r.frame_end, r.words))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
