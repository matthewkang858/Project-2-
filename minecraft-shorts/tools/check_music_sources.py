"""Checker's probe (not part of the pipeline): render.py --encode of the scratch film of tools/narrate_tape.py with
any MUSIC literal and any extra render.py flags, timed, with its exit code and what each mp4 is afterwards.

    $BPY -m tools.check_music_sources [--music-json J | --music] [--frozen] [-- EXTRA RENDER FLAGS]

Meant to be run in a COPY of the project (a shadow tree in the scratchpad), so that the author's proof files are not
touched. Prints one json line at the end: {"exit": code, "seconds": s, "files": {path: sha1}}.
"""
import hashlib
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def sha1(path):
    if not os.path.exists(path):
        return None
    h = hashlib.sha1()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main(argv):
    extra = []
    if "--" in argv:
        i = argv.index("--")
        argv, extra = argv[:i], argv[i + 1:]
    import render
    from engine import narration as N
    from tools import narrate_tape as NT

    film, voice, tape = NT.settings(argv)
    name, spec = NT.redirect(film, voice, tape)
    N.load(name, spec)
    music = NT.OPTIONS["music"]
    own = render.read_music
    render.read_music = lambda film_name: (dict(music) if music is not None else None) if film_name == name \
        else own(film_name)
    t0 = time.time()
    code = render.main([name, "--encode", "--res", "%dx%d" % NT.RES, "--samples", str(NT.SAMPLES)] + extra)
    dt = time.time() - t0
    files = {os.path.relpath(p, ROOT): sha1(p) for p in (NT.mp4_path(name), NT.voice_mp4_path(name))}
    print(json.dumps({"exit": code, "seconds": round(dt, 2), "files": files, "music": music, "extra": extra}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
