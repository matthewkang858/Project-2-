"""The Hello re-voiced: LISTENING VARIANTS of the new ending (the client's "Wait. I thought the player had blue eyes."),
in the client's narrator (am_adam, tape speed 1.35), spoken as scratch films. TTS interpreter; nothing is written
under narration/ or films/.

    $TTS tools/hello_revoice_ending.py speak [NAME ...]   # speak the variants (resumable: stops starting new work
                                                          #   after 200 s; run again until it says "all spoken")
    $TTS tools/hello_revoice_ending.py measure [NAME ...]  # F0 contour over "Wait" and "blue eyes", pace, lengths,
                                                          #   the recogniser's free transcript (with its punctuation)
                                                          #   -> out/test/hello_revoice/ending_table.json
    $TTS tools/hello_revoice_ending.py copy NAME ...       # out/test/hello_ending_<NAME>.wav (for the client)
    $TTS tools/hello_revoice_ending.py film [--hear]       # the same measurements on narration/hello.* (the
                                                          #   committed voice): its ending, F0 and recogniser

Each variant is a scratch film 'revoice_<name>' in out/test/hello_revoice/: lead 0.3 s, "He crouched, once, and he
stayed down." (b21, as the film speaks it), the pause after it (the crouch's silence), "Wait." (or "Wait..."), the
pause after it, the question, a tail of 1.0 s. Kokoro is deterministic and speaks every sentence on its own, so
a pause variant changes no sample of the voice: only the takes differ in what the voice does.

F0 (the pitch contour): YIN (de Cheveigne & Kawahara 2002) on the DELIVERED 48 kHz wav resampled to 16 kHz,
40 ms windows every 5 ms, threshold 0.15, 70-500 Hz, voiced where the frame is within 30 dB of the loudest one and
the dip of the normalised difference is under 0.35. Over a word: its voiced frames between the json's start and
end. Reported in Hz and in semitones against the median F0 of the whole question sentence ("st").
  rise  = median F0 of the last 40 % of the voiced frames of "eyes" minus the median F0 of "blue", in semitones
          (a statement falls: negative; a gentle question lifts: +1 .. +4 st; a cartoon question jumps: over +6)
  end   = the last 40 % of "eyes" against the sentence median, in semitones
"""
import json
import os
import shutil
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import numpy as np                                                   # noqa: E402

from engine import narration as N                                    # noqa: E402

DIR = os.path.join(ROOT, "out", "test", "hello_revoice")
OUT_TEST = os.path.join(ROOT, "out", "test")
B21 = "He crouched, once, and he stayed down."
QUESTION = "I thought the player had blue eyes"

# name -> (what, the spec's parameters): wait = the text of the "Wait" line, q = the question's last mark,
# sp = Kokoro speed of the last two lines, b21 = Kokoro speed of the crouch line, p21 = the pause after it (the
# crouch's silence), pw = the pause after "Wait."
VARIANTS = {
    "old":        dict(old=True, sp=0.9, b21=0.9, p21=1.5),
    "dot_10":     dict(wait="Wait.", q=".", sp=1.0, b21=0.9, p21=1.5, pw=0.6),
    "q_10":       dict(wait="Wait.", q="?", sp=1.0, b21=0.9, p21=1.5, pw=0.6),
    "dot_09":     dict(wait="Wait.", q=".", sp=0.9, b21=0.9, p21=1.5, pw=0.6),
    "q_09":       dict(wait="Wait.", q="?", sp=0.9, b21=0.9, p21=1.5, pw=0.6),
    "dots_q_10":  dict(wait="Wait...", q="?", sp=1.0, b21=0.9, p21=1.5, pw=0.6),
    "dots_q_09":  dict(wait="Wait...", q="?", sp=0.9, b21=0.9, p21=1.5, pw=0.6),
    "dots_dot_09": dict(wait="Wait...", q=".", sp=0.9, b21=0.9, p21=1.5, pw=0.6),
    # the pauses, on the takes of q_09 (no sample of the voice changes): after "Wait." and before it
    "q_09_pw04":  dict(wait="Wait.", q="?", sp=0.9, b21=0.9, p21=1.5, pw=0.4),
    "q_09_pw07":  dict(wait="Wait.", q="?", sp=0.9, b21=0.9, p21=1.5, pw=0.7),
    "q_09_pw08":  dict(wait="Wait.", q="?", sp=0.9, b21=0.9, p21=1.5, pw=0.8),
    "q_09_pw09":  dict(wait="Wait.", q="?", sp=0.9, b21=0.9, p21=1.5, pw=0.9),
    "q_09_p18":   dict(wait="Wait.", q="?", sp=0.9, b21=0.9, p21=1.8, pw=0.6),
}


