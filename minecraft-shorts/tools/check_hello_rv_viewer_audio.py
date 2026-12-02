"""Reviewer probe (read-only): the music bed against the voice, per film frame.

Reads out/test/check_hello_rv_viewer/audio/music_mix.wav and voice.wav (mono 48 kHz, extracted from the two
preview mp4s) and prints, for frame windows (1/24 s), the RMS in dBFS of the mix, the voice and the residual
(mix - voice = the music bed as delivered), over the frame ranges given (default: key stretches).
Usage: python3 -m tools.check_hello_rv_viewer_audio [a-b ...]
"""
import sys
import wave

import numpy as np

ROOT = 'out/test/check_hello_rv_viewer/audio/'


def read(p):
    w = wave.open(p)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    return x


def db(x):
    r = np.sqrt(np.mean(x * x)) if len(x) else 0.0
    return 20 * np.log10(max(r, 1e-9))


def main():
    mix, voc = read(ROOT + 'music_mix.wav'), read(ROOT + 'voice.wav')
    n = min(len(mix), len(voc))
    mix, voc = mix[:n], voc[:n]
    # best gain of the voice inside the mix (least squares) to separate the bed
    g = float(np.dot(mix, voc) / np.dot(voc, voc))
    res = mix - g * voc
    print('voice gain in mix %.3f; whole film: mix %.1f dB, voice %.1f dB, bed %.1f dB' % (g, db(mix), db(voc), db(res)))
    spf = 48000 // 24
    ranges = sys.argv[1:] or ['1-60', '225-245', '1040-1100', '1150-1220']
    for r in ranges:
        a, b = [int(v) for v in r.split('-')]
        print('frames %s' % r)
        for f in range(a, b + 1):
            i = (f - 1) * spf
            seg = slice(i, i + spf)
            print('  %4d  mix %6.1f  voice %6.1f  bed %6.1f' % (f, db(mix[seg]), db(g * voc[seg]), db(res[seg])))


if __name__ == '__main__':
    main()
