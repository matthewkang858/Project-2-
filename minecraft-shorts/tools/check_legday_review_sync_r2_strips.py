"""Review probe (sound lens, Leg Day): sheets of ENCODED frames of the music preview (captions included), each tile
labelled with its frame number, its shot, the word being spoken on it (narration/legday.json) and the caption the
mp4 shows (out/test/check_legday_review_sync_mix.json 'seen', made by tools.check_legday_review_sync_mix).

    $BPY -m tools.check_legday_review_sync_r2_strips words          # every action word at the middle of its span
    $BPY -m tools.check_legday_review_sync_r2_strips f:1008-1018    # a frame range (step 1) or f:A-B:S (step S)
    $BPY -m tools.check_legday_review_sync_r2_strips full:1110      # one encoded frame at 1080x1920 (phone size check)
  -> out/test/check_legday_review_sync_r2/strip_<name>.png (round 2 copy)
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP4 = os.path.join(ROOT, "out", "preview", "music", "legday_360x640_8spp_music.mp4")
OUT = os.path.join(ROOT, "out", "test")
OUT2 = os.path.join(ROOT, "out", "test", "check_legday_review_sync_r2")

ACTION = ["mines", "stone", "fists", "drops", "nothing", "counts", "rep", "chicken", "farm", "cow", "farm", "protein",
          "Milk", "fill", "told", "redstoner", "arms", "three", "pixels", "four", "piston", "lifts", "twelve", "blocks",
          "cheating", "carry", "twelve", "anvils", "wall", "leg", "day", "anvil", "put", "sticky", "piston", "why",
          "pillagers", "came", "punch", "Pillagers", "crossbows", "hid", "cows", "flipped", "lever", "pulled", "back",
          "anvils", "fell", "road", "banner", "bottle", "Steve", "redstone", "cheating", "carried", "all", "twelve",
          "back", "dark", "leg", "day", "reloading"]


def grab(frames, tw, th):
    """Frames (1-based numbers) of the mp4 as PIL images at tw x th."""
    sel = "+".join("eq(n\\,%d)" % (f - 1) for f in frames)
    cmd = ["ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s',scale=%d:%d:flags=area" % (sel, tw, th),
           "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = tw * th * 3
    return [Image.fromarray(np.frombuffer(raw[i:i + n], dtype=np.uint8).reshape(th, tw, 3)) for i in range(0, len(raw), n)]


def main(argv=None):
    args = (sys.argv[1:] if argv is None else argv) or ["words"]
    nar = json.load(open(os.path.join(ROOT, "narration", "legday.json")))
    fps = nar["fps"]
    seen = json.load(open(os.path.join(OUT, "check_legday_review_sync_r2", "mix.json")))["seen"]
    tl = json.loads(subprocess.check_output([sys.executable, "-m", "tools.legday_timeline", "--json"], cwd=ROOT,
                                            stderr=subprocess.DEVNULL))

    def shot_of(f):
        for s in tl:
            if s["frame_start"] <= f <= s["frame_end"]:
                return s["shot"]
        return "?"

    def said(f):
        t = (f - 0.5) / fps
        for w in nar["words"]:
            if w["start"] <= t < w["end"]:
                return w["caption"]
        return "-"

    for name in args:
        if name.startswith("full:"):
            f = int(name[5:])
            im = grab([f], 1080, 1920)[0]
            dst = os.path.join(OUT2, "full_%04d.png" % f)
            im.save(dst)
            print(dst)
            continue
        labels = {}
        if name == "words":
            frames, k = [], 0
            for w in ACTION:
                while k < len(nar["words"]) and nar["words"][k]["caption"] != w:
                    k += 1
                if k >= len(nar["words"]):
                    break
                ww = nar["words"][k]
                f = int(((ww["start"] + ww["end"]) / 2.0) * fps) + 1
                frames.append(f)
                labels[f] = w
                k += 1
            tw, th, cols = 180, 320, 8
        else:
            spec = name[2:].split(":")
            a, b = [int(x) for x in spec[0].split("-")]
            step = int(spec[1]) if len(spec) > 1 else 1
            frames = list(range(a, b + 1, step))
            tw, th, cols = 180, 320, 8
        frames = sorted(set(frames))
        ims = grab(frames, tw, th)
        rows = (len(frames) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for i, (f, im) in enumerate(zip(frames, ims)):
            x, y = (i % cols) * tw, (i // cols) * (th + 30)
            sheet.paste(im, (x, y + 30))
            d.text((x + 3, y + 2), "%d %s say:%s" % (f, shot_of(f)[:6], said(f)), fill=(255, 255, 120))
            d.text((x + 3, y + 15), "cap:%s" % (seen[f - 1] or "-"), fill=(150, 220, 255))
        tag = name.replace(":", "_")
        dst = os.path.join(OUT2, "strip_%s.png" % tag)
        sheet.save(dst)
        print(dst, len(ims), "frames")


if __name__ == "__main__":
    main()
