"""Leg Day re-voiced: every shot's frames in the film the directors shot (am_michael, 1572 frames) against the
re-voiced one (am_adam x1.35), and each shot's words with their old and new frames: what the sequence directors
re-time from.

    $BPY -m tools.legday_revoice [--json]               # (Blender's python: films/legday.py imports the engine)
    $BPY -m tools.legday_revoice --from out/test/narrate_legday_am_adam_t1.35.json
                                                        # the same for a LISTENING copy (tools/narrate.py --voice ...),
                                                        #   before it is the film's own voice
    $BPY -m tools.legday_revoice --map 1169 1210 1373   # old film frames -> the same moment in the new film: the frame
                                                        #   of the same word (+ the same offset after it, capped at the
                                                        #   new shot's end); before a shot's first word, the same offset
                                                        #   from the shot's start
    $BPY -m tools.legday_revoice --events               # the film's fixed clocks on the new frames: the patrol, the
                                                        #   release and the landing, the poofs, the repeats, the dip

The old plan is out/test/legday_revoice/timeline_1572.json (tools.legday_timeline --json of the shot film, saved
before the re-voice), its narration out/test/legday_revoice/narration_1572.json (+ .wav); the new plan is computed
from narration/legday.json as tools.legday_timeline does (or from --from).

Flags per shot: SHORT (under 1.3 s: one action, not two), and the shot-length ratio new / old.
"""
import json
import os
import sys

from engine import narration
from films import legday as LD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(ROOT, "out", "test", "legday_revoice", "timeline_1572.json")
OLD_NAR = os.path.join(ROOT, "out", "test", "legday_revoice", "narration_1572.json")
SHORT = 1.3


def new_narration(path=None):
    """The re-voiced Narration: the film's own (checked against NARRATION) or a listening copy's json."""
    if path is None:
        return narration.load("legday", LD.NARRATION, fps=LD.FPS)
    with open(path) as f:
        return narration.Narration(json.load(f), fps=LD.FPS)


def old_narration():
    with open(OLD_NAR) as f:
        return narration.Narration(json.load(f), fps=LD.FPS)


def old_rows():
    with open(OLD) as f:
        return {r["shot"]: r for r in json.load(f)}


def table(path=None):
    """(Narration, rows): every shot old -> new with its words (old frame, new frame, offset in the new shot)."""
    nar = new_narration(path)
    new = LD.timeline(nar)
    old = old_rows()
    rows = []
    for r in new:
        o = old.get(r.name)
        ow = {}
        if o:
            for w, fr in o["words"]:
                ow.setdefault(w, []).append(fr)
        words, seen = [], {}
        for w, fr in r.words:
            k = seen.get(w, 0)
            seen[w] = k + 1
            of = ow.get(w, [])
            words.append({"word": w, "new": fr, "new_offset": fr - r.frame_start,
                          "old": of[k] if k < len(of) else None,
                          "old_offset": (of[k] - o["frame_start"]) if o and k < len(of) else None})
        rows.append({"shot": r.name, "sequence": r.sequence, "beat": r.beat, "sky": r.sky,
                     "old": None if not o else [o["frame_start"], o["frame_end"], o["frames"], round(o["seconds"], 2)],
                     "new": [r.frame_start, r.frame_end, r.frames, round(r.seconds, 3)],
                     "ratio": None if not o else round(r.frames / float(o["frames"]), 2),
                     "short": r.seconds < SHORT, "words": words})
    return nar, rows


def map_frames(frames, path=None):
    """Old film frame -> new film frame (see the module docstring): [(old, shot, new, why)]."""
    old_nar, nar = old_narration(), new_narration(path)
    orows = old_rows()
    new_rows = {r.name: r for r in LD.timeline(nar)}
    out = []
    for f in frames:
        shot = next((n for n, r in orows.items() if r["frame_start"] <= f <= r["frame_end"]), None)
        if shot is None:                       # before the film (a pre-roll): keyed relative to a word, not mapped
            out.append((f, "before the film", f, "a pre-roll: re-derive it from its word"))
            continue
        o, n = orows[shot], new_rows[shot]
        before = [w for w in old_nar.words if w.frame <= f and o["frame_start"] <= w.frame <= o["frame_end"]]
        if before:
            w = before[-1]
            nw = nar.words[w.index]
            g = min(nw.frame + (f - w.frame), n.frame_end)
            why = "%r %d+%d" % (w.caption, nw.frame, f - w.frame)
        else:
            g = min(n.frame_start + (f - o["frame_start"]), n.frame_end)
            why = "shot start %d%+d" % (n.frame_start, f - o["frame_start"])
        out.append((f, shot, g, why))
    return out


