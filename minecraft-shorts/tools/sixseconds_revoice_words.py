"""Six Seconds re-voiced: LISTENING VARIANTS of the sentences whose words the recogniser heard otherwise in the client's
narrator (am_adam, tape speed 1.35): "ender" (heard "into"), "hid" (heard "hit") and "different bastion, same boots"
(heard "bastions"). Each variant is a scratch film 'ssword_<name>' in out/test/sixseconds_revoice/ holding the three
sentences as films/sixseconds.py speaks them, with a respelling ("say": the voice's word, the caption keeps the
script's) or none. TTS interpreter; nothing is written under narration/ or films/.

    $TTS tools/sixseconds_revoice_words.py speak [NAME ...]   # speak and hear the variants (resumable: stops starting
                                                              #   new work after 200 s; run again until "all spoken")
    $TTS tools/sixseconds_revoice_words.py table [NAME ...]   # what the recogniser heard in each, word by word, and
                                                              #   each respelled word's length against the plain take

The recogniser (faster-whisper small.en) is a weak proxy for a listener: its own self-test found it misses "ender" even
in the slower voice. A respelling is kept only if the recogniser then hears the script's word AND the phonemes stay the
script word's (tools/narrate.py --phonemes); else the plain take stays.
"""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import narration as N                                    # noqa: E402

DIR = os.path.join(ROOT, "out", "test", "sixseconds_revoice")
LINES = [("b07", "He threw gold, and they threw back ender pearls."),
         ("b11", "New world, different bastion, same boots."),
         ("b13", "He hid on a pillar and threw gold at me.")]
VARIANTS = {
    "plain": {},
    "ender_cap": {"ender": "Ender"},
    "ender_eh": {"ender": "ehnder"},
    "ender_hy": {"ender": "end-er"},
    "hid_dd": {"hid": "hidd"},
    "hid_hy": {"hid": "hih-d"},
}


def spec_of(say):
    """The scratch NARRATION of a variant: the three sentences with a second between them."""
    lines = [{"text": t, "id": i, "pause": 1.0} for i, t in LINES]
    spec = {"voice": "am_adam", "tape_speed": 1.35, "lead": 0.3, "tail": 1.0, "lines": lines}
    if say:
        spec["say"] = dict(say)
    return spec


def redirect():
    os.makedirs(DIR, exist_ok=True)
    N.NARRATION_DIR = DIR
    specs = {"ssword_" + k: spec_of(v) for k, v in VARIANTS.items()}
    N.read_spec = lambda name: specs[N.film_name(name)]
    return specs


def speak(names, budget=200.0):
    from tools import narrate as T

    redirect()
    eng = T.Engines(2)
    t0 = time.time()
    left = []
    for name in names:
        film = "ssword_" + name
        heard = os.path.join(DIR, "heard_%s.json" % name)
        if os.path.exists(heard) and os.path.exists(N.json_path(film)):
            try:
                N.load(film, N.read_spec(film))
                continue
            except N.NarrationError:
                pass
        if time.time() - t0 > budget:
            left.append(name)
            continue
        T.narrate(film, eng)
        out = T.hear(eng, N.wav_path(film), film)
        with open(heard, "w") as f:
            json.dump(out, f, indent=1)
    print("[sswords] %s" % ("all spoken" if not left else "NOT finished, run again for: " + " ".join(left)))
    return 0 if not left else 4


def table(names):
    redirect()
    plain = json.load(open(N.json_path("ssword_plain")))
    lengths = {w["text"].strip(".,").lower(): w["end"] - w["start"] for w in plain["words"]}
    for name in names:
        path = os.path.join(DIR, "heard_%s.json" % name)
        if not os.path.exists(path):
            print("%-10s (not spoken)" % name)
            continue
        h = json.load(open(path))
        js = json.load(open(N.json_path("ssword_" + name)))
        heard = " ".join(w["word"] for w in h["heard"])
        off = [w["text"] + "(" + w["kind"] + ")" for w in h["words"] if w["kind"] != "exact"]
        say = VARIANTS[name]
        lens = ["%s %d ms (plain %d)" % (k, 1000 * (w["end"] - w["start"]), 1000 * lengths.get(k, 0))
                for k in say for w in js["words"] if w["text"].strip(".,").lower() == k]
        print("%-10s say %-22s heard: %s" % (name, json.dumps(say), heard))
        print("%-10s not exact: %s; %s" % ("", ", ".join(off) or "none", "; ".join(lens)))
    return 0


def main(argv):
    cmd = argv[0] if argv else "table"
    names = argv[1:] or list(VARIANTS)
    return speak(names) if cmd == "speak" else table(names)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
