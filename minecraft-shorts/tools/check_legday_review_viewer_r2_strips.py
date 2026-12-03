"""Reviewer probe (client's eye): contact strips per shot from the music preview.

Reads frames extracted from out/preview/music/legday_360x640_8spp_music.mp4 into
out/test/check_legday_review_viewer_r2/f/v_####.png (frame n = film frame n) and the
shot table JSON (tools.legday_timeline --json), and writes one strip per shot to
out/test/check_legday_review_viewer/strip_<shot>.png: the shot's first frame,
every word's frame + 2 (caption on), and its last frame, each labelled.

Usage: python3 tools/check_legday_review_viewer_strips.py TIMELINE_JSON [--every N] [--scale S]
--every N: instead of word frames, every Nth frame of the shot.
Writes only under out/test/check_legday_review_viewer_r2 (round 2).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out/test/check_legday_review_viewer_r2"
SRC = OUT / "f"


def frame(n):
    return Image.open(SRC / f"v_{n:04d}.png").convert("RGB")


def strip(name, items, scale=0.5, cols=8, zones=True):
    w, h = int(360 * scale), int(640 * scale)
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new("RGB", (w * min(cols, len(items)), (h + 14) * rows), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for i, (n, label) in enumerate(items):
        im = frame(n).resize((w, h), Image.LANCZOS)
        if zones:
            dz = ImageDraw.Draw(im)
            for yf in (0.14, 0.60, 0.62, 0.72, 0.86):
                y = int(h * yf)
                dz.line([(0, y), (4, y)], fill=(255, 0, 255))
                dz.line([(w - 5, y), (w, y)], fill=(255, 0, 255))
            for xf in (0.08, 0.82):
                x = int(w * xf)
                dz.line([(x, 0), (x, 4)], fill=(255, 0, 255))
                dz.line([(x, h - 5), (x, h)], fill=(255, 0, 255))
        x, y = (i % cols) * w, (i // cols) * (h + 14)
        sheet.paste(im, (x, y + 14))
        d.text((x + 2, y + 1), f"{n} {label}", fill=(255, 255, 0))
    p = OUT / f"strip_{name}.png"
    sheet.save(p)
    return p


def main():
    tl = json.load(open(sys.argv[1]))
    every = None
    scale = 0.5
    if "--every" in sys.argv:
        every = int(sys.argv[sys.argv.index("--every") + 1])
    if "--scale" in sys.argv:
        scale = float(sys.argv[sys.argv.index("--scale") + 1])
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1].split(",")
    for s in tl:
        if only and s["shot"] not in only:
            continue
        a, b = s["frame_start"], s["frame_end"]
        if every:
            items = [(n, "") for n in range(a, b + 1, every)]
            if items[-1][0] != b:
                items.append((b, "end"))
            words = {f: wd for wd, f in s["words"]}
            items = [(n, words.get(n, lab)) for n, lab in items]
            name = s["shot"] + f"_e{every}"
        else:
            items = [(a, "start")]
            for wd, f in s["words"]:
                items.append((min(b, f + 2), wd))
            items.append((b, "end"))
            name = s["shot"]
        print(strip(name, items, scale=scale))


if __name__ == "__main__":
    main()
