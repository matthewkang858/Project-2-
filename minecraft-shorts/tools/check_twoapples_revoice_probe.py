"""Checker's probe (Two Apples re-voice): root position, root rotation (yaw = z, tip = y, in degrees) and the head's yaw
relative to the body for cast members on given frames. One build of one sky; nothing written but stdout.

    $BPY -m tools.check_twoapples_revoice_probe --sky under --who zombie_bx23 --frames 1036,1040,1044,1048
"""
import argparse
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    ap = argparse.ArgumentParser(prog="tools.check_twoapples_revoice_probe")
    ap.add_argument("--sky", required=True)
    ap.add_argument("--who", action="append", default=[], help="NAME (repeat with --frames for each)")
    ap.add_argument("--frames", action="append", default=[], help="a-b or a,b,c per --who")
    args = ap.parse_args(argv)

    import render
    ses = render.Session("twoapples", sky=args.sky)
    scene, st = ses.scene, ses.result["stage"]
    for i, name in enumerate(args.who):
        spec = args.frames[i] if i < len(args.frames) else ""
        if "-" in spec:
            a, b = (int(v) for v in spec.split("-"))
            frames = list(range(a, b + 1))
        else:
            frames = [int(v) for v in spec.split(",") if v]
        c = st.cast[name]
        print("\n[probe] %s" % name)
        for f in frames:
            scene.frame_set(f)
            m = c.root.matrix_world
            e = m.to_euler()
            p = m.translation
            hy = c.head.matrix_world.to_euler().z if getattr(c, "head", None) is not None else float("nan")
            rel = math.degrees((hy - e.z + math.pi) % (2 * math.pi) - math.pi)
            print("  %4d  root (%6.2f, %6.2f, %6.2f)  yaw %7.1f  tip-x %6.1f tip-y %6.1f  head-vs-body %6.1f  %s" % (
                f, p.x, p.y, p.z, math.degrees(e.z), math.degrees(e.x), math.degrees(e.y), rel,
                "hidden" if c.root.hide_render else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
