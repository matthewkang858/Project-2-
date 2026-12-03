"""Leg Day, the climb sequence's own camera planner for cl11 / cl22: dump the climbers' and the shelf's geometry of
cl11 ONCE (one build), then try camera plans on it WITHOUT Blender (pinhole projection of the dumped points, the same
camera model as engine.shots: Track To with world Z up, sensor 36 mm on the frame's long side, 540x960).

    $BPY -m tools.legday_climb_lens --dump [--sky gold] [--set 'CLIMBERS=(...)']
            writes out/test/legday_climb_lens_dump.json (every frame of cl11: heads, legs, anvils in hand, eyes, the
            shelf's anvils, and the shot's own camera per frame to check the model against)
    python3 tools/legday_climb_lens.py --plan "dict(pos=..., target=..., pos1=..., target1=..., frames=76, trim=17,
            lens=((0, 36.0), (42, 36.0), (54, 23.0)))" [--every 1] [--frames 474,487]
            a camera plan as _repeat_cam makes it: pos / target linear over the TAKE (`frames` long, the shot entering
            it `trim` frames in); lens keyed in take frames, smoothstep between keys (CLIMB_LENS); optional
            swoop=((a, b, (dx, dy, dz), (tx, ty, tz)), ...): an eased move added on top of the linear drift
            between take frames a and b (CLIMB_SWOOP)
    python3 tools/legday_climb_lens.py --own        the model against the dumped camera (validation)
Per frame: each climber's head box, face px, legs box, anvil px (w x h at 540x960) and box, the anvil's "side"
angle (the horizontal angle between the line of sight to it and the stair's axis: 0 from behind, 90 square), the union of the heads
(st.hero "climbers") and its share inside the safe area x 8-82 %, y 14-60 %, the lowest foot (y %), and the shelf's
anvils' x centres. Nothing but the dump is written.
"""
import argparse
import ast
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
DUMP = os.path.join(ROOT, "out", "test", "legday_climb_lens_dump.json")
W, H, SENSOR = 540, 960, 36.0


def _corners(ob):
    from mathutils import Vector
    out = []
    for o in [ob] + list(ob.children_recursive):
        if o.type != "MESH" or o.hide_render:
            continue
        for c in o.bound_box:
            v = o.matrix_world @ Vector(c)
            out.append([round(v.x, 4), round(v.y, 4), round(v.z, 4)])
    return out


def dump(args):
    from films import legday_climb as M
    for spec in args.set:
        k, v = spec.split("=", 1)
        setattr(M, k.strip(), ast.literal_eval(v.strip()))
        print("[lens] set %s = %r" % (k.strip(), getattr(M, k.strip())))
    import render
    from films import legday_common as LC
    ses = render.Session("legday", sky=args.sky)
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    s = {x.name: x for x in ses.film.shots}[args.shot]
    row = C.T[args.shot]
    cast = [st.cast[n] for n in sorted(st.in_shot.get(args.shot, ())) if hasattr(st.cast.get(n), "leg_r")]
    which, idx = LC.SHELF[row.shelf]
    shelf = [getattr(C, which)[i] for i in idx]
    out = {"shot": args.shot, "frame_start": s.frame_start, "frame_end": s.frame_end,
           "words": [[w, wf] for w, wf in row.words], "frames": {}}
    for f in range(s.frame_start, s.frame_end + 1):
        scene.frame_set(f)
        cam = s.camera
        fr = {"cam": [list(cam.matrix_world.translation), list(s._aim.matrix_world.translation), cam.data.lens],
              "cast": {}, "shelf": []}
        for p in cast:
            it = p.item("right", f)
            fr["cast"][p.name] = {"head": _corners(p.head), "legs": _corners(p.leg_r) + _corners(p.leg_l),
                                  "anvil": _corners(it) if it is not None else [],
                                  "eye": list(p.eye_point(f))}
        for a in shelf:
            obs = list(a.objects()) if callable(getattr(a, "objects", None)) else [getattr(a, "object", a)]
            fr["shelf"].append(sum((_corners(o) for o in obs), []))
        out["frames"][str(f)] = fr
    with open(DUMP, "w") as fh:
        json.dump(out, fh)
    print("[lens] wrote %s (%d frames)" % (DUMP, len(out["frames"])))
    return 0


# --------------------------------------------------------------------------------------------------- the model
def _sub(a, b):
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _norm(a):
    n = math.sqrt(_dot(a, a)) or 1e-9
    return [a[0] / n, a[1] / n, a[2] / n]


