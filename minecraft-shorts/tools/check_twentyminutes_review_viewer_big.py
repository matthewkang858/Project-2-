"""Reviewer's probe (viewer's eye): frames of the music preview at 540x960 (half the delivered size), tiled side by
side with the frame number and spoken word, into out/test/check_twentyminutes_review_viewer/big_<name>.jpg.

    python3 tools/check_twentyminutes_review_viewer_big.py NAME F1 F2 ... [--src mp4] [--w 540]
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "out", "test", "check_twentyminutes_review_viewer")
SRC = os.path.join(ROOT, "out", "preview", "music", "twentyminutes_360x640_8spp_music.mp4")


def main():
    args = sys.argv[1:]
    src, w = SRC, 540
    if "--src" in args:
        i = args.index("--src"); src = args[i + 1]; del args[i:i + 2]
    if "--w" in args:
        i = args.index("--w"); w = int(args[i + 1]); del args[i:i + 2]
    name, frames = args[0], [int(a) for a in args[1:]]
    rows = json.load(open(os.path.join(OUT, "timeline.json")))
    os.makedirs(os.path.join(OUT, "big"), exist_ok=True)
    ims = []
    tag = "lc_" if "lavachicken" in src else ("hello_" if "hello" in src else ("legday_" if "legday" in src else ""))
    for f in frames:
        p = os.path.join(OUT, "big", "%s%d_%d.jpg" % (tag, f, w))
        if not os.path.exists(p):
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf",
                                   "select=eq(n\\,%d),scale=%d:%d" % (f - 1, w, w * 16 // 9), "-frames:v", "1", p])
        im = Image.open(p).convert("RGB")
        word = ""
        if not tag:
            for r in rows:
                for wd, wf in r["words"]:
                    if wf <= f:
                        word = wd
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, im.width, 14), fill=(0, 0, 0))
        d.text((3, 1), "%s%d  %s" % (tag, f, word), fill=(255, 255, 0))
        ims.append(im)
    W, H = ims[0].size
    sheet = Image.new("RGB", (len(ims) * (W + 2), H), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * (W + 2), 0))
    p = os.path.join(OUT, "big_%s.jpg" % name)
    sheet.save(p, quality=85)
    print(p, sheet.size)


if __name__ == "__main__":
    main()
