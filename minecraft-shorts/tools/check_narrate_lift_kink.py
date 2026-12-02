"""Checker probe (question lift): why the lifted F0 lags then jumps at the creak onset. Re-computes lift_pitch's
F0 (f0n) for The Hello's b23 take step by step (a copy of the narrator's arithmetic, instrumented); writes nothing
but out/test/check_narrate_lift_kink.json.

    $TTS tools/check_narrate_lift_kink.py
"""
import json, math, os, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa
from engine import narration as N  # noqa
from tools import narrate as T  # noqa
import pyworld  # noqa

Q = "I thought the player had blue eyes?"
eng = T.Engines(2)
raw, timings = eng.speak(N.spoken_text(Q), "am_adam", 0.9)
x = np.asarray(raw, dtype=np.float64)
_c, onset, offset, shift = T.trim_clip(raw)
words = N.words_of(Q)
spans = T.words_from_timings(timings, words, lambda w: eng.word_phonemes(w, "am_adam"))
sr = T.SR
plan = T.lift_plan(x, sr, spans + [(offset + shift, offset + shift)], offset + shift, len(words) - 1)
lift = 3.5
# --- the narrator's f0n, copied
s0 = max(0, int((plan["t_rise"] - 0.20) * sr)); s1 = min(len(x), int((plan["t_vend"] + 0.10) * sr))
seg = x[s0:s1]
fp = 1000.0 * T.LIFT_STEP
f0h, tt = pyworld.harvest(seg, sr, f0_floor=T.LIFT_PITCH[0], f0_ceil=T.LIFT_PITCH[1], frame_period=fp)
tt = tt + s0 / float(sr)
pt, pf = T._praat_pitch(seg, sr)
fpr = np.interp(tt, pt + s0 / float(sr), pf)
span = (tt >= plan["t_rise"]) & (tt <= plan["t_vend"] + T.LIFT_TAIL)
modal = fpr > T.LIFT_MODAL * plan["median_hz"]
glide = T.lift_target(np.clip(tt, plan["t_rise"], plan["t_vend"]), plan, lift)
ok = (f0h > 0) & modal
lf = np.where(ok, np.log(np.maximum(f0h, 1.0)), 0.0)
w = 7
num = np.convolve(lf, np.ones(w), "same"); den = np.convolve(ok.astype(float), np.ones(w), "same")
res = np.where(ok & (den >= 3), lf - num / np.maximum(den, 1.0), 0.0)
pool = res[ok & (den >= 3) & (tt < plan["t_creak"])][-24:]
rows = []
j = 0
for i in np.flatnonzero(span):
    if ok[i] and den[i] >= 3 and tt[i] < plan["t_creak"]:
        r, src = res[i], "own"
    elif len(pool):
        r, src = pool[j % len(pool)], "pool%d" % (j % len(pool)); j += 1
    else:
        r, src = 0.0, "none"
    rows.append({"t_spoken": round(float(tt[i]), 4), "t_delivered_rel_rise": round(float(tt[i] - plan["t_rise"]) / 1.35, 4),
                 "harvest_hz": round(float(f0h[i]), 1), "praat_hz": round(float(fpr[i]), 1), "modal": bool(modal[i]),
                 "den": int(den[i]), "residual_cents": round(1200 / math.log(2) * float(r), 1), "src": src,
                 "glide_hz": round(float(glide[i]), 1)})
own = [r for r in rows if r["src"] == "own"]
out = {"plan": {k: round(v, 4) for k, v in plan.items()}, "pool_cents": [round(1200 / math.log(2) * float(v), 1) for v in pool],
       "pool_len": int(len(pool)), "own_last8_residual_cents": [r["residual_cents"] for r in own[-8:]],
       "own_mean_residual_cents": round(float(np.mean([r["residual_cents"] for r in own])), 1),
       "pool_mean_cents": round(float(1200 / math.log(2) * np.mean(pool)), 1), "rows": rows}
print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=0))
for r in rows:
    print(r)
json.dump(out, open(os.path.join(ROOT, "out", "test", "check_narrate_lift_kink.json"), "w"), indent=1)