class Cam:
    def __init__(self, pos, target, lens):
        self.p, self.lens = pos, lens
        self.f = _norm(_sub(target, pos))
        self.r = _norm(_cross(self.f, [0.0, 0.0, 1.0]))
        self.u = _cross(self.r, self.f)

    def proj(self, x):
        d = _sub(x, self.p)
        zc = _dot(d, self.f)
        if zc <= 1e-6:
            return None
        sw = SENSOR * W / float(H)              # AUTO fit: 36 mm on the long (vertical) side
        return (50.0 + 100.0 * _dot(d, self.r) / zc * self.lens / sw,
                50.0 - 100.0 * _dot(d, self.u) / zc * self.lens / SENSOR)

    def box(self, pts):
        q = [self.proj(x) for x in pts]
        q = [v for v in q if v is not None]
        if not q:
            return None
        return (min(v[0] for v in q), max(v[0] for v in q), min(v[1] for v in q), max(v[1] for v in q))

    def face(self, eye):
        d = _sub(eye, self.p)
        side = _norm(_cross(d, [0.0, 0.0, 1.0]))
        a = self.proj([eye[i] - 0.25 * side[i] for i in range(3)])
        b = self.proj([eye[i] + 0.25 * side[i] for i in range(3)])
        return abs(a[0] - b[0]) / 100.0 * W if a and b else 0.0


def _inside(b):
    if b is None:
        return 0.0
    w = max(0.0, min(b[1], 82) - max(b[0], 8)) * max(0.0, min(b[3], 60) - max(b[2], 14))
    return w / max(1e-6, (b[1] - b[0]) * (b[3] - b[2]))


def _smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3.0 - 2.0 * u)


def lens_at(keys, t):
    """keys ((take frame, mm), ...): held before the first and after the last, smoothstep between."""
    keys = sorted(keys)
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return a + (b - a) * _smooth((t - t0) / float(t1 - t0))
    return keys[-1][1]


def swoop_at(swoop, t):
    """The eased part of a move on take frame t: the sum of dpos / dtarget * smoothstep over each (a, b, dpos,
    dtarget) of `swoop` (zero before a, whole after b): added to the linear drift, so the move keeps its speed at
    the ends of a swoop (films/legday_climb.py CLIMB_SWOOP)."""
    dp, dt = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
    for a, b, dpos, dtgt in swoop or ():
        e = _smooth((t - a) / float(b - a))
        dp = [dp[i] + dpos[i] * e for i in range(3)]
        dt = [dt[i] + dtgt[i] * e for i in range(3)]
    return dp, dt


def plan_cam(spec, k):
    """The camera on shot frame k (0 = the shot's first frame): the take's frame trim + k."""
    t = spec.get("trim", 0) + k
    u = t / float(spec["frames"])
    dp, dt = swoop_at(spec.get("swoop"), t)
    pos = [a + (b - a) * u + e for a, b, e in zip(spec["pos"], spec.get("pos1", spec["pos"]), dp)]
    tgt = [a + (b - a) * u + e for a, b, e in zip(spec["target"], spec.get("target1", spec["target"]), dt)]
    lk = spec.get("lens", 24.0)
    lens = lens_at(lk, t) if isinstance(lk, (tuple, list)) else float(lk)
    return Cam(pos, tgt, lens)


def _solid(x, y, z):
    """The anvil wall's blocks (films/legday_set.py): the wall (x -4 .. -1, y 27 .. 61, z 0 .. 18), the stair column
    (x -1 .. 0: a bottom stair facing north on step k = y - 27, full below it), the ground (z < 0)."""
    if z < 0.0:
        return True
    if -4.0 <= x < -1.0 and 27.0 <= y < 61.0 and z < 18.0:
        return True
    if -1.0 <= x < 0.0 and 27.0 <= y < 45.0:
        k = math.floor(y - 27.0)
        top = k + (0.5 if (y - 27.0 - k) < 0.5 else 1.0)
        return z < top
    return False


def background(p, a, step=0.01, far=40.0):
    """What lies behind point a seen from p: the face of the first block the line p -> a meets beyond a. 'lit' = an
    east face (the wall's road face or the stair's open side: the sun's side in "gold"), 'tread' = a top face,
    'riser' = a south face (in shade), 'sky' = nothing within `far`, 'other'."""
    d = _norm(_sub(a, p))
    x, y, z = a
    for _ in range(int(far / step)):
        nx, ny, nz = x + d[0] * step, y + d[1] * step, z + d[2] * step
        if _solid(nx, ny, nz):
            if not _solid(x, ny, nz) and d[0] < 0:
                return "lit"
            if not _solid(nx, ny, z) and d[2] < 0:
                return "tread"
            if not _solid(nx, y, nz) and d[1] > 0:
                return "riser"
            return "other"
        x, y, z = nx, ny, nz
    return "sky"


