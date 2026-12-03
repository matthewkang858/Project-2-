"""Review probe (Minecraft truth): a strip of the same crop over a frame range.

python3 -m tools.check_lavachicken_review_truth_strip OUT.png x0 y0 x1 y1 SCALE COLS f0-f1[:step] ...
Crops are taken from the 1080x1920 mp4 frames extracted to out/test/check_lavachicken_review_truth/mp4.
"""
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out/test/check_lavachicken_review_truth")


def main():
    out = sys.argv[1]
    x0, y0, x1, y1 = (int(v) for v in sys.argv[2:6])
    scale, cols = float(sys.argv[6]), int(sys.argv[7])
    frames = []
    for a in sys.argv[8:]:
        if "-" in a:
            lo, rest = a.split("-")
            hi, _, step = rest.partition(":")
            frames += list(range(int(lo), int(hi) + 1, int(step or 1)))
        else:
            frames.append(int(a))
    w, h = int((x1 - x0) * scale), int((y1 - y0) * scale)
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + 14)), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(frames):
        im = Image.open(os.path.join(OUT, "mp4", "f_%04d.png" % f)).convert("RGB")
        im = im.crop((x0, y0, x1, y1)).resize((w, h), Image.LANCZOS)
        x, y = (i % cols) * w, (i // cols) * (h + 14)
        sheet.paste(im, (x, y + 14))
        d.text((x + 2, y + 1), str(f), fill=(255, 255, 0))
    sheet.save(os.path.join(OUT, out))


if __name__ == "__main__":
    main()
