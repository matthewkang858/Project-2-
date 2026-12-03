"""Review probe (sound lens, Leg Day): the music mix and the captions frame by frame, measured on the ENCODED preview.

    $BPY -m tools.check_legday_review_sync_r2_mix   -> out/test/check_legday_review_sync_r2/mix.json (round 2: a copy of the round-1 probe)

Reads only: out/preview/music/legday_360x640_8spp_music.mp4 (the mix), out/preview/legday_360x640_8spp.mp4 (the
film without music), narration/legday.json + .wav, tools.legday_timeline --json, the source frames. Writes only the
json above. Measures:
  audio     the stems (voice = the wav at its least-squares gain per channel, music = mix - voice), per frame (1/24 s):
            music RMS dBFS, voice RMS dBFS, music momentary loudness (K, 400 ms centred); per word the voice minus the
            music over the word's own span (K-weighted power, dB); every pause between sentences: the music's top
            there against its median under speech; the end (where the music is last audible); the first / last
            samples (clicks), the audio past the last picture frame; 1 ms blocks whose first difference jumps far
            over their neighbours in the mix but not in the film without music (a click the mix added)
  captions  the per-frame caption list of the mix mp4 (tools.narration_sync.caption_frames), runs, flicker (a word
            seen in two runs), runs shorter than 3 frames, captions across a cut, captions on dark frames, per shot
            the frames between the last caption and the cut; the width of every caption as a share of the frame
  motion    on the source frames: the mean frame-to-frame change in every silence of 0.45 s or more
"""
import json
import os
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import captions as cap  # noqa: E402
from engine import post  # noqa: E402
from tools import narration_sync as NS  # noqa: E402

MIX = os.path.join(ROOT, "out", "preview", "music", "legday_360x640_8spp_music.mp4")
VOICE = os.path.join(ROOT, "out", "preview", "legday_360x640_8spp.mp4")
SRC = os.path.join(ROOT, "out", "preview", "legday", "360x640_8spp", "f_%04d.png")
SR = 48000


def db(x):
    return 20 * np.log10(max(float(x), 1e-12))


