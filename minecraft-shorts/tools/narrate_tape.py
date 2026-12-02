"""Proofs of the narrator's TAPE SPEED (engine/narration.py "tape_speed", tools/narrate.py tape_speed_up).

The client's narrator is Kokoro's am_adam spoken at speed 1.0 and then PLAYED 1.35 times faster with the pitch rising
by the same factor (CapCut's speed x1.35 with "pitch": the reels' ElevenLabs "Adam"). The sample the client approved
(am_adam_x135p.wav) was made from am_adam.wav with ffmpeg's asetrate=24000*1.35 + aresample to 48 kHz, AND ffmpeg's
dynamic loudnorm=I=-16:TP=-1.5:LRA=11 after it (found by rebuilding it: the same file, sha1 for sha1; REF_APPROVED).
The tape is the voice; loudnorm only shapes its loudness, which a film gets from the narrator's own levelling and
limiter instead. These commands prove the narrator's own version:

    $TTS tools/narrate_tape.py verify [SOURCE.wav APPROVED.wav]
        tape_speed_up() against ffmpeg's asetrate+aresample on the approved sample's source: length to the sample,
        lag, correlation, difference, energy per band. Then against the APPROVED FILE itself, separately: the whole
        file (correlation 0.9945: the loudnorm), every 50 ms window (the gain loudnorm put there, -1.0 .. +2.2 dB,
        and the correlation, 0.99998 median), the recipe rebuilt from the source, and tape_speed_up() followed by
        the same loudnorm (0.999995). Clicks at known instants land at t / k; the length rule against ffmpeg on
        other lengths and tape speeds. Each check prints ok / FAILED. -> out/test/narrate_tape_verify.json
        The two files: the session scratchpad's voicetest/ when it is there, else the copies verify keeps in
        out/test/narrate_tape/reference/, else REBUILT there from REF_SOURCE / REF_APPROVED (Kokoro and ffmpeg are
        deterministic: on this machine both rebuilt files have the approved files' sha1s, which verify checks).
    $TTS tools/narrate_tape.py speak [FILM] [--voice V] [--tape-speed K]     (default: hello, am_adam, 1.35)
        FILM's NARRATION with that voice and tape speed, spoken by narrate() as a SCRATCH film 'tape_<film>' into
        out/test/narrate_tape/ (nothing is written under narration/ or films/), then measured: length, pace, the
        shortest word and caption in frames (engine.narration.prove), the sentence lengths, and the recogniser's
        free transcript of the wav against the script. -> out/test/narrate_tape/tape_<film>_proof.json
    $BPY -m tools.narrate_tape encode [FILM] [...]   synthetic frames (a dark gradient and a moving square) as long
                                                    as the narration, with its captions, through render.py --encode
                                                    and the wav: a film's own path. Resumable: repeat it until it
                                                    says "encoded" (out/preview/tape_<film>_180x320_1spp.mp4)
    $TTS tools/narrate_tape.py hear [FILM] [...]     the recogniser on that mp4's audio, the script's words located
                                                    in it (narrate.hear): what narration_sync compares as 'heard'
    $BPY -m tools.narrate_tape sync [FILM] [...]     tools.narration_sync on the mp4: container, loudness, lag and
                                                    drift against the wav, every caption against the json, against
                                                    the clearly audible voice and against the recogniser

The narration directory is redirected to out/test/narrate_tape and the film's spec is handed over with the voice
and tape speed set (as tools/narration_minute.py does), so narration.load works on the scratch film in both
interpreters. The same flags must be given to every step.

MUSIC (render.py "Music", engine/post.py mix_music). With --music the scratch film declares MUSIC (it has no module:
render.read_music is replaced for it, as narration.read_spec is):
    --music                     {"file": "assets/music/numbers_instrumental.mp3"}: every other key at its default
    --music-json '{"file": ..., "bed": -12, ...}'      any MUSIC literal
  encode then goes through the film's own narration path (no --audio) and writes BOTH files of a film with music:
  out/preview/tape_<film>_180x320_1spp.mp4 (voice only: the same bytes as without --music) and
  out/preview/music/tape_<film>_180x320_1spp_music.mp4 (the same picture, voice + music; git-ignored); hear hears
  both; sync proves the mix (narration_sync's music mode, which proves the other beside it). Without --music every
  step is what it always was.
  --frozen: the spec the scratch film WAS spoken from (its json), not the film's NARRATION as it is now, so that
  encode / hear / sync still work while somebody edits the film's text.
"""
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import narration as N                                    # noqa: E402

