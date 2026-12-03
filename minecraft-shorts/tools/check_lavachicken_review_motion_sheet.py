"""Motion review probe: contact sheets of consecutive preview frames.

usage: python tools/check_lavachicken_review_motion_sheet.py NAME SPEC [--scale S] [--cols N] [--crop x0,y0,x1,y1]
SPEC: comma list of frames or ranges a-b (step with a-b:s).
Writes out/test/check_lavachicken_review_motion/NAME.png
"""
import sys, os, argparse
from PIL import Image, ImageDraw

SRC = 'out/preview/lavachicken/360x640_8spp'
OUT = 'out/test/check_lavachicken_review_motion'


def frames(spec):
    out = []
    for part in spec.split(','):
        step = 1
        if ':' in part:
            part, s = part.split(':'); step = int(s)
        if '-' in part:
            a, b = part.split('-'); out += list(range(int(a), int(b) + 1, step))
        else:
            out.append(int(part))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('name'); ap.add_argument('spec')
    ap.add_argument('--scale', type=float, default=0.5)
    ap.add_argument('--cols', type=int, default=8)
    ap.add_argument('--crop', default=None)
    a = ap.parse_args()
    fs = frames(a.spec)
    tiles = []
    for f in fs:
        im = Image.open(f'{SRC}/f_{f:04d}.png').convert('RGB')
        if a.crop:
            x0, y0, x1, y1 = [int(v) for v in a.crop.split(',')]
            im = im.crop((x0, y0, x1, y1))
        w, h = im.size
        im = im.resize((max(1, int(w * a.scale)), max(1, int(h * a.scale))), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 34, 11), fill=(0, 0, 0))
        d.text((2, 0), str(f), fill=(255, 255, 0))
        tiles.append(im)
    tw, th = tiles[0].size
    cols = min(a.cols, len(tiles)); rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (tw + 2), rows * (th + 2)), (40, 40, 40))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * (tw + 2), (i // cols) * (th + 2)))
    os.makedirs(OUT, exist_ok=True)
    p = f'{OUT}/{a.name}.png'
    sheet.save(p)
    print(p, sheet.size)


if __name__ == '__main__':
    main()
