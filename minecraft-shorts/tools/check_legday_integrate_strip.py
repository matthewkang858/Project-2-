"""Probe (integration check): put PNGs side by side, each scaled to WxH, labelled; writes out/test/check_legday_integrate_<name>.png.
    python -m tools.check_legday_integrate_strip NAME 360x640 a.png:label b.png:label ...
"""
import sys
from PIL import Image, ImageDraw


def main(argv):
    name, res, items = argv[0], argv[1], argv[2:]
    w, h = (int(v) for v in res.split("x"))
    tiles = []
    for it in items:
        p, _, lab = it.partition(":")
        im = Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 8 * len(lab) + 8, 16), fill=(0, 0, 0))
        d.text((4, 2), lab, fill=(255, 255, 0))
        tiles.append(im)
    out = Image.new("RGB", (len(tiles) * (w + 6) - 6, h), (255, 255, 255))
    for i, t in enumerate(tiles):
        out.paste(t, (i * (w + 6), 0))
    path = "out/test/check_legday_integrate_%s.png" % name
    out.save(path)
    print(path)


if __name__ == "__main__":
    main(sys.argv[1:])
