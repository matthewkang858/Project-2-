"""Leg Day: the world state of the anvil wall, frame by frame, measured on a build (numbers, nothing rendered).

    $BPY -m tools.legday_state [--sky gold]          # every check of THE WORLD STATE (films/legday_common.py); exit
                                                     # 1 when one fails. One build (about 7 s).
    $BPY -m tools.legday_state --only 1,8,11 [--step 6]   # only these checks (numbered 1-13 in the code: 10, the
                                                     # bodies inside blocks, and 11, the repeats, take the time on a
                                                     # loaded machine); --step: check 10's sampling (default 3)
What it checks: the crush of rd19 (all five struck and killed, the captain's feet on the landing frame inside the
march window), the drops within the game's 1.35-block toss of the captain's feet and Steve's rd21 place out of
pick-up reach, the planks out / in / out again (armed, after rd19's retraction, after the lead's re-arm inside the
dip), the twelfth piston invisible before tp13, its plank hidden to tp13's end and on its arm from tp14's first
frame (pulled back by rd19 like the others), the twelfth anvils (day and dusk) appearing ON their frames and staying, the
dust power (15 by the lever) and the lever's state across the film, the shelf per shot (which anvils each shot
shows); THE CHIPPED ANVILS (the landed day set = CHIPPED = the dusk set's chipped_anvils; every anvil in hand
whole in the morning, chipped at dusk); THE PATROL CLOCK (every patrol twin at
rd19's twin's place on the same frames; the captain's feet at the key frames printed); Steve in rd21 two blocks or
more from the drops' REAL positions over the whole shot; no character inside a solid block in its shots (every 3
frames; the landed anvils' cells count as empty before the landing); the story's hard numbers: the arms two-shot
frontal (sq08: both bodies within 20 degrees of the lens from "arms" to "four"), the leg-day legs (swing 50 degrees
or more, a stair step every 7 frames or more), cl22 = cl11 and cl23 = cl12 frame for frame (and the lead's inserts
cl22_anvil = cl11_anvil, 3 frames later in their take: aligned at their ends); the square's stones
(stone 1 on the game's clock, stone 2 begun and never broken); tp18 shows no part of the row (13: the preview review,
Dec 3: after the lever the game would drop the anvils at once; the film drops them in rd19). Prefix with
`nice -n 15 timeout 290`.
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    """Build one sky and check the wall's state (see the module docstring)."""
    import argparse
    ap = argparse.ArgumentParser(prog="tools.legday_state")
    ap.add_argument("--sky", default="gold")
    ap.add_argument("--only", default="", help="comma-separated check numbers (1-13) to run; default: all")
    ap.add_argument("--step", type=int, default=3, help="check 10 samples every STEP frames (default 3)")
    args = ap.parse_args(argv)
    only = {int(x) for x in args.only.split(",") if x.strip()}

    def run(n):
        """Check number n is wanted (--only; all by default)."""
        return not only or n in only
    import render                                     # (imports bpy first: the film modules need mathutils)
    ses = render.Session("legday", sky=args.sky)
    from films import legday_common as LC
    from films import legday_set as LS
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    T = C.T
    bad = []

    def check(ok, text):
        print("[legday_state] %s %s" % ("ok  " if ok else "FAIL", text))
        if not ok:
            bad.append(text)

    def hidden(ob, f):
        scene.frame_set(f)
        return bool(ob.hide_render)

    def pos(ob, f):
        scene.frame_set(f)
        return tuple(ob.matrix_world.translation)

    from films import legday as LD
    r22 = T[LD.REARM].frame_start                     # (checks 2 and 6) the first shot after the dip: the re-arm
    #                                                   (cl22_anvil since the lead's insert; set here so that --only 6
    #                                                   runs alone: the square director's report)
    crush = C.memo.get("rd_crush")                    # (checks 1 and 10)
    clock = C.patrol_clock()                          # (checks 8 and 10)
    if run(1):
        # 1. rd19: the crush and the drops
        check(crush is not None, "rd19_drop keyed the crush (C.memo['rd_crush'])")
        if crush:
            land = crush["land"]
            check(len(crush["struck"]) == 5, "rd19: %d of 5 pillagers crushed %s" % (len(crush["struck"]), crush["struck"]))
            cap = st.cast[sorted(crush["struck"])[0]] if crush["struck"] else None
            if cap is not None:
                feet = cap.pos_at(land)
                lo, hi = LC.LAND_WINDOW
                check(lo <= feet.y <= hi, "rd19: the captain's feet on the landing frame %d at y %.2f (window %.2f .. %.2f)"
                      % (land, feet.y, lo, hi))
                check(T["rd19_drop"].frame_start < land < T["rd19_drop"].frame_end - 24,
                      "rd19: the anvils land on %d, inside the shot with the death (24 frames) before its end %d"
                      % (land, T["rd19_drop"].frame_end))
                for where in ("banner_spot", "bottle_spot"):
                    d = math.dist(C.P(where)[:2], (feet.x, feet.y))
                    check(d <= 1.35, "the %s is %.2f blocks from the captain's feet (the game's toss: 1.35 at most)"
                          % (where, d))
                d = math.dist(C.P("steve_among_anvils")[:2], C.P("banner_spot")[:2])
                check(d >= 2.0, "rd21: Steve stands %.2f blocks from the banner (out of pick-up reach: 2 or more)" % d)
    if run(2):
        # 2. the planks: out (armed), in after rd19's retraction, out again after the re-arm inside the dip
        plank = C.row.blocks[0]
        ob = plank.objects[0] if isinstance(plank.objects, list) else plank.objects()[0]
        f_rel = C.release_frame()                     # (legday_common RELEASE: "pulled" since the re-voice)
        for f, x_want, why in ((T["sq01_squats"].frame_start, 0.0, "armed at the start"),
                               (f_rel - 1, 0.0, "out just before rd19's retraction"),
                               (f_rel + 4, -1.0, "in after the retraction"),
                               (r22 - 1, -1.0, "still in on rd21's last frame"),
                               (r22 + 2, 0.0, "out again after the re-arm (inside the dip)")):
            x = pos(ob, f)[0]
            check(abs(x - x_want) < 0.02, "plank 1 at x %.2f on frame %d: %s" % (x, f, why))
    if run(3):
        # 3. the twelfth piston and its plank (tp13)
        t13 = T["tp13_sticky"]
        p12 = C.row.pistons[11]
        obs = p12.objects if isinstance(p12.objects, list) else p12.objects()
        seen_before = any(not hidden(o, t13.frame_start - 5) for o in obs if o.type == "MESH")
        seen_after = any(not hidden(o, t13.frame_end) for o in obs if o.type == "MESH")
        check(not seen_before and seen_after, "the twelfth piston: invisible before tp13 (%s), there at its end (%s)"
              % (not seen_before, seen_after))
        pl12 = C.row.blocks[11]
        pobs = pl12.objects if isinstance(pl12.objects, list) else pl12.objects()
        t14 = T["tp14_why"]                           # (THE PREVIEW REVIEW, Dec 3: back to the lead's re-stage: the
        #                                               green face of the twelfth piston bare at the arm's end from
        #                                               "put" to the cut; its plank goes on between tp13 and tp14, the
        #                                               story's fallback "cut the plank placing")
        check(hidden(pobs[0], t13.frame_start) and hidden(pobs[0], t13.frame_end)
              and not hidden(pobs[0], t14.frame_start),
              "the twelfth plank: hidden to tp13's last frame (%d), there from tp14's first (%d)"
              % (t13.frame_end, t14.frame_start))
        x = pos(pobs[0], t14.frame_start)[0]
        check(abs(x - 0.0) < 0.02, "the twelfth plank at x %.2f on tp14's first frame %d: on its arm (x 0)"
              % (x, t14.frame_start))
        f_rel = C.release_frame()
        x1 = pos(pobs[0], f_rel + 4)[0]
        check(abs(x1 + 1.0) < 0.02, "the twelfth plank at x %.2f on %d: pulled back by rd19's retraction (x -1)"
              % (x1, f_rel + 4))
    if run(4):
        # 4. the twelfth anvils appear ON their frames and stay
        for shot, anvil, nxt in (("tp14_why", C.anvils[11], "rd15_pillagers"),
                                 ("tp24_reloading", C.anvils_dusk[11], None)):
            r = T[shot]
            o = anvil.objects()[0]
            flips = [f for f in range(r.frame_start, r.frame_end) if hidden(o, f) and not hidden(o, f + 1)]
            stays = hidden(o, r.frame_start) and not hidden(o, r.frame_end)
            if nxt:
                stays = stays and not hidden(o, T[nxt].frame_start + 1)
            check(len(flips) == 1 and stays, "%s: %s appears on frame %s and stays" % (shot, anvil.name, flips))
    if run(5):
        # 5. the shelf per shot: the anvils each shot shows (the day set on the road after rd19)
        for r in sorted(T.values(), key=lambda r: r.frame_start):
            which, idx = LC.SHELF[r.shelf]
            f = r.frame_start + 1
            # (an anvil that chipped on landing is drawn by its chipped_anvil / damaged_anvil variant: any object counts)
            seen = lambda a: any(not hidden(o, f) for o in a.objects())
            shown = [i for i, a in enumerate(getattr(C, which)) if seen(a)]
            other = "anvils_dusk" if which == "anvils" else "anvils"
            leak = [i for i, a in enumerate(getattr(C, other)) if seen(a)]
            want = list(idx)
            check(shown == want and not leak, "%-15s shelf %-11s shows %s %s%s" % (
                r.name, r.shelf, which, _ranges(shown), ("; LEAK of %s %s" % (other, leak)) if leak else ""))
    if run(6):
        # 6. the dust and the lever
        lever_flip = T["tp18_lever"].at("flipped")
        for f, want, why in ((T["tp14_why"].frame_start, 15, "lit by the lever in tp14"),
                             (lever_flip + 3, 0, "dark after the flip in tp18"),
                             (T["rd21_still"].frame_end, 0, "dark through rd21"),
                             (r22 + 2, 15, "lit again after the re-arm")):
            lev = C.wire.level_at((LS.DUST_X, LS.DUST_Y[-1], LS.TOP_Z + 1), f)
            check(lev == want, "dust by the lever at power %d on frame %d: %s" % (lev, f, why))
        for f, want in ((lever_flip - 2, True), (lever_flip + 3, False), (r22 + 2, True)):
            check(C.lever.state_at(f) == want, "lever %s on frame %d" % ("on" if want else "off", f))
    if run(7):
        # 7. THE CHIPPED ANVILS: the day set lands chipped as CHIPPED; the dusk set and every anvil carried at dusk too
        falls = C.memo.get("rd_falls") or []
        got = tuple(i for i, d in enumerate(falls) if d.get("chipped"))
        check(got == tuple(LC.CHIPPED), "rd19: the anvils that chip on landing %s = CHIPPED %s" % (got, tuple(LC.CHIPPED)))
        dusk_ids = tuple(i for i, a in enumerate(C.anvils_dusk) if a.block_id == "chipped_anvil")
        check(dusk_ids == tuple(LC.CHIPPED), "the dusk set's chipped_anvils %s = CHIPPED" % (dusk_ids,))
        held = []
        for r in T.values():
            for name in sorted(st.in_shot.get(r.name, ())):
                c = st.cast[name]
                if hasattr(c, "holding_at"):
                    it = c.holding_at("right", r.frame_start + 1)
                    if it and it.endswith("anvil"):
                        held.append((r.name, name, it, r.sky))
        wrong = [h for h in held if (h[2] == "anvil") != (h[3] == "gold")]
        check(held and not wrong, "anvils in hand: whole in the morning, chipped at dusk (%d hands%s)"
              % (len(held), ("; WRONG " + ", ".join("%s %s %s" % h[:3] for h in wrong)) if wrong else ""))
    if run(8):
        # 8. THE PATROL CLOCK: every patrol twin at the same place on the same frame, in the shots that show it
        twins = sorted({n.rsplit("_", 1)[0] for n in st.cast if n.startswith("patrol_") and n.endswith("_1")})
        shots_of = {tw: [r for r in T.values() if tw + "_1" in st.in_shot.get(r.name, ())] for tw in twins}
        for tw in twins:
            for r in shots_of[tw]:
                dev = 0.0
                for f in range(r.frame_start, r.frame_end + 1, 4):
                    for k in range(1, 6):
                        ref = st.cast["patrol_rd19_%d" % k].pos_at(f) if f < clock["land"] else None
                        if ref is not None:
                            dev = max(dev, (st.cast["%s_%d" % (tw, k)].pos_at(f) - ref).length)
                check(dev < 0.02, "the patrol clock: %s in %s within %.3f block of rd19's twin on the same frames"
                      % (tw, r.name, dev))
        cap = st.cast.get("patrol_rd19_1")
        if cap is not None:
            print("[legday_state] the captain's feet on the clock (march from %d): %s" % (clock["start"], ", ".join(
                "%d y %.1f" % (f, cap.pos_at(f).y) for f in (
                    T["rd15_pillagers"].frame_start, T["rd15_pillagers"].frame_end, T["tp18_lever"].frame_start,
                    T["tp18_lever"].at("flipped"), T["rd19_drop"].frame_start, C.release_frame(), clock["land"]))))
    if run(9):
        # 9. Steve in rd21 out of the drops' reach, measured on the real positions over the whole shot
        r21, items = T["rd21_still"], C.memo.get("rd_drops") or []
        steve = st.cast.get("steve_rd2")
        if steve is not None and items:
            near = min(math.dist(tuple(steve.pos_at(f))[:2], tuple(_where(scene, it, f))[:2])
                       for f in range(r21.frame_start, r21.frame_end + 1, 2) for it in items)
            check(near >= 2.0, "rd21: steve_rd2 stays %.2f blocks or more from the banner and the bottle (2 or more)" % near)
    if run(10):
        # 10. no body inside a solid block, in its own shots (the landed anvils' cells count as empty before the landing)
        W, land = C.v.world, clock["land"]
        strip = {(0, y, 0) for y in range(46, 58)}
        inside = {}
        for r in sorted(T.values(), key=lambda r: r.frame_start):
            for f in range(r.frame_start, r.frame_end + 1, max(1, args.step)):
                scene.frame_set(f)
                for name in st.in_shot.get(r.name, ()):
                    c = st.cast[name]
                    root = getattr(c, "root", None)
                    if root is None or not hasattr(c, "eye_point") or name.startswith(("cow_", "hen_")):
                        continue
                    if root.hide_render:                              # dead and gone (a pillager after its poof)
                        continue
                    if crush and name in crush["struck"] and f >= land:   # crushed: the body lies under its anvil (the
                        continue                                          # game draws the dying mob through the block)
                    p = root.matrix_world.translation
                    base = p.z                                # the game position: on the wall's stair the tread
                    if (LS.STAIR_X <= p.x < LS.STAIR_X + 1 and LS.STAIR_Y0 <= p.y <= LS.STAIR_Y0 + LS.STEPS):
                        base = max(p.z, LS.stair_z(p.y))      # (the climbers' DRAWN feet lag up to 1/3 block under it
                        #                                       for 2 frames after a step-up: the game's interpolation
                        #                                       of an observed player, legday_climb STEP_LERP)
                    for h in (0.15, 0.9, 1.5):
                        q = (p.x, p.y, base + h)
                        cell = tuple(int(math.floor(v)) for v in q)
                        if cell in strip and f < land:
                            continue
                        if LS._solid_at(W, *q):
                            inside.setdefault((r.name, name, W.block_id(*cell)), []).append(f)
                            break
        for (shot, name, bid), fs in sorted(inside.items()):
            check(False, "%s: %s inside %s on frames %d-%d" % (shot, name, bid, fs[0], fs[-1]))
        check(not inside, "no character inside a solid block in its shots (sampled every %d frames)"
              % max(1, args.step))
    if run(11):
        # 11. the story's hard numbers: the arms two-shot frontal (sq08), the leg-day legs (cl11 / cl12 / cl22 / cl23)
        r8 = T["sq08_arms"]
        cam8 = C.shots["sq08_arms"]
        for name in ("efe_sq", "steve_sq3"):
            c = st.cast[name]
            worst = 0.0
            for f in range(r8.at("arms"), r8.at("four") + 1, 2):
                scene.frame_set(f)
                cp = scene.camera.matrix_world.translation
                pp = c.pos_at(f)
                to_cam = math.atan2(cp.x - pp.x, -(cp.y - pp.y))
                d = math.degrees(abs((c.yaw_at(f) - to_cam + math.pi) % (2 * math.pi) - math.pi))
                worst = max(worst, d)
            check(worst <= 20.0, "sq08: %s's body within %.0f degrees of facing the lens from 'arms' to 'four' (20 at "
                  "most: frontal, never side-on)" % (name, worst))
        del cam8
        for shot, who in (("cl11_anvil", "kai_cl5"), ("cl11_climb", "steve_cl"), ("cl12_legday", "steve_cl2"),
                          ("cl22_anvil", "kai_cl6"), ("cl22_dusk", "steve_cl3"), ("cl23_legday", "steve_cl4")):
            r, c = T[shot], st.cast[who]
            swing = []
            for f in range(r.frame_start + 6, r.frame_end + 1):
                scene.frame_set(f)
                swing.append(abs(math.degrees(c.parts["leg_r"].rotation_euler[0])))
            p0, p1 = c.pos_at(r.frame_start), c.pos_at(r.frame_end)
            per_step = (r.frame_end - r.frame_start) / max(abs(p1.y - p0.y), 1e-6)
            check(max(swing) >= 50.0 and per_step >= 7.0, "%s: %s's legs swing up to %.0f degrees (50 or more), a stair "
                  "step every %.1f frames (7 or more)" % (shot, who, max(swing), per_step))
        # (the lead's inserts, Dec 3: cl22_anvil is cl11_anvil's take entered (frames difference) later, both ending
        #  on the take's frame before their wide: aligned at their ENDS; the wides and the legs at their starts)
        for a_, b_ in (("cl11_anvil", "cl22_anvil"), ("cl11_climb", "cl22_dusk"), ("cl12_legday", "cl23_legday")):
            ra, rb = T[a_], T[b_]
            off = max(0, ra.frames - rb.frames) if a_ == "cl11_anvil" else 0     # b's frame k = a's frame k + off
            n = min(ra.frames - off, rb.frames)           # every frame both shots have
            if a_ == "cl12_legday":
                same = ra.frames == rb.frames and [f - ra.frame_start for _w, f in ra.words] == \
                    [f - rb.frame_start for _w, f in rb.words]
                check(same, "cl23 is cl12's length (%d / %d frames) with its words on the same shot frames (%s / %s)" % (
                    ra.frames, rb.frames, [f - ra.frame_start for _w, f in ra.words],
                    [f - rb.frame_start for _w, f in rb.words]))
            dev = 0.0
            for k in range(0, n):
                for role in ("steve", "kai"):
                    ta = [nm for nm in st.in_shot.get(a_, ()) if nm.startswith(role + "_cl")]
                    tb = [nm for nm in st.in_shot.get(b_, ()) if nm.startswith(role + "_cl")]
                    if not ta and not tb:                 # (the inserts show Kai only)
                        continue
                    scene.frame_set(ra.frame_start + k + off)
                    pa = st.cast[ta[0]].root.matrix_world.translation.copy()
                    scene.frame_set(rb.frame_start + k)
                    pb = st.cast[tb[0]].root.matrix_world.translation.copy()
                    dev = max(dev, (pa - pb).length)
                scene.frame_set(ra.frame_start + k + off)
                ca = scene.camera.matrix_world.copy()
                la = scene.camera.data.lens
                scene.frame_set(rb.frame_start + k)
                cb = scene.camera.matrix_world.copy()
                dev = max(dev, (ca.translation - cb.translation).length,
                          max(abs(ca[i][j] - cb[i][j]) for i in range(3) for j in range(3)),
                          abs(la - scene.camera.data.lens) / 100.0)
            check(dev < 1e-3, "%s repeats %s frame for frame over %d frames%s, the camera included (largest "
                  "difference %.4f)" % (b_, a_, n, (" (%d frames later in its take)" % off) if off else "", dev))
    if run(12):
        # 12. the square's stones: stone 1 on the game's clock (stage 6 of 10 on sq02's first frame, gone on "drops"),
        #     stone 2 only begun in sq02 (cracked by its end, the cracks cleared on the next frame, never broken)
        r2 = T["sq02_reps"]
        s1, s2 = C.stones[0], C.stones[1]
        burst = r2.at("drops")
        check(s1.stage_at(r2.frame_start) >= 5 and s1.there_at(burst - 1) and not s1.there_at(burst),
              "sq02: stone 1 at crack stage %d on %d (half way or more), broken ON 'drops' %d"
              % (s1.stage_at(r2.frame_start), r2.frame_start, burst))
        check(s2.stage_at(r2.frame_end) >= 0 and s2.stage_at(r2.frame_end + 1) == -1 and s2.there_at(T["tp24_reloading"]
              .frame_end), "sq02: stone 2 begun (stage %d on %d), its cracks cleared on %d, never broken"
              % (s2.stage_at(r2.frame_end), r2.frame_end, r2.frame_end + 1))
    if run(13):
        # 13. THE PREVIEW REVIEW (Dec 3): tp18 must not show the row. In the game the sticky pistons retract within 2
        # ticks of the dust going dark (795) and the anvils fall at once; the film retracts them in rd19 on "pulled"
        # 836 (the overlapping action of the cut), so no anvil, plank or piston of C.row may be inside tp18's frame
        # (its camera as rendered, every frame, every corner of every visible row mesh, both sets of anvils)
        from bpy_extras.object_utils import world_to_camera_view
        from mathutils import Vector
        r18 = T["tp18_lever"]
        row = []
        for i in range(12):
            for part, label in ((C.row.pistons[i], "piston"), (C.row.blocks[i], "plank")):
                obs = part.objects if isinstance(part.objects, list) else part.objects()
                row += [("%s %d" % (label, i + 1), o) for o in obs if o.type == "MESH"]
            for a in (C.anvils[i], C.anvils_dusk[i]):
                row += [("anvil %d" % (i + 1), o) for o in a.objects() if o.type == "MESH"]
        seen = {}
        for f in range(r18.frame_start, r18.frame_end + 1):
            scene.frame_set(f)
            cam = scene.camera
            for label, o in row:
                if o.hide_render:
                    continue
                for corner in o.bound_box:
                    v = world_to_camera_view(scene, cam, o.matrix_world @ Vector(corner))
                    if v.z > 0.0 and 0.0 <= v.x <= 1.0 and 0.0 <= v.y <= 1.0:
                        seen.setdefault(label, []).append(f)
                        break
        for label, fs in sorted(seen.items()):
            check(False, "tp18: %s inside the frame on %s (the row must not be seen after the lever: the game would "
                  "drop it at once)" % (label, _ranges(fs)))
        check(not seen, "tp18_lever: no anvil, plank or piston of the row inside the frame on %d-%d (%d row meshes, "
              "every frame)" % (r18.frame_start, r18.frame_end, len(row)))
    print("[legday_state] %d failure(s)" % len(bad))
    return 1 if bad else 0


def _where(scene, it, f):
    """World position of a dropped item's root at frame f."""
    scene.frame_set(f)
    return it.root.matrix_world.translation.copy()


def _ranges(ix):
    """[3, 4, 5, 7] -> '3-5,7'."""
    out, run = [], []
    for i in ix:
        if run and i == run[-1] + 1:
            run.append(i)
        else:
            if run:
                out.append("%d-%d" % (run[0], run[-1]) if len(run) > 1 else str(run[0]))
            run = [i]
    if run:
        out.append("%d-%d" % (run[0], run[-1]) if len(run) > 1 else str(run[0]))
    return ",".join(out) or "none"


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
