"""Proof of sync for an ENCODED narrated film: what is in the mp4, not what the scripts intended.

    $BPY -m tools.narration_sync <film> [file.mp4] [--no-hear]

(default file: out/<film>.mp4, else the newest out/preview/<film>_*.mp4). Needs the film's narration
(narration/<film>.json + .wav) and, for the recogniser part, the TTS interpreter in $TTS (default: the session's
scratchpad venv); --no-hear skips that part, or reuses out/test/narrate_heard_<mp4 name>.json if it is there.

A FILM WITH MUSIC (render.py "Music") has two mp4s: out/<film>.mp4, the film WITHOUT music (proved as any film), and
out/music/<film>_music.mp4 (previews: out/preview/music/<film>_<variant>_music.mp4), the same picture with the music.
Give that one to prove the music: the MODE is chosen by what the file is (where render.py writes a mix, and its record
in encode.json), never by its sound, and the film without music beside it (engine.post.voice_mp4_of) must exist and
hold the identical video stream (compared packet for packet); `narration_sync <film>` names it when it is there:
  container   both files as below; the mix's loudness within 0.5 LU of -16 LUFS, under -1.5 dBTP; instead of
              "left == right": the VOICE is centred, i.e. the narration wav found by least squares in each channel at
              the same gain (within 0.05 dB) and nothing of it in the side channel L - R (under -40 dB of the mid);
              a mix whose channels are identical holds no music and fails
  audio       the lag against the wav on the mix (and on the copy, with its drift windows): 0, both
  captions    on the mix's decoded frames (the same pictures as the copy's)
  onsets      the 'clearly audible' voice after a silence cannot be measured where the pauses hold music: it is
              measured on the film without music
  heard       the per-word 'heard' column is the recogniser on the film WITHOUT music (on the mix it hears a word
              after a pause up to half a second early, where the music fills the pause); the recogniser on the MIX is
              used for the words it gets wrong there against the voice alone (free transcript against the script,
              and script words not heard exactly), and the difference
  music       the speech-to-music report on the stems recovered from the mix (voice = the wav at its least-squares
              gain, music = mix - voice): voice minus music in LU over the 400 ms and 3 s windows of speech (BS.1770,
              and with a phone speaker's bass cut), per third-octave band from 1 to 4 kHz, the music's level and rise
              in the pauses (the pauses of the film's own MUSIC spec: min_pause from the record, else from the film),
              where it starts. FAILS when the median speech window holds the voice less than SPEECH_OVER_MUSIC LU
              above the music, or the recogniser gets more than WORDS_LOST_TO_MUSIC more words wrong on the mix than
              on the voice alone.

What is measured, all of it from the mp4 file itself:
  container   video and audio streams (codec, 48 kHz stereo AAC, durations, start times), moov before mdat
              (fast start), left channel == right channel (dual mono), loudness of the stereo programme
  audio       the mp4's decoded audio against narration/<film>.wav: lag by cross-correlation (0 = starts at t = 0)
  captions    every video frame is decoded; the caption band is matched against the real caption bitmap of each
              word (engine.captions.draw_caption: white glyphs AND dark outline must both be there). The first
              frame on which each word of the script is visible is the caption's measured start. (A word spoken in
              under two frames is ASKED to appear one frame sooner, see engine.narration: such a word shows an
              offset between -1 and -2.) "Asked" is the film's own caption plan as handed to the encoder: the
              meta.json beside the encode record (encode.json) that names the mp4 (encoded_captions; a film may plan
              its captions itself under the narrator's rules, films/twentyminutes.py caption_plan()), else
              engine.narration's default captions; a line says so where the two differ. Independently of the plan,
              every caption must start on its word's own frame or one frame before it (the narrator's rules: never
              late, at most one frame early).
  onsets      three references for when a word is SPOKEN:
                narration   the json's start (voice model + energy; what the film was built from)
                sound       for every word that starts after a silence (the first word of a sentence, a word after
                            a pause): where the voice is CLEARLY AUDIBLE again in the mp4's own audio: the first
                            10 ms frame within 28 dB of the file's loudest after 100 ms without one (tools.narrate.
                            clear_onsets: no model, no recogniser, no word time of the json). Not the first sound
                            at -40 dB: in a levelled, limited file the voice's murmur in its pauses reaches that,
                            which once let captions pass that were 4 to 6 frames early.
                heard       the recogniser run on the mp4's audio (tools/narrate.py --hear), nothing else known
  For every word: caption frame minus spoken frame, in frames (negative = the caption is up before the word).
Writes out/test/narration_sync_<name of the mp4>.json and prints the table. Exit code 1 when a caption is late against the
narration, more than one frame late or more than EARLY_LIMIT frames early against the clearly audible voice, not on
the frame the film asked for, not on its word's frame or the one before it, a word after a silence has no clearly
audible onset near it, the audio is offset, the loudness is off (the stereo
programme within 1 LU of -16 LUFS, true peak under -1.5 dBTP) or the container is not as specified.
"""
import json
import math
import os
import struct
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import captions as cap                                   # noqa: E402
from engine import narration                                         # noqa: E402
from tools import narrate as T                                       # noqa: E402  (numpy only: no voice model is loaded)

