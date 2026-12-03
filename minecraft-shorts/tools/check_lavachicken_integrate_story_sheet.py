"""Checker probe (integrate pass, story lens): contact sheets of the current preview frames as a viewer sees them.

    python3 -m tools.check_lavachicken_integrate_story_sheet OUT_NAME FRAMES [--cols N] [--zones] [--scale S]
        [--crop x0,y0,x1,y1]   (fractions; crop each tile before scaling)

FRAMES: comma list of frames or ranges A-B or A-B/step. Each tile is the frame from its sequence's own preview
directory (fa 5, nu 6, ga 7, sl 9, rm 10 spp at 270x480; 360x640_8spp when asked with '@'), scaled to 360x640
by default, with the dip-to-black gain and the caption word composited exactly as the encode does, labelled with
the frame number, the shot, the word and whether the stamp is current. Writes out/test/check_lavachicken_integrate_story_<OUT_NAME>.png.
Reads only; renders nothing.
"""
import json
import os
import sys

from PIL import Image, ImageDraw

from engine import captions as cap
from engine import post

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRE = os.path.join(ROOT, "out", "preview", "lavachicken")
SPP = {"fa": 5, "nu": 6, "ga": 7, "sl": 9, "rm": 10}


def load_meta(variant):
    return json.load(open(os.path.join(PRE, variant, "meta.json")))


META = load_meta("270x480_9spp")
SHOTS = META["shots"]
CAPS = [tuple(c) for c in META["captions"]]
FADES = META["fades"]


def shot_of(n):
    for s in SHOTS:
        if s["frame_start"] <= n <= s["frame_end"]:
            return s["name"]
    return "?"


def parse(spec):
    out = []
    for part in spec.split(","):
        step = 1
        if "/" in part:
            part, st = part.split("/")
            step = int(st)
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1, step))
        else:
            out.append(int(part))
    return out


def tile(n, scale, zones, crop):
    sh = shot_of(n)
    variant = "270x480_%dspp" % SPP[sh[:2]]
    p = os.path.join(PRE, variant, "f_%04d.png" % n)
    if not os.path.exists(p):
        img = Image.new("RGB", (270, 480), (80, 0, 80))
        cur = "missing"
    else:
        img = Image.open(p).convert("RGB")
        m = load_meta(variant)
        st = m["frames"].get(str(n))
        c = m["current"]
        cur = "cur" if (st and st["e"] == c["e"] and c["fp"].get(str(n)) == st["fp"]) else "old"
    W, H = int(270 * scale), int(480 * scale)
    img = img.resize((W, H), Image.LANCZOS)
    t = (n - 1) / 24.0
    img = post.apply_gain(img, post.fade_gain(FADES, t))
    word = cap.caption_at(CAPS, t)
    img = cap.composite(img, word)
    if zones:
        img = post.draw_zones(img)
    if crop:
        x0, y0, x1, y1 = crop
        img = img.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    d = ImageDraw.Draw(img)
    lab = "%d %s %s [%s]" % (n, sh, word or "-", cur)
    d.rectangle([0, 0, 8 + 6 * len(lab), 12], fill=(0, 0, 0))
    d.text((3, 0), lab, fill=(255, 255, 0))
    return img


def main():
    args = sys.argv[1:]
    name, frames = args[0], parse(args[1])
    cols = 6
    scale = 360 / 270.0
    zones = "--zones" in args
    crop = None
    if "--cols" in args:
        cols = int(args[args.index("--cols") + 1])
    if "--scale" in args:
        scale = float(args[args.index("--scale") + 1])
    if "--crop" in args:
        crop = [float(x) for x in args[args.index("--crop") + 1].split(",")]
    tiles = [tile(n, scale, zones, crop) for n in frames]
    w, h = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), (40, 40, 40))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
    out = os.path.join(ROOT, "out", "test", "check_lavachicken_integrate_story_%s.png" % name)
    sheet.save(out)
    print(out, sheet.size)


if __name__ == "__main__":
    main()
