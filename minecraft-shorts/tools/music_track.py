"""The structure of a film's music track, and where to start it under a narration (numpy + ffmpeg, no Blender).

    $BPY -m tools.music_track [TRACK]                 # study: out/test/music_track_<track>.json + .png
    $BPY -m tools.music_track suggest FILM [TRACK] [--json '{"end": "b22", "fade_out": 1.2}']
                                                      # where the track's turnaround lands under FILM's narration for
                                                      #   every start on its beat grid; the best starts
         FILM = a film (narration/<film>.json; its own MUSIC is used: where it stops, its pauses) or the path of any
                narration json (out/test/narrate_tape/tape_hello.json); --json: MUSIC keys over the film's

TRACK defaults to assets/music/numbers_instrumental.mp3 (git-ignored: never commit it). Nothing here changes a film:
a film says where its music starts in its MUSIC literal ("start", seconds into the track at the film's t = 0).

The study measures, from the samples:
  per second    RMS, energy in five bands (sub 30-120 Hz, bass 120-300, mid 300-1k, presence 1-4k, air 4-16k),
                onset strength (spectral flux) and the number of onsets
  tempo         the beat period from the onset envelope's autocorrelation, refined as the grid (period and phase)
                on which the onsets are strongest; bar = 4 beats
  loop          the period after which the waveform repeats (cross-correlation to the sample, near 8 / 16 bars), and
                how alike every repeat is to the first
  phrases       per 2 bars of the loop: sub, bass and air energy against the loop's mean (which 2-bar phrases carry
                the low end) and the turnaround: the strongest sub-bass onset of the loop
  leading       the silence before the first sound (an mp3 starts with the encoder's delay); the loop and its bars
                are counted from that first sound (a track made as an intro starts on bar 1, beat 1)
suggest takes the narration's words and the engine's own duck curve (engine.post: music_phrases / duck_curve with
MUSIC_DEFAULTS, the rise graded by the pause) and, for each start on the beat grid inside one loop, lists the film times
of the turnaround hits and of the loop's restarts and whether each lands in a PAUSE (between two phrases or after the
last word: the hit is heard and covers no word; with how far the music is up there) or under speech, dipped. The
starts are ranked by: most hits in a pause where the music comes up 2 dB or more (a beat of the story), fewest hits
under speech, a start on a bar's first beat (the film opens on a downbeat), the most lift.
"""
import json
import os
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import post                                              # noqa: E402

TRACK = "assets/music/numbers_instrumental.mp3"
SR = 48000
BANDS = (("sub", 30, 120), ("bass", 120, 300), ("mid", 300, 1000), ("presence", 1000, 4000), ("air", 4000, 16000))


def _spectra(m, hop, win):
    n = (len(m) - win) // hop
    idx = np.arange(win)[None, :] + hop * np.arange(n)[:, None]
    spec = np.abs(np.fft.rfft(m[idx] * np.hanning(win), axis=1)) ** 2
    t = (np.arange(n) * hop + win / 2.0) / SR
    return t, spec, np.fft.rfftfreq(win, 1.0 / SR)


def _flux(spec, cols=None):
    s = np.log1p(1e3 * (spec if cols is None else spec[:, cols]))
    return np.concatenate([[0.0], np.maximum(0.0, np.diff(s, axis=0)).sum(axis=1)])


def _peaks(x, t, factor=2.5):
    thr = factor * np.median(x)
    return [i for i in range(1, len(x) - 1) if x[i] > x[i - 1] and x[i] >= x[i + 1] and x[i] > thr]