TTS_DEFAULT = "/tmp/claude-0/-home-user-Project-2-/be90bb9d-3fc7-572c-941a-ff79c8b6ef48/scratchpad/tts/bin/python"
SR = 24000
# A caption may be up before the voice is clearly audible by: up to one frame (it appears on the frame that CONTAINS
# the word's start), one more for a word spoken in under two frames (engine.narration MIN_FRAMES), and the time the
# word takes to become clearly audible (0-15 ms measured, 55 ms for an h). More than this is a caption on a murmur.
EARLY_LIMIT = 2.5
PROGRAMME_LUFS, MAX_TRUE_PEAK = -16.0, -1.5
MIX_LUFS_TOLERANCE = 0.5        # a film with music: the programme within 0.5 LU of -16 LUFS (without music: 1 LU)
SPEECH_OVER_MUSIC = 10.0        # LU: the median 400 ms window of speech holds the voice at least this far above the music
WORDS_LOST_TO_MUSIC = 2         # the recogniser may get at most this many more words wrong on the mix than on the voice


def atoms(path):
    """Top-level boxes of an mp4 in file order: [(type, offset, size), ...]."""
    out, pos, size_total = [], 0, os.path.getsize(path)
    with open(path, "rb") as f:
        while pos + 8 <= size_total:
            f.seek(pos)
            size, kind = struct.unpack(">I4s", f.read(8))
            if size == 1:
                size = struct.unpack(">Q", f.read(8))[0]
            elif size == 0:
                size = size_total - pos
            out.append((kind.decode("latin1"), pos, size))
            if size < 8:
                break
            pos += size
    return out


def streams(path):
    """ffprobe of both streams: {'video': {...}, 'audio': {...} or None}."""
    raw = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                   "stream=codec_type,codec_name,profile,width,height,r_frame_rate,pix_fmt,nb_frames,"
                                   "duration,start_time,sample_rate,channels,channel_layout,bit_rate", "-of", "json", path])
    out = {"video": None, "audio": None}
    for s in json.loads(raw)["streams"]:
        out[s["codec_type"]] = s
    return out


def decode_audio(path, sr=SR, channels=1):
    """Audio of any file as float32, shape (samples,) for mono or (samples, channels)."""
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-ar", str(sr), "-ac", str(channels),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    a = np.frombuffer(p.stdout, dtype="<f4")
    return a if channels == 1 else a.reshape(-1, channels)


def ebur128(path):
    """(integrated LUFS, true peak dBTP) of a file's audio as it is (stereo stays stereo)."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a:0", "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True)
    text = p.stderr.decode(errors="replace")
    tail = text[text.rfind("Summary:"):]
    import re

    i = re.search(r"I:\s*(-?[\d.]+|-inf)\s*LUFS", tail)
    tp = re.search(r"Peak:\s*(-?[\d.]+|-inf)\s*dBFS", tail)
    return float(i.group(1)), float(tp.group(1))


def lag_of(a, b, sr=SR, reach=0.5):
    """How many seconds `a` is LATER than `b` (cross-correlation within +-reach), and the correlation there."""
    n = min(len(a), len(b))
    a, b = np.asarray(a[:n], dtype=np.float64), np.asarray(b[:n], dtype=np.float64)
    size = 1
    while size < 2 * n:
        size *= 2
    cc = np.fft.irfft(np.fft.rfft(a, size) * np.conj(np.fft.rfft(b, size)), size)
    r = int(reach * sr)
    lags = np.concatenate([np.arange(0, r + 1), np.arange(-r, 0)])
    vals = np.concatenate([cc[:r + 1], cc[-r:]])
    k = int(np.argmax(vals))
    return lags[k] / float(sr), float(vals[k] / (np.sqrt(np.sum(a * a) * np.sum(b * b)) + 1e-12))


def caption_frames(path, words, size=(1080, 1920)):
    """Decode every frame and say which caption is on it: (list of word or None per frame, list of match scores).
    A word counts as visible when at least 80 % of its white glyph pixels are white AND 80 % of its outline
    pixels are dark in the frame (scenery that happens to be white has no outline around it)."""
    W, H = size
    y0, y1 = int(H * (cap.CAPTION_BAND[0] - 0.03)), int(H * (cap.CAPTION_BAND[1] + 0.03))
    masks = {}
    for w in sorted(set(words)):
        layer = np.asarray(cap.draw_caption(w, size))[y0:y1]
        white = (layer[..., 3] == 255) & (layer[..., :3].min(axis=2) >= 250)
        dark = (layer[..., 3] > 200) & (layer[..., :3].max(axis=2) <= 20)
        cols = np.flatnonzero((white | dark).any(axis=0))             # only the columns the word covers are compared
        x0, x1 = (int(cols[0]), int(cols[-1]) + 1) if len(cols) else (0, 1)
        masks[w] = (white[:, x0:x1], dark[:, x0:x1], int(white.sum()), int(dark.sum()), x0, x1)
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0", "-vf", "crop=%d:%d:0:%d" % (W, y1 - y0, y0),
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * (y1 - y0) * 3
    seen, scores = [], []
    while True:
        buf = proc.stdout.read(n)
        if len(buf) < n:
            break
        img = np.frombuffer(buf, dtype=np.uint8).reshape(y1 - y0, W, 3)
        is_white, is_dark = img.min(axis=2) > 190, img.max(axis=2) < 90
        best, best_s, best_key = None, 0.0, None
        for w, (white, dark, nw, nd, x0, x1) in masks.items():
            s = min(float((is_white[:, x0:x1] & white).sum()) / max(nw, 1),
                    float((is_dark[:, x0:x1] & dark).sum()) / max(nd, 1))
            # several words can match one frame: a look-alike ('three' covers 86 % of 'throw' in this font) and
            # a word that is part of another ('a' in 'all'). The better match wins, and of two equally good
            # ones the word with more pixels
            key = (round(s * 20), nw)
            if s >= 0.8 and (best is None or key > best_key):
                best, best_s, best_key = w, s, key
        seen.append(best)
        scores.append(best_s)
    proc.wait()
    return seen, scores


MIX_CORRELATION = 0.9          # a mix against the narration wav: the music lowers the correlation, never the lag


def _phrases(words, gap):
    """[(start, end)] of the narration's words joined across silences shorter than `gap` seconds."""
    out = []
    for w in words:
        if out and w.start - out[-1][1] < gap:
            out[-1][1] = max(out[-1][1], w.end)
        else:
            out.append([w.start, w.end])
    return out


