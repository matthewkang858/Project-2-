"""Review probe (Minecraft truth, round 2): contact sheets and crops of the NEW preview.

python3 tools/check_lavachicken_review_truth_r2sheet.py OUT.png W COLS f1 f2-f3[:step] ...
    cells from the mp4 frames extracted (360x640 jpg) to out/test/check_lavachicken_review_truth_r2/mp4s
python3 tools/check_lavachicken_review_truth_r2sheet.py --crop OUT.png x0 y0 x1 y1 SCALE COLS frames...
    crops (in 1080x1920 coordinates) of full-size frames pulled from the music mp4 on demand
    into out/test/check_lavachicken_review_truth_r2/full (f_####.png).
Writes only under out/test/check_lavachicken_review_truth_r2.
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out/test/check_lavachicken_review_truth_r2")
MP4 = os.path.join(ROOT, "out/preview/music/lavachicken_360x640_8spp_music.mp4")


def frames_of(args):
    frames = []
    for a in args:
        if "-" in a:
            lo, rest = a.split("-")
            hi, _, step = rest.partition(":")
            frames += list(range(int(lo), int(hi) + 1, int(step or 1)))
        else:
            frames.append(int(a))
    return frames


def full(f):
    p = os.path.join(OUT, "full", "f_%04d.png" % f)
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", MP4, "-vf",
                        "select=eq(n\\,%d)" % (f - 1), "-vframes", "1", p], check=True)
    return p


def main():
    a = sys.argv[1:]
    if a[0] == "--crop":
        out = a[1]
        x0, y0, x1, y1 = (int(v) for v in a[2:6])
        scale, cols = float(a[6]), int(a[7])
        frames = frames_of(a[8:])
        w, h = int((x1 - x0) * scale), int((y1 - y0) * scale)
        get = lambda f: Image.open(full(f)).convert("RGB").crop((x0, y0, x1, y1)).resize((w, h), Image.LANCZOS)
    else:
        out, w, cols = a[0], int(a[1]), int(a[2])
        frames = frames_of(a[3:])
        h = w * 16 // 9
        get = lambda f: Image.open(os.path.join(OUT, "mp4s", "m_%04d.jpg" % f)).convert("RGB").resize((w, h), Image.LANCZOS)
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + 14)), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(frames):
        im = get(f)
        x, y = (i % cols) * w, (i // cols) * (h + 14)
        sheet.paste(im, (x, y + 14))
        d.text((x + 2, y + 1), str(f), fill=(255, 255, 0))
    sheet.save(os.path.join(OUT, out))


if __name__ == "__main__":
    main()
