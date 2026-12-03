"""Reviewer probe: a contact sheet of every Nth frame of the music preview (4 per second at N=6), in halves.
Usage: python3 tools/check_legday_review_viewer_sheet.py N A B NAME. Writes out/test/check_legday_review_viewer/sheet_NAME.png."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out/test/check_legday_review_viewer"
N, A, B, name = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
frames = list(range(A, B + 1, N))
w, h, cols = 96, 171, 16
rows = (len(frames) + cols - 1) // cols
S = Image.new("RGB", (w * cols, (h + 10) * rows), (0, 0, 0))
d = ImageDraw.Draw(S)
for i, n in enumerate(frames):
    im = Image.open(OUT / "f" / f"v_{n:04d}.png").convert("RGB").resize((w, h), Image.LANCZOS)
    x, y = (i % cols) * w, (i // cols) * (h + 10)
    S.paste(im, (x, y + 10)); d.text((x + 1, y - 1), str(n), fill=(255, 255, 0))
S.save(OUT / f"sheet_{name}.png"); print(OUT / f"sheet_{name}.png")
