"""Checker probe (question lift): determinism, no tape, other sentences, the CLI's refusals, the json's edit range.

    $TTS tools/check_narrate_lift_edge.py sha         # sha1 of b23 lifted 3.5 (delivered clip); run twice, compare
    $TTS tools/check_narrate_lift_edge.py others      # lift 3.5 on other questions, with and without tape
    $TTS tools/check_narrate_lift_edge.py cli         # --lift-line refusals (OUT_TEST redirected; nothing is spoken)
Writes out/test/check_narrate_lift_edge_<mode>.json.
"""
import hashlib
import io
import json
import os
import sys
import contextlib
import warnings

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402

from engine import narration as N  # noqa: E402
from tools import narrate as T  # noqa: E402

OUT = os.path.join(ROOT, "out", "test")
Q = "I thought the player had blue eyes?"


def sha_mode():
    eng = T.Engines(2)
    c = T.speak_sentence(eng, Q, N.spoken_text(Q), "am_adam", 0.9, 1.35, lift=3.5)
    h = hashlib.sha1(np.asarray(c["clip"], dtype="<f8").tobytes()).hexdigest()
    hp = hashlib.sha1(np.asarray(c["clip_plain"], dtype="<f8").tobytes()).hexdigest()
    path = os.path.join(OUT, "check_narrate_lift_edge_sha.json")
    old = json.load(open(path)) if os.path.exists(path) else {"runs": []}
    old["runs"].append({"pid": os.getpid(), "lifted": h, "plain": hp, "lift": {k: (round(v, 5) if isinstance(v, float) else v) for k, v in c["lift"].items()}})
    old["all_same"] = len({r["lifted"] for r in old["runs"]}) == 1
    json.dump(old, open(path, "w"), indent=1)
    print(json.dumps(old["runs"][-1]), "all same so far:", old["all_same"], "runs:", len(old["runs"]))


def praat_f0(x, sr, floor, ceil):
    import parselmouth
    p = parselmouth.Sound(x, sampling_frequency=sr).to_pitch_ac(time_step=0.0025, pitch_floor=floor, pitch_ceiling=ceil, very_accurate=True)
    return np.asarray(p.xs()), np.asarray(p.selected_array["frequency"])


OTHERS = [("Wait, blue eyes?", 1.0), ("Really?", 1.0), ("You had blue eyes?", 0.9), ("Is that it?", 1.0),
          ("Hello?", 1.0), ("Did the player have blue eyes?", 1.0), ("He had blue eyes, right?", 1.0),
          ("Can you hear me?", 1.0), ("Is he there?", 1.0), (Q, 0.9)]


def others_mode():
    eng = T.Engines(2)
    res = {}
    for text, sp in OTHERS:
        for tape in (1.35, 1.0):
            key = "%s|%.1f|t%s" % (text, sp, tape)
            try:
                c = T.speak_sentence(eng, text, N.spoken_text(text), "am_adam", sp, tape, lift=3.5)
            except SystemExit as e:
                res[key] = {"refused": str(e)}
                print(key, "REFUSED", e)
                continue
            except Exception as e:  # noqa
                res[key] = {"crashed": repr(e)}
                print(key, "CRASHED", repr(e))
                continue
            L = c["lift"]
            x, sr = c["clip"], c["sr"]
            xp = c["clip_plain"]
            k = c["tape"]
            rs, ev, cr = T.to_clip(c, L["rise_start"]), T.to_clip(c, L["end_of_voicing"]), T.to_clip(c, L["creak_from"])
            t, f = praat_f0(x, sr, 60 * k, 500 * k)
            m = (t >= rs) & (t <= ev)
            fs = f[m]
            u = (t[m] - rs) / (ev - rs)
            tgt = L["start_hz"] * k * 2 ** (3.5 * T.lift_shape(u) / 12.0)
            ok = fs > 0
            err = 12 * np.log2(fs[ok] / tgt[ok]) if ok.any() else np.array([np.nan])
            s = 12 * np.log2(fs[ok]) if ok.any() else np.array([0.0])
            sg = 12 * np.log2(tgt[ok]) if ok.any() else np.array([0.0])
            steps = np.diff(s) - np.diff(sg) if len(s) > 1 else np.array([0.0])
            tp, fp = praat_f0(xp, sr, 60 * k, 500 * k)
            mp = (tp >= rs) & (tp <= ev) & (fp > 0)
            row = {"same_length": len(x) == len(xp), "span_ms_delivered": round(1000 * (ev - rs), 1),
                   "creak_in_span_ms": round(1000 * max(0.0, ev - cr), 1), "start_hz": round(L["start_hz"] * k, 1),
                   "end_hz_target": round(L["end_hz"] * k, 1),
                   "voiced_share": round(float(ok.mean()), 3) if len(ok) else None,
                   "end_hz_measured": round(float(np.median(fs[ok][-6:])), 1) if ok.any() else None,
                   "err_median_st": round(float(np.median(err)), 2), "err_max_abs_st": round(float(np.max(np.abs(err))), 2),
                   "max_excess_step_st_2p5ms": round(float(np.max(np.abs(steps))), 2),
                   "plain_voiced_share": round(float(mp.sum() / max(1, m.sum())), 3),
                   "word": N.words_of(text)[L["word"]]}
            res[key] = row
            print(key, json.dumps(row))
    json.dump(res, open(os.path.join(OUT, "check_narrate_lift_edge_others.json"), "w"), indent=1)


def cli_mode():
    T.OUT_TEST = os.path.join(OUT, "check_narrate_lift_cli")
    cases = [["hello", "--lift-line", "b99=3"], ["hello", "--lift-line", "b23=9"], ["hello", "--lift-line", "b23"],
             ["hello", "--lift-line", "b23=x"], ["hello", "--lift-line", "=3"], ["hello", "--lift-line", "b23=-1"],
             ["hello", "--check", "--lift-line", "b23=3"], ["hello", "--phonemes", "--lift-line", "b23=3"],
             ["hello", "--lift-line", "b23=3:green"], ["hello", "--lift-line", "b23=nan"], ["hello", "--lift-line", "b23=true"]]
    res = {}
    for argv in cases:
        err = io.StringIO()
        code = None
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            try:
                code = T.main(argv)
            except SystemExit as e:
                code = e.code
            except Exception as e:  # noqa
                code = "EXC " + repr(e)
        res[" ".join(argv)] = {"exit": code, "message": err.getvalue().strip().splitlines()[-1:] if err.getvalue() else None}
        print(" ".join(argv), "->", res[" ".join(argv)])
    res["nothing_written"] = not os.path.exists(T.OUT_TEST) or not os.listdir(T.OUT_TEST)
    json.dump(res, open(os.path.join(OUT, "check_narrate_lift_edge_cli.json"), "w"), indent=1)


if __name__ == "__main__":
    {"sha": sha_mode, "others": others_mode, "cli": cli_mode}[sys.argv[1]]()
