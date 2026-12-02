#!/usr/bin/env python
"""The question lift's laboratory: its reference, the methods compared, The Hello's candidates. TTS interpreter
(praat-parselmouth and pyworld in the TTS venv); writes only under out/test/.

    $TTS tools/narrate_lift.py reference              # how Kokoro's am_adam ends questions (and 11 other voices, and the
                                                      #   intonation arrows), and the voice's own rises before a comma
                                                      #   -> out/test/narrate_lift_reference.json (resumable: run again
                                                      #   until it prints the table)
    $TTS tools/narrate_lift.py methods [ST ...]       # PSOLA, PSOLA with the creak's pulses, WORLD with only the F0
                                                      #   replaced, + the aperiodicity's noise, with the first version's
                                                      #   envelope analysis, WORLD as the narrator does it, the hybrid, on The
                                                      #   Hello's question take: F0 reached, voicing, harmonicity, band
                                                      #   periodicity (buzz), spectral flux and clicks at the edges, band
                                                      #   levels, the recogniser -> out/test/narrate_lift_methods.json
                                                      #   (+ narrate_lift_method_*.wav, the question alone, delivered)
    $TTS tools/narrate_lift.py candidates [NAME ...]  # The Hello's ending (from the crouch line, the film's own pauses
                                                      #   and speeds, am_adam x1.35, as tools/hello_revoice_ending.py
                                                      #   speaks its variants) with question lifts, as scratch films in
                                                      #   out/test/hello_question/: out/test/hello_question_<NAME>.wav and,
                                                      #   once all exist, out/test/hello_question_choices.mp3 (resumable)
    $TTS tools/narrate_lift.py measure [NAME ...]     # each candidate on its delivered wav: F0 over "blue eyes" in
                                                      #   semitones over "blue", the end pitch, voiced / creak time, the
                                                      #   lead's YIN / SHS measures, the recogniser's transcript; against
                                                      #   lift0: duration, every word time, the samples that differ
                                                      #   -> out/test/hello_question_table.json

THE CANDIDATES, in the order of hello_question_choices.mp3 (1.5 s of silence between two; no spoken labels):
    1 lift0     0.00- 6.88 s   today's take (no lift)
    2 eyes2     8.38-15.25 s   +2 st from the accent top of "eyes"
    3 eyes3p5  16.75-23.62 s   +3.5 st from "eyes"                       (recommended)
    4 eyes5    25.12-32.00 s   +5 st from "eyes"
    5 blue3p5  33.50-40.38 s   +3.5 st from the accent top of "blue": the rise spread over "blue eyes"
    6 blue5p2  41.88-48.75 s   from "blue", +5.24 st: spread over "blue eyes", ending where eyes3p5 ends

The edit itself is tools/narrate.py's lift_plan / lift_target / lift_pitch (a line's "lift", engine/narration.py);
this file only measures and makes the listening copies.

F0 here: Praat's cross-correlation pitch (parselmouth, 5 ms steps) on the clip AS SPOKEN (24 kHz; the tape speed
1.35 multiplies every F0 by 1.35 and divides every time by it, so semitones are the same and times are given as
delivered, / 1.35). "Modal" frames are pitched at over 0.72 x the sentence's median F0; the voice's creak (vocal fry,
50-65 Hz as spoken) is found by a second pass with a 40 Hz floor and counted apart.
"""
import json
import math
import os
import subprocess
import sys
import time
import warnings

warnings.filterwarnings("ignore", message="pkg_resources is deprecated")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import numpy as np                                                   # noqa: E402

from engine import narration as N                                    # noqa: E402
from tools import narrate as T                                       # noqa: E402

OUT_TEST = os.path.join(ROOT, "out", "test")
VOICE, TAPE = "am_adam", 1.35
REF_JSON = os.path.join(OUT_TEST, "narrate_lift_reference.json")

# yes/no questions, echo questions, short questions, a wh- question, a tag question: where a human voice rises
QUESTIONS = [
    "I thought the player had blue eyes?", "The player had blue eyes?", "Had blue eyes?", "Blue eyes?", "Eyes?",
    "Did the player have blue eyes?", "Didn't the player have blue eyes?", "Does he have blue eyes?",
    "Did he have blue eyes?", "Is he there?", "Can you hear me?", "Have you seen him?", "Do you see it?",
    "Is that the player?", "Are you sure?", "Is it?", "Really?", "Blue?", "Him?", "Hello?", "Right?", "Huh?",
    "Yeah?", "Okay?", "Ready?", "What?", "You thought he had blue eyes?", "Wait, blue eyes?",
    "He had blue eyes, right?", "Did the player have blue eyes? I thought so.", "Blue eyes? Really?",
]
OTHER_VOICES = ["am_michael", "am_puck", "am_fenrir", "am_echo", "am_eric", "am_liam", "am_onyx", "bm_george",
                "bm_lewis", "bm_daniel", "af_heart"]
OTHER_QUESTIONS = ["Did the player have blue eyes?", "Blue eyes?", "I thought the player had blue eyes?",
                   "Can you hear me?"]
# Kokoro's vocabulary holds four intonation arrows (↓ → ↗ ↘): given as phonemes, do they make the voice rise?
ARROWS = ["blˈuː ˈaɪz?", "blˈuː ˈaɪz↗?", "blˈuː ↗ˈaɪz?", "↗blˈuː ˈaɪz?", "aɪ θˈɔːt ðə plˈeɪɚ hæd blˈuː ˈaɪz↗?",
          "aɪ θˈɔːt ðə plˈeɪɚ hæd blˈuː ↗ˈaɪz?", "dˈɪd ðə plˈeɪɚ hæv blˈuː ↗ˈaɪz↗?",
          "aɪ θˈɔːt ðə plˈeɪɚ hæd blˈuː ˈaɪz→?"]
FILMS = ["hello", "twoapples", "twentyminutes", "crammys", "legday", "sixseconds"]


# ---------------------------------------------------------------------------------------------------------------
# F0
# ---------------------------------------------------------------------------------------------------------------

def f0_track(x, sr, floor=60.0, ceiling=400.0, step=0.005):
    """(times, F0 in Hz or 0) by Praat's cross-correlation method: the modal voice."""
    parselmouth = T.lift_module("parselmouth")

    snd = parselmouth.Sound(np.asarray(x, dtype=np.float64), sampling_frequency=sr)
    p = snd.to_pitch_cc(time_step=step, pitch_floor=floor, pitch_ceiling=ceiling)
    return np.asarray(p.xs()), np.asarray(p.selected_array["frequency"])


def creak_track(x, sr, step=0.005):
    """(times, F0 or 0) with a 40 Hz floor (autocorrelation): pitches the voice's creak (50-65 Hz as spoken)."""
    parselmouth = T.lift_module("parselmouth")

    snd = parselmouth.Sound(np.asarray(x, dtype=np.float64), sampling_frequency=sr)
    p = snd.to_pitch_ac(time_step=step, pitch_floor=40.0, pitch_ceiling=400.0, voicing_threshold=0.3)
    return np.asarray(p.xs()), np.asarray(p.selected_array["frequency"])


