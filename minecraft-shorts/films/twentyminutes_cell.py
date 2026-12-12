"""Twenty Minutes, sequence CELL: inside the glass pod at the top of the tower, the zombie's side: the bed and the
zombie in a box, the arms that cannot reach, the fear (twice, from the same window camera). Beats 6, 7, 8 and 23 + the
start of 24 (shots ce06_bed, ce07_reach, ce08_scared, ce23_afraid), sky "gold". One function per shot; the contract
is in films/twentyminutes_common.py (tags "ce...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE (engine/towers.py LAYOUT; films/twentyminutes_set.py): the pod inside x -23..-19, y 18..22, z 10..11 (2 high
  under the glass roof z 12; glass ring x -24..-18, y 17..23). The zombie's cell (-18, 19) in the east wall: the sill
  (-19, 19, 10) on the pod's floor, open air above it, the zombie at (-17.7, 19.5) facing west, its eyes C.zombie_eye
  (z 11.74); its arms reach 0.35 into the pod and stop in the air (to x -18.35); Mom's place 'mom' (-20.5, 19.5) is ONE
  WHOLE EMPTY BLOCK from the arm tips ("The zombie can't reach her": the game's reach ends at x -18.83). The lantern
  (-23, 18, 10) in the front-west corner, the cell's wall torch (-19, 18, 10). Beds, pillows north: white (-23, 21),
  white (-22, 21), Mom's red (-21, 21); the second red bed (-20, 21..22) from gr21 on (the film shows it: you see it in
  ce23). Free floor: rows y 18..20 (but the lantern's and the sill's cells) and the column x -19, y 20..22.
  Places by towers' short names (C.P / C.put): mom, mom_glass, bed_side, bed_beside (before the second bed only),
  back_1 (-22.55, 19.4), back_2 (-22.55, 20.4), back_3 (-21.6, 18.4); the film's narrator_23, mom_23, librarian_23.
  Cutaways (camera only): st.see_through(s, "tower_pod_north" | "_east" | "_south" | "_west" | "_roof").
THE SCOUTING STILLS: out/test/twentyminutes_set_b06_bed_a.png, _b06_bed_b.png, _b07_reach.png, _b08w_window.png,
  _b23w_window.png, _b23_afraid.png, _b24w_window.png (+ _zones.png each).
LIGHT: C.lights(s, "tower") (the lantern and the cell's torch at 1.0; far village torches off).
THIS SEQUENCE OWNS (the contract, amended): CAMS "window" (ce23) and "window_08" (ce08): you may redefine them ONCE as
  constants here (keep ONE lens position for both: "This camera position returns for the last two lines"). FOUR and
  THREE are NOT yours (gm09 / gm10 / gm24 see the same people from the platform).
MOM'S HEAD IS ON THE ZOMBIE IN EVERY FRAME (C.on_zombie / towers.panic with the zombie's eyes: C.pod does it).
TAGS TAKEN (twins): mom_ce, zombie_ce (every shot), cleric_ce, librarian_ce (ce08, ce23), narrator_ce (ce23). New: ce2..
PREVIEWS through render.py: --samples 6 (PREVIEW_SAMPLES["cell"]).

STATUS: SHOT on Nov 26 for the old voice (1542 frames), RE-TIMED AND FINISHED by the cell director on Dec 11 for the
client's narrator (1180 frames), REVIEWED (7.5 / 10: "nearly ready") and FIXED the same day (the review's one major:
ce06's pan). Each shot's docstring keeps the story's picture, the words and their frames, what must be seen on which
word, the shared things and the neighbours, and says what the Nov 26 code did, what it does NOW and what was MEASURED.
THE SEQUENCE NOW
  ce06  263-312  the keyed pan from the red bed and Mom to the zombie in its window, its keys ON THE SHOT'S WORDS
                 (CE06_AIM: was the old film's absolute frames, so the pan stood frozen and the zombie never came in):
                 the bed on "bed", the zombie in on "zombie", in the safe area from "in", settled on "box"; Mom
                 trembles (ce07's held tremble). FIX PASS (Dec 11, the review's major): 18 mm f/2.0 (was 22 mm f/2.8)
                 and re-spread keys: the pan's top speed 3.3 % of the frame's width a frame (was 5.4 %: a smeared
                 swish on 279-288)
  ce07  313-348  the two-shot from outside the back glass, now 60 mm (was 65: Mom's hat on the safe area's edge)
  ce08  349-390  the window camera's drift 0.3 -> 1.3 degrees (was 1.0 -> 2.4: the librarian's head at x 81.9 %);
                 the panic runs past the cut (PANIC_POST: towers.panic swung all three back together on the last 4
                 frames)
  ce23  1058-1114  verified: the narrator's head snap 1058 -> 1066 (the game's head speed), the matched tremble, the
                 hold through "Apparently that" (dry: the music ends on 1099), the cut on "counts"; the panic runs
                 past the cut as in ce08
  Evidence: stills out/test/twentyminutes_cell_<shot>_<frame>.png (+ _zones; 540x960, 16 samples): ce06 264 / 275 /
    284 / 288 / 291 / 299 / 312 (the fix pass), ce07 318 / 331, ce08 358 / 380, ce23 1060 / 1065 / 1073 / 1105;
    out/test/twentyminutes_cell_ce06_pan283_old_vs_new.png (the pan's fastest frame, the reviewed code beside the
    fix); palette_check (tools/twentyminutes_palette) 300 / 331 / 358 / 1073, every rule passed; the motion
    out/test/twentyminutes_cell_motion.mp4 (every frame 263-390 and 1058-1114, 270x480, 6 samples, through render.py,
    with the narration; ce06's frames re-rendered after the fix); per-frame measurements:
    tools/twentyminutes_cell_probe.py (no render). The stills out/test/twentyminutes_cell_*_3xx / _4xx / _1404 dated
    Nov 26 are the old film's frames (stale).
"""
import math

