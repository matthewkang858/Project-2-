"""Probe (integration check): rd19 rendered with the game's knock-back (illagers.crush_patrol knockback=None, in memory
only) to see whether the five really vanish behind their anvils. Writes out/test/check_legday_integrate_kb_<f>.png.
    $BPY -m tools.check_legday_integrate_kb 882 888 895
"""
import os
import sys


def main(argv):
    import bpy  # noqa: F401
    from engine import illagers
    orig = illagers.crush_patrol

    def patched(*a, **k):
        k["knockback"] = None
        return orig(*a, **k)
    illagers.crush_patrol = patched
    import render
    ses = render.Session("legday", sky="gold")
    ses.configure((540, 960), 16, 2, True)
    for f in [int(v) for v in argv]:
        path = os.path.join("out", "test", "check_legday_integrate_kb_%d.png" % f)
        ses.render_frame(f, path)
        print("[kb]", f, path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
