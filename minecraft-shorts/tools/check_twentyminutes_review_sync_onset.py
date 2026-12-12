"""Review probe: energy and spectral centroid of narration/twentyminutes.wav in 10 ms steps around a few word
boundaries the recogniser places 3+ frames before the json (is, that, and). Read-only: prints only.

    $BPY -m tools.check_twentyminutes_review_sync_onset
"""
import os
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WAV = os.path.join(ROOT, "narration", "twentyminutes.wav")


def main():
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", WAV, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    a = np.frombuffer(p.stdout, dtype="<f4").astype(np.float64)
    sr, hop = 48000, 480
    for label, t0, t1, marks in (("everyone | is", 1.10, 1.45, {1.18: "heard 'is'", 1.356: "json 'is'"}),
                                 ("Apparently | that", 45.95, 46.50, {46.14: "heard 'that'", 46.28: "json 'that'"}),
                                 ("bed, | and", 11.55, 11.90, {11.64: "heard 'and'", 11.815: "json 'and'"})):
        print(label)
        for k in range(int(t0 * sr), int(t1 * sr), hop):
            x = a[k:k + hop]
            e = 10 * np.log10(np.mean(x * x) + 1e-12)
            spec = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
            f = np.fft.rfftfreq(len(x), 1.0 / sr)
            c = float((spec * f).sum() / (spec.sum() + 1e-12))
            hi = 10 * np.log10(spec[f > 3000].sum() / (spec.sum() + 1e-12) + 1e-12)
            t = k / float(sr)
            note = " ".join(v for m, v in marks.items() if t <= m < t + 0.01)
            print("  %6.2f s  %6.1f dB  centroid %5.0f Hz  >3k %6.1f dB  %s" % (t, e, c, hi, note))


if __name__ == "__main__":
    main()
