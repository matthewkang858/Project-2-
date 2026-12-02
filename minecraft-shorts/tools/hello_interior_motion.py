"""The Hello, interior (re-voice): the sequence's motion from render.py's 270x480 / 7-sample preview frames.

    python3 tools/hello_interior_motion.py [--dir out/preview/hello/270x480_7spp]
1. joins in03_bed 101-149, in16_empty 742-781, in17_window 782-826 (the re-voiced film's frames) into
   out/test/hello_interior_revoice_motion.mp4 (24 fps, H.264), with the caption word of each frame burnt in small at
   the top left together with the frame number (meta.json's captions; the film's own captions are not drawn on
   previews), so the mp4 can be checked word by word;
2. prints the mean absolute difference (0-255 grey) between consecutive frames of every shot (the motion a viewer
   sees: a push and a handheld that never stop), first and last few frames, and the largest jump;
3. writes strips (frame number and caption word under each tile) of the frames around every cut and action word
   into the scratchpad folder given by --strips (default: out/test), for looking at.
Needs Pillow, numpy and ffmpeg. Nothing is rendered.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = [("in03_bed", 101, 149), ("in16_empty", 742, 781), ("in17_window", 782, 826)]
STRIPS = {
    "in03_open_turn": [101, 102, 103, 105, 107, 109, 111, 113, 115, 117, 119],
    "in03_snap_end": [121, 123, 124, 125, 126, 128, 133, 137, 141, 145, 147, 148, 149],
    "in16_all": [742, 743, 744, 746, 751, 757, 762, 767, 772, 777, 779, 780, 781],
    "in17_all": [782, 783, 784, 786, 792, 797, 801, 807, 812, 817, 822, 824, 825, 826],
}


def word_at(caps, frame, fps=24):
    """The caption word on screen in frame `frame` (1-based; captions are in seconds from frame 1's start)."""
    t = (frame - 1 + 0.5) / float(fps)
    for w, a, b in caps:
        if a <= t < b:
            return w
    return ""


def main(argv):
    """See the module docstring."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=os.path.join(ROOT, "out", "preview", "hello", "270x480_7spp"))
    ap.add_argument("--out", default=os.path.join(ROOT, "out", "test", "hello_interior_revoice_motion.mp4"))
    ap.add_argument("--strips", default=os.path.join(ROOT, "out", "test"))
    args = ap.parse_args(argv)
    caps = json.load(open(os.path.join(args.dir, "meta.json")))["captions"]
    frames = [f for _n, a, b in SHOTS for f in range(a, b + 1)]
    missing = [f for f in frames if not os.path.exists(os.path.join(args.dir, "f_%04d.png" % f))]
    if missing:
        print("missing preview frames: %s" % missing)
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        for i, f in enumerate(frames):
            with Image.open(os.path.join(args.dir, "f_%04d.png" % f)) as im:
                im = im.convert("RGB")
                d = ImageDraw.Draw(im)
                d.rectangle((0, 0, 120, 14), fill=(0, 0, 0))
                d.text((3, 2), "%d %s" % (f, word_at(caps, f)), fill=(255, 255, 255))
                im.save(os.path.join(tmp, "s_%04d.png" % i))
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i",
                               os.path.join(tmp, "s_%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                               "-crf", "18", args.out])
    print("motion -> %s (%d frames, %.2f s)" % (args.out, len(frames), len(frames) / 24.0))

    grey = {}
    for f in frames:
        with Image.open(os.path.join(args.dir, "f_%04d.png" % f)) as im:
            grey[f] = np.asarray(im.convert("L"), dtype=np.float64)
    for name, a, b in SHOTS:
        diffs = [np.abs(grey[f] - grey[f - 1]).mean() for f in range(a + 1, b + 1)]
        big = int(np.argmax(diffs))
        print("%-12s %4d-%4d  frame-to-frame diff: first %s  last %s  median %.2f  max %.2f at %d->%d  luma %.1f..%.1f"
              % (name, a, b, " ".join("%.2f" % v for v in diffs[:4]), " ".join("%.2f" % v for v in diffs[-4:]),
                 float(np.median(diffs)), diffs[big], a + big, a + big + 1,
                 min(grey[f].mean() for f in range(a, b + 1)), max(grey[f].mean() for f in range(a, b + 1))))
    for x, y in [(149, 742), (781, 782)]:
        print("cut %d|%d luma %.1f -> %.1f" % (x, y, grey[x].mean(), grey[y].mean()))

    for name, fl in STRIPS.items():
        tiles = []
        for f in fl:
            with Image.open(os.path.join(args.dir, "f_%04d.png" % f)) as im:
                t = im.convert("RGB").resize((135, 240))
            canvas = Image.new("RGB", (135, 256), (0, 0, 0))
            canvas.paste(t, (0, 0))
            ImageDraw.Draw(canvas).text((3, 242), "%d %s" % (f, word_at(caps, f)), fill=(255, 255, 255))
            tiles.append(canvas)
        per = 7
        rows = (len(tiles) + per - 1) // per
        sheet = Image.new("RGB", (135 * per, 256 * rows), (20, 20, 20))
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % per) * 135, (i // per) * 256))
        path = os.path.join(args.strips, "hello_interior_rv_strip_%s.png" % name)
        sheet.save(path)
        print("strip -> %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
