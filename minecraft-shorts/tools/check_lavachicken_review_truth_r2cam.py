"""Review probe (Minecraft truth, round 2): sl18_eating's first frames with the lens nudged (a delta on the camera
object only; nothing in the film files changes), to find the smallest change that keeps the cut-away end column's
black gap out of the lower-left corner on 1141-1146. One build of the under sky, 360x640 / 8 spp stills, and the
count of near-black pixels (luma < 25) in the lower-left corner (y > 540, x < 120 of 360x640) of each.
Output only under out/test/check_lavachicken_review_truth_r2/.

    $BPY -m tools.check_lavachicken_review_truth_r2cam [frame=1141] [variants=asis,z+0.02,x-0.015]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

OUT = os.path.join(ROOT, "out", "test", "check_lavachicken_review_truth_r2")


def dark(path):
    import numpy as np
    from PIL import Image
    im = np.asarray(Image.open(path).convert("RGB").resize((360, 640))).astype(float).mean(axis=2)
    return int((im[540:, :120] < 25).sum())


def main(argv):
    import bpy  # noqa: F401
    import render
    from mathutils import Vector
    frame = int(argv[0]) if argv else 1141
    variants = (argv[1] if len(argv) > 1 else "asis,z+0.02,x-0.015").split(",")
    ses = render.Session("lavachicken", sky="under")
    ses.configure((360, 640), 8, 2, True)
    shots = {s.name: s for s in ses.film.shots}
    cam = shots["sl18_eating"].camera
    for v in variants:
        d = Vector((0.0, 0.0, 0.0))
        if v != "asis":
            axis, amount = v[0], float(v[1:])
            d["xyz".index(axis)] = amount
        cam.delta_location = d
        p = os.path.join(OUT, "cam_sl18_%d_%s.png" % (frame, v.replace("+", "p").replace("-", "m")))
        ses.render_frame(frame, p)
        print("[r2cam]", frame, v, "dark lower-left px:", dark(p))
    cam.delta_location = Vector((0.0, 0.0, 0.0))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]))
