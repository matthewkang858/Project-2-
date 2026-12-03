"""Lava Chicken: stills of single shots, one build per sky, and a contact sheet with one tile per shot.

    $BPY -m tools.lavachicken_shots plan                                   # shots, frames, sky of each tile (no build)
    $BPY -m tools.lavachicken_shots build [--sky night]                    # build one sky only: timing, cast per shot
    $BPY -m tools.lavachicken_shots render --shots ga10_gary,ga11_poof [--at 0.5] [--frame N[,M...]] [--res 540x960]
                               [--samples 16] [--zones] [--name lavachicken_scout_gary] [--dir out/test]
                               [--fill NAME=W] [--sign]
        renders the frame at fraction `at` of each shot (or frame N) in ONE process per sky that the shots need
        (a shot with a sky change inside, fa03_under, gives its dawn frame for a frame before the change, else the
        under one); writes <dir>/<name or lavachicken_shot>_<shot>[_<frame>].png (+ _zones.png); --sign prints how
        readable the east board's words are (C.sign_check); --fill NAME=W sets a film-local fill (lc_fill_NAME) to W
        watts for these stills only (a scouting variant). Shots of other skies are refused:
        give the shots of one sky per call (render.py's rule: a frame is rendered in the build of its own sky).
    $BPY -m tools.lavachicken_shots tiles --sky under [--at 0.5]           # sheet tiles (270x480, 8 samples) of every
                                                                     # shot of that sky -> out/test/lavachicken_tiles/
    $BPY -m tools.lavachicken_shots sheet                                  # the tiles, in film order, captioned and
                                                                     # labelled -> out/test/lavachicken_shots_sheet.png
Each call must finish inside the command time limit: a build is about 15-30 s, a 540x960 16-sample still 30-90 s on a
shared machine, a 270x480 8-sample tile 6-20 s. Prefix with `nice -n 5 timeout 290`.
"""
import argparse
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

TILE_DIR = os.path.join(ROOT, "out", "test", "lavachicken_tiles")


def _plan():
    """(Narration, [ShotInfo]) without a scene (narration + timeline only)."""
    from engine import narration
    from films import lavachicken as hello
    nar = narration.load("lavachicken", hello.NARRATION, fps=hello.FPS)
    return nar, hello.timeline(nar)


def _frame_of(row, at=None, frame=None):
    """The frame of a shot to render: `frame` itself, or the fraction `at` of the shot."""
    if frame is not None:
        return int(frame)
    at = 0.5 if at is None else float(at)
    return int(round(row.frame_start + at * (row.frames - 1)))


def _sky_of(row, f):
    """The sky of frame f of a shot (beat 3 changes inside)."""
    if row.change is not None and f >= row.change:
        return row.sky_after
    return row.sky


def _session(sky):
    """A render.Session of the film built with `sky`."""
    import render
    t = time.time()
    ses = render.Session("lavachicken", sky=sky)
    print("[lavachicken_shots] built sky %s in %.1f s" % (sky, time.time() - t))
    return ses


def cmd_plan(args):
    """Print shots with the frame and sky of their middle tile."""
    nar, rows = _plan()
    for r in rows:
        f = _frame_of(r, args.at)
        print("%-14s %4d-%4d  tile %4d  sky %s" % (r.name, r.frame_start, r.frame_end, f, _sky_of(r, f)))
    return 0


def cmd_build(args):
    """Build one sky and print who is in which shot."""
    ses = _session(args.sky)
    st = ses.result["stage"]
    for s in ses.film.shots:
        print("%-14s %4d-%4d  %-6s  %s" % (s.name, s.frame_start, s.frame_end, st.sky_at(s.frame_start),
                                          ", ".join(sorted(st.in_shot.get(s.name, ())))))
    return 0


