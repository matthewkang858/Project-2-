"""Review probe (sound lens, round 2): the end of "A barn" (b02b, take 6) in the DELIVERED files.

    $BPY -m tools.check_lavachicken_review_sync_r2barn

Decodes the voice-only preview mp4 and the music mp4 (48 kHz mono) and the committed wav, and prints 2.80-3.40 s in
10 ms frames: level (dBFS) and the share of energy above 4 kHz, for the voice mp4, the wav and the music mp4's voice
stem (the wav at its least-squares gain) and music stem (mix - voice). A hiss after "barn" shows as a frame more than
90 % above 4 kHz within 15 dB of the vowel. Changes nothing, writes nothing.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from engine import narration, post                                     # noqa: E402
from tools import narration_sync as S                                  # noqa: E402

SR = 48000


def frames(x, t0, t1):
    f = SR // 100
    out = []
    for i in range(int(t0 * SR), int(t1 * SR), f):
        seg = x[i:i + f]
        lv = 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)
        sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
        fr = np.fft.rfftfreq(len(seg), 1.0 / SR)
        hf = sp[fr > 4000].sum() / max(sp.sum(), 1e-30)
        out.append((i / SR, lv, hf))
    return out


def main():
    nar = narration.load("lavachicken")
    wav = post.decode_audio(nar.wav, ["aresample=48000"], channels=1)[:, 0].astype(np.float64)
    vm = S.decode_audio(os.path.join(ROOT, "out/preview/lavachicken_360x640_8spp.mp4"), SR, 1).astype(np.float64)
    mx = S.decode_audio(os.path.join(ROOT, "out/preview/music/lavachicken_360x640_8spp_music.mp4"), SR, 1).astype(np.float64)
    n = min(len(wav), len(mx))
    g = float(np.dot(mx[:n], wav[:n])) / float(np.dot(wav[:n], wav[:n]))
    mus = mx[:n] - g * wav[:n]
    b = nar.word("barn")
    print("barn %.4f-%.4f s; b02c 'A' starts %.4f s" % (b.start, b.end, nar.words[b.index + 1].start))
    rows = list(zip(frames(vm, 2.8, 3.4), frames(wav, 2.8, 3.4), frames(mus, 2.8, 3.4)))
    print(" t s    voice-mp4 dB  >4k%    wav dB  >4k%    music-stem dB  >4k%")
    for (t, a, ah), (_t, w, wh), (_t2, m, mh) in rows:
        print("%.2f   %7.1f  %5.1f   %7.1f  %5.1f   %7.1f  %5.1f" % (t, a, 100 * ah, w, 100 * wh, m, 100 * mh))


if __name__ == "__main__":
    main()
