"""Checker: do render.py's frame fingerprints (engine.stamp) follow what engine.chickenfarm animates?

    $BPY -m tools.check_chickenfarm            (no rendering, under a minute; exit code 1 if a case fails)

Built on the module's own proof film (chickenfarm._proof_cooker: the stand-alone set under the "under" sky, through
films.lookdev.Stage). A re-render keeps every frame whose fingerprint is unchanged, so:
  - the thrown egg (keyed holder, camera-facing constraint, motion blur off per object), its smoke and its burst must
    change the objects part on the frames they move, and nothing may change before the launch;
  - the hatch shot (Cooker.from_behind) must carry exactly one light more than the room shot: the back fill;
  - the burn shot: the grown hen stands unburnt on the growth frame and the next (one tick: identical fingerprints),
    the lava tick (flames, one object per fire image, keyed visibility) changes every frame until she is gone;
  - fingerprints must not depend on the order a process takes the frames in, and the same film built in another
    PROCESS must give the same digests (the trap of animated materials, CONTRACT.md): the tool runs itself again in
    a child process and compares.
"""
import json
import subprocess
import sys

FAILED = []


def ok(label, cond, detail=""):
    """Print one case; remember it when it failed."""
    if not cond:
        FAILED.append(label)
    print("%-4s %s%s" % ("OK" if cond else "FAIL", label, ("  [%s]" % detail) if detail else ""), flush=True)


def build():
    """The proof film: (scene, film, {still: frame}, {shot name: (first, last)}). The lava's surface objects are
    unlinked from the scene: their animated images (engine.fixtures, checked by tools/check_fixtures_stamp) would
    change the objects part every 2.4 frames and hide what this module animates."""
    from engine import chickenfarm as CF, quick

    scene = quick.reset()
    frames = CF._proof_cooker(scene)
    film, ck = CF._PROOF["film"], CF._PROOF["cooker"]
    for ob in ck.lava.objects:
        for coll in list(ob.users_collection):
            coll.objects.unlink(ob)
    marks = sorted((m.frame, m.name[len("shot_"):]) for m in scene.timeline_markers if m.name.startswith("shot_"))
    ranges = {}
    for i, (f, name) in enumerate(marks):
        ranges[name] = (f, marks[i + 1][0] - 1 if i + 1 < len(marks) else scene.frame_end)
    return scene, film, frames, ranges


def digests(scene, film, frames, order=None):
    """{frame: {'o': .., 'l': .., 'count': ..}} taken in `order` (default ascending)."""
    from engine import stamp

    fp = stamp.Fingerprinter(scene, film)
    out = {}
    for f in (order or sorted(frames)):
        r = fp.frame(f)
        out[f] = dict(o=r["parts"]["o"], l=r["parts"]["l"], fp=r["fp"], lights=r["count"]["lights"])
    return out


def wanted(frames, ranges):
    """The frames the cases look at."""
    fire, hatch, burn, room = ranges["fire"], ranges["hatch"], ranges["burn"], ranges["room"]
    out = set(range(fire[0], fire[0] + 16)) | set(range(burn[0], burn[0] + 34))
    out |= {hatch[0] + 6, room[0] + 6, frames["hatch"], frames["room"]}
    return sorted(out)


def main():
    """Run every case in this process and the cross-process comparison; returns the number of failures."""
    child = "--child" in sys.argv
    scene, film, frames, ranges = build()
    fr = wanted(frames, ranges)
    d = digests(scene, film, fr)
    if child:
        print("DIGESTS " + json.dumps({str(k): v["fp"] for k, v in d.items()}), flush=True)
        return 0
    from engine import chickenfarm as CF

    # the egg: launch at fire[0] + 6 (the proof's fire()), the hit 5 frames later
    f0 = ranges["fire"][0]
    launch = f0 + 6
    before = [f for f in range(f0 + 1, launch) if d[f]["o"] != d[f - 1]["o"]]
    moving = [f for f in range(launch + 1, launch + 7) if d[f]["o"] != d[f - 1]["o"]]
    ok("fire: nothing changes the objects before the launch; every frame from the launch to the burst does",
       not before and len(moving) == 6, "changes before %s, after %s" % (before, moving))
    # the back fill: one light more in the from_behind shot
    nh, nr = d[frames["hatch"]]["lights"], d[frames["room"]]["lights"]
    ok("from_behind: the hatch shot renders exactly one light more than the room shot (the back fill)", nh == nr + 1,
       "%d vs %d" % (nh, nr))
    # the burn: growth on burn[0] + 4, lava tick 2 frames later, gone 24 after that
    b0 = ranges["burn"][0]
    grow = b0 + 4
    lava = CF.next_tick(grow)
    same = d[grow]["o"] == d[grow + 1]["o"]
    burning = [f for f in range(lava, lava + 24) if d[f]["o"] != d[f - 1]["o"]]
    ok("burn: the growth changes the picture, then the grown hen is the same picture on the growth frame and the next "
       "(one tick upright, unburnt); the lava tick changes it and the burning, tipping body keeps changing it",
       d[grow]["o"] != d[grow - 1]["o"] and same and lava in burning and len(burning) >= 16,
       "upright same %s, changing on %d of the 24 burning frames" % (same, len(burning)))
    # order independence
    rev = digests(scene, film, fr, order=sorted(fr, reverse=True))
    diff = [f for f in fr if rev[f]["fp"] != d[f]["fp"]]
    ok("fingerprints do not depend on the order the frames are taken in", not diff, "differ: %s" % diff[:6])
    # another process
    cmd = [sys.executable, "-m", "tools.check_chickenfarm", "--child"]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
    line = next((ln for ln in res.stdout.splitlines() if ln.startswith("DIGESTS ")), None)
    other = json.loads(line[len("DIGESTS "):]) if line else {}
    diff = [f for f in fr if other.get(str(f)) != d[f]["fp"]]
    ok("the same film built in another process gives the same fingerprints", bool(other) and not diff,
       "differ: %s" % diff[:6] if other else "child failed: %s" % res.stderr[-300:])
    print("%s (%d failed)" % ("OK" if not FAILED else "FAILED", len(FAILED)), flush=True)
    return len(FAILED)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