from engine import shots as SH
from engine import towers
from films import twentyminutes_common as TC

# ---------------------------------------------------------------------------------------------------------------
# cameras of this sequence (the contract: CAMS "window" / "window_08" are the cell's; each redefined ONCE below as
# WINDOW / WINDOW_08, used unchanged by the one shot that uses it; ONE lens position for both: TC.CAMS["window"]
# ["pos"], 0.13 from the zombie's right arm, lens and stop unchanged)
# ---------------------------------------------------------------------------------------------------------------


# beat 6: from the bed's foot, in the front glass (tower_pod_south hidden from the camera), a keyed pan (bearing
# clockwise from north, pitch: _aim_empty, monotone cubics in angle) slow on the red bed and Mom through "He gave her a
# bed", past Mom on "and a", onto the zombie in its window from "zombie"; the lens trucks 0.56 block in toward the cell
# meanwhile (ease "smooth": slow at both ends, with the pan), so the zombie ends larger and seen more into its window
CE06_POS = (-20.5, 18.1, 11.3)
CE06_POS1 = (-20.0, 18.35, 11.35)
# the aim's keys ON THE SHOT'S OWN WORDS (C.at), never absolute frames: (word or "f0" / "f1", frames after it,
# bearing, pitch). Re-timed for the re-voiced film (Dec 2; 263-312): the whole red bed in the frame on "bed" (275),
# the zombie coming in on "zombie" (287: its head entering at the right, its eyes in the safe area from 291), its head
# whole in the safe area from "in" (296), settled on "box" (298), then a slow drift on to the cut. The zombie is 47
# degrees round from the bed and the two words are 12 frames apart, so the lens is WIDE (18 mm: 58.7 degrees across;
# 22 mm took 49.4) and the keys spread the move over 275-298: the top speed is 1.91 degrees a frame = 3.3 % of the
# frame's width (284-285), never over 3.5 % (the fix pass, Dec 11: at 22 mm with f0 6 / "bed" 15 / "zombie"+2 46 /
# "in" 57 / f1 61 it peaked at 2.64 = 5.4 %, over 4 % on 279-288, a smeared swish; the reviewer's 18 mm keys f0 8 /
# "bed" 16 / "zombie"+3 44 / "in" 52 / f1 57 peak at 2.23 = 3.8 %; these were found by an offline search of the
# cubics, the framing predicted from the probe: the bed whole on "bed", the zombie's eyes at x 94 % or less on
# "zombie" and in the safe area by 291, its head inside it from 296, the speed rising and falling once)
CE06_AIM = (("f0", 0, 8.0, -13.0), ("bed", 0, 18.0, -12.0), ("zombie", 4, 44.5, -6.0), ("box", 0, 53.0, -4.5),
            ("f1", 0, 57.0, -3.0))
CE06_LENS = (18.0, 2.0)                  # f/2.0 (was 2.8 at 22 mm): the wider lens's deeper focus brought back, so the
#                                          rack from the bed to the zombie still reads
CE06_MOM = (-19.6, 22.35, 10.0)          # beside the red bed at its pillow end (bed2's space: free before gr21)

# beat 7: the long lens from outside the back glass (tower_pod_north hidden from the camera, and the roof: seen edge-on
# from eye level its frames ran along the top of her hat), north-north-west of the pod so that the line to the arms
# passes west of the plug, level with their eyes: the arms at the left, the block of air, Mom at the right in profile
# looking left at them, lit by the sun behind the lens; aimed 2.5 degrees low (her eyes at y 42 %, less empty sky); a
# slow linear push of 0.4 block. 60 mm (was 65: at 65 the arm tips sat at the left edge of the safe area and the back
# of her hat on its right edge, x 57-82 %, the probe): the arms and her whole head inside the safe area with a margin
# either side
CE07_CAM = dict(pos=(-21.9, 33.0, 11.6), target=(-19.74, 19.57, 11.0), pos1=(-21.84, 32.6, 11.6),
                target1=(-19.74, 19.57, 11.0), lens=60.0, fstop=2.8, ease="linear")
CE07_MOM = (-20.5, 19.25, 10.0)          # 'mom' 0.25 south: her look east is square to the lens (a true profile)

# beat 23: the narrator's head comes round from the back glass (where it was in gp22, watching the player break the
# step) to the zombie: from 69 degrees to his left (the head's reach is 70) in SNAP frames, about the game's head speed
# (LookControl: 10 degrees a tick = 8.3 a frame)
NARRATOR_FROM = (-18.9, 23.2, 11.5)
SNAP = 8


