"""Probe (review only): contact sheet of consecutive Hello preview frames.

usage: python3 tools/check_hello_rv_motion_sheet.py NAME FIRST LAST [--src png|mp4]
       [--crop x0,y0,x1,y1 (fractions)] [--cols N] [--w W]
Writes out/test/check_hello_rv_motion/NAME.png with each frame labelled.
"""
import argparse
from PIL import Image, ImageDraw

SRC = {"png": "out/preview/hello/360x640_8spp/f_%04d.png",
       "mp4": "out/test/check_hello_rv_motion/mp4/m_%04d.jpg"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("first", type=int)
    ap.add_argument("last", type=int)
    ap.add_argument("--src", default="mp4")
    ap.add_argument("--crop", default=None)
    ap.add_argument("--cols", type=int, default=8)
    ap.add_argument("--w", type=int, default=180)
    ap.add_argument("--step", type=int, default=1)
    ap.add_argument("--frames", default=None)
    a = ap.parse_args()
    frames = [int(x) for x in a.frames.split(",")] if a.frames else list(range(a.first, a.last + 1, a.step))
    tiles = []
    for f in frames:
        im = Image.open(SRC[a.src] % f).convert("RGB")
        if a.crop:
            x0, y0, x1, y1 = [float(v) for v in a.crop.split(",")]
            W, H = im.size
            im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
        h = int(im.size[1] * a.w / im.size[0])
        im = im.resize((a.w, h), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 34, 12), fill=(0, 0, 0))
        d.text((2, 0), str(f), fill=(255, 255, 0))
        tiles.append(im)
    cols = min(a.cols, len(tiles))
    rows = (len(tiles) + cols - 1) // cols
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (cols * (tw + 2), rows * (th + 2)), (40, 40, 40))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * (tw + 2), (i // cols) * (th + 2)))
    out = "out/test/check_hello_rv_motion/%s.png" % a.name
    sheet.save(out)
    print(out, sheet.size)


if __name__ == "__main__":
    main()
