"""Review probe (sound lens): the music stem of the Twenty Minutes mix, frame by frame, against the words.
Read-only: prints only.

    $BPY -m tools.check_twentyminutes_review_sync_audio
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import narration, post  # noqa: E402
from tools import narration_sync as S  # noqa: E402

MIX = os.path.join(ROOT, "out", "preview", "music", "twentyminutes_360x640_8spp_music.mp4")
VOICE = os.path.join(ROOT, "out", "preview", "twentyminutes_360x640_8spp.mp4")
SR = 48000
FPS = 24


def db(x):
    return 20 * np.log10(max(float(x), 1e-12))


def main():
    nar = narration.load("twentyminutes", check=False)
    mix = S.decode_audio(MIX, SR, 2).astype(np.float64)
    vmp4 = S.decode_audio(VOICE, SR, 2).astype(np.float64)
    v = post.decode_audio(nar.wav, ["aresample=48000"], channels=1)[:, 0]
    n = len(mix)
    v = np.pad(v[:n], (0, max(0, n - len(v))))
    g = [float(np.dot(mix[:, c], v) / np.dot(v, v)) for c in range(2)]
    voice = np.stack([v * g[0], v * g[1]], axis=1)
    music = mix - voice
    print("samples: mix %d, voice mp4 %d, wav %d (%.4f s), film %d frames = %d samples"
          % (len(mix), len(vmp4), len(v), len(v) / SR, nar.frames, nar.frames * SR // FPS))
    # start / end clicks: first and last 10 ms
    for label, a in (("mix", mix), ("voice mp4", vmp4)):
        first = np.abs(a[:480]).max()
        last = np.abs(a[-480:]).max()
        print("%-10s first 10 ms peak %.1f dBFS, first sample %.5f; last 10 ms peak %.1f dBFS, last sample %.5f"
              % (label, db(first), a[0, 0], db(last), a[-1, 0]))
    # step between consecutive samples near start and end (a click is a jump)
    print("mix max sample step in first 5 ms: %.4f, in last 5 ms: %.4f"
          % (np.abs(np.diff(mix[:240, 0])).max(), np.abs(np.diff(mix[-240:, 0])).max()))
    # per-frame music level (RMS dBFS) and voice level
    hop = SR // FPS
    nf = len(mix) // hop
    m_rms = np.array([np.sqrt(np.mean(music[i * hop:(i + 1) * hop] ** 2)) for i in range(nf)])
    v_rms = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2)) for i in range(nf)])

    def word_at(f):
        for w in nar.words:
            if w.frame <= f <= w.frame_end:
                return w.caption
        return "-"

    print("\nmusic RMS dBFS per frame at points of interest (frame number = index + 1):")
    for a, b, label in ((1, 12, "start"), (410, 425, "the hit 417 under 'golem'"), (880, 925, "after 'ended': turnaround 907"),
                        (1070, 1105, "fade to b24's cut 1099"), (1098, 1180, "after the cut: dry")):
        print("  %s" % label)
        for f in range(a, b + 1, 1 if b - a < 20 else 3):
            i = f - 1
            if i < nf:
                print("    %4d  music %6.1f  voice %6.1f  %s" % (f, db(m_rms[i]), db(v_rms[i]), word_at(f)))
    tail = music[1098 * hop:]
    print("music after frame 1099: peak %.1f dBFS, RMS %.1f dBFS" % (db(np.abs(tail).max()), db(np.sqrt(np.mean(tail ** 2)))))
    # the 400 ms windows of speech with the lowest voice-over-music
    kv, km = post.k_weighted(voice, SR), post.k_weighted(music, SR)
    t, lv = post.block_loudness(None, SR, window=0.4, weighted=kv)
    _t, lm = post.block_loudness(None, SR, window=0.4, weighted=km)
    spoken = S._phrases(nar.words, 0.25)
    inside = np.array([any(a <= t0 and t0 + 0.4 <= b for a, b in spoken) for t0 in t])
    d = lv - lm
    idx = np.flatnonzero(inside)
    worst = idx[np.argsort(d[idx])][:12]
    print("\nthe 12 lowest 400 ms speech windows (voice minus music, LU):")
    for k in sorted(worst):
        t0 = t[k]
        ws = [w.caption for w in nar.words if w.end > t0 and w.start < t0 + 0.4]
        print("  %6.2f-%6.2f s (frames %4d-%4d)  %5.1f LU  voice %5.1f music %5.1f  %s"
              % (t0, t0 + 0.4, int(t0 * FPS) + 1, int((t0 + 0.4) * FPS) + 1, d[k], lv[k], lm[k], " ".join(ws)))
    # per sentence: median
    print("\nper sentence, median voice minus music over its 400 ms windows:")
    for s in nar.sentences:
        k = inside & (t >= s.start - 0.01) & (t + 0.4 <= s.end + 0.01)
        if k.any():
            print("  %-4s %5.1f LU (min %5.1f)  %s" % (s.id, float(np.median(d[k])), float(d[k].min()), s.text))
    # the pauses: music level in each silence of 0.5 s or more
    print("\nsilences of 0.5 s or more: music loudness (max 400 ms, momentary LUFS) and rise over under-speech median")
    under = float(np.median(lm[inside]))
    for a, b in zip(nar.words[:-1], nar.words[1:]):
        gap = b.start - a.end
        if gap >= 0.5:
            k = (t >= a.end) & (t + 0.4 <= b.start + 0.05)
            mx = float(lm[k].max()) if k.any() else float("nan")
            print("  after %-10s %5.2f s (frames %4d-%4d): music max %6.1f LUFS (%+.1f)"
                  % (a.caption, gap, a.frame_end, b.frame, mx, mx - under))


if __name__ == "__main__":
    main()