def _pchip(xs, ys, x):
    """Monotone cubic (Fritsch-Carlson) through (xs, ys) at x: no overshoot between keys; the end slopes are the end
    segments' own, so a path keyed this way is already moving on its first frame (films/legday_pens.py)."""
    n = len(xs)
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0.0] * (n - 2) + [d[-1]]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = max(j for j in range(n - 1) if xs[j] <= x)
    t = (x - xs[i]) / h[i]
    t2, t3 = t * t, t * t * t
    return ((2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h[i] * m[i] + (-2 * t3 + 3 * t2) * ys[i + 1]
            + (t3 - t2) * h[i] * m[i + 1])


def _toward(pos, bearing, pitch, dist=4.0):
    """The point `dist` blocks from `pos` at a compass bearing (degrees clockwise from north) and pitch (up +)."""
    b, p = math.radians(bearing), math.radians(pitch)
    return (pos[0] + dist * math.cos(p) * math.sin(b), pos[1] + dist * math.cos(p) * math.cos(b),
            pos[2] + dist * math.sin(p))


def _aim_empty(s, what, pos, keys, dist=4.0, pos1=None, ease="smooth"):
    """An empty "ce_<what>_<shot>" keyed on every frame of shot s (and one past its end): the aim of a camera at
    `pos` (moving to `pos1` with `ease`, exactly as engine.shots moves it) turning through keys = [(frame, bearing,
    pitch)] (degrees; monotone cubics in angle, so the pan's speed is what the keys say). Never rendered;
    engine.shots follows an object target."""
    import bpy
    ob = bpy.data.objects.new("ce_%s_%s" % (what, s.name), None)
    s.film.collection.objects.link(ob)
    fr = [k[0] for k in keys]
    span = float(max(1, s.frame_end + 1 - s.frame_start))
    for f in range(s.frame_start, s.frame_end + 2):
        b = _pchip(fr, [k[1] for k in keys], f)
        p = _pchip(fr, [k[2] for k in keys], f)
        at = pos
        if pos1 is not None:
            e = SH.EASES[ease](min(1.0, max(0.0, (f - s.frame_start) / span)))
            at = tuple(pos[i] + (pos1[i] - pos[i]) * e for i in range(3))
        ob.location = _toward(at, b, p, dist)
        ob.keyframe_insert("location", frame=f)
    SH._linearize(ob)
    ob.hide_render = True
    return ob


def _bearing_pitch(pos, target):
    """(compass bearing clockwise from north, pitch up) in degrees of the line from pos to target, and its length."""
    dx, dy, dz = (target[i] - pos[i] for i in range(3))
    flat = math.hypot(dx, dy)
    return math.degrees(math.atan2(dx, dy)), math.degrees(math.atan2(dz, flat)), math.sqrt(flat * flat + dz * dz)


def _to_lens(eye, target, cam_pos, degrees):
    """`target` turned about `eye` by up to `degrees` toward the camera (twentyminutes_common.to_lens for a look from a
    point: the zombie's eyes, before it is placed in the shot)."""
    d = (target[0] - eye[0], target[1] - eye[1])
    a0 = math.atan2(d[1], d[0])
    a1 = math.atan2(cam_pos[1] - eye[1], cam_pos[0] - eye[0])
    da = (a1 - a0 + math.pi) % (2.0 * math.pi) - math.pi
    a = a0 + math.copysign(min(abs(da), math.radians(degrees)), da)
    flat = math.hypot(*d)
    return (eye[0] + flat * math.cos(a), eye[1] + flat * math.sin(a), target[2])


def _turned(cam, degrees):
    """cam's target turned `degrees` about the lens (+ = clockwise seen from above: to the frame's right)."""
    b, p, d = _bearing_pitch(cam["pos"], cam["target"])
    return _toward(cam["pos"], b + degrees, p, d)


# towers.panic turns every body back to face the threat over the LAST 4 FRAMES of its span (and eases the hunch out
# over the last 6): run to the cut, all of THREE / FOUR swung 18-25 degrees together on the shot's last frames
# (measured: ce08 386-390, ce23 1110-1114), the one synchronized move of the panic, right at the cut. The panic of
# ce08 and ce23 runs PANIC_POST frames past the cut instead (the twins are not seen there: ce08's next appear in ce23,
# ce23's never again), so the shot ends inside the panic's own random turns (the game's 9-17 frames apart) and the
# return to face the zombie falls after the cut. Mom and the narrator keep the same span: the same tremble, frame for
# frame (PANIC_SEED). Not for ce06 / ce07: mom_ce is in the next shot at once (keys stay in frame order).
PANIC_POST = 5


def _pod(st, s, C, who, post=PANIC_POST):
    """C.pod(s, "ce", who, panic=True) by hand, its panic running `post` frames past the cut (PANIC_POST): each of
    who = [(role, place)] (THREE / FOUR, unchanged) placed on the first frame facing the zombie's eyes, trembling and
    turning on the spot with TC.PANIC_SEEDS[role], its head on the zombie; the look checked to the cut; st.use'd.
    Returns {role: Character}."""
    f0, f1 = s.frame_start, s.frame_end
    out = {}
    for role, place in who:
        c = C.actor(role, "ce")
        p = C.P(place)
        c.place(f0, p, TC.yaw_to(p, C.zombie_eye))      # as C.pod places them
        out[role] = c
    for role, c in out.items():
        towers.panic(c, f0, f1 + post, C.zombie_eye, seed=TC.PANIC_SEEDS[role])
        C.check_look(c, f0, C.zombie_eye, until=f1, what="the zombie")
    st.use(s, *out.values())
    return out


# beat 8: the set's b08w aim (CAMS "window_08"), turned 0.3 degree to the left (south) on the first frame and drifting
# on to 1.3 degrees, linear (1.0 degree over the 42 frames): the three heads span x 10-82 % of an 18 mm frame, so the
# drift is kept small and centred: Mom's hat clear of the left edge of the safe area on the first frame, the
# librarian's head clear of the icon column on the last (with 1.0 -> 2.4 degrees it reached x 81.9 % on the cut)
WINDOW_08 = dict(TC.CAMS["window_08"], target=_turned(TC.CAMS["window_08"], -0.3),
                 target1=_turned(TC.CAMS["window_08"], -1.3), ease="linear")
# beat 23 (+ the start of 24): the lead's re-aimed CAMS "window" on the first frame, drifting 1.2 degrees to the left
# (south), linear, through the hold on "Apparently that"
WINDOW = dict(TC.CAMS["window"], target1=_turned(TC.CAMS["window"], -1.2), ease="linear")


def ce06_bed(st, s, C, nar):
    """BEAT 6  "He gave her a bed, and a zombie in a box."   frames 263-312 (50 f, 2.08 s), sky gold.
    Words: He 265, gave 267, her 271, a 273, bed 275, and 284, a 286, zombie 287, in 296, a 297, box 298. The voice
    ends on 307 (the pause after the line is 0.35 s).
    Before: sq05_wave (the baby at the foot of the tower, outside); after: ce07_reach.

    STORY: Inside the pod, under its low glass roof. Slow pan from Mom's red bed, seen lengthwise from its foot with two
    white beds beyond it, past Mom standing beside it, to the side wall: a one-block cobblestone cell under a stone
    slab, closed at foot level and open at head height. A zombie's head and outstretched arms fill the window, lit by a
    wall torch.
    Cast: Mom (farmer villager), zombie. Effects: red bed (Mom's), two white beds, cobblestone zombie cell with stone
    slab roof and an open window at head height (no glass), wall torch at the cell, lantern on the floor.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the pan already moving, the red bed lengthwise from its foot, a white bed beyond it, Mom
      "bed" 275         the red bed (focus on it)
      "zombie" 287 .. "box" 298   the cell: the zombie's head and outstretched arms filling the window, the slab over
                        it, the sill under it (the focus racked to it)
    SHARED: none. Mom on CE06_MOM, the second bed's space at the red bed's pillow end (allowed here only, before gr21).
    NEIGHBOURS: before, sq05_wave; after, ce07_reach (the same arms from outside the back glass).
    MEASURED (the set builder, stills _bed_a / _bed_b; the technical review): with the stub's camera Mom was out of the
      frame nearly the whole pan; the stub's hero is the zombie.
    THE NOV 26 CODE (the cell director): a keyed pan through Mom (_aim_empty, monotone cubics in bearing / pitch) with
      a 0.56-block truck toward the cell, 22 mm f/2.8, the zombie's look cheated 25 degrees toward the lens. RE-VOICED
      (Dec 2) its keys were the old film's ABSOLUTE frames 339 / 356 / 388 / 411: every key lay after the shot
      (263-312), so the pan stood frozen on its first key and the zombie never entered the frame (the lead's MUST-FIX).
    FIRST FINISH (the cell director, Dec 11, reviewed): CE06_AIM keyed on the shot's OWN WORDS (C.at, never absolute
      frames): f0 6 / -13 degrees (bearing / pitch), "bed" 15 / -12, "zombie" + 2 46 / -6, "in" 57 / -4, f1 61 / -3,
      at 22 mm f/2.8. THE REVIEW (major): "a smeared swish, not the story's slow pan": 2.64 degrees a frame at its
      fastest = 5.4 % of the frame's width (283-284), over 4 % on 279-288; in the 6-sample previews Mom and the cell's
      corner smeared across half the frame on 279-287, the zombie's head half out of the frame on its word (the bar:
      the Lava Chicken review called a 5.5-8 %/frame pan major, its accepted fix peaks at 4.4 %). Confirmed (the same
      numbers, the previews looked at); the reviewer's tested fix (18 mm, f0 8 / "bed" 16 / "zombie"+3 44 / "in" 52 /
      f1 57) peaks at 2.23 degrees = 3.8 %.
    NOW (the fix pass, Dec 11): 18 mm f/2.0 (CE06_LENS: 58.7 degrees across instead of 49.4, so the same move is a
      smaller part of the frame; f/2.0 keeps the rack from the bed to the zombie readable at the wider lens) and the
      keys spread over 275-298: f0 8 / -13, "bed" 18 / -12, "zombie" + 4 44.5 / -6, "box" 53 / -4.5, f1 57 / -3 (an
      offline search of the cubics, the framing predicted from the probe and checked by it: the whole bed on "bed",
      the zombie's eyes at x 94 % or less on "zombie" and in the safe area by 291, its head inside it from 296, the
      speed rising and falling once). The truck CE06_POS -> CE06_POS1 'smooth' over the shot; the focus on the red
      bed, racked to the zombie on "and" (284) over 10 frames (sharp on it from 294); Mom on CE06_MOM, her head on
      the zombie, with ce07's held tremble (towers.panic seed PANIC_SEED, amount 0.6, no turns: she is in its sight,
      so she trembles as in ce07 and ce08); the zombie in its cell, arms forward with the sway, its look on Mom
      cheated 25 degrees toward the lens. Hero: the zombie. Cost: everything about 18 % smaller than at 22 mm (the
      zombie's head 25 % of the frame's width on the cut instead of 30 %).
    MEASURED (tools/twentyminutes_cell_probe ce06_bed:1, every frame; x / y % of the 540x960 frame):
      the pan: 0.79 degree a frame on 264 (1.3 % of the width), rising to 1.91 (3.3 %) on 284-285, over 3 % on 282-287
        only, never over 3.5 %; 2.0 % on "in" 296, 1.2 % on "box" 298, then a drift of 0.2-0.5 degree a frame to
        the cut (was: 5.4 % at the top, over 4 % on 279-288)
      263  the red bed x 23-53 / y 46-61 (lengthwise from its foot, a white bed at the left), Mom's head x 42-71 /
           y 27-38 beside its pillow end, 46 degrees off the lens (three-quarter, looking right toward the cell), the
           cobblestone plug over the gap behind her shoulder
      275  "bed": the whole red bed in the frame, x 2-36 / y 47-64; Mom x 24-54; Mom leaves the frame at the left
           283-293
      287  "zombie": its head x 81-108 (entering at the right, eyes x 93), its arm in the frame; eyes x 87 on 289,
           x 81 on 291 (in the safe area); the head whole in the safe area from 296
      296  "in": the zombie's head x 58-82 / y 31-43 in its window, the slab over it, the sill under it, the cell's
           torch at the right edge
      312  the head x 48-73 / y 33-45 (tools/twentyminutes_probe heroes: OUT on 263 and 287 by design: the pan starts
           on the bed and Mom and reaches the zombie on its word; inside on 312)
      Mom's head on the zombie: within 1.5 degrees every frame (tools/twentyminutes_probe looks).
      Stills (540x960, 16 samples, + _zones): out/test/twentyminutes_cell_ce06_bed_264 / _275 / _284 / _288 / _291 /
      _299 / _312.png; the fastest frame before and after the fix: out/test/twentyminutes_cell_ce06_pan283_old_vs_new
      .png (now Mom, the bed's corner, the cell and the zombie's head and arm in one frame, the smear gone);
      palette_check 300: stone G/R 0.96, hero zombie x 53-77 / y 32-43, 100 % inside the safe area. Motion: frames
      263-312 of out/test/twentyminutes_cell_motion.mp4 (270x480, 6 samples, through render.py, re-rendered after the
      fix): the bed and Mom, the pan with light motion blur on 281-288 (every frame readable: Mom, the cell's corner,
      the zombie coming in), the zombie in on its word, the window held with the slab, the sill and the torch to the
      cut.
    FINAL QC (Dec 12, the final render's QC, finding 2): the cell's stone-slab roof over the zombie showed black bars
      at every joint, a black band along its lower edge and pairs of black squares (luma 26-32 against 100-105 for the
      stone, 279-312, right above the zombie's face from 287): the roof panes' faces that lie in the plane of the slab's
      sides blocked its light, a black mirror of the glass texture (films/twentyminutes_set.py roof_twins). In this shot
      the five panes are their nudged twins (films/twentyminutes.py ROOF_TWIN_SHOTS); 263-312 re-rendered at final
      quality. MEASURED (final frames, old -> new): the joint at x 77 / y 20 % on 300 luma 26 -> 200 (the glass's light
      frame line over the slab, as the game draws the glass face there), 32 -> 172 on 285; pixels under luma 35 1.7 ->
      0.55 % of the frame on 300 / 312; no 10-px block darker by more than 20 anywhere; the rest of the frame the
      render's noise only (mean difference 0.8 on 263).
    """
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "ce")
    C.put(mom, f0, CE06_MOM, toward=C.zombie_eye)
    # the zombie stares at Mom, its look cheated 25 degrees toward the lens (at Mom itself its face is 94 degrees off
    # the lens: a blank green side; she is out of the frame by the time it is in)
    z = C.zombie(s, "ce", look=_to_lens(C.zombie_eye, mom.eye_point(f0), CE06_POS, 25.0))
    C.on_zombie(mom, f0, until=f1)
    # the held tremble of ce07 (the same seed and amount: she is in the zombie's sight, as there)
    towers.panic(mom, f0, f1, C.zombie_eye, seed=TC.PANIC_SEED, amount=0.6, turns=False)
    st.use(s, mom)
    st.see_through(s, "tower_pod_south")            # the lens stands in the front glass
    keys = [((f0 if w == "f0" else f1 if w == "f1" else C.at(s, w)) + k, b, p) for w, k, b, p in CE06_AIM]
    aim = _aim_empty(s, "aim", CE06_POS, keys, pos1=CE06_POS1, ease="smooth")
    C.cam(s, None, pos=CE06_POS, pos1=CE06_POS1, target=aim, lens=CE06_LENS[0], fstop=CE06_LENS[1], ease="smooth",
          focus=C.fm.beds["mom"]["pos"])
    C.rack(s, z, C.at(s, "and"), frames=10)
    st.hero(s, "zombie", z)
    C.lights(s, "tower")


