"""Lava Chicken, sequence FARM (films/lavachicken_farm.py): the farm director's probe. One build of one sky per call,
with optional overrides of the sequence file's constants (scouting variants that leave the file alone).

    $BPY -m tools.lavachicken_farm_probe --sky dawn geo fa02_farmer:83 fa02_farmer:114
    $BPY -m tools.lavachicken_farm_probe --sky dawn --set "FA02_STOP=(-18.6, -14.05)" geo fa02_farmer:100
    $BPY -m tools.lavachicken_farm_probe --sky dawn render fa04_mom:197,250,252 --name v1 [--res 540x960]
                                         [--samples 16] [--zones] [--crop x0,y0,x1,y1]
    $BPY -m tools.lavachicken_farm_probe --sky dawn egg [--seeds 0-40]     # fa04: the egg's track, screen place,
                                         #   how square its flat side is to the lens, what hides it, per frame
    $BPY -m tools.lavachicken_farm_probe --sky dawn strip fa03_under 140-166/2 --name band   # a contact strip of
                                         #   frames at 135x240 (8 spp) -> out/test/lavachicken_fa_<name>_strip.png
    $BPY -m tools.lavachicken_farm_probe --sky dawn bands out/test/x.png   # mean grey of the frame's bands
    $BPY -m tools.lavachicken_farm_probe --sky dawn cam fa03_under 133-194/3   # camera place / speed per frame

--set NAME=EXPR (repeatable): EXPR is evaluated in the sequence module's namespace and replaces NAME before the
build (the module is imported first, then the film builds with it). Writes only under out/test/. Prefix renders with
`nice -n 15 timeout 290`.
"""
import argparse
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "out", "test")


def _session(sky, sets):
    """Build the film with `sky`, after applying the overrides to films.lavachicken_farm."""
    import importlib

    import bpy  # noqa: F401  (mathutils, which the film's modules import, comes with bpy)
    mod = importlib.import_module("films.lavachicken_farm")
    for spec in sets or ():
        name, expr = spec.split("=", 1)
        val = eval(expr, dict(vars(mod)))                    # noqa: S307 (a scouting tool: the director's own input)
        setattr(mod, name.strip(), val)
        print("[farm_probe] %s = %r" % (name.strip(), val))
    import render
    t = time.time()
    ses = render.Session("lavachicken", sky=sky)
    print("[farm_probe] built sky %s in %.1f s" % (sky, time.time() - t))
    return ses


def _frames(spec):
    """'140-166/2' or '150,152' -> [frames]."""
    out = []
    for part in spec.split(","):
        step = 1
        if "/" in part:
            part, step = part.split("/")
            step = int(step)
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1, step))
        else:
            out.append(int(part))
    return out


def _proj(scene, cam, p):
    from bpy_extras.object_utils import world_to_camera_view
    co = world_to_camera_view(scene, cam, p)
    return co.x * 100.0, (1.0 - co.y) * 100.0, co.z