def spec_of(v):
    """The scratch NARRATION of a variant."""
    lines = [{"text": B21, "id": "b21", "pause": v["p21"], "speed": v["b21"]}]
    if v.get("old"):
        lines.append({"text": "The player had blue eyes.", "id": "b22", "speed": v["sp"]})
    else:
        lines.append({"text": v["wait"], "id": "b22", "pause": v["pw"], "speed": v["sp"]})
        lines.append({"text": QUESTION + v["q"], "id": "b23", "speed": v["sp"]})
    return {"voice": "am_adam", "tape_speed": 1.35, "lead": 0.3, "tail": 1.0, "lines": lines}


def add_variant(name, **kw):
    """A further variant made from the command line: NAME=base:key=value,... (e.g. q_09_pw04=q_09:pw=0.4)."""
    VARIANTS[name] = dict(VARIANTS[kw.pop("base")], **kw)


def redirect():
    os.makedirs(DIR, exist_ok=True)
    N.NARRATION_DIR = DIR
    specs = {"revoice_" + k: spec_of(v) for k, v in VARIANTS.items()}
    N.read_spec = lambda name: specs[N.film_name(name)]
    return specs


def parse_names(args):
    names = []
    for a in args:
        if "=" in a.split(":")[0] and ":" in a:                       # NAME=base:key=value,key=value
            name, rest = a.split("=", 1)
            base, _, kv = rest.partition(":")
            kw = {"base": base}
            for pair in filter(None, kv.split(",")):
                k, val = pair.split("=")
                kw[k] = val if k in ("wait", "q") else float(val)
            add_variant(name, **kw)
            names.append(name)
        else:
            names.append(a)
    return names or list(VARIANTS)


# ---------------------------------------------------------------------------------------------------------------
# F0
# ---------------------------------------------------------------------------------------------------------------

def yin(x, sr, hop=0.005, win=0.040, fmin=70.0, fmax=500.0, thresh=0.15, voiced_db=-30.0, max_dip=0.35):
    """[(t, f0 or 0.0)] every `hop` seconds (t = the window's centre)."""
    x = np.asarray(x, dtype=np.float64)
    n, h = int(win * sr), int(hop * sr)
    tmin, tmax = int(sr / fmax), int(sr / fmin) + 2
    L = n + tmax
    starts = list(range(0, max(0, len(x) - L), h))
    if not starts:
        return []
    rms = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in starts])
    floor = rms.max() * 10 ** (voiced_db / 20.0)
    nfft = 1 << int(np.ceil(np.log2(2 * L)))
    out = []
    for i, r in zip(starts, rms):
        t = (i + n / 2.0) / sr
        if r < floor:
            out.append((t, 0.0))
            continue
        seg = x[i:i + L]
        a = seg[:n]
        # r(tau) = sum_j a[j] seg[j + tau]
        acf = np.fft.irfft(np.conj(np.fft.rfft(a, nfft)) * np.fft.rfft(seg, nfft), nfft)[:tmax + 1]
        sq = np.concatenate([[0.0], np.cumsum(seg ** 2)])
        e0 = sq[n] - sq[0]
        et = np.array([sq[tau + n] - sq[tau] for tau in range(tmax + 1)])
        d = e0 + et - 2.0 * acf
        d[0] = 0.0
        cm = np.ones_like(d)
        cs = np.cumsum(d[1:])
        cm[1:] = d[1:] * np.arange(1, tmax + 1) / np.maximum(cs, 1e-12)
        tau = None
        for k in range(tmin, tmax):
            if cm[k] < thresh:
                while k + 1 < tmax and cm[k + 1] < cm[k]:
                    k += 1
                tau = k
                break
        if tau is None:
            k = tmin + int(np.argmin(cm[tmin:tmax]))
            if cm[k] > max_dip:
                out.append((t, 0.0))
                continue
            tau = k
        if 1 <= tau < tmax:
            a0, b0, c0 = cm[tau - 1], cm[tau], cm[tau + 1]
            den = a0 - 2 * b0 + c0
            frac = 0.5 * (a0 - c0) / den if abs(den) > 1e-12 else 0.0
            tau = tau + float(np.clip(frac, -1, 1))
        out.append((t, sr / tau))
    return out


