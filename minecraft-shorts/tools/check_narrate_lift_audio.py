"""Checker probe (question lift): the candidates' sound, measured independently of tools/narrate_lift.py.

    $TTS tools/check_narrate_lift_audio.py f0          # YIN (own), Praat AC, WORLD DIO on every candidate (delivered)
    $TTS tools/check_narrate_lift_audio.py quality     # flux, clicks, HNR, harmonic/inter-harmonic, crest, formants, z
    $TTS tools/check_narrate_lift_audio.py ref         # real am_adam takes: questions + comma rises (shape, rate)
    $TTS tools/check_narrate_lift_audio.py recog       # the recogniser on every candidate (own run)

Output: out/test/check_narrate_lift_<mode>.json. All on the DELIVERED 48 kHz wavs of out/test/hello_question_*.wav with
the times of out/test/hello_question/question_*.json. Reads only.
"""
import json
import math
import os
import sys
import warnings

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402

T_DIR = os.path.join(ROOT, "out", "test")
Q_DIR = os.path.join(T_DIR, "hello_question")
CANDS = ["lift0", "eyes2", "eyes3p5", "eyes5", "blue3p5", "blue5p2"]
LIFTS = {"lift0": 0.0, "eyes2": 2.0, "eyes3p5": 3.5, "eyes5": 5.0, "blue3p5": 3.5, "blue5p2": 5.24}


def st(f, ref):
    return 12.0 * np.log2(np.asarray(f, dtype=float) / np.asarray(ref, dtype=float))


