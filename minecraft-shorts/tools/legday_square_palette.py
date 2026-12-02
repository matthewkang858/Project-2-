"""Leg Day, sequence SQUARE: tools/palette_check on stills ALREADY RENDERED at final quality (540x960, 16 samples,
tools.legday_shots render ... --name legday_sqrv), one build, nothing rendered (the machine is shared: a render per
check doubles the cost of the evidence).

    $BPY -m tools.legday_square_palette 21:out/test/legday_sqrv_sq01_squats_21.png 127:out/test/...png

For each FRAME:PNG it sets the build to that frame and its shot's camera, probes what the camera sees
(palette_check.probe) and evaluates the PNG against it with the shot's st.hero heroes (as tools.legday_palette does,
hurt twins included), printing palette_check's report. The PNG must be a render of the CURRENT code at that frame
(the caller's responsibility: re-render after an edit). Exit 1 when one fails. Prefix with `nice -n 12 timeout 290`.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="tools.legday_square_palette")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("pairs", nargs="+", help="FRAME:PNG")
    args = ap.parse_args(argv)
    import render
    from tools import legday_palette, palette_check
    ses = render.Session("legday", sky=args.sky)
    st, scene = ses.result["stage"], ses.scene
    ses.configure((540, 960), 16, 2, True)
    bad = 0
    for pair in args.pairs:
        f, path = pair.split(":", 1)
        f = int(f)
        path = path if os.path.isabs(path) else os.path.join(ROOT, path)
        shot = next(s for s in ses.film.shots if s.frame_start <= f <= s.frame_end)
        scene.frame_set(f)
        scene.camera = shot.camera
        rec = palette_check.probe(scene)
        rep = palette_check.evaluate(rec, path, heroes=legday_palette._with_hurt(st.heroes.get(shot.name, ())))
        palette_check.print_report("%s@%d (%s)" % (shot.name, f, os.path.basename(path)), rep)
        bad += 1 if rep["failed"] else 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
