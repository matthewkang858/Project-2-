"""Reviewer's probe (read-only): the delivered mix folded to mono (a phone's single speaker): the music stem's L/R
correlation, mid and side levels, and voice minus music in speech once folded.

    $BPY -m tools.check_hello_rv_sync_mono [mix.mp4]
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
    mp4 = argv[0] if argv else os.path.join(ROOT, "out/preview/music/hello_360x640_8spp_music.mp4")
    mix = post.decode_audio(mp4)
    v = post.decode_audio(os.path.join(ROOT, "narration/hello.wav"), ["aresample=48000"], channels=1)[:, 0]
    n = len(mix)
    v = np.pad(v[:n], (0, max(0, n - len(v))))
    g = float(np.dot(mix.mean(axis=1), v)) / float(np.dot(v, v))
    voice = np.stack([v * g, v * g], axis=1)
    music = (mix - voice)[: int(45.3 * SR)]
    l, r = music[:, 0], music[:, 1]
    corr = float(np.dot(l, r) / np.sqrt(np.dot(l, l) * np.dot(r, r)))
    mid, side = (l + r) / 2, (l - r) / 2
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)          # noqa: E731
    out = {"music_lr_correlation": round(corr, 3), "music_mid_rms_db": round(db(mid), 1),
           "music_side_rms_db": round(db(side), 1),
           "music_stereo_lufs": round(post.integrated_lufs(music), 2),
           "music_mono_fold_lufs": round(post.integrated_lufs(np.stack([mid, mid], axis=1)), 2)}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
