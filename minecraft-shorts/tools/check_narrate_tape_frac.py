"""Independent check ($TTS): the fast clip of each approved sentence against the approved file, aligned to a
FRACTION of a sample (the approved file's 48 kHz grid sits at another phase of each sentence than the narrator's).
-> out/test/check_narrate_tape_frac.json"""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_narrate_tape_sound as S
import narrate as T
from engine import narration as N
TEXT = ["In this town, the player used to protect us.", "He fought every zombie that knocked on our door.",
        "When he slept, the night just ended.", "Every morning he crouched at me, twice.", "That meant hello."]
src, srs = S.read(S.SOURCE); app, sra = S.read(S.APPROVED)
hel, _ = S.read(S.HELLO_WAV); d = json.load(open(S.HELLO_JSON))
z = (src == 0).astype(np.int8)
edges = np.flatnonzero(np.diff(np.concatenate([[0], z, [0]])))
runs = [(a, b) for a, b in zip(edges[::2], edges[1::2]) if b - a >= int(0.29 * srs)]
bounds, prev = [], 0
for a, b in runs[:5]:
    bounds.append((prev, a)); prev = b

def frac_align(a, b):
    lag, r0, _, _ = S.best_align(a, b)
    n = 1
    while n < len(b) + 64: n *= 2
    B = np.fft.rfft(b, n); f = np.fft.rfftfreq(n)
    best = None
    for dd in np.arange(-1.0, 1.0001, 0.01):
        bs = np.fft.irfft(B * np.exp(-2j * np.pi * f * dd), n)[:len(b)]
        lo = max(0, lag); sa = a[lo:lo + len(bs) - max(0, -lag)]; sb = bs[max(0, -lag):max(0, -lag) + len(sa)]
        m = slice(64, len(sa) - 64)
        r = float(np.corrcoef(sa[m], sb[m])[0, 1])
        if best is None or r > best[1]:
            g = float(np.dot(sa[m], sb[m]) / np.dot(sb[m], sb[m]))
            best = (round(float(dd), 2), r, float(10 * np.log10(np.sum((sa[m] - g * sb[m]) ** 2) / np.sum(sa[m] ** 2))))
    return {"lag": lag, "integer_corr": round(r0, 5), "frac_shift_samples": best[0], "corr": round(best[1], 7),
            "residual_db": round(best[2], 1)}

eng = T.Engines(2)
rows = []
for i, (t, (a, b)) in enumerate(zip(TEXT, bounds)):
    c = T.speak_sentence(eng, t, N.spoken_text(t), "am_adam", 1.0, 1.35)
    aseg = app[int(a * sra / (srs * 1.35)):int(b * sra / (srs * 1.35))]
    s = d["sentences"][i]
    h = hel[int((s["start"] - 0.03) * 48000):int((s["end"] + 0.07) * 48000)]
    rows.append({"text": t, "fast_clip_unlevelled_vs_approved": frac_align(aseg, c["clip"]),
                 "delivered_hello_vs_approved": frac_align(aseg, h),
                 "delivered_hello_vs_fast_clip": frac_align(h, c["clip"])})
json.dump(rows, open(os.path.join(ROOT, "out/test/check_narrate_tape_frac.json"), "w"), indent=1)
print(json.dumps(rows, indent=1))