def study(track=TRACK, log=print):
    path = os.path.join(ROOT, track)
    x = post.decode_audio(path)
    m = x.mean(axis=1)
    out = {"track": track, "seconds": round(len(m) / float(SR), 3), "sha1": post.file_sha1(path)}
    first = int(np.flatnonzero(np.abs(m) > 10 ** (-60 / 20.0))[0])
    out["first_sound_s"] = round(first / float(SR), 4)
    out["integrated_lufs"] = round(post.integrated_lufs(x), 2)
    # ---- per second
    t, spec, f = _spectra(m, 1024, 2048)
    flux = _flux(spec)
    pk = np.array(_peaks(flux, t), dtype=int)
    rows = []
    for s in range(int(len(m) / SR)):
        k = (t >= s) & (t < s + 1)
        row = {"s": s, "rms_db": round(float(20 * np.log10(np.sqrt(np.mean(m[s * SR:(s + 1) * SR] ** 2)) + 1e-12)), 1),
               "onset_strength": round(float(flux[k].mean()), 1),
               "onsets": int(np.sum((t[pk] >= s) & (t[pk] < s + 1))) if len(pk) else 0}
        for name, a, b in BANDS:
            row[name + "_db"] = round(float(10 * np.log10(spec[k][:, (f >= a) & (f < b)].sum(axis=1).mean() + 1e-12)), 1)
        rows.append(row)
    out["per_second"] = rows
    # ---- tempo: autocorrelation of the onset envelope (5 ms hop), then the grid the onsets sit on
    t5, spec5, f5 = _spectra(m, 240, 1024)
    env = _flux(spec5)
    e = env - env.mean()
    size = 1
    while size < 2 * len(e):
        size *= 2
    ac = np.fft.irfft(np.abs(np.fft.rfft(e, size)) ** 2, size)[:len(e)]
    lags = np.arange(len(e)) * 240.0 / SR
    tops = [i for i in range(1, len(ac) - 1) if 0.3 <= lags[i] <= 1.5 and ac[i] > ac[i - 1] and ac[i] >= ac[i + 1]]
    tops.sort(key=lambda i: -ac[i])
    out["onset_periodicities_s"] = [round(float(lags[i]), 3) for i in tops[:6]]
    # the beat: the strongest periodicity between 0.45 and 0.9 s (67 to 133 BPM), refined with its phase
    p0 = float(lags[next(i for i in tops if 0.45 <= lags[i] <= 0.9)])
    span = min(len(m) / float(SR) - 1.0, 41.0)
    best = None
    for period in np.arange(p0 - 0.006, p0 + 0.006, 0.0002):
        for phase in np.arange(0.0, period, 0.002):
            idx = np.round((np.arange(phase, span, period) * SR - 512) / 240.0).astype(int)
            idx = idx[(idx >= 0) & (idx < len(env))]
            score = env[idx].mean()
            if best is None or score > best[0]:
                best = (score, period, phase)
    beat, phase = float(best[1]), float(best[2])
    # An onset grid cannot tell the beat from the half beat (this track's pattern runs in dotted quarters): the loop is
    # anchored on its FIRST SOUND instead, as a track made to be an intro starts on bar 1, beat 1. (Measured on Numbers:
    # its 2-bar phrases change there, 5.11 s after it, and its loudest sub-bass lands on the next loop's first beat.)
    grid_phase, phase = phase, out["first_sound_s"]
    # ---- loop: the waveform's own period, to the sample, near 8 and 16 bars
    a = m[int(1.0 * SR):int(1.0 * SR) + int(min(16.0, span / 2.5) * SR)]
    loops = []
    for bars in (8, 16):
        guess = bars * 4 * beat
        if 1.0 + guess + len(a) / float(SR) + 0.1 > len(m) / float(SR):
            continue
        lo, hi = int((guess - 0.08) * SR), int((guess + 0.08) * SR)
        seg = m[int(1.0 * SR) + lo:int(1.0 * SR) + hi + len(a)]
        size = 1
        while size < len(seg) + len(a):
            size *= 2
        c = np.fft.irfft(np.fft.rfft(seg, size) * np.conj(np.fft.rfft(a, size)), size)[:hi - lo + 1]
        j = int(np.argmax(c))
        b2 = m[int(1.0 * SR) + lo + j:int(1.0 * SR) + lo + j + len(a)]
        loops.append({"bars": bars, "seconds": round((lo + j) / float(SR), 5),
                      "correlation": round(float(np.dot(a, b2) / np.sqrt(np.dot(a, a) * np.dot(b2, b2))), 4)})
    loop = next((L["seconds"] for L in loops if L["correlation"] > 0.95), None)
    if loop:
        beat = loop / 32.0                       # (an 8-bar loop fixes the beat better than the onsets do)
    bar = 4 * beat
    out["tempo"] = {"bpm": round(60.0 / beat, 2), "beat_s": round(beat, 4), "bar_s": round(bar, 4),
                    "two_bars_s": round(2 * bar, 4), "first_downbeat_s": round(phase, 3),
                    "onset_grid_phase_s": round(grid_phase, 3),
                    "grid_onset_strength_vs_mean": round(float(best[0] / env.mean()), 2)}
    out["loop"] = {"candidates": loops, "seconds": loop, "bars": 8 if loop else None}
    # ---- every repeat against the first (best lag within +-30 ms: the repeats drift by a few ms)
    if loop:
        ref = m[int(phase * SR):int((phase + loop) * SR)]
        reps = []
        r = 0
        while phase + (r + 1) * loop <= len(m) / float(SR) + 0.01:
            s0 = int((phase + r * loop) * SR)
            bestc = (-2.0, 0)
            for lag in range(-1440, 1441, 24):
                y = m[max(0, s0 + lag):s0 + lag + len(ref)]
                if len(y) < len(ref):
                    continue
                cc = float(np.dot(ref[::8], y[::8]) / np.sqrt(np.dot(ref[::8], ref[::8]) * np.dot(y[::8], y[::8]) + 1e-30))
                bestc = max(bestc, (cc, lag))
            for lag in range(bestc[1] - 24, bestc[1] + 25):           # to the sample
                y = m[max(0, s0 + lag):s0 + lag + len(ref)]
                if len(y) == len(ref):
                    bestc = max(bestc, (float(np.dot(ref, y) / np.sqrt(np.dot(ref, ref) * np.dot(y, y) + 1e-30)), lag))
            y = m[s0:s0 + len(ref)]
            reps.append({"repeat": r, "at_s": round(phase + r * loop, 3), "correlation": round(bestc[0], 3),
                         "drift_ms": round(1000.0 * bestc[1] / SR, 1),
                         "level_db_vs_first": round(float(10 * np.log10(np.mean(y ** 2) / np.mean(ref ** 2))), 2)})
            r += 1
        out["loop"]["repeats"] = reps
        # ---- the phrases of one loop (2 bars each) and its turnaround
        L0 = m[int(phase * SR):int((phase + loop) * SR)]
        tl, sl, fl = _spectra(L0, 240, 2048)
        means = {name: sl[:, (fl >= a) & (fl < b)].sum(axis=1).mean() for name, a, b in BANDS}
        phrases = []
        for q in range(4):
            k = (tl >= q * 2 * bar) & (tl < (q + 1) * 2 * bar)
            row = {"bars": "%d-%d" % (2 * q + 1, 2 * q + 2), "loop_s": [round(q * 2 * bar, 3), round((q + 1) * 2 * bar, 3)]}
            for name, a, b in BANDS:
                row[name + "_db_vs_loop"] = round(float(10 * np.log10(sl[k][:, (fl >= a) & (fl < b)].sum(axis=1).mean()
                                                                      / means[name])), 1)
            phrases.append(row)
        out["loop"]["phrases"] = phrases
        # the turnaround: the loudest sub-bass of the loop (50 ms windows), from the moment it rises to within 6 dB
        sub = np.convolve(sl[:, (fl >= 30) & (fl < 120)].sum(axis=1), np.ones(10) / 10.0, mode="same")
        top = int(np.argmax(sub))
        rise = top
        while rise > 0 and sub[rise - 1] > sub[top] / 4.0:
            rise -= 1
        out["loop"]["turnaround_hit_loop_s"] = round(float(tl[rise]), 3)
        out["loop"]["turnaround_hit_track_s"] = round(phase + float(tl[rise]), 3)
        out["loop"]["turnaround_peak_db_vs_loop_sub"] = round(float(10 * np.log10(sub[top] / sub.mean())), 1)
        hits = []
        for i in _peaks(sub, tl, 1.0):
            if sub[i] > sub.mean() * 4.0 and (not hits or tl[i] - tl[hits[-1]] > 0.2):
                hits.append(i)                                     # (one per hit: peaks within 200 ms are the same)
        out["loop"]["sub_hits_loop_s"] = [round(float(tl[i]), 2) for i in hits]
    name = os.path.splitext(os.path.basename(track))[0]
    dst = os.path.join(ROOT, "out", "test", "music_track_%s.json" % name)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    _picture(m, out, os.path.join(ROOT, "out", "test", "music_track_%s.png" % name))
    T = out["tempo"]
    log("[track] %s: %.1f s, %.2f LUFS, first sound at %.3f s" % (track, out["seconds"], out["integrated_lufs"],
                                                                    out["first_sound_s"]))
    log("[track] tempo %.2f BPM: beat %.4f s, bar %.4f s, 2 bars %.4f s; first downbeat at %.3f s of the track"
        % (T["bpm"], T["beat_s"], T["bar_s"], T["two_bars_s"], T["first_downbeat_s"]))
    if loop:
        log("[track] one %d-bar loop of %.3f s, repeated: %s" % (8, loop, ", ".join(
            "%.1f s (r %.3f, %+.1f ms, %+.2f dB)" % (r["at_s"], r["correlation"], r["drift_ms"], r["level_db_vs_first"])
            for r in out["loop"]["repeats"])))
        for p in out["loop"]["phrases"]:
            log("[track]   bars %-4s %6.2f-%6.2f s of the loop: sub %+5.1f  bass %+5.1f  mid %+5.1f  presence %+5.1f  air %+5.1f dB"
                % (p["bars"], p["loop_s"][0], p["loop_s"][1], p["sub_db_vs_loop"], p["bass_db_vs_loop"],
                   p["mid_db_vs_loop"], p["presence_db_vs_loop"], p["air_db_vs_loop"]))
        log("[track]   turnaround: the loop's loudest sub-bass (%+.1f dB over its mean) rises at %.3f s of the loop (track "
            "%.3f s); the next loop starts %.3f s later. Sub-bass hits (6 dB over the mean) at %s s of the loop"
            % (out["loop"]["turnaround_peak_db_vs_loop_sub"], out["loop"]["turnaround_hit_loop_s"],
               out["loop"]["turnaround_hit_track_s"], loop - out["loop"]["turnaround_hit_loop_s"],
               out["loop"]["sub_hits_loop_s"]))
    log("[track] -> %s (+ .png)" % os.path.relpath(dst, ROOT))
    return out


