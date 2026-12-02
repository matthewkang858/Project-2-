"""Reviewer's probe (read-only): contact sheets of the delivered film's frames from extracted pngs.

    python3 tools/check_hello_rv_sync_sheet.py <png dir> <out prefix> words|frames [f1 f2 ...]

words: one tile per caption word (its middle frame), from out/test/narration_sync_hello_360x640_8spp_music.json.
frames: the frames given. Writes <out prefix>_<n>.png (7 columns, 42 tiles a sheet).
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv):
    src, prefix, mode = argv[0], argv[1], argv[2]
    if mode == "words":
        d = json.load(open(os.path.join(ROOT, "out/test/narration_sync_hello_360x640_8spp_music.json")))
        tiles = [((w["caption_first_frame"] + w["caption_last_frame"]) // 2, w["word"]) for w in d["words"]]
    else:
        tiles = [(int(f), "") for f in argv[3:]]
    cols, per, tw, th = 7, 42, 180, 320
    for s in range(0, len(tiles), per):
        part = tiles[s:s + per]
        rows = (len(part) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (tw + 4), rows * (th + 18)), (30, 30, 30))
        dr = ImageDraw.Draw(sheet)
        for i, (f, w) in enumerate(part):
            im = Image.open(os.path.join(src, "m_%04d.png" % f)).convert("RGB").resize((tw, th))
            x, y = (i % cols) * (tw + 4), (i // cols) * (th + 18)
            sheet.paste(im, (x, y + 16))
            dr.text((x + 2, y + 2), "%d %s" % (f, w), fill=(255, 255, 0))
        sheet.save("%s_%d.png" % (prefix, s // per))
        print("%s_%d.png" % (prefix, s // per))


if __name__ == "__main__":
    main(sys.argv[1:])