def shs(x, sr, hop=0.005, win=0.032, fmin=90.0, fmax=420.0, nh=6, voiced_db=-35.0):
    """Subharmonic summation (Hermes 1988) on a log spectrum, [(t, f0 or 0.0)]: follows the quick rise-fall of a
    short accented vowel that YIN's 40 ms window loses. A frame whose best candidate does not stand 1.25 x over the
    mean score is unpitched (0.0): the voice's creak and the frication of the final z."""
    x = np.asarray(x, dtype=np.float64)
    n, h = int(win * sr), int(hop * sr)
    nfft = 1 << 14
    w = np.hanning(n)
    fr = np.fft.rfftfreq(nfft, 1.0 / sr)
    cands = np.exp(np.linspace(np.log(fmin), np.log(fmax), 400))
    starts = list(range(0, max(0, len(x) - n), h))
    if not starts:
        return []
    rms = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in starts])
    floor = rms.max() * 10 ** (voiced_db / 20.0)
    out = []
    for i, r in zip(starts, rms):
        t = (i + n / 2.0) / sr
        if r < floor:
            out.append((t, 0.0))
            continue
        S = np.abs(np.fft.rfft(x[i:i + n] * w, nfft))
        S = np.log1p(S / (S.max() + 1e-12) * 1000.0)
        score = np.zeros(len(cands))
        for k in range(1, nh + 1):
            score += (0.84 ** (k - 1)) * np.interp(k * cands, fr, S)
        j = int(np.argmax(score))
        out.append((t, float(cands[j]) if score[j] > 1.25 * np.mean(score) else 0.0))
    return out


def st(f, ref):
    return 12.0 * np.log2(f / ref)


def word_f0(track, w):
    return [f for t, f in track if w["start"] <= t <= w["end"] and f > 0]


def contour(vals, k=5):
    """`k` points of a contour: the medians of k equal parts of the voiced frames."""
    if not vals:
        return []
    parts = np.array_split(np.asarray(vals), min(k, len(vals)))
    return [round(float(np.median(p)), 1) for p in parts if len(p)]