def main():
    out = {}
    nar = json.load(open(os.path.join(ROOT, "narration", "legday.json")))
    fps = nar["fps"]
    F = nar["frames"]
    words = nar["words"]
    sents = nar["sentences"]
    tl = json.loads(subprocess.check_output([sys.executable, "-m", "tools.legday_timeline", "--json"], cwd=ROOT,
                                            stderr=subprocess.DEVNULL))
    cuts = [(s["shot"], s["frame_start"], s["frame_end"]) for s in tl]

    # ------------------------------------------------------------------ audio
    mix = NS.decode_audio(MIX, SR, 2).astype(np.float64)
    vcopy = NS.decode_audio(VOICE, SR, 2).astype(np.float64)
    v = post.decode_audio(os.path.join(ROOT, "narration", "legday.wav"), ["aresample=48000"], channels=1)[:, 0]
    n = min(len(v), len(mix))
    v = np.pad(v[:n], (0, len(mix) - n))
    vv = float(np.dot(v, v))
    gl, gr = float(np.dot(mix[:, 0], v)) / vv, float(np.dot(mix[:, 1], v)) / vv
    voice = np.stack([v * gl, v * gr], axis=1)
    music = mix - voice
    hop = SR // fps
    nf = len(mix) // hop

    def per_frame_rms(x):
        y = x[:nf * hop].reshape(nf, hop, -1)
        return np.sqrt(np.mean(y ** 2, axis=(1, 2)))

    m_rms = per_frame_rms(music)
    v_rms = per_frame_rms(voice)
    mix_rms = per_frame_rms(mix)
    # momentary K loudness, 400 ms window centred on each frame
    km, kv = post.k_weighted(music, SR), post.k_weighted(voice, SR)
    pm = np.concatenate([[0.0], np.cumsum((km * km).sum(axis=1))])
    pv = np.concatenate([[0.0], np.cumsum((kv * kv).sum(axis=1))])

    def lufs(p, a, b):
        a, b = max(0, a), min(len(p) - 1, b)
        return -0.691 + 10 * np.log10(max((p[b] - p[a]) / max(b - a, 1), 1e-30))

    m_mom = [lufs(pm, int((f + 0.5) * hop - 0.2 * SR), int((f + 0.5) * hop + 0.2 * SR)) for f in range(nf)]
    out["frames_audio"] = [{"frame": f + 1, "music_rms_db": round(db(m_rms[f]), 1), "voice_rms_db": round(db(v_rms[f]), 1),
                            "music_mom_lufs": round(m_mom[f], 1)} for f in range(nf)]
    # per word: voice minus music over the word's span
    wrows = []
    for i, w in enumerate(words):
        a, b = int(w["start"] * SR), int(w["end"] * SR)
        if b - a < SR // 100:
            b = a + SR // 100
        lv, lm = lufs(pv, a, b), lufs(pm, a, b)
        wrows.append({"i": i, "word": w["caption"], "start": round(w["start"], 3), "frame": int(w["start"] * fps) + 1,
                      "voice_lufs": round(lv, 1), "music_lufs": round(lm, 1), "v_minus_m": round(lv - lm, 1)})
    out["words"] = wrows
    worst = sorted(wrows, key=lambda r: r["v_minus_m"])[:12]
    print("[mix] stems: voice gain L %.4f R %.4f" % (gl, gr))
    print("[mix] the 12 words with the least voice over music (K-weighted over the word):")
    for r in worst:
        print("       %-10s f%4d  voice %6.1f  music %6.1f  diff %5.1f" % (r["word"], r["frame"], r["voice_lufs"],
                                                                         r["music_lufs"], r["v_minus_m"]))
    diffs = np.array([r["v_minus_m"] for r in wrows])
    print("[mix] per word voice-music: median %.1f, p10 %.1f, min %.1f" % (np.median(diffs), np.percentile(diffs, 10),
                                                                          diffs.min()))
    # music under speech (median over speech frames) and in each sentence gap
    speech = np.zeros(nf, dtype=bool)
    for w in words:
        speech[int(w["start"] * fps):int(np.ceil(w["end"] * fps))] = True
    mm = np.array(m_mom)
    med_speech = float(np.median(mm[speech]))
    gaps = []
    for s, nx in zip(sents, sents[1:] + [None]):
        t0 = s["end"]
        t1 = nx["start"] if nx else nar["duration"]
        f0, f1 = int(t0 * fps), min(nf, int(np.ceil(t1 * fps)))
        seg = mm[f0:f1]
        top = float(seg.max()) if len(seg) else None
        k = int(np.argmax(seg)) + f0 + 1 if len(seg) else None
        gaps.append({"after": s["id"], "silence_s": round(t1 - t0, 3), "frames": [f0 + 1, f1],
                     "music_top_lufs": round(top, 1) if top is not None else None, "at_frame": k,
                     "rise_db": round(top - med_speech, 1) if top is not None else None})
    out["music_median_under_speech_lufs"] = round(med_speech, 1)
    out["gaps"] = gaps
    print("[mix] music momentary median under speech %.1f LUFS; in each silence between sentences:" % med_speech)
    for g in gaps:
        print("       after %-4s %.3f s  frames %4d-%4d  music top %6.1f at %s  rise %+5.1f dB"
              % (g["after"], g["silence_s"], g["frames"][0], g["frames"][1], g["music_top_lufs"], g["at_frame"],
                 g["rise_db"]))
    # the end: music level frame by frame from 1060
    print("[mix] the end, per frame: music RMS dBFS / voice RMS dBFS / music momentary")
    for f in range(1058, nf, 2):
        print("       f%4d  music %6.1f  voice %6.1f  mom %6.1f" % (f + 1, db(m_rms[f]), db(v_rms[f]), m_mom[f]))
    aud = np.flatnonzero(m_rms > 10 ** (-60 / 20.0))
    out["music_last_frame_over_-60dBFS"] = int(aud[-1] + 1) if len(aud) else None
    aud50 = np.flatnonzero(m_rms > 10 ** (-50 / 20.0))
    out["music_last_frame_over_-50dBFS"] = int(aud50[-1] + 1) if len(aud50) else None
    print("[mix] music last over -60 dBFS on frame %s, over -50 on %s" % (out["music_last_frame_over_-60dBFS"],
                                                                         out["music_last_frame_over_-50dBFS"]))
    # start / end samples
    out["mix_first_sample"] = [float(mix[0, 0]), float(mix[0, 1])]
    out["mix_first_1ms_max"] = float(np.abs(mix[:48]).max())
    out["mix_first_30ms_max"] = float(np.abs(mix[:1440]).max())
    out["mix_frame1_rms_db"] = round(db(mix_rms[0]), 1)
    out["mix_last_sample"] = [float(mix[-1, 0]), float(mix[-1, 1])]
    out["mix_last_50ms_max"] = float(np.abs(mix[-2400:]).max())
    pic = int(round(F / float(fps) * SR))
    out["samples_mix"] = len(mix)
    out["samples_picture"] = pic
    out["audio_past_picture_max"] = float(np.abs(mix[pic:]).max()) if len(mix) > pic else 0.0
    print("[mix] first sample %s, first 1 ms max %.2e, first 30 ms max %.2e, frame 1 RMS %.1f dBFS; last sample %s, "
          "last 50 ms max %.2e; samples %d against the picture's %d, past the picture max %.2e"
          % (out["mix_first_sample"], out["mix_first_1ms_max"], out["mix_first_30ms_max"], out["mix_frame1_rms_db"],
             out["mix_last_sample"], out["mix_last_50ms_max"], len(mix), pic, out["audio_past_picture_max"]))
    # music fade-in: rms of the first 5 ms blocks
    blk = SR // 200
    out["mix_first_10_blocks_5ms_db"] = [round(db(np.sqrt(np.mean(mix[i * blk:(i + 1) * blk] ** 2))), 1) for i in range(10)]
    print("[mix] first 50 ms in 5 ms blocks (dBFS):", out["mix_first_10_blocks_5ms_db"])
    # clicks: 1 ms blocks, max |first difference| against the median of the surrounding 40 ms, in the mix and the copy
    def jumps(x):
        d = np.abs(np.diff(x.mean(axis=1)))
        b = SR // 1000
        nb = len(d) // b
        mx = d[:nb * b].reshape(nb, b).max(axis=1)
        med = np.array([np.median(mx[max(0, i - 20):i + 20]) for i in range(nb)])
        return mx, med
    mxm, medm = jumps(mix)
    ratio = mxm / np.maximum(medm, 1e-6)
    cand = np.flatnonzero((ratio > 8.0) & (mxm > 0.01))
    mxv, medv = jumps(vcopy)
    rows = []
    for i in cand:
        rv = mxv[i] / max(medv[i], 1e-6) if i < len(mxv) else 0.0
        rows.append({"t": round(i / 1000.0, 3), "frame": int(i / 1000.0 * fps) + 1, "jump": round(float(mxm[i]), 4),
                     "ratio_mix": round(float(ratio[i]), 1), "ratio_voice_copy": round(float(rv), 1)})
    out["click_candidates"] = rows
    print("[mix] 1 ms blocks with a jump > 8x their neighbours (and > 0.01) in the mix: %d" % len(rows))
    for r in rows[:30]:
        print("       ", r)

    # ------------------------------------------------------------------ captions
    seen, scores = NS.caption_frames(MIX, [w["caption"] for w in words])
    out["seen"] = seen
    runs = []
    cur, start = None, None
    for i, c in enumerate(seen + [None]):
        if c != cur:
            if cur is not None:
                runs.append((cur, start + 1, i))
            cur, start = c, i
    expected = [w["caption"] for w in words]
    got = [r[0] for r in runs]
    out["caption_runs"] = runs
    out["caption_sequence_matches_script"] = got == expected
    print("[caps] %d frames decoded, %d runs, sequence == script: %s" % (len(seen), len(runs), got == expected))
    if got != expected:
        import difflib
        for op in difflib.SequenceMatcher(a=expected, b=got, autojunk=False).get_opcodes():
            if op[0] != "equal":
                print("[caps]   ", op[0], expected[op[1]:op[2]], "->", got[op[3]:op[4]], runs[op[3]:op[4]])
    short = [r for r in runs if r[2] - r[1] + 1 < 3]
    out["runs_under_3_frames"] = short
    print("[caps] runs under 3 frames:", short)
    low = sorted(((round(s, 3), i + 1, c) for i, (c, s) in enumerate(zip(seen, scores)) if c), key=lambda t: t[0])[:8]
    print("[caps] lowest match scores:", low)
    across = []
    for word, f0, f1 in runs:
        for name, a, b in cuts:
            if f0 <= b < f1:
                across.append({"word": word, "frames": [f0, f1], "cut_after": b, "shot": name})
    out["captions_across_a_cut"] = across
    print("[caps] captions across a cut:", across)
    per_shot = []
    for name, a, b in cuts:
        on = [i + 1 for i in range(a - 1, b) if seen[i]]
        per_shot.append({"shot": name, "frames": [a, b], "first_caption": on[0] if on else None,
                         "last_caption": on[-1] if on else None,
                         "uncaptioned_tail": (b - on[-1]) if on else b - a + 1,
                         "uncaptioned_head": (on[0] - a) if on else b - a + 1})
        r = per_shot[-1]
        print("[caps] %-15s %4d-%4d  head %2d  tail %2d" % (name, a, b, r["uncaptioned_head"], r["uncaptioned_tail"]))
    out["per_shot"] = per_shot
    # widths
    widths = []
    for wd in sorted(set(expected), key=len, reverse=True)[:14]:
        layer = np.asarray(cap.draw_caption(wd, (1080, 1920)))
        cols = np.flatnonzero((layer[..., 3] > 0).any(axis=0))
        rows_ = np.flatnonzero((layer[..., 3] > 0).any(axis=1))
        widths.append({"word": wd, "scale": cap.pick_scale(cap.display_word(wd)) if hasattr(cap, "display_word") else None,
                       "x0_pct": round(100 * cols[0] / 1080.0, 1), "x1_pct": round(100 * (cols[-1] + 1) / 1080.0, 1),
                       "y0_pct": round(100 * rows_[0] / 1920.0, 1), "y1_pct": round(100 * (rows_[-1] + 1) / 1920.0, 1)})
    out["caption_widths"] = widths
    for r in widths:
        print("[caps] width %-10s scale %s  x %5.1f-%5.1f %%  y %5.1f-%5.1f %%" % (r["word"], r["scale"], r["x0_pct"],
                                                                              r["x1_pct"], r["y0_pct"], r["y1_pct"]))

    # captions on dark frames (source frames, outside the band)
    from PIL import Image

    def lum(f):
        a = np.asarray(Image.open(SRC % f).convert("L"), dtype=np.float32)
        return float(a.mean())
    dark = []
    for f in list(range(1005, 1020)) + list(range(1160, 1171)):
        L = lum(f)
        dark.append({"frame": f, "source_mean_luma": round(L, 1), "caption": seen[f - 1]})
    out["dark_frames"] = dark
    print("[caps] around the dip and the end (source mean luma, caption):",
          [(d["frame"], d["source_mean_luma"], d["caption"]) for d in dark])

    # ------------------------------------------------------------------ motion in the silences
    def img(f):
        return np.asarray(Image.open(SRC % f).convert("L"), dtype=np.float32)
    mres = []
    for g in gaps:
        if g["silence_s"] < 0.45:
            continue
        f0, f1 = g["frames"]
        frames = [img(f) for f in range(f0, f1 + 1)]
        d1 = [float(np.mean(np.abs(a - b))) for a, b in zip(frames, frames[1:])]
        shots_in = sorted({nm for nm, a, b in cuts if a <= f1 and b >= f0})
        mres.append({"after": g["after"], "frames": [f0, f1], "shots": shots_in,
                     "mean_step": round(float(np.mean(d1)), 2), "min_step": round(float(np.min(d1)), 2),
                     "max_step": round(float(np.max(d1)), 2),
                     "first_vs_last": round(float(np.mean(np.abs(frames[0] - frames[-1]))), 2)})
        r = mres[-1]
        print("[motion] after %-4s %4d-%4d %-30s mean %5.2f min %5.2f max %6.2f first-vs-last %6.2f"
              % (r["after"], f0, f1, ",".join(shots_in), r["mean_step"], r["min_step"], r["max_step"], r["first_vs_last"]))
    out["pause_motion"] = mres
    dst = os.path.join(ROOT, "out", "test", "check_legday_review_sync_r2", "mix.json")
    with open(dst, "w") as f:
        json.dump(out, f, indent=1, default=float)
    print("->", dst)


if __name__ == "__main__":
    main()
