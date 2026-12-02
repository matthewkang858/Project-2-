"""Checker's probe (not part of the pipeline): the music the author recommends for The Hello, mixed in float by
engine.post.mix_music from narration/hello.{json,wav} as they are now (no frames, no mp4), and measured:

    $BPY -m tools.check_music_hello        -> out/test/check_music/hello_report.json

  - the film's final black from films/hello.py (END_BLACK frames from nar.frames - END_BLACK + 1), passed as fades;
  - for "start" 10.29 (default end) and 10.29 with "end" 48.542 / "fade_out" 0.05, and for 0.06:
      voice minus music over every 400 ms window of speech (energy-found), the worst windows with their times,
      what the music does in each pause between sentences (its rise), the loop turnarounds of the track
      (track 19.93 s + k * 20.457 s) in film time and whether they fall in a pause or under speech, and the
      voice minus music in the 400 ms window centred on each; the edges (t = 0, the music's stop, the loop seam).
  - the track itself: its loop period by autocorrelation of the K-weighted envelope (claimed 20.457 s) and its first
    sound (claimed 0.092 s).
"""
import json
import os
import re
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import post  # noqa: E402

SR = 48000
TRACK = "assets/music/numbers_instrumental.mp3"
OUTD = os.path.join(ROOT, "out", "test", "check_music")


def end_black_frames():
    src = open(os.path.join(ROOT, "films", "hello.py"), encoding="utf-8").read()
    m = re.search(r"^END_BLACK\s*=\s*(\d+)", src, re.M)
    if m:
        return int(m.group(1))
    for name in ("hello_common.py",):
        s2 = open(os.path.join(ROOT, "films", name), encoding="utf-8").read()
        m = re.search(r"^END_BLACK\s*=\s*(\d+)", s2, re.M)
        if m:
            return int(m.group(1))
    return None


def measure(nar, wav, keys, fades, label):
    words = [(w["start"], w["end"]) for w in nar["words"]]
    frames, fps = int(nar["frames"]), int(nar["fps"])
    n = frames * SR // fps
    spec = post.music_spec(dict({"file": TRACK}, **keys))
    stop = spec["end"]
    if isinstance(stop, str):
        raise SystemExit("sentence ends are not handled by this probe")
    mix, info = post.mix_music(wav, words, spec, frames, fps, stop=stop, fades=fades)
    v = post.decode_audio(wav, ["aresample=%d" % SR], channels=1)[:n, 0]
    v = np.pad(v, (0, n - len(v)))
    g = float(np.dot(mix.mean(axis=1), v) / np.dot(v, v))
    voice = np.stack([g * v, g * v], axis=1)
    music = mix - voice
    t, lv = post.block_loudness(voice, SR, window=0.4, hop=0.1)
    _t, lm = post.block_loudness(music, SR, window=0.4, hop=0.1)
    _t, lvp = post.block_loudness(voice, SR, window=0.4, hop=0.1, phone=True)
    _t, lmp = post.block_loudness(music, SR, window=0.4, hop=0.1, phone=True)
    speech = lv > -26.0
    dd, ddp = lv - lm, lvp - lmp
    worst = np.argsort(dd[speech])[:5]
    ts = t[speech]
    rep = {"label": label, "keys": keys, "info": {k: info[k] for k in ("stops_at", "stop_reason", "music_gain_db",
                                                                      "programme_trim_db", "true_peak_dbtp", "phrases")},
           "limiter": info["limiter"], "lufs": round(post.integrated_lufs(mix), 2),
           "speech_windows": int(speech.sum()),
           "voice_minus_music_400ms": {"median": round(float(np.median(dd[speech])), 2),
                                       "p10": round(float(np.percentile(dd[speech], 10)), 2),
                                       "min": round(float(dd[speech].min()), 2)},
           "phone_voice_minus_music_400ms": {"median": round(float(np.median(ddp[speech])), 2),
                                             "p10": round(float(np.percentile(ddp[speech], 10)), 2)},
           "worst_windows": [[round(float(ts[i]), 2), round(float(dd[speech][i]), 2)] for i in worst]}
    # sentences and pauses
    sents = nar["sentences"]
    pauses = []
    for a, b in zip(sents[:-1], sents[1:]):
        k = (t >= a["end"]) & (t + 0.4 <= b["start"] + 0.2)
        pauses.append({"after": a.get("id"), "pause_s": round(b["start"] - a["end"], 3),
                       "music_max_lufs": round(float(lm[k].max()), 1) if k.any() else None})
    rep["music_under_speech_median_lufs"] = round(float(np.median(lm[speech])), 2)
    rep["pauses"] = pauses
    # turnarounds of the loop
    tas = []
    for kk in range(0, 10):
        ft = 19.93 + kk * 20.457 - spec["start"]
        if ft < 0 or ft > frames / fps:
            continue
        inside = next((s.get("id") for s in sents if s["start"] - 0.05 <= ft <= s["end"] + 0.05), None)
        i = int(np.argmin(np.abs(t + 0.2 - ft)))
        tas.append({"film_s": round(ft, 3), "under_sentence": inside, "voice_minus_music_400ms_here": round(float(dd[i]), 2),
                    "music_lufs_here": round(float(lm[i]), 1), "phone_voice_minus_music_here": round(float(ddp[i]), 2)})
    rep["turnarounds"] = tas
    # edges
    i_stop = int(round(info["stops_at"] * SR))
    d2 = np.abs(np.diff(music, 2, axis=0)).max(axis=1)
    rep["edges"] = {"music_first_30ms_max": round(float(np.abs(music[:1440]).max()), 5),
                    "music_30_60ms_max": round(float(np.abs(music[1440:2880]).max()), 5),
                    "music_2nd_diff_first_60ms_max": round(float(d2[:2880].max()), 6),
                    "music_2nd_diff_p99_9": round(float(np.percentile(d2, 99.9)), 6),
                    "music_after_stop_max": round(float(np.abs(music[i_stop:]).max()), 6) if i_stop < n else None,
                    "music_2nd_diff_around_stop": round(float(d2[max(i_stop - 4800, 0):i_stop + 480].max()), 6),
                    "loop_seam_jump": round(float(np.abs(mix[-1] - mix[0]).max()), 6),
                    "mix_last_100ms_max": round(float(np.abs(mix[-4800:]).max()), 6)}
    return rep


