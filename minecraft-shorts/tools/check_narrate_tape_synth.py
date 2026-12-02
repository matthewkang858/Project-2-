"""Independent check: is the narrator's raw am_adam the same voice take as the approved sample's source? ($TTS)
Speaks the five approved sentences with the narrator's engine (timed model, 2 threads) and with kokoro-onnx's
plain create() as gen.py did, compares both with voicetest/am_adam.wav, then the fast path (speak_sentence with
tape 1.35, un-levelled) with the approved file. -> out/test/check_narrate_tape_synth.json"""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_narrate_tape_sound as S
import narrate as T
from engine import narration as N

TEXT = ["In this town, the player used to protect us.", "He fought every zombie that knocked on our door.",
        "When he slept, the night just ended.", "Every morning he crouched at me, twice.", "That meant hello."]
src, srs = S.read(S.SOURCE)
app, sra = S.read(S.APPROVED)
z = (src == 0).astype(np.int8)
# exact-zero gaps of 0.30 s after each sentence
edges = np.flatnonzero(np.diff(np.concatenate([[0], z, [0]])))
runs = [(a, b) for a, b in zip(edges[::2], edges[1::2]) if b - a >= int(0.29 * srs)]
bounds, prev = [], 0
for a, b in runs[:5]:
    bounds.append((prev, a)); prev = b
eng = T.Engines(2)
from kokoro_onnx import Kokoro
plain = Kokoro(os.path.join(T.MODELS, T.KOKORO_ONNX), os.path.join(T.MODELS, T.KOKORO_VOICES))
rows = []
for t, (a, b) in zip(TEXT, bounds):
    ref = src[a:b]
    raw, _ = eng.speak(N.spoken_text(t), "am_adam", 1.0)
    p, _sr = plain.create(t, voice="am_adam", speed=1.0, lang="en-us")
    p2, _sr = plain.create(t, voice="am_adam", speed=1.0, lang="en-us")
    c = T.speak_sentence(eng, t, N.spoken_text(t), "am_adam", 1.0, 1.35)
    aseg = app[int(a * sra / (srs * 1.35)):int(b * sra / (srs * 1.35))]
    r_eng = S.best_align(np.asarray(raw, float), ref)
    r_plain = S.best_align(np.asarray(p, float), ref)
    r_rep = S.best_align(np.asarray(p, float), np.asarray(p2, float))
    r_eng_plain = S.best_align(np.asarray(raw, float), np.asarray(p, float))
    r_fast = S.best_align(aseg, c["clip"])
    # the fast clip against ffmpeg on the narrator's OWN raw take (resampler alone)
    import subprocess, tempfile, soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        sf.write(os.path.join(d, "r.wav"), np.asarray(raw, np.float32), 24000, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "r.wav"), "-af", "asetrate=32400,aresample=48000",
                        "-c:a", "pcm_f32le", os.path.join(d, "f.wav")], check=True)
        ff, _ = S.read(os.path.join(d, "f.wav"))
    mine = T.tape_speed_up(np.asarray(raw, float), 1.35)
    r_res = S.best_align(ff, mine)
    rows.append({"text": t,
                 "narrator_raw_vs_source_1x": {"lag": r_eng[0], "corr": round(r_eng[1], 6), "residual_db": round(r_eng[2], 1)},
                 "plain_create_vs_source_1x": {"lag": r_plain[0], "corr": round(r_plain[1], 6), "residual_db": round(r_plain[2], 1)},
                 "plain_create_twice": {"corr": round(r_rep[1], 6), "residual_db": round(r_rep[2], 1)},
                 "narrator_raw_vs_plain_create": {"corr": round(r_eng_plain[1], 6), "residual_db": round(r_eng_plain[2], 1)},
                 "fast_clip_vs_approved": {"corr": round(r_fast[1], 6), "residual_db": round(r_fast[2], 1)},
                 "tape_speed_up_vs_ffmpeg_on_same_take": {"lag": r_res[0], "corr": round(r_res[1], 7), "residual_db": round(r_res[2], 1),
                                                          "len_mine": len(mine), "len_ffmpeg": len(ff)}})
json.dump(rows, open(os.path.join(ROOT, "out/test/check_narrate_tape_synth.json"), "w"), indent=1)
print(json.dumps(rows, indent=1))
