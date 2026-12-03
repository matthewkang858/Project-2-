"""Review probe (Minecraft truth): contact sheets of preview frames.

python3 -m tools.check_lavachicken_review_truth_sheet OUT.png SRC W COLS f1 f2 ...
SRC: 'mp4' (frames extracted to out/test/check_lavachicken_review_truth/mp4/f_####.png)
     or 'png' (the 360x640 source frames). W = cell width in px.
Writes only under out/test/check_lavachicken_review_truth.
"""
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out/test/check_lavachicken_review_truth")


def path(src, f):
    if src == "mp4":
        return os.path.join(OUT, "mp4", "f_%04d.png" % f)
    return os.path.join(ROOT, "out/preview/lavachicken/360x640_8spp/f_%04d.png" % f)


def main():
    out, src, w, cols = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    frames = []
    for a in sys.argv[5:]:
        if "-" in a:
            lo, rest = a.split("-")
            hi, _, step = rest.partition(":")
            frames += list(range(int(lo), int(hi) + 1, int(step or 1)))
        else:
            frames.append(int(a))
    h = w * 16 // 9
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + 14)), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(frames):
        p = path(src, f)
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS)
        x, y = (i % cols) * w, (i // cols) * (h + 14)
        sheet.paste(im, (x, y + 14))
        d.text((x + 2, y + 1), str(f), fill=(255, 255, 0))
    sheet.save(os.path.join(OUT, out) if not os.path.isabs(out) else out)


if __name__ == "__main__":
    main()
