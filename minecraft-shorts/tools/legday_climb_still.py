"""Leg Day, the climb sequence's own stills: frames of ONE shot under staging and camera variants, one build.

    $BPY -m tools.legday_climb_still --sky gold --shot cl11_climb --frames 669,723 [--res 270x480] [--samples 8]
            [--set 'CLIMBERS=(("steve", 3.0), ...)'] [--cam "pos>target>lens[>pos1>target1>planned frames]"] ...
            [--zones] [--name legday_climb]
--set replaces module constants of films/legday_climb.py BEFORE the build (staging variants without editing the
file); each --cam is a moving camera variant planned like _repeat_cam (linear, `planned frames` long), v0, v1, ...;
without --cam the shot's own camera. Writes out/test/<name>_<shot>_<frame>[_v<i>].png (+ _zones.png).

ON A LOADED MACHINE (a build of 100 s, a 540x960 16-sample frame longer than the 290 s a command may take): render
the frame in horizontal BANDS, one command each, then join them (no build):
    $BPY -m tools.legday_climb_still --sky gold --shot cl11_climb --frames 511 --band 1/2      (top half)
    $BPY -m tools.legday_climb_still --sky gold --shot cl11_climb --frames 511 --band 2/2      (bottom half)
    $BPY -m tools.legday_climb_still --join --shot cl11_climb --frames 511 --bands 2 [--zones] [--name ...]
A band is a Cycles border render cropped to its rows (the same scene, samples and seed; the compositor's bloom
sees only its own band, so a glow across a band edge can show a faint seam: look for it).
"""
import argparse
import ast
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    """See the module docstring."""
    ap = argparse.ArgumentParser(prog="tools.legday_climb_still")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("--shot", required=True)
    ap.add_argument("--frames", required=True)
    ap.add_argument("--res", type=lambda t: tuple(int(v) for v in t.lower().split("x")), default=(540, 960))
    ap.add_argument("--samples", type=int, default=16)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--zones", action="store_true")
    ap.add_argument("--name", default="legday_climb")
    ap.add_argument("--cam", action="append", default=[])
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--band", help="i/n: render only band i (1 = top) of n horizontal bands, cropped")
    ap.add_argument("--join", action="store_true", help="join the bands of --frames (no build)")
    ap.add_argument("--bands", type=int, default=2)
    args = ap.parse_args(argv)
    if args.join:
        return _join(args)

    from films import legday_climb as M
    for spec in args.set:
        k, v = spec.split("=", 1)
        setattr(M, k.strip(), ast.literal_eval(v.strip()))
        print("[climb_still] set %s = %r" % (k.strip(), getattr(M, k.strip())))
    from PIL import Image

    import render
    from engine import post
    ses = render.Session("legday", sky=args.sky)
    ses.configure(args.res, args.samples, args.threads, True)
    C = ses.result["context"]
    s = {x.name: x for x in ses.film.shots}[args.shot]
    row = C.T[args.shot]
    frames = [int(v) for v in args.frames.split(",")]
    for f in frames:
        if not s.frame_start <= f <= s.frame_end:
            raise SystemExit("frame %d is not in %s (%d-%d)" % (f, args.shot, s.frame_start, s.frame_end))
    os.makedirs(os.path.join(ROOT, "out", "test"), exist_ok=True)
    band = ""
    if args.band:
        bi, bn = (int(v) for v in args.band.split("/"))
        r = ses.scene.render
        rows = args.res[1]
        top, bot = rows * (bi - 1) // bn, rows * bi // bn             # pixel rows from the top
        r.use_border, r.use_crop_to_border = True, True
        r.border_min_x, r.border_max_x = 0.0, 1.0
        r.border_min_y, r.border_max_y = 1.0 - bot / float(rows), 1.0 - top / float(rows)
        band = "_band%dof%d" % (bi, bn)
    variants = [None] + args.cam if not args.cam else args.cam
    for vi, spec in enumerate(variants):
        tag = ""
        if spec is not None:
            bits = spec.split(">")
            pos = tuple(float(v) for v in bits[0].split(","))
            tgt = tuple(float(v) for v in bits[1].split(","))
            lens = float(bits[2])
            s.lens(lens, s._fstop or 2.8)
            s.handheld(0.0, 0)
            if len(bits) > 3:
                plan = float(bits[5]) if len(bits) > 5 else float(row.frames)
                k = row.frames / plan
                p1 = tuple(p + (q - p) * k for p, q in zip(pos, (float(v) for v in bits[3].split(","))))
                t1 = tuple(p + (q - p) * k for p, q in zip(tgt, (float(v) for v in bits[4].split(","))))
                s.move(pos, tgt, p1, t1, ease="linear")
            else:
                s.move(pos, tgt)
            tag = "_v%d" % vi
        for f in frames:
            path = os.path.join(ROOT, "out", "test", "%s_%s_%d%s%s.png" % (args.name, args.shot, f, tag, band))
            t = time.time()
            ses.render_frame(f, path)
            print("[climb_still] %s frame %d %s -> %s  %.1f s" % (args.shot, f, spec or "own camera", path,
                                                                time.time() - t))
            if args.zones and not band:
                with Image.open(path) as im:
                    post.draw_zones(im).save(path[:-4] + "_zones.png")
    return 0


def _join(args):
    """Stack the bands of each frame (top to bottom) into the full still; zones on request."""
    from PIL import Image

    from engine import post
    for f in [int(v) for v in args.frames.split(",")]:
        base = os.path.join(ROOT, "out", "test", "%s_%s_%d" % (args.name, args.shot, f))
        parts = [Image.open("%s_band%dof%d.png" % (base, i, args.bands)).convert("RGB")
                 for i in range(1, args.bands + 1)]
        w, h = parts[0].width, sum(p.height for p in parts)
        im = Image.new("RGB", (w, h))
        y = 0
        for p in parts:
            im.paste(p, (0, y))
            y += p.height
        im.save(base + ".png")
        print("[climb_still] joined %d bands -> %s.png (%dx%d)" % (args.bands, base, w, h))
        if args.zones:
            post.draw_zones(im).save(base + "_zones.png")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
