"""Twenty Minutes: measure the BUILT film without rendering it (the lead's probe; after the two reviews of the plan).
One strict build of the one sky, then:

    $BPY -m tools.twentyminutes_probe                 # every section
    $BPY -m tools.twentyminutes_probe looks heroes    # some of them: events looks heroes cams missing

  events   things that change on camera, as built: the golem's visibility (its red hurt twins counted) and position
           in every gm shot (the frames where it changes), the dropped items (first / last visible frame), the second bed's first frame, the swap
           (baby_gr / narrator_gr), the top step, house_c's door
  looks    who must look at the zombie, and when: Mom in every shot from sq04_hat on, and every character a shot
           checked against the zombie's eyes (C.zombie_looks, filled by C.check_look: C.on_zombie, C.pod, a
           sequence's own check, with its frames): the worst angle between where its head REALLY points (the evaluated
           head, tremble and clamp included) and the zombie's eyes over those frames; "<-- off the zombie" past 12
           degrees. (The lead's final pass: it listed every villager of every shot from sq04_hat on, so a baby looking
           up at Mom, the row facing Steve or the narrator watching the player read as misses.) Every row says how
           many sampled frames (every second one and the last) it measured: "exact" when not one of them is off at
           all (a still head keyed straight at the eyes), "not visible" when the character was hidden on every one;
           a last line totals them (the lead's check of Dec 11: "worst 0.0 at None" read as "never measured").
  heroes   every hero's head box at the first, middle and last frame, in % of the frame (x 8-82, y 14-60 is the safe
           area; OUT marks a box outside it, "OUT (designed: ...)" one of DESIGNED_OUT, reviewed and accepted: an
           entry or an exit the story asks for; the caption band is y 62-72)
  cams     the camera's heading / pitch (degrees) and what it is aimed at, at five frames of every shot that moves
  missing  the zombie's eyes and the pod's places projected into shots that do not use them (CLEAR = nothing in
           front of it: someone should be there)
Nothing is written. Prefix with `nice -n 15 timeout 290`. (Sections 3-6 of the technical review's
tools/check_twentyminutes_technical_probe.py, re-done with the evaluated head instead of the keyed values.)
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

SECTIONS = ("events", "looks", "heroes", "cams", "missing")

# heroes: the hero boxes outside the safe area BY DESIGN, reviewed and accepted (shot, hero label, which of the three
# measured frames) -> why. The probe prints "OUT (designed: ...)" for these; any other OUT is a problem.
DESIGNED_OUT = {
    ("ce06_bed", "zombie", "first"): "the pan starts on the red bed and Mom; the zombie enters on its word",
    ("ce06_bed", "zombie", "middle"): "on 'zombie' its head is coming in at the right; inside from 'in'",
    ("gp15_fit", "baby", "last"): "the baby has run out of the frame at the left, to Mom",
    ("gp22_step", "steve", "last"): "Steve walks down out of the frame at the right",
}


def main(argv):
    want = [a for a in argv if a in SECTIONS] or list(SECTIONS)
    os.environ["TWENTYMINUTES_STRICT"] = "1"

    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    import render
    from tools.twentyminutes_geo import first_hit

    ses = render.Session("twentyminutes")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    scene.render.resolution_x, scene.render.resolution_y = 540, 960
    shots = list(ses.film.shots)
    by = {s.name: s for s in shots}

    def shot_of(f):
        return next((s for s in shots if s.frame_start <= f <= s.frame_end), None)

    def visible(c):
        obs = c.objects() if callable(getattr(c, "objects", None)) else []
        meshes = [o for o in obs if o.type == "MESH"]
        # (with each part's red hurt twin, engine/undead.py "<part>_hurt": a golem in its hurt flash is seen too;
        # the golem director's request, as tools/twentyminutes_palette already counts them)
        twins = [bpy.data.objects.get(o.name + "_hurt") for o in meshes]
        return any(not o.hide_render for o in meshes + [t for t in twins if t is not None]) if meshes else None

    def proj(cam, p):
        co = world_to_camera_view(scene, cam, Vector(p))
        return co.x * 100.0, (1.0 - co.y) * 100.0, co.z

    if "events" in want:
        print("\n== events")
        g = st.cast.get("golem")
        for s in shots:
            if g is None or not s.name.startswith("gm"):
                continue
            out, last = [], None
            for f in range(s.frame_start, s.frame_end + 1):
                scene.frame_set(f)
                v, p = visible(g), g.pos_at(f)
                if last is None or v != last[0] or abs(p.x - last[1]) > 0.3 or abs(p.z - last[2]) > 0.3 \
                        or f == s.frame_end:
                    out.append("%d:%s(%.2f,%.2f,%.2f)" % (f, "V" if v else "h", p.x, p.y, p.z))
                    last = (v, p.x, p.z)
            print("  golem %-12s %s" % (s.name, " ".join(out)))
        items = sorted(n for n in st.cast if n.startswith(("iron_ingot", "poppy")))
        seen = {n: [] for n in items}
        g12 = by["gm12_iron"]                   # (the frames follow the narration: nothing here is a fixed frame)
        i0, i1 = g12.frame_start - 8, g12.frame_end + 4
        for f in range(i0, i1):
            scene.frame_set(f)
            for n in items:
                if visible(st.cast[n]):
                    seen[n].append(f)
        for n in items:
            print("  item %-14s visible %s" % (n, "%d-%d" % (seen[n][0], seen[n][-1]) if seen[n]
                                                 else "never (%d-%d)" % (i0, i1 - 1)))
        if "gm_deliver" in C.memo:
            print("  gm12 deliver plans (landed, gone): %s" % (C.memo["gm_deliver"],))
        bed2 = [o for o in C.P_.bed2.objects() if o.type == "MESH"]
        rows = []
        g21 = by["gr21_count"]
        b2 = C.bed2_frame or g21.frame_start
        for f in sorted({1, by["gm09_golem"].frame_start, by["gr16_mom"].frame_end, g21.frame_start - 1,
                         g21.frame_start, b2 - 2, b2 - 1, b2, b2 + 1, g21.frame_end, by["gp22_step"].frame_start,
                         by["ce23_afraid"].frame_start, by["gm24_counts"].frame_start, ses.film.shots[-1].frame_end}):
            scene.frame_set(f)
            rows.append("%d:%s" % (f, "V" if any(not o.hide_render for o in bed2) else "h"))
        print("  bed2 %s" % " ".join(rows))
        for name in ("baby_gr", "narrator_gr"):
            c = st.cast.get(name)
            if c is None:
                continue
            vs = []
            e = C.nar.at("ended", sentence="b19")
            for f in (e - 2, e - 1, e, e + 1):
                scene.frame_set(f)
                vs.append("%d:%s" % (f, "V" if visible(c) else "h"))
            print("  swap %-12s %s" % (name, " ".join(vs)))

    if "looks" in want:
        print("\n== looks: the head's real direction vs the zombie's eyes (worst over the frames it must be on it;"
              " degrees)")
        # who must look at the zombie, and when: Mom in every shot from sq04_hat on (her whole shot), and every
        # (character, first, last frame) a shot checked against the zombie's eyes (C.zombie_looks: C.on_zombie,
        # C.pod, a sequence's own C.check_look). Nobody else: a baby looking up at Mom (gr16), the row facing Steve
        # (gr21) or the narrator watching the player (gp22) is not a miss (the grow director's request).
        ze = Vector(C.zombie_eye)
        tally = {"exact": 0, "off": 0, "hidden": 0, "bad": 0, "worst": (0.0, None, None)}
        spans = {}
        for n, a, b in getattr(C, "zombie_looks", ()):
            spans.setdefault(n, []).append((a, b))
        for s in shots:
            in_shot = sorted(st.in_shot.get(s.name, ()))
            span = {}
            for n in in_shot:
                if n.startswith("mom_") and s.frame_start >= by["sq04_hat"].frame_start:
                    span[n] = (s.frame_start, s.frame_end)
                for a, b in spans.get(n, ()):
                    a, b = max(a, s.frame_start), min(b, s.frame_end)
                    if a <= b:
                        a0, b0 = span.get(n, (a, b))
                        span[n] = (min(a, a0), max(b, b0))
            names = sorted(span)
            if not names:
                continue
            worst = {n: (0.0, None) for n in names}
            seen = {n: 0 for n in names}           # sampled frames measured (visible)
            hidden = {n: 0 for n in names}         # sampled frames skipped: the character hidden
            for f in range(s.frame_start, s.frame_end + 1):
                if (f - s.frame_start) % 2 and f != s.frame_end:
                    continue
                scene.frame_set(f)
                for n in names:
                    if not span[n][0] <= f <= span[n][1]:
                        continue
                    c = st.cast[n]
                    if not visible(c):
                        hidden[n] += 1
                        continue
                    m = c.head.matrix_world
                    fwd = (m.to_3x3() @ Vector((0.0, -1.0, 0.0)))
                    fwd.z = 0.0
                    d = ze - m.translation
                    d.z = 0.0
                    if fwd.length < 1e-6 or d.length < 1e-6:
                        continue
                    seen[n] += 1
                    a = math.degrees(fwd.angle(d))
                    if a > worst[n][0]:
                        worst[n] = (a, f)
            for n in names:
                # (the lead's check of Dec 11: "worst 0.0 at None" read as "never measured"; it meant that no sampled
                # frame was off at all, the head exactly on the zombie's eyes, or that the character was hidden)
                if not seen[n]:
                    what = "not visible (hidden on all %d sampled frames)" % hidden[n]
                    tally["hidden"] += 1
                elif worst[n][1] is None:
                    what = "worst   0.0 (exact, every sampled frame: %d measured)" % seen[n]
                    tally["exact"] += 1
                else:
                    what = "worst %5.1f at %d (%d measured)" % (worst[n][0], worst[n][1], seen[n])
                    tally["off"] += 1
                if seen[n] and worst[n][0] > tally["worst"][0]:
                    tally["worst"] = (worst[n][0], n, worst[n][1])
                flag = "  <-- off the zombie" if worst[n][0] > 12 else ""
                tally["bad"] += 1 if flag else 0
                print("  %-12s %-14s %4d-%-4d %s%s" % (s.name, n, span[n][0], span[n][1], what, flag))
        rows = tally["exact"] + tally["off"] + tally["hidden"]
        print("  %d looks: %d exactly on the zombie's eyes, %d off by a little (the worst %.1f: %s on %s), %d not "
              "visible; %d off the zombie (past 12 degrees)" % (rows, tally["exact"], tally["off"], tally["worst"][0],
                                                               tally["worst"][1], tally["worst"][2], tally["hidden"],
                                                               tally["bad"]))

    if "heroes" in want:
        print("\n== heroes: head boxes x / y %% at the first, middle and last frame (safe x 8-82, y 14-60)")
        for s in shots:
            frames = sorted({s.frame_start, (s.frame_start + s.frame_end) // 2, s.frame_end})
            rows = []
            for f in frames:
                scene.frame_set(f)
                cam = s.camera
                scene.camera = cam
                cells = []
                for label, obs in st.heroes.get(s.name, []):
                    pts = []
                    for ob in obs:
                        for o in [ob] + list(ob.children_recursive):
                            if o.type == "MESH" and not o.hide_render:
                                pts += [o.matrix_world @ Vector(cn) for cn in o.bound_box]
                    if not pts:
                        cells.append("%s hidden" % label)
                        continue
                    pr = [proj(cam, p) for p in pts]
                    xs, ys = [p[0] for p in pr], [p[1] for p in pr]
                    out = min(xs) < 8 or max(xs) > 82 or min(ys) < 14 or max(ys) > 60
                    why = DESIGNED_OUT.get((s.name, label, "first" if f == s.frame_start else
                                            "last" if f == s.frame_end else "middle"))
                    cells.append("%s x%.0f-%.0f y%.0f-%.0f%s" % (label, min(xs), max(xs), min(ys), max(ys),
                                                                 (" OUT (designed: %s)" % why if why else " OUT")
                                                                 if out else ""))
                rows.append("%d: %s" % (f, "; ".join(cells)))
            print("  %-12s %s" % (s.name, " | ".join(rows)))

    if "cams" in want:
        print("\n== cams: heading (degrees ccw from east) / pitch at five frames of every moving shot")
        for s in shots:
            frames = [s.frame_start + int(round(k * (s.frame_end - s.frame_start) / 4.0)) for k in range(5)]
            vals = []
            for f in frames:
                scene.frame_set(f)
                m = s.camera.matrix_world
                d = m.to_3x3() @ Vector((0.0, 0.0, -1.0))
                vals.append((f, math.degrees(math.atan2(d.y, d.x)), math.degrees(math.asin(max(-1, min(1, d.z))))))
            if max(v[1] for v in vals) - min(v[1] for v in vals) < 1.0 and \
                    max(v[2] for v in vals) - min(v[2] for v in vals) < 1.0:
                continue
            print("  %-12s %s" % (s.name, "  ".join("%d: %.1f / %+.1f" % v for v in vals)))

    if "missing" in want:
        print("\n== missing: the zombie / the pod's places in shots that do not use them (middle frame)")
        ze = Vector(C.zombie_eye)
        spots = {"zombie_eye": ze}
        for p in ("mom", "back_1", "back_3", "row_2", "mom_glass", "bed_side"):
            spots[p] = Vector(C.P(p)) + Vector((0, 0, 1.6))
        for s in shots:
            f = (s.frame_start + s.frame_end) // 2
            scene.frame_set(f)
            cam = s.camera
            scene.camera = cam
            dg = bpy.context.evaluated_depsgraph_get()
            cp = cam.matrix_world.translation.copy()
            used = st.in_shot.get(s.name, ())
            out = []
            for label, p in spots.items():
                if label == "zombie_eye" and any(n.startswith("zombie_") for n in used):
                    continue
                x, y, z = proj(cam, p)
                if z <= 0 or not (0 <= x <= 100 and 0 <= y <= 100):
                    continue
                hit = first_hit(scene, dg, cp, p)
                out.append("%s x%.0f y%.0f %s" % (label, x, y, hit or "CLEAR"))
            if out:
                print("  %-12s f %4d  %s" % (s.name, f, "; ".join(out)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
