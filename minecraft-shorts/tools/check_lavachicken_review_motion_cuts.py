"""Motion review probe: one row per cut, frames c-3..c+2 (the cut between the 3rd and 4th tile).
usage: python tools/check_lavachicken_review_motion_cuts.py  -> out/test/check_lavachicken_review_motion/cuts_a.png, cuts_b.png
"""
from PIL import Image, ImageDraw
SRC = 'out/preview/lavachicken/360x640_8spp'
OUT = 'out/test/check_lavachicken_review_motion'
CUTS = [44, 80, 133, 195, 267, 304, 345, 378, 418, 501, 589, 645, 710, 781, 871, 948, 980, 1059, 1097, 1141, 1177, 1224]
W, H = 120, 213
def sheet(cuts, name):
    im = Image.new('RGB', (6 * (W + 2) + 8, len(cuts) * (H + 2)), (40, 40, 40))
    for r, c in enumerate(cuts):
        for i, f in enumerate(range(c - 3, c + 3)):
            t = Image.open(f'{SRC}/f_{f:04d}.png').convert('RGB').resize((W, H), Image.LANCZOS)
            d = ImageDraw.Draw(t); d.rectangle((0, 0, 30, 10), fill=(0, 0, 0)); d.text((1, 0), str(f), fill=(255, 255, 0))
            x = i * (W + 2) + (8 if i >= 3 else 0)
            im.paste(t, (x, r * (H + 2)))
    im.save(f'{OUT}/{name}.png'); print(name, im.size)
sheet(CUTS[:11], 'cuts_a'); sheet(CUTS[11:], 'cuts_b')
