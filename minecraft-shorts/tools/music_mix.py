"""Listening candidates and proofs for the music under the narration (engine/post.py mix_music, render.py "Music").

    $BPY -m tools.music_mix selftest            # the mix on synthetic sound (no track needed): length, start at t = 0,
                                                #   the voice centred and untouched, bed / duck levels, smooth ramps, no
                                                #   rise in short gaps, the rise graded by the pause (nothing at
                                                #   min_pause, half at 1.0 s, all from full_pause), no swell into the
                                                #   fade-out, programme loudness, true peak, the stop rules,
                                                #   determinism. Every check prints ok / FAILED.
    $BPY -m tools.music_mix candidates          # the scratch film of tools/narrate_tape.py (The Hello in the client's
                                                #   voice, `narrate_tape encode --music --frozen` first: its music-free
                                                #   copy is the picture) mixed at each level of CANDIDATES ->
                                                #   out/test/music_mix_<name>.mp4, measured with narration_sync's music
                                                #   report -> out/test/music_mix_report.json
    $TTS tools/music_mix.py hear                # the recogniser on every candidate (narrate.hear): word errors per level
    $BPY -m tools.music_mix candidates --measure    # the report again, on the files as they are (nothing mixed):
                                                #   with the recogniser's word errors on each level and on the voice alone
    $BPY -m tools.music_mix film FILM [--json '{"start": 10.29, ...}']
                                                # a film's own narration (narration/<film>.json, checked against its
                                                #   NARRATION) mixed with its MUSIC (or the track with these keys), BEFORE
                                                #   it has frames: the speech-to-music report on the exact stems and an
                                                #   audio-only listening file out/test/music_film_<film>[_<tag>].m4a

The candidates share everything but "bed" and "duck" (engine.post.MUSIC_DEFAULTS for the rest). out/test is not in the
repository: the mp4s carry the copyrighted track and stay there.
"""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

TRACK = "assets/music/numbers_instrumental.mp3"
CANDIDATES = {                       # name: MUSIC keys over the defaults (bed -10 LU, duck 5 dB)
    "under": {"bed": -13.0, "duck": 5.0},
    "default": {},
    "forward": {"bed": -7.0, "duck": 4.0},
}
OUT = os.path.join(ROOT, "out", "test")


def _tape():
    """(name, Narration, voice copy mp4) of the scratch film, its spec frozen (tools/narrate_tape.py --frozen)."""
    from engine import narration as N
    from tools import narrate_tape as NT

    NT.settings(["--frozen"])
    name, spec = NT.redirect("hello", "am_adam", 1.35)
    return name, N.load(name, spec), NT.voice_mp4_path(name)