def measure_one(wav, data, heard=None):
    """The table row of one spoken narration (its json dict and wav path)."""
    from tools import narrate as T

    audio = T.read_audio(wav, 16000)
    track = yin(audio, 16000)
    words = data["words"]
    sents = data["sentences"]
    last = sents[-1]
    qwords = words[last["first_word"]:last["last_word"] + 1]
    qf = [f for t, f in track if last["start"] <= t <= last["end"] and f > 0]
    ref = float(np.median(qf)) if qf else 0.0
    row = {"sentences": [], "f0_sentence_median_hz": round(ref, 1)}
    for s in sents:
        ws = words[s["first_word"]:s["last_word"] + 1]
        f = [v for t, v in track if s["start"] <= t <= s["end"] and v > 0]
        row["sentences"].append({"text": s["text"], "speed": s["speed"], "start": s["start"], "end": s["end"],
                                 "seconds": round(s["end"] - s["start"], 3), "pause_after": s["pause_after"],
                                 "words_per_second": round(len(ws) / max(s["end"] - s["start"], 1e-6), 2),
                                 "f0_median_hz": round(float(np.median(f)), 1) if f else None})
    blue = next(w for w in qwords if w["caption"].lower() == "blue")
    eyes = next(w for w in qwords if w["caption"].lower() == "eyes")
    fb, fe = word_f0(track, blue), word_f0(track, eyes)
    tail = fe[int(len(fe) * 0.6):] if fe else []
    row["blue_hz"] = contour(fb)
    row["eyes_hz"] = contour(fe)
    row["blue_eyes_st"] = [round(float(st(v, ref)), 1) for v in contour(fb) + contour(fe)]
    row["rise_st"] = round(float(st(np.median(tail), np.median(fb))), 1) if fb and tail else None
    row["end_st"] = round(float(st(np.median(tail), ref)), 1) if tail else None
    row["eyes_peak_st"] = round(float(st(max(fe), np.median(fb))), 1) if fe and fb else None
    # the same with subharmonic summation, which also says how much of 'eyes' has a pitch at all (modal voice,
    # 110-280 Hz at this tape speed) and how much is creak / unpitched
    sh = shs(audio, 16000)
    hb = [f for t, f in sh if blue["start"] <= t <= blue["end"] and 110 <= f < 280]
    he = [(t, f) for t, f in sh if eyes["start"] <= t <= eyes["end"]]
    hm = [f for _t, f in he if 110 <= f < 280]
    if hb and hm:
        mb = float(np.median(hb))
        row["shs_blue_median_hz"] = round(mb, 1)
        row["shs_eyes_pitched_ms"] = 5 * len(hm)
        row["shs_eyes_unpitched_ms"] = 5 * (len(he) - len(hm))
        row["shs_eyes_first_peak_last_st"] = [round(float(st(hm[0], mb)), 1), round(float(st(max(hm), mb)), 1),
                                              round(float(st(np.median(hm[-3:]), mb)), 1)]
        row["shs_eyes_contour_hz"] = [int(f) if 110 <= f < 280 else 0 for _t, f in he][::2]
    if len(sents) == 3:
        wait = words[sents[1]["first_word"]]
        fw = word_f0(track, wait)
        row["wait_hz"] = contour(fw, 4)
        row["wait_fall_st"] = round(float(st(np.median(fw[int(len(fw) * 0.6):]), np.median(fw[:max(1, int(len(fw) * 0.4))]))), 1) if len(fw) >= 3 else None
        row["wait_seconds"] = round(wait["end"] - wait["start"], 3)
    row["question_seconds"] = round(last["end"] - last["start"], 3)
    row["question_words_per_second"] = round(len(qwords) / max(last["end"] - last["start"], 1e-6), 2)
    row["eyes_seconds"] = round(eyes["end"] - eyes["start"], 3)
    row["length_s"] = round(data["duration"], 3)
    row["crouch_line_start_to_eyes_end_s"] = round(eyes["end"] - sents[0]["start"], 3)
    if heard is not None:
        row["heard"] = " ".join(h["word"] for h in heard["heard"])
        row["heard_as_written"] = [w["kind"] for w in heard.get("words", [])].count("exact")
        row["heard_words"] = len(heard.get("words", []))
    return row, track


def speak(names, budget=200.0):
    from tools import narrate as T

    redirect()
    eng = T.Engines(2)
    t0 = time.time()
    left = []
    for name in names:
        film = "revoice_" + name
        js = N.json_path(film)
        if os.path.exists(js):
            try:
                N.load(film, N.read_spec(film))
                continue
            except N.NarrationError:
                pass
        if time.time() - t0 > budget:
            left.append(name)
            continue
        T.narrate(film, eng)
        T.hear(eng, N.wav_path(film), film)
    print("[revoice] %s" % ("all spoken" if not left else "NOT finished, run again for: " + " ".join(left)))
    return 0 if not left else 4


