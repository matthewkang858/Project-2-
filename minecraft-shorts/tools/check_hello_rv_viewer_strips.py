"""Reviewer probe (read-only): contact strips per shot from the extracted preview frames.

Reads out/test/check_hello_rv_viewer/all/v_####.jpg (every frame of the music preview,
360x640) and out/test/check_hello_rv_viewer/timeline.json; writes one strip per shot
into out/test/check_hello_rv_viewer/strips/<shot>.jpg: every Nth frame (default: 6 = 4/s),
each labelled with its frame number and the word being spoken.
Usage: python3 -m tools.check_hello_rv_viewer_strips [step] [scale] [shot ...]
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = 'out/test/check_hello_rv_viewer'


def main():
    args = sys.argv[1:]
    step = int(args[0]) if args else 6
    scale = float(args[1]) if len(args) > 1 else 0.5
    only = set(args[2:])
    tl = json.load(open(os.path.join(ROOT, 'timeline.json')))
    words = {}
    for s in tl:
        for w, f in s['words']:
            words[f] = w
    out = os.path.join(ROOT, 'strips')
    os.makedirs(out, exist_ok=True)
    for s in tl:
        if only and s['shot'] not in only:
            continue
        a, b = s['frame_start'], s['frame_end']
        frames = list(range(a, b + 1, step))
        if frames[-1] != b:
            frames.append(b)
        tiles = []
        cur = ''
        for f in frames:
            for g in range(a, f + 1):
                if g in words:
                    cur = words[g]
            im = Image.open(os.path.join(ROOT, 'all', 'v_%04d.jpg' % f))
            im = im.resize((int(im.width * scale), int(im.height * scale)))
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, im.width, 12], fill=(0, 0, 0))
            d.text((2, 0), '%d %s' % (f, cur), fill=(255, 255, 0))
            tiles.append(im)
        per_row = 10
        rows = (len(tiles) + per_row - 1) // per_row
        w, h = tiles[0].size
        sheet = Image.new('RGB', (w * min(per_row, len(tiles)), h * rows), (40, 40, 40))
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % per_row) * w, (i // per_row) * h))
        p = os.path.join(out, '%s_s%d.jpg' % (s['shot'], step))
        sheet.save(p, quality=88)
        print(p, len(tiles))


if __name__ == '__main__':
    main()
