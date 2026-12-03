"""Leg Day, the climb sequence's own state check: the tools.legday_state checks that concern cl11 / cl12 / cl22 /
cl23, alone (the whole of legday_state needs more than the 300 s a command may take on the loaded machine), plus the
feet on the treads, and the keyed lens of cl11 / cl22 on every word (printed); since the lead's inserts (Dec 3) also
cl11_anvil / cl22_anvil (Kai alone: his walk, the repeat aligned at the shots' ends). One build (any sky: every shot
is built in every build).

    $BPY -m tools.legday_climb_check [--sky gold]
Checks: the repeats frame for frame, cameras and the climbers' head turns included, over the shorter shot of each
pair (since the re-voice: cl22 = cl11 over 49 frames, cl23 = cl12 over 37: every climber, not only Steve and Kai);
the legs (swing 50 degrees or more, a step every 7 frames or more); no climber inside a solid block (every frame);
every climber's feet ON a tread as the game DRAWS them (the root's world z = the trailing mean over STEP_LERP
frames of the game's half-step height under him, within 0.01: the game interpolates an observed player's step-up
over 2 ticks; the preview review, Dec 3; it was the half step itself, a one-frame pop) on every frame, at most 1/3
block below the real tread; no climber inside a solid block measured from his game position (the tread height);
nobody tops out; THE STRIDE ON THE WORDS of cl12 / cl23: each legger's leg swing on "leg" and "day" as a share of
his full swing (at least 0.85; printed for every word of the shot). Exit 1 on a failure.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

SHOTS = ("cl11_anvil", "cl11_climb", "cl12_legday", "cl22_anvil", "cl22_dusk", "cl23_legday")
# compared over every frame both have; "end": aligned at their last frames (the lead's inserts, Dec 3: cl22_anvil is
# cl11_anvil's take entered 3 frames later, both ending on the take's frame before their wide), "start": at their first
REPEATS = (("cl11_anvil", "cl22_anvil", "end"), ("cl11_climb", "cl22_dusk", "start"),
           ("cl12_legday", "cl23_legday", "start"))
STRIDE_WORDS = ("leg", "day")      # cl12 / cl23: both leggers at >= STRIDE_MIN of full swing on these words
STRIDE_MIN = 0.85


def main(argv):
    """See the module docstring."""
    import argparse
    ap = argparse.ArgumentParser(prog="tools.legday_climb_check")
    ap.add_argument("--sky", default="gold")
    args = ap.parse_args(argv)
    import render
    ses = render.Session("legday", sky=args.sky)
    from films import legday_climb as LCL
    from films import legday_set as LS
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    T = C.T
    W = C.v.world
    bad = []

    def check(ok, text):
        print("[climb_check] %s %s" % ("ok  " if ok else "FAIL", text))
        if not ok:
            bad.append(text)

    def climbers(shot):
        return sorted(n for n in st.in_shot.get(shot, ()) if n.split("_")[-1].startswith("cl"))

    # one pass over every frame of the four shots: positions, cameras, legs, blocks, treads
    rec = {}
    inside, off_tread, worst_tread, worst_sink, worst_rise = {}, {}, 0.0, 0.0, 0.0
    for shot in SHOTS:
        r = T[shot]
        names = climbers(shot)
        rec[shot] = []
        for f in range(r.frame_start, r.frame_end + 1):
            scene.frame_set(f)
            cam = scene.camera
            row = {"cam": cam.matrix_world.copy(), "lens": cam.data.lens}
            for n in names:
                c = st.cast[n]
                p = c.root.matrix_world.translation.copy()
                row[n.rsplit("_", 1)[0]] = (p, math.degrees(c.parts["leg_r"].rotation_euler[0]),
                                            c.head.matrix_world.to_3x3().copy())     # the look (LOOK_SIDE)
                on_stair = LS.STAIR_Y0 <= p.y <= LS.STAIR_Y0 + LS.STEPS
                # the body in the game is at its SERVER position: on the stair the tread's own height (the drawn
                # feet lag up to 1/3 block below it for 2 frames after a step-up: the game's interpolation)
                base = max(p.z, LS.stair_z(p.y)) if on_stair else p.z
                for h in (0.15, 0.9, 1.5):
                    if LS._solid_at(W, p.x, p.y, base + h):
                        inside.setdefault((shot, n), []).append(f)
                        break
                if on_stair:
                    # THE PREVIEW REVIEW (Dec 3): the feet are DRAWN at the game's interpolated step height, the
                    # trailing mean of the stepped tread height over STEP_LERP frames (recomputed here from the
                    # keyed walk, not from the film's helper); the depth below the real tread is printed
                    hs = []
                    for k in range(LCL.STEP_LERP):
                        q = c.pos_at(f - k)
                        hs.append(LS.stair_z(q.y) if LS.STAIR_Y0 <= q.y <= LS.STAIR_Y0 + LS.STEPS else q.z)
                    d = abs(p.z - sum(hs) / len(hs))
                    worst_tread = max(worst_tread, d)
                    worst_sink = max(worst_sink, LS.stair_z(p.y) - p.z)
                    worst_rise = max(worst_rise, p.z - LS.stair_z(p.y))
                    if d > 0.01:
                        off_tread.setdefault((shot, n), []).append((f, round(d, 3)))
            rec[shot].append(row)
        print("[climb_check] %s: %s, frames %d-%d" % (shot, ", ".join(names), r.frame_start, r.frame_end))
    for (shot, n), fs in sorted(inside.items()):
        check(False, "%s: %s inside a solid block on frames %s" % (shot, n, fs[:6]))
    check(not inside, "no climber inside a solid block (every frame of the four shots)")
    for (shot, n), fs in sorted(off_tread.items()):
        check(False, "%s: %s's feet off the treads: %s" % (shot, n, fs[:6]))
    check(not off_tread, "every climber's feet at the game's drawn step height on every frame (the trailing mean "
          "of the tread height over %d frames; largest gap %.4f)" % (LCL.STEP_LERP, worst_tread))
    check(worst_sink <= 1.0 / 3.0 + 0.01 and worst_rise <= 0.01, "the drawn feet at most 1/3 block below the real "
          "tread (the 2 frames after a step-up, the game's interpolation; deepest %.3f) and never above it (highest "
          "%.3f)" % (worst_sink, worst_rise))
    for shot in SHOTS:
        r = T[shot]
        for n in climbers(shot):
            role = n.rsplit("_", 1)[0]
            sw = [abs(row[role][1]) for row in rec[shot][6:]]
            p0, p1 = rec[shot][0][role][0], rec[shot][-1][role][0]
            per_step = (r.frame_end - r.frame_start) / max(abs(p1.y - p0.y), 1e-6)
            check(max(sw) >= 50.0 and per_step >= 7.0,
                  "%s: %s's legs swing up to %.0f degrees, a step every %.1f frames; feet y %.2f -> %.2f (step %.2f "
                  "-> %.2f of %d)" % (shot, n, max(sw), per_step, p0.y, p1.y, p0.y - LS.STAIR_Y0,
                                      p1.y - LS.STAIR_Y0, LS.STEPS))
            check(p1.y - LS.STAIR_Y0 < LS.STEPS - 0.25, "%s: %s does not top out" % (shot, n))
    for shot in ("cl12_legday", "cl23_legday"):
        r = T[shot]
        for n in climbers(shot):
            role = n.rsplit("_", 1)[0]
            full = max(abs(row[role][1]) for row in rec[shot][6:])
            parts = []
            for w, wf in r.words:
                share = abs(rec[shot][wf - r.frame_start][role][1]) / full
                parts.append("%s %d %.2f" % (w.strip(".,"), wf - r.frame_start, share))
                if w.strip(".,").lower() in STRIDE_WORDS:
                    check(share >= STRIDE_MIN, "%s: %s's stride on '%s' (+%d) %.2f of full swing (%.0f degrees)"
                          % (shot, n, w.strip(".,"), wf - r.frame_start, share,
                             rec[shot][wf - r.frame_start][role][1]))
            print("[climb_check] %s: %s's swing per word (+frame share): %s" % (shot, n, ", ".join(parts)))
    for shot in ("cl11_climb", "cl22_dusk"):            # the keyed lens (CLIMB_LENS), as rendered, on every word
        r = T[shot]
        print("[climb_check] %s: the lens per word (+frame mm): %s" % (shot, ", ".join(
            "%s %d %.1f" % (w.strip(".,"), wf - r.frame_start, rec[shot][wf - r.frame_start]["lens"])
            for w, wf in r.words)))
    for a, b, align in REPEATS:
        off = max(0, len(rec[a]) - len(rec[b])) if align == "end" else 0     # b's frame k = a's frame k + off
        n = min(len(rec[a]) - off, len(rec[b]))
        dev = 0.0
        roles = [k for k in rec[a][0] if k not in ("cam", "lens")]
        check(sorted(roles) == sorted(k for k in rec[b][0] if k not in ("cam", "lens")),
              "%s has the same climbers as %s (%s)" % (b, a, ", ".join(sorted(roles))))
        for k in range(n):
            ra, rb = rec[a][k + off], rec[b][k]
            for role in roles:
                dev = max(dev, (ra[role][0] - rb[role][0]).length, abs(ra[role][1] - rb[role][1]) / 100.0,
                          max(abs(ra[role][2][i][j] - rb[role][2][i][j]) for i in range(3) for j in range(3)))
            ca, cb = ra["cam"], rb["cam"]
            dev = max(dev, (ca.translation - cb.translation).length,
                      max(abs(ca[i][j] - cb[i][j]) for i in range(3) for j in range(3)), abs(ra["lens"] - rb["lens"]))
        check(dev < 1e-3, "%s repeats %s frame for frame over %d frames%s, every climber (his head's turn included) "
              "and the camera (largest difference %.5f)" % (b, a, n, (" (%d frames later in its take)" % off) if off
                                                           else "", dev))
    print("[climb_check] %d failure(s)" % len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
