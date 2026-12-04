"""Checker probe (story angle): the NARRATION literal against stories/lavachicken.json character by character, and
every sentence of the spoken narration with its start, end, pause after it and words per second."""
import json
import re
import sys

from engine import narration

story = json.load(open("stories/lavachicken.json", encoding="utf-8"))
spec = narration.read_spec("lavachicken")
# the film's SCRIPT lines: a "context" line (spoken inside its phrase's call, never laid out: engine/narration.py THE
# SPEC; films/lavachicken.py keeps take 7's last two lines and the approved passage as context) is no line of it
lines = [l for l in spec["lines"] if not (isinstance(l, dict) and l.get("context"))]
print("context lines (spoken, never laid out):", [l["text"] for l in spec["lines"] if isinstance(l, dict) and l.get("context")])
joined = " ".join(l["text"] for l in lines)
print("story narration == join(NARRATION texts):", joined == story["narration"])
if joined != story["narration"]:
    for i, (a, b) in enumerate(zip(joined, story["narration"])):
        if a != b:
            print("first diff at", i, repr(joined[i - 20:i + 20]), repr(story["narration"][i - 20:i + 20]))
            break
words = re.findall(r"[A-Za-z']+", story["narration"])
print("story words:", len(words), "word_count field:", story["word_count"])
# beats: sentence ids per beat vs story beat lines
by_beat = {}
for l in lines:
    b = int(re.match(r"b(\d+)", l["id"]).group(1))
    by_beat.setdefault(b, []).append(l["text"])
for i, beat in enumerate(story["beats"], 1):
    got = " ".join(by_beat.get(i, []))
    if got != beat["line"]:
        print("BEAT %d MISMATCH: %r vs %r" % (i, got, beat["line"]))
print("beats checked:", len(story["beats"]), "beat ids in NARRATION:", sorted(by_beat))
print("spoken texts (say applied):")
for l in lines:
    sp = narration.spoken_text(l["text"], spec.get("say"))
    if sp != l["text"]:
        print("  %s: %r -> %r" % (l["id"], l["text"], sp))
print("non-ascii chars in texts:", [(l["id"], c) for l in lines for c in l["text"] if ord(c) > 127])

nar = narration.load("lavachicken", spec, fps=24)
print("duration %.3f s, frames %d, words %d, sentences %d" % (nar.duration, nar.frames, len(nar.words),
                                                             len(nar.sentences)))
print("first word start %.3f, last word end %.3f, tail %.3f" % (nar.words[0].start, nar.words[-1].end,
                                                               nar.duration - nar.words[-1].end))
speech = 0
for i, s in enumerate(nar.sentences):
    nxt = nar.sentences[i + 1].start if i + 1 < len(nar.sentences) else nar.duration
    dur = s.end - s.start
    speech += dur
    print("%-5s %6.2f-%6.2f (%4.2f s, %4.1f w/s) f%4d-%4d  gap after %4.2f  %s" % (
        s.id, s.start, s.end, dur, len(s.words) / dur, s.frame, s.frame_end, nxt - s.end, s.text))
print("speech %.2f s, pauses %.2f s" % (speech, nar.duration - speech))
# the longest gaps between words inside sentences
gaps = []
for a, b in zip(nar.words, nar.words[1:]):
    if a.sentence == b.sentence:
        gaps.append((b.start - a.end, a.caption, b.caption))
gaps.sort(reverse=True)
print("largest gaps inside sentences:", [(round(g, 3), a, b) for g, a, b in gaps[:8]])
# shortest words in frames
short = sorted(((w.frame_end - w.frame + 1), w.caption, w.frame) for w in nar.words)[:12]
print("shortest words (frames spoken):", short)
if "--words" in sys.argv:
    for w in nar.words:
        print("  %3d %-12s %7.3f-%7.3f f%4d-%4d s%d" % (w.index, w.caption, w.start, w.end, w.frame, w.frame_end,
                                                      w.sentence))
