"""Checker probe (question lift): re-speak The Hello with b23 lifted 3.5 in THIS process, output redirected to
out/test/check_narrate_lift_film/ (narration/ and the author's out/test files are only read), then compare with the
author's listening copy and the committed narration.

    $TTS tools/check_narrate_lift_film.py
"""
import hashlib, json, os, sys, warnings
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import narrate as T  # noqa

D = os.path.join(ROOT, "out", "test", "check_narrate_lift_film")
os.makedirs(D, exist_ok=True)
T.OUT_TEST = D
eng = T.Engines(2)
data = T.narrate("hello", eng, lift_lines={"b23": (3.5, None)})
sha = lambda p: hashlib.sha1(open(p, "rb").read()).hexdigest()
mine = os.path.join(D, "narrate_hello_am_adam_liftb233p5.wav")
author = os.path.join(ROOT, "out", "test", "narrate_hello_am_adam_liftb233p5.wav")
aj = json.load(open(author[:-4] + ".json"))
out = {"mine_sha1": sha(mine), "author_sha1": sha(author), "same_wav": sha(mine) == sha(author),
       "same_words": [(w["start"], w["end"]) for w in data["words"]] == [(w["start"], w["end"]) for w in aj["words"]],
       "same_lift_json": data["sentences"][-1].get("lift") == aj["sentences"][-1].get("lift"),
       "lift_json": data["sentences"][-1].get("lift")}
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(D, "compare.json"), "w"), indent=1)