def candidates(log=print):
    import numpy as np

    from engine import post
    from tools import narration_sync as S

    name, nar, voice_mp4 = _tape()
    if not os.path.exists(voice_mp4):
        raise SystemExit("%s is missing: run `$BPY -m tools.narrate_tape encode --music --frozen` first"
                         % os.path.relpath(voice_mp4, ROOT))
    report = {"film": name, "picture_and_voice_from": os.path.relpath(voice_mp4, ROOT), "candidates": {}}
    try:
        with open(os.path.join(OUT, "music_mix_report.json"), encoding="utf-8") as f:
            old = json.load(f).get("candidates", {})
    except (OSError, ValueError):
        old = {}
    words = [(w.start, w.end) for w in nar.words]
    for cname, keys in CANDIDATES.items():
        spec = post.music_spec(dict({"file": TRACK}, **keys))
        mp4 = os.path.join(OUT, "music_mix_%s.mp4" % cname)
        t0 = time.time()
        if "--measure" in sys.argv and os.path.exists(mp4):
            info = (old.get(cname) or {}).get("mix")                 # (as made: the file is measured as it is)
        else:
            mix, info = post.mix_music(nar.wav, words, spec, nar.frames, nar.fps)
            tmp = mp4[:-4] + ".part.wav"
            try:
                post.write_wav(tmp, mix)
                post.mux_audio(voice_mp4, tmp, mp4, centred=True)
            finally:
                if os.path.exists(tmp):
                    os.remove(tmp)
        problems = []
        stereo = S.decode_audio(mp4, 48000, 2)
        lufs, tp = S.ebur128(mp4)
        music = S.music_checks(mp4, voice_mp4, nar, stereo, nar.fps, problems, spec)
        music["recogniser"] = S.heard_on_both(name, nar, mp4, voice_mp4, problems)
        mono = S.decode_audio(mp4, S.SR, 1)
        lag, corr = S.lag_of(mono, S.decode_audio(nar.wav, S.SR, 1))
        report["candidates"][cname] = {
            "file": os.path.relpath(mp4, ROOT), "spec": spec, "mix": info, "integrated_lufs": lufs, "true_peak_db": tp,
            "lag_ms": round(1000 * lag, 3), "correlation_with_the_voice": round(corr, 4), "report": music,
            "problems": problems, "seconds": round(time.time() - t0, 1)}
        w = music["voice_minus_music_in_speech_lu"]
        rec = music["recogniser"]
        log("[mix] %-8s bed %+5.1f duck %4.1f -> %s: %.1f LUFS %.1f dBTP; voice - music in speech: 400 ms %.1f (p10 %.1f), "
            "3 s %.1f (p10 %.1f), phone 400 ms %.1f (p10 %.1f), 3 s %.1f (p10 %.1f); 1-4 kHz bands >= %.1f dB; music "
            "%.1f LUFS under speech, up %+.1f dB in pauses (max %+.1f); limiter %.2f dB; recogniser %s"
            % (cname, spec["bed"], spec["duck"], os.path.relpath(mp4, ROOT), lufs, tp, w["400ms"]["median"],
               w["400ms"]["p10"], w["3s"]["median"], w["3s"]["p10"], w["400ms_phone"]["median"], w["400ms_phone"]["p10"],
               w["3s_phone"]["median"], w["3s_phone"]["p10"], min(music["voice_minus_music_1_4khz_bands_db"].values()),
               music["music_in_speech_lufs"], music["music_rise_in_pauses_db"]["median"],
               music["music_rise_in_pauses_db"]["max"], (info or {}).get("limiter", {}).get("max_reduction_db", float("nan")),
               "%d / %d words wrong (voice alone %d)" % (rec["mix"]["word_errors"], rec["mix"]["words"],
                                                         rec["voice"]["word_errors"])
               if rec.get("mix") and rec.get("voice") else "not run (`$TTS tools/music_mix.py hear`)"))
        if problems:
            log("[mix]          problems: " + "; ".join(problems))
    dst = os.path.join(OUT, "music_mix_report.json")
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)
    log("[mix] -> %s" % os.path.relpath(dst, ROOT))
    return 0