DIR = os.path.join(ROOT, "out", "test", "narrate_tape")
RES, SAMPLES = (180, 320), 1                    # synthetic frames; render.py upscales them to 1080x1920 as always
VARIANT = "%dx%d_%dspp" % (RES[0], RES[1], SAMPLES)
VOICETEST = "/tmp/claude-0/-home-user-Project-2-/be90bb9d-3fc7-572c-941a-ff79c8b6ef48/scratchpad/voicetest"
_read_spec = N.read_spec


MUSIC_DEFAULT = {"file": "assets/music/numbers_instrumental.mp3"}
OPTIONS = {"music": None, "frozen": False}       # set by settings(): --music / --music-json, --frozen


def settings(argv):
    """(film, voice, tape speed) from the command line: [FILM] [--voice V] [--tape-speed K] [--music | --music-json J]
    [--frozen] (the last two are kept in OPTIONS)."""
    film, voice, tape, rest = "hello", "am_adam", 1.35, list(argv)
    if "--music-json" in rest:
        i = rest.index("--music-json")
        OPTIONS["music"] = json.loads(rest[i + 1])
        del rest[i:i + 2]
    if "--music" in rest:
        rest.remove("--music")
        OPTIONS["music"] = OPTIONS["music"] or dict(MUSIC_DEFAULT)
    if "--frozen" in rest:
        rest.remove("--frozen")
        OPTIONS["frozen"] = True
    if "--voice" in rest:
        i = rest.index("--voice")
        voice = rest[i + 1]
        del rest[i:i + 2]
    if "--tape-speed" in rest:
        i = rest.index("--tape-speed")
        tape = float(rest[i + 1])
        del rest[i:i + 2]
    if rest:
        film = N.film_name(rest[0])
    return film, voice, N.tape_speed_of(tape)


def frozen_spec(film):
    """The spec the scratch film 'tape_<film>' was spoken from, rebuilt from the normalised spec its json keeps (the
    same hash: checked). Raises SystemExit when it cannot be rebuilt (a spec with its own "say")."""
    with open(os.path.join(DIR, "tape_%s.json" % film), encoding="utf-8") as f:
        data = json.load(f)
    norm = data["spec"]
    spec = {k: v for k, v in norm.items() if k not in ("version", "lines")}
    spec["lines"] = [{k: ln[k] for k in ("id", "text", "pause", "speed") if ln.get(k) is not None}
                     for ln in norm["lines"]]
    spec["lines"][-1].pop("pause", None)                     # (the last sentence has no pause after it)
    if N.spec_hash(spec) != data["spec_hash"]:
        raise SystemExit("--frozen: the spec of out/test/narrate_tape/tape_%s.json cannot be rebuilt (hash %s, the json "
                         "says %s): speak the scratch film again" % (film, N.spec_hash(spec), data["spec_hash"]))
    return spec


def redirect(film, voice, tape):
    """Point engine.narration at the scratch film 'tape_<film>': its own directory, the film's text with this voice
    and tape speed as its spec. Returns (name, spec)."""
    os.makedirs(DIR, exist_ok=True)
    spec = dict(_read_spec(film), voice=voice, tape_speed=tape)
    if OPTIONS["frozen"]:
        spec = frozen_spec(film)
    N.NARRATION_DIR = DIR
    N.read_spec = lambda _name: spec
    return "tape_%s" % film, spec


def mp4_path(name):
    return os.path.join(ROOT, "out", "preview", "%s_%s.mp4" % (name, VARIANT))


def voice_mp4_path(name):
    """The film without music (an encode with --music writes it exactly as an encode without: mp4_path)."""
    return mp4_path(name)


def music_mp4_path(name):
    """The film WITH music that an encode with --music writes (engine.post.music_mp4_path of mp4_path)."""
    return os.path.join(ROOT, "out", "preview", "music", "%s_%s_music.mp4" % (name, VARIANT))


# ---------------------------------------------------------------------------------------------------------------
# verify: the resampler against ffmpeg and the approved sample
# ---------------------------------------------------------------------------------------------------------------

