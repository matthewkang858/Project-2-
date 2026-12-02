"""Leg Day, sequence CLIMB: tools/palette_check on stills that are ALREADY rendered at final quality (540x960, 16
samples: tools/legday_shots render, tools/legday_climb_still, or its joined bands), without rendering them again.
One build of one sky: the film goes to each still's frame (render.Session's film.goto, as a render does), the scene is
probed there and the PNG evaluated with st.hero's heroes (with their hurt twins, as tools/legday_palette does).

    $BPY -m tools.legday_climb_palette --sky gold cl11_climb:511:out/test/legday_climbrv_cl11_climb_511.png ...

The climb director's own tool (the machine was too loaded to render every evidence frame twice). Prefix with
`nice -n 12 timeout 290`. Exit 1 when a check fails.
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    """See the module docstring."""
    ap = argparse.ArgumentParser(prog="tools.legday_climb_palette")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("items", nargs="+", help="SHOT:FRAME:PNG")
    args = ap.parse_args(argv)
    import render
    from tools import palette_check
    from tools.legday_palette import _with_hurt
    ses = render.Session("legday", sky=args.sky)
    st = ses.result["stage"]
    ses.configure((540, 960), 16, 2, True)
    bad = 0
    for item in args.items:
        shot, f, path = item.split(":", 2)
        f = int(f)
        path = path if os.path.isabs(path) else os.path.join(ROOT, path)
        s = next(x for x in ses.film.shots if x.frame_start <= f <= x.frame_end)
        if s.name != shot:
            raise SystemExit("frame %d is in %s, not %s" % (f, s.name, shot))
        ses.film.goto(f)
        rec = palette_check.probe(ses.scene)
        rep = palette_check.evaluate(rec, path, heroes=_with_hurt(st.heroes.get(shot, ())))
        palette_check.print_report("%s@%d" % (shot, f), rep)
        bad += 1 if rep["failed"] else 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