def track_study():
    x = post.decode_audio(os.path.join(ROOT, TRACK), ["aresample=%d" % SR])
    first = int(np.flatnonzero(np.abs(x).max(axis=1) > 10 ** (-60 / 20.0))[0])
    e = post.k_weighted(x)
    hop = 480
    m = len(e) // hop
    env = np.sqrt(np.mean((e[:m * hop] ** 2).sum(axis=1).reshape(m, hop), axis=1))
    env = env[: int(170 * SR / hop)]
    env = (env - env.mean()) / env.std()
    best = None
    for lag_s in np.arange(18.0, 23.0, 0.001):
        L = int(round(lag_s * SR / hop))
        c = float(np.mean(env[:-L] * env[L:]))
        if best is None or c > best[1]:
            best = (lag_s, c)
    # refine at sample level with the waveform: correlate 0-20 s with lag around best
    seg = x[int(1.0 * SR):int(19.0 * SR), 0]
    res = []
    for k in range(1, 6):
        c0 = int(round((1.0 + k * best[0]) * SR))
        win = x[c0 - 2400:c0 + len(seg) + 2400, 0]
        cc = np.correlate(win, seg, mode="valid")
        j = int(np.argmax(cc))
        res.append(round((c0 - 2400 + j) / SR - 1.0, 4))
    return {"first_sound_s": round(first / SR, 4), "loop_period_envelope_s": round(best[0], 3),
            "envelope_corr": round(best[1], 3), "loop_k_start_by_waveform_s": res,
            "periods_by_waveform_s": [round(b - a, 4) for a, b in zip([0.0] + res[:-1], res)]}


def main():
    nar = json.load(open(os.path.join(ROOT, "narration", "hello.json"), encoding="utf-8"))
    wav = os.path.join(ROOT, "narration", "hello.wav")
    eb = end_black_frames()
    frames, fps = int(nar["frames"]), int(nar["fps"])
    fades = [[(frames - eb) / float(fps), frames / float(fps), 0.0, 0.0]] if eb else None
    out = {"narration": {"duration": nar["duration"], "frames": frames, "spec_hash": nar["spec_hash"], "end_black_frames": eb,
                         "fades_used": fades}}
    out["runs"] = [measure(nar, wav, {"start": 10.29}, fades, "start 10.29 (recommended)"),
                   measure(nar, wav, {"start": 10.29, "end": 48.542, "fade_out": 0.05}, fades, "start 10.29, cut at 48.542"),
                   measure(nar, wav, {"start": 0.06}, fades, "start 0.06 (the default for the other films)")]
    out["track"] = track_study()
    os.makedirs(OUTD, exist_ok=True)
    with open(os.path.join(OUTD, "hello_report.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