def encoded_captions(film, mp4):
    """The captions the film handed the encoder for this mp4, [(caption, first frame, last frame)] in the frames of
    engine.narration caption_frames(), and the directory they were read from: the meta.json beside the encode record
    (engine.post RECORD, searched where engine.post.output_entry searches) whose outputs name this file. (None, None)
    when no record names it. A film may plan its own captions under the narrator's rules (films/twentyminutes.py
    caption_plan(): a short word's early start carried one caption further back); render.py writes that plan to
    meta.json and the encoder draws it, so it, not engine.narration's default, is what the film asked for."""
    from engine import post

    rel = os.path.relpath(os.path.abspath(mp4), ROOT).replace(os.sep, "/")
    dirs = [post.frames_dir(film)]
    pre = os.path.join(ROOT, "out", "preview", film)
    if os.path.isdir(pre):
        dirs += sorted(os.path.join(pre, v) for v in os.listdir(pre))
    for d in dirs:
        try:
            with open(os.path.join(d, post.RECORD), encoding="utf-8") as f:
                entry = (json.load(f).get("outputs") or {}).get(rel)
        except (OSError, ValueError, AttributeError):
            continue
        if not entry:
            continue
        try:
            with open(os.path.join(d, "meta.json"), encoding="utf-8") as f:
                meta = json.load(f)
            fps = float(meta["fps"])
            caps = [(c, int(math.ceil(t0 * fps - narration.EPS)) + 1, int(math.ceil(t1 * fps - narration.EPS)))
                    for c, t0, t1 in meta["captions"]]
        except (OSError, ValueError, KeyError, TypeError):
            return None, None
        return caps, os.path.relpath(d, ROOT)
    return None, None


def music_spec_of(film, mp4):
    """The MUSIC spec a mix was made with: its record in encode.json (render.py keeps it there), else the film's own
    MUSIC (render.read_music), else MUSIC_DEFAULTS; and where it came from."""
    from engine import post

    entry = post.output_entry(film, mp4)
    if entry and (entry.get("about") or {}).get("music"):
        return entry["about"]["music"], "the encode record" + ("" if entry.get("current") else
                                                               " (of an older file of that name)")
    try:
        import render

        spec = post.music_spec(render.read_music(film))
        if spec:
            return spec, "films/%s.py" % film
    except (ImportError, ValueError, OSError):
        pass
    return dict(post.MUSIC_DEFAULTS), "MUSIC_DEFAULTS"