def ce07_reach(st, s, C, nar):
    """BEAT 7  "The zombie can't reach her."   frames 313-348 (36 f, 1.50 s), sky gold.
    Words: The 315, zombie 317, can't 326, reach 331, her 337. The voice ends on 341 (the pause after the line is
    0.45 s).
    Before: ce06_bed; after: ce08_scared.

    STORY: Tight profile two-shot on a long lens. On the left the zombie's arms reach out of the window and stop in the
    air. One whole empty block further right, Mom's face, straw hat and nose, looking straight at it. Nothing between
    them but air.
    Cast: Mom (farmer villager), zombie. Effects: zombie arm sway (arms raised, aggressive pose), window sill of the
    cell at the frame edge.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the arms swaying (they sway by themselves), Mom's profile
      "reach" 331       the arms stopped in the air, the one empty block of air, her face and nose
    SHARED: none (outside the back glass: tower_pod_north and the roof hidden from the camera).
    NEIGHBOURS: before, ce06_bed (the zombie in its window from inside); after, ce08_scared (the window camera).
    MEASURED (the set builder, still _reach): the green arms out of the window at the left edge, one empty block, Mom
      in profile; the lead's probe of the stub: Mom's head box x 62-89 % (into the icon column).
    THE NOV 26 CODE: CE07_CAM, 65 mm from outside the back glass north-north-west of the pod, a linear push of 0.4
      block; Mom 0.25 south of 'mom' (CE07_MOM: her look at the zombie square to the lens, a true profile), her head on
      the zombie with a held tremble (towers.panic amount 0.6, no turns). Frame-independent: nothing to re-time (the
      push is 0.4 block over 36 frames, 22 % faster than over 44: fine).
    NOW (Dec 11): 60 mm instead of 65 (same position, aim and push): at 65 the arms sat on the left edge of the safe
      area and the back of her hat on its right edge (x 57-82 %); at 60 both have a margin. The zombie's arms stay
      FORWARD (aggro=False) although the story's props say "raised": the game raises a zombie's arms only while it
      is aggressive, i.e. while its attack goal runs, and that goal needs a path to the target or the target in reach
      (MeleeAttackGoal; recalled from the game's code, not re-read for this shot; the Dec 11 review agrees: "the
      ZombieAttackGoal stops at once for a caged zombie"): walled in its cell it is not, and the window camera of
      ce08 / ce23 has them forward too. Hero: Mom.
    MEASURED (tools/twentyminutes_cell_probe ce07_reach): Mom's head x 56-79 / y 37-46 % the whole shot, eyes x 67-68 /
      y 42, 90-92 degrees off the lens (a true profile), on the zombie within 1.5 degrees (tools/twentyminutes_probe
      looks); the arms' box x 1-23 / y 43-48 (the part out of the window, in front of the cell's north wall, x about
      13-23: a small green block, the window's cobblestone around it at x 0-37); about 35 % of the frame's width of
      air and glass between the arm tips and her nose. Stills: out/test/twentyminutes_cell_ce07_reach_318 / _331.png
      (+ _zones); palette_check 331: stone G/R 0.94, robe hue 17, skin s 0.42, hero Mom x 59-72 / y 38-46, 100 %
      inside. Motion: frames 313-348 of out/test/twentyminutes_cell_motion.mp4 (the slow push, the sway and her
      tremble; the dirt staircase's top steps soft in the foreground, the red bed's pillow end under her in the
      caption band: background, nothing essential there).
      KNOWN: the arms are small (0.35 block of them is in the pod, and from any lens north of the cell its north wall
      hides the rest); the story's own picture, kept from the set builder's b07.
    FINAL QC (Dec 12, finding 2): the roof is cut away from this lens but its panes still blocked the slab's light: dark
      joint lines and a dark lower band on the slab at the top left (x 1 / y 33 %: luma 40 against 95-100 on 330). The
      five roof panes are their nudged twins here too (ROOF_TWIN_SHOTS; their camera cutaway keys copied); 313-348
      re-rendered at final quality: 40 -> 120 on 330, no block darker by more than 20.
    """
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "ce")
    C.put(mom, f0, CE07_MOM, toward=C.zombie_eye)
    C.zombie(s, "ce", aggro=False, look=mom)
    C.on_zombie(mom, f0, until=f1)
    towers.panic(mom, f0, f1, C.zombie_eye, seed=TC.PANIC_SEED, amount=0.6, turns=False)    # a held tremble
    C.check_look(mom, f0, C.zombie_eye, until=f1, what="the zombie")
    st.use(s, mom)
    st.see_through(s, "tower_pod_north")            # the lens looks in through the back glass ...
    st.see_through(s, "tower_pod_roof")             # ... and under the roof's edge (its frames ran along her hat)
    C.cam(s, None, focus=mom.head, **CE07_CAM)
    st.hero(s, "mom", mom)
    C.lights(s, "tower")


