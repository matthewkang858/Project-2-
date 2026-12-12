"""Review probe (sound / captions lens): every caption of Twenty Minutes as an image, and the film's caption plan
against the encoded mp4. Read-only: writes only under out/test/check_twentyminutes_review_sync/.

    $BPY -m tools.check_twentyminutes_review_sync_captions widths     # x extent and scale of every distinct caption
    $BPY -m tools.check_twentyminutes_review_sync_captions plan       # film caption_plan vs nar.caption_frames() vs
                                                                       #   the meta.json captions the mp4 was encoded from
    $BPY -m tools.check_twentyminutes_review_sync_captions strip      # the long words and one-frame captions on their
                                                                       #   frames, as they are in the mp4 (phone size)
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import captions as cap  # noqa: E402
from engine import narration  # noqa: E402

OUT = os.path.join(ROOT, "out", "test", "check_twentyminutes_review_sync")
MP4 = os.path.join(ROOT, "out", "preview", "music", "twentyminutes_360x640_8spp_music.mp4")
META = os.path.join(ROOT, "out", "preview", "twentyminutes", "360x640_8spp", "meta.json")


def widths():
    nar = narration.load("twentyminutes", check=False)
    seen = {}
    for w in nar.words:
        if w.caption and w.caption not in seen:
            layer = np.asarray(cap.draw_caption(w.caption))
            a = layer[..., 3] > 0
            cols, rows = np.flatnonzero(a.any(axis=0)), np.flatnonzero(a.any(axis=1))
            seen[w.caption] = (cols[0] / 1080.0, (cols[-1] + 1) / 1080.0, rows[0] / 1920.0, (rows[-1] + 1) / 1920.0)
    for c, (x0, x1, y0, y1) in sorted(seen.items(), key=lambda kv: kv[1][0]):
        print("%-12s x %5.1f-%5.1f %%  (width %5.1f %%)  y %5.1f-%5.1f %%" % (c, 100 * x0, 100 * x1, 100 * (x1 - x0),
                                                                          100 * y0, 100 * y1))


def plan():
    from films import twentyminutes as TM

    nar = narration.load("twentyminutes", TM.NARRATION, fps=TM.FPS)
    rows = TM.timeline(nar)
    cuts = TM.caption_cuts(nar, rows)
    fps = float(nar.fps)
    film = [(c, int(math.ceil(t0 * fps - narration.EPS)) + 1, int(math.ceil(t1 * fps - narration.EPS)))
            for c, t0, t1 in TM.captions(nar, cuts)]
    engine_default = nar.caption_frames()
    with open(META, encoding="utf-8") as f:
        meta = json.load(f)
    encoded = [(c, int(math.ceil(t0 * fps - narration.EPS)) + 1, int(math.ceil(t1 * fps - narration.EPS)))
               for c, t0, t1 in meta["captions"]]
    starts = {r.frame_start for r in rows}
    print("captions: film %d, engine default %d, encoded (meta.json) %d" % (len(film), len(engine_default), len(encoded)))
    print("film plan == encoded meta captions: %s" % (film == encoded))
    diff = [(a, b) for a, b in zip(film, engine_default) if a[1] != b[1]]
    print("first frames that differ, film vs engine default (%d):" % len(diff))
    for a, b in diff:
        print("   %-8s film %4d-%-4d  engine %4d-%-4d" % (a[0], a[1], a[2], b[1], b[2]))
    one = [c for c in film if c[2] - c[1] + 1 < 2]
    print("one-frame captions in the film: %s" % one)
    eng_one = [c for c in engine_default if c[2] - c[1] + 1 < 2]
    print("one-frame captions with the engine default: %s" % eng_one)
    across = []
    for c, a, b in film:
        for s in starts:
            if a < s <= b:
                across.append((c, a, b, s))
    print("captions across a cut: %s" % across)
    after_cut = [(c, a, a - max(s for s in starts if s <= a)) for c, a, b in film]
    print("captions starting on a cut frame or the frame after: %s"
          % [(c, a, d) for c, a, d in after_cut if d <= 1])
    # how long each caption is on, and blank stretches inside speech
    print("on-screen frames: %s" % sorted(((b - a + 1, c, a) for c, a, b in film))[:14])
    gaps = []
    for (c0, a0, b0), (c1, a1, b1) in zip(film, film[1:]):
        if a1 - b0 - 1 > 0:
            gaps.append((c0, b0, c1, a1, a1 - b0 - 1))
    print("blank frames between captions (from, to, frames): %s" % gaps)
    return film


def grab(frames, name, scale=0.25):
    """Frames from the mp4 (1-based numbers), each downscaled (phone size: 270x480), in one row."""
    tiles = []
    for f in frames:
        t = max(0.0, (f - 1 - 0.1) / 24.0)   # the first frame with pts >= t is frame f
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % t, "-i", MP4, "-frames:v", "1",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
        img = Image.frombuffer("RGB", (1080, 1920), p.stdout, "raw", "RGB", 0, 1)
        tiles.append(img.resize((int(1080 * scale), int(1920 * scale)), Image.LANCZOS))
    W, H = tiles[0].size
    sheet = Image.new("RGB", (W * len(tiles) + 4 * (len(tiles) - 1), H), (40, 40, 40))
    for i, t in enumerate(tiles):
        sheet.paste(t, (i * (W + 4), 0))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    sheet.save(path)
    print(path)


def strip():
    args = [a for a in sys.argv[2:]]
    if args:
        grab([int(a) for a in args[1:]], args[0])
        return
    grab([28, 118, 620, 686, 786, 1105], "long_words.png")


def decode(frames, scale):
    out = {}
    for f in frames:
        t = max(0.0, (f - 1 - 0.1) / 24.0)   # the first frame with pts >= t is frame f
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % t, "-i", MP4, "-frames:v", "1",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
        img = Image.frombuffer("RGB", (1080, 1920), p.stdout, "raw", "RGB", 0, 1)
        out[f] = img.resize((int(1080 * scale), int(1920 * scale)), Image.LANCZOS)
    return out


def grid(items, name, cols=8, scale=0.2):
    """items: [(frame, label)]: a labelled grid of mp4 frames."""
    from PIL import ImageDraw

    imgs = decode(sorted({f for f, _l in items}), scale)
    W, H = imgs[items[0][0]].size
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (W + 4), rows * (H + 18)), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    for i, (f, label) in enumerate(items):
        x, y = (i % cols) * (W + 4), (i // cols) * (H + 18)
        sheet.paste(imgs[f], (x, y + 16))
        d.text((x + 2, y + 2), "%d %s" % (f, label), fill=(255, 255, 0))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    sheet.save(path)
    print(path)


WORDS = [  # (frame, word): the word's own frame and a few frames into it
    (13, "village"), (20, "village+7"), (45, "player"), (50, "player+5"), (115, "grownups"), (124, "grownups+9"),
    (140, "pause"), (158, "mom"), (163, "lives"), (171, "top"), (180, "glass"), (187, "tower"), (200, "hat hold"),
    (219, "wave"), (232, "arms"), (245, "that"), (275, "bed"), (287, "zombie"), (298, "box"), (317, "zombie"),
    (331, "reach"), (340, "her"), (358, "have"), (399, "scared"), (412, "iron"), (419, "golem"), (427, "comes"),
    (440, "us"), (461, "every"), (466, "time"), (492, "water"), (499, "pushes"), (514, "lava"), (522, "lava end"),
    (555, "iron"), (564, "leaves"), (571, "poppies"), (608, "dirt"), (613, "staircase"), (650, "gap"), (657, "one"),
    (662, "block"), (685, "Grownups"), (695, "fit"), (705, "do"), (724, "Mom"), (734, "looks"), (740, "me"),
    (756, "zombie"), (782, "Childhood"), (800, "twenty"), (805, "minutes"), (831, "mine"), (841, "her"),
    (874, "inside"), (887, "ended-1"), (888, "ended"), (919, "Now"), (929, "fit"), (958, "counted"), (967, "twice"),
    (983, "brought"), (989, "bed2"), (995, "bed"), (1028, "afraid"), (1038, "player"), (1063, "afraid"),
    (1073, "zombie"), (1101, "Apparently"), (1111, "that"), (1114, "last ce23"), (1115, "counts"), (1125, "golem"),
    (1140, "hold"), (1160, "hold"), (1174, "last pic"),
]


def words():
    half = (len(WORDS) + 1) // 2
    grid(WORDS[:half], "words_1.png")
    grid(WORDS[half:], "words_2.png")


if __name__ == "__main__":
    if sys.argv[1] != "detail":
        {"widths": widths, "plan": plan, "strip": strip, "words": words}[sys.argv[1]]()


def detail():
    """Full-width crops of the caption band and the frames around the moments the review asks about."""
    grid([(f, "") for f in (1034, 1036, 1037, 1038, 1039, 1040, 1042, 1045)], "gp22_player.png", cols=8, scale=0.25)
    grid([(f, "") for f in (782, 790, 800, 805, 874, 885, 887, 888)], "white_bed.png", cols=8, scale=0.25)
    grid([(f, "") for f in (213, 215, 217, 219, 222, 226, 229, 232)], "wave.png", cols=8, scale=0.25)
    grid([(f, "") for f in (66, 72, 76, 82, 85, 90, 95, 99)], "pause_not.png", cols=8, scale=0.25)
    grid([(f, "") for f in (126, 130, 134, 138, 142, 143, 148, 155)], "pause_grownups.png", cols=8, scale=0.25)
    grid([(f, "") for f in (1083, 1090, 1095, 1099, 1101, 1110, 1114, 1115)], "end_ce23.png", cols=8, scale=0.25)
    grid([(f, "") for f in (1120, 1124, 1125, 1126, 1135, 1150, 1165, 1174)], "end_gm24.png", cols=8, scale=0.25)


if __name__ == "__main__" and sys.argv[1] == "detail":
    detail()
