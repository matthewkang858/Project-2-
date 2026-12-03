"""Reviewer probe: put chosen preview frames side by side at full 360x640 with labels.
Usage: python3 tools/check_legday_review_viewer_full.py NAME F1 F2 ... [--crop x0,y0,x1,y1 (fractions)] [--zoom Z]
Writes out/test/check_legday_review_viewer_r2/full_NAME.png."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out/test/check_legday_review_viewer_r2"
args = sys.argv[1:]
crop = None; zoom = 1.0
if "--crop" in args:
    i = args.index("--crop"); crop = [float(v) for v in args[i + 1].split(",")]; del args[i:i + 2]
if "--zoom" in args:
    i = args.index("--zoom"); zoom = float(args[i + 1]); del args[i:i + 2]
name, frames = args[0], [int(a) for a in args[1:]]
ims = []
for n in frames:
    im = Image.open(OUT / "f" / f"v_{n:04d}.png").convert("RGB")
    if crop:
        W, H = im.size
        im = im.crop((int(crop[0] * W), int(crop[1] * H), int(crop[2] * W), int(crop[3] * H)))
    if zoom != 1.0:
        im = im.resize((int(im.width * zoom), int(im.height * zoom)), Image.NEAREST)
    ims.append((n, im))
w, h = ims[0][1].size
cols = min(len(ims), max(1, 1440 // w))
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (w * cols, (h + 12) * rows), (0, 0, 0))
d = ImageDraw.Draw(S)
for i, (n, im) in enumerate(ims):
    x, y = (i % cols) * w, (i // cols) * (h + 12)
    S.paste(im, (x, y + 12)); d.text((x + 2, y), str(n), fill=(255, 255, 0))
S.save(OUT / f"full_{name}.png"); print(OUT / f"full_{name}.png")
