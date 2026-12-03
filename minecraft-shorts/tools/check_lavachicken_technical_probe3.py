"""Independent checker's third probe for "Lava Chicken" (prints only)."""
import sys, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def main():
    import bpy
    from bpy_extras.object_utils import world_to_camera_view as w2c
    import render
    ses = render.Session("lavachicken", sky="under")
    st, C, film = ses.result["stage"], ses.result["context"], ses.result["film"]
    scene = bpy.context.scene
    shots = {s.name: s for s in film.shots}
    rm, sl = st.cast["farmer_rm"], st.cast["farmer_sl"]
    print("arm_r rotation x/y (farmer_rm keyed by rm13 | farmer_sl keyed by sl14):")
    for f in range(944, 972, 2):
        scene.frame_set(f)
        print("  %d  rm %.2f %.2f   sl %.2f %.2f   head pitch rm %.2f sl %.2f" % (
            f, rm.arm_r.rotation_euler.x, rm.arm_r.rotation_euler.y, sl.arm_r.rotation_euler.x,
            sl.arm_r.rotation_euler.y, rm.head.rotation_euler.x, sl.head.rotation_euler.x))
    # eye points of both at the crumb frames
    for f in (946, 955, 966):
        print("  eye %d rm %s sl %s" % (f, tuple(round(v, 3) for v in rm.eye_point(f)), tuple(round(v, 3) for v in sl.eye_point(f))))
    # fa04 egg
    egg = [o for o in bpy.data.objects if o.name.startswith("mom_fa_egg_250")]
    s = shots["fa04_mom"]
    for f in (249, 250, 252, 255, 258, 259, 260):
        scene.frame_set(f)
        for o in egg:
            if o.type != "MESH" and not o.children:
                continue
            p = o.matrix_world.translation
            co = w2c(scene, s.camera, p)
            foc = s.camera.data.dof.focus_object
            fd = (foc.matrix_world.translation - s.camera.matrix_world.translation).length if foc else s.camera.data.dof.focus_distance
            print("  egg %s %d hidden %s at (%.2f %.2f %.2f) frame x %.0f%% y %.0f%% dist %.2f focus %.2f f/%.1f" % (
                o.name, f, o.hide_render, p.x, p.y, p.z, 100 * co.x, 100 * (1 - co.y), (p - s.camera.matrix_world.translation).length, fd, s.camera.data.dof.aperture_fstop))
    # mom head in frame
    mom = st.cast["mom_fa"]
    for f in (197, 250):
        scene.frame_set(f)
        co = w2c(scene, s.camera, mom.head.matrix_world.translation)
        print("  mom head %d x %.0f%% y %.0f%%" % (f, 100 * co.x, 100 * (1 - co.y)))
    # nu05_pop hero egg and newborn
    s = shots["nu05_pop"]
    me = st.cast["me_nu"]
    eggs = [o for o in bpy.data.objects if o.name.startswith("cooker_egg_322")]
    for f in (322, 323, 324, 325, 326, 327, 328, 344):
        scene.frame_set(f)
        row = []
        for o in eggs:
            if not o.hide_render and o.type == "MESH":
                co = w2c(scene, s.camera, o.matrix_world.translation)
                row.append("%s x %.0f y %.0f" % (o.name[-6:], 100 * co.x, 100 * (1 - co.y)))
        mev = any(not ob.hide_render for ob in me.objects() if ob.type == "MESH")
        co = w2c(scene, s.camera, me.head.matrix_world.translation)
        print("  nu05 %d egg %s | me_nu shown %s at x %.0f y %.0f" % (f, row, mev, 100 * co.x, 100 * (1 - co.y)))
    # gary growth
    g, big = st.cast["gary_ga"], st.cast["gary_big_ga"]
    for f in (721, 722, 723, 724, 725, 726, 748, 749):
        scene.frame_set(f)
        print("  ga11 %d gary %s big %s" % (f, any(not o.hide_render for o in g.objects() if o.type == "MESH"),
                                          [o.name.replace("gary_big_ga_", "") for o in bpy.data.objects if o.name.startswith("gary_big_ga") and o.type == "MESH" and not o.hide_render][:4]))


main()
