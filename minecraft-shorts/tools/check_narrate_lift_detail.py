"""Checker probe (question lift): fine F0 around the creak onset, HNR near the end, against the target glide.

    $TTS tools/check_narrate_lift_detail.py
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa
import parselmouth  # noqa
from tools import check_narrate_lift_audio as A  # noqa
from tools import narrate as Tn  # noqa

res = {}
x0, sr, d0 = A.load("lift0")
for name in ["eyes2", "eyes3p5", "eyes5", "blue3p5", "blue5p2"]:
    x, sr, data = A.load(name)
    q, W, _ = A.qwords(data)
    L = q["lift"]
    rs, ev, cr = L["rise_start"], L["end_of_voicing"], L["creak_voiced_from"]
    snd = parselmouth.Sound(x[int(5.2 * sr):int(6.0 * sr)], sampling_frequency=sr)
    p = snd.to_pitch_ac(time_step=0.0025, pitch_floor=100, pitch_ceiling=500, very_accurate=True)
    t = np.asarray(p.xs()) + 5.2
    f = np.asarray(p.selected_array["frequency"])
    m = (t >= rs) & (t <= ev)
    u = (t[m] - rs) / (ev - rs)
    tgt = L["start_hz"] * 2 ** (L["semitones"] * Tn.lift_shape(u) / 12.0)
    err = np.where(f[m] > 0, 12 * np.log2(np.maximum(f[m], 1) / tgt), np.nan)
    rows = [(round(float(a), 4), round(float(b), 1), round(float(c), 1), None if np.isnan(e) else round(float(e), 2)) for a, b, c, e in zip(t[m], f[m], tgt, err)]
    # steps per 2.5 ms in st, and the target's own steps
    fs = f[m]
    ok = fs > 0
    s = 12 * np.log2(fs[ok])
    sg = 12 * np.log2(tgt[ok])
    steps = np.diff(s)
    tsteps = np.diff(sg)
    k = int(np.argmax(np.abs(steps - tsteps)))
    h = snd.to_harmonicity_cc(time_step=0.005, minimum_pitch=75)
    hx = np.asarray(h.xs()) + 5.2
    hv = np.asarray(h.values[0])
    hm = (hx >= ev - 0.08) & (hx <= ev + 0.02)
    # hold part: deviation from the (flat) target after u = 0.6
    hold = u[ok] >= 0.6
    dev = (s - sg)[hold]
    res[name] = {"largest_excess_step_st_per_2p5ms": round(float(steps[k] - tsteps[k]), 2), "at_t": float(t[m][ok][k]),
                 "creak_voiced_from": cr, "err_before_creak_onset_st": [r[3] for r in rows if cr - 0.02 <= r[0] < cr],
                 "err_after_creak_onset_st": [r[3] for r in rows if cr <= r[0] < cr + 0.02],
                 "hold_dev_st_min_max": [round(float(dev.min()), 2), round(float(dev.max()), 2)] if len(dev) else None,
                 "hold_dev_rms_cents": round(float(100 * np.sqrt(np.mean((dev - dev.mean()) ** 2))), 1) if len(dev) else None,
                 "hnr_end": [(round(float(a), 3), round(float(b), 1)) for a, b in zip(hx[hm], hv[hm])],
                 "rows": rows}
    print(name, json.dumps({k2: v for k2, v in res[name].items() if k2 != "rows"}))
    for r in rows:
        if cr - 0.03 <= r[0] <= cr + 0.03:
            print("    ", r)
json.dump(res, open(os.path.join(ROOT, "out", "test", "check_narrate_lift_detail.json"), "w"), indent=1)
