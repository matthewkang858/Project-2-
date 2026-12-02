"""Checker probe (question lift): buzz proxy against the voice's STEADY frames (F0 slope under 8 st/s), so that F0
movement does not bias the harmonic / inter-harmonic ratio. Candidates' held top (u >= 0.6) and voiced-creak part
against: steady modal frames of the whole committed narration/hello.wav (read only, am_adam x1.35).

    $TTS tools/check_narrate_lift_buzz.py
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa
import soundfile as sf  # noqa
import parselmouth  # noqa
from tools import check_narrate_lift_audio as A  # noqa

B = [(1000, 2500), (2500, 6000), (6000, 10000)]


def steady_frames(x, sr, t0, t1, max_slope=8.0):
    p = parselmouth.Sound(x[int(t0 * sr):int(t1 * sr)], sampling_frequency=sr).to_pitch_ac(time_step=0.005, pitch_floor=90, pitch_ceiling=450)
    t = np.asarray(p.xs()) + t0
    f = np.asarray(p.selected_array["frequency"])
    out = []
    for i in range(3, len(f) - 3):
        w = f[i - 3:i + 4]
        if np.all(w > 0):
            slope = abs(12 * np.log2(w[-1] / w[0])) / 0.030
            if slope < max_slope:
                out.append((t[i], f[i]))
    return out


x, sr = sf.read(os.path.join(ROOT, "narration", "hello.wav"), dtype="float64")
hj = json.load(open(os.path.join(ROOT, "narration", "hello.json")))
ref = []
for s in hj["sentences"][:-1]:
    ref += [(x, t, f) for t, f in steady_frames(x, sr, s["start"], s["end"])]
ref = ref[::3]
hr_ref = {b: np.array([v for v in (A.harm_ratio(xx, sr, t, f, b) for xx, t, f in ref) if v is not None]) for b in B}
res = {"voice_steady_frames": len(ref),
       "voice_steady_hir_p50_p75_p90": {"%d-%d" % b: [round(float(np.percentile(v, p)), 1) for p in (50, 75, 90)] for b, v in hr_ref.items()}}
print(res)
for name in A.CANDS:
    y, sr2, data = A.load(name)
    q, W, _ = A.qwords(data)
    L = q.get("lift")
    if L:
        rs, ev, cr = L["rise_start"], L["end_of_voicing"], L["creak_voiced_from"]
        parts = {"held_top": (rs + 0.6 * (ev - rs), ev - 0.005), "rise": (rs, rs + 0.6 * (ev - rs))}
    else:
        parts = {}
    row = {}
    for part, (a, b) in parts.items():
        p = parselmouth.Sound(y[int(a * sr2) - 2000:int(b * sr2) + 2000], sampling_frequency=sr2).to_pitch_ac(time_step=0.005, pitch_floor=90, pitch_ceiling=450)
        t = np.asarray(p.xs()) + (int(a * sr2) - 2000) / sr2
        f = np.asarray(p.selected_array["frequency"])
        fr = [(tt, ff) for tt, ff in zip(t, f) if a <= tt <= b and ff > 0]
        r = {}
        for bd in B:
            v = np.array([z for z in (A.harm_ratio(y, sr2, tt, ff, bd) for tt, ff in fr) if z is not None])
            pct = float(np.mean([np.mean(hr_ref[bd] <= z) for z in v])) if len(v) else None
            r["%d-%d" % bd] = {"median": round(float(np.median(v)), 1), "mean_percentile_in_voice": round(100 * pct) if pct is not None else None,
                               "share_over_voice_p90": round(float(np.mean(v > np.percentile(hr_ref[bd], 90))), 2)}
        row[part] = r
    # the take's own accent of 'eyes' (steady-ish frames inside the word before the rise start) for lift0
    res[name] = row
    print(name, json.dumps(row))
json.dump(res, open(os.path.join(ROOT, "out", "test", "check_narrate_lift_buzz.json"), "w"), indent=1)
