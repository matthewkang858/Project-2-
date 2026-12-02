"""Independent check of the narrator's tape speed: WORD TIMING on the delivered fast audio (run with $TTS).

On out/test/narrate_tape/tape_hello.wav + .json (The Hello, am_adam x1.35, 48 kHz), for three sentences:
  energy     my own 1 ms-hop RMS: first sound (-40 dB) and clearly audible (-28 dB, narration_sync's rule) after
             every silence of 100 ms or more, against the json start of the word there
  recogniser faster-whisper small.en run freely with word_timestamps on the whole final wav (its own DTW timing,
             nothing of tools/narrate.py), each script word matched by letters
  cut test   the wav cut at the json start (and at the recogniser's) of chosen words, each side recognised
  pictures   waveform + spectrogram PNGs around 5 words with the json start (red), recogniser start (blue) and
             energy onset (green) marked: out/test/check_narrate_tape_<word>.png
and, for the whole film, every caption that follows a silence against the clearly audible voice (EARLY_LIMIT).

    $TTS tools/check_narrate_tape_timing.py  -> out/test/check_narrate_tape_timing.json
"""
import json
import os
import struct
import subprocess
import sys
import zlib

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import narration as N                                  # noqa: E402  (pure Python)

MODELS = "/tmp/claude-0/-home-user-Project-2-/be90bb9d-3fc7-572c-941a-ff79c8b6ef48/scratchpad/tts_models"
WAV = os.path.join(ROOT, "out/test/narrate_tape/tape_hello.wav")
JS = os.path.join(ROOT, "out/test/narrate_tape/tape_hello.json")
OUT = os.path.join(ROOT, "out/test/check_narrate_tape_timing.json")
FPS = 24.0
SENTENCES = [5, 6, 13]
PICTURES = [("without", 6), ("built", 13), ("in", 13), ("and", 5), ("pyramid", 13)]
CUTS = [("came", 6), ("without", 6), ("built", 13), ("sand", 13), ("pyramid", 13), ("in", 13), ("day", 5),
        ("armor", 5), ("and", 5), ("woods", 5)]
EARLY_LIMIT = 2.5


def read(path, sr):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype="<f4").astype(np.float64)


def rms_db(x, sr, win=0.010, hop=0.001):
    n, h = int(win * sr), int(hop * sr)
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    idx = np.arange(0, len(x) - n, h)
    return 10 * np.log10((c[idx + n] - c[idx]) / n + 1e-20), hop


def onsets_after_quiet(e, hop, thr, quiet=0.100):
    """Starts of windows at or above thr that follow `quiet` seconds without one (file start counts as quiet)."""
    on = np.flatnonzero(e >= thr)
    if len(on) == 0:
        return np.zeros(0)
    first = np.concatenate([[True], np.diff(on) * hop >= quiet])
    return on[first] * hop


