"""Independent check of the narrator's tape speed: the SOUND (run with $TTS).

Compares the scratch Hello (out/test/narrate_tape/tape_hello.wav + .json, the narrator's own output for The Hello
in am_adam x1.35) with the sample the client approved (scratchpad voicetest/am_adam_x135p.wav, made from
voicetest/am_adam.wav by ffmpeg asetrate=32400,aresample=48000). The first five sentences of The Hello are the
approved sample's text. Nothing of tools/narrate.py is used for the measurements (own F0, own energy, own
spectrum, ffmpeg ebur128), only to re-speak sentences through the new path in part E.

    $TTS tools/check_narrate_tape_sound.py  -> out/test/check_narrate_tape_sound.json
"""
import json
import os
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
VT = "/tmp/claude-0/-home-user-Project-2-/be90bb9d-3fc7-572c-941a-ff79c8b6ef48/scratchpad/voicetest"
APPROVED, SOURCE = os.path.join(VT, "am_adam_x135p.wav"), os.path.join(VT, "am_adam.wav")
HELLO_WAV = os.path.join(ROOT, "out/test/narrate_tape/tape_hello.wav")
HELLO_JSON = os.path.join(ROOT, "out/test/narrate_tape/tape_hello.json")
OUT = os.path.join(ROOT, "out/test/check_narrate_tape_sound.json")


def read(path, sr=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-ac", "1"] + (["-ar", str(sr)] if sr else []) + ["-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype="<f4").astype(np.float64)
    if sr is None:
        sr = int(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate", "-of",
                                            "json", path], capture_output=True).stdout)["streams"][0]["sample_rate"])
    return x, sr


def rms_db(x, sr, win=0.010, hop=0.001):
    n, h = int(win * sr), max(1, int(hop * sr))
    idx = np.arange(0, max(1, len(x) - n), h)
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    e = (c[idx + n] - c[idx]) / n
    return 10 * np.log10(e + 1e-20), h / float(sr)


