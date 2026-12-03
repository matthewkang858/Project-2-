"""Review probe (motion lens, round 2): contact sheets of frames, read-only.

Usage:
  python3 tools/check_legday_review_motion_sheet2.py --frames 140-146 [--crop x0,y0,x1,y1] [--scale 1.0]
        [--cols 7] [--src DIR] [--prefix m_] --out out/test/check_legday_review_motion2/NAME.png

--frames: comma list of N or A-B ranges (B inclusive); optional step A-B:S.
--src / --prefix: folder and file prefix of the frames (default: the music mp4's frames extracted at 360x640 into
out/test/check_legday_review_motion2/mp4/m_####.png; the preview source frames are
out/preview/legday/360x640_8spp with prefix f_).
Writes only the --out file (must be under out/test/check_legday_review_motion*).
"""
import argparse
import os
from PIL import Image, ImageDraw

SRC = "out/test/check_legday_review_motion2/mp4"


def parse_frames(s):
    out = []
    for part in s.split(","):
        part = part.strip()
        if not part:
            continue
        step = 1
        if ":" in part:
            part, st = part.split(":")
            step = int(st)
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1, step))
        else:
            out.append(int(part))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", required=True)
    ap.add_argument("--crop", default=None)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--cols", type=int, default=7)
    ap.add_argument("--src", default=SRC)
    ap.add_argument("--prefix", default="m_")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    assert a.out.startswith("out/test/check_legday_review_motion"), a.out
    frames = parse_frames(a.frames)
    tiles = []
    for f in frames:
        p = os.path.join(a.src, "%s%04d.png" % (a.prefix, f))
        im = Image.open(p).convert("RGB")
        if a.crop:
            x0, y0, x1, y1 = [int(v) for v in a.crop.split(",")]
            im = im.crop((x0, y0, x1, y1))
        if a.scale != 1.0:
            im = im.resize((int(im.width * a.scale), int(im.height * a.scale)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 30, 11), fill=(0, 0, 0))
        d.text((2, 0), str(f), fill=(255, 255, 0))
        tiles.append(im)
    w, h = tiles[0].width, tiles[0].height
    cols = min(a.cols, len(tiles))
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 2), rows * (h + 2)), (255, 0, 255))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * (w + 2), (i // cols) * (h + 2)))
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    sheet.save(a.out)
    print(a.out, sheet.size, len(tiles), "frames")


if __name__ == "__main__":
    main()
