"""Review probe (sound lens): the first second of the mix in 10 ms frames: voice stem, music stem (as
tools.narration_sync recovers them) and the music's share below 300 Hz, around the first word "I" (0.3245 s).

    $BPY -m tools.check_lavachicken_review_sync_start
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import narration, post                                     # noqa: E402
from tools import narration_sync as S                                  # noqa: E402

nar = narration.load("lavachicken")
mix = S.decode_audio(os.path.join(ROOT, "out/preview/music/lavachicken_360x640_8spp_music.mp4"), 48000, 2).astype(float)
v = post.decode_audio(nar.wav, ["aresample=48000"], channels=1)[:, 0]
v = np.pad(v[:len(mix)], (0, max(0, len(mix) - len(v))))
g = float(np.dot(mix.mean(1), v)) / float(np.dot(v, v))
mus = mix.mean(1) - g * v
voi = g * v
f = 480
for i in range(0, 48000, f):
    m, x = mus[i:i + f], voi[i:i + f]
    sp = np.abs(np.fft.rfft(m * np.hanning(f))) ** 2
    fr = np.fft.rfftfreq(f, 1 / 48000.)
    lo = sp[fr < 300].sum() / max(sp.sum(), 1e-20)
    print("%.2f  voice %6.1f  music %6.1f dBFS (%.0f %% < 300 Hz)" % (i / 48000., 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9),
                                                         20 * np.log10(np.sqrt(np.mean(m ** 2)) + 1e-9), 100 * lo))
