"""Independent checker's probe (Six Seconds re-voice): tools/narrate.py's --hear, split into parts so that each fits
the 300 s command limit on a busy machine. Nothing of narration/sixseconds.json is used to hear; it is only compared.

    $TTS tools/check_sixseconds_revoice_hear.py seg 0 16.9         # recognise that part of narration/sixseconds.wav
    $TTS tools/check_sixseconds_revoice_hear.py seg 16.9 36.1      #   (cut inside the pauses after b08 and b18)
    $TTS tools/check_sixseconds_revoice_hear.py seg 36.1 52
    $TTS tools/check_sixseconds_revoice_hear.py report             # merge the parts, locate the script words (hear()'s
                                                                   # own steps), compare with narration/sixseconds.json
Writes only out/test/check_sixseconds_revoice_hear/.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narrate as NR  # noqa: E402

N = NR.N
FILM = "sixseconds"
OUT = os.path.join(NR.ROOT, "out", "test", "check_sixseconds_revoice_hear")
WAV = os.path.join(NR.ROOT, "narration", FILM + ".wav")


def seg(a, b):
    audio = NR.read_audio(WAV, NR.SR)
    i0, i1 = int(a * NR.SR), min(len(audio), int(b * NR.SR))
    eng = NR.Engines(2, timed=False)
    heard = eng.recognise(NR.resample(audio[i0:i1], NR.SR, 16000))
    os.makedirs(OUT, exist_ok=True)
    out = [{"word": w, "start": round(s + a, 3), "end": round(e + a, 3), "p": round(p, 3)} for w, s, e, p in heard]
    with open(os.path.join(OUT, "seg_%s_%s.json" % (a, b)), "w") as f:
        json.dump(out, f, indent=1)
    print("heard %d words in %.1f-%.1f s: %s" % (len(out), a, b, " ".join(h["word"] for h in out)))


def report():
    parts = sorted(fn for fn in os.listdir(OUT) if fn.startswith("seg_"))
    heard = []
    for fn in sorted(parts, key=lambda n: float(n.split("_")[1])):
        heard += [(h["word"], h["start"], h["end"], h["p"]) for h in json.load(open(os.path.join(OUT, fn)))]
    audio = NR.read_audio(WAV, NR.SR)
    norm = N.normalise(N.read_spec(FILM))
    words = [w for line in norm["lines"] for w in N.words_of(line["text"])]
    runs = NR.sound_runs(audio, rel_db=NR.CLEAR_DB)
    lo, hi = runs[0][0], runs[-1][1]
    ht = NR.from_recognition(words, heard, lo, hi)
    snapped, on_sound, _p, _g = NR.snap_to_sound([[a, b] for a, b, _k in ht], runs,
                                                 punctuated=NR.punctuated_words(words))
    fixed, _spread = NR.repair(snapped, words, lo, hi)
    js = json.load(open(os.path.join(NR.ROOT, "narration", FILM + ".json")))
    jw = js["words"]
    kinds = {}
    rows = []
    for i, (w, t, k) in enumerate(zip(words, fixed, ht)):
        kinds[k[2]] = kinds.get(k[2], 0) + 1
        d = (t[0] - jw[i]["start"]) * 24.0
        rows.append((i, w, k[2], round(t[0], 3), round(jw[i]["start"], 3), round(d, 2)))
    print("transcript:", " ".join(h[0] for h in heard))
    print("script words %d, json words %d, kinds %s" % (len(words), len(jw), kinds))
    print("json text == script:", [x["text"] for x in jw] == words)
    for r in rows:
        if r[2] != "exact" or abs(r[5]) > 2:
            print("  %3d %-12s %-10s heard %.3f json %.3f  %+.2f frames" % r)
    ds = sorted(abs(r[5]) for r in rows)
    print("median |heard - json| %.2f frames, within 2 frames %d of %d"
          % (ds[len(ds) // 2], sum(d <= 2 for d in ds), len(ds)))
    with open(os.path.join(OUT, "report.json"), "w") as f:
        json.dump({"kinds": kinds, "rows": rows, "transcript": [h[0] for h in heard]}, f, indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "seg":
        seg(float(sys.argv[2]), float(sys.argv[3]))
    else:
        report()
