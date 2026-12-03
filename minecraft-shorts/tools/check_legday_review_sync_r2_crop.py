"""Review probe (sound lens, Leg Day, round 2): crops of ENCODED frames of the music preview at full size, side by side.

    $BPY -m tools.check_legday_review_sync_r2_crop NAME F0-F1[:STEP] X0 Y0 X1 Y1 [SCALE]
  (crop box in 1080x1920 pixels) -> out/test/check_legday_review_sync_r2/crop_NAME.png
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP4 = os.path.join(ROOT, "out", "preview", "music", "legday_360x640_8spp_music.mp4")
OUT = os.path.join(ROOT, "out", "test", "check_legday_review_sync_r2")


def grab(frames):
    sel = "+".join("eq(n\\,%d)" % (f - 1) for f in frames)
    cmd = ["ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s'" % sel, "-vsync", "0", "-f", "rawvideo",
           "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = 1080 * 1920 * 3
    return [Image.fromarray(np.frombuffer(raw[i:i + n], dtype=np.uint8).reshape(1920, 1080, 3)) for i in range(0, len(raw), n)]


def main():
    name, rng = sys.argv[1], sys.argv[2]
    x0, y0, x1, y1 = [int(v) for v in sys.argv[3:7]]
    scale = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
    spec = rng.split(":")
    a, b = [int(v) for v in spec[0].split("-")]
    step = int(spec[1]) if len(spec) > 1 else 1
    frames = list(range(a, b + 1, step))
    ims = grab(frames)
    tw, th = int((x1 - x0) * scale), int((y1 - y0) * scale)
    cols = min(8, len(frames))
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 16)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for i, (f, im) in enumerate(zip(frames, ims)):
        x, y = (i % cols) * tw, (i // cols) * (th + 16)
        sheet.paste(im.crop((x0, y0, x1, y1)).resize((tw, th), Image.LANCZOS), (x, y + 16))
        d.text((x + 3, y + 2), str(f), fill=(255, 255, 120))
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, "crop_%s.png" % name)
    sheet.save(dst)
    print(dst)


if __name__ == "__main__":
    main()
