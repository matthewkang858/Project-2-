"""Reviewer probe (round 2): the frames either side of chosen cuts, one row per cut.
Usage: python3 tools/check_legday_review_viewer_r2_cuts.py NAME C1 C2 ... (C = first frame of the new shot)
Each row: C-3, C-2, C-1 | C, C+1, C+2. Reads out/test/check_legday_review_viewer_r2/f.
Writes out/test/check_legday_review_viewer_r2/cuts_NAME.png only."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out/test/check_legday_review_viewer_r2"
name, cuts = sys.argv[1], [int(a) for a in sys.argv[2:]]
sc = 0.4
w, h = int(360 * sc), int(640 * sc)
offs = [-3, -2, -1, 0, 1, 2]
S = Image.new("RGB", (w * 6 + 8, (h + 12) * len(cuts)), (255, 0, 0))
d = ImageDraw.Draw(S)
for r, c in enumerate(cuts):
    for i, o in enumerate(offs):
        n = c + o
        im = Image.open(OUT / "f" / f"v_{n:04d}.png").convert("RGB").resize((w, h), Image.LANCZOS)
        x = i * w + (8 if o >= 0 else 0)
        y = r * (h + 12)
        S.paste(im, (x, y + 12))
        d.rectangle([x, y, x + w, y + 11], fill=(0, 0, 0))
        d.text((x + 2, y), str(n), fill=(255, 255, 0))
S.save(OUT / f"cuts_{name}.png"); print(OUT / f"cuts_{name}.png")
