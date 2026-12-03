"""Reviewer probe (round 2, client's eye): a contact sheet of the music preview frames.
Usage: python3 tools/check_legday_review_viewer_r2_sheet.py NAME A B STEP [--scale S] [--cols C]
Reads out/test/check_legday_review_viewer_r2/f/v_####.png and the timeline JSON next to it;
labels each tile with its frame, shot and the caption word in force (from the timeline).
Writes out/test/check_legday_review_viewer_r2/sheet_NAME.png only."""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out/test/check_legday_review_viewer_r2"
args = sys.argv[1:]
scale, cols = 0.4, 10
if "--scale" in args:
    i = args.index("--scale"); scale = float(args[i + 1]); del args[i:i + 2]
if "--cols" in args:
    i = args.index("--cols"); cols = int(args[i + 1]); del args[i:i + 2]
name, a, b, step = args[0], int(args[1]), int(args[2]), int(args[3])
tl = json.load(open(OUT / "timeline.json"))
def where(n):
    for s in tl:
        if s["frame_start"] <= n <= s["frame_end"]:
            w = ""
            for wd, f in s["words"]:
                if f <= n:
                    w = wd
            return s["shot"].split("_")[0], w
    return "", ""
frames = list(range(a, b + 1, step))
w, h = int(360 * scale), int(640 * scale)
rows = (len(frames) + cols - 1) // cols
S = Image.new("RGB", (w * cols, (h + 12) * rows), (15, 15, 15))
d = ImageDraw.Draw(S)
for i, n in enumerate(frames):
    im = Image.open(OUT / "f" / f"v_{n:04d}.png").convert("RGB").resize((w, h), Image.LANCZOS)
    x, y = (i % cols) * w, (i // cols) * (h + 12)
    S.paste(im, (x, y + 12))
    sh, wd = where(n)
    d.text((x + 2, y), f"{n} {sh} {wd}", fill=(255, 255, 0))
S.save(OUT / f"sheet_{name}.png"); print(OUT / f"sheet_{name}.png")