def hnr_track(x, sr, step=0.005, floor=60.0):
    """(times, harmonics-to-noise ratio in dB; -200 where unvoiced) by Praat (cc)."""
    parselmouth = T.lift_module("parselmouth")

    snd = parselmouth.Sound(np.asarray(x, dtype=np.float64), sampling_frequency=sr)
    h = snd.to_harmonicity_cc(time_step=step, minimum_pitch=floor)
    return np.asarray(h.xs()), np.asarray(h.values[0])


def st(f, ref):
    return 12.0 * math.log2(float(f) / float(ref))


def word_contour(x, sr, a, b, prev=None, track=None, creak=None, med=None):
    """The F0 of one word [a, b] (seconds in x) against `prev` = the span of the word before (its modal median is
    the reference) or the sentence median. Returns a dict of measures (semitones over the reference)."""
    t, f = track if track is not None else f0_track(x, sr)
    if med is None:
        v = f[f > 0]
        med = float(np.median(v)) if len(v) else 0.0
    modal = f > 0.72 * med
    ref = med
    if prev is not None:
        m = (t >= prev[0]) & (t <= prev[1]) & modal
        if m.sum() >= 3:
            ref = float(np.median(f[m]))
    m = (t >= a) & (t <= b) & modal
    out = {"ref_hz": round(ref, 1), "a": round(a, 4), "b": round(b, 4)}
    if m.sum() < 3:
        out.update(modal_ms=5 * int(m.sum()))
        return out
    tm, fm = t[m], f[m]
    k = int(np.argmax(fm))
    t_last = float(tm[-1])
    end = float(np.median(fm[tm >= t_last - 0.030]))
    low = float(np.min(fm[k:])) if k < len(fm) else float(fm[-1])
    out.update(modal_ms=5 * int(m.sum()), first_st=round(st(fm[0], ref), 2), peak_st=round(st(fm[k], ref), 2),
               t_peak=round(float(tm[k]), 4), t_last_modal=round(t_last, 4), end_st=round(st(end, ref), 2),
               min_after_peak_st=round(st(low, ref), 2),
               terminal_rise_st=round(st(end, low), 2),
               contour_st=[round(st(v, ref), 1) if v > 0.72 * med else None for v in f[(t >= a) & (t <= b)][::3]])
    if creak is not None:
        ct, cf = creak
        after = (ct > t_last) & (ct <= b)
        out["creak_ms_after_modal"] = 5 * int(np.sum(after & (cf > 0) & (cf < 0.72 * med)))
    out["rises_at_end"] = bool(out["terminal_rise_st"] >= 1.5 and out["end_st"] >= out["peak_st"] - 1.0)
    return out


def rise_shape(t, f, med, a, b):
    """The terminal rise of a word [a, b]: from the lowest modal F0 after its peak to the highest after that low.
    Returns {extent_st, duration_ms (from leaving the low by 0.3 st to 90 % of the extent), slope_st_per_s, shape
    (the fraction of the rise reached at 0, 10, ..., 100 % of that time), hold_ms (from 90 % to the last modal frame)}
    or None when there is no rise of 1.5 st."""
    m = (t >= a) & (t <= b) & (f > 0.72 * med)
    if m.sum() < 6:
        return None
    tm, fm = t[m], 12.0 * np.log2(f[m] / med)
    k0 = int(np.argmax(fm))
    i_low = k0 + int(np.argmin(fm[k0:]))
    if i_low >= len(fm) - 2:
        return None
    i_top = i_low + int(np.argmax(fm[i_low:]))
    ext = float(fm[i_top] - fm[i_low])
    if ext < 1.5:
        return None
    seg_t, seg = tm[i_low:i_top + 1], fm[i_low:i_top + 1] - fm[i_low]
    s0 = float(seg_t[np.argmax(seg >= 0.3)]) if np.any(seg >= 0.3) else float(seg_t[0])
    s0 = max(float(seg_t[0]), s0 - 0.005)
    s1 = float(seg_t[np.argmax(seg >= 0.9 * ext)])
    dur = max(s1 - s0, 0.005)
    shape = []
    for q in np.linspace(0, 1, 11):
        tq = s0 + q * dur
        shape.append(round(float(np.interp(tq, seg_t, seg)) / ext, 3))
    # the same over the whole rise INCLUDING its hold: from leaving the low to the last modal frame (the end of
    # voicing before the comma's pause), which is the span a lift fills, from its start to the end of voicing
    t_end = float(tm[-1])
    seg_all_t, seg_all = tm[i_low:], fm[i_low:] - fm[i_low]
    shape_end = [round(float(np.interp(s0 + q * (t_end - s0), seg_all_t, seg_all)) / ext, 3) for q in np.linspace(0, 1, 11)]
    return {"extent_st": round(ext, 2), "duration_ms": round(1000 * dur, 1), "slope_st_per_s": round(0.9 * ext / dur, 1),
            "shape": shape, "shape_to_end_of_voicing": shape_end, "to_end_ms": round(1000 * (t_end - s0), 1), "hold_ms": round(1000 * (float(tm[-1]) - s1), 1), "t0": round(s0, 4), "t90": round(s1, 4),
            "low_st": round(float(fm[i_low]), 2), "top_st": round(float(fm[i_top]), 2)}


# ---------------------------------------------------------------------------------------------------------------
# reference
# ---------------------------------------------------------------------------------------------------------------

def _sentence(eng, text, speed, voice=VOICE, tape=TAPE):
    c = T.speak_sentence(eng, text, N.spoken_text(text), voice, speed, tape)
    return c


def _question_row(eng, text, speed, voice=VOICE):
    c = _sentence(eng, text, speed, voice)
    x, sr = c["spoken"], T.SR
    track, creak = f0_track(x, sr), creak_track(x, sr)
    v = track[1][track[1] > 0]
    med = float(np.median(v)) if len(v) else 0.0
    words = N.words_of(text)
    mw = c["model"]
    if mw is None or not len(v):
        return {"text": text, "speed": speed, "voice": voice, "error": "no model timing or no voice"}
    a = max(c["onset"], mw[-1][0] - T.MODEL_LEAD)
    prev = (mw[-2][0], mw[-2][1]) if len(words) > 1 else None
    row = {"text": text, "speed": speed, "voice": voice, "median_hz_spoken": round(med, 1),
           "median_hz_delivered": round(med * TAPE, 1), "last_word": words[-1]}
    row.update(word_contour(x, sr, a, c["offset"], prev, track, creak, med))
    # the same F0 on the FAST clip (as delivered): semitones must agree
    tf, ff = f0_track(c["clip"], c["sr"], floor=60.0 * TAPE, ceiling=400.0 * TAPE)
    vf = ff[ff > 0]
    row["median_hz_measured_on_fast_clip"] = round(float(np.median(vf)), 1) if len(vf) else None
    return row


