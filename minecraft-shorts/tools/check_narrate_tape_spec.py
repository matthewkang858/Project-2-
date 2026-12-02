"""Independent check of the "tape_speed" spec key (any Python 3; engine.narration is stdlib only).
-> out/test/check_narrate_tape_spec.json"""
import contextlib, io, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import narration as N
rep = {"hash": {}, "refused": {}, "accepted": {}}
FILMS = ["hello", "twoapples", "twentyminutes", "crammys", "legday", "sixseconds", "_narrated_demo"]
for f in FILMS:
    spec = N.read_spec(f)
    assert "tape_speed" not in spec
    h = N.spec_hash(spec)
    js = json.load(open(N.json_path(f)))
    rep["hash"][f] = {"absent": h, "json": js["spec_hash"], "json_has_tape_key": "tape_speed" in js,
                      "same_1.0": N.spec_hash(dict(spec, tape_speed=1.0)) == h,
                      "same_1": N.spec_hash(dict(spec, tape_speed=1)) == h,
                      "same_1.00004": N.spec_hash(dict(spec, tape_speed=1.00004)) == h,
                      "differs_1.35": N.spec_hash(dict(spec, tape_speed=1.35)) != h,
                      "differs_1.0001": N.spec_hash(dict(spec, tape_speed=1.0001)) != h,
                      "norm_1.0_has_key": "tape_speed" in N.normalise(dict(spec, tape_speed=1.0)),
                      "norm_1.35_value": N.normalise(dict(spec, tape_speed=1.35)).get("tape_speed")}
    assert h == js["spec_hash"], f
base = {"lines": ["One two."]}
for bad in [0.99, 0.9999, 1.61, 1.7, 2, 0, -1.35, "1.35", True, None, float("nan"), float("inf"), [1.35]]:
    try:
        N.normalise(dict(base, tape_speed=bad))
        rep["accepted"][repr(bad)] = "ACCEPTED (should be refused)"
    except N.NarrationError as e:
        rep["refused"][repr(bad)] = str(e)
    except Exception as e:                       # noqa: BLE001  (an unclear error type)
        rep["refused"][repr(bad)] = "NOT NarrationError: %s: %s" % (type(e).__name__, e)
for ok in [1.6, 1.60004, 0.99996, 1.2345678]:
    try:
        rep["accepted"][repr(ok)] = N.normalise(dict(base, tape_speed=ok)).get("tape_speed", "off (1.0)")
    except N.NarrationError as e:
        rep["refused"][repr(ok)] = str(e)
# a per-line tape speed
try:
    N.normalise({"lines": [{"text": "One two.", "tape_speed": 1.35}]})
    rep["per_line_tape_speed"] = "ACCEPTED (silently?)"
except N.NarrationError as e:
    rep["per_line_tape_speed"] = "refused: %s" % e
# the scratch film: load through the loader with the redirect, its attributes, part(), summary, prove()
N.NARRATION_DIR = os.path.join(ROOT, "out/test/narrate_tape")
spec = dict(N.read_spec("hello"), voice="am_adam", tape_speed=1.35)
nar = N.load("tape_hello", spec)
d = json.load(open(os.path.join(N.NARRATION_DIR, "tape_hello.json")))
caps = nar.captions()
pr = N.prove(nar)
early = 0
for w in nar.words:
    pass
rep["scratch_film"] = {
    "json_tape_speed": d.get("tape_speed"), "json_sample_rate": d.get("sample_rate"), "json_spec_tape": d["spec"].get("tape_speed"),
    "Narration.tape_speed": nar.tape_speed, "frames": nar.frames, "duration": nar.duration,
    "part_tape_speed": nar.part(nar.sentences[5].cut).tape_speed,
    "summary_first_line": nar.summary().splitlines()[0],
    "words_under_2_frames": sum(1 for w in nar.words if (w.end - w.start) * 24 < 2),
    "words_under_1_frame": sum(1 for w in nar.words if (w.end - w.start) * 24 < 1),
    "shortest_word": min(((w.end - w.start) * 24, w.text) for w in nar.words),
    "shortest_caption_frames": min(int(round((t1 - t0) * 24)) for _c, t0, t1 in caps),
    "prove": {k: v for k, v in pr.items() if not isinstance(v, (list, dict))}}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        N.load("tape_hello", dict(N.read_spec("hello"), voice="am_adam"))
    rep["stale_without_tape"] = "LOADED (should be stale)"
except N.NarrationError as e:
    rep["stale_without_tape"] = str(e)[:300]
json.dump(rep, open(os.path.join(ROOT, "out/test/check_narrate_tape_spec.json"), "w"), indent=1)
print(json.dumps(rep, indent=1))
