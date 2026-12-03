"""Checker (integration review, cuts lens): are the preview PNGs of given frames current, and render the ones that
are not into out/test (never into a preview directory).

    $BPY -m tools.check_lavachicken_integrate_cuts_status --sky under 304:6 305:6 418:9 ... [--render] [--max 240]

frame:spp -> judged against out/preview/lavachicken/270x480_<spp>spp/meta.json (render.Stamps.status, read only).
--render: frames whose status is not 'valid' are rendered at 270x480 / spp / 2 threads to
out/test/check_lavachicken_integrate_cuts_f<frame>_<spp>.png. Nothing in out/preview is written.
"""
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    import render

    sky = None
    do_render = False
    max_s = 240.0
    pairs = []
    it = iter(argv)
    for a in it:
        if a == "--sky":
            sky = next(it)
        elif a == "--render":
            do_render = True
        elif a == "--max":
            max_s = float(next(it))
        else:
            f, s = a.split(":")
            pairs.append((int(f), int(s)))
    t0 = time.time()
    ses = render.Session("lavachicken", sky=sky)
    by_spp = {}
    for f, s in pairs:
        by_spp.setdefault(s, []).append(f)
    for spp, frames in sorted(by_spp.items()):
        ses.configure(res=(270, 480), samples=spp, threads=2)
        variant = render.variant_of((270, 480), spp, 1)
        book = render.Stamps(ses, "lavachicken", variant)
        for f in sorted(frames):
            st = book.status(f)
            src = os.path.join(ROOT, "out", "preview", "lavachicken", variant, "f_%04d.png" % f)
            out = src
            if st != "valid" and do_render:
                if time.time() - t0 > max_s:
                    print("STOP time", f)
                    break
                out = os.path.join(ROOT, "out", "test", "check_lavachicken_integrate_cuts_f%04d_%d.png" % (f, spp))
                ses.render_frame(f, out)
            print("FRAME %d spp %d status %s -> %s" % (f, spp, st, out), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