def music_checks(mp4, voice_mp4, nar, stereo, fps, problems, spec=None):
    """A film with music: its music-free copy (container, dual mono, loudness, the same video stream), the voice
    centred in the mix, and the speech-to-music report on the stems (`spec`: the mix's MUSIC, for its min_pause).
    Appends to `problems`; returns the report."""
    from engine import post

    rel = lambda p: os.path.relpath(p, ROOT)                     # noqa: E731
    rep = {"voice_copy": rel(voice_mp4)}
    same = post.video_md5(mp4) == post.video_md5(voice_mp4)
    rep["identical_video_streams"] = same
    if not same:
        problems.append("%s and %s do not hold the same video stream" % (rel(mp4), rel(voice_mp4)))
    st = streams(voice_mp4)
    va, vv = st["audio"], st["video"]
    vs = decode_audio(voice_mp4, 48000, 2)
    v_lufs, v_tp = ebur128(voice_mp4)
    rep["copy"] = {"audio": "%s %s Hz %s ch, %.6f s, start %s" % (va["codec_name"], va["sample_rate"], va["channels"],
                                                                  float(va["duration"]), va["start_time"]),
                   "frames": int(vv["nb_frames"]), "left_minus_right_max": float(np.abs(vs[:, 0] - vs[:, 1]).max()),
                   "integrated_lufs": v_lufs, "true_peak_db": v_tp,
                   "audio_minus_video_ms": round(1000 * (len(vs) / 48000.0 - int(vv["nb_frames"]) / float(fps)), 3)}
    if rep["copy"]["left_minus_right_max"] > 1e-3:
        problems.append("the film without music is not dual mono")
    if abs(v_lufs - PROGRAMME_LUFS) > 1.0 or v_tp > MAX_TRUE_PEAK:
        problems.append("the film without music measures %.1f LUFS, true peak %.1f dBTP" % (v_lufs, v_tp))
    if abs(rep["copy"]["audio_minus_video_ms"]) > 1000.0 / 48.0 or abs(float(va["duration"]) - float(vv["duration"])) > 0.002:
        problems.append("the film without music: its audio and video differ in length")
    vmono = decode_audio(voice_mp4, SR, 1)
    wav = decode_audio(nar.wav, SR, 1)
    lag, corr = lag_of(vmono, wav)
    rep["copy"]["lag_ms"], rep["copy"]["correlation"] = round(1000 * lag, 3), round(corr, 4)
    if abs(lag) > 0.002 or corr < 0.95:
        problems.append("the film without music: its audio is not the narration at t = 0 (lag %.1f ms, correlation %.3f)"
                        % (1000 * lag, corr))

    # the stems: the narration wav, resampled as the encoder resamples it, at its least-squares gain in each channel
    v = post.decode_audio(nar.wav, ["aresample=48000"], channels=1)[:, 0]
    n = min(len(v), len(stereo))
    v, mix = np.pad(v[:n], (0, len(stereo) - n)), stereo.astype(np.float64)
    vv_ = float(np.dot(v, v)) + 1e-30
    g_l, g_r = float(np.dot(mix[:, 0], v)) / vv_, float(np.dot(mix[:, 1], v)) / vv_
    side = float(np.dot((mix[:, 0] - mix[:, 1]) / 2.0, v)) / vv_
    rep["voice_gain_db"] = round(20 * np.log10(max((g_l + g_r) / 2.0, 1e-9)), 3)
    rep["voice_balance_db"] = round(20 * np.log10(max(g_l, 1e-9) / max(g_r, 1e-9)), 4)
    rep["voice_in_side_db"] = round(20 * np.log10(max(abs(side), 1e-12) / max((g_l + g_r) / 2.0, 1e-12)), 1)
    if abs(rep["voice_balance_db"]) > 0.05 or rep["voice_in_side_db"] > -40.0:
        problems.append("the voice is not centred in the mix (left / right %+.3f dB, in the side channel %.1f dB)"
                        % (rep["voice_balance_db"], rep["voice_in_side_db"]))
    voice = np.stack([v * g_l, v * g_r], axis=1)
    rep.update(speech_music_report(voice, mix - voice, nar.words, min_pause=(spec or {}).get("min_pause")))
    windows, w, bands = rep["voice_minus_music_in_speech_lu"], rep["voice_minus_music_in_speech_lu"]["400ms"], \
        rep["voice_minus_music_1_4khz_bands_db"]
    rises, speech_music = rep["music_in_pauses_lufs"], rep["music_in_speech_lufs"]
    print("[sync]   music: the voice centred (left/right %+.3f dB, side %.1f dB), %s; voice %.1f LUFS, music %.1f LUFS "
          "(%.1f under speech, up %+.1f dB in %d pauses); voice minus music in speech windows: 400 ms median %.1f / "
          "p10 %.1f, 3 s median %.1f / p10 %.1f, phone 400 ms median %.1f; 1-4 kHz bands %.1f .. %.1f dB; music from %s ms"
          % (rep["voice_balance_db"], rep["voice_in_side_db"], "identical video streams" if same else "VIDEO STREAMS DIFFER",
             rep["voice_lufs"], rep["music_lufs"], speech_music,
             rep["music_rise_in_pauses_db"]["median"] if rises else 0.0, len(rises), w["median"], w["p10"],
             windows["3s"]["median"], windows["3s"]["p10"], windows["400ms_phone"]["median"], min(bands.values()),
             max(bands.values()), rep["music_audible_from_ms"]))
    print("[sync]   film without music %s: %s, %.1f LUFS, %.1f dBTP, lag %+.2f ms (correlation %.4f)"
          % (rep["voice_copy"], rep["copy"]["audio"], v_lufs, v_tp, rep["copy"]["lag_ms"], rep["copy"]["correlation"]))
    if w["median"] < SPEECH_OVER_MUSIC:
        problems.append("the music fights the voice: in the median 400 ms window of speech the voice is only %.1f LU "
                        "above it (wanted %.0f or more)" % (w["median"], SPEECH_OVER_MUSIC))
    return rep


