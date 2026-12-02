"""Reviewer's probe (read-only): the music stem's level (100 ms RMS and 400 ms momentary) and the duck gain the mix
applied, in a film-time window, from the delivered mix.

    $BPY -m tools.check_hello_rv_sync_env <t0> <t1> [mix.mp4]
"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import post                                              # noqa: E402

SR = 48000


def main(argv):
    t0, t1 = float(argv[0]), float(argv[1])
    mp4 = argv[2] if len(argv) > 2 else os.path.join(ROOT, "out/preview/music/hello_360x640_8spp_music.mp4")
    mix = post.decode_audio(mp4)
    v = post.decode_audio(os.path.join(ROOT, "narration/hello.wav"), ["aresample=48000"], channels=1)[:, 0]
    n = len(mix)
    v = np.pad(v[:n], (0, max(0, n - len(v))))
    g = float(np.dot(mix.mean(axis=1), v)) / float(np.dot(v, v))
    music = mix - np.stack([v * g, v * g], axis=1)
    tr = post.decode_audio(os.path.join(ROOT, "assets/music/numbers_instrumental.mp3"))
    s0 = int(round(10.29 * SR))
    raw = tr[s0:s0 + n]
    t, lm = post.block_loudness(music, SR, window=0.4, hop=0.05)
    _t, lr = post.block_loudness(raw, SR, window=0.4, hop=0.05)
    words = json.load(open(os.path.join(ROOT, "narration/hello.json")))["words"]
    for s in np.arange(t0, t1, 0.05):
        a, b = int(s * SR), int((s + 0.1) * SR)
        m = 20 * np.log10(np.sqrt(np.mean(music[a:b] ** 2)) + 1e-12)
        r = 20 * np.log10(np.sqrt(np.mean(raw[a:b] ** 2)) + 1e-12)
        k = int(round((s - 0.15) / 0.05))
        here = [w["text"] for w in words if w["start"] <= s + 0.05 <= w["end"]]
        print("%6.2f f%4d  music rms %6.1f  raw rms %6.1f  gain %6.1f dB  | momentary music %6.1f raw %6.1f  %s"
              % (s, int(s * 24) + 1, m, r, m - r, lm[k] if 0 <= k < len(lm) else 0, lr[k] if 0 <= k < len(lr) else 0,
                 " ".join(here)))


if __name__ == "__main__":
    main(sys.argv[1:])
