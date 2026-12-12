"""Reviewer's probe (viewer's eye): contact strips per shot of the music preview, from the frames already extracted to
out/test/check_twentyminutes_review_viewer/all/v_####.jpg (1-based film frames, 270x480). Each tile is labelled with its
frame and the word being spoken (from the shot table JSON). Writes out/test/check_twentyminutes_review_viewer/strip_<shot>.jpg.

    python3 tools/check_twentyminutes_review_viewer_strips.py [shot ...] [--every N] [--frames a,b,c --name X]
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "out", "test", "check_twentyminutes_review_viewer")
ALL = os.path.join(OUT, "all")


def word_at(rows, f):
    best = ""
    for r in rows:
        for w, wf in r["words"]:
            if wf <= f:
                best = w
    return best


def tile(rows, f, scale=1.0):
    im = Image.open(os.path.join(ALL, "v_%04d.jpg" % f)).convert("RGB")
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.width, 14), fill=(0, 0, 0))
    d.text((3, 1), "%d  %s" % (f, word_at(rows, f)), fill=(255, 255, 0))
    return im


def strip(rows, frames, name, scale=1.0, cols=None):
    tiles = [tile(rows, f, scale) for f in frames]
    w, h = tiles[0].size
    cols = cols or len(tiles)
    nrow = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 2), nrow * (h + 2)), (40, 40, 40))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * (w + 2), (i // cols) * (h + 2)))
    p = os.path.join(OUT, "strip_%s.jpg" % name)
    sheet.save(p, quality=85)
    print(p, sheet.size)


def main():
    rows = json.load(open(os.path.join(OUT, "timeline.json")))
    args = sys.argv[1:]
    every = 6
    if "--every" in args:
        i = args.index("--every")
        every = int(args[i + 1])
        del args[i:i + 2]
    if "--frames" in args:
        i = args.index("--frames")
        frames = [int(x) for x in args[i + 1].split(",")]
        j = args.index("--name")
        name = args[j + 1]
        cols = None
        if "--cols" in args:
            cols = int(args[args.index("--cols") + 1])
        strip(rows, frames, name, cols=cols)
        return
    want = set(args)
    for r in rows:
        if want and r["shot"] not in want:
            continue
        a, b = r["frame_start"], r["frame_end"]
        frames = list(range(a, b + 1, every))
        if frames[-1] != b:
            frames.append(b)
        strip(rows, frames, r["shot"], scale=0.6, cols=min(len(frames), 8))


if __name__ == "__main__":
    main()
