"""Checker probe (question lift): hello_question_choices.mp3 holds the six candidates in the stated order (matched on
the edit region, where alone they differ) and at the stated offsets.

    $TTS tools/check_narrate_lift_mp3.py
"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa
import soundfile as sf  # noqa

T = os.path.join(ROOT, "out", "test")
p = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(T, "hello_question_choices.mp3"), "-f", "f32le", "-ac", "1", "-ar", "48000", "-"], capture_output=True)
m = np.frombuffer(p.stdout, dtype="<f4").astype(np.float64)
names = ["lift0", "eyes2", "eyes3p5", "eyes5", "blue3p5", "blue5p2"]
W = {n: sf.read(os.path.join(T, "hello_question_%s.wav" % n), dtype="float64")[0] for n in names}
sr = 48000
starts = [0.0, 8.38, 16.75, 25.12, 33.50, 41.88]
out = {"mp3_seconds": round(len(m) / sr, 3)}
a, b = int(5.30 * sr), int(5.80 * sr)
for slot, (st, expect) in enumerate(zip(starts, names)):
    # find the slot's exact offset by cross-correlating the whole lift0 against the mp3 near the stated start
    ref = W["lift0"][: int(5.0 * sr)]
    s0 = int(st * sr)
    best, lag = -1, 0
    for d in range(-3000, 3000, 8):
        seg = m[s0 + d:s0 + d + len(ref)]
        if len(seg) < len(ref) or s0 + d < 0:
            continue
        c = float(np.dot(seg, ref) / (np.linalg.norm(seg) * np.linalg.norm(ref) + 1e-12))
        if c > best:
            best, lag = c, d
    off = s0 + lag
    seg = m[off + a:off + b]
    scores = {n: round(float(np.dot(seg, W[n][a:b]) / (np.linalg.norm(seg) * np.linalg.norm(W[n][a:b]) + 1e-12)), 4) for n in names}
    got = max(scores, key=scores.get)
    out[str(slot + 1)] = {"stated": expect, "matched": got, "ok": got == expect, "offset_s": round(off / sr, 4), "scores": scores}
    print(slot + 1, out[str(slot + 1)])
json.dump(out, open(os.path.join(T, "check_narrate_lift_mp3.json"), "w"), indent=1)