def reference(part_seconds=230.0):
    """Measured reference of a question rise in this voice (resumable: cached in REF_JSON)."""
    try:
        with open(REF_JSON, encoding="utf-8") as f:
            ref = json.load(f)
    except (OSError, ValueError):
        ref = {}
    ref.setdefault("questions", {})
    ref.setdefault("other_voices", {})
    ref.setdefault("arrows", {})
    ref.setdefault("continuation", {})
    eng = T.Engines(2)
    t0 = time.time()

    def save():
        os.makedirs(OUT_TEST, exist_ok=True)
        with open(REF_JSON + ".part", "w", encoding="utf-8") as f:
            json.dump(ref, f, indent=1, ensure_ascii=False)
        os.replace(REF_JSON + ".part", REF_JSON)

    def late():
        return time.time() - t0 > part_seconds

    # Q: am_adam on questions, at the film's two speeds
    for q in QUESTIONS:
        for sp in (0.9, 1.0):
            key = "%s|%.1f" % (q, sp)
            if key in ref["questions"]:
                continue
            if late():
                save()
                return None
            ref["questions"][key] = _question_row(eng, q, sp)
        save()
    # V: other Kokoro voices on four questions
    for v in OTHER_VOICES:
        for q in OTHER_QUESTIONS:
            key = "%s|%s" % (v, q)
            if key in ref["other_voices"]:
                continue
            if late():
                save()
                return None
            ref["other_voices"][key] = _question_row(eng, q, 1.0, v)
        save()
    # A: the vocabulary's intonation arrows, given as phonemes
    k = eng.kokoro
    for ph in ARROWS:
        if ph in ref["arrows"]:
            continue
        if late():
            save()
            return None
        audio, sr, spoken = k.create_timed(ph, voice=VOICE, speed=1.0, lang="en-us", is_phonemes=True, trim=False,
                                           sentence_pause=0.0, clause_pause=0.0)
        clip, on, off, shift = T.trim_clip(np.asarray(audio, dtype=np.float64))
        track, creak = f0_track(clip, sr), creak_track(clip, sr)
        v = track[1][track[1] > 0]
        med = float(np.median(v))
        gaps = [t for t in spoken if t.phoneme == " "]
        a = gaps[-1].end - shift if gaps else on
        prev = (gaps[-2].end - shift, gaps[-1].start - shift) if len(gaps) >= 2 else None
        row = {"phonemes": ph}
        row.update(word_contour(clip, sr, a, off, prev, track, creak, med))
        ref["arrows"][ph] = row
        save()
    # R: the voice's OWN rises: every word before a comma in the six films' scripts, spoken by am_adam at 1.0
    for film in FILMS:
        norm = N.normalise(N.read_spec(film))
        for i, line in enumerate(norm["lines"]):
            if "," not in line["text"]:
                continue
            key = "%s|%d" % (film, i)
            if key in ref["continuation"]:
                continue
            if late():
                save()
                return None
            c = _sentence(eng, line["text"], 1.0)
            x, sr = c["spoken"], T.SR
            track, creak = f0_track(x, sr), creak_track(x, sr)
            hn = hnr_track(x, sr)
            v = track[1][track[1] > 0]
            med = float(np.median(v))
            words = N.words_of(line["text"])
            rows = []
            for j, w in enumerate(words[:-1]):
                if not w.rstrip("\"'”’").endswith(","):
                    continue
                a = c["model"][j][0] - (T.MODEL_LEAD if j else 0.0)
                b = c["model"][j + 1][0]
                prev = c["model"][j - 1] if j else None
                r = {"word": w}
                r.update(word_contour(x, sr, a, b, prev, track, creak, med))
                shape = rise_shape(track[0], track[1], med, a, b)
                if shape is not None:
                    top = (hn[0] >= shape["t90"]) & (hn[0] <= r["t_last_modal"]) & (hn[1] > -100)
                    nuc = (hn[0] >= a) & (hn[0] <= b) & (hn[1] > -100)
                    shape["hnr_top_db"] = round(float(np.median(hn[1][top])), 1) if top.any() else None
                    shape["hnr_word_db"] = round(float(np.median(hn[1][nuc])), 1) if nuc.any() else None
                r["rise"] = shape
                rows.append(r)
            ref["continuation"][key] = {"text": line["text"], "median_hz": round(med, 1), "words": rows}
        save()
    ref["summary"] = summarise(ref)
    save()
    return ref


def summarise(ref):
    qs = [r for r in ref["questions"].values() if "end_st" in r]
    out = {"questions_measured": len(qs), "questions_rising_at_the_end": sum(r["rises_at_end"] for r in qs),
           "questions_end_st_over_previous_word_median": round(float(np.median([r["end_st"] for r in qs])), 2),
           "questions_peak_st_median": round(float(np.median([r["peak_st"] for r in qs])), 2),
           "questions_creak_ms_after_last_modal_median": float(np.median([r.get("creak_ms_after_modal", 0) for r in qs]))}
    ov = [r for r in ref["other_voices"].values() if "end_st" in r]
    out["other_voices_measured"] = len(ov)
    out["other_voices_rising_at_the_end"] = sum(r["rises_at_end"] for r in ov)
    ar = [r for r in ref["arrows"].values() if "end_st" in r]
    out["arrows_measured"] = len(ar)
    out["arrows_rising_at_the_end"] = sum(r["rises_at_end"] for r in ar)
    # a rise counts as one of the voice's own when it is a real movement of the modal voice: 40 ms or more, with a
    # measurable harmonics-to-noise ratio at its top (shorter ones are the tracker stepping over a consonant)
    rises = [w["rise"] for s in ref["continuation"].values() for w in s["words"]
             if w.get("rise") and w["rise"]["duration_ms"] >= 40 and w["rise"].get("hnr_top_db") is not None]
    comma = [w for s in ref["continuation"].values() for w in s["words"]]
    out["comma_words"] = len(comma)
    out["comma_words_with_a_terminal_rise"] = len(rises)
    if rises:
        sh = np.array([r["shape"] for r in rises])
        out["rise_extent_st"] = {"median": round(float(np.median([r["extent_st"] for r in rises])), 2),
                                 "min": min(r["extent_st"] for r in rises), "max": max(r["extent_st"] for r in rises)}
        out["rise_duration_ms_as_spoken"] = {"median": round(float(np.median([r["duration_ms"] for r in rises])), 1),
                                             "min": min(r["duration_ms"] for r in rises), "max": max(r["duration_ms"] for r in rises)}
        out["rise_slope_st_per_s_as_spoken"] = round(float(np.median([r["slope_st_per_s"] for r in rises])), 1)
        out["rise_slope_st_per_s_delivered"] = round(TAPE * float(np.median([r["slope_st_per_s"] for r in rises])), 1)
        out["rise_shape_mean"] = [round(float(v), 3) for v in sh.mean(axis=0)]
        se = np.array([r["shape_to_end_of_voicing"] for r in rises])
        out["rise_shape_to_end_of_voicing_mean"] = [round(float(v), 3) for v in se.mean(axis=0)]
        out["rise_shape_to_end_of_voicing_median"] = [round(float(v), 3) for v in np.median(se, axis=0)]
        out["rise_to_end_of_voicing_ms_median"] = round(float(np.median([r["to_end_ms"] for r in rises])), 1)
        out["rise_shape_median"] = [round(float(v), 3) for v in np.median(sh, axis=0)]
        out["rise_hold_ms_median"] = round(float(np.median([r["hold_ms"] for r in rises])), 1)
        tops = [r["hnr_top_db"] for r in rises if r.get("hnr_top_db") is not None]
        wd = [r["hnr_word_db"] for r in rises if r.get("hnr_word_db") is not None]
        out["rise_top_hnr_db_median"] = round(float(np.median(tops)), 1) if tops else None
        out["rise_word_hnr_db_median"] = round(float(np.median(wd)), 1) if wd else None
        out["rises"] = [{"word": w["word"], "film": k.split("|")[0], **{kk: w["rise"][kk] for kk in
                         ("extent_st", "duration_ms", "slope_st_per_s", "hold_ms", "low_st", "top_st", "hnr_top_db",
                          "hnr_word_db", "shape_to_end_of_voicing")}}
                        for k, s in ref["continuation"].items() for w in s["words"]
                        if w.get("rise") and w["rise"]["duration_ms"] >= 40 and w["rise"].get("hnr_top_db") is not None]
    return out


