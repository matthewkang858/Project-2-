"""Checker's probe (not part of the pipeline): the music mix of an encoded film measured as a listener on a phone
would get it, independently of tools/narration_sync.py's own report.

    $BPY -m tools.check_music_mix [MIX.mp4 VOICE.mp4 NARRATION.json NARRATION.wav] [--start S] [--tag T]

Defaults: the scratch film's proof (out/preview/tape_hello_180x320_1spp.mp4 sha1 94ee09d1, ..._voice.mp4 sha1 6dc64975) and
out/test/narrate_tape/tape_hello.{json,wav}. Writes out/test/check_music/mix_report[_T].json and prints a summary.

What it does, all from the files:
  - re-runs engine.post.mix_music with the same inputs and catches every float stage (before the trim, after the
    trim = the limiter's input, after the limiter), and compares the DECODED mp4 with the float mix (AAC error);
  - loudness / true peak of both mp4s with ffmpeg's ebur128 (not the project's meter);
  - the voice in the mix found by least squares against the wav (per channel), the music stem = mix - voice;
  - the music's applied gain in the mp4, measured by least-squares projection of the music stem onto the pure track
    in 20 ms windows (unbiased by the voice's coding noise), against the gain the code meant to apply;
  - voice minus music: 400 ms / 3 s windows of speech found from the VOICE'S ENERGY (not the json), K-weighted and
    with a 300 Hz phone high-pass; per third-octave 1-4 kHz band in every 400 ms speech window (not only the
    long-term average) and a band-audibility index (SII-style: (SNR + 15) / 30 clipped, per band and window);
  - the dip against the voice's measured onsets (first 5 ms frame within 35 dB of the phrase peak), and the rise
    against its measured offsets;
  - clicks: first and last samples, the Reel's loop seam (last sample -> first sample), the music's stop, the
    largest 2nd difference near each against the film's own distribution;
  - pumping: the applied gain's movement INSIDE phrases, the limiter's gain on its own;
  - lag of the voice in the mix, sample counts of audio against video.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import post  # noqa: E402

SR = 48000
OUTD = os.path.join(ROOT, "out", "test", "check_music")
TRACK = "assets/music/numbers_instrumental.mp3"


def dec(path, ch=2, sr=SR, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0"]
    if af:
        cmd += ["-af", af]
    cmd += ["-f", "f32le", "-ac", str(ch), "-ar", str(sr), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float64).reshape(-1, ch)


def ebur(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", path, "-map", "0:a:0", "-filter_complex",
                        "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True)
    txt = r.stderr[r.stderr.rfind("Summary:"):]
    i = float(re.search(r"I:\s+(-?[\d.]+) LUFS", txt).group(1))
    lra = float(re.search(r"LRA:\s+(-?[\d.]+) LU", txt).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", txt).group(1))
    return {"integrated_lufs": i, "lra_lu": lra, "true_peak_dbtp": tp}


def ffprobe_streams(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                   "stream=codec_type,duration,duration_ts,time_base,nb_frames,start_time,start_pts",
                                   "-of", "json", path])
    return json.loads(out)["streams"]


def env_db(x, win):
    """RMS level in dB of x (n,) over consecutive windows of `win` samples."""
    m = len(x) // win
    r = np.sqrt(np.mean(x[:m * win].reshape(m, win) ** 2, axis=1))
    return 20 * np.log10(np.maximum(r, 1e-12))


def blocks(x, sr, window, hop, phone=False):
    t, l = post.block_loudness(x, sr, window=window, hop=hop, phone=phone)
    return t, l


def stft_bands(x, sr, centres, nfft=4096, hop=480):
    """Third-octave band power (time frames x bands) of a mono signal: Hann STFT, hop 10 ms."""
    w = np.hanning(nfft)
    n = 1 + (len(x) - nfft) // hop
    idx = np.arange(nfft)[None, :] + hop * np.arange(n)[:, None]
    spec = np.abs(np.fft.rfft(x[idx] * w, axis=1)) ** 2
    f = np.fft.rfftfreq(nfft, 1.0 / sr)
    out = np.zeros((n, len(centres)))
    for j, fc in enumerate(centres):
        k = (f >= fc / 2 ** (1 / 6.0)) & (f < fc * 2 ** (1 / 6.0))
        out[:, j] = spec[:, k].sum(axis=1)
    times = (np.arange(n) * hop + nfft / 2.0) / sr
    return times, out


def main(argv):
    tag = ""
    if "--tag" in argv:
        i = argv.index("--tag")
        tag = "_" + argv[i + 1]
        del argv[i:i + 2]
    start = 0.0
    if "--start" in argv:
        i = argv.index("--start")
        start = float(argv[i + 1])
        del argv[i:i + 2]
    mix_mp4 = argv[0] if len(argv) > 0 else os.path.join(ROOT, "out", "preview", "tape_hello_180x320_1spp.mp4")
    voice_mp4 = argv[1] if len(argv) > 1 else os.path.join(ROOT, "out", "preview", "tape_hello_180x320_1spp_voice.mp4")
    jpath = argv[2] if len(argv) > 2 else os.path.join(ROOT, "out", "test", "narrate_tape", "tape_hello.json")
    wpath = argv[3] if len(argv) > 3 else os.path.join(ROOT, "out", "test", "narrate_tape", "tape_hello.wav")
    nar = json.load(open(jpath, encoding="utf-8"))
    words = [(w["start"], w["end"]) for w in nar["words"]]
    frames, fps = int(nar["frames"]), int(nar["fps"])
    n = frames * SR // fps
    rep = {"mix": os.path.relpath(mix_mp4, ROOT), "voice": os.path.relpath(voice_mp4, ROOT), "frames": frames}

    # ---- the float stages, caught from the code itself
    caught = {}
    real_limit = post.limit_true_peak

    def spy(x, ceiling_db=post.MIX_CEILING_DBTP, sr=SR, reach=0.02):
        caught["pre_limit"] = np.array(x, copy=True)
        y, info = real_limit(x, ceiling_db, sr, reach)
        caught["post_limit"] = np.array(y, copy=True)
        return y, info

    post.limit_true_peak = spy
    spec = post.music_spec({"file": TRACK, "start": start})
    fmix, info = post.mix_music(wpath, words, spec, frames, fps)
    post.limit_true_peak = real_limit
    trim = 10 ** (info["programme_trim_db"] / 20.0)
    pre_trim = caught["pre_limit"] / trim
    lim_gain = np.where(np.abs(caught["pre_limit"]).max(axis=1) > 1e-9,
                        np.abs(caught["post_limit"]).max(axis=1) / np.maximum(np.abs(caught["pre_limit"]).max(axis=1), 1e-12), 1.0)
    rep["float_stages"] = {
        "sum_before_trim_max_abs": round(float(np.abs(pre_trim).max()), 4),
        "after_trim_before_limiter_max_abs": round(float(np.abs(caught["pre_limit"]).max()), 4),
        "after_trim_before_limiter_true_peak_dbtp": round(post.true_peak_db(caught["pre_limit"]), 2),
        "after_limiter_max_abs": round(float(np.abs(caught["post_limit"]).max()), 4),
        "after_limiter_true_peak_dbtp": round(post.true_peak_db(caught["post_limit"]), 2),
        "float32_wav_max_abs": round(float(np.abs(fmix.astype("<f4")).max()), 4),
        "samples_over_0dbfs_any_stage": int((np.abs(pre_trim) > 1).sum() + (np.abs(caught["pre_limit"]) > 1).sum()
                                            + (np.abs(caught["post_limit"]) > 1).sum()),
        "limiter_gain_min_db": round(float(20 * np.log10(lim_gain.min())), 3),
        "limiter_samples_reduced_pct": round(100 * float(np.mean(lim_gain < 0.9988)), 3),
        "mix_info": info,
    }

    # ---- the mp4s
    st = ffprobe_streams(mix_mp4)
    mix = dec(mix_mp4)
    voice_copy = dec(voice_mp4)
    rep["container"] = {"streams": st, "decoded_samples_mix": len(mix), "decoded_samples_voice": len(voice_copy),
                        "frames_x_2000": n, "mix_minus_video_samples": len(mix) - n,
                        "voice_minus_video_samples": len(voice_copy) - n}
    rep["video_md5_equal"] = post.video_md5(mix_mp4) == post.video_md5(voice_mp4)
    rep["loudness_ffmpeg"] = {"mix": ebur(mix_mp4), "voice_copy": ebur(voice_mp4)}
    rep["decoded_max_abs"] = {"mix": round(float(np.abs(mix).max()), 4), "voice_copy": round(float(np.abs(voice_copy).max()), 4)}
    m = min(len(mix), len(fmix))
    err = mix[:m] - fmix[:m]
    rep["aac_vs_float_mix"] = {"snr_db": round(float(10 * np.log10(np.sum(fmix[:m] ** 2) / np.sum(err ** 2))), 2),
                               "max_abs_error": round(float(np.abs(err).max()), 4)}

    # ---- stems from the decoded mix
    v = post.decode_audio(wpath, ["aresample=%d" % SR], channels=1)[:n, 0]
    v = np.pad(v, (0, n - len(v)))
    mx = mix[:n]
    gl, gr = float(np.dot(mx[:, 0], v) / np.dot(v, v)), float(np.dot(mx[:, 1], v) / np.dot(v, v))
    voice = np.stack([gl * v, gr * v], axis=1)
    music = mx - voice
    # lag of the voice in the mix (whole film, sample resolution, +-50 ms)
    mono = mx.mean(axis=1)
    L = 1 << int(np.ceil(np.log2(2 * n)))
    xc = np.fft.irfft(np.fft.rfft(mono, L) * np.conj(np.fft.rfft(v, L)), L)
    lags = np.concatenate([np.arange(0, 2400), np.arange(L - 2400, L)])
    k = lags[np.argmax(xc[lags])]
    best = int(k if k < L // 2 else k - L)
    rep["voice_in_mix"] = {"gain_left_db": round(20 * np.log10(gl), 3), "gain_right_db": round(20 * np.log10(gr), 3),
                           "lag_samples": best,
                           "voice_in_side_db": round(20 * np.log10(abs(float(np.dot((mx[:, 0] - mx[:, 1]) / 2, v) / np.dot(v, v))) + 1e-12)
                                                     - 20 * np.log10((gl + gr) / 2), 1),
                           "voice_copy_gain_db": round(20 * np.log10(float(np.dot(voice_copy[:n, 0], v) / np.dot(v, v))), 3)}

    # ---- the applied music gain, measured: LS projection of the stem on the pure track, 20 ms windows
    s0 = int(round(start * SR))
    pure = post.decode_audio(os.path.join(ROOT, TRACK), ["aresample=%d" % SR,
                                                         "atrim=start_sample=%d:end_sample=%d" % (s0, s0 + n)])
    pure = np.pad(pure, ((0, n - len(pure)), (0, 0)))
    W = 960
    nw = n // W
    a = music[:nw * W].reshape(nw, W, 2)
    b = pure[:nw * W].reshape(nw, W, 2)
    num = (a * b).sum(axis=(1, 2))
    den = (b * b).sum(axis=(1, 2))
    ok = den > np.median(den) * 1e-3
    g_meas = np.where(ok, 20 * np.log10(np.maximum(np.abs(num / np.maximum(den, 1e-30)), 1e-9)), np.nan)
    # what the code meant: bed gain - duck * d, fade env, trim, limiter (from the float stages)
    stop = info["stops_at"]
    ph = post.music_phrases([(x, y) for x, y in words if x < stop], spec["min_pause"], stop)
    d = post.duck_curve(ph, n, SR, spec["lookahead"], spec["hold"], spec["release"])
    t = np.arange(n) / float(SR)
    fo = min(spec["fade_out"], stop - spec["fade_in"])
    envl = post._rc(t / spec["fade_in"]) * (1.0 - post._rc((t - (stop - fo)) / fo))
    g_code = 20 * np.log10(np.maximum(10 ** ((info["music_gain_db"] - spec["duck"] * d) / 20.0) * envl * trim * lim_gain, 1e-12))
    g_code_w = g_code[:nw * W].reshape(nw, W).mean(axis=1)
    tw = (np.arange(nw) + 0.5) * W / SR
    live = ok & (envl[:nw * W].reshape(nw, W).min(axis=1) > 0.99)
    diff = g_meas[live] - g_code_w[live]
    rep["applied_music_gain"] = {"meas_minus_code_db_median": round(float(np.nanmedian(diff)), 3),
                                 "meas_minus_code_db_p95_abs": round(float(np.nanpercentile(np.abs(diff), 95)), 3),
                                 "code_curve_largest_step_db_per_sample": round(float(np.abs(np.diff(g_code[(envl > 0.99)])).max()), 5),
                                 "duck_curve_largest_step_db_per_sample": round(float(np.abs(np.diff(d)).max() * spec["duck"]), 5)}
    # pumping inside phrases: the measured gain's spread inside each phrase (50 ms from each end), and the code's
    inside = []
    for (pa, pb) in ph:
        pa, pb = max(pa, 0.0) + 0.05, min(pb, stop) - 0.05
        k = live & (tw >= pa) & (tw <= pb)
        if k.sum() > 5:
            inside.append({"phrase": [round(max(pa - 0.05, 0), 3), round(min(pb + 0.05, stop), 3)],
                           "meas_p5_p95_db": round(float(np.nanpercentile(g_meas[k], 95) - np.nanpercentile(g_meas[k], 5)), 2),
                           "code_max_min_db": round(float(g_code_w[k].max() - g_code_w[k].min()), 3)})
    rep["inside_phrases"] = inside
    # rises in pauses (the code's curve): depth and length of each
    rises = []
    for (a0, b0), (a1, b1) in zip(ph[:-1], ph[1:]):
        i0, i1 = int(b0 * SR), int(a1 * SR)
        seg = d[i0:i1]
        rises.append({"pause_s": round(a1 - b0, 3), "rise_db": round(float(spec["duck"] * (1 - seg.min())), 2),
                      "time_above_half_rise_s": round(float(np.sum(seg < 1 - 0.5 * (1 - seg.min())) / SR), 3)})
    rep["pauses"] = rises

    # ---- the dip against the voice's measured onsets / offsets
    e = env_db(v, 240)                                     # 5 ms frames
    te = (np.arange(len(e)) + 0.5) * 240 / SR
    onsets = []
    for (pa, pb) in ph:
        if pa < 0:
            continue
        k = (te >= pa - 0.5) & (te <= pa + 0.4)
        peak = e[(te >= pa) & (te <= pa + 0.4)].max()
        thr = max(peak - 35.0, -60.0)
        idx = np.flatnonzero(k & (e >= thr))
        on = te[idx[0]] - 0.0025 if len(idx) else pa
        k2 = (te >= pb - 0.4) & (te <= pb + 0.6)
        thr2 = max(e[(te >= pb - 0.4) & (te <= pb)].max() - 35.0, -60.0)
        idx2 = np.flatnonzero(k2 & (e >= thr2))
        off = te[idx2[-1]] + 0.0025 if len(idx2) else pb
        i_on, i_off = int(on * SR), min(int(off * SR), n - 1)
        full = np.flatnonzero(d[:i_on + 1] >= 0.99)
        onsets.append({"json_start": round(pa, 4), "measured_onset": round(on, 4), "onset_minus_json_ms": round(1000 * (on - pa), 1),
                       "dip_done_at_onset": round(float(d[i_on]), 3),
                       "dip_done_20ms_before_onset": round(float(d[max(i_on - 960, 0)]), 3),
                       "json_end": round(pb, 4) if pb < 1e5 else None, "measured_offset": round(off, 4) if pb < 1e5 else None,
                       "offset_minus_json_end_ms": round(1000 * (off - pb), 1) if pb < 1e5 else None,
                       "dip_at_offset": round(float(d[i_off]), 3) if pb < 1e5 else None})
    rep["phrase_edges"] = onsets
    rep["phrase_edges_summary"] = {
        "phrases": len(onsets),
        "min_dip_at_onset": min(o["dip_done_at_onset"] for o in onsets) if onsets else None,
        "onset_minus_json_ms_range": [min(o["onset_minus_json_ms"] for o in onsets), max(o["onset_minus_json_ms"] for o in onsets)] if onsets else None,
        "min_dip_at_offset": min(o["dip_at_offset"] for o in onsets if o["dip_at_offset"] is not None) if onsets else None,
        "offset_minus_json_end_ms_range": [min(o["offset_minus_json_end_ms"] for o in onsets if o["offset_minus_json_end_ms"] is not None),
                                           max(o["offset_minus_json_end_ms"] for o in onsets if o["offset_minus_json_end_ms"] is not None)] if onsets else None}

    # ---- voice minus music, windows of speech found from the voice's energy
    out = {}
    for phone in (False, True):
        kv, km = post.k_weighted(voice, SR, phone=phone), post.k_weighted(music, SR, phone=phone)
        for win, label in ((0.4, "400ms"), (3.0, "3s")):
            tt, lv = post.block_loudness(None, SR, window=win, hop=0.1, weighted=kv)
            _t, lm = post.block_loudness(None, SR, window=win, hop=0.1, weighted=km)
            speech = lv > -16.0 - (10.0 if win < 1 else 6.0)        # voice within 10 LU (400 ms) / 6 LU (3 s) of -16
            dd = (lv - lm)[speech]
            out[label + ("_phone" if phone else "")] = {
                "windows": int(speech.sum()), "median": round(float(np.median(dd)), 2),
                "p10": round(float(np.percentile(dd, 10)), 2), "p1": round(float(np.percentile(dd, 1)), 2),
                "min": round(float(dd.min()), 2), "share_under_10": round(float(np.mean(dd < 10)), 4),
                "share_under_6": round(float(np.mean(dd < 6)), 4)}
            if win < 1 and not phone:
                rep["music_momentary_lufs"] = {"under_speech_median": round(float(np.median(lm[speech])), 2),
                                               "in_non_speech_median": round(float(np.median(lm[(lv < -40) & (tt > 0.5) & (tt < stop - 2)])), 2)
                                               if np.any((lv < -40) & (tt > 0.5) & (tt < stop - 2)) else None,
                                               "max": round(float(lm.max()), 2)}
    rep["voice_minus_music_energy_windows"] = out

    # ---- per band, per 400 ms window of speech
    centres = [1000, 1250, 1600, 2000, 2500, 3150, 4000]
    tb, bv = stft_bands(voice.mean(axis=1), SR, centres)
    _tb, bm = stft_bands(music.mean(axis=1), SR, centres)
    tt, lv = post.block_loudness(voice, SR, window=0.4, hop=0.1)
    speech_w = tt[lv > -26.0]
    rows = []
    for t0 in speech_w:
        k = (tb >= t0) & (tb < t0 + 0.4)
        if k.sum() < 10:
            continue
        rows.append(10 * np.log10(bv[k].sum(axis=0) / np.maximum(bm[k].sum(axis=0), 1e-30)))
    rows = np.array(rows)
    sii = np.clip((rows + 15.0) / 30.0, 0, 1)
    rep["bands_1_4khz_per_400ms_speech_window"] = {
        "windows": len(rows),
        "per_band": {str(fc): {"median": round(float(np.median(rows[:, j])), 1), "p10": round(float(np.percentile(rows[:, j], 10)), 1),
                               "min": round(float(rows[:, j].min()), 1)} for j, fc in enumerate(centres)},
        "share_cells_under_6db": round(float(np.mean(rows < 6)), 4),
        "share_cells_under_0db": round(float(np.mean(rows < 0)), 4),
        "band_audibility_index_mean": round(float(sii.mean()), 4),
        "band_audibility_index_p10_window": round(float(np.percentile(sii.mean(axis=1), 10)), 4)}

    # ---- clicks: first / last samples, loop seam, music stop
    d2 = np.abs(np.diff(mx, 2, axis=0)).max(axis=1)
    base = float(np.percentile(d2, 99.9))
    seam = np.concatenate([mx[-480:], mx[:480]])
    seam_d2 = float(np.abs(np.diff(seam, 2, axis=0)).max())
    i_stop = int(stop * SR)
    music_only_tail = music[int((stop - 0.05) * SR):]
    rep["edges"] = {"first_samples": mx[:3].round(6).tolist(), "last_samples": mx[-3:].round(6).tolist(),
                    "loop_jump_last_to_first": round(float(np.abs(mx[-1] - mx[0]).max()), 6),
                    "loop_seam_max_2nd_diff": round(seam_d2, 6), "film_p99_9_2nd_diff": round(base, 6),
                    "first_10ms_max_2nd_diff": round(float(d2[:480].max()), 6),
                    "last_10ms_max_2nd_diff": round(float(d2[-480:].max()), 6),
                    "music_level_last_50ms_dbfs": round(float(20 * np.log10(np.abs(music_only_tail).max() + 1e-12)), 1),
                    "music_level_first_30ms_dbfs": round(float(20 * np.log10(np.abs(music[:1440]).max() + 1e-12)), 1),
                    "music_level_30_60ms_dbfs": round(float(20 * np.log10(np.abs(music[1440:2880]).max() + 1e-12)), 1),
                    "voice_first_sound_s": round(float(te[np.flatnonzero(e > -60)[0]]), 4),
                    "music_first_sound_s_float": round(float(np.flatnonzero(np.abs(caught["pre_limit"] - trim * np.stack([v, v], 1)).max(axis=1) > 1e-4)[0] / SR), 4)}
    # tail: the last 3 s, music level per 100 ms (stem) and voice
    tail = {}
    for s in np.arange(max(0.0, stop - 3.0), n / SR - 0.05, 0.25):
        i0 = int(s * SR)
        tail["%.2f" % s] = {"music_dbfs": round(float(20 * np.log10(np.sqrt(np.mean(music[i0:i0 + 12000] ** 2)) + 1e-12)), 1),
                            "voice_dbfs": round(float(20 * np.log10(np.sqrt(np.mean(voice[i0:i0 + 12000] ** 2)) + 1e-12)), 1)}
    rep["last_seconds"] = tail
    np.savez_compressed(os.path.join(OUTD, "mix_curves%s.npz" % tag), tw=tw, g_meas=g_meas, g_code=g_code_w,
                        d=d[::480], env_voice=e, te=te)
    os.makedirs(OUTD, exist_ok=True)
    dst = os.path.join(OUTD, "mix_report%s.json" % tag)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1, default=float)
    short = {k: rep[k] for k in ("float_stages", "container", "video_md5_equal", "loudness_ffmpeg", "decoded_max_abs",
                                 "aac_vs_float_mix", "voice_in_mix", "applied_music_gain", "phrase_edges_summary",
                                 "music_momentary_lufs", "voice_minus_music_energy_windows",
                                 "bands_1_4khz_per_400ms_speech_window", "edges")}
    short["float_stages"] = {k: v for k, v in short["float_stages"].items() if k != "mix_info"}
    short["container"] = {k: v for k, v in short["container"].items() if k != "streams"}
    print(json.dumps(short, indent=1, default=float))
    print("pauses:", json.dumps(rep["pauses"]))
    print("inside phrases (meas p5-p95 dB):", [p["meas_p5_p95_db"] for p in inside], "code:", [p["code_max_min_db"] for p in inside])
    print("streams:", json.dumps(rep["container"]["streams"]))
    print("->", os.path.relpath(dst, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
