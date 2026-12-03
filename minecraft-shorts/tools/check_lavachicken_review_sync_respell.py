"""Review probe (sound lens): would a respelling or a slower line make "Wheat." / "Tan." heard as written?

    $TTS tools/check_lavachicken_review_sync_respell.py

Each candidate is spoken exactly as tools/narrate.py speaks a line (Engines.speak -> speak_sentence, am_adam, the
film's tape speed 1.35), then heard by the narrator's own recogniser (small.en): alone (0.3 s of silence around
it) and after the committed sentence before it taken from narration/lavachicken.wav with the committed pause. The
first candidate of each word is the committed line (it must reproduce the committed hearing). Prints the length of
each delivered clip against the committed one (what the pause after it would have to absorb). Writes nothing.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, ROOT)

import narrate as T                                                    # noqa: E402

CANDIDATES = {
    "Wheat.": [("Wheat", 1.0), ("Wheat", 0.9), ("Wheat", 1.1), ("Wheat,", 0.9)],
    "Tan.": [("Tan", 1.0), ("Tan", 0.9)],
    "A barnNEW": [("A barn.", 1.0), ("A barn.", 0.95), ("A barn.", 1.05), ("A barn!", 1.0), ("A barn,", 1.0),
                ("A barn", 1.0), ("A baarn.", 1.0), ("A bahrn.", 1.0), ("A barn...", 1.0)],
    "WheatNEW2": [("Weet.", 1.0), ("Hweet.", 1.0), ("Wheat,", 1.0), ("Wheat.", 1.1), ("Wiyt.", 1.0), ("Wheet!", 0.9),
               ("Weeet.", 0.9), ("Wheat. Wheat.", 1.0)],
    "WheatOLD": [("Wheat.", 1.0), ("Wheat.", 0.9), ("Wheat.", 0.85), ("Wheet.", 1.0), ("Wheeet.", 1.0),
               ("Wheat!", 1.0), ("Wheat...", 1.0), ("Whe-eat.", 1.0)],
    "TanOLD": [("Tan.", 1.0), ("Tan.", 0.9), ("Tann.", 1.0), ("Tan!", 1.0), ("Taan.", 1.0)],
}


def main():
    d = json.load(open(os.path.join(ROOT, "narration", "lavachicken.json")))
    wav, sr = sf.read(os.path.join(ROOT, "narration", "lavachicken.wav"), dtype="float32")
    if wav.ndim > 1:
        wav = wav.mean(axis=1)
    eng = T.Engines(threads=2)
    sents = {s["text"]: s for s in d["sentences"]}

    def to16(x, rate):
        n = int(len(x) * 16000 / rate)
        return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)

    def hear(x16):
        return " ".join(w[0] for w in eng.recognise(x16))

    for target, cands in CANDIDATES.items():
        if (target.endswith("OLD") or target.endswith("NEW") or target.endswith("NEW2")) and "--all" not in sys.argv:
            continue
        target = target.replace("OLD", ".") if target.endswith("OLD") else target
        target = target.replace("..", ".")
        s = sents[target]
        prev = d["sentences"][s["index"] - 1]
        committed_len = s["end"] - s["start"]
        before = wav[int(prev["start"] * sr):int(s["start"] * sr)]       # the sentence before + its committed pause
        print("%s  committed %.3f s (%.3f-%.3f); before it: %r" % (target, committed_len, s["start"], s["end"],
                                                                  prev["text"]))
        for spoken, speed in cands:
            c = T.speak_sentence(eng, target, spoken, "am_adam", speed, tape=1.35)
            clip, csr = c["clip"], c["sr"]
            # level as the committed clip (match RMS of the committed sentence)
            com = wav[int(s["start"] * sr):int(s["end"] * sr)]
            g = np.sqrt(np.mean(com ** 2)) / max(np.sqrt(np.mean(clip ** 2)), 1e-9)
            clip = clip * g
            if csr != sr:
                clip = np.interp(np.linspace(0, len(clip) - 1, int(len(clip) * sr / csr)), np.arange(len(clip)),
                                 clip).astype(np.float32)
            pad = np.zeros(int(0.3 * sr), dtype=np.float32)
            alone = hear(to16(np.concatenate([pad, clip, pad]), sr))
            ctx = hear(to16(np.concatenate([pad, before, clip, pad]), sr))
            ph = eng.phonemes(spoken, "am_adam")
            # the loudest 10 ms frame of the clip's last 150 ms with > 90 % of its energy above 4 kHz (a hiss)
            f10 = int(0.01 * sr)
            tail = clip[-int(0.15 * sr):]
            hiss = -120.0
            for i in range(0, len(tail) - f10, f10 // 2):
                x = tail[i:i + f10] * np.hanning(f10)
                sp = np.abs(np.fft.rfft(x)) ** 2
                fr = np.fft.rfftfreq(f10, 1.0 / sr)
                if sp[fr > 4000].sum() > 0.9 * sp.sum():
                    hiss = max(hiss, 10 * np.log10(np.mean(tail[i:i + f10] ** 2) + 1e-12))
            ph = "%s  tail hiss %.1f dBFS" % (ph, hiss)
            print("   %-10s speed %.2f  /%s/  %.3f s (%+.3f)   alone: %-18r after '%s': %r"
                  % (spoken, speed, ph, len(clip) / float(sr), len(clip) / float(sr) - committed_len, alone,
                     prev["text"], ctx))


if __name__ == "__main__":
    main()