def anvil_background(cam, pts):
    """Shares of what lies behind a held anvil (its centre and its bound-box corners pulled half way in)."""
    c = [sum(q[i] for q in pts) / len(pts) for i in range(3)]
    samples = [c] + [[c[i] + 0.5 * (q[i] - c[i]) for i in range(3)] for q in pts[:8]]
    out = {}
    for s in samples:
        k = background(cam.p, s)
        out[k] = out.get(k, 0) + 1
    return {k: v / float(len(samples)) for k, v in out.items()}


def _fmt(b):
    return "--" if b is None else "x %5.1f..%5.1f y %5.1f..%5.1f" % b


def report(d, camfn, frames, brief=False):
    worst, lowfoot, minface, minanv = 1.0, 0.0, 999, 999
    words = {wf: w for w, wf in d["words"]}
    fs = d["frame_start"]
    for f in frames:
        fr = d["frames"][str(f)]
        cam = camfn(f - fs, fr)
        heads = []
        lines = []
        for name in sorted(fr["cast"]):
            c = fr["cast"][name]
            hb, lb, ab = cam.box(c["head"]), cam.box(c["legs"]), cam.box(c["anvil"])
            heads.append(hb)
            face = cam.face(c["eye"])
            apx = ((ab[1] - ab[0]) / 100.0 * W, (ab[3] - ab[2]) / 100.0 * H) if ab else (0, 0)
            lowfoot = max(lowfoot, lb[3] if lb else 0)
            minface = min(minface, face)
            minanv = min(minanv, max(apx))
            side = 0.0
            bg = ""
            if c["anvil"]:
                ac = [sum(q[i] for q in c["anvil"]) / len(c["anvil"]) for i in range(3)]
                v = _sub(ac, cam.p)
                side = math.degrees(math.atan2(abs(v[0]), v[1]))     # 0 = from behind, 90 = square from the side
                sh = anvil_background(cam, c["anvil"])
                bg = " behind: " + " ".join("%s %.0f%%" % (k, 100 * v) for k, v in sorted(sh.items()))
            lines.append("   %-9s head %s face %3.0f | legs %s | anvil %2.0fx%2.0f px %s side %3.0f%s" % (
                name, _fmt(hb), face, _fmt(lb), apx[0], apx[1], _fmt(ab), side, bg))
        u = (min(b[0] for b in heads), max(b[1] for b in heads), min(b[2] for b in heads), max(b[3] for b in heads))
        allb = [cam.box(fr["cast"][n][k]) for n in fr["cast"] for k in ("head", "legs", "anvil")]
        allb = [b for b in allb if b]
        ua = (min(b[0] for b in allb), max(b[1] for b in allb), min(b[2] for b in allb), max(b[3] for b in allb))
        worst = min(worst, _inside(ua))
        sh = [cam.box(pts) for pts in fr["shelf"]]
        shx = ["%2.0f" % ((b[0] + b[1]) / 2) for b in sh if b]
        shy = [b for b in sh if b]
        print(" f %d (+%d) %-7s lens %4.1f heads %s in %3.0f%% | all %s in %3.0f%% | shelf x %s y %s" % (
            f, f - fs, words.get(f, ""), cam.lens, _fmt(u), 100 * _inside(u), _fmt(ua), 100 * _inside(ua),
            ",".join(shx), "%.0f..%.0f" % (min(b[2] for b in shy), max(b[3] for b in shy)) if shy else "--"))
        if not brief:
            for ln in lines:
                print(ln)
    print(" [lens] worst share of heads+legs+anvils inside: %3.0f %%, lowest foot y %.1f %%, smallest face %.0f px, "
          "smallest anvil (long side) %.0f px" % (100 * worst, lowfoot, minface, minanv))


def main(argv):
    ap = argparse.ArgumentParser(prog="tools.legday_climb_lens")
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("--shot", default="cl11_climb")
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--plan", action="append", default=[])
    ap.add_argument("--own", action="store_true")
    ap.add_argument("--every", type=int, default=6)
    ap.add_argument("--frames")
    ap.add_argument("--brief", action="store_true")
    args = ap.parse_args(argv)
    if args.dump:
        return dump(args)
    with open(DUMP) as fh:
        d = json.load(fh)
    fs, fe = d["frame_start"], d["frame_end"]
    if args.frames:
        frames = [int(v) for v in args.frames.split(",")]
    else:
        frames = list(range(fs, fe + 1, args.every))
        if frames[-1] != fe:
            frames.append(fe)
    if args.own:
        print("[lens] the dumped camera")
        report(d, lambda k, fr: Cam(fr["cam"][0], fr["cam"][1], fr["cam"][2]), frames, args.brief)
    for p in args.plan:
        spec = eval(p, {"dict": dict})
        print("[lens] plan %r" % (spec,))
        report(d, lambda k, fr, spec=spec: plan_cam(spec, k), frames, args.brief)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