def ce08_scared(st, s, C, nar):
    """BEAT 8  "It doesn't have to."   frames 349-390 (42 f, 1.75 s), sky gold.
    Words: It 351, doesn't 353, have 358, to 363. The voice ends on 370 (the pause after the line is 0.95 s: the fear,
    then the golem).
    Before: ce07_reach; after: gm09_golem.

    STORY: From beside the zombie cell, looking across the pod. Mom, a cleric and a librarian are backed against the far
    glass, three heads turned toward the lens side, where the zombie's arm is a soft green shape at the frame edge.
    They tremble and turn on the spot. Behind them, through the glass, the empty stone platform. This camera position
    returns for the last two lines.
    Cast: Mom (farmer villager), cleric villager, librarian villager, zombie (foreground, out of focus). Effects:
    villager panic tremble and quick turns, golem platform visible through the glass, empty.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the three already trembling (towers.panic from f0), the arm blur at the left edge
      "have" 358        three faces toward the lens' side, trembling, turning on the spot, heads ON the zombie
      the whole shot    the platform empty behind them (it reads in gm09)
    SHARED: CAMS "window_08" (redefined once here as WINDOW_08: ce23's CAMS "window" position, lens and stop, the set's
      b08w aim turned), THREE (the same three places as gm09 / gm10), the zombie's arms FORWARD (aggro=False: raised
      arms leave this frame).
    NEIGHBOURS: before, ce07_reach; after, gm09_golem (the platform: the golem comes; the three small behind the glass).
    FALLBACK APPLIED: the zombie's arm at the frame edge is had with the lens 0.13 from its right arm: a dark green
      blur down the left edge.
    THE NOV 26 CODE: WINDOW_08 drifting linearly 1.0 -> 2.4 degrees left of b08w; C.pod(THREE, panic=True).
      Frame-independent (the drift is linear over the shot; the panic's turns are the game's own every 9-17 frames).
    NOW (Dec 11): the drift is 0.3 -> 1.3 degrees (1.0 over the 42 frames): with 1.0 -> 2.4 the librarian's head
      reached x 81.9 % on the cut; the three heads span x 10-80 % of the 18 mm frame, so the drift stays small and
      centred. THREE by _pod (C.pod by hand, the same places, facing and seeds) with the panic run PANIC_POST frames
      past the cut: run to the cut, towers.panic turned all three bodies back to face the zombie together on
      386-390 (18-21 degrees each, the panic's one synchronized move, on the cut); now the shot ends inside their own
      random turns (the librarian's last turn 384-387, then all three hold to the cut). Focus on the cleric (the
      middle of the three). Hero: Mom.
    MEASURED (tools/twentyminutes_cell_probe ce08_scared:4): Mom's head x 10-39 / y 39-50 %, the cleric x 46-59, the
      librarian x 65-80, all y 39-50, faces 6-11 degrees off the lens; heads within 2.7 degrees of the zombie
      (tools/twentyminutes_probe looks); the zombie behind the lens (its eyes 0.82 from it), its arm's blur x 0-10 /
      y 42-90. Stills: out/test/twentyminutes_cell_ce08_scared_358 / _380.png (+ _zones): three faces to the lens,
      trembling, the lantern at Mom's feet, the arm's dark green blur at the left edge, the platform's rim and the
      sky through the far glass; palette_check 358: stone G/R 0.99, robe hue 15, hero Mom x 16-35 / y 40-50, 100 %
      inside. Motion: frames 349-390 of out/test/twentyminutes_cell_motion.mp4 (the tremble and quick turns all
      shot; the cut to gm09's platform at 391).
    """
    who = _pod(st, s, C, TC.THREE)                  # C.pod(THREE, panic=True), the panic run past the cut
    C.zombie(s, "ce", aggro=False, look=who["mom"])
    C.cam(s, None, focus=who["cleric"].head, **WINDOW_08)
    st.hero(s, "mom", who["mom"])
    C.lights(s, "tower")


