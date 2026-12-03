"""Leg Day, the climb sequence's own measure of the HELD ANVILS as the viewer sees them (the reviewer's method,
Dec 3, made a tool): per frame, the frame is rendered twice, as it is and with every held anvil a flat magenta
emission (in memory only); the magenta pixels are each anvil's VISIBLE silhouette (its own hand, arm and legs in
front of it, the other climbers and the steps included, unlike the probe's projected bound box). Per climber:

    area   the visible silhouette in px2 at 540x960 (and its box w x h px), eroded by --erode px at 540 (default 1:
           the magenta emission's glow off its outline, as the reviewer measured it)
    tone   the anvil's mean luminance in the real render (0..1, Rec. 709)
    ring   the mean luminance of the pixels just around it (a 3-pixel ring at 540: what it stands out against)
    con    |tone - ring| (the contrast of its outline against what surrounds it)

and a 2x crop of the real render around the four anvils (out/test/<name>_<shot>_<frame>[_v<i>]_crop.png).

    $BPY -m tools.legday_climb_anvil --sky gold --shot cl11_climb --frames 487,499 [--res 270x480] [--samples 8]
            [--erode 1] [--set 'CLIMBERS=(...)'] [--cam "dict(pos=..., target=..., pos1=..., target1=..., frames=49,
            lens=((24, 38.0), (37, 26.0)))"] ... [--name legday_climbanv]
--set replaces module constants of films/legday_climb.py BEFORE the build; each --cam is a camera variant made the way
_repeat_cam makes cl11's (linear over `frames`, the keyed lens), v0, v1, ...; without --cam the shot's own camera.
"""
import argparse
import ast
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _magenta(bpy):
    m = bpy.data.materials.new("climb_anvil_measure")
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (1.0, 0.0, 1.0, 1.0)
    em.inputs[1].default_value = 4.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def _anvil_meshes(it):
    return [o for o in [it] + list(it.children_recursive) if o.type == "MESH"]


