"""The Hello, interior (re-voice): the Reels zones (engine.post.draw_zones) drawn on stills already rendered, e.g. the
frames tools.hello_palette wrote (no second render of the same frame).

    $BPY tools/hello_interior_zones.py out/test/hello_pal_in03_bed_149.png [...]     # -> <name>_zones.png
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(paths):
    """Write <path>_zones.png next to every path."""
    from PIL import Image

    from engine import post
    for p in paths:
        with Image.open(p) as im:
            out = p[:-4] + "_zones.png"
            post.draw_zones(im).save(out)
            print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