def print_reference(ref):
    for key, r in ref["questions"].items():
        if "end_st" not in r:
            print("  Q %-44s %s" % (key, r.get("error", "no modal voice in the last word")))
            continue
        print("  Q %-44s peak %+5.1f end %+5.1f (rise at end %+4.1f) modal %3d ms creak %3d ms %s"
              % (key, r["peak_st"], r["end_st"], r["terminal_rise_st"], r["modal_ms"], r.get("creak_ms_after_modal", 0),
                 "RISES" if r["rises_at_end"] else ""))
    for key, r in ref["other_voices"].items():
        if "end_st" in r:
            print("  V %-48s peak %+5.1f end %+5.1f creak %3d ms %s" % (key, r["peak_st"], r["end_st"],
                                                                        r.get("creak_ms_after_modal", 0), "RISES" if r["rises_at_end"] else ""))
    for key, r in ref["arrows"].items():
        print("  A %-44s %s" % (key, "peak %+5.1f end %+5.1f %s" % (r["peak_st"], r["end_st"], "RISES" if r["rises_at_end"] else "")
                                if "end_st" in r else "no modal voice"))
    for key, s in ref["continuation"].items():
        for w in s["words"]:
            if w.get("rise"):
                r = w["rise"]
                print("  R %-16s %-12s rise %+4.1f st (%+5.1f -> %+5.1f) in %3.0f ms (%2.0f st/s), hold %3.0f ms, HNR top %s "
                      "word %s, shape %s" % (key, w["word"], r["extent_st"], r["low_st"], r["top_st"], r["duration_ms"],
                                             r["slope_st_per_s"], r["hold_ms"], r.get("hnr_top_db"), r.get("hnr_word_db"), r["shape"]))
    print(json.dumps(ref.get("summary", {}), indent=1)[:3000])


# ---------------------------------------------------------------------------------------------------------------
# methods
# ---------------------------------------------------------------------------------------------------------------

METHODS_JSON = os.path.join(OUT_TEST, "narrate_lift_methods.json")
QUESTION, Q_SPEED = "I thought the player had blue eyes?", 0.9     # The Hello's b23 as the film speaks it


def psola(x, sr, plan, lift, pulses=False):
    """The same glide by Praat's PSOLA (Manipulation: pitch tier replaced over the span, overlap-add). pulses=True
    first replaces the manipulation's pulses with a 40 Hz-floor point process, so the creak's own glottal pulses
    are there to be moved (PSOLA leaves a stretch without pulses as it is)."""
    parselmouth = T.lift_module("parselmouth")
    from parselmouth.praat import call

    snd = parselmouth.Sound(np.asarray(x, dtype=np.float64), sampling_frequency=sr)
    man = call(snd, "To Manipulation", T.LIFT_STEP, T.LIFT_PITCH[0], T.LIFT_PITCH[1])
    if pulses:
        call([man, call(snd, "To PointProcess (periodic, cc)", 40.0, T.LIFT_PITCH[1])], "Replace pulses")
    tier = call(man, "Extract pitch tier")
    call(tier, "Remove points between", plan["t_rise"] + 1e-4, plan["t_vend"] + T.LIFT_TAIL)
    ts = np.arange(plan["t_rise"] + T.LIFT_STEP, plan["t_vend"] + 1e-9, T.LIFT_STEP)
    for tt, ff in zip(ts, T.lift_target(ts, plan, lift)):
        call(tier, "Add point", float(tt), float(ff))
    call([tier, man], "Replace pitch tier")
    y = np.asarray(call(man, "Get resynthesis (overlap-add)").values[0], dtype=np.float64)
    return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]


