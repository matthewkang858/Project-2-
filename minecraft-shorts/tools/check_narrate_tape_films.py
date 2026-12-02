"""Independent check ($TTS): the six films' scripts through the NEW path (synthesise + layout of tools/narrate.py
with voice am_adam, tape_speed 1.35), nothing written but this report: lengths, pace, and The Hello's audio against
the scratch out/test/narrate_tape/tape_hello.wav. -> out/test/check_narrate_tape_films.json"""
import json, os, sys, time
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "tools"))
import narrate as T
from engine import narration as N
eng = T.Engines(2)
rep = {}
for film in ["hello", "twoapples", "twentyminutes", "crammys", "legday", "sixseconds"]:
    t = time.time()
    spec = N.read_spec(film)
    norm = N.normalise(dict(spec, voice="am_adam", tape_speed=1.35))
    clips, loud = T.synthesise(eng, norm, log=lambda *_: None)
    audio, spans, duration = T.layout(norm, clips)
    nwords = sum(len(N.words_of(l["text"])) for l in norm["lines"])
    speech = sum(b - a for a, b in spans)
    pauses = [l["pause"] for l in norm["lines"][:-1]]
    row = {"duration_s": round(duration, 3), "frames": int(round(duration * 24)), "words": nwords,
           "words_per_s_speaking": round(nwords / speech, 3), "words_per_s_overall": round(nwords / (spans[-1][1] - spans[0][0]), 3),
           "mean_pause_s": round(float(np.mean(pauses)), 3), "tail": norm["tail"],
           "words_for_60s_same_pauses": int(nwords * 60.0 / duration),
           "committed_am_michael_s": json.load(open(N.json_path(film)))["duration"],
           "sr": clips[0]["sr"], "loudness": {k: loud[k] for k in ("gain_db", "max_gain_reduction_db")},
           "seconds": round(time.time() - t, 1)}
    if film == "hello":
        import soundfile as sf
        ref, sr = sf.read(os.path.join(ROOT, "out/test/narrate_tape/tape_hello.wav"), dtype="int16")
        mine = np.round(np.clip(audio, -1, 1) * 32767).astype(np.int64)
        n = min(len(ref), len(mine))
        row["vs_scratch_wav"] = {"len_ref": len(ref), "len_mine": len(mine),
                                 "max_abs_diff_16bit": int(np.abs(mine[:n] - ref[:n].astype(np.int64)).max()),
                                 "share_differing": float(np.mean(mine[:n] != ref[:n]))}
    rep[film] = row
    print(film, row, flush=True)
json.dump(rep, open(os.path.join(ROOT, "out/test/check_narrate_tape_films.json"), "w"), indent=1)