def png(path, rgb):
    h, w, _ = rgb.shape
    raw = b"".join(b"\x00" + rgb[i].astype(np.uint8).tobytes() for i in range(h))

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def picture(path, x, sr, t0, t1, marks, px_per_ms=3):
    """Waveform (top 160 px) and spectrogram 0-12 kHz (bottom 300 px) of [t0, t1]; marks: [(t, rgb)]; ticks every
    10 ms (grey) and frame boundaries at 24 fps (yellow, on the top edge)."""
    w = int((t1 - t0) * 1000 * px_per_ms)
    H_W, H_S = 160, 300
    img = np.zeros((H_W + H_S, w, 3))
    seg = x[int(t0 * sr):int(t1 * sr)]
    peak = np.abs(seg).max() + 1e-9
    for col in range(w):
        a, b = int(col * len(seg) / w), max(int(col * len(seg) / w) + 1, int((col + 1) * len(seg) / w))
        lo, hi = seg[a:b].min() / peak, seg[a:b].max() / peak
        y0, y1 = int(H_W / 2 - hi * H_W / 2 * 0.95), int(H_W / 2 - lo * H_W / 2 * 0.95)
        img[max(0, y0):min(H_W, y1 + 1), col] = (230, 230, 230)
    nfft, hop = 512, int(sr / (1000 * px_per_ms))           # one column per pixel
    win = np.hanning(nfft)
    xp = np.concatenate([np.zeros(nfft), x, np.zeros(nfft)])
    spec = []
    for col in range(w):
        c = int((t0 + col / (1000.0 * px_per_ms)) * sr) + nfft
        spec.append(np.abs(np.fft.rfft(xp[c - nfft // 2:c + nfft // 2] * win)) ** 2)
    spec = 10 * np.log10(np.array(spec).T + 1e-12)
    f = np.fft.rfftfreq(nfft, 1.0 / sr)
    spec = spec[f <= 12000]
    top = spec.max()
    v = np.clip((spec - (top - 70)) / 70.0, 0, 1)
    rows = np.linspace(len(v) - 1, 0, H_S).astype(int)
    img[H_W:, :, 0] = img[H_W:, :, 1] = img[H_W:, :, 2] = 255 * v[rows]
    for ms in range(0, int((t1 - t0) * 1000) + 1, 10):
        img[:6, int(ms * px_per_ms):int(ms * px_per_ms) + 1] = (128, 128, 128)
    k = int(np.ceil(t0 * FPS))
    while k / FPS < t1:
        c = int((k / FPS - t0) * 1000 * px_per_ms)
        if 0 <= c < w:
            img[:14, c:c + 2] = (255, 220, 0)
        k += 1
    for t, color in marks:
        c = int((t - t0) * 1000 * px_per_ms)
        if 0 <= c < w:
            img[:, max(0, c - 1):c + 1] = color
    png(path, img)


def align(script, heard):
    """Script word index -> heard word index, by letters (DP over the two sequences)."""
    a = [N.letters(w) for w in script]
    b = [N.letters(h["word"]) for h in heard]
    n, m = len(a), len(b)
    D = np.zeros((n + 1, m + 1))
    D[:, 0] = np.arange(n + 1)
    D[0, :] = np.arange(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (0 if a[i - 1] == b[j - 1] else 1.5))
    i, j, out = n, m, {}
    while i and j:
        if D[i, j] == D[i - 1, j - 1] + (0 if a[i - 1] == b[j - 1] else 1.5):
            if a[i - 1] == b[j - 1]:
                out[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif D[i, j] == D[i - 1, j] + 1:
            i -= 1
        else:
            j -= 1
    return out


def main():
    from faster_whisper import WhisperModel

    d = json.load(open(JS))
    words = d["words"]
    x48 = read(WAV, 48000)
    x16 = read(WAV, 16000)
    sr = 48000
    e, hop = rms_db(x48, sr)
    loud = e.max()
    first_sound = onsets_after_quiet(e, hop, loud - 40.0)
    clear = onsets_after_quiet(e, hop, loud - 28.0)
    model = WhisperModel("small.en", device="cpu", compute_type="int8", download_root=MODELS, cpu_threads=2,
                         local_files_only=True)
    segs, _ = model.transcribe(x16.astype(np.float32), beam_size=5, language="en", word_timestamps=True,
                               condition_on_previous_text=False)
    heard = [{"word": w.word.strip(), "start": w.start, "end": w.end} for s in segs for w in s.words]
    m = align([w["text"] for w in words], heard)
    rep = {"heard_words": len(heard), "script_words": len(words), "matched": len(m), "sentences": []}
    after = [i for i, w in enumerate(words) if i == 0 or w["start"] - words[i - 1]["end"] >= 0.100 - 1e-6]
    all_rec = []
    for si in SENTENCES:
        rows = []
        for i, w in enumerate(words):
            if w["sentence"] != si:
                continue
            row = {"i": i, "word": w["text"], "json_start": w["start"], "source": w["source"]}
            if i in m:
                hs = heard[m[i]]["start"]
                row["recogniser_start"] = round(hs, 3)
                row["recogniser_minus_json_frames"] = round((hs - w["start"]) * FPS, 2)
                all_rec.append(row["recogniser_minus_json_frames"])
            if i in after:
                fs = first_sound[np.argmin(np.abs(first_sound - w["start"]))]
                cs = clear[np.argmin(np.abs(clear - w["start"]))]
                row["first_sound_-40dB"] = round(float(fs), 4)
                row["first_sound_minus_json_frames"] = round(float(fs - w["start"]) * FPS, 2)
                row["clearly_audible_-28dB"] = round(float(cs), 4)
                row["clear_minus_json_frames"] = round(float(cs - w["start"]) * FPS, 2)
            rows.append(row)
        rep["sentences"].append({"index": si, "text": d["sentences"][si]["text"], "words": rows})
    ar = np.abs(all_rec)
    rep["recogniser_vs_json_3_sentences"] = {"n": len(all_rec), "median_abs_frames": round(float(np.median(ar)), 2),
                                             "max_abs_frames": round(float(ar.max()), 2),
                                             "within_1": int(np.sum(ar <= 1)), "within_2": int(np.sum(ar <= 2)),
                                             "mean_signed_frames": round(float(np.mean(all_rec)), 2)}
    # whole film: free recogniser against json, all words
    allw = [((heard[m[i]]["start"] - w["start"]) * FPS) for i, w in enumerate(words) if i in m]
    aa = np.abs(allw)
    rep["recogniser_vs_json_whole_film"] = {"n": len(allw), "median_abs_frames": round(float(np.median(aa)), 2),
                                            "within_1": int(np.sum(aa <= 1)), "within_2": int(np.sum(aa <= 2)),
                                            "max_abs_frames": round(float(aa.max()), 2),
                                            "mean_signed_frames": round(float(np.mean(allw)), 2),
                                            "recogniser_later_than_json_by_over_2_frames":
                                                [(words[i]["text"], round((heard[m[i]]["start"] - words[i]["start"]) * FPS, 2))
                                                 for i in m if (heard[m[i]]["start"] - words[i]["start"]) * FPS > 2],
                                            "recogniser_earlier_than_json_by_over_2_frames":
                                                [(words[i]["text"], round((heard[m[i]]["start"] - words[i]["start"]) * FPS, 2))
                                                 for i in m if (heard[m[i]]["start"] - words[i]["start"]) * FPS < -2]}
    # every caption after a silence against the clearly audible voice (the frame the caption first shows)
    nar = N.Narration(dict(d, film="tape_hello"), fps=24, film="tape_hello")
    caps = nar.captions()
    cap_t0 = {}
    k = 0
    for c, t0, _t1 in caps:
        while k < len(nar.words) and nar.words[k].caption != c:
            k += 1
        if k < len(nar.words):
            cap_t0[k] = t0
            k += 1
    leads = []
    for i in after:
        cs = clear[np.argmin(np.abs(clear - words[i]["start"]))]
        f_cap = int(np.ceil(cap_t0[i] * FPS - 1e-9)) + 1 if i in cap_t0 else None   # first frame with (f-1)/fps >= t0
        shown = (f_cap - 1) / FPS if f_cap else None
        leads.append({"word": words[i]["text"], "json": words[i]["start"], "clear": round(float(cs), 4),
                      "caption_first_shown": round(shown, 4),
                      "caption_minus_clear_frames": round((shown - cs) * FPS, 2),
                      "json_minus_clear_ms": round(1000 * (words[i]["start"] - cs), 1)})
    lv = np.array([r["caption_minus_clear_frames"] for r in leads])
    rep["captions_after_silence_vs_clearly_audible"] = {
        "n": len(leads), "min_frames": round(float(lv.min()), 2), "max_frames": round(float(lv.max()), 2),
        "mean_frames": round(float(lv.mean()), 2), "over_early_limit": int(np.sum(lv < -EARLY_LIMIT)),
        "late": int(np.sum(lv > 0)), "json_minus_clear_ms_range": [min(r["json_minus_clear_ms"] for r in leads),
                                                                  max(r["json_minus_clear_ms"] for r in leads)],
        "rows": leads}
    # min caption length in frames
    rep["shortest_caption_frames"] = min(int(round((t1 - t0) * FPS)) for _c, t0, t1 in caps)
    # cut tests
    cuts = []

    def hear(seg):
        pad = np.zeros(int(0.2 * 16000))
        s, _ = model.transcribe(np.concatenate([pad, seg, pad]).astype(np.float32), beam_size=5, language="en",
                                condition_on_previous_text=False)
        return " ".join(t.text.strip() for t in s)

    def word_index(text, si):
        for i, w in enumerate(words):
            if w["sentence"] == si and N.letters(w["text"]) == text:
                return i
        raise KeyError(text)

    for text, si in CUTS:
        i = word_index(text, si)
        s0, s1 = d["sentences"][si]["start"] - 0.03, d["sentences"][si]["end"] + 0.06
        row = {"word": text, "before": words[i - 1]["text"], "json": words[i]["start"]}
        for name, t in (("json", words[i]["start"]), ("recogniser", heard[m[i]]["start"] if i in m else None)):
            if t is None:
                continue
            a = x16[int(s0 * 16000):int(t * 16000)].copy()
            b = x16[int(t * 16000):int(s1 * 16000)].copy()
            nf = 64
            a[-nf:] *= np.linspace(1, 0, nf)
            b[:nf] *= np.linspace(0, 1, nf)
            row["cut_at_" + name] = {"t": round(t, 3), "left": hear(a), "right": hear(b)}
        cuts.append(row)
    rep["cut_tests"] = cuts
    # pictures
    pics = []
    for text, si in PICTURES:
        i = word_index(text, si)
        t = words[i]["start"]
        marks = [(t, (255, 40, 40))]
        if i in m:
            marks.append((heard[m[i]]["start"], (60, 120, 255)))
        if i in after:
            marks.append((float(clear[np.argmin(np.abs(clear - t))]), (40, 220, 40)))
        path = os.path.join(ROOT, "out/test/check_narrate_tape_%s.png" % text)
        picture(path, x48, sr, t - 0.25, t + 0.20, marks)
        pics.append({"word": text, "png": os.path.relpath(path, ROOT), "json_start": t,
                     "window": [round(t - 0.25, 4), round(t + 0.20, 4)],
                     "prev_word": words[i - 1]["text"], "prev_start": words[i - 1]["start"],
                     "recogniser": heard[m[i]]["start"] if i in m else None})
    rep["pictures"] = pics
    with open(OUT, "w") as f:
        json.dump(rep, f, indent=1)
    print(json.dumps({k: v for k, v in rep.items() if k not in ("captions_after_silence_vs_clearly_audible",)}, indent=1))
    print(json.dumps({k: v for k, v in rep["captions_after_silence_vs_clearly_audible"].items() if k != "rows"}, indent=1))


if __name__ == "__main__":
    main()