def measure(ses, s, cast, f, path, mag, res, erode=1):
    """Render frame f twice (as it is, the anvils magenta); return {climber: dict} and write the crop."""
    import bpy
    import numpy as np
    from bpy_extras.object_utils import world_to_camera_view
    from PIL import Image
    ses.render_frame(f, path)
    keep = []
    for p in cast:
        it = p.item("right", f)
        if it is None:
            continue
        for o in _anvil_meshes(it):
            for slot in o.material_slots:
                keep.append((slot, slot.link, slot.material))
                slot.link = "OBJECT"
                slot.material = mag
    mpath = path[:-4] + "_mask.png"
    try:
        ses.render_frame(f, mpath)
    finally:
        for slot, link, mat in reversed(keep):
            slot.link = "OBJECT"
            slot.material = mat if link == "OBJECT" else None
            slot.link = link
    a = np.asarray(Image.open(path).convert("RGB")).astype(float) / 255.0
    b = np.asarray(Image.open(mpath).convert("RGB")).astype(int)
    mask = (b[..., 0] > 180) & (b[..., 2] > 180) & ((np.minimum(b[..., 0], b[..., 2]) - b[..., 1]) > 80)
    for _ in range(int(round(erode * res[0] / 540.0))):        # the emission's glow off its outline
        e = mask.copy()
        e[1:, :] &= mask[:-1, :]
        e[:-1, :] &= mask[1:, :]
        e[:, 1:] &= mask[:, :-1]
        e[:, :-1] &= mask[:, 1:]
        mask = e
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    scene = bpy.context.scene
    scene.frame_set(f)
    cen = {}
    for p in cast:
        it = p.item("right", f)
        if it is None:
            continue
        co = world_to_camera_view(scene, scene.camera, it.matrix_world.translation)
        cen[p.name.split("_")[0]] = (co.x * res[0], (1.0 - co.y) * res[1])
    ys, xs = np.nonzero(mask)
    own = {k: np.zeros(mask.shape, bool) for k in cen}
    for x, y in zip(xs, ys):
        k = min(cen, key=lambda q: (cen[q][0] - x) ** 2 + (cen[q][1] - y) ** 2)
        own[k][y, x] = True
    ring_px = max(1, int(round(3 * res[0] / 540.0)))
    out = {}
    scale = (540.0 / res[0]) ** 2
    for k, m in own.items():
        n = int(m.sum())
        if not n:
            out[k] = dict(area=0, box=(0, 0), tone=0, ring=0, con=0)
            continue
        d = m.copy()
        for _ in range(ring_px):
            e = d.copy()
            e[1:, :] |= d[:-1, :]
            e[:-1, :] |= d[1:, :]
            e[:, 1:] |= d[:, :-1]
            e[:, :-1] |= d[:, 1:]
            d = e
        ring = d & ~mask
        yy, xx = np.nonzero(m)
        tone, rl = float(lum[m].mean()), float(lum[ring].mean()) if ring.any() else 0.0
        out[k] = dict(area=n * scale, box=((xx.max() - xx.min() + 1) * 540 // res[0],
                                           (yy.max() - yy.min() + 1) * 540 // res[0]),
                      tone=tone, ring=rl, con=abs(tone - rl))
    if xs.size:
        pad = int(30 * res[0] / 540.0)
        x0, x1 = max(0, xs.min() - pad), min(res[0], xs.max() + pad)
        y0, y1 = max(0, ys.min() - pad), min(res[1], ys.max() + pad)
        im = Image.open(path).convert("RGB").crop((x0, y0, x1, y1))
        im.resize((im.width * 2, im.height * 2), Image.NEAREST).save(path[:-4] + "_crop.png")
    return out


def main(argv):
    """See the module docstring."""
    ap = argparse.ArgumentParser(prog="tools.legday_climb_anvil")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("--shot", default="cl11_climb")
    ap.add_argument("--frames", required=True)
    ap.add_argument("--res", type=lambda t: tuple(int(v) for v in t.lower().split("x")), default=(270, 480))
    ap.add_argument("--samples", type=int, default=8)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--name", default="legday_climbanv")
    ap.add_argument("--erode", type=int, default=1)
    ap.add_argument("--cam", action="append", default=[])
    ap.add_argument("--set", action="append", default=[])
    args = ap.parse_args(argv)
    from films import legday_climb as M
    for spec in args.set:
        k, v = spec.split("=", 1)
        setattr(M, k.strip(), ast.literal_eval(v.strip()))
        print("[climb_anvil] set %s = %r" % (k.strip(), getattr(M, k.strip())))
    import bpy

    import render
    t0 = time.time()
    ses = render.Session("legday", sky=args.sky)
    ses.configure(args.res, args.samples, args.threads, True)
    st, C = ses.result["stage"], ses.result["context"]
    s = {x.name: x for x in ses.film.shots}[args.shot]
    print("[climb_anvil] built in %.0f s" % (time.time() - t0))
    cast = [st.cast[n] for n in sorted(st.in_shot.get(args.shot, ())) if hasattr(st.cast.get(n), "leg_r")]
    focus = [p for p in cast if p.name.startswith(M.CLIMB_FOCUS + "_")]
    mag = _magenta(bpy)
    frames = [int(v) for v in args.frames.split(",")]
    os.makedirs(os.path.join(ROOT, "out", "test"), exist_ok=True)
    variants = args.cam or [None]
    for vi, spec in enumerate(variants):
        tag = ""
        if spec is not None:
            c = eval(spec, {"dict": dict})
            frames_plan = c.pop("frames", s.frame_end - s.frame_start + 1)
            lens = c.pop("lens")
            cam = dict(c, lens=lens[0][1] if isinstance(lens, (tuple, list)) else lens, fstop=c.pop("fstop", 4.0))
            M._repeat_cam(C, s, cam, frames_plan, 0, focus=focus[0].head if focus else None,
                          lens=lens if isinstance(lens, (tuple, list)) else None)
            tag = "_v%d" % vi
        for f in frames:
            path = os.path.join(ROOT, "out", "test", "%s_%s_%d%s.png" % (args.name, args.shot, f, tag))
            t = time.time()
            r = measure(ses, s, cast, f, path, mag, args.res, args.erode)
            print("[climb_anvil] %s %d%s (%.0f s) %s" % (args.shot, f, tag, time.time() - t, spec or "own camera"))
            for k in sorted(r):
                v = r[k]
                print("   %-6s area %5.0f px2 box %3dx%-3d tone %.2f ring %.2f con %.2f" % (
                    k, v["area"], v["box"][0], v["box"][1], v["tone"], v["ring"], v["con"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