def yin_f0(x, sr, fmin=60.0, fmax=420.0, win=0.040, hop=0.010, gate_db=-30.0):
    """Median-able F0 track (YIN, own implementation) on voiced frames."""
    n, h = int(win * sr), int(hop * sr)
    lo, hi = int(sr / fmax), int(sr / fmin)
    frames = [x[i:i + n] for i in range(0, len(x) - n - hi, h)]
    en = np.array([np.sqrt(np.mean(f * f)) for f in frames])
    gate = en.max() * 10 ** (gate_db / 20.0)
    out = []
    for i in range(0, len(x) - n - hi, h):
        if en[i // h] < gate:
            continue
        f = x[i:i + n + hi]
        d = np.array([np.sum((f[:n] - f[tau:tau + n]) ** 2) for tau in range(0, hi + 1)])
        cm = d[1:] * np.arange(1, hi + 1) / np.maximum(np.cumsum(d[1:]), 1e-20)
        cm = np.concatenate([[1.0], cm])
        cand = np.flatnonzero(cm[lo:hi] < 0.15)
        if len(cand) == 0:
            continue
        tau = lo + cand[0]
        while tau + 1 < hi and cm[tau + 1] < cm[tau]:
            tau += 1
        if 1 <= tau < hi:
            a, b, c = cm[tau - 1], cm[tau], cm[tau + 1]
            den = a - 2 * b + c
            tau = tau + (0.5 * (a - c) / den if abs(den) > 1e-12 else 0.0)
        out.append(sr / tau)
    return np.array(out)


def band_db(x, sr, bands, nfft=4096):
    w = np.hanning(nfft)
    segs = [x[i:i + nfft] * w for i in range(0, len(x) - nfft, nfft // 2)]
    p = np.mean([np.abs(np.fft.rfft(s)) ** 2 for s in segs], axis=0)
    f = np.fft.rfftfreq(nfft, 1.0 / sr)
    tot = p.sum()
    return {"%g-%g" % (a, b): round(float(10 * np.log10(p[(f >= a) & (f < b)].sum() / tot + 1e-30)), 2)
            for a, b in bands if a < sr / 2}


def ebur(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    i = float(tail.split("I:")[1].split("LUFS")[0])
    tp = float(tail.split("Peak:")[1].split("dBFS")[0])
    return {"integrated_lufs": i, "true_peak_dbtp": tp}


def sound_span(x, sr, db=-40.0):
    e, hop = rms_db(x, sr)
    on = np.flatnonzero(e >= e.max() + db)
    return on[0] * hop, on[-1] * hop + 0.010


def best_align(a, b):
    """lag of b in a (a[lag + i] ~ b[i]), Pearson correlation and residual after a least-squares gain."""
    n = 1
    while n < len(a) + len(b):
        n *= 2
    xc = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
    lag = int(np.argmax(xc))
    if lag > n // 2:
        lag -= n
    lo = max(0, lag)
    seg_a = a[lo:lo + len(b) - max(0, -lag)]
    seg_b = b[max(0, -lag):max(0, -lag) + len(seg_a)]
    r = float(np.corrcoef(seg_a, seg_b)[0, 1])
    g = float(np.dot(seg_a, seg_b) / np.dot(seg_b, seg_b))
    res = seg_a - g * seg_b
    return lag, r, float(10 * np.log10(np.sum(res ** 2) / np.sum(seg_a ** 2))), g


def main():
    rep = {}
    d = json.load(open(HELLO_JSON))
    hel, sr = read(HELLO_WAV)
    app, sra = read(APPROVED)
    src, srs = read(SOURCE)
    rep["files"] = {"hello_sr": sr, "approved_sr": sra, "source_sr": srs, "hello_s": len(hel) / sr,
                    "approved_s": len(app) / sra, "source_s": len(src) / srs,
                    "approved_over_source_length": (len(app) / sra) / (len(src) / srs)}
    # sentences of the approved sample: the source has exact 0.30 s zero gaps after each sentence
    z = (src == 0).astype(int)
    runs, i = [], 0
    while i < len(z):
        if z[i]:
            j = i
            while j < len(z) and z[j]:
                j += 1
            if j - i >= int(0.29 * srs):
                runs.append((i, j))
            i = j
        else:
            i += 1
    bounds, prev = [], 0
    for a, b in runs[:5]:
        bounds.append((prev, a))
        prev = b
    k = 1.35
    app_sent = [app[int(a * sra / (srs * k)):int(b * sra / (srs * k))] for a, b in bounds]
    hel_sent = [hel[int((s["start"] - 0.03) * sr):int((s["end"] + 0.07) * sr)] for s in d["sentences"][:5]]
    rows = []
    for i, (a, h, s) in enumerate(zip(app_sent, hel_sent, d["sentences"][:5])):
        lag, r, res, g = best_align(a, h)
        a0, a1 = sound_span(a, sra)
        h0, h1 = sound_span(h, sr)
        rows.append({"sentence": s["text"], "corr_with_approved": round(r, 5), "residual_db": round(res, 1),
                     "gain_hello_to_approved_db": round(20 * np.log10(abs(g)), 2),
                     "speech_s_approved": round(a1 - a0, 3), "speech_s_hello_measured": round(h1 - h0, 3),
                     "speech_s_hello_json": round(s["end"] - s["start"], 3),
                     "speech_s_source_x_1_over_1.35": None})
    # the source sentences' speech at 1.0, divided by 1.35
    for i, (a, b) in enumerate(bounds):
        s0, s1 = sound_span(src[a:b], srs)
        rows[i]["speech_s_source_x_1_over_1.35"] = round((s1 - s0) / k, 3)
    rep["A_sentences_hello_vs_approved"] = rows
    words5 = sum(len(s["text"].split()) for s in d["sentences"][:5])
    rep["B_pace_words_per_s_speaking_first5"] = {
        "approved": round(words5 / sum(r["speech_s_approved"] for r in rows), 3),
        "hello": round(words5 / sum(r["speech_s_hello_measured"] for r in rows), 3),
        "hello_json": round(words5 / sum(r["speech_s_hello_json"] for r in rows), 3)}
    # F0 (own YIN) at 16 kHz for both files, same analysis
    a16, _ = read(APPROVED, 16000)
    h16, _ = read(HELLO_WAV, 16000)
    s16, _ = read(SOURCE, 16000)
    first5 = h16[:int((d["sentences"][4]["end"] + 0.1) * 16000)]
    fa, fh, fs, fw = yin_f0(a16, 16000), yin_f0(first5, 16000), yin_f0(s16, 16000), yin_f0(h16, 16000)
    rep["C_f0_hz"] = {
        "approved_median": round(float(np.median(fa)), 1), "approved_p10_p90": [round(float(np.percentile(fa, q)), 1) for q in (10, 90)],
        "hello_first5_median": round(float(np.median(fh)), 1), "hello_first5_p10_p90": [round(float(np.percentile(fh, q)), 1) for q in (10, 90)],
        "hello_whole_median": round(float(np.median(fw)), 1),
        "source_1x_median": round(float(np.median(fs)), 1), "source_1x_median_times_1.35": round(1.35 * float(np.median(fs)), 1),
        "voiced_frames": [len(fa), len(fh), len(fs)]}
    bands = [(0, 4000), (4000, 8000), (8000, 10000), (10000, 12000), (12000, 14000), (14000, 16200),
             (16200, 18000), (18000, 20000), (20000, 24000)]
    first5_48 = hel[:int((d["sentences"][4]["end"] + 0.1) * sr)]
    rep["D_band_energy_db_rel_total"] = {"approved": band_db(app, sra, bands), "hello_first5": band_db(first5_48, sr, bands),
                                         "hello_whole": band_db(hel, sr, bands)}
    # E: clicks and fades at every sentence clip of the whole Hello wav
    q = np.round(hel * 32768).astype(int)
    clips = []
    for i, s in enumerate(d["sentences"]):
        lo = int((s["start"] - 0.10) * sr)
        hi = int((s["end"] + 0.15) * sr)
        if i:
            lo = max(lo, int((d["sentences"][i - 1]["end"] + 0.051) * sr))
        if i + 1 < len(d["sentences"]):
            hi = min(hi, int((d["sentences"][i + 1]["start"] - 0.021) * sr))
        nz = np.flatnonzero(q[lo:hi])
        a, b = lo + nz[0], lo + nz[-1]
        x = hel[a:b + 1]
        peak = np.abs(x).max()
        d2 = np.abs(np.diff(x, 2))
        hf_body = np.percentile(d2, 99.9)
        e, hop = rms_db(x, sr)
        e_rel = e - e.max()
        last_sound = np.flatnonzero(e_rel >= -40)[-1] * hop + 0.010
        first_sound = np.flatnonzero(e_rel >= -40)[0] * hop
        clips.append({
            "i": i, "nonzero_from_ms_before_start": round(1000 * (s["start"] - a / sr), 1),
            "nonzero_until_ms_after_end": round(1000 * (b / sr - s["end"]), 1),
            "edge_first_last_sample_db_rel_peak": [round(float(20 * np.log10(abs(x[0]) / peak + 1e-9)), 1),
                                                   round(float(20 * np.log10(abs(x[-1]) / peak + 1e-9)), 1)],
            "max_2nd_diff_first_last_2ms_over_body_p999": [round(float(d2[:96].max() / hf_body), 3),
                                                           round(float(d2[-96:].max() / hf_body), 3)],
            "first_sound_measured_minus_json_ms": round(1000 * (a / sr + first_sound - s["start"]), 1),
            "last_sound_measured_minus_json_ms": round(1000 * (a / sr + last_sound - s["end"]), 1),
            "level_db_in_10ms_before_fadeout_rel_peak": round(float(e_rel[int((len(x) / sr - 0.030 - 0.010) / hop)]), 1),
        })
    # zeros between clips (pauses longer than the margins)
    gaps = []
    for i in range(len(d["sentences"]) - 1):
        g0 = int((d["sentences"][i]["end"] + 0.0505) * sr) + 1
        g1 = int((d["sentences"][i + 1]["start"] - 0.0205) * sr) - 1
        if g1 > g0:
            gaps.append(int(np.abs(q[g0:g1]).max()))
    rep["E_clip_edges"] = clips
    rep["E_max_abs_16bit_inside_pauses"] = max(gaps) if gaps else None
    rep["E_summary"] = {
        "edge_ratio_max": max(max(c["max_2nd_diff_first_last_2ms_over_body_p999"]) for c in clips),
        "edge_sample_db_max": max(max(c["edge_first_last_sample_db_rel_peak"]) for c in clips),
        "nonzero_before_start_ms": [min(c["nonzero_from_ms_before_start"] for c in clips), max(c["nonzero_from_ms_before_start"] for c in clips)],
        "nonzero_after_end_ms": [min(c["nonzero_until_ms_after_end"] for c in clips), max(c["nonzero_until_ms_after_end"] for c in clips)],
        "level_before_fadeout_db_max": max(c["level_db_in_10ms_before_fadeout_rel_peak"] for c in clips),
        "first_sound_minus_json_ms": [min(c["first_sound_measured_minus_json_ms"] for c in clips), max(c["first_sound_measured_minus_json_ms"] for c in clips)],
        "last_sound_minus_json_ms": [min(c["last_sound_measured_minus_json_ms"] for c in clips), max(c["last_sound_measured_minus_json_ms"] for c in clips)]}
    # fade-out shape: the last 30 ms of each clip against the raised-cosine
    rep["F_loudness"] = {"hello": ebur(HELLO_WAV), "approved": ebur(APPROVED)}
    with open(OUT, "w") as f:
        json.dump(rep, f, indent=1)
    print(json.dumps({k: v for k, v in rep.items() if k != "E_clip_edges"}, indent=1))


if __name__ == "__main__":
    main()