def film(name, keys=None, tag="", log=print):
    """Mix a film's narration with its MUSIC (or `keys`) and measure it on the exact stems; no frames needed."""
    import numpy as np

    import render
    from engine import narration as N
    from engine import post
    from tools import narration_sync as S

    nar = N.load(name)
    music = dict(keys) if keys is not None else (render.read_music(name) or {})
    spec = post.music_spec(dict({"file": TRACK}, **music))
    stop = spec["end"]
    if isinstance(stop, str):
        stop = (nar.sentence(stop).cut - 1) / float(nar.fps)
    meta = post.read_meta(name) or {}
    fades = meta.get("fades") if meta.get("frame_end", 0) - meta.get("frame_start", 1) + 1 == nar.frames else None
    mix, info = post.mix_music(nar.wav, [(w.start, w.end) for w in nar.words], spec, nar.frames, nar.fps,
                               stop=stop, fades=fades)
    v = post.decode_audio(nar.wav, ["aresample=%d" % post.AUDIO_RATE], channels=1)[:len(mix), 0]
    v = np.pad(v, (0, len(mix) - len(v)))
    g = float(np.dot(mix.mean(axis=1), v) / np.dot(v, v))
    voice = np.stack([g * v, g * v], axis=1)
    rep = S.speech_music_report(voice, mix - voice, nar.words, min_pause=spec["min_pause"])
    dst = os.path.join(OUT, "music_film_%s%s.m4a" % (name, "_" + tag if tag else ""))
    tmp = dst[:-4] + ".part.wav"
    try:
        post.write_wav(tmp, mix)
        import subprocess

        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-c:a", "aac", "-b:a", post.AUDIO_BITRATE, "-aac_pns",
                        "0", "-aac_is", "0", "-aac_ms", "1", dst], check=True)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    w = rep["voice_minus_music_in_speech_lu"]
    log("[mix] %s %s: %.2f s, %s; music %s from %.2f s, stops at %.2f s (%s), fades from the film: %s"
        % (name, json.dumps(music, sort_keys=True), nar.duration, nar.voice + (" x%.2f" % nar.tape_speed if nar.tape_speed != 1.0 else ""),
           spec["file"], spec["start"], info["stops_at"], info["stop_reason"], bool(fades)))
    log("[mix]   voice - music in speech: 400 ms %.1f (p10 %.1f), 3 s %.1f (p10 %.1f), phone 400 ms %.1f (p10 %.1f), 3 s %.1f "
        "(p10 %.1f); 1-4 kHz bands >= %.1f dB; music %.1f LUFS under speech, up %+.1f dB in pauses (max %+.1f); "
        "programme %.2f LUFS, %.2f dBTP, limiter %.2f dB -> %s"
        % (w["400ms"]["median"], w["400ms"]["p10"], w["3s"]["median"], w["3s"]["p10"], w["400ms_phone"]["median"],
           w["400ms_phone"]["p10"], w["3s_phone"]["median"], w["3s_phone"]["p10"],
           min(rep["voice_minus_music_1_4khz_bands_db"].values()), rep["music_in_speech_lufs"],
           rep["music_rise_in_pauses_db"]["median"], rep["music_rise_in_pauses_db"]["max"], post.integrated_lufs(mix),
           info["true_peak_dbtp"], info["limiter"]["max_reduction_db"], os.path.relpath(dst, ROOT)))
    with open(dst[:-4] + ".json", "w", encoding="utf-8") as f:
        json.dump({"film": name, "music": music, "spec": spec, "mix": info, "report": rep}, f, indent=1)
    return 0


def hear(log=print):
    """TTS interpreter: the recogniser on every candidate and on the music-free copy."""
    from tools import narrate as T
    from tools import narrate_tape as NT

    NT.settings(["--frozen"])
    name, _spec = NT.redirect("hello", "am_adam", 1.35)
    eng = T.Engines(2)
    for path in [os.path.join(OUT, "music_mix_%s.mp4" % c) for c in CANDIDATES] + [NT.voice_mp4_path(name)]:
        if os.path.exists(path):
            T.hear(eng, path, name, log=log)
    return 0


