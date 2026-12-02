"""Post: frame bookkeeping, caption compositing, contact sheets and the H.264 encode (PIL + ffmpeg, no Blender).

FINAL frames (720x1280, 24 samples, every frame) live in out/frames/<film>/f_####.png (#### = frame number, frame
1 = second 0). Anything rendered with other settings is a PREVIEW and lives apart, in
out/preview/<film>/<W>x<H>_<N>spp[_stepK]/ (a `variant`), so a cheap preview can never end up inside a final film.
Next to the frames sits meta.json, which render.py writes after building a film: fps, frame range, captions, shot
list, the render settings, a hash of the sources that built the film, for every rendered frame its stamp (settings,
engine-source hash, scene fingerprint: see render.py and engine/stamp.py) and, under 'current', what each frame
should carry now. A frame counts only while its stamp is the current one.

Sound: encode(audio=...) first writes the silent film exactly as a film without sound is written, then mux_audio()
puts the audio under it WITHOUT re-encoding the picture (the video stream is copied bit for bit): AAC 192 kb/s,
48 kHz, stereo (a mono narration becomes dual mono), starting at t = 0 and padded or cut to the exact length of the
picture, +faststart. A narrated film gets its audio automatically (render.py --encode finds narration/<film>.wav,
see engine/narration.py); mux_audio(video, wav) alone puts a narration under an already joined film.

Long films: encode_parts() writes a film in parts of SEGMENT_FRAMES frames, each by encode() itself, and joins them
with a stream copy. A part that is already on disk for the same frames, captions and settings is not encoded again,
and a `deadline` stops the work between two parts, so a one-minute film (0.13 to 0.26 s per frame here: 190 to
380 s for 1440 frames) survives a command time limit: run the same command again and it continues. render.py
--encode uses it for every film longer than SEGMENT_OVER frames; shorter films are written in one pass exactly
as before.

Fades (dips to black): a film may carry "fades" in meta.json, a list of picture-gain RAMPS in film seconds,
    [t0, t1, g0, g1]      the gain of the picture goes linearly from g0 at t0 to g1 at t1 (0 = black, 1 = untouched)
A ramp acts on the frames whose time t (frame number f shows t = (f - first frame) / fps, the clock of the captions)
lies in t0 <= t < t1; outside every ramp the gain is 1; where ramps overlap their gains multiply. A dip to black
with a hold is three ramps (1 -> 0, 0 -> 0, 0 -> 1); films.lookdev.Stage.dip() writes them from frame numbers.
The gain is applied to the delivered PICTURE (after the upscale, on the 8-bit display values: gain 0.5 halves
every channel) and BEFORE the caption is drawn: the caption stays at full strength, the narrator talks through a
dip. encode(), encode_parts(), contact_sheet() and finish_frame() all do it the same way (fade_gain + apply_gain).
Fades are no part of a frame's stamp: changing one re-encodes (in parts: only the parts it touches) and re-renders
nothing. A frame with gain 1 is passed on untouched, so a film without fades is encoded bit for bit as before.

Music under the narration (render.py "Music" says how a film asks for it; CONTRACT.md "Music" has the measurements):
  music_spec(MUSIC)        the film's literal checked, every key filled from MUSIC_DEFAULTS (start, bed, duck, fade_in,
                           end, fade_out, lookahead, hold, release, min_pause, full_pause; their meaning in dB and
                           seconds is there)
  mix_music(wav, words, spec, frames, fps, stop, fades) -> (samples (n, 2) at 48 kHz, report)
      the narration exactly as mux_audio would put it (resampled the same way, the same samples left and right) plus
      the track from spec["start"], stereo, from t = 0, exactly as long as the film, never looped. Its level: "bed" LU
      against the voice (integrated loudness of each, BS.1770, measured here by integrated_lufs), "duck" dB lower
      along duck_curve(music_phrases(words)): DETERMINISTIC from the narration's word times, no detector: words less
      than min_pause apart are one phrase, the music dips over `lookahead` s before a phrase's first word (raised
      cosine, complete on the word), stays down through it, waits `hold` s and comes back up over `release` s, and
      never moves inside a phrase. HOW FAR it comes up in a pause grows with the pause: nothing at min_pause, the
      whole "duck" from full_pause on, a raised cosine between (pause_grade), so the ordinary gaps between sentences
      leave it where it is and it breathes only at the story's real pauses. The silence after the last word counts as
      a pause up to where the fade-out begins: the music does not swell into its own fade. It stops at "end" or the
      start of the film's final black, whichever is sooner, with fade_out ending there. Then one gain on everything
      for PROGRAMME_LUFS and limit_true_peak to MIX_CEILING_DBTP.
  mux_audio(video, mix_wav, out, centred=True)   the mix coded mid / side like dual mono: the voice stays exactly centre
  music_mp4_path(mp4) / voice_mp4_of(music_mp4) / is_music_mp4(path)
      where the mp4 WITH music lives: out/music/<film>_music.mp4 beside out/<film>.mp4 (previews:
      out/preview/music/<film>_<variant>_music.mp4). out/<film>.mp4 is the film without music, exactly as a film
      without MUSIC is encoded; the copyrighted track never goes into an mp4 under a path git tracks.
  music_output_ready(path) -> None or the reason a file with music must not be written there: it makes the music
      directory ignore itself (a .gitignore of '*' inside it) and asks git that the path is ignored and not tracked
  picture_key / sound_key / encode_record / note_output / recorded / picture_source / output_entry
      what each mp4 of a film holds (beside meta.json: encode.json), so that a new sound is muxed onto a picture that
      is already encoded (a stream copy) instead of encoding the picture again (an mp4 written before encode.json
      existed has no entry: the first encode that wants its picture encodes it once more)
  integrated_lufs, block_loudness, k_weighted (BS.1770 K-weighting at any rate; phone=True adds a 4th-order high-pass
  at 300 Hz), true_peak_db: the meters (they agree with ffmpeg's ebur128 to 0.05 LU), used by the mix and by
  tools/narration_sync.py's music report.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import time

from PIL import Image

from . import captions as cap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
FINAL_SIZE = (1080, 1920)
AUDIO_RATE, AUDIO_BITRATE = 48000, "192k"
# A mono narration is delivered as dual mono: the same samples, at full level, left and right. BS.1770 adds the two
# channels' power, so the STEREO programme measures 3.01 LU above the mono file: tools/narrate.py therefore makes
# narration/<film>.wav at -19 LUFS (true peak under -2 dBTP) and the mp4 measures -16 LUFS with its true peak under
# -1.5 dBTP. (The wav was first made at -16 LUFS and lowered 3.01 dB here: the same programme, but the limiter in
# narrate.py had to take 3 dB more off every peak to get there.)
DUAL_MONO_GAIN_DB = 0.0
# Encoding costs 0.13 s per 1080x1920 frame on this machine when it is idle and 0.26 s when four agents share it
# (measured: 275 frames of a finished film in 72 s), most of it single-threaded Python (PNG read, Lanczos, caption).
SEGMENT_FRAMES = 240          # encode_parts(): frames per part (10 s at 24 fps: 31 to 62 s of work)
SEGMENT_OVER = 480            # render.py --encode: a film longer than this many frames (20 s) is encoded in parts

# Where a Reels viewer actually sees the picture, as fractions of the 9:16 video (x0, y0, x1, y1), measured on the
# reference screenshots (1179x2556 phone, video height-filled down to y = 2333, so the sides are cropped):
UI_ZONES = {
    "side crop L": (0.0, 0.0, 0.05, 1.0),            # tall phones cut about 5 % off each side
    "side crop R": (0.95, 0.0, 1.0, 1.0),
    "top icons": (0.0, 0.0, 1.0, 0.13),              # back arrow, camera, status bar
    "icon column": (0.84, 0.45, 0.95, 0.95),         # like / comment / share / save
    "name + description": (0.0, 0.87, 0.95, 1.0),
}
CAPTION_ZONE = (0.10, cap.CAPTION_BAND[0], 0.90, cap.CAPTION_BAND[1])
# Composition rule for every shot: faces and hero props inside SAFE_AREA; nothing essential in the caption band
# (y 62-72 %) or below 86 %.
SAFE_AREA = {"x": (0.08, 0.82), "y": (0.14, 0.60)}


def draw_zones(img):
    """Debug overlay: a copy of the frame with the Reels interface zones (red), the caption band (yellow) and the
    safe area for faces and hero props (green outline) drawn on it."""
    from PIL import ImageDraw

    base = img.convert("RGBA")
    w, h = base.size
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    def box(z):
        return [int(z[0] * w), int(z[1] * h), int(z[2] * w) - 1, int(z[3] * h) - 1]

    for z in UI_ZONES.values():
        d.rectangle(box(z), fill=(255, 40, 40, 48), outline=(255, 60, 60, 160))
    d.rectangle(box(CAPTION_ZONE), fill=(255, 220, 0, 48), outline=(255, 220, 0, 220))
    (x0, x1), (y0, y1) = SAFE_AREA["x"], SAFE_AREA["y"]
    for k in range(max(2, w // 240)):
        d.rectangle([int(x0 * w) + k, int(y0 * h) + k, int(x1 * w) - 1 - k, int(y1 * h) - 1 - k], outline=(60, 255, 90, 230))
    return Image.alpha_composite(base, layer).convert("RGB")


def check_fades(fades):
    """Normalise a film's fades to [[t0, t1, g0, g1], ...] (floats, sorted by t0); [] for None. Raises ValueError
    for anything that is not a list of 4-number ramps with t1 > t0 and gains inside 0..1."""
    out = []
    for ramp in fades or ():
        try:
            t0, t1, g0, g1 = (float(x) for x in ramp)
        except (TypeError, ValueError):
            raise ValueError("a fade is a ramp (t0, t1, g0, g1) in film seconds, not %r" % (ramp,)) from None
        if not (t1 > t0 and 0.0 <= g0 <= 1.0 and 0.0 <= g1 <= 1.0):
            raise ValueError("fade %r: needs t1 > t0 and both gains inside 0..1" % (ramp,))
        out.append([t0, t1, g0, g1])
    return sorted(out)


def fade_gain(fades, t):
    """Picture gain at film second t for a list of ramps [t0, t1, g0, g1] (see the module docstring): 1.0 outside
    every ramp, the product where ramps overlap. (A nanosecond of slack keeps a time that was computed as
    frame / fps on the right side of a ramp's ends.)"""
    g = 1.0
    for t0, t1, g0, g1 in fades or ():
        if t0 - 1e-9 <= t < t1 - 1e-9:
            g *= g0 + (g1 - g0) * min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    return min(1.0, max(0.0, g))


def apply_gain(img, gain):
    """The picture times `gain` on its display values (RGB, 8 bit); gain >= 1 returns the image itself, untouched."""
    if gain >= 1.0:
        return img
    lut = [int(i * max(0.0, gain) + 0.5) for i in range(256)]
    return img.convert("RGB").point(lut * 3)


def frames_dir(film, variant=None):
    """Directory holding a film's rendered frames: the final ones, or a preview `variant` ('360x640_8spp_step4')."""
    if variant:
        return os.path.join(OUT, "preview", film, variant)
    return os.path.join(OUT, "frames", film)


def frame_path(film, frame, variant=None):
    """Path of one rendered frame (frame number, 1-based)."""
    return os.path.join(frames_dir(film, variant), "f_%04d.png" % int(frame))


def existing_frames(film, variant=None):
    """Sorted frame numbers that have a PNG on disk (valid or not: see valid_frames)."""
    d = frames_dir(film, variant)
    if not os.path.isdir(d):
        return []
    out = []
    for name in os.listdir(d):
        m = re.fullmatch(r"f_(\d{4,})\.png", name)
        if m:
            out.append(int(m.group(1)))
    return sorted(out)


def valid_frames(film, variant=None, signature=None, size=None):
    """Frame numbers whose PNG exists AND whose stamp in meta.json is the current one AND, when `size` is given, has
    exactly that pixel size. render.py stamps every frame with {s: settings, e: engine hash, fp: scene fingerprint}
    and stores what each frame should carry NOW under meta['current'] each time it builds the film; a frame is valid
    while the two agree. Frames from older renders, other settings or an edited shot are not valid: they are
    rendered again on resume and refused by encode(). (A meta without 'current' but with one 'signature' string is
    the simple form used by this module's self-test: stamp == signature.)"""
    meta = read_meta(film, variant) or {}
    stamped = meta.get("frames", {})
    cur = meta.get("current")
    signature = signature or meta.get("signature")
    out = []
    for f in existing_frames(film, variant):
        rec = stamped.get(str(f))
        if cur is not None:
            if not (isinstance(rec, dict) and rec.get("s") == cur.get("s") and rec.get("e") == cur.get("e")
                    and rec.get("fp") is not None and rec.get("fp") == cur.get("fp", {}).get(str(f))):
                continue
        elif signature is None or rec != signature:
            continue
        if size is not None:
            try:
                with Image.open(frame_path(film, f, variant)) as im:
                    if tuple(im.size) != tuple(size):
                        continue
            except OSError:
                continue
        out.append(f)
    return out


def write_meta(film, meta, variant=None):
    """Store fps / frame range / captions / shots / settings / frame signatures for a film next to its frames."""
    os.makedirs(frames_dir(film, variant), exist_ok=True)
    path = os.path.join(frames_dir(film, variant), "meta.json")
    tmp = path + ".part"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1)
    os.replace(tmp, path)
    return path


