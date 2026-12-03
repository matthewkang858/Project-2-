"""Review probe (sound lens): do "Wheat." and "Tan." SOUND as written? Run in the TTS interpreter:

    $TTS tools/check_lavachicken_review_sync_phon.py

1. Formants (praat via parselmouth) of the vowel of every word with /iː/ and /eɪ/ in the committed narration wav
   (narration/lavachicken.wav, the delivered voice), F1/F2 at 25 / 50 / 75 % of the voiced part of the word: does the
   vowel of "Wheat" sit with the /iː/ words (seeds, ceiling, see, eating, even, mee) or glide like /eɪ/ (laying,
   gave, name, face, amazing, straight, Okay)?
2. The recogniser (faster-whisper small.en, the narrator's own) on clips cut from the wav: each one-word sentence
   alone (0.3 s of silence around it), and with the sentence before it, with no prompt; prints what it hears.
3. The tail of "Tan.": the energy of the last 150 ms in 10 ms frames (a released d?).
Changes nothing; writes nothing but out/test/check_lavachicken_review_sync_phon.json.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WAV = os.path.join(ROOT, "narration", "lavachicken.wav")
JS = os.path.join(ROOT, "narration", "lavachicken.json")
MODELS = os.environ.get(
    "MC_TTS_MODELS", "/tmp/claude-0/-home-user-Project-2-/be90bb9d-3fc7-572c-941a-ff79c8b6ef48/scratchpad/tts_models")

IY = ["seeds", "ceiling", "see", "eating", "even", "me", "Wheat"]
EY = ["laying", "gave", "name", "face", "amazing", "straight", "Okay", "always"]


def formants(snd, t0, t1):
    import parselmouth
    from parselmouth.praat import call

    part = snd.extract_part(from_time=t0, to_time=t1, preserve_times=True)
    # the voice is played 1.35 x fast: formants 1.35 x higher than the male default; ceiling 5000 * 1.35
    f = part.to_formant_burg(time_step=0.005, max_number_of_formants=5, maximum_formant=6750, window_length=0.02)
    pitch = part.to_pitch(time_step=0.005, pitch_floor=90, pitch_ceiling=500)
    ts = [t for t in np.arange(t0, t1, 0.005) if pitch.get_value_at_time(t) == pitch.get_value_at_time(t)]
    if len(ts) < 4:
        return None
    a, b = ts[0], ts[-1]
    out = []
    for q in (0.25, 0.5, 0.75):
        t = a + q * (b - a)
        out.append((round(f.get_value_at_time(1, t)), round(f.get_value_at_time(2, t))))
    return {"voiced": (round(a, 3), round(b, 3)), "F1F2_25_50_75": out}


def main():
    import parselmouth

    d = json.load(open(JS))
    words = d["words"]
    audio, sr = sf.read(WAV, dtype="float32")
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    snd = parselmouth.Sound(audio.astype(np.float64), sampling_frequency=sr)
    res = {"formants": {}, "heard": {}}
    print("1. FORMANTS (Hz) at 25 / 50 / 75 %% of the voiced part (wav at %d Hz)" % sr)
    for group, names in (("iy", IY), ("ey", EY)):
        for w in words:
            key = w["caption"].strip(".,!?\"").rstrip("'")
            if key in names or key.lower() in [n.lower() for n in names]:
                r = formants(snd, w["start"], w["end"])
                res["formants"]["%s %s %.2f" % (group, key, w["start"])] = r
                print("  %-3s %-10s %6.2f-%6.2f  %s" % (group, key, w["start"], w["end"], r and r["F1F2_25_50_75"]))
    # 2. the recogniser on clips
    from faster_whisper import WhisperModel

    m = WhisperModel("small.en", device="cpu", compute_type="int8", download_root=MODELS, cpu_threads=2,
                     local_files_only=True)
    sents = d["sentences"]

    def clip(t0, t1):
        a = audio[max(0, int(t0 * sr)):int(t1 * sr)]
        pad = np.zeros(int(0.3 * sr), dtype=np.float32)
        x = np.concatenate([pad, a, pad])
        if sr != 16000:
            n = int(len(x) * 16000 / sr)
            x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
        return x

    def hear(x, prompt=None):
        segs, _ = m.transcribe(x, language="en", beam_size=5, initial_prompt=prompt, condition_on_previous_text=False,
                               vad_filter=False)
        return " ".join(s.text.strip() for s in segs)

    print("\n2. THE RECOGNISER on clips of the wav")
    sk = [k for k in ("start", "t0", "begin") if k in sents[0]]
    for i, s in enumerate(sents):
        text = s.get("text", "")
        if text.strip(".") not in ("Wheat", "A barn", "Tan", "Smaller", "Technically", "Lava chicken"):
            continue
        ws = [w for w in words if w["sentence"] == i]
        t0, t1 = ws[0]["start"] - 0.02, ws[-1]["end"] + 0.06
        alone = hear(clip(t0, t1))
        prev = [w for w in words if w["sentence"] == i - 1]
        with_prev = hear(clip(prev[0]["start"] - 0.02, t1))
        res["heard"][text] = {"alone": alone, "with_previous_sentence": with_prev}
        print("  %-16s alone: %-24r with the sentence before: %r" % (text, alone, with_prev))
    # 3. the tail of Tan.
    tan = [w for w in words if w["caption"].strip(".") == "Tan"][0]
    a, b = int(tan["start"] * sr), int((tan["end"] + 0.06) * sr)
    seg = audio[a:b]
    f10 = int(0.01 * sr)
    env = [20 * np.log10(np.sqrt(np.mean(seg[i:i + f10] ** 2)) + 1e-9) for i in range(0, len(seg) - f10, f10)]
    print("\n3. 'Tan.' %.3f-%.3f s: 10 ms RMS dBFS: %s" % (tan["start"], tan["end"], " ".join("%.0f" % e for e in env)))
    # spectral centroid per 10 ms over the last 120 ms (a d release = a broadband burst after the nasal)
    cents = []
    for i in range(max(0, len(seg) - 12 * f10), len(seg) - f10, f10):
        x = seg[i:i + f10] * np.hanning(f10)
        sp = np.abs(np.fft.rfft(x))
        fr = np.fft.rfftfreq(f10, 1.0 / sr)
        cents.append(int((sp * fr).sum() / max(sp.sum(), 1e-12)))
    print("   spectral centroid (Hz) of the last 120 ms per 10 ms: %s" % cents)
    res["tan_env"] = env
    with open(os.path.join(ROOT, "out", "test", "check_lavachicken_review_sync_phon.json"), "w") as f:
        json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
