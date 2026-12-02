"""Checker probe (question lift): compatibility of engine/narration.py against HEAD.

    python3 tools/check_narrate_lift_compat.py      # stdlib only

* every film's spec (films/*.py with NARRATION) normalises and hashes identically under HEAD's engine/narration.py
  and the working copy; the hash equals narration/<film>.json's spec_hash
* random specs without "lift" (and with lift 0 / lift_from + lift 0) hash as HEAD's
* bad lifts refused, good ones accepted; the imports of engine/narration.py
"""
import ast
import importlib.util
import json
import os
import random
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import narration as N  # noqa: E402

OUT = os.path.join(ROOT, "out", "test", "check_narrate_lift_compat.json")


def head_module():
    src = subprocess.run(["git", "show", "HEAD:minecraft-shorts/engine/narration.py"], cwd=ROOT, capture_output=True,
                         text=True, check=True).stdout
    path = os.path.join(ROOT, "out", "test", "check_narrate_lift_head_narration.py")
    with open(path, "w") as f:
        f.write(src)
    spec = importlib.util.spec_from_file_location("head_narration", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.NARRATION_DIR = N.NARRATION_DIR
    return m


def main():
    H = head_module()
    res = {"films": {}, "random": {}, "refused": {}, "accepted": {}}
    films = []
    for fn in sorted(os.listdir(os.path.join(ROOT, "films"))):
        if not fn.endswith(".py"):
            continue
        txt = open(os.path.join(ROOT, "films", fn)).read()
        if "NARRATION = {" not in txt and "NARRATION={" not in txt:
            continue
        films.append(fn[:-3])
    for film in films:
        try:
            spec = N.read_spec(film)
        except Exception as e:  # noqa
            res["films"][film] = {"error": repr(e)}
            continue
        a, b = N.spec_hash(spec), H.spec_hash(spec)
        na, nb = N.normalise(spec), H.normalise(spec)
        js = os.path.join(ROOT, "narration", film + ".json")
        committed = json.load(open(js))["spec_hash"] if os.path.exists(js) else None
        res["films"][film] = {"hash_now": a, "hash_head": b, "same": a == b and na == nb,
                              "json_hash": committed, "json_current": committed == a}
    # random specs
    rnd = random.Random(7)
    words = "I thought the player had blue eyes wait he crouched once and stayed down hello town".split()
    same = 0
    n = 300
    for i in range(n):
        lines = []
        for j in range(rnd.randint(1, 6)):
            text = " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 8))) + rnd.choice([".", "?", "!", ","])
            kind = rnd.randint(0, 3)
            if kind == 0:
                lines.append(text)
            elif kind == 1:
                lines.append((text, round(rnd.uniform(0.1, 2.0), 3)))
            else:
                d = {"text": text, "speed": round(rnd.uniform(0.6, 1.4), 3)}
                if rnd.random() < 0.5:
                    d["pause"] = round(rnd.uniform(0.1, 2.0), 3)
                if rnd.random() < 0.5:
                    d["id"] = "l%d" % j
                lines.append(d)
        spec = {"lines": lines}
        if rnd.random() < 0.5:
            spec["voice"] = "am_adam"
        if rnd.random() < 0.5:
            spec["tape_speed"] = rnd.choice([1.0, 1.35, 1.2])
        h_head = H.spec_hash(spec)
        ok = N.spec_hash(spec) == h_head
        # lift 0 / 0.0 / lift_from with lift 0 on a dict line: as without
        spec0 = json.loads(json.dumps(spec))
        for ln in spec0["lines"]:
            if isinstance(ln, dict):
                ln["lift"] = 0
                ln["lift_from"] = N.words_of(ln["text"])[-1]
        ok = ok and N.spec_hash(spec0) == h_head
        same += ok
    res["random"] = {"specs": n, "same_hash_as_head_with_and_without_lift0": same}

    base = {"lines": ["One two.", {"text": "I thought the player had blue eyes?", "id": "q", "speed": 0.9}]}

    def with_(**kw):
        return dict(base, lines=[base["lines"][0], dict(base["lines"][1], **kw)])

    for name, kw in {"neg": dict(lift=-0.5), "neg_tiny": dict(lift=-0.004), "over": dict(lift=7.01), "over_round": dict(lift=7.004),
                     "big": dict(lift=12), "bool": dict(lift=True), "str": dict(lift="3"), "none": dict(lift=None),
                     "nan": dict(lift=float("nan")), "inf": dict(lift=float("inf")), "list": dict(lift=[3]),
                     "from_missing": dict(lift=3, lift_from="green"), "from_empty": dict(lift=3, lift_from=""),
                     "from_int": dict(lift=3, lift_from=4), "from_two_words": dict(lift=3, lift_from="blue eyes"),
                     "from_punct": dict(lift=3, lift_from="eyes?"), "from_case": dict(lift=3, lift_from="BLUE"),
                     "unknown_key": dict(lift=3, lift_up=1), "from_only_missing": dict(lift_from="green"),
                     "ok_7": dict(lift=7), "ok_3p5": dict(lift=3.5), "ok_int": dict(lift=2)}.items():
        try:
            nn = N.normalise(with_(**kw))
            res["accepted"][name] = nn["lines"][1]
        except N.NarrationError as e:
            res["refused"][name] = str(e)
        except Exception as e:  # noqa
            res["refused"][name] = "NOT NarrationError: %r" % e
    # imports of engine/narration.py
    tree = ast.parse(open(os.path.join(ROOT, "engine", "narration.py")).read())
    imps = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imps |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            imps.add((node.module or "").split(".")[0])
    res["imports"] = sorted(imps)
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1, default=str)
    print(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main()
