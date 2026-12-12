"""Motion review sheets (read-only): rows of preview frames, labelled, optionally cropped and enlarged.

    $BPY -m tools.check_twentyminutes_review_motion_sheet OUT.png ROW [ROW ...] [--w 180] [--crop x0,y0,x1,y1]
    ROW = comma-separated frames, e.g. 57,58,59,60,61,62 ; a range a-b[:step] is allowed (e.g. 700-721:3)
    --crop takes fractions of the frame (0-1); the crop is scaled to width --w.
Output under out/test/check_twentyminutes_review_motion/.
"""
import os
import sys

from PIL import Image, ImageDraw

SRC = "out/preview/twentyminutes/360x640_8spp"


def frames_of(spec):
    out = []
    for part in spec.split(","):
        if "-" in part:
            rng, _, step = part.partition(":")
            a, b = rng.split("-")
            out += list(range(int(a), int(b) + 1, int(step or 1)))
        elif part:
            out.append(int(part))
    return out


def main():
    args = sys.argv[1:]
    w = 180
    crop = None
    if "--w" in args:
        i = args.index("--w")
        w = int(args[i + 1])
        del args[i:i + 2]
    if "--crop" in args:
        i = args.index("--crop")
        crop = [float(v) for v in args[i + 1].split(",")]
        del args[i:i + 2]
    out, rows = args[0], [frames_of(r) for r in args[1:]]
    ims = []
    for row in rows:
        r = []
        for f in row:
            im = Image.open(os.path.join(SRC, "f_%04d.png" % f)).convert("RGB")
            if crop:
                W, H = im.size
                im = im.crop((int(crop[0] * W), int(crop[1] * H), int(crop[2] * W), int(crop[3] * H)))
            h = int(round(im.size[1] * w / float(im.size[0])))
            im = im.resize((w, h), Image.LANCZOS if not crop else Image.NEAREST)
            d = ImageDraw.Draw(im)
            d.rectangle((0, 0, 34, 12), fill=(0, 0, 0))
            d.text((2, 0), str(f), fill=(255, 255, 0))
            r.append(im)
        ims.append(r)
    cols = max(len(r) for r in ims)
    h = max(im.size[1] for r in ims for im in r)
    sheet = Image.new("RGB", (cols * (w + 2), len(ims) * (h + 2)), (40, 40, 40))
    for j, r in enumerate(ims):
        for i, im in enumerate(r):
            sheet.paste(im, (i * (w + 2), j * (h + 2)))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    sheet.save(out)
    print(out, sheet.size)


if __name__ == "__main__":
    main()
