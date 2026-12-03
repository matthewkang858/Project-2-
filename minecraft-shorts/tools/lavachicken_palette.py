"""Lava Chicken: tools/palette_check on single frames at final quality (540x960, 16 samples), one build of one sky.

    $BPY -m tools.lavachicken_palette --sky under 730 900    # renders out/test/lavachicken_pal_<shot>_<frame>.png and
                                                             # prints palette_check's report (heroes = st.hero's,
                                                             # with their hurt twins: a burning chicken in its red flash counts)
Every frame given must be filmed under the sky named (render.py's rule). Prefix with `nice -n 5 timeout 290`.
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _with_hurt(heroes):
    """st.hero's heroes plus each part's red hurt twin (engine/undead.py draws a hurt mob with '<part>_hurt' twin
    meshes during the flash): tools/palette_check (frozen) looks for the heroes' own object names only, and called a
    zombie in its red flash "not visible" in The Hello; Gary grown and burning in ga11 is the same case)."""
    out = []
    for label, obs in heroes:
        names = [getattr(o, "name", o) for o in obs]
        out.append((label, names + [n + "_hurt" for n in names]))
    return out


def main(argv):
    """See the module docstring."""
    ap = argparse.ArgumentParser(prog="tools.lavachicken_palette")
    ap.add_argument("--sky", default="under")
    ap.add_argument("frames", nargs="+", type=int)
    args = ap.parse_args(argv)
    import render
    from tools import palette_check
    ses = render.Session("lavachicken", sky=args.sky)
    st = ses.result["stage"]
    ses.configure((540, 960), 16, 2, True)
    bad = 0
    for f in args.frames:
        shot = next(s for s in ses.film.shots if s.frame_start <= f <= s.frame_end)
        path = os.path.join(ROOT, "out", "test", "lavachicken_pal_%s_%d.png" % (shot.name, f))
        ses.render_frame(f, path)
        rec = palette_check.probe(ses.scene)
        rep = palette_check.evaluate(rec, path, heroes=_with_hurt(st.heroes.get(shot.name, ())))
        palette_check.print_report("%s@%d" % (shot.name, f), rep)
        bad += 1 if rep["failed"] else 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