def read_meta(film, variant=None):
    """The stored meta dict, or None."""
    path = os.path.join(frames_dir(film, variant), "meta.json")
    if not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except ValueError:
        return None


def upscale(img, size=FINAL_SIZE):
    """Render frame -> delivery size with Lanczos (720x1280 -> 1080x1920)."""
    img = img.convert("RGB")
    return img if img.size == tuple(size) else img.resize(tuple(size), Image.LANCZOS)


def finish_frame(img, word=None, size=FINAL_SIZE, gain=1.0):
    """Upscale a rendered frame and draw the caption word on it (None = no caption). gain < 1 darkens the picture
    first (a fade: fade_gain(fades, t)); the caption is drawn at full strength on top."""
    return cap.composite(apply_gain(upscale(img, size), gain), word)


def contact_sheet(tiles, labels, words, path, columns=None, gap=6, gains=None):
    """Grid of small frames with their caption drawn in and a label (time / shot) above each; saves a PNG.
    gains = one picture gain per tile (a film's fades at that tile's time); None = all untouched."""
    n = len(tiles)
    if n == 0:
        raise ValueError("no tiles")
    columns = columns or min(n, 6)
    rows = (n + columns - 1) // columns
    tw, th = tiles[0].size
    head = 22
    sheet = Image.new("RGB", (columns * tw + (columns + 1) * gap, rows * (th + head) + (rows + 1) * gap), (18, 18, 22))
    for i, (tile, label, word) in enumerate(zip(tiles, labels, words)):
        x = gap + (i % columns) * (tw + gap)
        y = gap + (i // columns) * (th + head + gap)
        lab = cap.label(label, scale=2)
        sheet.paste(lab, (x, y + 1), lab)
        if gains is not None and gains[i] < 1.0:
            tile = apply_gain(tile, gains[i])
        sheet.paste(cap.composite(tile, word), (x, y + head))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    sheet.save(path)
    return path


def usable_frames(film, variant=None, frame_start=None, frame_end=None, allow_holds=False):
    """The frames an encode of [frame_start, frame_end] (default: the film's range in meta.json) may use:
    (valid frame numbers on disk, frame_start, frame_end). Raises RuntimeError when there are none, when frames of
    the range are missing or stale and allow_holds is False, or when the frames have mixed pixel sizes."""
    meta = read_meta(film, variant) or {}
    stamped = meta.get("current") is not None or meta.get("signature")
    have = valid_frames(film, variant) if stamped else existing_frames(film, variant)
    if not have:
        raise RuntimeError("no valid frames in %s (render them with: python -m render %s --frames all)"
                           % (frames_dir(film, variant), film))
    frame_start = int(frame_start or meta.get("frame_start", have[0]))
    frame_end = int(frame_end or meta.get("frame_end", have[-1]))
    have_set = set(have)
    wanted = range(frame_start, frame_end + 1)
    missing_frames = [f for f in wanted if f not in have_set]
    stale = [f for f in existing_frames(film, variant) if f not in have_set and frame_start <= f <= frame_end]
    if missing_frames and not allow_holds:
        raise RuntimeError(
            "%s: %d of %d frames are missing or stale (first: %s; %d stale files from an older render or other "
            "settings). Render them (python -m render %s --frames all) or pass --allow-holds to hold the previous "
            "frame over each gap." % (frames_dir(film, variant), len(missing_frames), len(wanted),
                                      missing_frames[:8], len(stale), film))
    sizes = {}
    for f in have:
        if frame_start <= f <= frame_end:
            with Image.open(frame_path(film, f, variant)) as im:
                sizes.setdefault(tuple(im.size), []).append(f)
    if len(sizes) > 1:
        raise RuntimeError("%s: frames of mixed sizes %s - re-render so that every frame has one size"
                           % (frames_dir(film, variant), {k: len(v) for k, v in sizes.items()}))
    return have, frame_start, frame_end


def encode(film, captions=None, fps=None, frame_start=None, frame_end=None, out_path=None, size=FINAL_SIZE,
           crf=16, audio=None, preset="medium", variant=None, allow_holds=False, time_origin=None, fades=None):
    """Upscale every frame to 1080x1920 (Lanczos), composite its caption AFTER the upscale and pipe to ffmpeg
    (H.264 yuv420p, +faststart). Returns the mp4 path. audio=FILE adds sound with mux_audio() (the picture is
    encoded exactly as without it; AAC 192k 48 kHz stereo from t = 0, as long as the picture).
    time_origin = the frame number at which the captions' clock reads 0 (default frame_start; encode_parts() passes
    the film's first frame for every part).
    fades = picture-gain ramps [t0, t1, g0, g1] on that same clock (default: the film's meta.json; see the module
    docstring): the picture is darkened after the upscale and before its caption is drawn.

    Only frames that are valid for the film's current signature count (see valid_frames). A frame that is missing
    from the range is an ERROR: a crashed render chunk must not turn into a stutter in the delivered film. Pass
    allow_holds=True for a deliberate --step preview: missing frames then hold the previous rendered frame, so the
    timing stays right. Frames of mixed pixel sizes are always an error.
    captions / fps / range default to the film's meta.json.
    """
    meta = read_meta(film, variant) or {}
    captions = meta.get("captions", []) if captions is None else captions
    fades = check_fades(meta.get("fades") if fades is None else fades)
    fps = int(fps or meta.get("fps", 24))
    have, frame_start, frame_end = usable_frames(film, variant, frame_start, frame_end, allow_holds)
    have_set = set(have)
    wanted = range(frame_start, frame_end + 1)
    origin = frame_start if time_origin is None else int(time_origin)
    if out_path is None:
        out_path = os.path.join(OUT, film + ".mp4") if not variant else \
            os.path.join(OUT, "preview", "%s_%s.mp4" % (film, variant))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError("ffmpeg not found on PATH")

    if audio and not os.path.exists(audio):
        raise RuntimeError("audio file %s does not exist" % audio)
    # the picture is always encoded on its own, by the same command whether or not sound follows: with audio it
    # goes to a temporary file first and mux_audio() copies its video stream, untouched, beside the sound
    video_path = out_path if not audio else out_path[:-4] + ".video_only.mp4"
    cmd = [ffmpeg, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", "%dx%d" % tuple(size), "-r", str(fps), "-i", "-"]
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-profile:v", "high", "-r", str(fps),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
    cmd += ["-an"]
    cmd += ["-movflags", "+faststart", video_path]

    first = have[0]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    src_frame, base = None, None
    missing = faded = 0
    try:
        for f in wanted:
            use = f
            if f not in have_set:
                missing += 1
                earlier = [h for h in have if h <= f]
                use = earlier[-1] if earlier else first
            if use != src_frame:
                with Image.open(frame_path(film, use, variant)) as im:
                    base = upscale(im, size)
                src_frame = use
            word = cap.caption_at(captions, (f - origin) / float(fps))
            pic = base
            if fades:
                gain = fade_gain(fades, (f - origin) / float(fps))
                if gain < 1.0:                                   # the picture only: the caption goes on top of it
                    pic = apply_gain(base, gain)
                    faded += 1
            out = cap.composite(pic.copy(), word) if word else pic
            proc.stdin.write(out.tobytes())
    finally:
        proc.stdin.close()
        code = proc.wait()
    if code != 0:
        raise RuntimeError("ffmpeg failed with exit code %d" % code)
    n = frame_end - frame_start + 1
    sound = ""
    if audio:
        try:
            info = mux_audio(video_path, audio, out_path)
        finally:
            if os.path.exists(video_path):
                os.remove(video_path)
        sound = ", sound %s (%s %d Hz %d ch, %.3f s)" % (os.path.relpath(audio, ROOT) if os.path.isabs(audio) else audio,
                                                        info["codec"], info["sample_rate"], info["channels"],
                                                        info["duration"])
    print(f"[encode] {out_path}: {n} frames ({n / fps:.2f} s) at {fps} fps, {size[0]}x{size[1]}, "
          f"{missing} held{', %d faded' % faded if fades else ''}{sound}, {time.time() - t0:.1f}s")
    return out_path


def _part_key(film, variant, a, b, origin, fps, size, crf, preset, captions, have, fades=()):
    """What a part of a film depends on: its frame files (name, size, modification time; with holds also the frame
    held into it), the captions visible in it, the fades that reach into it and the encoder settings. Same key =
    same bytes, not encoded again."""
    have_in = [f for f in have if a <= f <= b]
    earlier = [f for f in have if f < a]
    used = ([earlier[-1]] if earlier and (not have_in or have_in[0] > a) else []) + have_in
    stats = []
    for f in used:
        st = os.stat(frame_path(film, f, variant))
        stats.append([f, st.st_size, st.st_mtime_ns])
    t0, t1 = (a - origin) / float(fps), (b + 1 - origin) / float(fps)
    caps = [[str(c[0]), float(c[1]), float(c[2])] for c in captions if c[1] < t1 and c[2] > t0]
    what = [a, b, origin, fps, list(size), crf, preset, caps, stats]
    ramps = [list(r) for r in fades or () if r[0] < t1 and r[1] > t0]
    if ramps:                                                    # (a part without fades keeps the key it always had)
        what.append({"fades": ramps})
    blob = json.dumps(what, sort_keys=True)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()


def encode_parts(film, captions=None, fps=None, frame_start=None, frame_end=None, out_path=None, size=FINAL_SIZE,
                 crf=16, audio=None, preset="medium", variant=None, allow_holds=False, segment=SEGMENT_FRAMES,
                 deadline=None, first_always=True, fades=None):
    """encode() for a long film, in parts that survive an interrupted command. The range is cut into parts of
    `segment` frames; each is written by encode() (same settings, captions on the film's clock) to
    <out>.part_<a>-<b>.mp4 and recorded in <out>.parts.json with a key of everything it depends on; a part whose
    key is unchanged is not encoded again. When all parts exist they are joined with a stream copy (+faststart),
    the frame count is checked, `audio` is put under the whole film with mux_audio() and the parts are deleted.
    `deadline` (a time.time() value): no new part is started after it, except the first of this call (so that
    every call makes progress; first_always=False drops the exception, for a call that has already spent its time
    on something else). fades: as for encode() (a changed fade re-encodes only the parts it reaches into).
    Returns the mp4 path, or None when parts are still missing (call again with the same arguments)."""
    meta = read_meta(film, variant) or {}
    captions = meta.get("captions", []) if captions is None else captions
    fades = check_fades(meta.get("fades") if fades is None else fades)
    fps = int(fps or meta.get("fps", 24))
    have, frame_start, frame_end = usable_frames(film, variant, frame_start, frame_end, allow_holds)
    if audio and not os.path.exists(audio):
        raise RuntimeError("audio file %s does not exist" % audio)
    if out_path is None:
        out_path = os.path.join(OUT, film + ".mp4") if not variant else \
            os.path.join(OUT, "preview", "%s_%s.mp4" % (film, variant))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError("ffmpeg not found on PATH")
    stem = out_path[:-4]
    book_path = stem + ".parts.json"
    try:
        with open(book_path, encoding="utf-8") as f:
            book = json.load(f)
    except (OSError, ValueError):
        book = {}
    ranges = [(a, min(frame_end, a + int(segment) - 1)) for a in range(frame_start, frame_end + 1, int(segment))]
    names = {"%s.part_%04d-%04d.mp4" % (os.path.basename(stem), a, b) for a, b in ranges}
    for name in list(book):                                   # parts of another cut of the film: gone
        if name not in names:
            old = os.path.join(os.path.dirname(out_path), name)
            if os.path.exists(old):
                os.remove(old)
            del book[name]
    t0, made, todo, parts = time.time(), 0, 0, []
    for a, b in ranges:
        part = "%s.part_%04d-%04d.mp4" % (stem, a, b)
        name = os.path.basename(part)
        key = _part_key(film, variant, a, b, frame_start, fps, size, crf, preset, captions, have, fades)
        parts.append(part)
        if book.get(name) == key and os.path.exists(part):
            continue
        if deadline is not None and (made or not first_always) and time.time() > deadline:
            todo += 1
            continue
        book.pop(name, None)
        encode(film, captions=captions, fps=fps, frame_start=a, frame_end=b, out_path=part, size=size, crf=crf,
               preset=preset, variant=variant, allow_holds=allow_holds, time_origin=frame_start, fades=fades)
        book[name] = key
        with open(book_path + ".tmp", "w", encoding="utf-8") as f:
            json.dump(book, f, indent=1)
        os.replace(book_path + ".tmp", book_path)
        made += 1
    if todo:
        print("[encode] %s: %d of %d parts written (%d in this call, %.0f s); %d left: run the same command again"
              % (out_path, len(ranges) - todo, len(ranges), made, time.time() - t0, todo))
        return None
    n = frame_end - frame_start + 1
    listing = stem + ".parts.txt"
    with open(listing, "w", encoding="utf-8") as f:
        for part in parts:
            f.write("file '%s'\n" % os.path.abspath(part).replace("'", "'\\''"))
    video_path = out_path if not audio else stem + ".video_only.mp4"
    code = subprocess.call([ffmpeg, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", listing,
                            "-c", "copy", "-an", "-movflags", "+faststart", video_path])
    if code != 0:
        raise RuntimeError("ffmpeg (joining the parts) failed with exit code %d" % code)
    joined = probe(video_path)
    if joined["frames"] != n or abs(joined["duration"] - n / float(fps)) > 0.5 / fps:
        raise RuntimeError("the joined film has %s frames in %.3f s, expected %d in %.3f s"
                           % (joined["frames"], joined["duration"], n, n / float(fps)))
    sound = ""
    if audio:
        try:
            info = mux_audio(video_path, audio, out_path)
        finally:
            if os.path.exists(video_path):
                os.remove(video_path)
        sound = ", sound %s (%s %d Hz %d ch, %.3f s)" % (os.path.relpath(audio, ROOT) if os.path.isabs(audio) else audio,
                                                        info["codec"], info["sample_rate"], info["channels"],
                                                        info["duration"])
    for path in parts + [listing, book_path]:
        if os.path.exists(path):
            os.remove(path)
    print("[encode] %s: %d frames (%.2f s) at %d fps in %d parts (%d encoded in this call)%s, %.1fs"
          % (out_path, n, n / float(fps), fps, len(ranges), made, sound, time.time() - t0))
    return out_path


def video_md5(path):
    """md5 of a file's video stream as stored (packets copied, nothing decoded): equal before and after mux_audio."""
    out = subprocess.check_output([shutil.which("ffmpeg"), "-v", "error", "-i", path, "-map", "0:v:0", "-c", "copy",
                                   "-f", "md5", "-"])
    return out.decode().strip().split("=")[-1]


def probe_audio(path):
    """ffprobe summary of the first audio stream: {'codec', 'sample_rate', 'channels', 'duration', 'start_time',
    'bit_rate'}, or None when the file has no sound."""
    out = subprocess.check_output([
        shutil.which("ffprobe"), "-v", "error", "-select_streams", "a:0", "-show_entries",
        "stream=codec_name,sample_rate,channels,duration,start_time,bit_rate", "-of", "json", path])
    streams = json.loads(out).get("streams", [])
    if not streams:
        return None
    a = streams[0]
    return {"codec": a.get("codec_name"), "sample_rate": int(a.get("sample_rate", 0)), "channels": int(a.get("channels", 0)),
            "duration": float(a.get("duration", 0.0) or 0.0), "start_time": float(a.get("start_time", 0.0) or 0.0),
            "bit_rate": int(a.get("bit_rate", 0) or 0)}


def mux_audio(video, audio, out_path=None, gain_db=None, centred=False):
    """Put `audio` under the finished film `video` (an mp4): the video stream is COPIED (not one bit of the picture
    changes: video_md5 is the same before and after), the audio becomes AAC 192 kb/s 48 kHz stereo, starts at t = 0
    and is padded with silence or cut to exactly the length of the picture; the mp4 is written +faststart.
    A mono file (a narration) becomes dual mono with DUAL_MONO_GAIN_DB on each channel (gain_db overrides it); a
    stereo file is used as it is. out_path None replaces `video` itself. Returns probe_audio() of the result.
    centred=True (a music mix, mix_music): a stereo file whose centre must stay exactly centre is coded the way dual
    mono is (mid / side, no intensity stereo, no noise substitution), so the voice adds nothing to its side channel."""
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError("ffmpeg not found on PATH")
    v = probe(video)
    if not v["frames"] or not v["fps"]:
        raise RuntimeError("%s has no video frames" % video)
    src = probe_audio(audio)
    if src is None:
        raise RuntimeError("%s has no audio stream" % audio)
    samples = int(round(v["frames"] / v["fps"] * AUDIO_RATE))        # 24 fps: exactly 2000 samples per frame
    codec = ["-c:a", "aac", "-b:a", AUDIO_BITRATE]
    if src["channels"] == 1:
        k = 10.0 ** ((DUAL_MONO_GAIN_DB if gain_db is None else gain_db) / 20.0)
        layout = "pan=stereo|c0=%.6f*c0|c1=%.6f*c0" % (k, k)
        # Dual mono must come out of the decoder as two IDENTICAL channels. The encoder is told to code mid / side
        # (the side channel of two equal channels is exactly zero) and to use neither intensity stereo nor
        # perceptual noise substitution, which fills quiet bands with noise that differs left and right.
        # Measured on a 62 s narration, max |L - R| after decoding: defaults -40 dB, without PNS -53 dB,
        # M/S forced with intensity stereo left on -20 dB, all three as here 0 (bit-identical).
        codec += ["-aac_pns", "0", "-aac_is", "0", "-aac_ms", "1"]
    else:
        layout = "aformat=channel_layouts=stereo" + ("" if not gain_db else ",volume=%.3fdB" % gain_db)
        if centred:
            codec += ["-aac_pns", "0", "-aac_is", "0", "-aac_ms", "1"]
    chain = "[1:a:0]aresample=%d,%s,apad=whole_len=%d,atrim=end_sample=%d[a]" % (AUDIO_RATE, layout, samples, samples)
    final = out_path or video
    tmp = final[:-4] + ".mux_part.mp4"
    before = video_md5(video)
    cmd = [ffmpeg, "-y", "-loglevel", "error", "-i", video, "-i", audio, "-filter_complex", chain,
           "-map", "0:v:0", "-map", "[a]", "-c:v", "copy"] + codec + [
           "-ar", str(AUDIO_RATE), "-ac", "2", "-movflags", "+faststart", tmp]
    code = subprocess.call(cmd)
    if code != 0:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise RuntimeError("ffmpeg (audio mux) failed with exit code %d" % code)
    if video_md5(tmp) != before:
        os.remove(tmp)
        raise RuntimeError("the video stream changed while muxing audio into %s" % video)
    os.replace(tmp, final)
    return probe_audio(final)


def probe(path):
    """ffprobe summary of a video file: {'width', 'height', 'fps', 'pix_fmt', 'codec', 'duration', 'frames'}."""
    ffprobe = shutil.which("ffprobe")
    if ffprobe is None:
        raise RuntimeError("ffprobe not found on PATH")
    out = subprocess.check_output([
        ffprobe, "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
        "stream=width,height,r_frame_rate,pix_fmt,codec_name,duration,nb_read_frames", "-of", "json", path])
    s = json.loads(out)["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return {"width": s["width"], "height": s["height"], "fps": float(num) / float(den), "pix_fmt": s["pix_fmt"],
            "codec": s["codec_name"], "duration": float(s.get("duration", 0.0)),
            "frames": int(s.get("nb_read_frames", 0))}


# ---------------------------------------------------------------------------------------------------------------
# Music under the narration (see "Music" in the module docstring)
# ---------------------------------------------------------------------------------------------------------------

PROGRAMME_LUFS = -16.0          # every delivered film measures this, with or without music (tools/narration_sync.py)
MIX_CEILING_DBTP = -2.0         # the limiter on the sum, before AAC: the codec adds a few tenths of a dB to a true peak
                                #   and the mp4 must stay under -1.5 dBTP
MIX_VERSION = 2                 # part of every mix's key: raise it when the mix changes what it makes of the same inputs
                                #   (2: the rise in a pause graded by its length, no swell into the fade-out)
# The defaults are chosen by measurement (tools/music_mix.py candidates; CONTRACT.md "Music"). Measured on the encoded
# mp4 of The Hello in the client's voice (am_adam x1.35) over "Numbers": the voice is 15.3 LU above the music in the
# median 400 ms window of his speech and 13.7 LU in the median 3 s window, at least 12.8 / 11.7 LU in 90 % of them
# (14.9 / 13.2, at least 12.4 / 11.2, through a phone speaker's bass cut), the music is 12.6 dB or more under the voice
# in every third-octave band from 1 to 4 kHz. bed -7 / duck 4 left 7.8 LU in the worst 3 s windows and 9 dB at 1-4 kHz;
# bed -13 put the music at -33 LUFS under speech, where a phone hardly carries it. The recogniser heard every level as
# well as the voice alone. The pauses: with every pause of 0.6 s or more rising as far as its length allowed, The Hello's
# music came up 3.7 to 4.4 dB for a quarter of a second in each of its 0.7-0.8 s gaps between sentences (13 rises in
# 51 s: a lurch between sentences); graded from 0.7 to 1.3 s it comes up 1.2 dB or less in those, 2.5 dB in its two
# 1.0 s pauses and 5 dB only in its 1.3 and 1.5 s pauses, the story's beats.
MUSIC_DEFAULTS = {
    "start": 0.0,       # seconds into the track at the film's t = 0
    "bed": -10.0,       # LU: the music NOT dipped against the voice; integrated loudness (BS.1770) of the part of the
                        #   track the film plays (start .. where it stops) minus that of the narration as delivered
    "duck": 5.0,        # dB the music goes down while the narrator speaks (under speech it sits at bed - duck)
    "fade_in": 0.03,    # s from t = 0 (just enough for no click: a Reel loops back to frame 1)
    "end": None,        # where the music stops: film seconds, or a sentence of the narration (its id, its index or the
                        #   words it starts with: Narration.sentence) = that sentence's cut. None: the film's end, or the
                        #   start of the black the film ends on (its "fades") if that comes first
    "fade_out": 1.5,    # s, finishing at that stop; a short value (0.05) is a hard stop. The music does not come up
                        #   in the silence after the last word unless that silence lasts min_pause or more before the
                        #   fade-out begins (graded like any pause): "end" at a cut after a pause drains it, no swell
    "lookahead": 0.3,   # s: a dip starts this long before the first word of a phrase and is complete on the word
    "hold": 0.1,        # s after the last word of a phrase before the music starts back up
    "release": 0.6,     # s the music takes to come back up (as far as its pause lets it)
    "min_pause": 0.7,   # s: a silence between two words shorter than this is no pause, the music stays down through it;
                        #   a pause of exactly this long lifts it by nothing
    "full_pause": 1.3,  # s: a pause this long or longer lifts the music by the whole "duck"; between min_pause and this,
                        #   by a part that grows smoothly with the pause (1.0 s: half). Equal to min_pause: every pause
                        #   comes up as far as hold / release / lookahead let it
}
_MUSIC_RANGES = {"start": (0.0, 36000.0), "bed": (-40.0, 0.0), "duck": (0.0, 30.0), "fade_in": (0.005, 10.0),
                 "fade_out": (0.005, 30.0), "lookahead": (0.02, 3.0), "hold": (0.0, 3.0), "release": (0.05, 5.0),
                 "min_pause": (0.0, 10.0), "full_pause": (0.0, 20.0)}
RECORD = "encode.json"          # beside meta.json: what each mp4 of the film was made from (see encode_record)
MUSIC_DIR = "music"             # out/music/<film>_music.mp4: the film WITH music (music_mp4_path); never tracked by git
MUSIC_SUFFIX = "_music"


def music_spec(spec):
    """A film's MUSIC literal checked and completed with MUSIC_DEFAULTS: {'file', 'start', 'bed', 'duck', ...}.
    None and {} are no music (None is returned). Raises ValueError saying what is wrong."""
    if spec is None or spec == {}:
        return None
    if not isinstance(spec, dict):
        raise ValueError('MUSIC must be a dict, e.g. {"file": "assets/music/numbers_instrumental.mp3"}, not %r' % (spec,))
    unknown = sorted(str(k) for k in set(spec) - set(("file",) + tuple(MUSIC_DEFAULTS)))
    if unknown:
        raise ValueError("unknown key%s %s (MUSIC knows: file, %s)"
                         % ("s" if len(unknown) > 1 else "", ", ".join(repr(k) for k in unknown), ", ".join(MUSIC_DEFAULTS)))
    path = spec.get("file")
    if not isinstance(path, str) or not path.strip() or os.path.isabs(path):
        raise ValueError('"file" must be the track\'s path relative to the project root, e.g. '
                         '"assets/music/numbers_instrumental.mp3", not %r' % (path,))
    out = {"file": os.path.normpath(path.strip()).replace(os.sep, "/")}
    for key, default in MUSIC_DEFAULTS.items():
        val = spec.get(key, default)
        if key == "end":
            if val is None:
                out[key] = None
            elif isinstance(val, str) and val.strip():
                out[key] = val.strip()
            elif isinstance(val, (int, float)) and not isinstance(val, bool) and val > 0:
                out[key] = round(float(val), 4)
            else:
                raise ValueError('"end" is film seconds (> 0), a sentence of the narration ("b22") or None, not %r' % (val,))
            continue
        lo, hi = _MUSIC_RANGES[key]
        if isinstance(val, bool) or not isinstance(val, (int, float)) or not lo <= val <= hi:
            raise ValueError('"%s" must be a number from %g to %g, not %r' % (key, lo, hi, val))
        out[key] = round(float(val), 4)
    if out["full_pause"] < out["min_pause"]:
        raise ValueError('"full_pause" (%g s) must not be shorter than "min_pause" (%g s): the music comes up by nothing '
                         'at min_pause and by the whole duck from full_pause on' % (out["full_pause"], out["min_pause"]))
    return out


def _np():
    import numpy as np                     # (only the audio functions need numpy; the rest of post works without it)

    return np


def _rc(x):
    """Raised-cosine ramp: 0 for x <= 0, 1 for x >= 1, smooth (no step in level or slope) in between."""
    np = _np()
    return 0.5 - 0.5 * np.cos(np.pi * np.clip(x, 0.0, 1.0))


def decode_audio(path, filters=(), channels=2, sr=AUDIO_RATE):
    """Any sound file (or the sound of a video) as float64 samples, shape (n, channels), through ffmpeg with optional
    audio filters (applied before the output rate and channel count)."""
    np = _np()
    cmd = [shutil.which("ffmpeg"), "-v", "error", "-i", path, "-map", "0:a:0"]
    if filters:
        cmd += ["-af", ",".join(filters)]
    cmd += ["-f", "f32le", "-ac", str(channels), "-ar", str(sr), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float64).reshape(-1, channels)


def write_wav(path, x, sr=AUDIO_RATE):
    """Float samples (n, channels) as a 32-bit float WAV (nothing is rounded to 16 bits on the way to the encoder)."""
    import struct

    np = _np()
    x = np.asarray(x, dtype="<f4")
    if x.ndim == 1:
        x = x[:, None]
    ch, data = x.shape[1], x.tobytes()
    head = (b"RIFF" + struct.pack("<I", 4 + 26 + 12 + 8 + len(data)) + b"WAVE"
            + b"fmt " + struct.pack("<IHHIIHHH", 18, 3, ch, sr, sr * ch * 4, ch * 4, 32, 0)
            + b"fact" + struct.pack("<II", 4, len(x)) + b"data" + struct.pack("<I", len(data)))
    with open(path, "wb") as f:
        f.write(head)
        f.write(data)
    return path


def _k_filter(n_fft, sr, phone=False):
    """Frequency response of the BS.1770 K-weighting (its two biquads, for any sample rate) at the bins of an
    n_fft-point rfft; phone=True also applies a 4th-order high-pass at 300 Hz (a phone speaker's bass)."""
    np = _np()
    f = np.fft.rfftfreq(n_fft, 1.0 / sr)
    z = np.exp(-2j * np.pi * f / sr)
    k = np.tan(np.pi * 1681.974450955533 / sr)
    vh, q = 10 ** (3.999843853973347 / 20.0), 0.7071752369554196
    vb, a0 = vh ** 0.4996667741545416, 1.0 + k / q + k * k
    h = ((vh + vb * k / q + k * k) / a0 + 2 * (k * k - vh) / a0 * z + (vh - vb * k / q + k * k) / a0 * z * z) / \
        (1.0 + 2 * (k * k - 1) / a0 * z + (1 - k / q + k * k) / a0 * z * z)
    k, q = np.tan(np.pi * 38.13547087602444 / sr), 0.5003270373238773
    a0 = 1.0 + k / q + k * k
    h = h * (1.0 - 2.0 * z + z * z) / (1.0 + 2 * (k * k - 1) / a0 * z + (1 - k / q + k * k) / a0 * z * z)
    if phone:
        h = h / np.sqrt(1.0 + (300.0 / np.maximum(f, 1e-6)) ** 8)
    return h


def k_weighted(x, sr=AUDIO_RATE, phone=False):
    """x (n,) or (n, channels) through the K-weighting filter (BS.1770), as the causal filter (applied in the
    frequency domain on a zero-padded copy: the same samples as the two biquads, to rounding)."""
    np = _np()
    x = np.asarray(x, dtype=np.float64)
    x = x[:, None] if x.ndim == 1 else x
    m = 1
    while m < len(x) + sr:
        m *= 2
    return np.fft.irfft(np.fft.rfft(x, m, axis=0) * _k_filter(m, sr, phone)[:, None], m, axis=0)[:len(x)]


def block_loudness(x, sr=AUDIO_RATE, window=0.4, hop=0.1, phone=False, weighted=None):
    """(block start times in s, loudness of each block in LUFS): BS.1770 blocks of `window` seconds every `hop`
    (0.4 / 0.1: momentary; 3.0: short-term), the channels' K-weighted power summed. weighted = k_weighted(x) when
    the caller has it already."""
    np = _np()
    y = k_weighted(x, sr, phone) if weighted is None else weighted
    p = np.concatenate([[0.0], np.cumsum((y * y).sum(axis=1))])
    w, h = int(round(window * sr)), int(round(hop * sr))
    starts = np.arange(0, max(0, len(y) - w) + 1, h)
    return starts / float(sr), -0.691 + 10 * np.log10(np.maximum((p[starts + w] - p[starts]) / w, 1e-30))


def integrated_lufs(x, sr=AUDIO_RATE, phone=False):
    """Integrated loudness (BS.1770-4: 400 ms blocks, absolute gate -70 LUFS, relative gate -10 LU). Agrees with
    ffmpeg's ebur128 to 0.05 LU on the narrations and the track."""
    np = _np()
    _t, lk = block_loudness(x, sr, phone=phone)
    keep = lk > -70.0
    if not keep.any():
        return -70.0
    gate = 10 * np.log10(np.mean(10 ** (lk[keep] / 10.0))) - 10.0
    keep &= lk > gate
    return float(10 * np.log10(np.mean(10 ** (lk[keep] / 10.0))))


def _oversampled_peak(x, factor=4, half=16):
    """|sample| per sample of x (n, channels), the largest over the channels and over `factor` - 1 band-limited
    points between it and the next sample (Kaiser-windowed sinc, 2 * half taps): a true-peak meter's view."""
    np = _np()
    x = np.asarray(x, dtype=np.float64)
    x = x[:, None] if x.ndim == 1 else x
    peak = np.abs(x).max(axis=1)
    j = np.arange(-half + 1, half + 1)
    for p in range(1, factor):
        t = p / float(factor) - j
        c = np.sinc(t) * np.kaiser(2 * half, 8.0)
        c /= c.sum()
        for ch in range(x.shape[1]):
            y = np.correlate(np.pad(x[:, ch], (half - 1, half)), c, mode="valid")
            peak = np.maximum(peak, np.abs(y))
    return peak


def true_peak_db(x):
    """True peak (dBTP, 4x oversampled) of x (n,) or (n, channels)."""
    np = _np()
    return float(20 * np.log10(max(float(_oversampled_peak(x).max()), 1e-12)))


def limit_true_peak(x, ceiling_db=MIX_CEILING_DBTP, sr=AUDIO_RATE, reach=0.02):
    """A gentle look-ahead limiter for the sum: the gain is the smallest needed within +-`reach` seconds (by 1 ms
    blocks), smoothed with a Hann window of that reach, so it moves over 20 ms or more and never steps; every
    sample's true peak ends at or under the ceiling. Returns (samples, {'max_reduction_db', 'share_reduced'})."""
    np = _np()
    x = np.asarray(x, dtype=np.float64)
    info = {"max_reduction_db": 0.0, "share_reduced": 0.0}
    gain_all = np.ones(len(x))
    for _round in range(4):
        ceil = 10 ** ((ceiling_db - 0.02) / 20.0)
        need = np.minimum(1.0, ceil / np.maximum(_oversampled_peak(x), 1e-12))
        if need.min() >= 1.0:
            break
        b = sr // 1000
        nb = -(-len(need) // b)
        blk = np.pad(need, (0, nb * b - len(need)), constant_values=1.0).reshape(nb, b).min(axis=1)
        w = max(1, int(round(reach * 1000)))
        padded = np.pad(blk, (w + 1, w + 1), constant_values=1.0)
        low = padded[: nb].copy()
        for s in range(1, 2 * w + 3):
            low = np.minimum(low, padded[s: s + nb])
        kernel = np.hanning(2 * w + 3)[1:-1]
        smooth = np.convolve(np.pad(low, (w, w), constant_values=1.0), kernel / kernel.sum(), mode="valid")
        centres = (np.arange(nb) + 0.5) * b
        gain = np.minimum(1.0, np.interp(np.arange(len(x)), centres, smooth))
        x = x * gain[:, None]
        gain_all *= gain
    red = -20 * np.log10(np.maximum(gain_all, 1e-12))
    info.update(max_reduction_db=round(max(0.0, float(red.max())), 2), share_reduced=round(float(np.mean(red > 0.01)), 5))
    return x, info


def music_phrases(words, min_pause, stop):
    """The narration as PHRASES for the music: words [(start, end), ...] joined across every silence shorter than
    `min_pause`. A phrase that begins less than min_pause after t = 0 starts at the film's start, one that ends
    less than min_pause before the music's `stop` lasts to it: the music never comes up for a moment there."""
    out = []
    for a, b in sorted((float(a), float(b)) for a, b in words):
        if out and a - out[-1][1] < min_pause:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    if out and out[0][0] < min_pause:
        out[0][0] = -1e3
    if out and stop - out[-1][1] < min_pause:
        out[-1][1] = 1e6
    return out


def pause_grade(pause, min_pause, full_pause):
    """How much of the full rise a pause of `pause` seconds is allowed: 0 up to min_pause, 1 from full_pause on, a
    raised cosine between (continuous: a pause a little longer than min_pause lifts the music by a little)."""
    if pause <= min_pause:
        return 0.0
    if full_pause <= min_pause or pause >= full_pause:
        return 1.0
    return float(_rc((pause - min_pause) / float(full_pause - min_pause)))


def duck_curve(phrases, n, sr, lookahead, hold, release, min_pause=None, full_pause=None, fade_start=None):
    """0 .. 1 per sample: how far the music is dipped. Inside a phrase 1; before it a raised-cosine ramp over
    `lookahead` seconds that reaches 1 on its first word; after it 1 for `hold` seconds, then a ramp back to 0 over
    `release`. Where two phrases' ramps meet (a short pause) the larger value holds: the music comes up only part
    of the way. Given min_pause and full_pause, the rise in every pause between two phrases is scaled by
    pause_grade(its length) (the dip at its edges stays 1: the curve stays continuous and smooth), and so is the rise
    after the last phrase, graded by the time from its last word to `fade_start` (where the fade-out begins)."""
    np = _np()
    d = np.zeros(n)
    for a, b in phrases:
        i0 = max(0, int(np.floor((a - lookahead) * sr)))
        i1 = min(n, int(np.ceil((b + hold + release) * sr)) + 1)
        if i1 <= i0:
            continue
        t = np.arange(i0, i1) / float(sr)
        d[i0:i1] = np.maximum(d[i0:i1], np.minimum(_rc((t - (a - lookahead)) / lookahead),
                                                   1.0 - _rc((t - (b + hold)) / release)))
    if min_pause is None or full_pause is None:
        return d
    gaps = [(b0, a1) for (_a0, b0), (a1, _b1) in zip(phrases[:-1], phrases[1:])]
    if phrases and phrases[-1][1] < 1e5 and fade_start is not None:
        gaps.append((phrases[-1][1], None))                      # after the last word: up to where the fade begins
    for b0, a1 in gaps:
        g = pause_grade((fade_start if a1 is None else a1) - b0, min_pause, full_pause)
        if g >= 1.0:
            continue
        i0 = max(0, int(np.floor(b0 * sr)))
        i1 = n if a1 is None else min(n, int(np.ceil(a1 * sr)) + 1)
        if i1 > i0:
            d[i0:i1] = 1.0 - g * (1.0 - d[i0:i1])
    return d


def pause_rises(phrases, d, sr, duck, fade_start=None):
    """[(pause in s, how far the music comes up there in dB)] for every pause between two phrases of a duck curve
    (and the silence after the last word up to fade_start, when given)."""
    out = []
    gaps = [(b0, a1) for (_a0, b0), (a1, _b1) in zip(phrases[:-1], phrases[1:])]
    if phrases and phrases[-1][1] < 1e5 and fade_start is not None and fade_start > phrases[-1][1]:
        gaps.append((phrases[-1][1], fade_start))
    for b0, a1 in gaps:
        seg = d[max(0, int(b0 * sr)):max(0, int(a1 * sr)) + 1]
        if len(seg):
            out.append((round(a1 - b0, 3), round(float(duck * (1.0 - seg.min())), 2)))
    return out


def final_black(fades, frames, fps):
    """Film second at which the black the film ends on begins (its fades hold the picture at gain 0 from there to the
    last frame), or None when the last frame is not black."""
    if not fades:
        return None
    first = None
    for i in range(int(frames) - 1, -1, -1):
        if fade_gain(fades, i / float(fps)) > 0.0:
            break
        first = i
    return None if first is None else first / float(fps)


def mix_music(voice_wav, words, spec, frames, fps, stop=None, fades=None, root=ROOT):
    """The film's sound with the music under the narration, as float samples (n, 2) at AUDIO_RATE, n = exactly the
    film's length, and a dict of what was done. Deterministic: the same files and spec give the same samples.

      voice   the narration resampled exactly as mux_audio resamples it, centred (the same samples left and right,
              DUAL_MONO_GAIN_DB), padded or cut to the film
      music   spec["file"] from spec["start"] seconds, stereo, from t = 0; nothing loops: a track that ends early is
              followed by silence. It stops at `stop` (film seconds: MUSIC "end" worked out by the caller; None =
              the film's end), or at the start of the film's final black when that is sooner, with fade_out ending
              there; fade_in from t = 0
      level   gain so that the music not dipped measures spec["bed"] LU against the voice (integrated loudness of
              each), lowered by spec["duck"] dB along duck_curve(music_phrases(words)): dips before every phrase,
              comes back up only in pauses of min_pause or more
      sum     one gain on everything so that the programme measures PROGRAMME_LUFS, then limit_true_peak to
              MIX_CEILING_DBTP (it reports what it took)."""
    np = _np()
    n = int(round(int(frames) / float(fps) * AUDIO_RATE))
    length = n / float(AUDIO_RATE)
    v = decode_audio(voice_wav, ["aresample=%d" % AUDIO_RATE], channels=1)[:n, 0]
    v = np.pad(v, (0, n - len(v)))
    k = 10.0 ** (DUAL_MONO_GAIN_DB / 20.0)
    voice = np.stack([v * k, v * k], axis=1)
    end = length if stop is None else min(length, float(stop))
    black = final_black(fades, frames, fps)
    if black is not None:
        end = min(end, black)
    if end <= spec["fade_in"]:
        raise ValueError("the music would stop at %.3f s, before its fade-in is over" % end)
    n_end = int(round(end * AUDIO_RATE))
    track = os.path.join(root, spec["file"])
    s0 = int(round(spec["start"] * AUDIO_RATE))
    music = decode_audio(track, ["aresample=%d" % AUDIO_RATE, "atrim=start_sample=%d:end_sample=%d" % (s0, s0 + n_end)])
    if len(music) < int(0.4 * AUDIO_RATE):
        raise ValueError("%s has no sound from %.3f s on (start is past the end of the track?)" % (spec["file"], spec["start"]))
    played = min(len(music), n_end)
    missing = n_end - played
    music = np.pad(music[:played], ((0, n - played), (0, 0)))
    voice_lufs = integrated_lufs(voice)
    music_lufs = integrated_lufs(music[:played])
    bed_gain = voice_lufs + spec["bed"] - music_lufs
    # (words spoken after the music has stopped do not dip it before it stops)
    phrases = music_phrases([(a, b) for a, b in words if a < end], spec["min_pause"], end)
    fade_out = min(spec["fade_out"], end - spec["fade_in"])
    d = duck_curve(phrases, n, AUDIO_RATE, spec["lookahead"], spec["hold"], spec["release"], spec["min_pause"],
                   spec["full_pause"], end - fade_out)
    t = np.arange(n) / float(AUDIO_RATE)
    env = _rc(t / spec["fade_in"]) * (1.0 - _rc((t - (end - fade_out)) / fade_out))
    gain = 10.0 ** ((bed_gain - spec["duck"] * d) / 20.0) * env
    out = voice + music * gain[:, None]
    before = integrated_lufs(out)
    trim = PROGRAMME_LUFS - before
    out *= 10.0 ** (trim / 20.0)
    out, lim = limit_true_peak(out, MIX_CEILING_DBTP)
    rises = pause_rises(phrases, d, AUDIO_RATE, spec["duck"], end - fade_out)
    info = {"track": spec["file"], "start": spec["start"], "stops_at": round(end, 4),
            "stop_reason": "film end" if end >= length - 1e-9 else ("final black" if black is not None and end == black
                                                                     else "MUSIC end"),
            "track_ended_early_s": round(missing / float(AUDIO_RATE), 3) if missing > 0 else 0.0,
            "voice_lufs": round(voice_lufs, 2), "music_lufs_played": round(music_lufs, 2),
            "music_gain_db": round(bed_gain, 2), "bed_lu": spec["bed"], "duck_db": spec["duck"],
            "phrases": len(phrases), "fade_out_from": round(end - fade_out, 4),
            # every pause (and the silence after the last word up to the fade-out): its length and the rise there
            "pause_rises_s_db": [list(r) for r in rises],
            "pauses_where_it_rises_s": [p for p, r in rises if r >= 1.0],      # (by 1 dB or more)
            "programme_lufs_before_trim": round(before, 2), "programme_trim_db": round(trim, 2),
            "limiter": lim, "true_peak_dbtp": round(true_peak_db(out), 2)}
    return out, info


def file_sha1(path):
    """sha1 of a file's bytes (None when it is missing)."""
    try:
        h = hashlib.sha1()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def _code_hash(*objects):
    import inspect

    h = hashlib.sha1()
    for obj in objects:
        h.update(inspect.getsource(obj).encode("utf-8"))
    return h.hexdigest()[:16]


_FFMPEG_VERSION = []


def _ffmpeg_version():
    if not _FFMPEG_VERSION:
        try:
            out = subprocess.run([shutil.which("ffmpeg"), "-version"], capture_output=True).stdout.decode(errors="replace")
            _FFMPEG_VERSION.append(out.splitlines()[0] if out else "?")
        except (OSError, TypeError):
            _FFMPEG_VERSION.append("?")
    return _FFMPEG_VERSION[0]


def picture_key(film, variant, frame_start, frame_end, fps, captions, have, fades, parted, size=FINAL_SIZE, crf=16,
                preset="medium"):
    """Everything an encoded PICTURE depends on (the frames it uses with their size and modification time, captions,
    fades, settings, whether it is written in parts, the encoder's and the caption drawing's code, ffmpeg): two mp4s
    with the same key have the same video stream, so a new sound is muxed onto it instead of encoding it again."""
    base = _part_key(film, variant, frame_start, frame_end, frame_start, fps, size, crf, preset, captions, have, fades)
    with open(cap.__file__, "rb") as f:
        captions_code = hashlib.sha1(f.read()).hexdigest()[:16]
    code = _code_hash(encode, encode_parts, _part_key, usable_frames, upscale, apply_gain, fade_gain, check_fades)
    blob = json.dumps([base, captions_code, code, _ffmpeg_version(), SEGMENT_FRAMES if parted else 0])
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()


def sound_key(kind, audio=None, extra=None):
    """What an mp4's SOUND depends on: 'silent'; ('file', path): a file muxed as it is (the narration, or --audio);
    ('music', None, extra): a mix, extra = everything mix_music was given (see render.py)."""
    if kind == "silent":
        return "silent"
    what = [kind, AUDIO_RATE, AUDIO_BITRATE, DUAL_MONO_GAIN_DB, _code_hash(mux_audio)]
    if audio is not None:
        what.append(file_sha1(audio))
    if extra is not None:
        what += [MIX_VERSION, PROGRAMME_LUFS, MIX_CEILING_DBTP,
                 _code_hash(mix_music, music_phrases, duck_curve, pause_grade, limit_true_peak, _oversampled_peak,
                            integrated_lufs, block_loudness, k_weighted, _k_filter, final_black, decode_audio, write_wav),
                 extra]
    return hashlib.sha1(json.dumps(what, sort_keys=True, default=str).encode("utf-8")).hexdigest()


def encode_record(film, variant=None):
    """The film's record of what each of its mp4s was made from, {'outputs': {path: {'sha1', 'picture', 'sound'}}},
    kept beside meta.json (out/frames/<film>/encode.json; previews in their own directory). It lets an encode put a
    new sound under a picture that is already encoded (the music or its spec changed, the music-free copy is
    wanted) without encoding the picture again."""
    try:
        with open(os.path.join(frames_dir(film, variant), RECORD), encoding="utf-8") as f:
            rec = json.load(f)
        return rec if isinstance(rec.get("outputs"), dict) else {"outputs": {}}
    except (OSError, ValueError, AttributeError):
        return {"outputs": {}}


def _rel(path):
    return os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, "/")


def note_output(film, variant, path, picture, sound, about=None):
    """Record that `path` (just written) holds this picture and this sound (`about`: anything else worth knowing about
    it later, e.g. the MUSIC spec of a mix and its music-free copy, for tools/narration_sync.py)."""
    rec = encode_record(film, variant)
    rec["outputs"][_rel(path)] = {"sha1": file_sha1(path), "picture": picture, "sound": sound,
                                  "written": time.strftime("%Y-%m-%d %H:%M:%S")}
    if about:
        rec["outputs"][_rel(path)]["about"] = about
    os.makedirs(frames_dir(film, variant), exist_ok=True)
    dst = os.path.join(frames_dir(film, variant), RECORD)
    with open(dst + ".part", "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1)
    os.replace(dst + ".part", dst)


def recorded(film, variant, path, picture, sound=None):
    """True when `path` is on disk as it was written, with this picture (and, given, this sound)."""
    entry = encode_record(film, variant)["outputs"].get(_rel(path))
    return bool(entry) and entry.get("picture") == picture and (sound is None or entry.get("sound") == sound) \
        and os.path.exists(path) and entry.get("sha1") == file_sha1(path)


def picture_source(film, variant, picture, prefer=()):
    """An mp4 on disk, as it was written, whose video stream is this picture (the paths in `prefer` first), or None."""
    outs = encode_record(film, variant)["outputs"]
    order = [_rel(p) for p in prefer] + sorted(outs)
    for rel in order:
        e = outs.get(rel)
        path = os.path.join(ROOT, rel)
        if e and e.get("picture") == picture and os.path.exists(path) and e.get("sha1") == file_sha1(path):
            return path
    return None


def output_entry(film, path):
    """The record entry of an mp4 of `film` (final or any preview), or None: {'sha1', 'picture', 'sound', 'written',
    'about'?}, with 'current' True when the file on disk is still the one recorded."""
    rel = _rel(path)
    dirs = [frames_dir(film)]
    pre = os.path.join(OUT, "preview", film)
    if os.path.isdir(pre):
        dirs += sorted(os.path.join(pre, v) for v in os.listdir(pre))
    for d in dirs:
        try:
            with open(os.path.join(d, RECORD), encoding="utf-8") as f:
                entry = (json.load(f).get("outputs") or {}).get(rel)
        except (OSError, ValueError, AttributeError):
            continue
        if entry:
            return dict(entry, current=os.path.exists(path) and entry.get("sha1") == file_sha1(path))
    return None


# Where the film WITH music lives. out/<film>.mp4 (the deliverable git tracks) is always the film WITHOUT music, exactly
# as it is encoded without MUSIC; the mix, which carries the copyrighted track, goes into a directory of its own that
# git ignores (music_output_ready makes sure of it before anything is written there).
def music_mp4_path(mp4):
    """out/<film>.mp4 -> out/music/<film>_music.mp4 (a preview: out/preview/music/<film>_<variant>_music.mp4)."""
    head, tail = os.path.split(mp4)
    return os.path.join(head, MUSIC_DIR, os.path.splitext(tail)[0] + MUSIC_SUFFIX + ".mp4")


def is_music_mp4(path):
    """True for a path music_mp4_path makes (an mp4 in a 'music' directory whose name ends in _music.mp4)."""
    head, tail = os.path.split(os.path.abspath(path))
    return os.path.basename(head) == MUSIC_DIR and tail.endswith(MUSIC_SUFFIX + ".mp4")


def voice_mp4_of(music_mp4):
    """out/music/<film>_music.mp4 -> out/<film>.mp4: the same picture without music."""
    head, tail = os.path.split(os.path.abspath(music_mp4))
    return os.path.join(os.path.dirname(head), tail[:-len(MUSIC_SUFFIX + ".mp4")] + ".mp4")


IGNORE_ALL = ("# Written by render.py (engine/post.py music_output_ready): the mp4s here carry a copyrighted music track.\n"
              "# This directory ignores itself, this file included: nothing in it can be committed.\n*\n")


def music_output_ready(path):
    """Before an mp4 WITH music is written to `path`: its directory exists and ignores itself (a .gitignore of '*'
    inside it), and git, asked read-only, says the path is ignored and not tracked. Returns None when it may be
    written, else the reason it may not. Outside a git work tree (a copy of the project) there is nothing to ask.
    Only a path of music_mp4_path's form is accepted: no other directory is ever made to ignore itself."""
    if not is_music_mp4(path):
        return "%s is not where a film with music goes (music_mp4_path: <dir>/%s/<name>%s.mp4)" % (path, MUSIC_DIR,
                                                                                                 MUSIC_SUFFIX)
    d = os.path.dirname(os.path.abspath(path))
    try:
        os.makedirs(d, exist_ok=True)
        gi = os.path.join(d, ".gitignore")
        if not os.path.exists(gi):
            with open(gi + ".part", "w", encoding="utf-8") as f:
                f.write(IGNORE_ALL)
            os.replace(gi + ".part", gi)
    except OSError as e:
        return "cannot prepare %s: %s" % (d, e)
    git = shutil.which("git")
    if git is None:
        return None
    inside = subprocess.run([git, "-C", d, "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if inside.returncode != 0 or inside.stdout.strip() != b"true":
        return None                                             # not in a repository: nothing can commit it
    tracked = subprocess.run([git, "-C", d, "ls-files", "--error-unmatch", "--", os.path.basename(path)],
                             capture_output=True)
    if tracked.returncode == 0:
        return "%s is TRACKED by git: a file with the copyrighted track must never be written to a tracked path" % path
    ignored = subprocess.run([git, "-C", d, "check-ignore", "-q", "--", os.path.basename(path)], capture_output=True)
    if ignored.returncode != 0:
        return ("git does not ignore %s (check-ignore exit %d): a file with the copyrighted track must be git-ignored"
                % (path, ignored.returncode))
    return None


if __name__ == "__main__":
    # self-test without Blender: fake frames -> sheet + mp4 -> ffprobe
    import numpy as np

    film = "_posttest"
    os.makedirs(frames_dir(film), exist_ok=True)
    caps = cap.autotime("The real Minecraft font, word by word.", start=0.0, per_word=0.25, comma=0.1, period=0.2)
    tex = os.path.join(ROOT, "assets", "mc", "assets", "minecraft", "textures", "block")
    names = ["oak_planks", "cobblestone", "stone_bricks", "grass_block_top"]
    tiles = []
    for f in range(1, 37, 2):                                     # every 2nd frame only: tests the hold logic
        t = Image.open(os.path.join(tex, names[(f // 9) % len(names)] + ".png")).convert("RGB")
        arr = np.asarray(t.resize((720, 720), Image.NEAREST))
        arr = np.roll(arr, f * 6, axis=1)
        frame = Image.new("RGB", (720, 1280), (90, 120, 200))
        frame.paste(Image.fromarray(arr), (0, 560))
        frame.save(frame_path(film, f))
        if f % 6 == 1:
            tiles.append(frame.resize((180, 320), Image.LANCZOS))
    write_meta(film, {"fps": 24, "frame_start": 1, "frame_end": 36, "captions": caps, "signature": "selftest",
                      "frames": {str(f): "selftest" for f in range(1, 37, 2)}})
    words = [cap.caption_at(caps, (f - 1) / 24.0) for f in range(1, 37, 6)]
    print("wrote", contact_sheet(tiles, ["%.2fs" % ((f - 1) / 24.0) for f in range(1, 37, 6)], words,
                                 os.path.join(OUT, "test", "post_sheet.png")))
    try:
        encode(film, out_path=os.path.join(OUT, "test", "post_test.mp4"))
        raise SystemExit("encode() must refuse a film with missing frames")
    except RuntimeError as e:
        print("refused as it should:", str(e)[:90], "...")
    mp4 = encode(film, out_path=os.path.join(OUT, "test", "post_test.mp4"), allow_holds=True)
    print(probe(mp4))
    # sound: a one-second mono tone under the 1.5 s film. The picture must not change by one bit, the audio must be
    # AAC 48 kHz stereo from t = 0 and as long as the picture (the missing half second is silence)
    tone = os.path.join(OUT, "test", "post_test_tone.wav")
    subprocess.check_call([shutil.which("ffmpeg"), "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                           "sine=frequency=440:duration=1.0:sample_rate=24000", "-ac", "1", tone])
    with_sound = os.path.join(OUT, "test", "post_test_sound.mp4")
    info = mux_audio(mp4, tone, with_sound)
    assert video_md5(with_sound) == video_md5(mp4), "mux_audio changed the picture"
    assert (info["codec"], info["sample_rate"], info["channels"]) == ("aac", 48000, 2), info
    assert abs(info["duration"] - 1.5) < 0.002 and abs(info["start_time"]) < 1e-6, info
    silent = encode(film, out_path=os.path.join(OUT, "test", "post_test_again.mp4"), allow_holds=True, audio=tone)
    assert video_md5(silent) == video_md5(mp4) and probe_audio(silent)["channels"] == 2
    print("sound:", info, "- picture stream identical with and without it")
    # a long film in parts: three parts of 12 frames, the command "interrupted" after every part (a deadline in the
    # past allows one part per call). The result must be the same film as the one-pass encode: frame count, length,
    # every decoded picture with its caption (not the same bits: each part starts its own GOP), sound from t = 0
    parted = os.path.join(OUT, "test", "post_test_parts.mp4")
    calls = 0
    while encode_parts(film, out_path=parted, allow_holds=True, audio=tone, segment=12, deadline=0.0) is None:
        calls += 1
        assert calls < 5 and os.path.exists(parted[:-4] + ".parts.json")
    assert calls == 2, calls                                      # two unfinished calls, the third joins
    one, many = probe(mp4), probe(parted)
    assert many["frames"] == one["frames"] == 36 and abs(many["duration"] - one["duration"]) < 1e-3, (one, many)

    def decoded(path):
        raw = subprocess.check_output([shutil.which("ffmpeg"), "-v", "error", "-i", path, "-map", "0:v:0", "-vf",
                                       "scale=270:480", "-f", "rawvideo", "-pix_fmt", "gray", "-"])
        return np.frombuffer(raw, dtype=np.uint8).reshape(-1, 480, 270).astype(np.float32)

    a, b = decoded(mp4), decoded(parted)
    worst = float(np.abs(a - b).mean(axis=(1, 2)).max())
    assert a.shape == b.shape and worst < 1.5, (a.shape, b.shape, worst)
    sound = probe_audio(parted)
    assert sound["channels"] == 2 and abs(sound["duration"] - 1.5) < 0.002 and abs(sound["start_time"]) < 1e-6, sound
    left = [n for n in os.listdir(os.path.join(OUT, "test")) if n.startswith("post_test_parts.") and n != "post_test_parts.mp4"]
    assert not left, left
    print("parts: 3 parts over 3 calls -> %d frames, %.3f s, largest mean picture difference to the one-pass film "
          "%.2f of 255, sound %s" % (many["frames"], many["duration"], worst, sound))
    # fades: a dip to black around frame 19 (black ON it, three frames out, two held, three back). The picture goes
    # dark, the caption on top of it does not; a film without fades is the same file as before, bit for bit
    t = lambda f: (f - 1) / 24.0                                  # noqa: E731
    dip = [(t(16), t(19), 1.0, 0.0), (t(19), t(21), 0.0, 0.0), (t(21), t(24), 0.0, 1.0)]
    gains = [round(fade_gain(check_fades(dip), t(f)), 4) for f in range(15, 26)]
    assert gains == [1.0, 1.0, 0.6667, 0.3333, 0.0, 0.0, 0.0, 0.3333, 0.6667, 1.0, 1.0], gains
    plain = encode(film, out_path=os.path.join(OUT, "test", "post_test_nofade.mp4"), allow_holds=True, fades=[])
    assert video_md5(plain) == video_md5(mp4), "an empty fade list changed the encode"
    dipped = encode(film, out_path=os.path.join(OUT, "test", "post_test_fade.mp4"), allow_holds=True, fades=dip)
    c = decoded(dipped)
    word19 = cap.caption_at(caps, t(19))
    band = slice(int(480 * cap.CAPTION_BAND[0]), int(480 * cap.CAPTION_BAND[1]))
    sky = slice(0, 100)                                            # the top of the fake frame: flat blue, no caption
    assert word19 and c[18, sky].mean() < 20.0 and a[18, sky].mean() > 80.0, (word19, c[18, sky].mean(), a[18, sky].mean())
    assert c[18, band].max() > 200.0, c[18, band].max()            # the caption is still white on the black frame
    assert abs(c[14, sky].mean() - a[14, sky].mean()) < 1.0 and abs(c[24, sky].mean() - a[24, sky].mean()) < 1.0
    ratio = float(c[16, sky].mean() / a[16, sky].mean())           # frame 17: gain 2/3 (limited-range video: about)
    assert 0.55 < ratio < 0.78, ratio
    calls = 0
    part_fade = os.path.join(OUT, "test", "post_test_parts_fade.mp4")
    while encode_parts(film, out_path=part_fade, allow_holds=True, segment=12, deadline=0.0, fades=dip) is None:
        calls += 1
        assert calls < 5
    d = decoded(part_fade)
    assert d.shape == c.shape and float(np.abs(d - c).mean(axis=(1, 2)).max()) < 1.5
    k0 = _part_key(film, None, 1, 12, 1, 24, FINAL_SIZE, 16, "medium", caps, [1, 3, 5, 7, 9, 11])
    assert k0 == _part_key(film, None, 1, 12, 1, 24, FINAL_SIZE, 16, "medium", caps, [1, 3, 5, 7, 9, 11], check_fades(dip)), \
        "a fade outside a part changed its key"
    assert _part_key(film, None, 13, 24, 1, 24, FINAL_SIZE, 16, "medium", caps, [13, 15], check_fades(dip)) != \
        _part_key(film, None, 13, 24, 1, 24, FINAL_SIZE, 16, "medium", caps, [13, 15])
    Image.fromarray(np.concatenate([c[i] for i in (15, 16, 17, 18, 20, 21, 22, 23)], axis=1).astype(np.uint8)).save(
        os.path.join(OUT, "test", "post_fade_strip.png"))
    print("fades: gains of frames 15-25 %s; frame 19 picture %.1f of 255 (was %.1f), its caption %r still at %.0f; "
          "frame 17 at %.2f of its brightness; no fades = the same file; in parts the same pictures"
          % (gains, c[18, sky].mean(), a[18, sky].mean(), word19, c[18, band].max(), ratio))
