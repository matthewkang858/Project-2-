"""Independent check (twentyminutes integrate): contact sheets from the sequences' CURRENT preview frames
(out/preview/twentyminutes/270x480_<N>spp), with the frame number, the shot and the caption word on each tile and the
caption band (y 62-72 %) and safe area (x 8-82, y 14-60) drawn thinly. No Blender needed for the pictures; the shot
table and the caption words are read from the preview meta.json files.

    $BPY -m tools.check_twentyminutes_integrate_sheet cuts           # the 9 cuts between sequences: -3, -1 | +0, +2
    $BPY -m tools.check_twentyminutes_integrate_sheet frames F F ... [--name X] [--cols N]
    $BPY -m tools.check_twentyminutes_integrate_sheet story          # one frame per shot, on its key word
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREV = os.path.join(ROOT, "out", "preview", "twentyminutes")
OUT = os.path.join(ROOT, "out", "test")
SAMPLES = {"sq": 5, "ce": 6, "gm": 7, "gp": 9, "gr": 10}


def table():
    meta = json.load(open(os.path.join(PREV, "270x480_7spp", "meta.json")))
    shots = [(d["name"], d["frame_start"], d["frame_end"]) for d in meta["shots"]]
    caps = meta.get("captions", [])
    return shots, caps, meta.get("fps", 24)


def shot_of(shots, f):
    return next((s for s in shots if s[1] <= f <= s[2]), None)


def word_at(caps, fps, f):
    t = (f - 1) / float(fps)
    for c in caps:
        w, t0, t1 = c[0], c[1], c[2]
        if t0 <= t < t1:
            return w
    return ""


def tile(f, shots, caps, fps, zones=True, scale=1.0):
    s = shot_of(shots, f)
    n = SAMPLES[s[0][:2]]
    p = os.path.join(PREV, "270x480_%dspp" % n, "f_%04d.png" % f)
    im = Image.open(p).convert("RGB")
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    W, H = im.size
    d = ImageDraw.Draw(im)
    if zones:
        d.rectangle([0, int(H * .62), W - 1, int(H * .72)], outline=(255, 60, 60))
        d.rectangle([int(W * .08), int(H * .14), int(W * .82), int(H * .60)], outline=(60, 255, 60))
    d.rectangle([0, 0, W, 14], fill=(0, 0, 0))
    d.text((2, 1), "%d %s '%s'" % (f, s[0], word_at(caps, fps, f)), fill=(255, 255, 255))
    return im


def sheet(frames, name, cols, zones=True, scale=1.0):
    shots, caps, fps = table()
    tiles = [tile(f, shots, caps, fps, zones, scale) for f in frames]
    W, H = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    out = Image.new("RGB", (cols * (W + 4), rows * (H + 4)), (30, 30, 30))
    for i, t in enumerate(tiles):
        out.paste(t, ((i % cols) * (W + 4), (i // cols) * (H + 4)))
    p = os.path.join(OUT, "check_twentyminutes_integrate_%s.png" % name)
    out.save(p)
    print(p, out.size)


def main(argv):
    shots, caps, fps = table()
    if argv[0] == "cuts":
        cuts = []
        for a, b in zip(shots, shots[1:]):
            if a[0][:2] != b[0][:2]:
                cuts.append(b[1])
        print("cuts between sequences:", cuts)
        # two sheets: cuts 1-5, cuts 6-9; per cut: last-3, last, first, first+2
        for k, grp in enumerate((cuts[:5], cuts[5:])):
            frames = []
            for c in grp:
                frames += [c - 3, c - 1, c, c + 2]
            sheet(frames, "cuts%d" % (k + 1), 4, zones=False)
    elif argv[0] == "story":
        frames = [int(a) for a in argv[1:]]
        sheet(frames, "story", 9, zones=False, scale=0.6)
    elif argv[0] == "frames":
        name, cols, fr = "frames", 6, []
        it = iter(argv[1:])
        for a in it:
            if a == "--name":
                name = next(it)
            elif a == "--cols":
                cols = int(next(it))
            else:
                fr.append(int(a))
        sheet(fr, name, cols)


if __name__ == "__main__":
    main(sys.argv[1:])