def hybrid(x, sr, plan, lift):
    """PSOLA where the take is modal (t_rise .. t_creak), the WORLD edit (lift_pitch) from the creak on, joined at the
    creak's onset by a one-period crossfade after aligning the WORLD part to the PSOLA part."""
    a = psola(x, sr, plan, lift)
    b, _info = T.lift_pitch(x, sr, plan, lift)
    i = int(round(plan["t_creak"] * sr))
    per = int(round(sr / float(T.lift_target([plan["t_creak"]], plan, lift)[0])))
    ref, best, lag = a[i - 2 * per:i], -2.0, 0
    for g in range(-(per // 2), per // 2 + 1):
        cand = b[i - 2 * per - g:i - g]
        c = float(np.dot(ref, cand) / (np.linalg.norm(ref) * np.linalg.norm(cand) + 1e-12))
        if c > best:
            best, lag = c, g
    b = np.roll(b, lag)
    return T._xfade(a, b, i - per, per)


def _spectra(x, sr, win=0.020, hop=0.0025, fmax=8000.0):
    n, h = int(win * sr), int(hop * sr)
    w = np.hanning(n)
    nb = int(fmax / (sr / 2.0) * (n // 2))
    starts = np.arange(0, len(x) - n, h)
    S = np.array([20 * np.log10(np.abs(np.fft.rfft(x[s:s + n] * w))[:nb] + 1e-9) for s in starts])
    S = np.maximum(S, S.max(axis=1, keepdims=True) - 60.0)
    centres = (starts + n / 2.0) / sr
    rms = np.array([np.sqrt(np.mean(x[s:s + n] ** 2)) for s in starts])
    return centres, S, rms


def _flux(S):
    return np.concatenate([[0.0], np.sqrt(np.mean(np.diff(S, axis=0) ** 2, axis=1))])


def _band_levels(x, sr, t0, t1):
    seg = np.asarray(x[int(t0 * sr):int(t1 * sr)], dtype=np.float64)
    spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
    fr = np.fft.rfftfreq(len(seg), 1.0 / sr)
    out = []
    for fc in [250 * 2 ** (k / 3.0) for k in range(0, 16)]:     # 250 Hz .. 8 kHz, third octaves
        m = (fr >= fc / 2 ** (1 / 6.0)) & (fr < fc * 2 ** (1 / 6.0))
        out.append(10 * np.log10(spec[m].sum() + 1e-12))
    return np.array(out)


BANDS = ((1000.0, 2500.0), (2500.0, 6000.0), (6000.0, 10000.0))


def band_periodicity(x, sr, t0, t1, track, med, win=0.030):
    """Per band of BANDS: the normalised autocorrelation of that band at the local pitch period, over the modal
    frames of [t0, t1] (30 ms windows, 10 ms apart): how strictly periodic the voice is up there. A vocoder's buzz
    shows as more than the voice's own vowels have. Returns ([median per band], [75th percentile per band])."""
    t, f = track
    spec = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1.0 / sr)
    n = int(win * sr)
    med_out, p75 = [], []
    for lo, hi in BANDS:
        band = np.fft.irfft(spec * ((fr >= lo) & (fr <= hi)), len(x))
        vals = []
        for s in range(max(0, int(t0 * sr)), int(t1 * sr) - n, n // 3):
            f0 = float(np.interp((s + n / 2.0) / sr, t, f))
            if f0 < T.LIFT_MODAL * med:
                continue
            lag = int(round(sr / f0))
            if s + n + lag > len(band):
                continue
            a, b = band[s:s + n], band[s + lag:s + lag + n]
            vals.append(float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12)))
        med_out.append(round(float(np.median(vals)), 2) if vals else None)
        p75.append(round(float(np.percentile(vals, 75)), 2) if vals else None)
    return med_out, p75


def measure_edit(eng, x, y, sr, plan, lift, first, last, onset, offset, shift, recognise=True):
    """Artefact measurements of one edit `y` of the take `x` (both full takes, plan times in the take)."""
    out = {}
    t, f = f0_track(y, sr)
    m = (t >= plan["t_rise"]) & (t <= plan["t_vend"])
    tg = T.lift_target(t[m], plan, lift)
    ok = f[m] > T.LIFT_MODAL * plan["median_hz"]
    err = 12 * np.log2(f[m][ok] / tg[ok]) if ok.any() else np.array([99.0])
    out["voiced_share_of_span"] = round(float(ok.mean()), 3)
    out["f0_error_st_median"] = round(float(np.median(err)), 2)
    out["f0_error_st_max"] = round(float(np.max(np.abs(err))), 2)
    out["end_hz_as_spoken"] = round(float(np.median(f[m][ok][-4:])), 1) if ok.any() else None
    out["end_hz_target"] = round(float(tg[-1]), 1)
    th, hy = hnr_track(y, sr)
    _th, hx = hnr_track(x, sr)

    def hnr(h, a, b):
        mm = (th >= a) & (th <= b)
        return round(float(np.median(np.where(h[mm] > -100, h[mm], -10.0))), 1) if mm.any() else None

    out["hnr_db_modal_part"] = {"edit": hnr(hy, plan["t_rise"], plan["t_creak"]), "take": hnr(hx, plan["t_rise"], plan["t_creak"])}
    out["hnr_db_creak_part"] = {"edit": hnr(hy, plan["t_creak"], plan["t_vend"]), "take": hnr(hx, plan["t_creak"], plan["t_vend"])}
    out["hnr_db_take_vowel_before"] = hnr(hx, plan["t_rise"] - 0.06, plan["t_rise"])
    # outside the edit: the samples themselves
    a, b = int(first), int(last)
    out["identical_before_edit"] = bool(np.array_equal(x[:a], y[:a]))
    out["identical_after_edit"] = bool(np.array_equal(x[b:], y[b:]))
    i0 = int(round(plan["t_rise"] * sr))
    out["correlation_before_rise_start"] = round(float(np.corrcoef(x[:i0], y[:i0])[0, 1]), 6)
    out["difference_before_rise_start_db"] = round(T.db(np.sqrt(np.mean((x[:i0] - y[:i0]) ** 2)) / np.sqrt(np.mean(x[:i0] ** 2))), 1) \
        if np.any(x[:i0] != y[:i0]) else None
    xa, ya = x[a:i0], y[a:i0]                                      # the one-period crossfade into the edit
    out["crossfade_ms"] = round(1000.0 * (i0 - a) / sr, 2)
    out["crossfade_correlation"] = round(float(np.corrcoef(xa, ya)[0, 1]), 4) if i0 - a > 2 else None
    out["crossfade_difference_db"] = round(T.db(np.sqrt(np.mean((xa - ya) ** 2)) / np.sqrt(np.mean(xa ** 2))), 1) \
        if i0 - a > 2 else None
    # spectral flux at the edit's edges against the take's own speech
    cx, Sx, rx = _spectra(x, sr)
    cy, Sy, _ry = _spectra(y, sr)
    fx, fy = _flux(Sx), _flux(Sy)
    speech = rx > rx.max() * 10 ** (-30 / 20.0)
    p99 = float(np.percentile(fx[speech], 99))
    edges = {"start": first / float(sr), "creak_onset": plan["t_creak"], "end": plan["t_vend"] + T.LIFT_TAIL / 2}
    out["flux_take_speech_p99_db"] = round(p99, 2)
    out["flux_edges_db"] = {}
    for name, te in edges.items():
        mm = np.abs(cy - te) <= 0.012
        out["flux_edges_db"][name] = {"edit": round(float(fy[mm].max()), 2), "take": round(float(fx[mm].max()), 2)}
    span = (cy >= plan["t_rise"]) & (cy <= plan["t_vend"])
    out["flux_span_median_db"] = {"edit": round(float(np.median(fy[span])), 2), "take": round(float(np.median(fx[span])), 2)}
    out["flux_spikes_over_take_p99_in_span"] = int(np.sum(fy[span] > p99))
    # clicks: second difference against the speech's own, at the edges
    d2x, d2y = np.abs(np.diff(x, 2)), np.abs(np.diff(y, 2))
    loud = np.abs(x) > 0.01 * np.abs(x).max()
    ref_d2 = float(np.percentile(d2x[loud[2:]], 99.9))
    out["click_ratio_edges"] = {}
    for name, te in edges.items():
        k = int(te * sr)
        lo, hi = max(0, k - int(0.005 * sr)), k + int(0.005 * sr)
        out["click_ratio_edges"][name] = {"edit": round(float(d2y[lo:hi].max()) / ref_d2, 2),
                                          "take": round(float(d2x[lo:hi].max()) / ref_d2, 2)}
    # timbre inside the span: third-octave levels (the creak made voice changes the lowest bands)
    bx, by = _band_levels(x, sr, plan["t_rise"], plan["t_vend"]), _band_levels(y, sr, plan["t_rise"], plan["t_vend"])
    d = by - bx
    out["band_level_change_db_250_to_1k"] = [round(float(v), 1) for v in d[:7]]
    out["band_level_change_db_1k_to_8k"] = [round(float(v), 1) for v in d[6:]]
    out["level_change_db_span"] = round(T.db(np.sqrt(np.mean(y[int(plan["t_rise"] * sr):int(plan["t_vend"] * sr)] ** 2)))
                                        - T.db(np.sqrt(np.mean(x[int(plan["t_rise"] * sr):int(plan["t_vend"] * sr)] ** 2))), 2)
    # buzz: band periodicity of the edit's two parts against the take's own modal speech (all of it)
    ty, fy = t, f
    tx, fxx = f0_track(x, sr)
    whole_med, whole_p75 = band_periodicity(x, sr, onset + shift, offset + shift, (tx, fxx), plan["median_hz"])
    out["band_periodicity_1k_2k5_6k_10k"] = {
        "edit_modal_part": band_periodicity(y, sr, plan["t_rise"], plan["t_creak"], (ty, fy), plan["median_hz"])[0],
        "edit_creak_part": band_periodicity(y, sr, plan["t_creak"], plan["t_vend"], (ty, fy), plan["median_hz"])[0],
        "take_modal_speech_median": whole_med, "take_modal_speech_p75": whole_p75}
    if recognise:
        clip, _a = T.cut_clip(y, onset + shift, offset + shift)
        fast, _b = T.cut_clip(T.tape_speed_up(y, TAPE), (onset + shift) / TAPE, (offset + shift) / TAPE, T.TAPE_SR)
        pad = np.zeros(int(0.3 * T.TAPE_SR))
        heard = eng.recognise(T.resample(np.concatenate([pad, fast, pad]), T.TAPE_SR, 16000))
        out["heard_delivered"] = " ".join(h[0] for h in heard)
    return out


def methods(lifts=(3.5,)):
    """PSOLA, PSOLA with the creak's pulses, WORLD with only the F0 replaced, with the aperiodicity's noise added
    (no smoothing), with the first version's envelope analysis (analysis='rise'), WORLD as the narrator does it, and
    the hybrid, on The Hello's question take (am_adam at 0.9, as spoken), rise from 'eyes' and from 'blue'."""
    eng = T.Engines(2)
    raw, timings = eng.speak(N.spoken_text(QUESTION), VOICE, Q_SPEED)
    x = np.asarray(raw, dtype=np.float64)
    _clip, onset, offset, shift = T.trim_clip(raw)
    words = N.words_of(QUESTION)
    spans = T.words_from_timings(timings, words, lambda w: eng.word_phonemes(w, VOICE))
    res = {"text": QUESTION, "speed": Q_SPEED, "voice": VOICE, "runs": {}}
    for start in ("eyes", "blue"):
        k = len(words) - 1 if start == "eyes" else words.index("blue")
        plan = T.lift_plan(x, T.SR, spans, offset + shift, k)
        res["plan_" + start] = {kk: round(v, 4) for kk, v in plan.items()}
        for lift in lifts:
            runs = {}
            per = int(round(T.SR / plan["f_rise"]))
            first = int(round(plan["t_rise"] * T.SR)) - per
            last = int(round(plan["t_vend"] * T.SR)) + int(round(T.LIFT_TAIL * T.SR))
            for name in ("psola", "psola_pulses", "world_plain", "world_noise", "world_rise", "world", "hybrid"):
                t0 = time.time()
                if name == "psola":
                    y = psola(x, T.SR, plan, lift)
                elif name == "psola_pulses":
                    y = psola(x, T.SR, plan, lift, pulses=True)
                elif name == "world_plain":                         # F0 replaced, nothing else
                    y, _i = T.lift_pitch(x, T.SR, plan, lift, smooth=0.0, aperiodicity="modal")
                elif name == "world_noise":                         # + the aperiodicity's noise, no smoothing
                    y, _i = T.lift_pitch(x, T.SR, plan, lift, smooth=0.0)
                elif name == "world_rise":                          # the first version's envelope analysis
                    y, _i = T.lift_pitch(x, T.SR, plan, lift, analysis="rise")
                elif name == "world":                               # the narrator's (lift_pitch's defaults)
                    y, _i = T.lift_pitch(x, T.SR, plan, lift)
                else:
                    y = hybrid(x, T.SR, plan, lift)
                secs = time.time() - t0
                r = measure_edit(eng, x, y, T.SR, plan, lift, first, last, onset, offset, shift)
                r["seconds"] = round(secs, 2)
                r["same_length"] = len(y) == len(x)
                runs[name] = r
                clip, _a = T.cut_clip(y, onset + shift, offset + shift)
                fast, _b = T.cut_clip(T.tape_speed_up(y, TAPE), (onset + shift) / TAPE, (offset + shift) / TAPE, T.TAPE_SR)
                T.write_wav(os.path.join(OUT_TEST, "narrate_lift_method_%s_%s_%s.wav" % (start, lift, name)), fast, T.TAPE_SR)
                print("[lift] %-5s %4.1f st %-13s voiced %3.0f%%  F0 err %+.2f/%.2f st  end %s Hz  HNR modal %s creak %s (take %s/%s)  "
                      "flux edges %s  spikes %d  clicks %s  band periodicity %s  heard: %s"
                      % (start, lift, name, 100 * r["voiced_share_of_span"], r["f0_error_st_median"], r["f0_error_st_max"],
                         r["end_hz_as_spoken"], r["hnr_db_modal_part"]["edit"], r["hnr_db_creak_part"]["edit"],
                         r["hnr_db_modal_part"]["take"], r["hnr_db_creak_part"]["take"],
                         {k2: v["edit"] for k2, v in r["flux_edges_db"].items()}, r["flux_spikes_over_take_p99_in_span"],
                         {k2: v["edit"] for k2, v in r["click_ratio_edges"].items()}, r["band_periodicity_1k_2k5_6k_10k"],
                         r["heard_delivered"]))
            res["runs"]["%s|%s" % (start, lift)] = runs
    os.makedirs(OUT_TEST, exist_ok=True)
    with open(METHODS_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("[lift] -> %s" % os.path.relpath(METHODS_JSON, ROOT))
    return res


# ---------------------------------------------------------------------------------------------------------------
# The Hello's candidates
# ---------------------------------------------------------------------------------------------------------------

CAND_DIR = os.path.join(OUT_TEST, "hello_question")             # the scratch films (narrate() writes wav + json here)
TABLE_JSON = os.path.join(OUT_TEST, "hello_question_table.json")
CHOICES = os.path.join(OUT_TEST, "hello_question_choices.mp3")
# name -> (lift in semitones or "match" = the lift from 'blue' that ends where eyes3p5 ends, lift_from); in the order
# of the listening file
CANDIDATES = [("lift0", 0.0, None), ("eyes2", 2.0, None), ("eyes3p5", 3.5, None), ("eyes5", 5.0, None),
              ("blue3p5", 3.5, "blue"), ("blue5p2", "match", "blue")]
GAP = 1.5                                                         # seconds of silence between two candidates
_READ_SPEC = N.read_spec                                          # (the real one: the candidates replace it)


def ending_spec(lift=0.0, lift_from=None):
    """The Hello's ending as a scratch NARRATION, exactly as tools/hello_revoice_ending.py speaks its variants: lead
    0.3 s, the film's own last three lines (b21 the crouch line with its 1.5 s pause, b22 "Wait." with 0.9 s, b23 the
    question; all at the film's speeds), tail 1.0 s, the film's voice and tape speed; the question lifted."""
    film = _READ_SPEC("hello")
    lines = [dict(line) for line in film["lines"][-3:]]
    if [line.get("id") for line in lines] != ["b21", "b22", "b23"]:
        raise SystemExit("films/hello.py's last three lines are not b21 b22 b23 any more: %s" % [l.get("id") for l in lines])
    if lift:
        lines[-1]["lift"] = lift
        if lift_from:
            lines[-1]["lift_from"] = lift_from
    return {"voice": film["voice"], "speed": film.get("speed", 1.0), "tape_speed": film["tape_speed"], "lead": 0.3,
            "tail": 1.0, "lines": lines}


def match_lift(eng):
    """The lift from 'blue' whose end pitch is eyes3p5's: 3.5 + the semitones from blue's accent top up to eyes'."""
    film = ending_spec()
    line = N.normalise(film)["lines"][-1]
    raw, timings = eng.speak(line["spoken"], film["voice"], film["speed"] * line["speed"])
    _clip, onset, offset, shift = T.trim_clip(raw)
    words = N.words_of(line["text"])
    spans = T.words_from_timings(timings, N.words_of(line["spoken"]), lambda w: eng.word_phonemes(w, film["voice"]))
    x = np.asarray(raw, dtype=np.float64)
    pe = T.lift_plan(x, T.SR, spans, offset + shift, len(words) - 1)
    pb = T.lift_plan(x, T.SR, spans, offset + shift, N.lift_start(line["text"], "blue"))
    return N.lift_of(3.5 + st(pe["f_rise"], pb["f_rise"]))


def _redirect(specs):
    os.makedirs(CAND_DIR, exist_ok=True)
    N.NARRATION_DIR = CAND_DIR
    N.read_spec = lambda name: specs[N.film_name(name)]


def candidate_specs(eng=None):
    specs = {}
    for name, lift, frm in CANDIDATES:
        if lift == "match":
            lift = match_lift(eng or T.Engines(2))
        specs["question_" + name] = ending_spec(lift, frm)
    return specs


def candidates(names, budget=200.0):
    """Speak the candidates (resumable: stops starting new ones after `budget` seconds) and write
    out/test/hello_question_<name>.wav and, once all exist, the listening file."""
    import soundfile as sf

    eng = T.Engines(2)
    specs = candidate_specs(eng)
    _redirect(specs)
    t0, left = time.time(), []
    for name, _l, _f in CANDIDATES:
        if names and name not in names:
            continue
        film = "question_" + name
        try:
            N.load(film, specs[film])
            done = True
        except N.NarrationError:
            done = False
        if not done:
            if time.time() - t0 > budget:
                left.append(name)
                continue
            T.narrate(film, eng)
            T.hear(eng, N.wav_path(film), film)
        dst = os.path.join(OUT_TEST, "hello_question_%s.wav" % name)
        with open(N.wav_path(film), "rb") as f, open(dst + ".part", "wb") as g:
            g.write(f.read())
        os.replace(dst + ".part", dst)
        print("[lift] %s -> %s" % (film, os.path.relpath(dst, ROOT)))
    if left:
        print("[lift] NOT finished, run again for: %s" % " ".join(left))
        return 4
    # the listening file: the candidates in order, 1.5 s apart (no labels; the order is in the report)
    parts, sr = [], None
    for name, _l, _f in CANDIDATES:
        p = os.path.join(OUT_TEST, "hello_question_%s.wav" % name)
        if not os.path.exists(p):
            print("[lift] %s missing: the listening file waits for every candidate" % name)
            return 4
        y, r = sf.read(p, dtype="float64")
        sr = sr or r
        parts += [y, np.zeros(int(round(GAP * sr)))]
    allx = np.concatenate(parts[:-1])
    tmp = os.path.join(OUT_TEST, "hello_question_choices.wav.part")
    T.write_wav(tmp[:-5], allx, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp[:-5], "-c:a", "libmp3lame", "-b:a", "192k", "-ac", "1",
                    CHOICES + ".part.mp3"], check=True)
    os.replace(CHOICES + ".part.mp3", CHOICES)
    os.remove(tmp[:-5])
    order, t = [], 0.0
    for name, _l, _f in CANDIDATES:
        n = sf.info(os.path.join(OUT_TEST, "hello_question_%s.wav" % name)).frames
        order.append("%s %.2f-%.2f s" % (name, t, t + n / float(sr)))
        t += n / float(sr) + GAP
    print("[lift] -> %s (%.2f s): %s" % (os.path.relpath(CHOICES, ROOT), len(allx) / float(sr), "; ".join(order)))
    return 0


def _contour(audio, sr, words, ref_hz, track=None, creak=None, step=0.020):
    """F0 over a list of json words (film seconds) every `step`, in semitones over ref_hz; '.' unvoiced, 'c' creak."""
    t, f = track
    ct, cf = creak
    out = []
    for w in words:
        seq = []
        for tt in np.arange(w["start"], w["end"], step):
            k = int(np.argmin(np.abs(t - tt)))
            v = float(f[k])
            if v > T.LIFT_MODAL * ref_hz * 0.85:
                seq.append(round(st(v, ref_hz), 1))
            else:
                kc = int(np.argmin(np.abs(ct - tt)))
                seq.append("c" if 0 < cf[kc] < T.LIFT_MODAL * ref_hz else ".")
        out.append({"word": w["caption"], "start": w["start"], "end": w["end"], "st": seq})
    return out


def measure(names):
    """Each candidate on its DELIVERED wav (48 kHz, x1.35): F0 over 'blue' and 'eyes' in semitones over lift0's
    'blue', the end pitch, voiced / creak time of 'eyes', the lead's own measures (tools/hello_revoice_ending.py
    measure_one: YIN and subharmonic summation), the recogniser's transcript; and against lift0: durations, every
    word time, the samples outside the edit."""
    import soundfile as sf
    from tools import hello_revoice_ending as R

    specs = candidate_specs()
    _redirect(specs)
    rows = {}
    base = None
    for name, _l, _f in CANDIDATES:
        if names and name not in names and name != "lift0":
            continue
        film = "question_" + name
        if not os.path.exists(N.json_path(film)):
            print("[lift] %s is not spoken yet" % name)
            continue
        with open(N.json_path(film), encoding="utf-8") as f:
            data = json.load(f)
        audio, sr = sf.read(N.wav_path(film), dtype="float64")
        track = f0_track(audio, sr, floor=60.0 * TAPE, ceiling=400.0 * TAPE)
        creak = creak_track(audio, sr)
        q = data["sentences"][-1]
        words = data["words"][q["first_word"]:q["last_word"] + 1]
        blue = next(w for w in words if w["caption"].lower() == "blue")
        eyes = next(w for w in words if w["caption"].lower() == "eyes")
        t, f = track
        mb = (t >= blue["start"]) & (t <= blue["end"]) & (f > 0)
        blue_hz = float(np.median(f[mb]))
        if base is None:
            base = {"data": data, "audio": audio, "blue_hz": blue_hz}
        ref = base["blue_hz"]
        me = (t >= eyes["start"]) & (t <= eyes["end"] + 0.05) & (f > T.LIFT_MODAL * 0.85 * ref)
        tm, fm = t[me], f[me]
        row = {"lift": q.get("lift"), "blue_hz_lift0": round(ref, 1), "blue_hz": round(blue_hz, 1)}
        if len(fm):
            last = tm[-1]
            end_hz = float(np.median(fm[tm >= last - 0.025]))
            row.update(eyes_peak_st=round(st(fm.max(), ref), 2), eyes_end_hz=round(end_hz, 1),
                       eyes_end_st_over_blue=round(st(end_hz, ref), 2), eyes_modal_ms=5 * int(len(fm)),
                       eyes_voiced_until=round(float(last), 3), eyes_end_of_word=eyes["end"])
        ct, cf = creak
        mc = (ct >= eyes["start"]) & (ct <= eyes["end"] + 0.05) & (cf > 0) & (cf < T.LIFT_MODAL * 0.85 * ref)
        row["eyes_creak_ms"] = 5 * int(mc.sum())
        row["contour_20ms_st_over_blue"] = _contour(audio, sr, [blue, eyes], ref, track, creak)
        lead_row, _tr = R.measure_one(N.wav_path(film), data, None)
        row["lead_measures"] = {k: lead_row.get(k) for k in ("blue_hz", "eyes_hz", "rise_st", "end_st", "eyes_peak_st",
                                                              "shs_blue_median_hz", "shs_eyes_pitched_ms",
                                                              "shs_eyes_unpitched_ms", "shs_eyes_first_peak_last_st")}
        hp = os.path.join(OUT_TEST, "narrate_heard_%s.json" % film)
        if os.path.exists(hp):
            with open(hp, encoding="utf-8") as fh:
                heard = json.load(fh)
            row["heard"] = " ".join(h["word"] for h in heard["heard"])
            row["heard_eyes_with_question_mark"] = any(N.letters(h["word"]) == "eyes" and "?" in h["word"] for h in heard["heard"])
            row["heard_as_written"] = sum(w["kind"] == "exact" for w in heard.get("words", []))
            row["script_words"] = len(heard.get("words", []))
        # against lift 0: the clock and the samples
        b = base["data"]
        row["same_duration"] = data["duration"] == b["duration"] and data["frames"] == b["frames"]
        row["same_word_times"] = [(w["start"], w["end"]) for w in data["words"]] == [(w["start"], w["end"]) for w in b["words"]]
        row["same_sentence_times"] = [(s["start"], s["end"]) for s in data["sentences"]] == \
            [(s["start"], s["end"]) for s in b["sentences"]]
        row["same_samples_count"] = len(audio) == len(base["audio"])
        diff = np.flatnonzero(audio != base["audio"]) if len(audio) == len(base["audio"]) else np.arange(len(audio))
        row["samples_differing"] = int(len(diff))
        if len(diff):
            row["differing_from_to_s"] = [round(float(diff[0]) / sr, 4), round(float(diff[-1]) / sr, 4)]
        row["lift_json"] = q.get("lift")
        row["onset_check"] = {k: data["onset_check"].get(k) for k in ("words", "median_ms", "max_ms", "within_1_frame")}
        row["loudness"] = {k: data["loudness"][k] for k in ("integrated_lufs", "true_peak_db")}
        rows[name] = row
        print("[lift] %-8s lift %-5s eyes: peak %+5.1f st, end %s Hz = %+5.1f st over blue, voiced to %.3f s (word ends %.3f), "
              "creak %3d ms | lead: rise %s end %s, SHS pitched %s ms unpitched %s ms | same clock %s %s, %d samples differ %s | heard: %s"
              % (name, q.get("lift", {}).get("semitones", 0) if q.get("lift") else 0, row.get("eyes_peak_st", 0), row.get("eyes_end_hz"),
                 row.get("eyes_end_st_over_blue", 0), row.get("eyes_voiced_until", 0), eyes["end"], row["eyes_creak_ms"],
                 lead_row.get("rise_st"), lead_row.get("end_st"), lead_row.get("shs_eyes_pitched_ms"),
                 lead_row.get("shs_eyes_unpitched_ms"), row["same_duration"], row["same_word_times"], row["samples_differing"],
                 row.get("differing_from_to_s", ""), row.get("heard")))
        for c in row["contour_20ms_st_over_blue"]:
            print("           %-5s %s" % (c["word"], " ".join(str(v) for v in c["st"])))
    with open(TABLE_JSON, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1, ensure_ascii=False)
    print("[lift] -> %s" % os.path.relpath(TABLE_JSON, ROOT))
    return 0


# ---------------------------------------------------------------------------------------------------------------

def main(argv):
    mode = argv[0] if argv else ""
    if mode == "reference":
        ref = reference()
        if ref is None:
            print("[lift] reference: not finished, run again")
            return 2
        print_reference(ref)
        print("[lift] -> %s" % os.path.relpath(REF_JSON, ROOT))
        return 0
    if mode == "methods":
        methods(tuple(float(a) for a in argv[1:]) or (3.5,))
        return 0
    if mode == "candidates":
        return candidates(argv[1:])
    if mode == "measure":
        return measure(argv[1:])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