BANDS = [0, 1000, 2000, 4000, 6000, 8000, 10000, 12000, 13000, 14000, 15000, 16000, 16200, 20000, 24000]
# The sample the client approved, and how it was made (found by rebuilding it: every 16-bit sample identical).
# verify uses the files in the session scratchpad when they are there, else its own copies under
# out/test/narrate_tape/reference, else it REBUILDS both from this recipe (Kokoro and ffmpeg are deterministic:
# on this machine the rebuilt files have exactly these sha1s) and says whether they are bit for bit the approved ones.
REF_DIR = os.path.join(DIR, "reference")
REF_TEXT = ["In this town, the player used to protect us.", "He fought every zombie that knocked on our door.",
            "When he slept, the night just ended.", "Every morning he crouched at me, twice.", "That meant hello."]
REF_SOURCE = {"file": "am_adam.wav", "sha1": "fc19693fbdd96e58e70e93bb3a8987ee9dfec7cb",
              "recipe": "kokoro-onnx Kokoro(kokoro-v1.0.onnx, voices-v1.0.bin), voice am_adam, speed 1.0, lang en-us, "
                        "default trim, each of the 5 sentences followed by 0.30 s of silence, 24 kHz 16-bit mono"}
REF_LOUDNORM = "loudnorm=I=-16:TP=-1.5:LRA=11"     # (ffmpeg's dynamic loudness normaliser, its common 'social' preset)
REF_APPROVED = {"file": "am_adam_x135p.wav", "sha1": "6f827a3d88a874bc44423767f1f74799006b6a06",
                "recipe": "ffmpeg -i am_adam.wav -af asetrate=32400,aresample=48000,%s -ar 48000 am_adam_x135p.wav"
                          % REF_LOUDNORM}


def _sha1(path):
    import hashlib

    with open(path, "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()


def reference_files(log=print):
    """(source wav, approved wav, how each was found): the scratchpad's files, else the copies under REF_DIR, else
    both rebuilt into REF_DIR from REF_SOURCE / REF_APPROVED's recipes (needs the TTS interpreter and ffmpeg)."""
    found = {}
    for ref in (REF_SOURCE, REF_APPROVED):
        for where in (VOICETEST, REF_DIR):
            p = os.path.join(where, ref["file"])
            if os.path.exists(p):
                found[ref["file"]] = (p, "found in %s" % where)
                break
    os.makedirs(REF_DIR, exist_ok=True)
    if REF_SOURCE["file"] not in found:
        import numpy as np
        import soundfile as sf
        from kokoro_onnx import Kokoro

        from tools import narrate as T

        log("[tape] %s is gone: rebuilding it (%s)" % (REF_SOURCE["file"], REF_SOURCE["recipe"]))
        k = Kokoro(os.path.join(T.MODELS, T.KOKORO_ONNX), os.path.join(T.MODELS, T.KOKORO_VOICES))
        parts = []
        for t in REF_TEXT:
            a, sr = k.create(t, voice="am_adam", speed=1.0, lang="en-us")
            parts += [a, np.zeros(int(sr * 0.30), dtype=a.dtype)]
        p = os.path.join(REF_DIR, REF_SOURCE["file"])
        sf.write(p, np.concatenate(parts), sr)
        found[REF_SOURCE["file"]] = (p, "rebuilt")
    if REF_APPROVED["file"] not in found:
        p = os.path.join(REF_DIR, REF_APPROVED["file"])
        log("[tape] %s is gone: rebuilding it (%s)" % (REF_APPROVED["file"], REF_APPROVED["recipe"]))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", found[REF_SOURCE["file"]][0], "-af",
                        "asetrate=32400,aresample=48000,%s" % REF_LOUDNORM, "-ar", "48000", p], check=True)
        found[REF_APPROVED["file"]] = (p, "rebuilt")
    for ref in (REF_SOURCE, REF_APPROVED):                        # keep a copy beside the proof
        p, _how = found[ref["file"]]
        dst = os.path.join(REF_DIR, ref["file"])
        if os.path.abspath(p) != os.path.abspath(dst) and not os.path.exists(dst):
            import shutil

            shutil.copyfile(p, dst)
    return found[REF_SOURCE["file"]], found[REF_APPROVED["file"]]


