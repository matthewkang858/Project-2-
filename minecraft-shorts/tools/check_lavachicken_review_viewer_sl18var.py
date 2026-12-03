"""Reviewer probe (viewer lens): sl18_eating variants of the farmer, rendered as stills (nothing in the film files
changes): as built; crouching (Player.sneak) for the whole shot; standing BACK metres further from the glass (a
delta on his root). One build of the under sky. Output only under out/test/check_lavachicken_review_viewer/.

    $BPY -m tools.check_lavachicken_review_viewer_sl18var [frames=1151,1158] [back=0.35]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

OUT = os.path.join(ROOT, "out", "test", "check_lavachicken_review_viewer")


def main(argv):
    import bpy  # noqa: F401  (mathutils comes with bpy)
    import render
    from mathutils import Vector
    frames = [int(v) for v in (argv[0] if argv else "1151,1158").split(",")]
    back = float(argv[1]) if len(argv) > 1 else 0.35
    ses = render.Session("lavachicken", sky="under")
    ses.configure((360, 640), 8, 2, True)
    st = ses.result["stage"]
    shots = {s.name: s for s in ses.film.shots}
    s = shots["sl18_eating"]
    farmer = st.cast["farmer_sl"]
    cam = s.camera
    for f in frames:
        ses.render_frame(f, os.path.join(OUT, "sl18var_%d_a_asis.png" % f))
    # crouch for the shot
    farmer.sneak(s.frame_start, True)
    farmer.sneak(s.frame_end + 1, False)
    for f in frames:
        ses.render_frame(f, os.path.join(OUT, "sl18var_%d_b_crouch.png" % f))
    farmer.sneak(s.frame_start, False)
    # stand further back: away from the lens, level
    ses.scene.frame_set(frames[0])
    cp = cam.matrix_world.translation.copy()
    eye = Vector(farmer.eye_point(frames[0]))
    away = Vector((eye.x - cp.x, eye.y - cp.y, 0.0)).normalized() * back
    farmer.root.delta_location = away
    for f in frames:
        ses.render_frame(f, os.path.join(OUT, "sl18var_%d_c_back.png" % f))
    print("[sl18var] done, back", tuple(round(v, 3) for v in away))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]))
