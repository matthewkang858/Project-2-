"""Checker probe (question lift): is the recogniser's "Wait." / "Wait," stable for the candidates? Three resampling
paths to 16 kHz (the narrator's hear(): 48 -> 24 -> 16 kHz; an FFT brick-wall 48 -> 16; ffmpeg's aresample), beam 5,
on the candidates and on the last 8 s of the whole-film copy (lifted) and narration/hello.wav (read only).

    $TTS tools/check_narrate_lift_recog2.py
"""
import json, os, subprocess, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa
import soundfile as sf  # noqa
from tools import narrate as T  # noqa
from tools import check_narrate_lift_audio as A  # noqa

eng = T.Engines(2)


def paths(path, t0=None, t1=None):
    x, sr = sf.read(path, dtype="float64")
    a = x if t0 is None else x[int(t0 * sr):int(t1 * sr)]
    out = {}
    tmp = os.path.join(ROOT, "out", "test", "check_narrate_lift_recog2_tmp.wav")
    sf.write(tmp, a, sr, subtype="PCM_16")
    a24 = T.read_audio(tmp, T.SR)
    out["hear_48_24_16"] = T.resample(a24, T.SR, 16000)
    out["fft_48_16"] = A.to16k(a, sr)
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", tmp, "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    out["ffmpeg_48_16"] = np.frombuffer(p.stdout, dtype="<f4").astype(np.float64)
    os.remove(tmp)
    return out


res = {}
items = [("cand_" + n, os.path.join(ROOT, "out", "test", "hello_question_%s.wav" % n), None, None) for n in A.CANDS]
lj = json.load(open(os.path.join(ROOT, "out", "test", "narrate_hello_am_adam_liftb233p5.json")))
s21 = lj["sentences"][-3]["start"] - 0.3
items += [("film_lifted_ending", os.path.join(ROOT, "out", "test", "narrate_hello_am_adam_liftb233p5.wav"), s21, lj["duration"]),
          ("film_committed_ending", os.path.join(ROOT, "narration", "hello.wav"), s21, lj["duration"])]
for name, path, t0, t1 in items:
    row = {}
    for k, a in paths(path, t0, t1).items():
        heard = eng.recognise(a)
        txt = " ".join(h[0] for h in heard)
        i = txt.find("Wait")
        row[k] = txt[i:i + 6] + " ... " + txt[-6:] if i >= 0 else txt
    res[name] = row
    print(name, row)
json.dump(res, open(os.path.join(ROOT, "out", "test", "check_narrate_lift_recog2.json"), "w"), indent=1)