def cmd_geo(ses, args):
    """Heads of the shot's cast: eyes, head box, face width, angle to the lens, blocked; plus --pts."""
    import bpy
    from mathutils import Vector

    from tools import lavachicken_geo as G
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = {s.name: s for s in ses.film.shots}
    for q in args.items:
        sname, f = q.split(":")[0], int(q.split(":")[1])
        s = shots[sname]
        scene.frame_set(f)
        cam = s.camera
        scene.camera = cam
        dg = bpy.context.evaluated_depsgraph_get()
        cp = cam.matrix_world.translation.copy()
        foc = cam.data.dof.focus_object.matrix_world.translation if cam.data.dof.focus_object else None
        print("\n[geo] %s frame %d  camera (%.2f, %.2f, %.2f)  lens %.0f mm  f/%.1f  focus %s" % (
            sname, f, cp.x, cp.y, cp.z, cam.data.lens, cam.data.dof.aperture_fstop,
            "%.2f" % (foc - cp).length if foc is not None else "-"))
        for n in sorted(st.in_shot.get(sname, ())):
            c = st.cast.get(n)
            if c is None or not hasattr(c, "eye_point"):
                continue
            eye = Vector(c.eye_point(f))
            x, y, _d = _proj(scene, cam, eye)
            box = [_proj(scene, cam, p) for p in G.head_box(c)]
            top = min(b[1] for b in box) if box else float("nan")
            bot = max(b[1] for b in box) if box else float("nan")
            xl = min(b[0] for b in box) if box else float("nan")
            xr = max(b[0] for b in box) if box else float("nan")
            hy = c.head.matrix_world.to_euler().z
            nose = Vector((math.sin(hy), -math.cos(hy), 0.0))
            to_cam = Vector((cp.x - eye.x, cp.y - eye.y, 0.0))
            off = math.degrees(math.acos(max(-1.0, min(1.0, nose.dot(to_cam.normalized()))))) if to_cam.length else 0
            print("  %-16s eyes x %5.1f y %5.1f  head x %5.1f..%5.1f (%4.1f %% wide) y %5.1f..%5.1f  off %5.1f  "
                  "dist %5.2f  focus off %s  blocked %s" % (
                      n, x, y, xl, xr, xr - xl, top, bot, off, (eye - cp).length,
                      "%.2f" % abs((eye - cp).length - (foc - cp).length) if foc is not None else "-",
                      G.first_hit(scene, dg, cp, eye, own=n)))
        for spec in (args.pts or "").split(";"):
            if spec.strip():
                p = Vector(tuple(float(v) for v in spec.split(",")))
                x, y, _ = _proj(scene, cam, p)
                print("  point %-22s x %5.1f y %5.1f  dist %5.2f  blocked %s" % (spec, x, y, (p - cp).length,
                                                                              G.first_hit(scene, dg, cp, p)))
    return 0


def cmd_cam(ses, args):
    """The camera of a shot frame by frame: place, aim, speed (blocks a frame), lens."""
    scene = ses.scene
    shots = {s.name: s for s in ses.film.shots}
    s = shots[args.items[0]]
    prev = None
    for f in _frames(args.items[1]):
        scene.frame_set(f)
        cam = s.camera
        p = cam.matrix_world.translation.copy()
        d = cam.matrix_world.to_3x3().col[2] * -1.0
        sp = (p - prev).length if prev is not None else 0.0
        print("  %4d  pos (%7.3f, %7.3f, %7.3f)  aim (%5.2f, %5.2f, %5.2f)  moved %.3f  lens %.1f" % (
            f, p.x, p.y, p.z, d.x, d.y, d.z, sp, cam.data.lens))
        prev = p
    return 0


def cmd_render(ses, args):
    """Stills of SHOT:F,F,... at the given res / samples (zones optional; a crop optional)."""
    from PIL import Image

    from engine import post
    res = tuple(int(v) for v in args.res.lower().split("x"))
    ses.configure(res, args.samples, 2, True)
    for q in args.items:
        sname, fs = q.split(":")
        for f in _frames(fs):
            path = os.path.join(OUT, "lavachicken_fa_%s_%s_%d.png" % (args.name, sname, f))
            t = time.time()
            ses.render_frame(f, path)
            print("[farm_probe] %s %d -> %s  %.1f s" % (sname, f, path, time.time() - t))
            if args.zones:
                with Image.open(path) as im:
                    post.draw_zones(im).save(path[:-4] + "_zones.png")
            if args.crop:
                x0, y0, x1, y1 = (float(v) for v in args.crop.split(","))
                with Image.open(path) as im:
                    w, h = im.size
                    c = im.crop((int(x0 * w / 100), int(y0 * h / 100), int(x1 * w / 100), int(y1 * h / 100)))
                    c = c.resize((c.size[0] * 3, c.size[1] * 3), Image.NEAREST)
                    c.save(path[:-4] + "_crop.png")
    return 0


