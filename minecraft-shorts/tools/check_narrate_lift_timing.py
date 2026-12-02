"""Checker probe (question lift): timing and samples of the candidates and of the whole-film listening copy.

    $TTS tools/check_narrate_lift_timing.py

* each out/test/hello_question/question_<name>.{wav,json} against question_lift0: sample count, every word / sentence
  time, frames, captions (engine.narration Narration.captions / caption_frames), samples that differ and where
* out/test/hello_question_<name>.wav equals the scratch film's wav (sha1)
* out/test/narrate_hello_am_adam_liftb233p5.{wav,json} against narration/hello.{wav,json} (read only)
* loudness / true peak measured with ffmpeg on every wav
"""
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402

from engine import narration as N  # noqa: E402

T = os.path.join(ROOT, "out", "test")
CANDS = ["lift0", "eyes2", "eyes3p5", "eyes5", "blue3p5", "blue5p2"]
OUT = os.path.join(T, "check_narrate_lift_timing.json")


def sha1(p):
    return hashlib.sha1(open(p, "rb").read()).hexdigest()


def ebur(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    tail = p.stderr[p.stderr.rfind("Summary:"):]
    import re
    i = re.search(r"I:\s*(-?[\d.]+)\s*LUFS", tail)
    tp = re.search(r"Peak:\s*(-?[\d.]+)\s*dBFS", tail)
    return float(i.group(1)), float(tp.group(1))


def captions_of(data, fps=24):
    """Captions as the film computes them, from a json dict (via Narration built on that dict)."""
    nar = N.Narration(data, fps) if hasattr(N, "Narration") else None
    caps = nar.captions()
    return [(c[0], round(c[1], 4), round(c[2], 4)) for c in caps], nar.caption_frames(), [s.cut for s in nar.sentences]


def compare(a_data, b_data, a_wav, b_wav):
    xa, sra = sf.read(a_wav, dtype="int16")
    xb, srb = sf.read(b_wav, dtype="int16")
    out = {"sr": [sra, srb], "samples": [len(xa), len(xb)], "same_samples": len(xa) == len(xb),
           "duration": [a_data["duration"], b_data["duration"]], "frames": [a_data["frames"], b_data["frames"]]}
    wa = [(w["text"], w["start"], w["end"], w.get("second"), w["source"]) for w in a_data["words"]]
    wb = [(w["text"], w["start"], w["end"], w.get("second"), w["source"]) for w in b_data["words"]]
    out["words"] = len(wa)
    out["word_times_identical"] = wa == wb
    out["word_times_differ"] = [(x, y) for x, y in zip(wa, wb) if x != y][:5]
    sa = [(s["start"], s["end"], s["first_word"], s["last_word"]) for s in a_data["sentences"]]
    sb = [(s["start"], s["end"], s["first_word"], s["last_word"]) for s in b_data["sentences"]]
    out["sentence_times_identical"] = sa == sb
    for k in ("gain_db", "limiter_ceiling_db", "integrated_lufs", "true_peak_db", "sentence_level_gain_db", "sentence_level_db"):
        out["loudness_" + k] = [a_data["loudness"].get(k), b_data["loudness"].get(k)]
    out["onset_check_same"] = a_data["onset_check"] == b_data["onset_check"]
    out["guarded_same"] = a_data["guarded_words"] == b_data["guarded_words"]
    if len(xa) == len(xb):
        d = np.flatnonzero(xa != xb)
        out["samples_differing"] = int(len(d))
        if len(d):
            out["differ_from_to_s"] = [round(d[0] / float(sra), 4), round(d[-1] / float(sra), 4)]
            out["max_abs_diff"] = int(np.max(np.abs(xa[d].astype(int) - xb[d].astype(int))))
    try:
        ca, fa, cuta = captions_of(a_data)
        cb, fb, cutb = captions_of(b_data)
        out["captions_identical"] = ca == cb
        out["caption_frames_identical"] = fa == fb
        out["cuts_identical"] = cuta == cutb
        out["captions"] = len(ca)
    except Exception as e:  # noqa
        out["captions_error"] = repr(e)
    out["lufs_tp_measured"] = [ebur(a_wav), ebur(b_wav)]
    return out


def main():
    res = {"candidates": {}}
    d = os.path.join(T, "hello_question")
    base = json.load(open(os.path.join(d, "question_lift0.json")))
    for name in CANDS:
        js = os.path.join(d, "question_%s.json" % name)
        data = json.load(open(js))
        wav = os.path.join(d, "question_%s.wav" % name)
        r = compare(data, base, wav, os.path.join(d, "question_lift0.wav"))
        r["copy_equals_scratch"] = sha1(wav) == sha1(os.path.join(T, "hello_question_%s.wav" % name))
        r["wav_sha1_in_json_ok"] = data.get("wav_sha1") == sha1(wav)
        r["lift_json"] = data["sentences"][-1].get("lift")
        r["spec_last_line"] = data["spec"]["lines"][-1]
        res["candidates"][name] = r
        print(name, {k: v for k, v in r.items() if k not in ("spec_last_line",)})
    # whole film
    lj = json.load(open(os.path.join(T, "narrate_hello_am_adam_liftb233p5.json")))
    hj = json.load(open(os.path.join(ROOT, "narration", "hello.json")))
    r = compare(lj, hj, os.path.join(T, "narrate_hello_am_adam_liftb233p5.wav"), os.path.join(ROOT, "narration", "hello.wav"))
    r["lift_json"] = lj["sentences"][-1].get("lift")
    r["hello_json_sha1"] = sha1(os.path.join(ROOT, "narration", "hello.json"))
    r["hello_wav_sha1"] = sha1(os.path.join(ROOT, "narration", "hello.wav"))
    r["hello_json_wav_sha1_field_ok"] = hj["wav_sha1"] == r["hello_wav_sha1"]
    r["spec_hash_copy_vs_committed"] = [lj["spec_hash"], hj["spec_hash"]]
    # the spec of the copy equals the committed spec but for the lift
    sa = json.loads(json.dumps(lj["spec"]))
    sa["lines"][-1].pop("lift", None)
    r["spec_same_but_lift"] = sa == hj["spec"]
    res["whole_film"] = r
    print("whole film", r)
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1, default=str)


if __name__ == "__main__":
    main()
