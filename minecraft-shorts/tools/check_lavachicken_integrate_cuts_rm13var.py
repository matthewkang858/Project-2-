"""Checker (integration review, cuts lens): rm13's opening with RM13_LOOK_UP started earlier (a variant patched in
memory, no project file is edited). Prints the head's angle to the lens per frame and renders a few frames at
270x480 / 10 spp to out/test/check_lavachicken_integrate_cuts_rm13var_<d>_<ease>_f<frame>.png.

    $BPY -m tools.check_lavachicken_integrate_cuts_rm13var D EASE [frame ...]
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import bpy  # noqa: F401
    import render
    from mathutils import Vector
    from films import lavachicken_room as R

    d, ease = int(argv[0]), int(argv[1])
    frames = [int(a) for a in argv[2:]] or [871, 873, 875, 877, 879, 881]
    R.RM13_LOOK_UP = (d, ease, R.RM13_LOOK_UP[2])
    ses = render.Session("lavachicken", sky="under")
    scene, st = ses.scene, ses.result["stage"]
    p = st.cast["farmer_rm"]
    s = next(x for x in ses.film.shots if x.name == "rm13_face")
    cam = s.camera
    for f in range(871, 890):
        scene.frame_set(f)
        eye = p.eye_point(f)
        scene.frame_set(f)
        nose = (p.head.matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized()
        off = math.degrees(nose.angle((cam.matrix_world.translation - eye).normalized()))
        print("VAR %d/%d frame %d off-lens %5.1f" % (d, ease, f, off), flush=True)
    ses.configure(res=(270, 480), samples=10, threads=2)
    for f in frames:
        out = os.path.join(ROOT, "out", "test", "check_lavachicken_integrate_cuts_rm13var_%d_%d_f%04d.png" % (d, ease, f))
        ses.render_frame(f, out)
        print("WROTE", out, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
