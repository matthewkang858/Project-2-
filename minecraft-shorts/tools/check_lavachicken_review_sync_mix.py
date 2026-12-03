"""Review probe (sound lens): the Lava Chicken preview mix taken apart.

    $BPY -m tools.check_lavachicken_review_sync_mix

Stems exactly as tools.narration_sync recovers them (narration wav at its least-squares gain = voice, mix - voice =
music). Prints: the worst 400 ms speech windows (voice minus music, flat and phone) with the words in them; the music's
short-term level (100 ms hop) around the film's start, the pauses and the end; where the music falls silent; the first
and last samples of both files (clicks); per-word voice-minus-music over each word's own span. Writes
out/test/check_lavachicken_review_sync_mix.json. Changes nothing.
"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import narration, post                                     # noqa: E402
from tools import narration_sync as S                                  # noqa: E402

MIX = "out/preview/music/lavachicken_360x640_8spp_music.mp4"
VOICE = "out/preview/lavachicken_360x640_8spp.mp4"
SR = 48000


def db(x):
    return 20 * np.log10(max(float(x), 1e-12))


def main():
    nar = narration.load("lavachicken")
    mix = S.decode_audio(os.path.join(ROOT, MIX), SR, 2).astype(np.float64)
    vmp4 = S.decode_audio(os.path.join(ROOT, VOICE), SR, 2).astype(np.float64)
    v = post.decode_audio(nar.wav, ["aresample=48000"], channels=1)[:, 0]
    n = min(len(v), len(mix))
    v = np.pad(v[:n], (0, len(mix) - n))
    vv = float(np.dot(v, v))
    gl, gr = float(np.dot(mix[:, 0], v)) / vv, float(np.dot(mix[:, 1], v)) / vv
    voice = np.stack([v * gl, v * gr], axis=1)
    music = mix - voice
    out = {}
    print("samples mix %d voice-mp4 %d wav %d; film %.4f s" % (len(mix), len(vmp4), len(v), nar.frames / 24.0))
    # clicks: the first / last 5 ms
    for name, a in (("mix", mix), ("voice_mp4", vmp4), ("music_stem", music)):
        head, tail = a[:240], a[-240:]
        print("%-10s first sample %+.5f  max |first 5 ms| %.5f (%.1f dBFS)  last sample %+.5f  max |last 5 ms| %.5f"
              " (%.1f dBFS)  peak %.1f dBFS" % (name, a[0, 0], np.abs(head).max(), db(np.abs(head).max()), a[-1, 0],
                                                np.abs(tail).max(), db(np.abs(tail).max()), db(np.abs(a).max())))
    # level envelopes, 100 ms hop, 400 ms window, K-weighted (flat and phone)
    res = {}
    for phone in (False, True):
        kv, km = post.k_weighted(voice, SR, phone=phone), post.k_weighted(music, SR, phone=phone)
        t, lv = post.block_loudness(None, SR, window=0.4, weighted=kv)
        _t, lm = post.block_loudness(None, SR, window=0.4, weighted=km)
        res[phone] = (t, lv, lm)
    t, lv, lm = res[False]
    _t, lvp, lmp = res[True]
    hop = t[1] - t[0]
    print("400 ms windows: hop %.3f s" % hop)
    spoken = S._phrases(nar.words, 0.25)
    inside = np.array([any(a <= t0 and t0 + 0.4 <= b for a, b in spoken) for t0 in t])
    d, dp = lv - lm, lvp - lmp
    order = np.argsort(np.where(inside, dp, 99))[:12]
    print("\nWORST 400 ms speech windows (phone), voice - music:")
    worst = []
    for i in order:
        ws = [w.text for w in nar.words if w.end > t[i] and w.start < t[i] + 0.4]
        print("  t %6.2f-%6.2f (f%4d-%4d)  flat %5.1f  phone %5.1f  voice %6.1f music %6.1f  %s"
              % (t[i], t[i] + 0.4, int(t[i] * 24) + 1, int((t[i] + 0.4) * 24) + 1, d[i], dp[i], lv[i], lm[i],
                 " ".join(ws)))
        worst.append({"t": round(float(t[i]), 2), "flat": round(float(d[i]), 1), "phone": round(float(dp[i]), 1),
                      "words": ws})
    out["worst_windows"] = worst
    # per word: voice energy vs music energy over the word's own span (flat RMS of K-weighted signals)
    kv, km = post.k_weighted(voice, SR), post.k_weighted(music, SR)
    kvp, kmp = post.k_weighted(voice, SR, phone=True), post.k_weighted(music, SR, phone=True)
    per = []
    for w in nar.words:
        a, b = int(w.start * SR), int(max(w.end, w.start + 0.05) * SR)
        ev = np.mean(kv[a:b] ** 2) + 1e-20
        em = np.mean(km[a:b] ** 2) + 1e-20
        evp = np.mean(kvp[a:b] ** 2) + 1e-20
        emp = np.mean(kmp[a:b] ** 2) + 1e-20
        per.append((w.text, w.start, w.end, 10 * np.log10(ev / em), 10 * np.log10(evp / emp), w.frame))
    per_sorted = sorted(per, key=lambda r: r[4])
    print("\nWORDS with the least voice over music on their own span (phone weighting):")
    for r in per_sorted[:15]:
        print("  %-12s %6.3f-%6.3f f%4d  flat %5.1f dB  phone %5.1f dB" % (r[0], r[1], r[2], r[5], r[3], r[4]))
    out["words_lowest"] = [{"word": r[0], "start": round(r[1], 3), "frame": r[5], "flat": round(float(r[3]), 1),
                            "phone": round(float(r[4]), 1)} for r in per_sorted[:15]]
    # music short-term envelope: start, the long pauses, the end
    def env(t0, t1, label):
        print("\nMUSIC level (400 ms K-weighted LUFS, flat) %s:" % label)
        k = (t >= t0) & (t <= t1)
        rows = []
        for i in np.flatnonzero(k):
            ws = [w.text for w in nar.words if w.end > t[i] and w.start < t[i] + 0.4]
            rows.append("%5.1f:%6.1f%s" % (t[i], lm[i], "*" if ws else " "))
        for j in range(0, len(rows), 8):
            print("   " + "  ".join(rows[j:j + 8]))
    env(0.0, 3.0, "the first 3 s (* = speech in the window)")
    for (a, b) in [(w0.end, w1.start) for w0, w1 in zip(nar.words[:-1], nar.words[1:]) if w1.start - w0.end >= 0.69]:
        env(a - 0.6, b + 0.2, "pause %.2f-%.2f (%.2f s, f%d-%d)" % (a, b, b - a, int(a * 24) + 1, int(b * 24) + 1))
    env(48.5, 54.7, "the end")
    # where does the music stop (10 ms RMS of the stem below -60 dBFS for good)
    f10 = int(0.01 * SR)
    m10 = np.sqrt(np.mean(music[:len(music) // f10 * f10].reshape(-1, f10, 2) ** 2, axis=(1, 2)))
    v10 = np.sqrt(np.mean(voice[:len(voice) // f10 * f10].reshape(-1, f10, 2) ** 2, axis=(1, 2)))
    loud = np.flatnonzero(m10 > 10 ** (-60 / 20.0))
    last = loud[-1] * 0.01 if len(loud) else None
    print("\nmusic stem: last 10 ms above -60 dBFS at %.2f s (frame %d); peak of music stem after 51.0 s: %.1f dBFS"
          % (last, int(last * 24) + 1, db(np.abs(music[int(51.0 * SR):]).max())))
    for t0 in np.arange(49.8, 51.3, 0.1):
        i = int(t0 * 100)
        print("   %.1f s  music %6.1f dBFS  voice %6.1f dBFS" % (t0, db(m10[i]), db(v10[i])))
    tomorrow = nar.word("Tomorrow")
    print("'Tomorrow' at %.3f s, the cut at frame 1224 = %.3f s" % (tomorrow.start, 1223 / 24.0))
    out["music_last_audible_s"] = last
    # residual noise floor of the music stem inside the final dry part (AAC coding noise of the voice)
    a, b = int(51.2 * SR), int(52.6 * SR)
    print("music stem RMS in the dry last line (51.2-52.6 s): %.1f dBFS, voice %.1f dBFS"
          % (db(np.sqrt(np.mean(music[a:b] ** 2))), db(np.sqrt(np.mean(voice[a:b] ** 2)))))
    # audio after the last video frame
    print("audio samples beyond 1311 frames: %d (%.2f ms); their peak %.1f dBFS"
          % (len(mix) - int(1311 / 24.0 * SR), (len(mix) - 1311 / 24.0 * SR) / 48.0,
             db(np.abs(mix[int(1311 / 24.0 * SR):]).max()) if len(mix) > int(1311 / 24.0 * SR) else -999))
    # the END_BLACK (1306-1311): what plays
    a = int(1305 / 24.0 * SR)
    print("mix in END_BLACK (f1306-1311): peak %.1f dBFS, RMS %.1f dBFS"
          % (db(np.abs(mix[a:]).max()), db(np.sqrt(np.mean(mix[a:] ** 2)))))
    # last voice energy
    vl = np.flatnonzero(v10 > 10 ** (-50 / 20.0))
    print("voice last 10 ms above -50 dBFS at %.2f s (frame %d)" % (vl[-1] * 0.01, int(vl[-1] * 0.01 * 24) + 1))
    with open(os.path.join(ROOT, "out", "test", "check_lavachicken_review_sync_mix.json"), "w") as f:
        json.dump(out, f, indent=1, default=float)


if __name__ == "__main__":
    main()
