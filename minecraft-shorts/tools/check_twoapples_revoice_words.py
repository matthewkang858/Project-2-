"""Checker's probe (Two Apples re-voice): every "Words: <word> <frame>, ..." list in the sequence files' docstrings and
in the lead's re-voice report notes, against the timeline (films/twoapples.py timeline() on the committed narration).
No build; nothing written.

    $BPY -m tools.check_twoapples_revoice_words [path/to/twoapples_revoice_plan.json]
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

PAIR = re.compile(r"([A-Za-z']+)\s+(\d{1,4})\b")


def check(label, text, rows_by_name, all_words):
    bad = 0
    for m in re.finditer(r"(\b(?:sq|ev|tu|cu|bx)\d\d_[a-z]+)\b[^\n]*?\n?[^\n]*?Words:\s*(.*?)(?:\.|\n\s*\n|Spoken)", text,
                         re.S):
        shot, body = m.group(1), m.group(2)
        if shot not in rows_by_name:
            continue
        got = [(w, int(f)) for w, f in PAIR.findall(body)]
        want = rows_by_name[shot].words
        wl = [(w, f) for w, f in want]
        if got != wl[:len(got)] or len(got) != len(wl):
            bad += 1
            print("[words] %s %s: written %s / timeline %s" % (label, shot, got, wl))
    return bad


def main(argv):
    from engine import narration
    from films import twoapples as TA
    nar = narration.load("twoapples", TA.NARRATION, fps=TA.FPS)
    rows = {r.name: r for r in TA.timeline(nar)}
    total = 0
    for seq in ("square", "evening", "turn", "cure", "box"):
        path = os.path.join(ROOT, "films", "twoapples_%s.py" % seq)
        text = open(path).read()
        n = 0
        for m in re.finditer(r'def ((?:sq|ev|tu|cu|bx)\d\d_[a-z]+)\(st, s, C, nar\):\n\s+"""(.*?)"""', text, re.S):
            shot, doc = m.group(1), m.group(2)
            wm = re.search(r"Words:\s*(.*?)\.\s", doc, re.S)
            if not wm:
                print("[words] %s %s: no Words line" % (seq, shot))
                continue
            got = [(w, int(f)) for w, f in PAIR.findall(wm.group(1))]
            want = [(w, f) for w, f in rows[shot].words]
            fm = re.search(r"frames (\d+)-(\d+) \((\d+) f", doc)
            span = tuple(int(v) for v in fm.groups()) if fm else None
            ok_span = span == (rows[shot].frame_start, rows[shot].frame_end, rows[shot].frames)
            n += 1
            if got != want or not ok_span:
                total += 1
                print("[words] %s %s: docstring %s %s / timeline %s %s" % (
                    seq, shot, span, got, (rows[shot].frame_start, rows[shot].frame_end, rows[shot].frames), want))
        print("[words] films/twoapples_%s.py: %d docstrings checked" % (seq, n))
    if len(argv) > 0 and os.path.exists(argv[0]):
        rep = json.load(open(argv[0]))
        for sq in rep.get("sequences", []):
            note = sq.get("note", "")
            for m in re.finditer(r"\*\*((?:sq|ev|tu|cu|bx)\d\d)_[a-z]+\*\*[^\n]*\n- Words: ([^\n]*)", note):
                prefix, body = m.group(1), m.group(2)
                shot = [k for k in rows if k.startswith(prefix + "_")][0]
                got = [(w, int(f)) for w, f in PAIR.findall(body.split("Spoken")[0])]
                want = [(w, f) for w, f in rows[shot].words]
                if got != want:
                    total += 1
                    print("[words] report %s: %s / timeline %s" % (shot, got, want))
                else:
                    print("[words] report %s: ok (%d words)" % (shot, len(got)))
    print("[words] %d mismatch(es)" % total)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
