"""Checker's probe (not part of the pipeline): tools/narration_sync.py on ANY mp4 of the scratch film of
tools/narrate_tape.py (its narration redirected as narrate_tape does), e.g. the music-free copy on its own.

    $BPY -m tools.check_music_sync MP4 [--frozen] [narrate_tape flags]

Run it in a shadow copy of the project: narration_sync writes out/test/narration_sync_<mp4 name>.json there.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    from tools import narrate_tape as NT
    from tools import narration_sync

    mp4, rest = argv[0], argv[1:]
    film, voice, tape = NT.settings(rest)
    name, _spec = NT.redirect(film, voice, tape)
    return narration_sync.main([name, os.path.abspath(mp4), "--no-hear"])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
