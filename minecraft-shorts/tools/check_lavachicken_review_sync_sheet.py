"""Review probe (sound lens): contact sheets of the ENCODED film (captions burnt in) at given film frames.

    $BPY -m tools.check_lavachicken_review_sync_sheet NAME F:label F:label ... [--w 270] [--cols 6] [--crop y0:y1]

Decodes out/preview/music/lavachicken_360x640_8spp_music.mp4 (film frame F = decoded frame F - 1), scales each to
--w wide (or crops rows y0:y1 of the 1920-high frame first), labels it "F label" and writes
out/test/check_lavachicken_review_sync_sheet_<NAME>.png. Changes nothing.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP4 = os.path.join(ROOT, "out/preview/music/lavachicken_360x640_8spp_music.mp4")


def frames(nums):
    """{film frame: HxWx3 uint8} decoded from the mp4."""
    sel = "+".join("eq(n\\,%d)" % (f - 1) for f in sorted(set(nums)))
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", MP4, "-vf", "select=%s" % sel, "-vsync", "0",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
    a = np.frombuffer(p.stdout, dtype=np.uint8).reshape(-1, 1920, 1080, 3)
    return dict(zip(sorted(set(nums)), a))


def main(argv):
    name, rest = argv[0], argv[1:]
    w, cols, crop = 270, 6, None
    items = []
    i = 0
    while i < len(rest):
        if rest[i] == "--w":
            w = int(rest[i + 1]); i += 2; continue
        if rest[i] == "--cols":
            cols = int(rest[i + 1]); i += 2; continue
        if rest[i] == "--crop":
            crop = tuple(int(x) for x in rest[i + 1].split(":")); i += 2; continue
        f, _, label = rest[i].partition(":")
        items.append((int(f), label))
        i += 1
    got = frames([f for f, _l in items])
    tiles = []
    for f, label in items:
        im = Image.fromarray(got[f])
        if crop:
            im = im.crop((0, crop[0], 1080, crop[1]))
        h = int(round(im.height * w / float(im.width)))
        im = im.resize((w, h), Image.LANCZOS)
        canvas = Image.new("RGB", (w, h + 18), (20, 20, 20))
        canvas.paste(im, (0, 18))
        ImageDraw.Draw(canvas).text((3, 3), "%d %s" % (f, label), fill=(255, 255, 0))
        tiles.append(canvas)
    rows = (len(tiles) + cols - 1) // cols
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (cols * tw + (cols - 1) * 4, rows * th + (rows - 1) * 4), (60, 60, 60))
    for k, t in enumerate(tiles):
        sheet.paste(t, ((k % cols) * (tw + 4), (k // cols) * (th + 4)))
    out = os.path.join(ROOT, "out", "test", "check_lavachicken_review_sync_sheet_%s.png" % name)
    sheet.save(out)
    print(out, sheet.size)


if __name__ == "__main__":
    main(sys.argv[1:])
