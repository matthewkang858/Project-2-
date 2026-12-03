"""Review probe (sound lens): "A barn." as committed against "A barn" spoken without its period.

    $TTS tools/check_lavachicken_review_sync_barn.py

Both spoken exactly as tools/narrate.py speaks a line (speak_sentence, am_adam, tape 1.35). Prints for each: the
delivered clip length, its last sound (energy above -40 dB of its loudest 10 ms frame), the loudest 10 ms frame of
its last 150 ms that is more than 90 % above 4 kHz (a hiss), and the pitch (praat) at 20/40/60/80/95 % of its
voicing in Hz and in semitones against the first value (a statement falls). Writes nothing.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, ROOT)
import narrate as T                                                    # noqa: E402


def main():
    import parselmouth

    eng = T.Engines(threads=2)
    for spoken in ("A barn.", "A barn"):
        c = T.speak_sentence(eng, "A barn.", spoken, "am_adam", 1.0, tape=1.35)
        x, sr = c["clip"].astype(np.float64), c["sr"]
        f10 = int(0.01 * sr)
        lv = np.array([10 * np.log10(np.mean(x[i:i + f10] ** 2) + 1e-12) for i in range(0, len(x) - f10, f10)])
        last = np.flatnonzero(lv > lv.max() - 40)[-1] * 0.01
        tail = x[-int(0.15 * sr):]
        hiss = -120.0
        for i in range(0, len(tail) - f10, f10 // 2):
            sp = np.abs(np.fft.rfft(tail[i:i + f10] * np.hanning(f10))) ** 2
            fr = np.fft.rfftfreq(f10, 1.0 / sr)
            if sp[fr > 4000].sum() > 0.9 * sp.sum():
                hiss = max(hiss, 10 * np.log10(np.mean(tail[i:i + f10] ** 2) + 1e-12))
        p = parselmouth.Sound(x, sampling_frequency=sr).to_pitch(time_step=0.005, pitch_floor=90, pitch_ceiling=500)
        f0 = p.selected_array["frequency"]
        t = p.xs()
        v = np.flatnonzero(f0 > 0)
        a, b = t[v[0]], t[v[-1]]
        qs = []
        for q in (0.2, 0.4, 0.6, 0.8, 0.95):
            tt = a + q * (b - a)
            k = np.argmin(np.abs(t - tt))
            kk = v[np.argmin(np.abs(v - k))]
            qs.append(f0[kk])
        st = [12 * np.log2(f / qs[0]) for f in qs]
        print("%-8r clip %.3f s, last sound at %.3f s, peak %.1f dBFS, tail hiss %.1f dBFS; F0 %s Hz = %s st"
              % (spoken, len(x) / float(sr), last, lv.max(), hiss, " ".join("%.0f" % f for f in qs),
                 " ".join("%+.1f" % s for s in st)))


if __name__ == "__main__":
    main()
