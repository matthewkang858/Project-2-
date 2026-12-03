"""Checker (integration review, cuts lens): a strip of frames side by side, labelled, from any PNGs.

    python3 tools/check_lavachicken_integrate_cuts_sheet.py OUT.png LABEL=PATH LABEL=PATH ... [--scale 1.0]

Writes out/test/check_lavachicken_integrate_cuts_<OUT>.png (OUT is a short name). Frames are scaled to 270x480.
"""
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv):
    name = argv[0]
    scale = 1.0
    items = []
    rest = argv[1:]
    i = 0
    while i < len(rest):
        a = rest[i]
        if a == "--scale":
            scale = float(rest[i + 1])
            i += 2
            continue
        lab, path = a.split("=", 1)
        items.append((lab, path))
        i += 1
    w, h = int(270 * scale), int(480 * scale)
    sheet = Image.new("RGB", (w * len(items) + 4 * (len(items) - 1), h + 18), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for k, (lab, path) in enumerate(items):
        im = Image.open(path).convert("RGB").resize((w, h), Image.LANCZOS)
        x = k * (w + 4)
        sheet.paste(im, (x, 18))
        d.text((x + 3, 3), lab, fill=(0, 0, 0))
    out = os.path.join(ROOT, "out", "test", "check_lavachicken_integrate_cuts_%s.png" % name)
    sheet.save(out)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