def _picture(m, info, path):
    """Log-frequency spectrogram of the first 42 s with the beat grid (yellow), bar lines (red) and loop starts (blue)."""
    from PIL import Image, ImageDraw

    secs = min(42.0, len(m) / float(SR))
    t, spec, f = _spectra(m[:int(secs * SR)], 480, 2048)
    edges = np.geomspace(30, 16000, 161)
    rows = []
    for a, b in zip(edges[:-1], edges[1:]):
        k = (f >= a) & (f < b)
        rows.append(spec[:, k].mean(axis=1) if k.any() else spec[:, np.argmin(np.abs(f - (a + b) / 2))])
    r = 10 * np.log10(np.array(rows) + 1e-10)
    r = np.clip((r - (r.max() - 70)) / 70.0, 0, 1)[::-1]
    im = Image.fromarray((255 * r).astype(np.uint8)).convert("RGB").resize((len(t) * 2 // 2, 320), Image.NEAREST)
    d = ImageDraw.Draw(im)
    pps = im.size[0] / secs
    T = info["tempo"]
    k = 0
    while T["first_downbeat_s"] + k * T["beat_s"] < secs:
        x = int((T["first_downbeat_s"] + k * T["beat_s"]) * pps)
        d.line([(x, 0), (x, 319 if k % 4 == 0 else 8)], fill=(255, 60, 60) if k % 4 == 0 else (255, 200, 0))
        k += 1
    if info["loop"]["seconds"]:
        k = 0
        while T["first_downbeat_s"] + k * info["loop"]["seconds"] < secs:
            x = int((T["first_downbeat_s"] + k * info["loop"]["seconds"]) * pps)
            d.rectangle([x - 1, 0, x + 1, 319], fill=(80, 140, 255))
            k += 1
    for s in range(int(secs) + 1):
        d.line([(int(s * pps), 312), (int(s * pps), 319)], fill=(0, 255, 0))
    im.save(path)


def _narration(film):
    from engine import narration

    path = film if film.endswith(".json") else narration.json_path(film)
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return path, data


def suggest(film, track=TRACK, keys=None, log=print):
    name = os.path.splitext(os.path.basename(track))[0]
    src = os.path.join(ROOT, "out", "test", "music_track_%s.json" % name)
    if os.path.exists(src):
        with open(src, encoding="utf-8") as fh:
            info = json.load(fh)
    else:
        info = study(track, log)
    if not info["loop"]["seconds"]:
        log("[suggest] the track has no loop: nothing to place")
        return 1
    path, data = _narration(film)
    words = [(w["start"], w["end"]) for w in data["words"]]
    sents = [(s.get("id") or str(i), s["start"], s["end"], s["text"]) for i, s in enumerate(data["sentences"])]
    length = float(data["duration"])
    own = {}
    if not film.endswith(".json"):                              # a film: its own MUSIC (where it stops, its pauses)
        import render

        own = render.read_music(film) or {}
    spec = post.music_spec(dict(dict({"file": track}, **own), **(keys or {})))
    stop = length
    if isinstance(spec["end"], str):
        from engine import narration

        stop = (narration.load(film).sentence(spec["end"]).cut - 1) / float(data.get("fps", 24))
    elif spec["end"] is not None:
        stop = min(length, spec["end"])
    n = int(round(length * 1000))
    ph = post.music_phrases([(a, b) for a, b in words if a < stop], spec["min_pause"], stop)
    d = post.duck_curve(ph, n, 1000, spec["lookahead"], spec["hold"], spec["release"], spec["min_pause"],
                        spec["full_pause"], stop - spec["fade_out"])
    gaps = [(b0, a1) for (_a0, b0), (a1, _b1) in zip(ph[:-1], ph[1:])] + ([(ph[-1][1], stop)] if ph and
                                                                          ph[-1][1] < stop else [])
    T, L = info["tempo"], info["loop"]["seconds"]
    hit_in_loop, phase = info["loop"]["turnaround_hit_loop_s"], T["first_downbeat_s"]

    def where(tf):
        i = min(n - 1, max(0, int(tf * 1000)))
        s = next((x for x in sents if x[1] - 0.05 <= tf <= x[2] + 0.05), None)
        if tf >= stop - spec["fade_out"]:
            return "after the music (it stops at %.2f s)" % stop, s
        gap = next(((b0, a1) for b0, a1 in gaps if b0 <= tf <= a1), None)
        if gap is not None:
            return "UP %+.1f dB (pause %.2f s)" % (spec["duck"] * (1.0 - d[i]), gap[1] - gap[0]), s
        return ("under " + (s[0] if s else "speech")), s

    rows = []
    for k in range(32):                                        # every beat of one loop
        start = round(phase + k * T["beat_s"], 3)
        hits = [h for h in (phase + hit_in_loop - start + j * L for j in range(-1, 4)) if 0.0 <= h < length - 0.5]
        restarts = [r for r in (phase - start + j * L for j in range(0, 4)) if 0.3 <= r < length - 0.5]
        up = sum(where(h)[0].startswith("UP") for h in hits)
        rises = [spec["duck"] * (1.0 - d[min(n - 1, max(0, int(h * 1000)))]) for h in hits if where(h)[0].startswith("UP")]
        rows.append({"start": start, "beat": k, "hits": [(round(h, 2), where(h)[0]) for h in hits],
                     "loop_restarts": [(round(r, 2), where(r)[0]) for r in restarts], "hits_up": up,
                     "hits_on_a_beat_of_the_story": sum(1 for r in rises if r >= 2.0),
                     "hits_under_speech": sum(1 for h in hits if where(h)[0].startswith("under")),
                     "on_a_downbeat": k % 4 == 0, "music_up_at_hits_db": round(sum(rises), 2)})
    # 1. most hits in a pause where the music comes up 2 dB or more (a beat of the story: the hit is heard there),
    # 2. fewest hits under speech, 3. a start on a bar's first beat (the film opens on a downbeat), 4. the most lift
    rows.sort(key=lambda r: (-r["hits_on_a_beat_of_the_story"], r["hits_under_speech"], not r["on_a_downbeat"],
                             -r["music_up_at_hits_db"], r["start"]))
    log("[suggest] %s: %.2f s, %d sentences; track %s: beat %.4f s, bar %.4f s, loop %.3f s, turnaround hit at %.3f s "
        "of the loop" % (os.path.relpath(path, ROOT), length, len(sents), track, T["beat_s"], T["bar_s"], L, hit_in_loop))
    first = next(r for r in rows if r["beat"] == 0)
    log("[suggest]   start %.3f (the first downbeat on frame 1): hits %s; loop restarts %s"
        % (first["start"], first["hits"], first["loop_restarts"]))
    for r in rows[:5]:
        log("[suggest]   start %.3f (beat %2d%s): %d of %d turnaround hits in a pause (%d where the music is up 2 dB or "
            "more), %d under speech: %s; loop restarts %s"
            % (r["start"], r["beat"], ", a downbeat" if r["on_a_downbeat"] else "", r["hits_up"], len(r["hits"]),
               r["hits_on_a_beat_of_the_story"], r["hits_under_speech"], r["hits"], r["loop_restarts"]))
    log("[suggest]   (write the beat's time minus the fade-in, %.2f s, as MUSIC \"start\": the note on the beat then comes "
        "right after the fade-in, e.g. \"start\": %.2f for the first downbeat)" % (spec["fade_in"], first["start"] - spec["fade_in"]))
    out = {"narration": os.path.relpath(path, ROOT), "track": track, "tempo": T, "loop_s": L,
           "turnaround_hit_loop_s": hit_in_loop, "first_downbeat": first, "best": rows[:5], "all": rows}
    dst = os.path.join(ROOT, "out", "test", "music_suggest_%s.json" % os.path.splitext(os.path.basename(path))[0])
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    log("[suggest] -> %s" % os.path.relpath(dst, ROOT))
    return 0


if __name__ == "__main__":
    argv = sys.argv[1:]
    if argv and argv[0] == "suggest":
        if len(argv) < 2:
            print(__doc__)
            sys.exit(1)
        extra = json.loads(argv[argv.index("--json") + 1]) if "--json" in argv else None
        rest = [a for i, a in enumerate(argv[2:], 2) if a != "--json" and argv[i - 1] != "--json"]
        sys.exit(suggest(argv[1], *(rest[:1] or [TRACK]), keys=extra))
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    study(*(argv[:1] or [TRACK]))
    sys.exit(0)
