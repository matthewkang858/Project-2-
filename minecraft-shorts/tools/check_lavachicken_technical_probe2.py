"""Independent checker's second probe for "Lava Chicken" (prints only)."""
import sys, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def main():
    import bpy
    import render
    from engine import shots as SH
    ses = render.Session("lavachicken", sky="under")
    st, C = ses.result["stage"], ses.result["context"]
    scene = bpy.context.scene
    lava = st.cast["cooker_lava"]
    obs = list(lava.objects()) if callable(getattr(lava, "objects", None)) else list(lava.objects)
    print("lava objects:", len(obs), type(lava).__name__)
    for f in (22, 100, 230, 300):
        scene.frame_set(f)
        on = [o.name for o in obs if not o.hide_render]
        print("  frame %d lava objects shown: %d %s" % (f, len(on), on[:12]))
    lights = [o for o in obs if o.type == "LIGHT"]
    print("  lava lights:", [(o.name) for o in lights])
    for o in obs[:40]:
        fcs = [fc for fc in SH.fcurves_of(o) if fc.data_path == "hide_render"]
        if not fcs:
            print("   no hide_render keys:", o.name, o.type, o.hide_render)
    c = st.cast["farmer_rm2"]
    print("farmer_rm2 root loc keys (z):")
    for fc in SH.fcurves_of(c.root):
        if fc.data_path == "location" and fc.array_index == 2:
            print("  ", [(round(k.co.x, 2), round(k.co.y, 2), k.interpolation) for k in fc.keyframe_points][:30])
    for f in range(1043, 1058):
        scene.frame_set(f)
        print("  %d z %.3f hidden %s" % (f, c.root.matrix_world.translation.z, c.head.hide_render))
    # sparkles across sl08 -> ga09 and crumbs into rm15
    for prefix, frames in (("fx_happy", (570, 586, 587, 590, 600, 1169, 1170, 1180)),
                           ("cf_item_cooked", (944, 960, 966, 970, 977, 978, 985, 990, 1000))):
        parts = [o for o in bpy.data.objects if o.name.startswith(prefix)]
        row = []
        for f in frames:
            scene.frame_set(f)
            row.append("%d:%d" % (f, sum(1 for o in parts if not o.hide_render)))
        print(prefix, len(parts), "  ".join(row))
    # where are sl18 sparkles vs sl19 chick
    me = st.cast["me_sl"]
    for f in (1150, 1170):
        scene.frame_set(f)
        print("me_sl at %d: %s" % (f, tuple(round(v, 2) for v in me.root.matrix_world.translation)))
    happy = [o for o in bpy.data.objects if o.name.startswith("fx_happy_villager_114")]
    scene.frame_set(1172)
    print("sparkles shown at 1172:", [(o.name, tuple(round(v, 2) for v in o.matrix_world.translation)) for o in happy if not o.hide_render][:6])


main()