def cmd_render(args):
    """Render chosen shots (see the module docstring)."""
    from PIL import Image

    from engine import post
    nar, rows = _plan()
    by = {r.name: r for r in rows}
    want = [n.strip() for n in args.shots.split(",") if n.strip()]
    jobs = []
    frames = [int(v) for v in str(args.frame).split(",")] if args.frame is not None else None
    for i, n in enumerate(want):
        r = by[n]
        f = _frame_of(r, args.at, frames[min(i, len(frames) - 1)] if frames else None)
        jobs.append((r, f, _sky_of(r, f)))
    skies = sorted({sky for _r, _f, sky in jobs})
    if len(skies) != 1:
        print("[lavachicken_shots] these shots need skies %s: one sky per call" % skies)
        return 2
    ses = _session(skies[0])
    if args.fill:                                   # a scouting variant: a film-local fill at another strength
        import bpy
        for spec in args.fill.split(","):
            name, watts = spec.split("=")
            lamp = bpy.data.objects.get("lc_fill_" + name)
            if lamp is not None:
                lamp.data.energy = float(watts)
                print("[lavachicken_shots] fill %s set to %.1f W for these stills" % (name, float(watts)))
    res = args.res or (540, 960)
    ses.configure(res, args.samples, args.threads, True)
    variants = [None]
    if args.move:                                   # scouting variants: other cameras for the same shots
        variants = []
        for spec in args.move.split("/"):
            pos, tgt, *rest = spec.split(":")
            variants.append((tuple(float(v) for v in pos.split(",")), tuple(float(v) for v in tgt.split(",")),
                             float(rest[0]) if rest else None))
    os.makedirs(args.dir, exist_ok=True)
    shots = {s.name: s for s in ses.film.shots}
    for r, f, _sky in jobs:
        for vi, var in enumerate(variants):
            base = "%s_%s" % (args.name or "lavachicken_shot", r.name)
            if args.frame is not None or args.at is not None:
                base += "_%d" % f
            if var is not None:
                s = shots[r.name]
                if var[2]:
                    s.lens(var[2], s._fstop)
                s.move(var[0], var[1])
                base += "_v%d" % vi
            path = os.path.join(args.dir, base + ".png")
            if args.sign:                           # how readable the east board's words are (the reveal is rm16's)
                ses.result["context"].sign_check(shots[r.name], f)
            t = time.time()
            ses.render_frame(f, path)
            print("[lavachicken_shots] %s frame %d %s-> %s  %.1f s" % (r.name, f, "%s " % (var,) if var else "", path,
                                                               time.time() - t))
            if args.zones:
                with Image.open(path) as im:
                    post.draw_zones(im).save(path[:-4] + "_zones.png")
    return 0


def cmd_tiles(args):
    """Sheet tiles of every shot of one sky."""
    nar, rows = _plan()
    ses = _session(args.sky)
    ses.configure((270, 480), 8, args.threads, True)
    os.makedirs(TILE_DIR, exist_ok=True)
    only = set(n.strip() for n in (args.shots or "").split(",") if n.strip())
    for r in rows:
        if only and r.name not in only:
            continue
        f = _frame_of(r, args.at)
        if _sky_of(r, f) != args.sky:
            continue
        path = os.path.join(TILE_DIR, "%s.png" % r.name)
        t = time.time()
        ses.render_frame(f, path)
        with open(path[:-4] + ".json", "w") as fh:
            json.dump({"frame": f, "sky": args.sky}, fh)
        print("[lavachicken_shots] tile %s frame %d  %.1f s" % (r.name, f, time.time() - t))
    return 0


def cmd_sheet(args):
    """Put the tiles together in film order with labels and the caption of their frame."""
    from PIL import Image

    from engine import captions as cap
    from engine import post
    nar, rows = _plan()
    caps = nar.captions(cuts=[r.frame_start for r in rows[1:]])
    tiles, labels, words = [], [], []
    for r in rows:
        path = os.path.join(TILE_DIR, "%s.png" % r.name)
        if not os.path.exists(path):
            continue
        meta = json.load(open(path[:-4] + ".json"))
        with Image.open(path) as im:
            tiles.append(im.convert("RGB"))
        labels.append("%s %d %s" % (r.name, meta["frame"], meta["sky"]))
        words.append(cap.caption_at(caps, (meta["frame"] - 1) / float(nar.fps)))
    out = os.path.join(ROOT, "out", "test", args.out)
    post.contact_sheet(tiles, labels, words, out, columns=args.columns)
    print("[lavachicken_shots] %d tiles -> %s" % (len(tiles), out))
    return 0


def main(argv):
    """Parse the command line (see the module docstring)."""
    ap = argparse.ArgumentParser(prog="tools.lavachicken_shots")
    ap.add_argument("cmd", choices=("plan", "build", "render", "tiles", "sheet"))
    ap.add_argument("--sky", default="under")
    ap.add_argument("--shots")
    ap.add_argument("--at", type=float)
    ap.add_argument("--frame", help="a frame number, or one per shot (comma-separated)")
    ap.add_argument("--res", type=lambda t: tuple(int(v) for v in t.lower().split("x")))
    ap.add_argument("--samples", type=int, default=16)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--zones", action="store_true")
    ap.add_argument("--move", help="render: camera variants 'x,y,z:tx,ty,tz[:lens]/...' (scouting only; v0, v1 ...)")
    ap.add_argument("--fill", help="render: NAME=W[,NAME=W]: a film-local fill's watts for this call (scouting only)")
    ap.add_argument("--sign", action="store_true", help="render: print how readable the east sign is in each still")
    ap.add_argument("--name")
    ap.add_argument("--dir", default=os.path.join(ROOT, "out", "test"))
    ap.add_argument("--out", default="lavachicken_shots_sheet.png")
    ap.add_argument("--columns", type=int, default=8)
    args = ap.parse_args(argv)
    return {"plan": cmd_plan, "build": cmd_build, "render": cmd_render, "tiles": cmd_tiles,
            "sheet": cmd_sheet}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
