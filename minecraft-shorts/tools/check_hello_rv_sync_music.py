"""Reviewer's probe (read-only): the music of The Hello as delivered, measured on the stems recovered from the mix.

    $BPY -m tools.check_hello_rv_sync_music [mix.mp4]

Writes out/test/check_hello_rv_sync_music.json and prints:
  - the music's momentary loudness (400 ms, K-weighted) every 0.25 s with what is spoken / the pause there
  - every pause: the music's level at its top against under speech, and how fast it moves (dB per 100 ms)
  - the drain after "stayed down" in 50 ms steps, and the first and last samples (clicks)
  - the worst voice-minus-music windows of speech, with the words there
  - the track itself (raw, not ducked) at the film's times: where its loud events fall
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
FPS = 24


def main(argv):
    mp4 = argv[0] if argv else os.path.join(ROOT, "out/preview/music/hello_360x640_8spp_music.mp4")
    voice_mp4 = os.path.join(ROOT, "out/preview/hello_360x640_8spp.mp4")
    nar = json.load(open(os.path.join(ROOT, "narration/hello.json")))
    words = nar["words"]
    mix = post.decode_audio(mp4)
    vmp4 = post.decode_audio(voice_mp4)
    v = post.decode_audio(os.path.join(ROOT, "narration/hello.wav"), ["aresample=48000"], channels=1)[:, 0]
    n = len(mix)
    v = np.pad(v[:n], (0, max(0, n - len(v))))
    vv = float(np.dot(v, v))
    gl, gr = float(np.dot(mix[:, 0], v)) / vv, float(np.dot(mix[:, 1], v)) / vv
    voice = np.stack([v * gl, v * gr], axis=1)
    music = mix - voice
    out = {"mp4": mp4, "samples": n, "seconds": n / float(SR), "video_frames_s": 1220 / 24.0}

    t, lm = post.block_loudness(music, SR, window=0.4, hop=0.05)
    _t, lv = post.block_loudness(voice, SR, window=0.4, hop=0.05)
    _t, lmix = post.block_loudness(mix, SR, window=0.4, hop=0.05)
    centre = t + 0.2

    def what_at(s):
        for w in words:
            if w["start"] - 0.02 <= s <= w["end"] + 0.02:
                return w["text"]
        prev = [w for w in words if w["end"] < s]
        nxt = [w for w in words if w["start"] > s]
        return "(pause after %s, %.2f s to %s)" % (prev[-1]["text"] if prev else "-", (nxt[0]["start"] - prev[-1]["end"])
                                                   if prev and nxt else -1, nxt[0]["text"] if nxt else "-")

    rows = []
    print("time   frame  music LUFS  voice LUFS  mix LUFS  | at the centre of the window")
    for i in range(0, len(t), 5):
        s = centre[i]
        rows.append({"t": round(float(s), 2), "music": round(float(lm[i]), 1), "voice": round(float(lv[i]), 1)})
        print("%5.2f  %5d  %7.1f    %7.1f    %7.1f   | %s" % (s, int(s * FPS) + 1, lm[i], lv[i], lmix[i], what_at(s)))
    out["timeline"] = rows

    # pauses (>= 0.45 s between words)
    pauses = []
    for a, b in zip(words[:-1], words[1:]):
        gap = b["start"] - a["end"]
        if gap >= 0.45:
            k = (centre >= a["end"]) & (centre <= b["start"])
            seg = lm[k]
            under = lm[(centre >= a["end"] - 1.5) & (centre <= a["end"] - 0.1)]
            if not len(seg):
                continue
            slope = np.diff(seg) * 2.0      # dB per 100 ms (hop 50 ms)
            pauses.append({"after": a["text"], "before": b["text"], "gap_s": round(gap, 2),
                           "from_frame": int(a["end"] * FPS) + 1, "to_frame": int(b["start"] * FPS) + 1,
                           "music_top": round(float(seg.max()), 1),
                           "music_under_speech_before": round(float(np.median(under)), 1) if len(under) else None,
                           "rise_db": round(float(seg.max() - np.median(under)), 1) if len(under) else None,
                           "max_slope_db_per_100ms": round(float(np.abs(slope).max()), 2) if len(slope) else 0.0})
    print("\npauses of 0.45 s or more:")
    for p in pauses:
        print("  %-12s -> %-10s %.2f s  frames %4d-%4d  music top %.1f, under speech before %.1f, rise %+.1f dB, "
              "steepest %.2f dB/100ms" % (p["after"], p["before"], p["gap_s"], p["from_frame"], p["to_frame"],
                                          p["music_top"], p["music_under_speech_before"] or 0, p["rise_db"] or 0,
                                          p["max_slope_db_per_100ms"]))
    out["pauses"] = pauses

    # the drain after "stayed down", in 50 ms blocks of 100 ms RMS
    print("\ndrain (music RMS dBFS in 100 ms windows; voice RMS):")
    drain = []
    for s in np.arange(43.4, 46.0, 0.1):
        a, b = int(s * SR), int((s + 0.1) * SR)
        m_db = 20 * np.log10(np.sqrt(np.mean(music[a:b] ** 2)) + 1e-12)
        v_db = 20 * np.log10(np.sqrt(np.mean(voice[a:b] ** 2)) + 1e-12)
        x_db = 20 * np.log10(np.sqrt(np.mean(mix[a:b] ** 2)) + 1e-12)
        drain.append((round(float(s), 2), round(float(m_db), 1), round(float(v_db), 1), round(float(x_db), 1)))
        print("  %.2f s (frame %4d): music %6.1f  voice %6.1f  mix %6.1f  | %s" % (s, int(s * FPS) + 1, m_db, v_db, x_db,
                                                                              what_at(s + 0.05)))
    out["drain"] = drain

    # clicks: first and last samples, largest sample-to-sample step of the mix in the first / last 50 ms vs the rest
    d = np.abs(np.diff(mix, axis=0)).max(axis=1)
    out["first_samples"] = mix[:6].tolist()
    out["last_samples"] = mix[-6:].tolist()
    out["mix_peak_first_50ms"] = float(np.abs(mix[:2400]).max())
    out["mix_peak_last_250ms"] = float(np.abs(mix[-12000:]).max())
    out["music_rms_db_last_6_frames"] = float(20 * np.log10(np.sqrt(np.mean(music[-12000:] ** 2)) + 1e-12))
    out["music_rms_db_first_100ms"] = float(20 * np.log10(np.sqrt(np.mean(music[:4800] ** 2)) + 1e-12))
    out["music_rms_db_100_400ms"] = float(20 * np.log10(np.sqrt(np.mean(music[4800:19200] ** 2)) + 1e-12))
    out["step_max_first_50ms"] = float(d[:2400].max())
    out["step_p999_overall"] = float(np.percentile(d, 99.9))
    out["loop_jump_last_to_first"] = float(np.abs(mix[-1] - mix[0]).max())
    # music audible after the drain? RMS in 45.4-50.83
    tail = music[int(45.4 * SR):]
    out["music_rms_db_after_45_4"] = float(20 * np.log10(np.sqrt(np.mean(tail ** 2)) + 1e-12))
    out["music_peak_after_45_4"] = float(np.abs(tail).max())
    # the voice-only copy against the mix in the tail: identical?
    out["mix_minus_voicecopy_rms_db_after_45_4"] = float(20 * np.log10(np.sqrt(np.mean(
        (mix[int(45.4 * SR):] - vmp4[int(45.4 * SR):len(mix)]) ** 2)) + 1e-12))
    print("\nclicks / ends:", json.dumps({k: out[k] for k in out if k.startswith(("mix_", "music_rms", "step_", "loop_",
                                                                                   "music_peak"))}, indent=1))
    print("first samples", np.round(mix[:4, 0], 5), "last samples", np.round(mix[-4:, 0], 5))

    # worst voice-minus-music 400 ms windows inside speech (words < 250 ms apart)
    spoken = []
    for w in words:
        if spoken and w["start"] - spoken[-1][1] < 0.25:
            spoken[-1][1] = max(spoken[-1][1], w["end"])
        else:
            spoken.append([w["start"], w["end"]])
    inside = np.array([any(a <= t0 and t0 + 0.4 <= b for a, b in spoken) for t0 in t])
    diff = lv - lm
    idx = np.flatnonzero(inside)
    worst = idx[np.argsort(diff[idx])[:12]]
    print("\nworst voice-minus-music windows in speech (400 ms):")
    wl = []
    for i in sorted(worst, key=lambda i: diff[i]):
        ws = [w["text"] for w in words if w["end"] > t[i] and w["start"] < t[i] + 0.4]
        wl.append({"t": round(float(t[i]), 2), "lu": round(float(diff[i]), 1), "words": ws})
        print("  %.2f-%.2f s  voice - music %.1f LU  music %.1f  voice %.1f  %s" % (t[i], t[i] + 0.4, diff[i], lm[i], lv[i],
                                                                               " ".join(ws)))
    out["worst_windows"] = wl

    # the raw track at the film's times (start 10.29), 400 ms loudness every 0.25 s
    tr = post.decode_audio(os.path.join(ROOT, "assets/music/numbers_instrumental.mp3"))
    s0 = int(10.29 * SR)
    raw = tr[s0:s0 + n]
    tt, lr = post.block_loudness(raw, SR, window=0.4, hop=0.05)
    med = float(np.median(lr))
    loud = [(round(float(tt[i] + 0.2), 2), round(float(lr[i] - med), 1)) for i in range(0, len(tt))
            if lr[i] - med > 2.5 and (i == 0 or lr[i] >= lr[i - 1]) and (i + 1 == len(lr) or lr[i] >= lr[i + 1])]
    print("\nthe raw track at film times: median %.1f LUFS; local peaks over +2.5 LU:" % med)
    for s, x in loud:
        print("  %.2f s (frame %d)  %+.1f LU  | %s" % (s, int(s * FPS) + 1, x, what_at(s)))
    out["raw_track_peaks"] = loud
    # the raw track per pause
    print("\nraw track level at each pause's top (vs its median):")
    for p in pauses:
        a, b = (p["from_frame"] - 1) / 24.0, (p["to_frame"] - 1) / 24.0
        k = (tt + 0.2 >= a) & (tt + 0.2 <= b)
        if k.any():
            p["raw_track_vs_median"] = round(float(lr[k].max() - med), 1)
            print("  %-10s %4d-%4d raw %+.1f LU" % (p["after"], p["from_frame"], p["to_frame"], p["raw_track_vs_median"]))
    os.makedirs(os.path.join(ROOT, "out/test"), exist_ok=True)
    with open(os.path.join(ROOT, "out/test/check_hello_rv_sync_music.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("-> out/test/check_hello_rv_sync_music.json")


if __name__ == "__main__":
    main(sys.argv[1:])
