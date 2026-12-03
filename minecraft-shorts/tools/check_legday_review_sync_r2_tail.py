"""Review probe (sound lens, Leg Day, round 2): the picture's brightness on every ENCODED frame (dip and end black) and
the residual 'music' under the last line in the mix against the same residual in the film without music (codec noise).

    $BPY -m tools.check_legday_review_sync_r2_tail   -> out/test/check_legday_review_sync_r2/tail.json
"""
import json
import os
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import post  # noqa: E402
from tools import narration_sync as NS  # noqa: E402

MIX = os.path.join(ROOT, "out", "preview", "music", "legday_360x640_8spp_music.mp4")
VOICE = os.path.join(ROOT, "out", "preview", "legday_360x640_8spp.mp4")
SR = 48000


def lumas(path, w=54, h=96):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=%d:%d:flags=area" % (w, h), "-f", "rawvideo",
                          "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w).astype(np.float32)
    return a


def stems(path, v):
    mix = NS.decode_audio(path, SR, 2).astype(np.float64)
    n = min(len(v), len(mix))
    vv = np.pad(v[:n], (0, len(mix) - n))
    g = [float(np.dot(mix[:, c], vv) / np.dot(vv, vv)) for c in range(2)]
    voice = np.stack([vv * g[0], vv * g[1]], axis=1)
    return mix - voice, voice


def main():
    out = {}
    v = post.decode_audio(os.path.join(ROOT, "narration", "legday.wav"), ["aresample=48000"], channels=1)[:, 0]
    rm, vm = stems(MIX, v)
    rc, vc = stems(VOICE, v)
    hop = SR // 24
    rows = []
    for f in range(1060, 1171):
        a, b = (f - 1) * hop, f * hop

        def db(x):
            return round(20 * np.log10(max(float(np.sqrt(np.mean(x[a:b] ** 2))), 1e-12)), 1)
        rows.append({"frame": f, "mix_residual_db": db(rm), "voice_copy_residual_db": db(rc), "voice_db": db(vm)})
    out["residual"] = rows
    for r in rows[::3]:
        print("f%4d  residual on the mix %6.1f  on the voice copy %6.1f  voice %6.1f" % (r["frame"], r["mix_residual_db"],
                                                                                    r["voice_copy_residual_db"], r["voice_db"]))
    L = lumas(MIX)
    mean = L.mean(axis=(1, 2))
    out["frames"] = int(len(mean))
    out["mean_luma"] = [round(float(x), 1) for x in mean]
    print("frames", len(mean))
    for rng in ((1000, 1020), (1150, 1170)):
        print(rng, [(f, round(float(mean[f - 1]), 1)) for f in range(rng[0], rng[1] + 1)])
    dark = [i + 1 for i, x in enumerate(mean) if x < 20]
    out["dark_frames_under_20"] = dark
    print("frames with mean luma < 20:", dark)
    dst = os.path.join(ROOT, "out", "test", "check_legday_review_sync_r2", "tail.json")
    json.dump(out, open(dst, "w"), indent=1)
    print("->", dst)


if __name__ == "__main__":
    main()