def ce23_afraid(st, s, C, nar):
    """BEAT 23+24  "I'm afraid of the zombie."  "Apparently that" (of: Apparently that counts.)   frames 1058-1114 (57
    f, 2.38 s), sky gold.
    Words: I'm 1060, afraid 1063, of 1070, the 1072, zombie 1073 (the voice to 1083), Apparently 1101, that 1111; the
    cut falls ON "counts" (1115). The music fades under "I'm afraid of the zombie" and is gone on b24's cut (1099):
    "Apparently that" plays dry (films/twentyminutes.py MUSIC).
    Before: gp22_step; after: gm24_counts.

    STORY (beat 23, and beat 24 up to "counts": "Same shot, held"): The camera from beside the zombie cell again. The
    narrator's head snaps round to the lens side. The zombie's arms reach from the window at the foreground edge. He
    trembles on the spot next to Mom: same height, same pose, both staring at it. The two red beds sit side by side
    below them. [24] Same shot, held. (The golem through the glass and the rack focus: the story's own fallback, the
    cut on "counts" to the platform framing, gm24_counts.)
    Cast: grown narrator, Mom (farmer villager), cleric villager, librarian villager, zombie (foreground edge).
    Effects: villager panic tremble, the narrator's matched to Mom's; two red beds side by side; zombie arm sway.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "afraid" 1063   the narrator's head SNAPS round to the lens' side (to the zombie): on f0 it is
                        elsewhere (where he looked in gp22: level, toward the back glass), then on the zombie
      "zombie" 1073     the narrator and Mom side by side, same height, same pose, trembling ALIKE (PANIC_SEED: the
                        same tremble frame for frame), both staring at the zombie just over the lens
      "Apparently" .. "that"   the shot HELD (nothing new: the fear goes on); the cut on "counts" goes to gm24
    OWNED: CAMS "window" (redefined once here as WINDOW; ce08's lens position: one position). SHARED ACROSS SEQUENCES
      (frozen): FOUR (the same four places as gm24), PANIC_SEED; the second bed is in this shot (BED2_FROM). The
      zombie's arms forward (aggro=False).
    NEIGHBOURS: before, gp22_step (the narrator watching Steve break the step, from outside the back glass); after,
      gm24_counts (the platform; the four small behind the glass).
    KNOWN (the set builder): "the two red beds below them" cannot be had from beside the cell: the beds are north of
      the four (behind and to the right of this lens); a red bed shows at the right edge only.
    KNOWN (the review, minor; confirmed with the cell probe on 1073 / 1105, NOT fixable in this file): FOUR crowds the
      punchline two-shot from this lens: the librarian's face (head x 40-56 %, eyes y 46) sits on the same eye line
      between Mom (x 9-49) and the narrator (x 50-74), so three faces read where the story wants two; the narrator
      stands 2.55 from the lens and Mom 2.90, so his head reads a little bigger (their eyes are level: y 44.5 / 45.0);
      the cleric's face sits at the top of the icon column (x 79-96). FOUR is frozen (gm24 sees the same four from the
      platform right after the cut), the lens position is shared with ce08, and Mom's hat brim already touches x 9,
      so neither a re-aim nor a longer lens helps. Sent to the lead (common_requests): librarian_23 onto the window
      lens's line behind the narrator, about (-21.8, 19.47), optionally mom_23 as far from the lens as narrator_23,
      gm24's platform framing checked first.
      THE LEAD (final pass, Dec 11): NOT applied, measured with geo. The two lens lines through the narrator (from
      this window lens and from gm24's PLATFORM) are only about 5 degrees apart, so every spot hidden behind him from
      here stands in front of him from the platform: (-21.8, 19.47) puts the librarian's eyes at x 64.5 % against the
      narrator's 65.7 on gm24 1150 (and (-21.9, 19.2) at 66.9, (-22.3, 19.0) at 67.8), hiding the narrator "among the
      shapes behind the glass" the last line needs; and beat 23's cast is the four. mom_23 nearer the lens would grow
      her and push her hat brim (already at x 9) out of the safe area. FOUR stays.
    THE NOV 26 CODE: WINDOW (the lead's re-aimed CAMS "window") drifting 1.2 degrees left, linear; FOUR by C.pod but
      the narrator by hand (same place, facing and seed) so that his head can start on the back glass
      (NARRATOR_FROM) and come round to the zombie in SNAP = 8 frames from f0: the game's head speed (LookControl,
      10 degrees a tick = 8.3 a frame, for his 69 degrees), not the story's "2-3 frames" (the game's clock does not
      speed up with the voice). Frame-independent: kept as it is (the snap is a game-clock duration from f0).
    NOW (Dec 11): the camera, the places, the seeds and the snap unchanged, verified on the new frames; every panic
      (the three by _pod, the narrator by hand, Mom's and his the same span: still the same tremble frame for frame)
      runs PANIC_POST frames past the cut: run to the cut, towers.panic turned all four bodies back to face the
      zombie together on 1110-1114 (22-25 degrees each, on the cut); now the librarian's last random turn is
      1108-1111 and all four hold to the cut. Focus on the narrator. Heroes: the narrator, Mom.
    MEASURED (tools/twentyminutes_cell_probe ce23_afraid): the narrator's head 68.9 degrees off the zombie on 1058
      (on the back glass), 56 on "I'm" 1060, 37 on 1062, 23 on "afraid" 1063, 11 on 1064, 5 from 1066 (the snap
      lands 3 frames after "afraid"; tools/twentyminutes_probe looks lists the 68.8 of 1058: that is the snap's
      start, not a miss); Mom, the cleric and the librarian within 2.8 degrees all shot. Heads: Mom x 9-50 / y 35-51 %
      (her hat brim at x 8.5-9 on 1064-1101: inside), the narrator x 52-80 on 1058 (head turned) and 50-75 / y 34-50
      after the snap, the librarian between and behind them x 39-56, THE CLERIC AT THE RIGHT EDGE x 78-95 (in the
      icon column: not a hero; FOUR puts him on back_2, frozen), the zombie behind the lens with its arm's blur over
      the left edge (x 0-24, y 46-90). Stills: out/test/twentyminutes_cell_ce23_afraid_1060 / _1065 / _1073 /
      _1105.png (+ _zones): the narrator's face turned toward the back glass on 1060, nearly frontal on 1065, the two
      side by side staring past the lens on 1073 and 1105; palette_check 1073: stone G/R 0.98, robe hue 15, skin s
      0.45, the narrator x 52-73 / y 36-50 and Mom x 12-47 / y 37-50, both 100 % inside. Motion: frames 1058-1114 of
      out/test/twentyminutes_cell_motion.mp4 (the snap 1058-1066, the matched tremble and turns, the hold to the cut
      on "counts").
    """
    f0, f1 = s.frame_start, s.frame_end
    # FOUR unchanged (places, PANIC_SEEDS): _pod for the three, the narrator by hand with the same place, facing and
    # seed, so that his head can come round to the zombie from where it was in gp22; every panic runs PANIC_POST
    # frames past the cut (Mom's and his the same span: the same tremble)
    narr = C.actor("narrator", "ce")
    p = C.P(dict(TC.FOUR)["narrator"])
    narr.place(f0, p, TC.yaw_to(p, C.zombie_eye))      # as C.pod places him
    who = _pod(st, s, C, [w for w in TC.FOUR if w[0] != "narrator"])
    narr.look_at(f0, NARRATOR_FROM, ease=0)        # still on the back glass (gp22: watching the player)
    towers.panic(narr, f0, f1 + PANIC_POST, C.zombie_eye, seed=TC.PANIC_SEEDS["narrator"], look=False)
    narr.track(f0, f1, C.zombie_eye, step=2, ease=SNAP)
    C.check_look(narr, f0 + SNAP, C.zombie_eye, until=f1, what="the zombie")
    st.use(s, narr)
    who["narrator"] = narr
    C.zombie(s, "ce", aggro=False, look=who["mom"])
    C.cam(s, None, focus=narr.head, **WINDOW)
    st.hero(s, "narrator", narr)
    st.hero(s, "mom", who["mom"])
    C.lights(s, "tower")