def _ffmpeg(x, sr_in, filt, sr_out=None):
    import numpy as np

    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr_in), "-ac", "1", "-i", "-", "-af", filt]
                       + ([] if sr_out is None else ["-ar", str(sr_out)]) + ["-f", "f32le", "-"],
                       input=np.asarray(x, dtype="<f4").tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype="<f4").astype(np.float64)


def _bands(x, sr):
    """Energy per band in dB relative to the whole signal (Hann-windowed spectrum of the whole file)."""
    import numpy as np

    spec = np.abs(np.fft.rfft(np.asarray(x) * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1.0 / sr)
    tot = spec.sum()
    return [round(10 * np.log10(spec[(f >= a) & (f < b)].sum() / tot + 1e-30), 2) for a, b in zip(BANDS, BANDS[1:]) if a < sr / 2]


def _lag(a, b, reach=40):
    """(lag of a against b in samples, correlation there) within +-reach samples."""
    import numpy as np

    best = (0, -2.0)
    for s in range(-reach, reach + 1):
        x, y = a[max(0, s):len(a) + min(0, s)], b[max(0, -s):len(b) + min(0, -s)]
        n = min(len(x), len(y))
        c = float(np.dot(x[:n], y[:n]) / np.sqrt(np.dot(x[:n], x[:n]) * np.dot(y[:n], y[:n]) + 1e-30))
        if c > best[1]:
            best = (s, round(c, 6))
    return best


def _compare(a, ref, sr, window=0.050):
    """`a` against the reference `ref` sample for sample: correlation of the whole file, difference in dB, and per
    `window` (those louder than -60 dBFS): the gain of `ref` relative to `a` (least squares) and the correlation."""
    import numpy as np

    n = min(len(a), len(ref))
    a, ref = np.asarray(a[:n], dtype=np.float64), np.asarray(ref[:n], dtype=np.float64)
    d = a - ref
    w = int(round(window * sr))
    gains, corrs = [], []
    for i in range(0, n - w + 1, w):
        x, y = a[i:i + w], ref[i:i + w]
        if np.sqrt(np.mean(y * y)) < 1e-3 or np.dot(x, x) <= 0:
            continue
        gains.append(20 * np.log10(max(np.dot(x, y) / np.dot(x, x), 1e-9)))
        corrs.append(np.dot(x, y) / np.sqrt(np.dot(x, x) * np.dot(y, y)))
    return {"correlation": round(float(np.dot(a, ref) / np.sqrt(np.dot(a, a) * np.dot(ref, ref))), 6),
            "difference_db_re_signal": round(float(20 * np.log10(np.sqrt(np.mean(d * d)) / np.sqrt(np.mean(ref * ref)) + 1e-30)), 1),
            "windows_ms": int(round(1000 * window)), "windows": len(gains),
            "window_gain_db_min_median_max": [round(float(np.min(gains)), 2), round(float(np.median(gains)), 2),
                                              round(float(np.max(gains)), 2)],
            "window_correlation_median_min": [round(float(np.median(corrs)), 6), round(float(np.min(corrs)), 5)]}


def verify(source=None, approved=None, log=print):
    import numpy as np
    import soundfile as sf

    from tools import narrate as T

    given = source is not None or approved is not None
    if given:
        if not (source and approved and os.path.exists(source) and os.path.exists(approved)):
            raise SystemExit("verify SOURCE.wav APPROVED.wav: give both files (missing: %s)"
                             % (", ".join(str(p) for p in (source, approved) if not (p and os.path.exists(p))) or "?"))
        how = {"source": "given", "approved": "given"}
    else:
        (source, hs), (approved, ha) = reference_files(log)
        how = {"source": hs, "approved": ha}
    src, sr = sf.read(source)
    appr, sra = sf.read(approved)
    k = 1.35
    out = {"source": source, "approved": approved, "how_found": how,
           "sha1": {"source": _sha1(source), "approved": _sha1(approved)},
           "source_samples": len(src), "source_rate": sr, "approved_samples": len(appr), "approved_rate": sra,
           "tape_speed": k, "resampler": {"taps_each_side": T.TAPE_HALF, "cutoff": T.TAPE_CUTOFF, "kaiser_beta": T.TAPE_BETA}}
    if not given:
        out["sha1"]["source_is_the_approved_source"] = out["sha1"]["source"] == REF_SOURCE["sha1"]
        out["sha1"]["approved_is_the_approved_file"] = out["sha1"]["approved"] == REF_APPROVED["sha1"]
    t = time.time()
    mine = T.tape_speed_up(src, k, sr, sra)
    out["seconds_to_resample"] = round(time.time() - t, 3)
    plain = "asetrate=%d,aresample=%d" % (int(round(sr * k)), sra)
    ff = _ffmpeg(src, sr, plain)
    n = min(len(mine), len(ff))
    d = mine[:n] - ff[:n]
    # 1. the resampler against ffmpeg's asetrate+aresample on the same source: the tape itself
    out["vs_ffmpeg"] = {"filter": plain, "samples_mine": len(mine), "samples_ffmpeg": len(ff), "same_length": len(mine) == len(ff),
                        "lag_samples_and_correlation": _lag(mine, ff),
                        "difference_db_re_signal": round(20 * np.log10(np.sqrt(np.mean(d * d)) / np.sqrt(np.mean(ff[:n] ** 2))), 1),
                        "bands_hz": BANDS, "bands_db_mine": _bands(mine, sra), "bands_db_ffmpeg": _bands(ff, sra)}
    bm, bf = out["vs_ffmpeg"]["bands_db_mine"], out["vs_ffmpeg"]["bands_db_ffmpeg"]
    below = [i for i in range(len(bm)) if BANDS[i + 1] <= 16000]
    out["vs_ffmpeg"]["largest_band_difference_db_below_16k"] = round(max(abs(bm[i] - bf[i]) for i in below), 2)
    out["vs_ffmpeg"]["largest_band_difference_db_below_13k"] = round(max(abs(bm[i] - bf[i]) for i in below if BANDS[i + 1] <= 13000), 2)
    # 2. against the APPROVED FILE itself, which is NOT the plain filter: it also went through ffmpeg's loudnorm,
    #    whose gain moves in time. Voice, pitch and tempo are the same (every 50 ms window correlates to ~1), the
    #    loudness shaping is not; the narrator's own levelling and limiter take its place in a film.
    g = float(np.dot(mine[:len(appr)], appr[:len(mine)]) / np.dot(mine[:len(appr)], mine[:len(appr)]))
    ba = _bands(appr, sra)
    out["vs_approved_file"] = {
        "same_length": len(mine) == len(appr),
        "whole_file_lag_samples_and_correlation": _lag(mine, appr),
        "level_of_the_approved_file_db": round(20 * np.log10(g), 2),
        "plain_tape_against_the_approved_file": _compare(mine, appr, sra),
        "bands_db_approved": ba, "largest_band_difference_db_below_16k": round(max(abs(bm[i] - ba[i]) for i in below), 2)}
    # 3. the approved file's recipe: ffmpeg's tape followed by loudnorm rebuilds it (16-bit samples compared), and the
    #    narrator's tape followed by the same loudnorm matches it as closely as the tape matches ffmpeg's
    ff_ln = _ffmpeg(src, sr, "%s,%s" % (plain, REF_LOUDNORM), sra)
    q = np.round(np.clip(ff_ln[:len(appr)], -1.0, 32767 / 32768.0) * 32768.0)
    mine_ln = _ffmpeg(mine, sra, REF_LOUDNORM, sra)
    out["approved_recipe"] = {
        "recipe": REF_APPROVED["recipe"],
        "ffmpeg_recipe_against_the_approved_file": dict(_compare(ff_ln, appr, sra), largest_step_16bit=int(np.max(np.abs(q - np.round(appr[:len(q)] * 32768.0))))),
        "narrator_tape_then_the_same_loudnorm_against_the_approved_file": dict(
            _compare(mine_ln, appr, sra), same_length=len(mine_ln) == len(appr),
            largest_band_difference_db_below_16k=round(max(abs(a - b) for i, (a, b) in enumerate(zip(_bands(mine_ln, sra), ba)) if i in below), 2))}
    # what a 24 kHz wav would lose: the band from 12 kHz up, in the 48 kHz result
    spec = np.abs(np.fft.rfft(mine * np.hanning(len(mine)))) ** 2
    f = np.fft.rfftfreq(len(mine), 1.0 / sra)
    out["energy_above_12khz_db"] = round(10 * np.log10(spec[f >= 12000].sum() / spec.sum()), 1)
    out["energy_above_16200hz_db"] = {"mine": round(10 * np.log10(spec[f >= 16200].sum() / spec.sum()), 1)}
    sf_ = np.abs(np.fft.rfft(ff * np.hanning(len(ff)))) ** 2
    out["energy_above_16200hz_db"]["ffmpeg"] = round(10 * np.log10(sf_[np.fft.rfftfreq(len(ff), 1.0 / sra) >= 16200].sum() / sf_.sum()), 1)
    # 24 kHz in and out (the rate the delivery wav has without a tape speed): same length as ffmpeg's?
    m24, f24 = T.tape_speed_up(src, k, sr, sr), _ffmpeg(src, sr, "asetrate=%d,aresample=%d" % (int(round(sr * k)), sr))
    out["at_24khz_out"] = {"samples_mine": len(m24), "samples_ffmpeg": len(f24), "lag_samples_and_correlation": _lag(m24, f24)}
    # the time mapping: short band-limited clicks at known instants must come out at t / k
    clicks = [0.1234, 0.5, 1.23456, 2.00013]                      # (not on a sample of the source)
    x = np.zeros(int(2.5 * sr))
    for c in clicks:
        off = np.arange(len(x)) - c * sr                             # samples from the click
        near = np.abs(off) < 96
        x[near] += np.sinc(0.9 * off[near]) * (0.5 + 0.5 * np.cos(np.pi * off[near] / 96.0))
    rows = []
    for name, y in (("mine", T.tape_speed_up(x, k, sr, sra)), ("ffmpeg", _ffmpeg(x, sr, plain))):
        for c in clicks:
            j0 = int(round(c / k * sra))
            seg = y[j0 - 20:j0 + 21]
            j = int(np.argmax(seg))
            a, b, cc = seg[j - 1], seg[j], seg[j + 1]
            peak = j0 - 20 + j + 0.5 * (a - cc) / (a - 2 * b + cc)
            rows.append({"resampler": name, "click_s": c, "expected_s": round(c / k, 6),
                         "found_s": round(peak / sra, 6), "error_us": round(1e6 * (peak / sra - c / k), 2)})
    out["clicks_at_t_come_out_at_t_over_k"] = rows
    # the length rule on other lengths and tape speeds
    lengths = []
    for kk in (1.2, 1.35, 1.6, 1.0001):
        for n_in in (777, 12345, 99999, 100001):
            a = T.tape_speed_up(src[:n_in], kk, sr, sra)
            whole = abs(sr * kk - round(sr * kk)) < 1e-6                 # (asetrate takes a whole number of Hz)
            b = _ffmpeg(src[:n_in], sr, "asetrate=%d,aresample=%d" % (int(round(sr * kk)), sra)) if whole else None
            lengths.append({"k": kk, "in": n_in, "mine": len(a), "ffmpeg": None if b is None else len(b)})
    out["lengths"] = lengths
    for key, val in out.items():
        log("  %-34s %s" % (key, val))
    rec = out["approved_recipe"]
    checks = {
        "tape = ffmpeg's asetrate+aresample (length, lag 0, correlation > 0.9999, bands below 13 kHz within 0.1 dB)":
            out["vs_ffmpeg"]["same_length"] and out["vs_ffmpeg"]["lag_samples_and_correlation"][0] == 0
            and out["vs_ffmpeg"]["lag_samples_and_correlation"][1] > 0.9999
            and out["vs_ffmpeg"]["largest_band_difference_db_below_13k"] <= 0.1,
        "the approved file has the tape's length, lag 0": out["vs_approved_file"]["same_length"]
            and out["vs_approved_file"]["whole_file_lag_samples_and_correlation"][0] == 0,
        "the approved file = the recipe (16-bit samples within one step)":
            rec["ffmpeg_recipe_against_the_approved_file"]["largest_step_16bit"] <= 1,
        "tape + the same loudnorm = the approved file (correlation > 0.9999, gain within 0.1 dB per 50 ms)":
            rec["narrator_tape_then_the_same_loudnorm_against_the_approved_file"]["correlation"] > 0.9999
            and max(abs(v) for v in rec["narrator_tape_then_the_same_loudnorm_against_the_approved_file"]
                    ["window_gain_db_min_median_max"]) <= 0.1,
        "clicks land at t / k within a sample": all(abs(r["error_us"]) < 1e6 / sra for r in rows if r["resampler"] == "mine"),
        "lengths equal ffmpeg's": all(r["ffmpeg"] is None or r["ffmpeg"] == r["mine"] for r in lengths),
    }
    if not given:
        checks["the reference files are the approved ones (sha1)"] = (out["sha1"]["source_is_the_approved_source"]
                                                                      and out["sha1"]["approved_is_the_approved_file"])
    checks = {what: bool(good) for what, good in checks.items()}
    out["checks"] = checks
    path = os.path.join(ROOT, "out", "test", "narrate_tape_verify.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    for what, good in checks.items():
        log("  %-6s %s" % ("ok" if good else "FAILED", what))
    log("[tape] verify %s -> %s" % ("passed" if all(checks.values()) else "FAILED", os.path.relpath(path, ROOT)))
    return 0 if all(checks.values()) else 1


# ---------------------------------------------------------------------------------------------------------------
# the scratch film
# ---------------------------------------------------------------------------------------------------------------

def speak(film, voice, tape, log=print):
    """TTS interpreter: speak the film's text as the scratch film and measure it."""
    import numpy as np

    from tools import narrate as T

    name, spec = redirect(film, voice, tape)
    eng = T.Engines(2)
    data = T.narrate(name, eng)
    nar = N.load(name, spec)
    fps = float(nar.fps)
    script = [w for line in N.normalise(spec)["lines"] for w in N.words_of(line["text"])]
    speech = sum(s.end - s.start for s in nar.sentences)
    shortest = sorted(nar.words, key=lambda w: w.end - w.start)
    caps = nar.caption_frames()
    proof = N.prove(nar)
    strict = N.prove(nar, min_frames=1)
    heard = T.hear(eng, N.wav_path(name), name, log=log)
    kinds = {}
    for w in heard["words"]:
        kinds[w["kind"]] = kinds.get(w["kind"], 0) + 1
    d = np.array([h["start"] - w.start for h, w in zip(heard["words"], nar.words)]) * fps
    out = {
        "film": film, "scratch_name": name, "voice": voice, "tape_speed": tape, "wav": os.path.relpath(N.wav_path(name), ROOT),
        "sample_rate": data["sample_rate"], "duration_s": round(nar.duration, 3), "frames": nar.frames,
        "words": len(nar.words), "sentences": len(nar.sentences),
        "words_per_second_speaking": round(len(nar.words) / speech, 2), "words_per_second_overall": data["words_per_second_overall"],
        "words_in_one_minute_at_this_pace": int((60.0 - spec.get("lead", N.DEFAULTS["lead"]) - spec.get("tail", N.DEFAULTS["tail"]))
                                                 * data["words_per_second_overall"]),
        "sentence_seconds": [round(s.end - s.start, 2) for s in nar.sentences],
        "pauses_s": [line["pause"] for line in N.normalise(spec)["lines"]][:-1],
        "shortest_words_frames": [(w.caption, round((w.end - w.start) * fps, 2)) for w in shortest[:6]],
        "words_under_2_frames": sum((w.end - w.start) * fps < 2 for w in nar.words),
        "words_under_1_frame": sum((w.end - w.start) * fps < 1 for w in nar.words),
        "shortest_caption_frames": min(b - a + 1 for _c, a, b in caps),
        "captions_moved_up_to_get_2_frames": proof["moved_up"], "caption_early_ms_mean_max": [round(proof["early_ms_mean"], 1), round(proof["early_ms_max"], 1)],
        "strict_rule_shortest_caption_frames": strict["shortest_caption_frames"],
        "onset_check": data["onset_check"],
        "guarded_words": data["guarded_words"], "estimated_words": data["estimated_words"],
        "heard_transcript": " ".join(h["word"] for h in heard["heard"]),
        "script": " ".join(script),
        "heard_word_kinds": kinds, "not_heard_as_written": [(w["text"], w["kind"]) for w in heard["words"] if w["kind"] != "exact"],
        "heard_start_minus_json_start_frames": {"median_abs": round(float(np.median(np.abs(d))), 2), "worst": round(float(d[np.argmax(np.abs(d))]), 2),
                                                "within_1": int(np.sum(np.abs(d) <= 1.0)), "within_2": int(np.sum(np.abs(d) <= 2.0)), "n": len(d)},
    }
    path = os.path.join(DIR, "%s_proof.json" % name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    for key, val in out.items():
        log("  %-36s %s" % (key, val))
    log("[tape] %s -> %s" % (name, os.path.relpath(path, ROOT)))
    return 0 if not out["estimated_words"] and not data["onset_check"]["far"] and out["shortest_caption_frames"] >= 2 else 1


def encode(film, voice, tape, budget=200.0):
    """Blender's interpreter (bpy itself is not needed): synthetic frames, then render.py --encode with a budget of
    one second, so that every call writes one 10 s part and stops (exit code 4), until the film is joined."""
    import numpy as np
    from PIL import Image

    import render
    from engine import post

    name, spec = redirect(film, voice, tape)
    nar = N.load(name, spec)
    d = post.frames_dir(name, VARIANT)
    os.makedirs(d, exist_ok=True)
    yy = np.linspace(10, 60, RES[1])[:, None] * np.ones((1, RES[0]))
    for f in range(1, nar.frames + 1):
        p = post.frame_path(name, f, VARIANT)
        if os.path.exists(p):
            continue
        a = np.stack([yy * 0.6, yy * 0.8, yy], axis=2)
        x = (f * 3) % (RES[0] - 16)
        a[16:40, x:x + 16] = (200, 60, 60)                            # something that moves, away from the caption band
        Image.fromarray(a.astype(np.uint8)).save(p)
    sources = ["tools/narrate_tape.py"]
    post.write_meta(name, {"film": name, "fps": 24, "frame_start": 1, "frame_end": nar.frames,
                           "captions": [list(c) for c in nar.captions()], "signature": "tape",
                           "frames": {str(f): "tape" for f in range(1, nar.frames + 1)},
                           "sources": sources, "source_hash": render.source_hash(sources)}, VARIANT)
    t0, calls = time.time(), 0
    music = OPTIONS["music"]
    if music is not None:
        # the scratch film has no module: its MUSIC is handed to render.py as its NARRATION is handed to engine.narration,
        # and the sound comes from the film's own narration path (render.py finds the redirected wav and json itself)
        own = render.read_music
        render.read_music = lambda film_name: dict(music) if film_name == name else own(film_name)
        sound = []
    else:
        sound = ["--audio", nar.wav]
    while True:
        calls += 1
        code = render.main([name, "--encode", "--res", "%dx%d" % RES, "--samples", str(SAMPLES)] + sound
                           + ["--max-seconds", "1"])
        if code != 4 or time.time() - t0 > budget:
            break
    print("[tape] %s after %d calls of render.py --encode (exit code %d): %s%s"
          % ("encoded" if code == 0 else "NOT finished, run the same command again", calls, code,
             os.path.relpath(mp4_path(name), ROOT),
             " (without music) and %s (with)" % os.path.relpath(music_mp4_path(name), ROOT) if music is not None else ""))
    return code


def hear(film, voice, tape):
    """TTS interpreter: the recogniser on the encoded mp4 (writes out/test/narrate_heard_<mp4 name>.json)."""
    from tools import narrate as T

    name, _spec = redirect(film, voice, tape)
    eng = T.Engines(2)
    T.hear(eng, mp4_path(name), name)
    if OPTIONS["music"] is not None:                  # the mix AND the film without music: narration_sync compares them
        T.hear(eng, music_mp4_path(name), name)
    return 0


def sync(film, voice, tape):
    """Blender's interpreter: tools.narration_sync on the encoded mp4 (its 'heard' column from `hear`)."""
    from tools import narration_sync

    name, _spec = redirect(film, voice, tape)
    return narration_sync.main([name, music_mp4_path(name) if OPTIONS["music"] is not None else mp4_path(name),
                                "--no-hear"])


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "verify":
        sys.exit(verify(*sys.argv[2:4]))
    if mode not in ("speak", "encode", "hear", "sync"):
        print(__doc__)
        sys.exit(1)
    sys.exit({"speak": speak, "encode": encode, "hear": hear, "sync": sync}[mode](*settings(sys.argv[2:])))