def speech_music_report(voice, music, words, sr=48000, min_pause=None):
    """The speech-to-music report on two stems (n, 2) at `sr` and the narration's words (objects with start / end):
    voice minus music in LU over the 400 ms windows lying inside speech and the 3 s windows centred on it (BS.1770, and
    with a phone speaker's bass cut), per third-octave band from 1 to 4 kHz over the speech, the music's loudness under
    speech and at the top of every pause (silences of `min_pause` or more: the mix's own, default MUSIC_DEFAULTS'), and
    from when it is audible. Used on the stems recovered from an mp4 (music_checks) and on a mix before it is encoded
    (tools/music_mix.py)."""
    from engine import post

    rep = {}
    spoken = _phrases(words, 0.25)                             # speech: words with less than 250 ms between them
    gap = post.MUSIC_DEFAULTS["min_pause"] if min_pause is None else float(min_pause)
    joined = _phrases(words, gap)
    pauses = [(b0, a1) for (_a0, b0), (a1, _b1) in zip(joined[:-1], joined[1:])]
    rep["pauses_from_min_pause_s"] = gap
    windows = {}
    for phone in (False, True):
        kv, km = post.k_weighted(voice, sr, phone=phone), post.k_weighted(music, sr, phone=phone)
        for win, label in ((0.4, "400ms"), (3.0, "3s")):
            t, lv = post.block_loudness(None, sr, window=win, weighted=kv)
            _t, lm = post.block_loudness(None, sr, window=win, weighted=km)
            if win < 1.0:                                      # a 400 ms window entirely inside speech
                inside = np.array([any(a <= t0 and t0 + win <= b for a, b in spoken) for t0 in t])
            else:                                              # a 3 s window centred on speech
                inside = np.array([any(a <= t0 + win / 2.0 <= b for a, b in spoken) for t0 in t])
            d = lv[inside] - lm[inside]
            key = "%s%s" % (label, "_phone" if phone else "")
            windows[key] = {"windows": int(inside.sum()), "median": round(float(np.median(d)), 2),
                            "p10": round(float(np.percentile(d, 10)), 2), "min": round(float(d.min()), 2)}
            if win < 1.0 and not phone:
                speech_music = float(np.median(lm[inside]))
                lm400, t400 = lm, t
    rep["voice_minus_music_in_speech_lu"] = windows
    rep["voice_lufs"] = round(post.integrated_lufs(voice), 2)
    rep["music_lufs"] = round(post.integrated_lufs(music), 2)
    rep["music_in_speech_lufs"] = round(speech_music, 2)
    rises = []
    for a, b in pauses:                                        # the loudest 400 ms window of the music in each pause
        k = (t400 >= a) & (t400 + 0.4 <= b + 0.2)
        if k.any():
            rises.append(round(float(lm400[k].max()), 2))
    rep["music_in_pauses_lufs"] = rises
    rep["music_rise_in_pauses_db"] = {"median": round(float(np.median(rises)) - speech_music, 2),
                                      "max": round(float(np.max(rises)) - speech_music, 2)} if rises else None
    bands = {}
    idx = np.zeros(len(voice), dtype=bool)
    for a, b in spoken:
        idx[int(a * sr):int(b * sr)] = True
    sv = np.abs(np.fft.rfft(voice[idx].mean(axis=1))) ** 2
    sm = np.abs(np.fft.rfft(music[idx].mean(axis=1))) ** 2
    f = np.fft.rfftfreq(int(idx.sum()), 1.0 / sr)
    for fc in (1000, 1250, 1600, 2000, 2500, 3150, 4000):
        k = (f >= fc / 2 ** (1 / 6.0)) & (f < fc * 2 ** (1 / 6.0))
        bands[fc] = round(float(10 * np.log10(sv[k].sum() / max(sm[k].sum(), 1e-30))), 1)
    rep["voice_minus_music_1_4khz_bands_db"] = bands
    frame10 = int(0.010 * sr)
    env = np.sqrt(np.mean(music[:len(music) // frame10 * frame10].reshape(-1, frame10, 2) ** 2, axis=(1, 2)))
    first = np.flatnonzero(env > env.max() * 10 ** (-50 / 20.0))
    rep["music_audible_from_ms"] = int(first[0] * 10) if len(first) else None
    return rep


def _word_key(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def word_errors(script, heard):
    """(substitutions + deletions + insertions, len(script)): the free transcript against the script, word by word
    (letters and digits only, case ignored)."""
    a, b = [_word_key(w) for w in script], [_word_key(w) for w in heard if _word_key(w)]
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev[-1], len(a)


def heard_on_both(film, nar, mp4, voice_mp4, problems):
    """The recogniser on the mix and on the music-free copy (their narrate_heard_*.json, written by tools/narrate.py
    --hear, newer than the mp4s): words it gets wrong in each, and the difference."""
    out = {}
    script = [w.text for w in nar.words]
    for label, path in (("mix", mp4), ("voice", voice_mp4)):
        hp = os.path.join(ROOT, "out", "test", "narrate_heard_%s.json" % os.path.splitext(os.path.basename(path))[0])
        if not (os.path.exists(hp) and os.path.getmtime(hp) >= os.path.getmtime(path)):
            out[label] = None
            continue
        with open(hp, encoding="utf-8") as f:
            data = json.load(f)
        errs, n = word_errors(script, [h["word"] for h in data.get("heard", [])])
        kinds = {}
        for w in data.get("words") or []:
            kinds[w["kind"]] = kinds.get(w["kind"], 0) + 1
        out[label] = {"word_errors": errs, "words": n, "word_error_rate": round(errs / float(max(n, 1)), 4),
                      "script_words_not_heard_exactly": sum(v for k, v in kinds.items() if k != "exact"), "kinds": kinds,
                      "_words": data.get("words") or []}
    if out.get("mix") and out.get("voice"):
        out["more_errors_on_the_mix"] = out["mix"]["word_errors"] - out["voice"]["word_errors"]
        # where it puts the words: the same, except a word after a pause, which it hears EARLIER on the mix (the music
        # fills the pause: the reason the clearly audible onsets are measured on the music-free copy)
        d = np.array([a["start"] - b["start"] for a, b in zip(out["mix"].pop("_words"), out["voice"].pop("_words"))])
        if len(d):
            k = int(np.argmax(np.abs(d)))
            out["word_start_mix_minus_voice"] = {
                "median_ms": round(1000 * float(np.median(d)), 1), "within_1_frame": int(np.sum(np.abs(d) <= 1.0 / 24)),
                "words": len(d), "largest_ms": round(1000 * float(d[k]), 1), "largest_word": script[k]}
        t = out.get("word_start_mix_minus_voice") or {}
        print("[sync]   recogniser: %d of %d words wrong on the mix, %d on the voice alone (%+d); script words not heard "
              "exactly %d / %d; its word starts on the mix minus on the voice: median %s ms, %s of %s within a frame, "
              "largest %s ms ('%s', after a pause: the music fills it)"
              % (out["mix"]["word_errors"], out["mix"]["words"], out["voice"]["word_errors"], out["more_errors_on_the_mix"],
                 out["mix"]["script_words_not_heard_exactly"], out["voice"]["script_words_not_heard_exactly"],
                 t.get("median_ms"), t.get("within_1_frame"), t.get("words"), t.get("largest_ms"), t.get("largest_word")))
        if out["more_errors_on_the_mix"] > WORDS_LOST_TO_MUSIC:
            problems.append("the recogniser gets %d more words wrong on the mix than on the voice alone"
                            % out["more_errors_on_the_mix"])
    else:
        print("[sync]   recogniser: no narrate_heard json newer than %s" % (
            " and ".join(os.path.basename(p) for p, k in ((mp4, "mix"), (voice_mp4, "voice")) if not out.get(k))))
    for label in ("mix", "voice"):
        if out.get(label):
            out[label].pop("_words", None)
    return out


def main(argv=None):
    args = [a for a in (sys.argv[1:] if argv is None else argv) if not a.startswith("--")]
    flags = [a for a in (sys.argv[1:] if argv is None else argv) if a.startswith("--")]
    if not args:
        print(__doc__)
        return 1
    film = narration.film_name(args[0])
    nar = narration.load(film)
    if len(args) > 1:
        mp4 = args[1]
    else:
        mp4 = os.path.join(ROOT, "out", film + ".mp4")
        if not os.path.exists(mp4):
            pre = os.path.join(ROOT, "out", "preview")
            cands = sorted((os.path.join(pre, f) for f in os.listdir(pre) if f.startswith(film + "_") and f.endswith(".mp4")),
                           key=os.path.getmtime)
            if not cands:
                print("no mp4 of '%s' under out/ or out/preview/" % film)
                return 1
            mp4 = cands[-1]
    fps = nar.fps
    problems = []
    print("[sync] %s  against narration/%s.json (%d words, %d frames)" % (os.path.relpath(mp4, ROOT), film, len(nar.words), nar.frames))

    # ---- container
    st = streams(mp4)
    v, a = st["video"], st["audio"]
    order = [k for k, _o, _s in atoms(mp4)]
    fast = "moov" in order and "mdat" in order and order.index("moov") < order.index("mdat")
    if a is None:
        print("[sync] the file has NO audio stream")
        return 1
    stereo = decode_audio(mp4, 48000, 2)
    dual = float(np.abs(stereo[:, 0] - stereo[:, 1]).max())
    # the film WITH music (render.py writes it only as engine.post.music_mp4_path), proved with the film without music
    # beside it; any other mp4 is a film without music and must be dual mono
    from engine import post

    mixed = post.is_music_mp4(mp4)
    voice_mp4 = post.voice_mp4_of(mp4) if mixed else None
    spec = None
    if mixed:
        spec, spec_from = music_spec_of(film, mp4)
        print("[sync]   a film WITH music: proved with %s beside it (MUSIC from %s: min_pause %.2f s)"
              % (os.path.relpath(voice_mp4, ROOT), spec_from, spec["min_pause"]))
    lufs, tp = ebur128(mp4)
    n_frames = int(v["nb_frames"])
    v_dur, a_dur = float(v["duration"]), float(a["duration"])
    container = {
        "video": "%s %sx%s %s %s fps, %d frames, %.6f s, start %s" % (v["codec_name"], v["width"], v["height"], v["pix_fmt"],
                                                                     v["r_frame_rate"], n_frames, v_dur, v["start_time"]),
        "audio": "%s %s Hz %s ch (%s), %.6f s, start %s, %d kb/s" % (a["codec_name"], a["sample_rate"], a["channels"],
                                                                     a.get("channel_layout"), a_dur, a["start_time"],
                                                                     int(a.get("bit_rate", 0)) // 1000),
        "atoms": order, "fast_start": fast, "decoded_audio_samples_48k": int(len(stereo)),
        "audio_minus_video_ms": round(1000 * (len(stereo) / 48000.0 - n_frames / float(fps)), 3),
        "left_minus_right_max": dual, "integrated_lufs": lufs, "true_peak_db": tp,
    }
    for key, val in container.items():
        print("[sync]   %-26s %s" % (key, val))
    if not fast:
        problems.append("moov is not before mdat (no fast start)")
    if a["codec_name"] != "aac" or int(a["sample_rate"]) != 48000 or int(a["channels"]) != 2:
        problems.append("audio is not AAC 48 kHz stereo")
    if not mixed and dual > 1e-3:                      # -60 dB: the AAC decoder's own rounding is about -80 dB
        problems.append("left and right differ by up to %.1f dB (not dual mono)" % (20 * np.log10(dual)))
    if mixed and dual <= 1e-3:
        problems.append("left and right are the same: %s holds no music" % os.path.relpath(mp4, ROOT))
    if mixed and not os.path.exists(voice_mp4):
        problems.append("there is no film without music %s beside it: a film with music is proved with it"
                        % os.path.relpath(voice_mp4, ROOT))
        voice_mp4 = None
    if abs(container["audio_minus_video_ms"]) > 1000.0 / 48.0 or abs(a_dur - v_dur) > 0.002:
        problems.append("audio and video differ in length")
    if abs(float(a["start_time"])) > 1e-6 or abs(float(v["start_time"])) > 1e-6:
        problems.append("a stream does not start at t = 0")
    tolerance = MIX_LUFS_TOLERANCE if mixed else 1.0
    if abs(lufs - PROGRAMME_LUFS) > tolerance or tp > MAX_TRUE_PEAK:
        problems.append("the stereo programme measures %.1f LUFS, true peak %.1f dBTP (wanted %.0f +- %g LUFS, under %.1f dBTP)"
                        % (lufs, tp, PROGRAMME_LUFS, tolerance, MAX_TRUE_PEAK))
    music = None
    if voice_mp4 is not None:
        music = music_checks(mp4, voice_mp4, nar, stereo, fps, problems, spec)

    # ---- audio against the narration wav
    mono = decode_audio(mp4, SR, 1)
    wav = decode_audio(nar.wav, SR, 1)
    lag, corr = lag_of(mono, wav)
    left = decode_audio(mp4, SR, 2)[:, 0]
    n = min(len(left), len(wav))
    gain = 20 * np.log10(np.sqrt(np.mean(left[:n] ** 2)) / np.sqrt(np.mean(wav[:n] ** 2)))
    print("[sync]   mp4 audio vs narration wav: lag %+.2f ms (correlation %.4f); each channel is the wav at %+.2f dB%s"
          % (1000 * lag, corr, gain, " (with the music: the voice alone is %+.2f dB, see the music section)" % music["voice_gain_db"]
             if music else ""))
    if abs(lag) > 0.002 or corr < (MIX_CORRELATION if music else 0.95):
        problems.append("the mp4's audio is not the narration at t = 0 (lag %.1f ms, correlation %.3f)" % (1000 * lag, corr))
    # drift: the same lag in a window at the start, in the middle and at the end of the film
    span = min(6.0, nar.duration / 3.0)
    drift = {}
    for label, t0 in (("start", 0.0), ("middle", nar.duration / 2.0 - span / 2.0), ("end", nar.duration - span - 0.2)):
        i0, n_win = int(max(0.0, t0) * SR), int(span * SR)
        if np.abs(wav[i0:i0 + n_win]).max() > 1e-4:                  # (a window of pure silence says nothing)
            drift[label] = round(1000 * float(lag_of(mono[i0:i0 + n_win], wav[i0:i0 + n_win], reach=0.3)[0]), 3)
    print("[sync]   audio lag in %.1f s windows: %s ms" % (span, drift))
    if drift and max(drift.values()) - min(drift.values()) > 1.0:
        problems.append("the audio drifts against the narration: lag %s ms" % drift)

    # ---- captions on the decoded frames
    words = [w for w in nar.words if w.caption]
    seen, scores = caption_frames(mp4, [w.caption for w in words])
    if len(seen) != n_frames:
        problems.append("decoded %d frames, the stream says %d" % (len(seen), n_frames))
    first, k = [], 0
    for w in words:                                    # first frame on which each word, in order, is visible
        while k < len(seen) and seen[k] != w.caption:
            k += 1
        first.append(k if k < len(seen) else None)
        k = k + 1 if k < len(seen) else k
    last = []
    for i, f in enumerate(first):
        if f is None:
            last.append(None)
            continue
        j = f
        while j + 1 < len(seen) and seen[j + 1] == words[i].caption and (i + 1 >= len(first) or first[i + 1] is None or j + 1 < first[i + 1]):
            j += 1
        last.append(j)

    # ---- the measured sound of the mp4: where the voice is clearly audible after every silence, and which word
    #      of the json starts there (every first word of a sentence, every word after a pause)
    # (with music the pauses hold music: the clearly audible voice is measured on the music-free copy)
    check = T.check_onsets(nar.words, decode_audio(voice_mp4, SR, 1) if music else mono, SR)
    clear = {i: t for i, _text, _start, t in check["rows"]}

    # ---- the recogniser on the mp4's audio (a film with music: the 'heard' column from the film without music, where
    #      no music fills the pauses; the mix's own recogniser run counts the words lost to the music)
    heard = None
    heard_mp4 = voice_mp4 if music else mp4
    heard_path = os.path.join(ROOT, "out", "test", "narrate_heard_%s.json" % os.path.splitext(os.path.basename(heard_mp4))[0])
    if "--no-hear" not in flags:
        tts = os.environ.get("TTS", TTS_DEFAULT)
        if os.path.exists(tts):
            for path in [mp4] + ([voice_mp4] if music else []):
                subprocess.run([tts, os.path.join(ROOT, "tools", "narrate.py"), film, "--hear", path], check=False)
        else:
            print("[sync]   (no TTS interpreter at %s: recogniser part skipped)" % tts)
    if os.path.exists(heard_path) and os.path.getmtime(heard_path) >= os.path.getmtime(heard_mp4):
        with open(heard_path, encoding="utf-8") as f:
            heard = json.load(f).get("words")
        if heard is not None and len(heard) != len(nar.words):
            heard = None
    if music:
        music["recogniser"] = heard_on_both(film, nar, mp4, voice_mp4, problems)

    rows = []
    # (caption, first frame, last frame) the film asked for: its own caption plan as handed to the encoder (the
    # meta.json beside the encode record naming this mp4), else engine.narration's default captions. Printed only
    # where the two differ (a film that uses the default prints and writes what it always did).
    asked = nar.caption_frames()
    plan, plan_from = encoded_captions(film, mp4)
    if plan is not None:
        if [c for c, _a, _b in plan] == [c for c, _a, _b in asked]:
            moved = [(c, a, d) for (c, a, _b), (_c, d, _e) in zip(plan, asked) if a != d]
            if moved:
                print("[sync]   captions asked: the film's own plan (%s/meta.json, as encoded); %d start on another "
                      "frame than engine.narration's default: %s"
                      % (plan_from, len(moved), ", ".join("%s %d (default %d)" % m for m in moved)))
            asked = plan
        else:
            print("[sync]   (%s/meta.json holds %d captions, not the narration's %d words in order: the default "
                  "captions are compared)" % (plan_from, len(plan), len(asked)))
    print("[sync]   word         caption frames   spoken (narration)   offset   clearly audible offset   heard (recogniser)  offset")
    for i, w in enumerate(words):
        f = first[i]
        row = {"word": w.caption, "caption_first_frame": None if f is None else f + 1,
               "caption_last_frame": None if last[i] is None else last[i] + 1,
               "narration_start": round(w.start, 4), "source": w.source}
        if f is None:
            problems.append("caption %r (word %d) was never seen" % (w.caption, w.index))
            rows.append(row)
            continue
        t_cap = f / float(fps)
        row["offset_vs_narration_frames"] = round((t_cap - w.start) * fps, 2)
        if row["offset_vs_narration_frames"] > 1e-6:
            problems.append("caption %r is LATE against the narration by %.2f frames" % (w.caption, row["offset_vs_narration_frames"]))
        if f + 1 != asked[i][1]:
            problems.append("caption %r is on frame %d, the film asked for %d" % (w.caption, f + 1, asked[i][1]))
        row["frames_before_the_frame_of_its_word"] = nar.words[w.index].frame - (f + 1)
        if not 0 <= row["frames_before_the_frame_of_its_word"] <= 1:
            problems.append("caption %r is on frame %d, its word's frame is %d: the narrator's rules put it there or "
                            "one frame before" % (w.caption, f + 1, nar.words[w.index].frame))
        if w.index in clear:
            if clear[w.index] is None:
                problems.append("word %r starts after a silence at %.3f s but the voice is not clearly audible near it"
                                % (w.caption, w.start))
            else:
                row["sound_onset"] = clear[w.index]
                row["offset_vs_sound_frames"] = round((t_cap - clear[w.index]) * fps, 2)
                if row["offset_vs_sound_frames"] > 1.0:
                    problems.append("caption %r is %.2f frames LATE against the clearly audible voice"
                                    % (w.caption, row["offset_vs_sound_frames"]))
                if row["offset_vs_sound_frames"] < -EARLY_LIMIT:
                    problems.append("caption %r is %.2f frames EARLY against the clearly audible voice (json start "
                                    "%.3f s, audible %.3f s)" % (w.caption, -row["offset_vs_sound_frames"], w.start,
                                                                 clear[w.index]))
        if heard is not None:
            h = heard[w.index]
            row["heard_start"] = h["start"]
            row["heard_kind"] = h["kind"]
            row["offset_vs_heard_frames"] = round((t_cap - h["start"]) * fps, 2)
        rows.append(row)
        print("[sync]   %-12s %4d-%-4d        %7.3f s (%-6s)  %+5.2f    %s   %s    %s   %s"
              % (w.caption, f + 1, last[i] + 1, w.start, w.source, row["offset_vs_narration_frames"],
                 "%7.3f s" % row["sound_onset"] if "sound_onset" in row else "    -    ",
                 "%+5.2f" % row["offset_vs_sound_frames"] if "sound_onset" in row else "  -  ",
                 "%7.3f s %-6s" % (row["heard_start"], row["heard_kind"]) if "heard_start" in row else "       -       ",
                 "%+5.2f" % row["offset_vs_heard_frames"] if "heard_start" in row else "  -  "))

    def spread(key):
        vals = [r[key] for r in rows if key in r]
        if not vals:
            return None
        arr = np.array(vals)
        return {"n": len(vals), "min": float(arr.min()), "max": float(arr.max()), "mean": round(float(arr.mean()), 2),
                "within_-1..+1": int(np.sum((arr >= -1.0) & (arr <= 1.0))), "late_over_1": int(np.sum(arr > 1.0)),
                "early_over_1": int(np.sum(arr < -1.0)), "early_over_2": int(np.sum(arr < -2.0))}

    summary = {"caption_minus_narration_frames": spread("offset_vs_narration_frames"),
               "caption_minus_clearly_audible_voice_frames": spread("offset_vs_sound_frames"),
               "caption_minus_recogniser_frames": spread("offset_vs_heard_frames")}
    for key, val in summary.items():
        print("[sync]   %-38s %s" % (key, val))
    out = {"film": film, "file": os.path.relpath(mp4, ROOT), "fps": fps, "container": container,
           "audio_lag_ms": round(1000 * lag, 3), "audio_lag_windows_ms": drift, "audio_correlation": round(corr, 4),
           "channel_gain_db": round(float(gain), 2),
           "caption_match_score_min": round(min((s for s, c in zip(scores, seen) if c), default=0.0), 3),
           "summary": summary, "words": rows, "problems": problems}
    if music:                                          # (a film without music has the json it always had)
        out["music"] = music
        out["heard_column_from"] = os.path.relpath(heard_mp4, ROOT)
    dst = os.path.join(ROOT, "out", "test", "narration_sync_%s.json" % os.path.splitext(os.path.basename(mp4))[0])
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("[sync] %s -> %s" % ("PASSED" if not problems else "FAILED: " + "; ".join(problems), os.path.relpath(dst, ROOT)))
    if not mixed and os.path.exists(post.music_mp4_path(mp4)):
        print("[sync] the film WITH music is %s: prove it with `$BPY -m tools.narration_sync %s %s`"
              % (os.path.relpath(post.music_mp4_path(mp4), ROOT), film, os.path.relpath(post.music_mp4_path(mp4), ROOT)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