def events(path=None):
    """The film's clocks that do not follow the words, on the new frames (lines of text)."""
    from films import legday_common as LC
    nar = new_narration(path)
    T = {r.name: r for r in LD.timeline(nar)}
    out = []
    rel = T[LC.RELEASE[0]].at(LC.RELEASE[1])
    land = rel + LC.LAND_AFTER
    r19 = T["rd19_drop"]
    fell, road = r19.at("fell"), r19.at("road")
    out.append("release on %r %d (rd19 %d-%d, +%d in the shot); the anvils land %d (+%d), 'fell' %d, 'road' %d; the "
               "poofs (24 frames after the kill) about %d-%d; rd19 ends %d"
               % (LC.RELEASE[1], rel, r19.frame_start, r19.frame_end, rel - r19.frame_start, land,
                  land - r19.frame_start, fell, road, land + 21, land + 26, r19.frame_end))
    # the patrol clock: the captain's feet (an estimate at the march's 1.911 blocks/s back from the landing; the
    # build measures them: tools.legday_state prints the clock)
    speed = 1.911
    for name, f in (("rd15 start", T["rd15_pillagers"].frame_start), ("rd15 end", T["rd15_pillagers"].frame_end),
                    ("tp18 'flipped'", T["tp18_lever"].at("flipped")), ("rd19 start", r19.frame_start),
                    ("the release, %r" % LC.RELEASE[1], rel), ("landing", land)):
        out.append("  the captain about y %.1f on %d (%s)" % (LC.CAPTAIN_LAND_Y + speed * (land - f) / 24.0, f, name))
    for a, b in (("cl11_climb", "cl22_dusk"), ("cl12_legday", "cl23_legday")):
        ra, rb = T[a], T[b]
        oa = [f - ra.frame_start for _w, f in ra.words]
        ob = [f - rb.frame_start for _w, f in rb.words]
        out.append("%s %d f / %s %d f; word offsets %s / %s%s" % (a, ra.frames, b, rb.frames, oa, ob,
                   "" if (a != "cl12_legday" or (oa == ob and ra.frames == rb.frames)) else "   NOT EQUAL"))
    r22 = T["cl22_dusk"]
    dip = LD.DIPS["cl22_dusk"]
    out.append("the dip: fading from %d, black %d-%d, back by %d; cl22's first word %d" % (
        r22.frame_start - dip["out"], r22.frame_start, r22.frame_start + dip["hold"], r22.frame_start + dip["hold"]
        + dip["back"] + 1, r22.words[0][1]))
    out.append("END_BLACK %d-%d; 'reloading' %d; the film %d frames = %.2f s" % (
        nar.frames - LD.END_BLACK + 1, nar.frames, T["tp24_reloading"].at("reloading"), nar.frames, nar.duration))
    return out


# THE TWO SHOTS THAT RAISE on the re-voiced frames (the directors' code, untouched here): the smallest change that
# lets each build, applied IN MEMORY by --patched (the sequence files on disk are not edited; their directors make
# the real fix, see the lead's re-voice notes). (module, old text, new text, how many times)
PATCHES = (
    # pn05_milk: animals.milk(zuri, fill 224, empty, ...) needs the empty bucket BEFORE the tap; DRINK_ENDS is the
    # old film's absolute 303 ("doesn't" 309 there). Now "doesn't" is 215: the drink of pn04 (from 177, on the game's
    # 38 frames) empties the bucket on 215
    ("films.legday_pens", "DRINK_ENDS = 303 ", "DRINK_ENDS = 215 ", 1),
    # sq08_arms: its own assert (Steve square to the lens BEFORE "arms"): "arms" is now f0 + 5 (was f0 + 7) and the
    # pre-rolled step-in squares him on 314 = "arms"; three frames more of pre-roll (f0 - 24)
    ("films.legday_square", "f0 - 21", "f0 - 24", 3),
)


def patched_modules():
    """The sequence modules with PATCHES applied, compiled from their files' text and put into sys.modules (so that
    films/legday.py's importlib.import_module finds them). Returns the module names."""
    import importlib.util
    import types
    done = []
    for name in sorted({p[0] for p in PATCHES}):
        path = os.path.join(ROOT, *name.split(".")) + ".py"
        with open(path) as f:
            src = f.read()
        for mod, old, new, n in PATCHES:
            if mod == name:
                if src.count(old) != n:
                    raise SystemExit("PATCH %s: %r occurs %d times, not %d (the file changed: re-read the notes)"
                                     % (name, old, src.count(old), n))
                src = src.replace(old, new)
        m = types.ModuleType(name)
        m.__file__ = path
        m.__spec__ = importlib.util.spec_from_file_location(name, path)
        sys.modules[name] = m
        exec(compile(src, path, "exec"), m.__dict__)
        done.append(name)
    return done


def main(argv):
    path = None
    if "--patched" in argv:
        # a STRICT build with the two in-memory fixes, then tools.legday_state on it (its options after --patched)
        os.environ["LEGDAY_STRICT"] = "1"
        rest = argv[argv.index("--patched") + 1:]
        import render  # noqa: F401  (bpy first: the film modules need mathutils)
        print("[legday_revoice] patched in memory (files untouched): %s" % ", ".join(patched_modules()))
        from tools import legday_state
        return legday_state.main(rest)
    if "--from" in argv:
        path = argv[argv.index("--from") + 1]
    if "--map" in argv:
        fr = [int(a) for a in argv[argv.index("--map") + 1:] if a.lstrip("-").isdigit()]
        for f, shot, g, why in map_frames(fr, path):
            print("%5d (%s) -> %5d   (%s)" % (f, shot, g, why))
        return 0
    if "--events" in argv:
        for line in events(path):
            print(line)
        return 0
    nar, rows = table(path)
    if "--json" in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print("Leg Day re-voiced: %d frames = %.2f s (was 1572 = 65.50 s)%s" % (
        nar.frames, nar.duration, "" if path is None else "   [listening copy %s]" % path))
    for r in rows:
        o = r["old"]
        print("%-15s %-6s %s  ->  %4d-%4d %3d f %.2f s%s%s" % (
            r["shot"], r["sequence"], "%4d-%4d %3d f %.2f s" % tuple(o) if o else "(new)" + " " * 18,
            r["new"][0], r["new"][1], r["new"][2], r["new"][3], "  x%.2f" % r["ratio"] if r["ratio"] else "",
            "   SHORT (under %.1f s)" % SHORT if r["short"] else ""))
        print("      " + "  ".join("%s %s->%d(+%d)" % (w["word"], w["old"] if w["old"] else "-", w["new"],
                                                       w["new_offset"]) for w in r["words"]))
    secs = [r["new"][3] for r in rows]
    print("shots %.2f .. %.2f s" % (min(secs), max(secs)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