def cmd_strip(ses, args):
    """A contact strip of frames of one shot at low resolution (motion at a glance)."""
    from PIL import Image, ImageDraw
    sname = args.items[0]
    frames = _frames(args.items[1])
    res = tuple(int(v) for v in args.res.lower().split("x")) if args.res != "540x960" else (135, 240)
    ses.configure(res, args.samples if args.samples != 16 else 8, 2, True)
    tiles = []
    for f in frames:
        path = os.path.join(OUT, "lavachicken_fa_tmp_strip.png")
        ses.render_frame(f, path)
        with Image.open(path) as im:
            tiles.append((f, im.convert("RGB").copy()))
        print("[farm_probe] strip %s %d" % (sname, f))
    cols = min(len(tiles), int(args.columns))
    rows = (len(tiles) + cols - 1) // cols
    w, h = res
    sheet = Image.new("RGB", (cols * (w + 4), rows * (h + 16)), (30, 30, 30))
    dr = ImageDraw.Draw(sheet)
    for i, (f, im) in enumerate(tiles):
        x, y = (i % cols) * (w + 4), (i // cols) * (h + 16)
        sheet.paste(im, (x, y + 14))
        dr.text((x + 2, y + 1), str(f), fill=(255, 255, 255))
    out = os.path.join(OUT, "lavachicken_fa_%s_strip.png" % args.name)
    sheet.save(out)
    os.remove(os.path.join(OUT, "lavachicken_fa_tmp_strip.png"))
    print("[farm_probe] -> %s" % out)
    return 0


def bands(path):
    """Mean grey of the whole frame / top fifth / left eighth / middle 40-60 % / bottom fifth (as the lead's)."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(path).convert("L"), dtype=np.float32)
    h, w = a.shape
    return dict(whole=a.mean(), top=a[: h // 5].mean(), left=a[:, : w // 8].mean(),
                mid=a[int(h * 0.4): int(h * 0.6)].mean(), bottom=a[h - h // 5:].mean())


def cmd_bands(_ses, args):
    for p in args.items:
        b = bands(p)
        print("  %-60s whole %5.1f  top %5.1f  left %5.1f  mid %5.1f  bottom %5.1f" % (
            os.path.basename(p), b["whole"], b["top"], b["left"], b["mid"], b["bottom"]))
    return 0


def cmd_egg(ses, args):
    """fa04: the laid egg's track (built by the sequence file), its screen place, its flat side to the lens."""
    import bpy
    from mathutils import Vector

    from tools import lavachicken_geo as G
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    s = {s.name: s for s in ses.film.shots}["fa04_mom"]
    egg = next((c for n, c in st.cast.items() if "_egg_" in n), None)
    if egg is None:
        print("[farm_probe] no egg in the cast")
        return 1
    cam = s.camera
    scene.camera = cam
    for f in range(egg.track[0][0].__int__() - 1, egg.gone + 2):
        scene.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        cp = cam.matrix_world.translation.copy()
        sp = egg.spinner.matrix_world
        centre = sp @ Vector((0.0, 0.0, 0.25))
        normal = (sp.to_3x3() @ Vector((0.0, -1.0, 0.0))).normalized()
        to_cam = (cp - centre).normalized()
        square = math.degrees(math.acos(min(1.0, abs(normal.dot(to_cam)))))
        x, y, _ = _proj(scene, cam, centre)
        vis = any(not ob.hide_render for ob in egg.copies)
        foc = cam.data.dof.focus_object.matrix_world.translation if cam.data.dof.focus_object else None
        print("  %4d  shown %-5s  centre (%.2f, %.2f, %.2f)  x %5.1f y %5.1f  %4.0f deg off square  dist %.2f  "
              "focus off %s  blocked %s" % (
                  f, vis, centre.x, centre.y, centre.z, x, y, square, (centre - cp).length,
                  "%.2f" % abs((centre - cp).length - (foc - cp).length) if foc is not None else "-",
                  G.first_hit(scene, dg, cp, centre, own=egg.name)))
    return 0


def cmd_eggseed(ses, args):
    """fa04: what Cooker.lay would draw for other seeds (the same track code, re-run here: the toss from
    _rng(seed, f, 4411) clamped in the bowl, the spin's phase from make_dropped_item(seed)): per seed, the frames on
    which the egg is clear of Mom, square to the lens (within 35 degrees) and where it is in the picture."""
    import bpy
    from mathutils import Vector

    from engine import chickenfarm as CF
    from engine import pix
    from tools import lavachicken_geo as G
    scene, st = ses.scene, ses.result["stage"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    s = {s.name: s for s in ses.film.shots}["fa04_mom"]
    egg = next((c for n, c in st.cast.items() if "_egg_" in n), None)
    mom = st.cast["mom_fa"]
    f = int(round(egg.track[0][0]))
    last = egg.gone - 1
    cam = s.camera
    scene.camera = cam
    hp = None
    ck = ses.result["context"].ck
    hp = ck.hoppers["tube_%d" % ck.tube]
    feet = mom.pos_at(f)
    cx, cy = hp.cell[0] + 0.5, hp.cell[1] + 0.5
    reach = CF.fixtures.HOPPER_BOWL_HALF - CF.ITEM_BOX / 2.0
    lift = egg.hover + 0.125                            # the sprite's middle above the entity (hover + half its 0.25)
    lo, hi = (int(v) for v in args.seeds.split("-"))
    rows = []
    for seed in range(lo, hi + 1):
        r = CF._rng(seed, f, 4411)
        vel = [(r.random() * 2.0 - 1.0) * CF.ITEM_TOSS[0], (r.random() * 2.0 - 1.0) * CF.ITEM_TOSS[0], CF.ITEM_TOSS[1]]
        p = [min(max(feet.x, cx - reach), cx + reach), min(max(feet.y, cy - reach), cy + reach), hp.bowl]
        phase = float(pix.rng(7 * (int(seed) + 1) + 3).uniform(0.0, 2.0 * math.pi))
        good, notes = 0, []
        for tick in range(1, 40):
            t = f + tick * CF.TICK
            vel[2] -= CF.ITEM_GRAVITY
            for i, c in ((0, cx), (1, cy)):
                q = p[i] + vel[i]
                if abs(q - c) > reach:
                    q = c + math.copysign(reach, q - c)
                    vel[i] = 0.0
                p[i] = q
            p[2] += vel[2]
            if p[2] <= hp.bowl:
                p[2], vel[2] = hp.bowl, 0.0
            vel = [vel[0] * CF.ITEM_DRAG, vel[1] * CF.ITEM_DRAG, vel[2] * CF.ITEM_DRAG]
            fr = int(math.ceil(t))
            if fr > last:
                break
            scene.frame_set(fr)
            dg = bpy.context.evaluated_depsgraph_get()
            cp = cam.matrix_world.translation.copy()
            bob = 0.1 * math.sin((fr - f) / CF.TICK / 10.0 + phase) + 0.1
            centre = Vector((p[0], p[1], p[2] + lift + bob))
            spin = (fr - f) / CF.TICK / 20.0 + phase
            normal = Vector((math.sin(spin), -math.cos(spin), 0.0))
            to_cam = Vector((cp.x - centre.x, cp.y - centre.y, 0.0)).normalized()     # horizontal: the sprite
            square = math.degrees(math.acos(min(1.0, abs(normal.dot(to_cam)))))       # stands upright
            x, y, _ = _proj(scene, cam, centre)
            hit = G.first_hit(scene, dg, cp, centre, own=egg.name)
            ok = hit is None and square < 30.0
            good += ok
            notes.append("%d:%s%.0f%s" % (fr, "" if hit is None else "#", square, "*" if ok else ""))
        rows.append((good, seed, tuple(p), notes, x, y))
    rows.sort(key=lambda t: -t[0])
    for good, seed, vel, notes, x, y in rows[:int(args.columns)]:
        print("  seed %3d  good %d  end (%.2f, %.2f, %.2f)  x %4.1f y %4.1f  %s" % (
            seed, good, vel[0], vel[1], vel[2], x, y, " ".join(notes)))
    return 0


def main(argv):
    ap = argparse.ArgumentParser(prog="tools.lavachicken_farm_probe")
    ap.add_argument("--sky", default="dawn")
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--res", default="540x960")
    ap.add_argument("--samples", type=int, default=16)
    ap.add_argument("--zones", action="store_true")
    ap.add_argument("--crop")
    ap.add_argument("--pts")
    ap.add_argument("--name", default="probe")
    ap.add_argument("--columns", type=int, default=7)
    ap.add_argument("--seeds", default="0-60")
    ap.add_argument("cmd", choices=("geo", "render", "egg", "eggseed", "strip", "bands", "cam"))
    ap.add_argument("items", nargs="*")
    args = ap.parse_args(argv)
    if args.cmd == "bands":
        return cmd_bands(None, args)
    ses = _session(args.sky, args.set)
    return {"geo": cmd_geo, "render": cmd_render, "egg": cmd_egg, "strip": cmd_strip, "cam": cmd_cam,
            "eggseed": cmd_eggseed}[args.cmd](
        ses, args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
