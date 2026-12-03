"""Review probe (sound lens, round 2): voice over music on every word's own span, Lava Chicken against the delivered
films of the series (the standard of finish).

    $BPY -m tools.check_lavachicken_review_sync_r2words

For each (film, music mp4): the stems as tools.narration_sync recovers them (the narration wav at its least-squares
gain per channel = voice, mix - voice = music), K-weighted flat and with the phone bass cut (engine.post.k_weighted);
per word (narration json start .. end, at least 50 ms) the voice level, the music level and voice minus music.
Prints the 8 lowest words of each film (phone weighting) and how many words fall under 6 dB and under 9 dB.
Writes out/test/check_lavachicken_review_sync_r2words.json. Changes nothing.
"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from engine import narration, post                                     # noqa: E402
from tools import narration_sync as S                                  # noqa: E402

SR = 48000
FILMS = [("lavachicken", "out/preview/music/lavachicken_360x640_8spp_music.mp4"),
         ("hello", "out/music/hello_music.mp4"),
         ("legday", "out/music/legday_music.mp4")]


def db(e):
    return 10 * np.log10(e + 1e-20)


def main():
    out = {}
    for film, mp4 in FILMS:
        nar = narration.load(film)
        mix = S.decode_audio(os.path.join(ROOT, mp4), SR, 2).astype(np.float64)
        v = post.decode_audio(nar.wav, ["aresample=48000"], channels=1)[:, 0].astype(np.float64)
        n = min(len(v), len(mix))
        v = np.pad(v[:n], (0, len(mix) - n))
        vv = float(np.dot(v, v))
        gl, gr = float(np.dot(mix[:, 0], v)) / vv, float(np.dot(mix[:, 1], v)) / vv
        voice = np.stack([v * gl, v * gr], axis=1)
        music = mix - voice
        rows = []
        for phone in (False, True):
            kv, km = post.k_weighted(voice, SR, phone=phone), post.k_weighted(music, SR, phone=phone)
            for i, w in enumerate(nar.words):
                a, b = int(w.start * SR), int(max(w.end, w.start + 0.05) * SR)
                ev, em = np.mean(kv[a:b] ** 2), np.mean(km[a:b] ** 2)
                if not phone:
                    rows.append({"word": w.text, "start": round(w.start, 3), "frame": w.frame,
                                 "voice_db": round(float(db(ev)), 1), "music_db": round(float(db(em)), 1),
                                 "flat": round(float(db(ev) - db(em)), 1)})
                else:
                    rows[i]["phone"] = round(float(db(ev) - db(em)), 1)
        rows.sort(key=lambda r: r["phone"])
        under6 = sum(r["phone"] < 6 for r in rows)
        under9 = sum(r["phone"] < 9 for r in rows)
        med_music = float(np.median([r["music_db"] for r in rows]))
        print("%s (%s): %d words; phone under 6 dB: %d, under 9 dB: %d; median music on words %.1f"
              % (film, mp4, len(rows), under6, under9, med_music))
        for r in rows[:8]:
            print("   %-12s %7.3f s f%4d  voice %6.1f  music %6.1f  flat %5.1f  phone %5.1f"
                  % (r["word"], r["start"], r["frame"], r["voice_db"], r["music_db"], r["flat"], r["phone"]))
        out[film] = {"under6": under6, "under9": under9, "lowest": rows[:12]}
    with open(os.path.join(ROOT, "out", "test", "check_lavachicken_review_sync_r2words.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
