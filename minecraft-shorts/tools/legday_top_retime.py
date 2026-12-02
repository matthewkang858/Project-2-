"""Leg Day, sequence TOP: a frame-by-frame timing probe of tp13 / tp14 / tp18 / tp24 on one build (the re-voice).

For every frame (or every --step) of each top shot of the sky: the word that appears on it, how far the camera moved
since the frame before, and for every character in the shot the eyes in the frame (x / y %), the head's turn and
pitch against the body (degrees) with its change since the frame before (a hitch shows as a speed that drops to 0
and jumps), the body's yaw, the feet, and the right hand's distance to the lever's handle; then the wall's parts:
the lever, the dust by the lever and at the far end, the twelfth piston's model, the twelfth plank and the twelfth
anvils (shown or hidden).

    $BPY -m tools.legday_top_retime --sky gold [--shots tp13_sticky,tp18_lever] [--step 1]
    $BPY -m tools.legday_top_retime --sky dusk

The top director's own tool (nothing of the film is changed or written). Prefix with `nice -n 12 timeout 290`.
"""
import argparse
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

SHOTS = {"gold": ("tp13_sticky", "tp14_why", "tp18_lever"), "dusk": ("tp24_reloading",)}


def main(argv):
    ap = argparse.ArgumentParser(prog="tools.legday_top_retime")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("--shots", default=None)
    ap.add_argument("--step", type=int, default=1)
    args = ap.parse_args(argv)

    import bpy  # noqa: F401  (bpy_extras comes with it)
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    from films import legday_set as LS
    ses = render.Session("legday", sky=args.sky)
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    names = args.shots.split(",") if args.shots else SHOTS[args.sky]

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, Vector(p))
        return co.x * 100.0, (1.0 - co.y) * 100.0

    def hidden(ob):
        return bool(ob.hide_render)

    for name in names:
        s = C.shots[name]
        words = dict((f, w) for w, f in C.T[name].words)
        cast = [st.cast[n] for n in sorted(st.in_shot.get(name, ())) if hasattr(st.cast[n], "eye_point")
                and getattr(st.cast[n], "head", None) is not None]
        print("\n[top-retime] %s %d-%d  words %s" % (name, s.frame_start, s.frame_end,
                                                    " ".join("%s %d" % (w, f) for w, f in C.T[name].words)))
        prev_cam, prev_head = None, {}
        p12 = C.row.pistons[11]
        pl12 = C.row.blocks[11].objects()[0] if callable(getattr(C.row.blocks[11], "objects", None)) \
            else C.row.blocks[11].objects[0]
        for f in range(s.frame_start, s.frame_end + 1, max(1, args.step)):
            scene.frame_set(f)
            cam = s.camera
            cp = cam.matrix_world.translation.copy()
            moved = (cp - prev_cam).length if prev_cam is not None else float("nan")
            prev_cam = cp
            bits = []
            for c in cast:
                eye = Vector(c.eye_point(f))
                x, y = proj(cam, eye)
                hy = math.degrees(c.head.rotation_euler.z)
                hp = -math.degrees(c.head.rotation_euler.x)
                ph = prev_head.get(c.name)
                dh = math.hypot(hy - ph[0], hp - ph[1]) if ph else float("nan")
                prev_head[c.name] = (hy, hp)
                body = math.degrees(c.root.matrix_world.to_euler().z)
                feet = c.root.matrix_world.translation
                hand = ""
                if hasattr(c, "item_point") and getattr(c, "species", None) is None:
                    lv = Vector(C.lever.hand_point(f, 0.5))
                    hand = " hand>lever %.2f" % (Vector(c.item_point("right", f)) - lv).length
                fx, fy = proj(cam, feet)
                bits.append("%s eyes %5.1f,%5.1f head %6.1f/%5.1f d%4.1f body %6.1f feet (%.2f,%.2f) x%5.1f%s" % (
                    c.name.split("_")[0], x, y, hy, hp, dh, body, feet.x, feet.y, fx, hand))
            lev = C.wire.level_at((LS.DUST_X, LS.DUST_Y[-1], LS.TOP_Z + 1), f)
            lev_s = C.wire.level_at((LS.DUST_X, LS.DUST_Y[0], LS.TOP_Z + 1), f)
            a12 = C.anvils[11].objects()[0]
            d12 = C.anvils_dusk[11].objects()[0]
            parts = "lever %s dust %2d/%2d p12 %s plank12 %s a12 %s/%s" % (
                "on " if C.lever.state_at(f) else "off", lev, lev_s, p12.look_at_frame(f),
                "-" if hidden(pl12) else "Y", "-" if hidden(a12) else "Y", "-" if hidden(d12) else "Y")
            print("%4d %-10s cam %.4f | %s | %s" % (f, words.get(f, ""), moved, " | ".join(bits), parts))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