def measure(names):
    redirect()
    table = {}
    for name in names:
        film = "revoice_" + name
        if not os.path.exists(N.json_path(film)):
            print("[revoice] %s is not spoken yet" % name)
            continue
        with open(N.json_path(film)) as f:
            data = json.load(f)
        hp = os.path.join(OUT_TEST, "narrate_heard_%s.json" % film)
        heard = json.load(open(hp)) if os.path.exists(hp) else None
        row, _track = measure_one(N.wav_path(film), data, heard)
        row["what"] = describe(VARIANTS[name])
        table[name] = row
        print("%-12s %-58s len %5.2f s  q %.2f s (%.2f w/s)  blue %s  eyes %s Hz  rise %+.1f st  end %+.1f st%s"
              % (name, row["what"], row["length_s"], row["question_seconds"], row["question_words_per_second"],
                 row["blue_hz"], row["eyes_hz"], row["rise_st"] or 0, row["end_st"] or 0,
                 "  wait %s fall %+.1f" % (row.get("wait_hz"), row.get("wait_fall_st") or 0) if "wait_hz" in row else ""))
        if heard is not None:
            print("             heard: %s" % row["heard"])
    path = os.path.join(DIR, "ending_table.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    old.update(table)
    with open(path, "w") as f:
        json.dump(old, f, indent=1)
    print("[revoice] -> %s" % os.path.relpath(path, ROOT))
    return 0


def describe(v):
    if v.get("old"):
        return "OLD: 'The player had blue eyes.' at %.1f" % v["sp"]
    return "%r + %r at %.1f; crouch line %.1f, pause %.2f / %.2f" % (v["wait"], QUESTION + v["q"], v["sp"], v["b21"],
                                                                   v["p21"], v["pw"])


def copy(names):
    redirect()
    for name in names:
        src = N.wav_path("revoice_" + name)
        dst = os.path.join(OUT_TEST, "hello_ending_%s.wav" % name)
        shutil.copyfile(src, dst)
        print("[revoice] %s -> %s" % (os.path.relpath(src, ROOT), os.path.relpath(dst, ROOT)))
    return 0


def film(hear=False):
    """The committed narration/hello.*: its ending measured like a variant (F0, pace) and, with --hear, the
    recogniser on the whole wav."""
    from tools import narrate as T

    with open(N.json_path("hello")) as f:
        data = json.load(f)
    heard = None
    if hear:
        heard = T.hear(T.Engines(2), N.wav_path("hello"), "hello")
    # the ending as a narration of its own: the last three sentences
    s = data["sentences"][-3:]
    w0 = s[0]["first_word"]
    sub = dict(data, sentences=[dict(x, first_word=x["first_word"] - w0, last_word=x["last_word"] - w0) for x in s],
               words=data["words"][w0:])
    row, _ = measure_one(N.wav_path("hello"), sub, None)
    row["length_s"] = data["duration"]
    print(json.dumps(row, indent=1))
    if heard is not None:
        bad = [(w["text"], w["kind"]) for w in heard["words"] if w["kind"] != "exact"]
        print("[revoice] heard %d words, not as written: %s" % (len(heard["words"]), bad))
        print("[revoice] transcript: %s" % " ".join(h["word"] for h in heard["heard"]))
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    args = sys.argv[2:]
    if mode == "speak":
        sys.exit(speak(parse_names(args)))
    if mode == "measure":
        sys.exit(measure(parse_names(args)))
    if mode == "copy":
        sys.exit(copy(parse_names(args)))
    if mode == "film":
        sys.exit(film("--hear" in args))
    print(__doc__)
