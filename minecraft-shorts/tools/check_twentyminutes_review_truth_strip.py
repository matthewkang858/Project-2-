"""Review probe (Minecraft truth lens): strips of preview source frames and full-size crops.

    $BPY -m tools.check_twentyminutes_review_truth_strip strip NAME F1 F2 ... [--scale 1.0]
    $BPY -m tools.check_twentyminutes_review_truth_strip crop NAME F x0 y0 x1 y1 [--scale 3]
        (crop box in fractions 0..1 of the 360x640 frame)
    $BPY -m tools.check_twentyminutes_review_truth_strip mp4 NAME F1 F2 ...   (frames of the voice mp4, captions in)

Output: out/test/check_twentyminutes_review_truth/NAME.png (read-only on the film's files).
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw

SRC = "out/preview/twentyminutes/360x640_8spp/f_%04d.png"
MP4 = "out/preview/twentyminutes_360x640_8spp.mp4"
OUT = "out/test/check_twentyminutes_review_truth"


def frame(f):
    return Image.open(SRC % f).convert("RGB")


def label(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 8 * len(text) + 6, 14], fill=(0, 0, 0))
    d.text((3, 1), text, fill=(255, 255, 0))
    return im


def strip(name, frames, scale=1.0, src=frame):
    ims = [label(src(f).resize((int(360 * scale), int(640 * scale)), Image.LANCZOS)
                 if src is frame else src(f), str(f)) for f in frames]
    w = sum(i.width for i in ims) + 2 * (len(ims) - 1)
    h = max(i.height for i in ims)
    out = Image.new("RGB", (w, h), (40, 40, 40))
    x = 0
    for i in ims:
        out.paste(i, (x, 0))
        x += i.width + 2
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".png")
    out.save(p)
    print(p, out.size)


def crop(name, f, box, scale=3.0):
    im = frame(f)
    W, H = im.size
    x0, y0, x1, y1 = box
    c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    c = c.resize((int(c.width * scale), int(c.height * scale)), Image.NEAREST)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".png")
    label(c, "%d" % f).save(p)
    print(p, c.size)


def mp4frame(f):
    tmp = os.path.join(OUT, "_mp4_%04d.png" % f)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MP4, "-vf",
                    "select=eq(n\\,%d),scale=360:640" % (f - 1), "-vframes", "1", tmp], check=True)
    im = Image.open(tmp).convert("RGB")
    os.remove(tmp)
    return im


def main(argv):
    mode, name = argv[0], argv[1]
    scale = 1.0
    if "--scale" in argv:
        i = argv.index("--scale")
        scale = float(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if mode == "strip":
        strip(name, [int(a) for a in argv[2:]], scale)
    elif mode == "crop":
        f = int(argv[2])
        crop(name, f, [float(a) for a in argv[3:7]], scale if scale != 1.0 else 3.0)
    elif mode == "mp4":
        strip(name, [int(a) for a in argv[2:]], src=mp4frame)


if __name__ == "__main__":
    main(sys.argv[1:])