def selftest(log=print):
    """The mix on synthetic sound: a 'voice' of tone bursts (the words) and a stereo 'track' of noise and chords."""
    import numpy as np

    from engine import post

    sr = post.AUDIO_RATE
    rng = np.random.default_rng(7)
    d = os.path.join(OUT, "music_mix_selftest")
    os.makedirs(d, exist_ok=True)
    fps, frames = 24, 24 * 12
    n = frames * 2000
    # the voice: 'words' of 0.18 s with 0.05 s gaps in phrases; pauses of 0.3 (short) and 1.2 s (a real pause)
    words, t = [], 0.3
    for count, pause in ((6, 0.3), (5, 1.2), (6, 0.3), (4, 1.6), (5, None)):
        for _ in range(count):
            words.append((round(t, 4), round(t + 0.18, 4)))
            t += 0.23
        t += (pause or 0.0) - 0.05
    v = np.zeros(int(round(11.0 * 24000)))
    tt = np.arange(len(v)) / 24000.0
    for a, b in words:
        k = (tt >= a) & (tt < b)
        v[k] = 0.25 * np.sin(2 * np.pi * 220 * tt[k]) * np.sin(np.pi * (tt[k] - a) / (b - a)) + \
            0.12 * np.sin(2 * np.pi * 1700 * tt[k]) * np.sin(np.pi * (tt[k] - a) / (b - a))
    voice_wav = post.write_wav(os.path.join(d, "voice.wav"), v[:, None], 24000)
    # the 'track': 20 s of stereo pink-ish noise and chords, steady
    m_t = np.arange(20 * sr) / float(sr)
    noise = np.cumsum(rng.standard_normal((len(m_t), 2)), axis=0)
    noise -= np.convolve(noise[:, 0], np.ones(480) / 480.0, mode="same")[:, None]
    chord = sum(np.sin(2 * np.pi * f * m_t) for f in (196.0, 247.0, 294.0))[:, None] * np.array([[0.7, 0.4]])
    track = 0.02 * noise / np.abs(noise).max() + 0.1 * chord
    track_rel = os.path.relpath(post.write_wav(os.path.join(d, "track.wav"), track), ROOT)
    checks = {}
    spec = post.music_spec({"file": track_rel, "start": 2.0})
    mix, info = post.mix_music(voice_wav, words, spec, frames, fps)
    mix2, _info = post.mix_music(voice_wav, words, spec, frames, fps)
    checks["deterministic (two mixes, the same samples)"] = bool(np.array_equal(mix, mix2))
    checks["exactly the film's length (%d samples)" % n] = mix.shape == (n, 2)
    voice = post.decode_audio(voice_wav, ["aresample=%d" % sr], channels=1)[:n, 0]
    voice = np.pad(voice, (0, n - len(voice)))
    g = 10 ** (info["programme_trim_db"] / 20.0)
    side = (mix[:, 0] - mix[:, 1]) / 2.0
    checks["the voice is centred: nothing of it in L - R (< -80 dB)"] = \
        abs(float(np.dot(side, voice)) / float(np.dot(voice, voice))) < 1e-4
    lim = info["limiter"]["max_reduction_db"]
    music = mix - g * voice[:, None]               # (exact where the limiter did nothing)
    pure = post.decode_audio(os.path.join(ROOT, track_rel), ["atrim=start_sample=%d:end_sample=%d" % (2 * sr, 2 * sr + n)])
    ratio = np.sqrt(np.convolve((music ** 2).sum(axis=1), np.ones(480) / 480.0, mode="same")
                    / np.maximum(np.convolve((pure[:n] ** 2).sum(axis=1), np.ones(480) / 480.0, mode="same"), 1e-20))
    gain_db = 20 * np.log10(np.maximum(ratio, 1e-9)) - info["programme_trim_db"]
    at = lambda s: float(np.median(gain_db[int((s - 0.02) * sr):int((s + 0.02) * sr)]))     # noqa: E731
    ph = post.music_phrases(words, spec["min_pause"], frames / float(fps))
    checks["phrases: %d (short gaps joined, film start and end held)" % len(ph)] = len(ph) == 3 and ph[0][0] < 0
    speech_at = (words[2][0] + words[2][1]) / 2.0
    long_pause = words[20][1] + spec["hold"] + spec["release"] + 0.1     # (on the plateau of the 1.55 s pause)
    mid_pause = words[10][1] + spec["hold"] + spec["release"] + 0.075   # (the middle of the 1.15 s pause's plateau)
    short_gap = (words[5][1] + words[6][0]) / 2.0
    under, up, mid = at(speech_at), at(long_pause), at(mid_pause)
    graded = post.pause_grade(words[11][0] - words[10][1], spec["min_pause"], spec["full_pause"])
    checks["music under speech = bed - duck (%.2f dB vs %.2f)" % (under, info["music_gain_db"] - spec["duck"])] = \
        abs(under - (info["music_gain_db"] - spec["duck"])) < 0.3
    checks["music in a 1.55 s pause = bed (%.2f dB vs %.2f)" % (up, info["music_gain_db"])] = \
        abs(up - info["music_gain_db"]) < 0.3
    checks["music in a 1.15 s pause up by its grade %.3f of the duck (%.2f dB vs %.2f)"
           % (graded, mid - under, graded * spec["duck"])] = abs(mid - under - graded * spec["duck"]) < 0.3
    checks["no rise in a 0.3 s gap (%.2f dB)" % (at(short_gap) - under)] = abs(at(short_gap) - under) < 0.3
    # the grade on its own: a pause of exactly min_pause lifts nothing, a little longer a little, 1.0 s half (the
    # geometry lets 1.0 s come fully up: hold + release + lookahead), full_pause and longer all of it
    sr_c, rises = 1000, {}
    for p in (spec["min_pause"], spec["min_pause"] + 0.01, 1.0, spec["full_pause"], 2.0):
        c = post.duck_curve([[0.0, 1.0], [1.0 + p, 2.0 + p]], int((3.0 + p) * sr_c), sr_c, spec["lookahead"],
                            spec["hold"], spec["release"], spec["min_pause"], spec["full_pause"])
        rises[p] = round(float(spec["duck"] * (1.0 - c[int(1.0 * sr_c):int((1.0 + p) * sr_c)].min())), 3)
    vals = list(rises.values())
    checks["the rise grows with the pause, continuous at min_pause: %s dB" % rises] = \
        vals[0] == 0.0 and 0.0 < vals[1] < 0.02 and abs(vals[2] - 0.5 * spec["duck"]) < 0.02 \
        and abs(vals[3] - spec["duck"]) < 0.01 and abs(vals[4] - spec["duck"]) < 0.01
    curve = post.duck_curve(ph, n, sr, spec["lookahead"], spec["hold"], spec["release"], spec["min_pause"],
                            spec["full_pause"], frames / float(fps) - spec["fade_out"])
    step = float(np.abs(np.diff(curve)).max()) * spec["duck"]
    checks["smooth ramps: largest step between two samples %.5f dB" % step] = step < 0.01
    first_word = words[0][0]
    checks["dipped from the film's first sample (the first word at %.2f s)" % first_word] = curve[0] == 1.0
    lead = post.duck_curve(post.music_phrases([(a + 1.0, b + 1.0) for a, b in words], spec["min_pause"], 12.0),
                           n, sr, spec["lookahead"], spec["hold"], spec["release"], spec["min_pause"],
                           spec["full_pause"], 12.0 - spec["fade_out"])
    checks["a lead of 1.3 s: the music starts up and dips %.2f s before the first word" % spec["lookahead"]] = \
        lead[0] == 0.0 and lead[int((first_word + 1.0 - spec["lookahead"]) * sr) - 1] == 0.0 \
        and lead[int((first_word + 1.0) * sr)] == 1.0
    head = np.abs(mix[:int(spec["fade_in"] * sr)] - g * voice[:int(spec["fade_in"] * sr), None])
    checks["the music starts at t = 0 with its fade-in (first sample 0, sound within 30 ms)"] = \
        abs(float(music[0, 0])) < 1e-6 and float(head.max()) > 1e-4
    tail = music[int((frames / float(fps) - 0.01) * sr):]
    checks["the music has faded out by the film's end"] = float(np.abs(tail).max()) < 1e-3
    lufs = post.integrated_lufs(mix)
    checks["programme %.2f LUFS (-16 +- 0.1)" % lufs] = abs(lufs + 16.0) < 0.1
    tp = post.true_peak_db(mix)
    checks["true peak %.2f dBTP <= %.1f (limiter %.2f dB)" % (tp, post.MIX_CEILING_DBTP, lim)] = tp <= post.MIX_CEILING_DBTP + 0.01
    # a stop in the middle (MUSIC "end"), and a final black from the film's fades: the earlier one wins
    stop_spec = post.music_spec({"file": track_rel, "start": 2.0, "fade_out": 0.05})
    mix_s, info_s = post.mix_music(voice_wav, words, stop_spec, frames, fps, stop=6.0,
                                   fades=[[10.0, 10.5, 1.0, 0.0], [10.5, 12.0, 0.0, 0.0]])
    after = mix_s[int(6.0 * sr):] - 10 ** (info_s["programme_trim_db"] / 20.0) * voice[int(6.0 * sr):, None]
    checks["\"end\" 6.0 with fade_out 0.05: silent from 6.0 s (%s; what is left is the voice, %.1e)"
           % (info_s["stop_reason"], float(np.abs(after).max()))] = float(np.abs(after).max()) < 2e-3 \
        and info_s["stops_at"] == 6.0
    mix_b, info_b = post.mix_music(voice_wav, words, spec, frames, fps, fades=[[10.0, 10.5, 1.0, 0.0], [10.5, 12.0, 0.0, 0.0]])
    checks["a film ending in black from 10.5 s: the music has stopped there (%s at %.2f)"
           % (info_b["stop_reason"], info_b["stops_at"])] = info_b["stops_at"] == 10.5
    # a stop inside the 1.15 s pause (4.0 s): the phrase after it must not dip the music before it stops
    _m, info_p = post.mix_music(voice_wav, words, stop_spec, frames, fps, stop=4.0)
    held = post.music_phrases([(a, b) for a, b in words if a < 4.0], spec["min_pause"], 4.0)
    dip = post.duck_curve(held, n, sr, spec["lookahead"], spec["hold"], spec["release"], spec["min_pause"],
                          spec["full_pause"], 4.0 - stop_spec["fade_out"])
    tail_d = dip[int((held[-1][1] + spec["hold"]) * sr):int(3.95 * sr)]
    checks["a stop in a pause: no dip for the words after it (%d phrases; from the last word to 3.95 s the music only "
           "comes up: %s)" % (info_p["phrases"], bool(np.all(np.diff(tail_d) <= 1e-12)))] = \
        info_p["phrases"] == len(held) == 1 and bool(np.all(np.diff(tail_d) <= 1e-12))
    # no swell into the fade-out: "end" 1.0 s after the last word with a 0.8 s fade (it begins 0.2 s after the word,
    # sooner than min_pause): the music stays where it was under the words and drains; with a long silence it comes up
    for fade, label in ((0.8, "drains"), (0.2, "comes up first")):
        last_end = words[10][1]
        st = last_end + 1.0 if fade == 0.8 else last_end + 1.6
        fspec = post.music_spec({"file": track_rel, "start": 2.0, "fade_out": fade})
        m_f, info_f = post.mix_music(voice_wav, words, fspec, frames, fps, stop=st)
        mus = m_f - 10 ** (info_f["programme_trim_db"] / 20.0) * voice[:, None]
        env = np.sqrt(np.convolve((mus ** 2).sum(axis=1), np.ones(480) / 480.0, mode="same"))
        ref = np.sqrt(np.convolve((pure[:n] ** 2).sum(axis=1), np.ones(480) / 480.0, mode="same"))
        g_f = 20 * np.log10(np.maximum(env, 1e-12) / np.maximum(ref, 1e-12)) - info_f["programme_trim_db"]
        seg = g_f[int((last_end + 0.02) * sr):int((st - (fade if fade < 0.5 else 0.05)) * sr)]
        rise = float(seg.max() - g_f[int((last_end - 0.1) * sr)]) if len(seg) else 0.0
        ok = rise < 0.3 if fade == 0.8 else rise > 0.5 * spec["duck"]
        checks["\"end\" %.1f s after the last word, fade_out %.1f: it %s (largest rise over its level under the words "
               "%.2f dB; %s)"
               % (st - last_end, fade, label, rise, "the last pause, its rise: %s" % (info_f["pause_rises_s_db"][-1:] or "none"))] = ok
    # the spec
    bad = 0
    for wrong in ({"file": "/abs.mp3"}, {"file": "a.mp3", "bed": 3}, {"file": "a.mp3", "loud": 1}, {"file": "a.mp3", "end": -1},
                  {"file": "a.mp3", "min_pause": 1.0, "full_pause": 0.8}):
        try:
            post.music_spec(wrong)
        except ValueError:
            bad += 1
    checks["music_spec refuses 5 wrong specs and takes None / {} as no music"] = \
        bad == 5 and post.music_spec(None) is None and post.music_spec({}) is None
    for what, good in checks.items():
        log("  %-6s %s" % ("ok" if good else "FAILED", what))
    if "--keep" not in sys.argv:
        for fn in ("voice.wav", "track.wav"):
            os.remove(os.path.join(d, fn))
        os.rmdir(d)
    log("[mix] selftest %s (%d checks)" % ("passed" if all(checks.values()) else "FAILED", len(checks)))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "film" and len(sys.argv) > 2:
        extra = json.loads(sys.argv[sys.argv.index("--json") + 1]) if "--json" in sys.argv else None
        tag = sys.argv[sys.argv.index("--tag") + 1] if "--tag" in sys.argv else ""
        sys.exit(film(sys.argv[2], extra, tag))
    if mode not in ("selftest", "candidates", "hear"):
        print(__doc__)
        sys.exit(1)
    sys.exit({"selftest": selftest, "candidates": candidates, "hear": hear}[mode]())
