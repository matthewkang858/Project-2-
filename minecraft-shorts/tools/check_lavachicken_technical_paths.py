"""Independent checker: are the stubs' walking / climbing routes clear of blocks (prints only)."""
import sys, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def main():
    import bpy
    from engine import quick
    from films import lavachicken_set as LS
    scene = quick.reset()
    v, ck = LS.build_set(scene)
    w, cuts = v.world, LS.cut_cells(v)
    A = v.anchors
    stop = A["lc_strip_stop"]
    routes = {
        "fa02 strip (stub)": [(stop[0] + 5.5, stop[1] + 0.1, stop[2]), stop],
        "lc_strip whole": [tuple(p) for p in v.paths["lc_strip"]],
        "sl08 ladder->window_2": [tuple(p) for p in v.paths["lc_ladder_to_window"]] + [A["cooker_window_2"]],
        "rm16 climb": [(-17.5, -22.5, -4.0), (-17.5, -22.5, -1.0)],
    }
    for name, pts in routes.items():
        pts = [(p[0], p[1], p[2] if len(p) > 2 else 0.0) for p in pts]
        bad, n = [], 0
        for a, b in zip(pts, pts[1:]):
            L = math.dist(a, b)
            for i in range(int(L / 0.1) + 1):
                t = i * 0.1 / max(L, 1e-9)
                x, y, z = (a[k] + (b[k] - a[k]) * min(t, 1.0) for k in range(3))
                n += 1
                for dx, dy in ((0.3, 0.3), (-0.3, 0.3), (0.3, -0.3), (-0.3, -0.3), (0, 0)):
                    for dz in (0.1, 0.9, 1.7):
                        if LS._solid(w, cuts, x + dx, y + dy, z + dz):
                            c = (math.floor(x + dx), math.floor(y + dy), math.floor(z + dz))
                            bad.append((round(x, 2), round(y, 2), round(z + dz, 2), LS.block_at(v, c)))
                if name != "rm16 climb" and not LS._solid(w, cuts, x, y, z - 0.05):
                    bad.append(("no ground", round(x, 2), round(y, 2), LS.block_at(v, (math.floor(x), math.floor(y), math.floor(z - 0.05)))))
        uniq = []
        for b_ in bad:
            if b_ not in uniq:
                uniq.append(b_)
        print("%-24s %3d samples  %s" % (name, n, ("BLOCKED: %s" % uniq[:8]) if uniq else "clear"))
    for c in ((-18, -23, -4), (-18, -23, -3), (-18, -23, -2), (-18, -23, -1), (-18, -23, 0), (-18, -23, 1),
              (-17, -23, -3), (-18, -20, -5), (-18, -19, -3), (-18, -19, -4)):
        print("  block at %s: %s %s" % (c, LS.block_at(v, c), w.get(*c)[1] if w.get(*c) else ""))


main()