def to16k(x, sr):
    """Band-limited FFT resampling of the whole signal to 16 kHz (own; brick-wall at 7.6 kHz)."""
    n = len(x)
    m = int(round(n * 16000.0 / sr))
    S = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1.0 / sr)
    S[fr > 7600] = 0
    S2 = S[:m // 2 + 1]
    return np.fft.irfft(S2, m) * (m / float(n))


def load(name):
    x, sr = sf.read(os.path.join(T_DIR, "hello_question_%s.wav" % name), dtype="float64")
    data = json.load(open(os.path.join(Q_DIR, "question_%s.json" % name)))
    return x, sr, data


def qwords(data):
    q = data["sentences"][-1]
    ws = data["words"][q["first_word"]:q["last_word"] + 1]
    return q, {w["caption"].lower(): w for w in ws}, ws


# ------------------------------------------------------------------ F0 trackers
def yin(x, sr, t0, t1, hop=0.005, win=0.030, fmin=60.0, fmax=500.0, thresh=0.15, max_ap=0.6):
    """Own YIN (de Cheveigne & Kawahara 2002), steps 1-6 (parabolic interpolation, no best-local step).
    Returns (times, f0 or 0, aperiodicity d'(tau) at the chosen lag). Runs on the signal band-limited to 16 kHz."""
    if sr != 16000:
        x, sr = to16k(x, sr), 16000
    n = int(win * sr)
    tmax = int(sr / fmin) + 2
    tmin = int(sr / fmax)
    L = n + tmax
    nfft = 1 << int(np.ceil(np.log2(2 * L)))
    ts, fs, aps = [], [], []
    t = t0
    while t < t1:
        c = int(round(t * sr))
        i = c - n // 2
        if i < 0 or i + L > len(x):
            t += hop
            continue
        seg = x[i:i + L]
        a = seg[:n]
        acf = np.fft.irfft(np.conj(np.fft.rfft(a, nfft)) * np.fft.rfft(seg, nfft), nfft)[:tmax + 1]
        sq = np.concatenate([[0.0], np.cumsum(seg ** 2)])
        e0 = sq[n]
        et = sq[np.arange(tmax + 1) + n] - sq[np.arange(tmax + 1)]
        d = e0 + et - 2 * acf
        d[0] = 0
        cm = np.ones_like(d)
        cs = np.cumsum(d[1:])
        cm[1:] = d[1:] * np.arange(1, tmax + 1) / np.maximum(cs, 1e-12)
        tau = None
        for k in range(tmin, tmax - 1):
            if cm[k] < thresh:
                while k + 1 < tmax - 1 and cm[k + 1] < cm[k]:
                    k += 1
                tau = k
                break
        if tau is None:
            k = tmin + int(np.argmin(cm[tmin:tmax - 1]))
            tau = k
        ap = float(cm[tau])
        a0, b0, c0 = cm[tau - 1], cm[tau], cm[tau + 1]
        den = a0 - 2 * b0 + c0
        frac = 0.5 * (a0 - c0) / den if abs(den) > 1e-12 else 0.0
        f = sr / (tau + float(np.clip(frac, -1, 1)))
        rms = math.sqrt(float(np.mean(a * a)))
        ts.append(t)
        fs.append(f if (ap < max_ap and rms > 1e-3) else 0.0)
        aps.append(ap)
        t += hop
    return np.array(ts), np.array(fs), np.array(aps)


def praat_ac(x, sr, floor=75.0, ceil=500.0, step=0.005):
    import parselmouth
    snd = parselmouth.Sound(x, sampling_frequency=sr)
    p = snd.to_pitch_ac(time_step=step, pitch_floor=floor, pitch_ceiling=ceil)
    return np.asarray(p.xs()), np.asarray(p.selected_array["frequency"])


def dio(x, sr, floor=60.0, ceil=500.0, step=5.0):
    import pyworld
    f, t = pyworld.dio(x, sr, f0_floor=floor, f0_ceil=ceil, frame_period=step)
    f = pyworld.stonemask(x, f, t, sr)
    return t, f


def at(track, times):
    t, f = track[0], track[1]
    idx = np.clip(np.searchsorted(t, times), 0, len(t) - 1)
    idx2 = np.clip(idx - 1, 0, len(t) - 1)
    pick = np.where(np.abs(t[idx2] - times) < np.abs(t[idx] - times), idx2, idx)
    return f[pick]


def f0_mode():
    out = {}
    base = None
    for name in CANDS:
        x, sr, data = load(name)
        q, W, ws = qwords(data)
        blue, eyes = W["blue"], W["eyes"]
        lift = q.get("lift")
        t0, t1 = q["start"] - 0.05, q["end"] + 0.10
        Y = yin(x, sr, t0, t1)
        A = praat_ac(x[int(t0 * sr):int(t1 * sr)], sr)
        A = (A[0] + int(t0 * sr) / sr, A[1])
        D = dio(x[int(t0 * sr):int(t1 * sr)], sr)
        D = (D[0] + int(t0 * sr) / sr, D[1])
        row = {"lift_json": lift}
        # blue reference (YIN)
        mb = (Y[0] >= blue["start"]) & (Y[0] <= blue["end"]) & (Y[1] > 100)
        blue_hz = float(np.median(Y[1][mb]))
        if base is None:
            base = blue_hz
        row["blue_hz_yin"] = round(blue_hz, 1)
        # eyes: every 10 ms from its start to its end + 40 ms, st over lift0 blue (YIN / AC / DIO)
        grid = np.arange(eyes["start"], eyes["end"] + 0.04, 0.010)
        rows = []
        for g in grid:
            fy, fa, fd = at(Y, np.array([g]))[0], at(A, np.array([g]))[0], at(D, np.array([g]))[0]
            apy = at((Y[0], Y[2]), np.array([g]))[0]
            rows.append([round(g, 3)] + [round(float(st(v, base)), 2) if v > 0 else None for v in (fy, fa, fd)] + [round(float(apy), 2)])
        row["eyes_grid_t_yin_ac_dio_st_yinap"] = rows
        # the rise: accent top (max YIN F0 within eyes before the json rise_start + 10 ms) and end of voicing
        if lift:
            rs, ev = lift["rise_start"], lift["end_of_voicing"]
        else:
            rs, ev = None, None
        mm = (Y[0] >= eyes["start"]) & (Y[0] <= eyes["end"] + 0.05) & (Y[1] > 0.72 * blue_hz)
        tv, fv = Y[0][mm], Y[1][mm]
        row["eyes_modal_ms_yin"] = 5 * int(mm.sum())
        if len(fv):
            row["eyes_last_modal_t_yin"] = round(float(tv[-1]), 4)
            row["eyes_end_hz_yin"] = round(float(np.median(fv[tv >= tv[-1] - 0.025])), 1)
            ma = (A[0] >= eyes["start"]) & (A[0] <= eyes["end"] + 0.05) & (A[1] > 0.72 * blue_hz)
            row["eyes_end_hz_ac"] = round(float(np.median(A[1][ma][A[0][ma] >= A[0][ma][-1] - 0.025])), 1) if ma.any() else None
            row["eyes_last_modal_t_ac"] = round(float(A[0][ma][-1]), 4) if ma.any() else None
            md = (D[0] >= eyes["start"]) & (D[0] <= eyes["end"] + 0.05) & (D[1] > 0.72 * blue_hz)
            row["eyes_end_hz_dio"] = round(float(np.median(D[1][md][D[0][md] >= D[0][md][-1] - 0.025])), 1) if md.any() else None
            row["eyes_last_modal_t_dio"] = round(float(D[0][md][-1]), 4) if md.any() else None
        # creak / unvoiced left in [eyes start, eyes end]: frames voiced by YIN under 0.72 x blue or aperiodic,
        # where the take had sound (rms)
        me = (Y[0] >= eyes["start"]) & (Y[0] <= eyes["end"])
        low = me & (Y[1] > 0) & (Y[1] < 0.72 * blue_hz)
        unv = me & (Y[1] == 0)
        row["eyes_yin_low_f0_ms"] = 5 * int(low.sum())
        row["eyes_yin_unvoiced_ms"] = 5 * int(unv.sum())
        if lift:
            span = (Y[0] >= rs) & (Y[0] <= ev)
            fsp = Y[1][span]
            row["span_ms"] = round(1000 * (ev - rs), 1)
            row["span_voiced_modal_share_yin"] = round(float(np.mean(fsp > 0.72 * blue_hz)), 3)
            spa = (A[0] >= rs) & (A[0] <= ev)
            row["span_voiced_modal_share_ac"] = round(float(np.mean(A[1][spa] > 0.72 * blue_hz)), 3)
            spd = (D[0] >= rs) & (D[0] <= ev)
            row["span_voiced_modal_share_dio"] = round(float(np.mean(D[1][spd] > 0.72 * blue_hz)), 3)
            # target: start_hz * 2^(lift*shape/12) (narrate.lift_shape) at the delivered time
            from tools import narrate as Tn
            u = (Y[0][span] - rs) / (ev - rs)
            tgt = lift["start_hz"] * 2 ** (lift["semitones"] * Tn.lift_shape(u) / 12.0)
            ok = fsp > 0
            err = st(fsp[ok], tgt[ok])
            row["span_err_vs_target_st_yin"] = {"median": round(float(np.median(err)), 2), "max_abs": round(float(np.max(np.abs(err))), 2),
                                                "p90_abs": round(float(np.percentile(np.abs(err), 90)), 2)}
            ua = (A[0][spa] - rs) / (ev - rs)
            fa = A[1][spa]
            ta = lift["start_hz"] * 2 ** (lift["semitones"] * Tn.lift_shape(ua) / 12.0)
            oka = fa > 0
            erra = st(fa[oka], ta[oka])
            row["span_err_vs_target_st_ac"] = {"median": round(float(np.median(erra)), 2), "max_abs": round(float(np.max(np.abs(erra))), 2)}
            # octave jumps / wobble: frame-to-frame steps in st (YIN), and residual from a 7-frame moving median
            s = st(fsp[ok], base)
            steps = np.abs(np.diff(s))
            row["span_max_step_st_per_5ms_yin"] = round(float(steps.max()), 2) if len(steps) else None
            row["span_steps_over_1st"] = int(np.sum(steps > 1.0))
            sm = np.array([np.median(s[max(0, i - 3):i + 4]) for i in range(len(s))])
            row["span_wobble_rms_cents_yin"] = round(float(100 * np.sqrt(np.mean((s - sm) ** 2))), 1)
            # reversals: local direction changes larger than 0.3 st in the first 60 % (the rise)
            rise = s[: max(2, int(0.6 * len(s)))]
            row["rise_frames_dropping_0p3st_under_running_max"] = int(np.sum(np.maximum.accumulate(rise) - rise > 0.3))
            # tracker agreement inside the span
            fy_on_a = at(Y, A[0][spa])
            both = (fy_on_a > 0) & (fa > 0)
            ratio = st(fa[both], fy_on_a[both])
            row["yin_vs_ac_st"] = {"median": round(float(np.median(ratio)), 2), "max_abs": round(float(np.max(np.abs(ratio))), 2)} if both.any() else None
            # rise rate as delivered: st/s from leaving the accent top to 90 % of the measured extent
            s_all = st(fsp, base)
            top0 = s[0]
            ext = s.max() - top0
            k90 = int(np.argmax(s >= top0 + 0.9 * ext))
            row["rise_extent_measured_st_yin"] = round(float(ext), 2)
            row["rise_to_90pct_ms_delivered"] = round(5.0 * k90, 1)
            row["rise_rate_st_per_s_delivered"] = round(float(0.9 * ext / max(0.005, 0.005 * k90)), 1)
        # the voice's modal wobble outside the edit (the sentence's other voiced frames), for comparison
        mo = (Y[0] >= q["start"]) & (Y[0] <= blue["end"]) & (Y[1] > 0.72 * blue_hz)
        so = st(Y[1][mo], base)
        smo = np.array([np.median(so[max(0, i - 3):i + 4]) for i in range(len(so))])
        row["take_wobble_rms_cents_yin_before_eyes"] = round(float(100 * np.sqrt(np.mean((so - smo) ** 2))), 1)
        row["take_max_step_st_yin_before_eyes"] = round(float(np.max(np.abs(np.diff(so)))), 2)
        out[name] = row
        print(name, json.dumps({k: v for k, v in row.items() if k != "eyes_grid_t_yin_ac_dio_st_yinap"}))
        print("   t      yin    ac    dio   yinAP")
        for r in rows:
            print("  ", r)
    json.dump(out, open(os.path.join(T_DIR, "check_narrate_lift_f0.json"), "w"), indent=1)


# ------------------------------------------------------------------ quality
def spectra(x, sr, win=0.020, hop=0.0025, fmax=10000.0):
    n, h = int(win * sr), int(hop * sr)
    w = np.hanning(n)
    nb = int(fmax / (sr / 2.0) * (n // 2))
    starts = np.arange(0, len(x) - n, h)
    S = np.array([20 * np.log10(np.abs(np.fft.rfft(x[s:s + n] * w))[:nb] + 1e-9) for s in starts])
    return (starts + n / 2.0) / sr, S


def harm_ratio(x, sr, t, f0, band, win_periods=4):
    """Harmonic / inter-harmonic energy (dB) in `band` at time t with F0 f0: a Hann window of win_periods periods,
    zero-padded FFT; energy within +-f0/6 of each harmonic against energy within +-f0/6 of each half-way point."""
    n = int(win_periods * sr / f0)
    c = int(t * sr)
    seg = x[c - n // 2:c - n // 2 + n]
    if len(seg) < n:
        return None
    nfft = 1 << 16
    S = np.abs(np.fft.rfft(seg * np.hanning(n), nfft)) ** 2
    fr = np.fft.rfftfreq(nfft, 1.0 / sr)
    H = I = 0.0
    k = 1
    while k * f0 < band[1]:
        if k * f0 >= band[0]:
            H += S[(fr >= k * f0 - f0 / 6) & (fr <= k * f0 + f0 / 6)].sum()
            I += S[(fr >= (k + 0.5) * f0 - f0 / 6) & (fr <= (k + 0.5) * f0 + f0 / 6)].sum()
        k += 1
    if I <= 0 or H <= 0:
        return None
    return 10 * math.log10(H / I)


def crest(x, sr, t, f0, band=(800.0, 5000.0)):
    """Peak / RMS over two periods of the band-passed signal (FFT brick band-pass on 60 ms): a minimum-phase vocoder
    pulse is peakier than the voice's own."""
    n = int(0.060 * sr)
    c = int(t * sr)
    seg = x[c - n // 2:c + n // 2]
    S = np.fft.rfft(seg)
    fr = np.fft.rfftfreq(len(seg), 1.0 / sr)
    y = np.fft.irfft(S * ((fr >= band[0]) & (fr <= band[1])), len(seg))
    p = int(2 * sr / f0)
    m = y[len(y) // 2 - p // 2:len(y) // 2 + p // 2]
    return float(np.max(np.abs(m)) / (np.sqrt(np.mean(m ** 2)) + 1e-12))


def formants(x, sr, t0, t1, maxf=5000 * 1.35):
    import parselmouth
    snd = parselmouth.Sound(x[int(t0 * sr) - 2400:int(t1 * sr) + 2400], sampling_frequency=sr)
    fm = snd.to_formant_burg(time_step=0.005, max_number_of_formants=5, maximum_formant=maxf, window_length=0.025)
    off = (int(t0 * sr) - 2400) / sr
    ts = np.arange(t0, t1, 0.005)
    out = []
    for t in ts:
        out.append([fm.get_value_at_time(k, t - off) for k in (1, 2, 3)])
    return ts, np.array(out, dtype=float)


def cep_env(x, sr, t, n=0.030, lifter_ms=2.5, fmax=6000.0):
    """Cepstrally smoothed log spectrum (dB) at t, 0..fmax (a pitch-independent envelope for comparing timbre)."""
    N = int(n * sr)
    c = int(t * sr)
    seg = x[c - N // 2:c + N // 2] * np.hanning(N)
    nfft = 4096
    L = np.log(np.abs(np.fft.rfft(seg, nfft)) + 1e-9)
    cep = np.fft.irfft(L, nfft)
    k = int(lifter_ms / 1000.0 * sr)
    cep[k:nfft - k] = 0
    E = np.fft.rfft(cep, nfft).real * 20 / np.log(10)
    fr = np.fft.rfftfreq(nfft, 1.0 / sr)
    m = (fr >= 200) & (fr <= fmax)
    return fr[m], E[m]


def quality_mode():
    import parselmouth
    res = {}
    x0, sr, d0 = load("lift0")
    q0, W0, _ = qwords(d0)
    # the voice's own modal frames for reference: vowels of b21/b23 before 'eyes' (YIN-voiced, steady)
    Y0 = yin(x0, sr, d0["sentences"][0]["start"], q0["end"] + 0.05)
    blue_hz = float(np.median(Y0[1][(Y0[0] >= W0["blue"]["start"]) & (Y0[0] <= W0["blue"]["end"]) & (Y0[1] > 100)]))
    ref_frames = [(t, f) for t, f in zip(Y0[0], Y0[1]) if f > 0.72 * blue_hz and t < W0["eyes"]["start"] - 0.01][::4]
    bands = [(1000, 2500), (2500, 6000), (6000, 10000)]
    ref_hr = {b: [v for v in (harm_ratio(x0, sr, t, f, b) for t, f in ref_frames) if v is not None] for b in bands}
    ref_cr = [crest(x0, sr, t, f) for t, f in ref_frames]
    res["voice_reference"] = {"frames": len(ref_frames),
                              "harm_interharm_db_median_p75_p90": {"%d-%d" % b: [round(float(np.percentile(v, p)), 1) for p in (50, 75, 90)] for b, v in ref_hr.items()},
                              "crest_median_p90": [round(float(np.median(ref_cr)), 2), round(float(np.percentile(ref_cr, 90)), 2)]}
    snd0 = parselmouth.Sound(x0, sampling_frequency=sr)
    h0 = snd0.to_harmonicity_cc(time_step=0.005, minimum_pitch=75)
    hx0, hv0 = np.asarray(h0.xs()), np.asarray(h0.values[0])
    # voice HNR reference: the modal frames used above
    res["voice_reference"]["hnr_db_median"] = round(float(np.median([hv0[np.argmin(np.abs(hx0 - t))] for t, _ in ref_frames])), 1)
    t_c0, S0 = spectra(x0, sr)
    flux0 = np.concatenate([[0], np.sqrt(np.mean(np.diff(S0, axis=0) ** 2, axis=1))])
    rms0 = np.array([np.sqrt(np.mean(x0[int((t - 0.01) * sr):int((t + 0.01) * sr)] ** 2)) for t in t_c0])
    speech0 = rms0 > rms0.max() * 10 ** (-30 / 20)
    res["voice_reference"]["flux_speech_p99_db"] = round(float(np.percentile(flux0[speech0], 99)), 2)
    res["voice_reference"]["flux_speech_max_db"] = round(float(np.max(flux0[speech0])), 2)
    d2_0 = np.abs(np.diff(x0, 2))
    loud = np.abs(x0[2:]) > 0.01 * np.abs(x0).max()
    res["voice_reference"]["d2_p999"] = float(np.percentile(d2_0[loud], 99.9))
    # high band (> 7 kHz) 2 ms energy spikes: the take's own maximum ratio to the local 30 ms median, over speech
    for name in CANDS[1:]:
        x, sr, data = load(name)
        q, W, _ = qwords(data)
        L = q["lift"]
        rs, ev, cr = L["rise_start"], L["end_of_voicing"], L["creak_voiced_from"]
        e0, e1 = L["edited"]
        r = {"lift": L}
        # 1. samples before the edit, correlation over the crossfade period
        i0 = int(round(e0 * sr))
        i_rs = int(round(rs * sr))
        r["identical_before_edit_from"] = bool(np.array_equal(x[:i0 - 2], x0[:i0 - 2]))
        r["first_differing_sample_s"] = round(float(np.flatnonzero(x != x0)[0]) / sr, 5)
        seg_a, seg_b = x[i0:i_rs], x0[i0:i_rs]
        r["xfade_in_corr"] = round(float(np.corrcoef(seg_a, seg_b)[0, 1]), 5)
        r["xfade_in_diff_db"] = round(float(20 * np.log10(np.sqrt(np.mean((seg_a - seg_b) ** 2)) / np.sqrt(np.mean(seg_b ** 2)))), 1)
        i1 = int(round(e1 * sr))
        r["identical_after_edit_to"] = bool(np.array_equal(x[i1 + 2:], x0[i1 + 2:]))
        # 2. spectral flux at edges (own 20 ms / 2.5 ms grid) and in the span
        tc, S = spectra(x, sr)
        flux = np.concatenate([[0], np.sqrt(np.mean(np.diff(S, axis=0) ** 2, axis=1))])
        edges = {"edit_start": e0, "rise_start": rs, "creak_onset": cr, "end_of_voicing": ev, "edit_end": e1}
        r["flux_edges_db_edit_vs_take"] = {k: [round(float(flux[np.abs(tc - v) <= 0.012].max()), 2),
                                               round(float(flux0[np.abs(tc - v) <= 0.012].max()), 2)] for k, v in edges.items()}
        sp = (tc >= e0) & (tc <= e1 + 0.01)
        r["flux_span_max_db_edit_vs_take"] = [round(float(flux[sp].max()), 2), round(float(flux0[sp].max()), 2)]
        r["flux_frames_over_take_p99"] = int(np.sum(flux[sp] > res["voice_reference"]["flux_speech_p99_db"]))
        # 3. clicks: |second difference| around each edge (+-3 ms) / the take's own 99.9th percentile; and the
        #    largest in the whole edit
        d2 = np.abs(np.diff(x, 2))
        r["click_ratio_edges"] = {k: round(float(d2[int((v - 0.003) * sr):int((v + 0.003) * sr)].max() / res["voice_reference"]["d2_p999"]), 2)
                                  for k, v in edges.items()}
        r["click_ratio_edit_max"] = round(float(d2[i0:i1].max() / res["voice_reference"]["d2_p999"]), 2)
        r["click_ratio_take_same_span_max"] = round(float(d2_0[i0:i1].max() / res["voice_reference"]["d2_p999"]), 2)
        # high-passed (> 7 kHz) 1 ms energy against its local median: a click is a broadband spike
        Sx = np.fft.rfft(x)
        fr = np.fft.rfftfreq(len(x), 1.0 / sr)
        hp = np.fft.irfft(Sx * (fr > 7000), len(x))
        Sx0 = np.fft.rfft(x0)
        hp0 = np.fft.irfft(Sx0 * (fr > 7000), len(x0))
        def hp_peak(h, a, b):
            seg = h[int(a * sr):int(b * sr)]
            e = np.array([np.sqrt(np.mean(seg[k:k + 48] ** 2)) for k in range(0, len(seg) - 48, 24)])
            return float(20 * np.log10(e.max() / (np.median(e) + 1e-12)))
        r["hp7k_peak_over_median_db_edit_vs_take"] = [round(hp_peak(hp, e0 - 0.02, e1 + 0.02), 1), round(hp_peak(hp0, e0 - 0.02, e1 + 0.02), 1)]
        # 4. HNR (Praat cc) in the modal part and the voiced-creak part, against the take and the voice's modal frames
        snd = parselmouth.Sound(x, sampling_frequency=sr)
        h = snd.to_harmonicity_cc(time_step=0.005, minimum_pitch=75)
        hx, hv = np.asarray(h.xs()), np.asarray(h.values[0])

        def hmed(xs, vs, a, b):
            m = (xs >= a) & (xs <= b)
            v = np.where(vs[m] > -100, vs[m], -10.0)
            return round(float(np.median(v)), 1) if m.any() else None
        r["hnr_db"] = {"modal_part": [hmed(hx, hv, rs, cr), hmed(hx0, hv0, rs, cr)],
                       "creak_part": [hmed(hx, hv, cr, ev), hmed(hx0, hv0, cr, ev)],
                       "last_60ms": [hmed(hx, hv, ev - 0.06, ev), hmed(hx0, hv0, ev - 0.06, ev)]}
        # 5. harmonic / inter-harmonic and crest in the span with the edit's own F0 (YIN), against the voice's
        Y = yin(x, sr, rs, ev)
        fr_span = [(t, f) for t, f in zip(Y[0], Y[1]) if f > 0][::2]
        hr = {"%d-%d" % b: [v for v in (harm_ratio(x, sr, t, f, b) for t, f in fr_span) if v is not None] for b in bands}
        r["harm_interharm_db_span_median_p90"] = {k: [round(float(np.median(v)), 1), round(float(np.percentile(v, 90)), 1)] for k, v in hr.items() if v}
        hrc = {"%d-%d" % b: [v for v in (harm_ratio(x, sr, t, f, b) for t, f in fr_span if t >= cr) if v is not None] for b in bands}
        r["harm_interharm_db_creakpart_median"] = {k: round(float(np.median(v)), 1) for k, v in hrc.items() if v}
        cr_vals = [crest(x, sr, t, f) for t, f in fr_span]
        r["crest_span_median_max"] = [round(float(np.median(cr_vals)), 2), round(float(np.max(cr_vals)), 2)]
        # 6. formants of 'eyes' (Praat Burg, max 6750 Hz delivered) edit vs take, modal part and creak part
        ft, F = formants(x, sr, rs, ev)
        _f, F0f = formants(x0, sr, rs, ev)
        out_f = {}
        for part, (a, b) in {"modal": (rs, cr), "creak": (cr, ev)}.items():
            m = (ft >= a) & (ft < b)
            dd = {}
            for k in range(3):
                ok = m & np.isfinite(F[:, k]) & np.isfinite(F0f[:, k])
                if ok.any():
                    rel = (F[ok, k] - F0f[ok, k]) / F0f[ok, k]
                    dd["F%d" % (k + 1)] = {"edit_median_hz": round(float(np.median(F[ok, k]))), "take_median_hz": round(float(np.median(F0f[ok, k]))),
                                           "median_abs_rel_pct": round(100 * float(np.median(np.abs(rel))), 1),
                                           "max_abs_rel_pct": round(100 * float(np.max(np.abs(rel))), 1)}
            out_f[part] = dd
        r["formants_eyes"] = out_f
        # same formants for lift0 vs itself shifted by 5 ms (estimator noise floor in the modal part)
        # 7. cepstral envelope distance (pitch-free timbre): median |dB| difference 200-6000 Hz, modal/creak parts
        dist = {}
        for part, (a, b) in {"modal": (rs, cr), "creak": (cr, ev)}.items():
            ds = []
            for t in np.arange(a + 0.005, b - 0.005, 0.010):
                _fr, Ea = cep_env(x, sr, t)
                _fr, Eb = cep_env(x0, sr, t)
                ds.append(float(np.median(np.abs((Ea - Ea.mean()) - (Eb - Eb.mean())))))
            dist[part] = round(float(np.median(ds)), 2) if ds else None
        r["cep_envelope_median_abs_db_vs_take"] = dist
        # reference: the same distance between two adjacent 10 ms frames of the take (natural movement)
        # 8. the final z: energy 4-10 kHz delivered after the end of voicing and over the last 60 ms of the span
        def band_db(sig, a, b, lo=4000, hi=10000):
            seg = sig[int(a * sr):int(b * sr)]
            S2 = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
            f2 = np.fft.rfftfreq(len(seg), 1.0 / sr)
            return float(10 * np.log10(S2[(f2 >= lo) & (f2 <= hi)].sum() + 1e-12))
        r["z_band_4k10k_db_edit_minus_take"] = {"last_60ms_of_span": round(band_db(x, ev - 0.06, ev) - band_db(x0, ev - 0.06, ev), 1),
                                                "after_end_of_voicing_40ms": round(band_db(x, ev, ev + 0.04) - band_db(x0, ev, ev + 0.04), 1)}
        r["level_db_span_edit_minus_take"] = round(float(20 * np.log10(np.sqrt(np.mean(x[int(rs * sr):int(ev * sr)] ** 2)) /
                                                                       np.sqrt(np.mean(x0[int(rs * sr):int(ev * sr)] ** 2)))), 2)
        # 9. what follows the end of voicing: YIN on [ev, ev + 60 ms] in edit and take (a creak blip after the rise?)
        Ya = yin(x, sr, ev - 0.02, ev + 0.08, win=0.040)
        Yb = yin(x0, sr, ev - 0.02, ev + 0.08, win=0.040)
        r["after_vend_yin_edit"] = [(round(t, 3), round(f)) for t, f in zip(Ya[0][::2], Ya[1][::2])]
        r["after_vend_yin_take"] = [(round(t, 3), round(f)) for t, f in zip(Yb[0][::2], Yb[1][::2])]
        # 10. envelope (10 ms RMS) across the edit: any dip or bump at the joins
        env = lambda sig: [round(float(20 * np.log10(np.sqrt(np.mean(sig[int(t * sr):int((t + 0.01) * sr)] ** 2)) + 1e-9)), 1)
                           for t in np.arange(e0 - 0.02, e1 + 0.04, 0.01)]
        r["rms10ms_db_edit"] = env(x)
        r["rms10ms_db_take"] = env(x0)
        res[name] = r
        print(name, json.dumps({k: v for k, v in r.items() if k not in ("after_vend_yin_edit", "after_vend_yin_take", "rms10ms_db_edit", "rms10ms_db_take", "lift")}))
    print("voice reference", res["voice_reference"])
    json.dump(res, open(os.path.join(T_DIR, "check_narrate_lift_quality.json"), "w"), indent=1, default=float)


# ------------------------------------------------------------------ reference takes
REF_Q = ["The player had blue eyes?", "Did the player have blue eyes?", "I thought the player had blue eyes?",
         "You had blue eyes?"]
REF_C = ["In this town, everyone is musical.", "Blue eyes, and a sword.", "He had blue eyes, and he waved."]


def ref_mode():
    from engine import narration as N
    from tools import narrate as Tn
    eng = Tn.Engines(2)
    out = {"questions": {}, "comma": {}}
    for text in REF_Q + REF_C:
        for sp in ((0.9,) if text in REF_C else (0.9, 1.0)):
            c = Tn.speak_sentence(eng, text, N.spoken_text(text), "am_adam", sp, 1.35)
            x, sr = c["clip"], c["sr"]
            words = N.words_of(text)
            model = c["model"]
            Y = yin(x, sr, 0.0, len(x) / sr - 0.05)
            med = float(np.median(Y[1][Y[1] > 0]))
            row = {"median_hz_delivered": round(med, 1)}
            spans = [(Tn.to_clip(c, m[0]), Tn.to_clip(c, m[1])) for m in model]
            if text in REF_Q:
                a, b = spans[-1]
                pa, pb = spans[-2]
                mp = (Y[0] >= pa) & (Y[0] <= pb) & (Y[1] > 0.72 * med)
                ref = float(np.median(Y[1][mp]))
                m = (Y[0] >= a) & (Y[0] <= b + 0.05) & (Y[1] > 0.72 * med)
                tm, fm = Y[0][m], Y[1][m]
                k = int(np.argmax(fm))
                row.update(last_word=words[-1], prev_ref_hz=round(ref, 1), peak_st=round(float(st(fm[k], ref)), 2),
                           end_st=round(float(st(np.median(fm[tm >= tm[-1] - 0.025]), ref)), 2),
                           modal_ms=5 * int(m.sum()),
                           low_or_unvoiced_ms_after_modal=5 * int(np.sum((Y[0] > tm[-1]) & (Y[0] <= b) & ((Y[1] < 0.72 * med)))),
                           contour_st=[round(float(st(v, ref)), 1) if v > 0.72 * med else ("c" if v > 0 else ".")
                                       for v in Y[1][(Y[0] >= a) & (Y[0] <= b)][::2]])
                out["questions"]["%s|%.1f" % (text, sp)] = row
            else:
                # the rise on the word before each comma: from its lowest modal F0 after its peak to its top
                for j, w in enumerate(words[:-1]):
                    if not w.endswith(","):
                        continue
                    a, b = spans[j][0], spans[j + 1][0]
                    m = (Y[0] >= a) & (Y[0] <= b) & (Y[1] > 0.72 * med)
                    tm, s = Y[0][m], st(Y[1][m], med)
                    k0 = int(np.argmax(s[: max(1, len(s) // 2)]))
                    il = k0 + int(np.argmin(s[k0:]))
                    it = il + int(np.argmax(s[il:]))
                    ext = float(s[it] - s[il])
                    seg = s[il:it + 1] - s[il]
                    k90 = int(np.argmax(seg >= 0.9 * ext)) if ext > 0 else 0
                    # periodicity at the rise's top (from 90 % to the end of voicing) and over the word before it
                    top = [(tt_, ff_) for tt_, ff_ in zip(tm[il + k90:], Y[1][m][il + k90:])]
                    hr_top = {"%d-%d" % b: [v for v in (harm_ratio(x, sr, tt_, ff_, b) for tt_, ff_ in top) if v is not None]
                              for b in [(1000, 2500), (2500, 6000), (6000, 10000)]}
                    import parselmouth
                    hh = parselmouth.Sound(x, sampling_frequency=sr).to_harmonicity_cc(time_step=0.005, minimum_pitch=75)
                    hx, hv = np.asarray(hh.xs()), np.asarray(hh.values[0])
                    mt = (hx >= tm[min(len(tm) - 1, il + k90)]) & (hx <= tm[-1])
                    row.setdefault("_tops", {})[w] = {"hir_top_median": {k: round(float(np.median(v)), 1) for k, v in hr_top.items() if v},
                                                      "hnr_top_median": round(float(np.median(np.where(hv[mt] > -100, hv[mt], -10))), 1) if mt.any() else None}
                    row[w] = {"extent_st": round(ext, 2), "to_90pct_ms_delivered": 5 * k90,
                              "rate_st_per_s_delivered": round(0.9 * ext / max(0.005, 0.005 * k90), 1),
                              "hold_after_top_ms": round(1000 * float(tm[-1] - tm[it]), 1),
                              "low_to_end_of_voicing_ms": round(1000 * float(tm[-1] - tm[il]), 1),
                              "contour_st": [round(float(v), 1) for v in s[::2]]}
                out["comma"]["%s|%.1f" % (text, sp)] = row
            print(text, sp, json.dumps(row))
    json.dump(out, open(os.path.join(T_DIR, "check_narrate_lift_ref.json"), "w"), indent=1)


# ------------------------------------------------------------------ recogniser
def recog_mode():
    from tools import narrate as Tn
    eng = Tn.Engines(2)
    out = {}
    for name in CANDS:
        x, sr, data = load(name)
        a16 = Tn.resample(x, sr, 16000)
        heard = eng.recognise(a16)
        q, W, ws = qwords(data)
        # the question alone (with 0.3 s silence around)
        a, b = q["start"] - 0.1, q["end"] + 0.3
        alone = Tn.resample(x[int(a * sr):int(b * sr)], sr, 16000)
        heard_q = eng.recognise(np.concatenate([np.zeros(4800), alone, np.zeros(4800)]))
        # also without the initial prompt context: beam 1 (greedy) for a second opinion
        segs, _ = eng.whisper.transcribe(a16, beam_size=1, language="en", condition_on_previous_text=False)
        greedy = " ".join(s.text.strip() for s in segs)
        script = [w["text"] for w in data["words"]]
        words = [h[0] for h in heard]
        from engine import narration as N
        got = [N.letters(w) for w in words]
        want = [N.letters(w) for w in script]
        out[name] = {"heard": " ".join(words), "heard_question_alone": " ".join(h[0] for h in heard_q),
                     "greedy": greedy, "all_script_words_in_order": got == want,
                     "missing": [w for w in want if w not in got],
                     "eyes_token": [h for h in heard if N.letters(h[0]) == "eyes"],
                     "eyes_token_question_alone": [h for h in heard_q if N.letters(h[0]) == "eyes"]}
        print(name, json.dumps(out[name]))
    json.dump(out, open(os.path.join(T_DIR, "check_narrate_lift_recog.json"), "w"), indent=1)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    {"f0": f0_mode, "quality": quality_mode, "ref": ref_mode, "recog": recog_mode}[mode]()
