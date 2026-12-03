"""Lava Chicken, sequence SLOT: INSIDE the glowing slot, the chicks' own view: the ceiling, the farmer feeding through
the sign row, the farmer at the chest with Gary "back", the "hug", the narrator fed, the gap over its back. Beats 7,
8, 12, 14, 18, 19 (shots sl07_ceiling, sl08_seeds, sl12_back, sl14_hug, sl18_eating, sl19_tall), sky "under". One
function per shot; the contract is in films/lavachicken_common.py (tags "sl...", C.actor, C.cam, C.lights, st.use /
st.hero, C.slot, C.home, C.eat).

STATUS: SHOT (Dec 3, the slot director, after the lead's stubs). Every shot is staged, timed on its words, rendered
and looked at: 540x960 / 16-sample stills with zones out/test/lavachicken_sl_final_<shot>_<frame>(_zones).png, the
palette check on one frame per shot (all pass), and the whole sequence in motion at 270x480 / 9 samples
(out/test/lavachicken_slot_motion.mp4, every frame). Each shot's NOW says what it does, its MEASURED what was measured.
What the lead's plan asked and could not be had is written in the shot (sl12: chicks at the frame's edges on "amazing";
sl14: the narrator in the lower middle; sl18: a long lens). tools/lavachicken_slot_probe.py prints where everybody stands
and lands in the picture per frame.

THE PLACE (engine/chickenfarm.py THE MACHINE, CAMERAS THAT WORK): the slot is one block wide (y -18..-17, the glass on
  its south side at y -19, the stone-brick back wall at y -17), four slabs x -21..-18 (tops z -3.5), the lava's
  underside at z -3.0, half a block over the slabs. Two kinds of camera work in here:
  * from inside the slot's FRONT half at slab height (about 0.45 behind the glass, 0.06 above the slab), looking up
    and OUT through the glass between two sign posts at the farmer in the room: his whole head shows under the lava's
    front edge, the glass's slot-side top bar runs above his head (sl08, sl12, sl14); from the BACK half the lava's
    edge cuts him at the chest (no face). Keep the lens 0.2-0.3 off a window's centre (a seam of two glass blocks:
    a double border bar). Looking out, EAST (the chest end) is on the LEFT: the chicks' own view (story risk 17).
  * from INSIDE THE END WALL's column (C.cam with see=("cooker_end",): the set's b07 / b18 / b19 have it), 18-50 mm
    at z F + 0.66 .. F + 0.74, looking back along the slot: the ceiling straight over the chicks (sl07, sl18); at
    F + 0.95, between a chick's top (F + 0.875) and the lava (F + 1.0), the gap over its back shows (sl19).
  * from inside the slot's BACK half at slab height, west of his face line, at the farmer eating at the chest (sl14:
    the drumstick at his mouth then hides less of his face than from the east end).
  No shot from BEHIND the slot (the back cutaway; story risk 17).
THE SKY "under": the lava's four lights (C.slot(s)) and the room's lantern (C.lights(s, "under")). From inside, the
  lava's underside is the only light over the chicks (level 14: near-white with a touch of warmth; never the module's
  bounce=True: a salmon slab).
THE FARMER (C.actor("farmer", "sl")): the bearded Steve. Seeds: animals.hand_item(p, "wheat_seeds", f0, f1). Feeding:
  C.ck.feed(farmer, chick, frame, camera=s) (raises if the game would not let him reach: from a window anchor every
  chick on the two slabs beside the gap is in reach). The chest: C.ck.take(farmer, frame) (the arm swing ON frame,
  the lid opens 12 frames, the drumstick in his hanging right hand from frame + 14, the lid shut from + 20).
THE EATING (sl14, between the room's rm13 and rm15): lavachicken_common EAT and C.eat: one pose (C.eat_pose), one clock
  (it starts ON "face", 930, in rm13; the last bite 968, the hand empty from 969), the crumbs emitted ONCE.
TAGS: farmer_sl, me_sl, gary_sl, y1_sl, y2_sl. A new twin: sl2, sl3 ... (sl12 and sl14 are not consecutive: rm13 is
  between them, so farmer_sl may be placed again on sl14's first frame without a twin.)
"""
import math

from engine import animals
from engine import shots as SH
from films import lavachicken_common as LC

F = LC.F
SL07_CAM = dict(pos=(-16.88, -17.70, F + 0.72), pos1=(-16.72, -17.70, F + 0.68), lens=22.0, fstop=4.0,
                see=("cooker_end",))   # sl07: 22 mm from inside the end wall's column (the set's b07, 0.2 south),
#                                        drifting BACK 0.16 into the column as it tilts up: the ceiling grows over the
#                                        narrator, whose body then ends at y 64 % (pushing in, it reached y 73 %; from
#                                        0.2 deeper the column's dark floor shows in the frame's bottom corner)
SL07_AIM = ((-21.0, -17.0, F + 0.80), (-21.0, -17.0, F + 1.38))   # sl07: the aim before / after the tilt up
SL08_CAM = dict(pos=(-18.75, -17.55, F + 0.56), pos1=(-18.78, -17.60, F + 0.58), target=(-19.0, -19.4, F + 1.30),
                lens=24.0, fstop=5.6)   # sl08: the set's b08 lens aimed 0.25 lower (his face y 40 %, the seeds in his
#                                         hand above the caption band) with a slow push toward the glass, a little
#                                         WEST (drifting east brought y2's soft body in at the left edge)
SL14_CAM = dict(pos=(-18.60, -17.30, F + 0.58), pos1=(-18.60, -17.36, F + 0.58), target=(-17.55, -20.8, F + 1.5),
                lens=35.0, fstop=2.8)   # sl14: inside slab 3's back half, WEST of his face line (the set's b14 was at
#                                         the east end: the drumstick at his mouth then covered his face)
SL14_ME = (-18.20, -17.82, F + 0.5)   # sl14: the narrator at the glass, east of the lens: a soft yellow block at the left
SL18_CAM = dict(pos=(-16.85, -17.55, F + 0.68), pos1=(-16.92, -17.55, F + 0.68), target=(-19.8, -18.12, F + 0.8),
                lens=18.0, fstop=2.8, see=("cooker_end",))   # sl18: the set's b18 from the end column at 18 mm (20 mm
#                                         could not hold both the narrator inside the safe area and his hand: they are
#                                         41 degrees apart from here), with a slow push
SL18_ME = (-18.55, -17.48, F + 0.5)   # sl18 AND sl19: the narrator on slab 3, on its middle (0.1 further back puts it
#                                       at x 78 %, past the safe area's edge with its body)
SL18_ARRIVE_BEFORE = 4      # sl18: the farmer (pre-rolled, from the ladder) reaches window_2 this many frames before
#                             "eating"; the narrator turns to him from the shot's first frame (TemptGoal: seeds)
SL18_TURN_AFTER = 3         # sl18: frames after "seeds" when the narrator turns back to sl19's yaw (the cut matches)
SL19_YAW = LC.TO_ROOM + math.radians(25.0)   # sl19: turned 25 degrees from the room toward the end column's lens
SL19_CAM = dict(pos=(-16.65, -17.47, F + 0.95), pos1=(-16.73, -17.47, F + 0.95), target=(-18.5, -17.45, F + 0.82),
                lens=50.0, fstop=2.8, see=("cooker_end",))   # sl19: the set's b19 (its proof: from the end column at
#                                         50 mm), raised from F + 0.74 to F + 0.95, INTO the gap between the chick's top
#                                         (F + 0.875) and the lava's underside (F + 1.0): from below the chick's top
#                                         the gap is hidden (its head seems to touch the far ceiling line); from inside
#                                         it the far end shows as a dark sliver between its head and the lava
TILT_FRAMES = 22            # sl07: the tilt up from "glows" (the story: "a slow tilt up")
SL07_ME_SQUARE = 2          # sl07: the narrator turns square to the lens from this frame of the shot ("Our ...")
SL07_Y1_WALK, SL07_Y1_SPEED = 436, 1.2    # sl07: y1 toddles from slab 2's back to its glass (sl08: at the glass)
SL07_Y2_TURN = 486          # sl07: y2 turns from the lens to the room (the farmer is coming: sl08)
SL08_WALK_BEFORE = 27       # sl08: his walk from the ladder foot starts this many frames before "farmer" (pre-rolled:
#                             he reaches window_2 ON "farmer")
SL08_LOOK_US = 9            # sl08: frames after each swing when he looks down at the chick beside the lens
SL08_GARY_SPEED = 2.4       # sl08: Gary's walk back to slab 1 after the second feed (behind the lens, unseen)
SL12_TAKE_AT = 0            # sl12: the take's arm swing on this frame of the shot (the dip's black: the lid rises
#                             781-793 as the picture comes back, the drumstick in his hand ON "back")
SL12_CLOSE_AFTER = 2        # sl12: the lid starts to shut this many frames after "back" (shut 12 frames later)
SL12_CAM_POS = dict(pos=(-17.70, -17.62, F + 0.58), pos1=(-17.66, -17.62, F + 0.60))   # sl12: inside slab 4's front
#                             half, 0.3 west of the set's b12 (whose left 40 % was the room's east wall, a blur)
SL12_HAND_ABOVE = 0.20      # sl12: the tilt lands this far above the drumstick (the drumstick in the middle at y 50-57 %,
#                             his face above it; 0.30 put its lower edge on the caption band, y 62 %)
SL12_AIM_X = -0.12          # sl12: ... and this far west of it (his face, east of it, in the frame)
SL12_DRIFT_DOWN = 0.08      # sl12: the aim drifts down this much from "Smaller" to the cut (life; onto the drumstick)
SL12_LOOK_US = (-17.62, -18.2, F + 0.55)          # sl12: where he looks from "back": up at the slot, at the lens
SL12_SNIFF_BEFORE = 3       # sl12: he lowers his eyes to rm13's first look this many frames before "He"
SL12_TURN_AFTER, SL12_TURN_FRAMES = 2, 12        # sl12: he turns to rm13's EAT yaw from "amazing" + 2
SL12_LOOK_DRUMSTICK = (-17.85, -20.55, F + 0.95)  # sl12: rm13's first look_at, held to the cut (continuity;
#                                                   it is 0.5 west of the drumstick: common_requests)
SL12_LENS = 35.0            # sl12: not the set's 24 mm: at 3.2 blocks the drumstick is about 16 % of the width (24 mm:
#                             a dark lump of about 10 %, which the checks found does not carry "Smaller. Tan.")


def _pchip(xs, ys, x):
    """Monotone cubic (Fritsch-Carlson) through (xs, ys) at x: no overshoot between keys; a key between two equal
    neighbours is a rest (slope 0), so a stretch of equal keys holds and a move between two holds eases from rest
    to rest."""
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


def _keyed_empty(s, what, keys):
    """An empty "sl_<what>_<shot>" keyed on every frame of shot s (and one past its end) along keys = [(frame,
    point)] (each coordinate a monotone cubic through them): an aim or focus target that moves on its own clock
    (engine.shots follows an object target; its move has one ease for position and aim together). Never
    rendered (an empty has no geometry)."""
    import bpy
    ob = bpy.data.objects.new("sl_%s_%s" % (what, s.name), None)
    s.film.collection.objects.link(ob)
    fr = [k[0] for k in keys]
    for f in range(s.frame_start, s.frame_end + 2):
        ob.location = [_pchip(fr, [k[1][i] for k in keys], f) for i in range(3)]
        ob.keyframe_insert("location", frame=f)
    SH._linearize(ob)
    return ob


def sl07_ceiling(st, s, C, nar):
    """BEAT 7  "Our ceiling is orange. It glows. It's always warm."   frames 418-500 (83 f, 3.46 s), sky under.
    Words: Our 420, ceiling 422, is 429, orange 432, It 451, glows 453, It's 472, always 475, warm 482 (to about 488).
    The pause after it is 0.5 s.

    STORY: About 2.7 s. Inside the gap with the chicks: the lens just above the slab in the end wall's column
    (cooker_end cutaway, 20 mm, as out/test/chickenfarm_below.png), looking back along the slot: the underside of the
    lava fills the top half of the frame and glows; it is the only light in the slot (the game's block light at level
    14: near-white with a touch of warmth; the chicks' yellow tops bright, the smooth stone neutral grey). On 'glows' a
    slow tilt up until the ceiling fills 55-60 % of the frame, no more. 'It's always warm': hold on the narrator
    under it, within 1 block of the lens, its eyes at y 50-58 % (above the caption band at 62-72 %).
    Cast: the narrator, two more yellow chicks. Effects: the lava's bottom face, the down light, the slow tilt up.

    MUST BE SEEN, ON WHICH WORD
      "ceiling" 422 .. "orange" 432   the underside filling the top half, glowing
      "glows" 453     the tilt up starts (to 55-60 % of the frame, no more)
      "warm" 482      the narrator within a block of the lens, its eyes at y 50-58 %, never in the caption band
    SHARED: BORDER["nu06_kids|sl07_ceiling"] (C.border places the four chicks on 418 where nu06 left them: the
      narrator right in front of the lens at (-17.65, -17.55) turned toward it, y1 at slab 2's back, y2 at slab 3's
      front, Gary far at slab 1's back; inside the shot they may move). NEIGHBOURS: before, nu06_kids (the room);
      after, sl08_seeds (inside the slot's front half: the farmer).
    MEASURED (the set builder: out/test/lavachicken_set_b07_ceiling_start.png, _end.png): 20 mm from the end wall's
      column (lens 0.1 into it, so the frame's bottom sees the slab, not the column's dark floor), the narrator within a
      block, the underside over half the frame at the start, more after the tilt.
    NOW: 22 mm f/4 from inside the end wall's column (SL07_CAM: the set's b07, 0.2 south), drifting back 0.16 into the
      column over the whole shot (linear: moving on frame 1) while the aim (a keyed empty) holds low and tilts up from
      "glows" 453 over TILT_FRAMES (22, rest to rest) to F + 1.38: the ceiling grows from the top 40 % to about half
      the frame in the middle and two thirds at the sides. The four chicks on BORDER on 418; the narrator squares up
      to the lens from 420 ("Our ...") and holds on it; y1 toddles to slab 2's glass from 436 (sl08 has it there), y2
      turns to the room on 486 (the farmer is coming: sl08). Gary stands far at slab 1's back, behind the narrator.
    MEASURED (out/test/lavachicken_sl_final_sl07_ceiling_425.png, _482, _500 (+_zones); geo; palette): the narrator 0.72
      from the lens on 418 (face 204 px, eyes y 48 %), 0.85 on "warm" 482 (173 px, eyes x 50 / y 56 %, its body y
      44-65 %); palette 482 / 488 / 500: stone 0.97, hero 76 / 75 / 79 % inside the safe area (its feet under the
      caption band: a foreground chick; pushing in, as the stub did, its body reached y 73 %: 58 %, FAIL). Gary is
      hidden by the narrator (geo: blocked by me_sl), y2 at x 26 %, y1 behind y2. The frame's bottom stays on the
      slab (from x -16.65 the column's dark floor showed in its bottom corner).
    """
    f0, f1 = s.frame_start, s.frame_end
    glows, warm = C.at(s, "glows"), C.at(s, "warm")
    kids = C.border(s, "sl")       # BORDER nu06 | sl07: the narrator right in front of the lens, Gary far at slab 1
    me = kids["me"]
    lens = SL07_CAM["pos"]
    me.face(f0 + SL07_ME_SQUARE, (lens[0], lens[1], F + 0.5), ease=10)   # "Our ...": it squares up to us
    y1 = kids["y1"]                                                 # to the glass of slab 2 (sl08 finds it there)
    y1.walk(SL07_Y1_WALK, [tuple(y1.pos_at(SL07_Y1_WALK)), C.P("cooker_chick_2_front")], speed=SL07_Y1_SPEED)
    kids["y2"].turn(SL07_Y2_TURN, LC.TO_ROOM + 0.3, ease=12)       # y2 turns to the room: the farmer is coming
    C.slot(s)
    aim = _keyed_empty(s, "aim", [(f0, SL07_AIM[0]), (glows, SL07_AIM[0]),
                                  (min(f1, glows + TILT_FRAMES), SL07_AIM[1]), (f1 + 1, SL07_AIM[1])])
    C.cam(s, None, **dict(SL07_CAM, target=aim, focus=me.head), ease="linear")
    st.hero(s, "me", me)
    C.lights(s, "under")


def sl08_seeds(st, s, C, nar):
    """BEAT 8  "The farmer throws us seeds every morning. He says they help us grow up faster."   frames 501-588
    (88 f, 3.67 s), sky under. Words: The 503, farmer 504, throws 511, us 518, seeds 520, every 528, morning 534, He
    549, says 551, they 556, help 558, us 562, grow 565, up 569, faster 572 (to about 581). The pause after it is 0.4 s.

    STORY: About 3.8 s. Morning in the basement (there is no sky down here: morning is when the farmer comes down the
    ladder). The chicks' view from INSIDE the slot: the lens in the slot's FRONT half at slab height (about 0.45 behind
    the glass, 0.06 above the slab), 24 mm f/5.6, a quarter block off the window's centre, looking up and out through
    the glass between two sign posts (proved: out/test/chickenfarm_feed.png). Steve steps off the ladder with wheat
    seeds in his right hand and comes to the window; the chicks hurry past the lens to the glass toward him (TemptGoal:
    chickens follow a player holding seeds), out of the tall frame at its sides. His bearded face, lit orange by the
    lava's front face, looks down at them through the glass (face at y 38-55 %; the glass's top bar runs above his
    head, under the lava's front edge, which fills the top third). He leans over the glass and his right arm swings
    down past the sign posts, twice ('throws' is the chick's word for it): he feeds Gary, at the back of the slot
    behind the lens. On 'faster' the second swing. Gary's sparkles rise behind the lens, into the ceiling.
    Cast: the farmer, the narrator, Gary, two yellow chicks. Effects: wheat seeds held, two use swings (ck.feed with
    its reach check), chicks drawn to the glass, the lava's front face as his key light.

    MUST BE SEEN, ON WHICH WORD
      frame 501       already moving: he walks in from the ladder (pre-rolled: he is in no shot before)
      "farmer" 504    his bearded face whole under the lava's edge, y 38-55 %
      "throws" 511    the first swing down past the sign posts (feed)
      "faster" 572    the second swing
    SHARED: PLACES "window_2" (the gap between signs 2 and 3: chicks on slabs 2 and 3 are in reach), path
      C.v.paths["lc_ladder_to_window"]; BORDER["sl08_seeds|ga09_touch"] for the chicks SEEN on the last frame (588):
      y1 / y2 at the glass of slabs 2 and 3, the narrator at slab 4's front (it turns to BORDER's yaw from "faster"
      + 4). Gary (fed at slab 2's back, behind the lens, unseen) walks back toward slab 1 after the second feed (the
      stub's walk is slow: he is at (-19.75, -17.29) on 588, still behind the lens; ga09 places him on slab 1).
      NEIGHBOURS: before, sl07_ceiling; after, ga09_touch (the room, chick height).
    RISKS: story 1 (sparkles: most are inside the lava, about 3 in 10 show their lower tips: keep them), 13 (his face
      behind the sign boards: stage it in the gap between two posts, under the boards; check the tangents).
    MEASURED (the set builder: out/test/lavachicken_set_b08_feed.png, _zones): the bearded face under the lava's edge
      at x 50 / y 48, seeds, the arm swing; a sign post at the left. Shirt hue 175, trousers min 67, stone 0.94: ok.
    NOW: the set's b08 lens (SL08_CAM) aimed 0.25 lower than the set's (his face y 28-46 %, the seeds in his hand
      y 55-62 %, above the caption band), a slow push toward the glass and a little WEST, focus on his head, f/5.6. The
      farmer (pre-rolled: farmer_sl is in no shot before) walks lc_ladder_to_window from 477 and reaches window_2 ON
      "farmer" 504, turning to the glass, his eyes on Gary; the feed swing on "throws" 511 (the arm and the green seeds
      cross his face 513-517); from 520 he looks down at us (y2, beside the lens), nods on "says", looks back at Gary
      for the second swing on "faster" 572 (575-578) and down at us again to the cut. The chicks stand where ga09
      finds them (BORDER) from the first frame: y1 / y2 at the glass of slabs 2 and 3 (out of the frame at its
      sides), the narrator at slab 4's front, turning to BORDER's yaw from 576; Gary (fed at slab 2's back, behind the
      lens) walks back toward slab 1 from 574, unseen. No chick is in the frame: the farmer IS the shot, seen by them.
    MEASURED (out/test/lavachicken_sl_final_sl08_seeds_504.png, _515, _576 (+_zones); palette 511): on "farmer" his
      eyes x 50 / y 41 %, 2.14 from the lens, the beard and both eyes under the lava's edge and the glass's top bar;
      palette 511: hero farmer x 35-67 / y 28-46 % (100 % inside), shirt hue 175, trousers min 68, planks 0.60, stone
      0.97. The stub's drift EAST brought y2's soft yellow body in at the top left by 572; drifting west keeps it out.
    """
    f0, f1 = s.frame_start, s.frame_end
    throws, faster = C.at(s, "throws"), C.at(s, "faster")
    me = C.actor("farmer", "sl")
    end = LC.BORDER["sl08_seeds|ga09_touch"]        # y1, y2 and the narrator already where ga09 finds them
    kids = C.home(s, "sl", gary=("cooker_chick_2_back", LC.TO_ROOM), y1=end["y1"], y2=end["y2"],
                  me=(end["me"][0], LC.TO_ROOM - 0.3))
    gary, lens_kid = kids["gary"], kids["y2"]       # y2 stands at the glass right beside the lens (out of frame)
    kids["me"].turn(faster + 4, end["me"][1])                     # ... and turned as ga09 needs it by the cut
    path = list(C.v.paths["lc_ladder_to_window"])
    win = C.P("window_2")
    fs = C.at(s, "farmer") - SL08_WALK_BEFORE                       # pre-rolled: walking on frame 1
    me.place(fs, path[0], LC.yaw_to(path[0], path[1]))
    animals.hand_item(me, "wheat_seeds", fs, f1 + 1)
    arrive = me.walk(fs, path + [win])                             # from the ladder's foot (path[0])
    C.memo["sl_walk_frames"] = arrive - fs                         # sl18 walks the same path
    me.turn(arrive, C.yaw("window_2"), ease=6)

    def at_kid(c, f):
        p = c.pos_at(f)
        return (p[0], p[1], F + 0.7)

    me.look_at(arrive - 4, at_kid(gary, throws), ease=6)          # his eyes on Gary before the first swing
    me.look_at(throws + SL08_LOOK_US, at_kid(lens_kid, throws + 20), ease=8)   # "throws US seeds": down at us
    me.nod(C.at(s, "says") + 1)                                    # "He SAYS ..."
    me.look_at(faster - 9, at_kid(gary, faster), ease=6)          # back to Gary for the second swing
    me.look_at(faster + SL08_LOOK_US, at_kid(lens_kid, f1), ease=8)   # and down at us again to the cut
    st.use(s, me)
    C.slot(s)
    C.ck.feed(me, gary, throws, camera=s)
    C.ck.feed(me, gary, faster, camera=s, seed=1)
    # Gary goes back to slab 1 after the second feed (behind the lens, unseen): where BORDER puts him for ga09
    home, yaw = C.border_spots(s, side="last")["gary"]
    g0 = gary.pos_at(faster + 2)
    back = gary.walk(faster + 2, [tuple(g0), home], speed=SL08_GARY_SPEED)
    gary.turn(back, yaw)
    C.cam(s, None, **dict(SL08_CAM, focus=me.head))
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def sl12_back(st, s, C, nar):
    """BEAT 12  "Then he was back. Smaller. Tan. He smelled amazing."   frames 781-870 (90 f, 3.75 s, the film's
    longest shot), sky under; the encoder dips to black ON 781 (out 4, hold 1, back 4: fading 777-780, black 781-782,
    up again by 786: the night between the poof and this morning). The music's next loop starts here (32.81 s).
    Words: Then 783, he 786, was 788, back 790, Smaller 807, Tan 825, He 843, smelled 845, amazing 851 (to about 859).
    The pause after it is 0.45 s.

    STORY: About 2.8 s. The next morning, the chicks' view from INSIDE the slot at its east end, low, in the slot's
    front half (beat 8's lens position: the glass's slot-side top bar then runs above his head), looking out and up
    through the glass and between the sign posts: Steve, at the chest set into the floor in front of the slot, opens
    its lid (12 frames) and takes out a cooked chicken (Cooker.take()); on 'Smaller. Tan.' it hangs in his right hand
    (a third-person player does not hold an item up), the tan drumstick sharp, lit orange, his face soft above it (rack
    focus from the glass to the drumstick). 'He smelled amazing': the chicks crowd the glass, soft at the frame's
    edges. The sign above the chest shows only its blank back from here. From inside the slot looking out, east (the
    chest end) is on the LEFT. Proved: out/test/chickenfarm_v_take.png.
    Cast: the farmer, the narrator, two yellow chicks. Effects: the chest's lid (take), cooked_chicken in the hanging
    right hand, rack focus from the glass to the drumstick.

    MUST BE SEEN, ON WHICH WORD (sharpened by the lead after the checks: the beat works only if the drumstick
    carries "Smaller. Tan."; over a fade from black "Then he was back" can otherwise read as the FARMER coming back)
      781-786         black (the dip), the picture back by 786: he is at the chest already
      "back" 790      the lid rising (the take's swing in the black, 782; the lid 782-794)
      by "Smaller" 807  the lid SHUT again (an open lid seen from the slot is a flat white slab at his feet, in the
                      caption band: the checks ray-cast it to cooker_chest_lid; keep it shut or out of the frame)
      "Smaller" 807 .. ~834   the drumstick in his hanging right hand is the SUBJECT: in the middle of the frame, sharp
                      (the rack lands ON "Smaller"), lit orange, as big as the lens allows (about 16 % of the width at 35
                      mm); his face may stay in the frame above it (it is the same distance from the lens: no focus
                      separates them; frame or move to favour the drumstick)
      "amazing" 851   the chicks at the glass, soft at the frame's edges
    SHARED: PLACES "chest_stand" (facing the chest and the slot), the chest (C.ck.chest via C.slot). NEIGHBOURS:
      before, ga11_poof (the poof, then the dip); after, rm13_face (the room: he looks at the drumstick, lifts it on
      "face"; his yaw there is the chest stand's turned EAT_TURN west).
    RISKS: story 2 (the cooked chicken never lies at the chicks' feet: 'back' is the chest; fallback if this reads
      weakly: open on the drumstick in the open chest from above before he lifts it).
    MEASURED (the set builder: out/test/lavachicken_set_b12_take.png, _zones): the v_take camera, 24 mm f/4 from
      (-17.22, -17.58, F + 0.58) aimed at (-17.38, -20.6, F + 1.15): the drumstick in his hanging hand, his face x 54 /
      y 42, the ladder and the room's back wall behind him. Stone 0.96, shirt 175: ok.
    THE CHECKS (Dec 3, old stub at 24 mm): on "Smaller" the face was sharp and the drumstick a dark-brown lump 2.83
      blocks off at x 38 %, the lid still open (a white block at x 66 / y 68 %). Confirmed (the old 792 still).
    NOW: the take in the dip's black (C.ck.take ON 781, hold_at "back", close_at "back" + 2: the lid rises 781-793,
      the drumstick is in his hanging right hand ON "back", the lid is shut from 803, asserted before "Smaller"); 35 mm
      f/2 inside slab 4's front half (SL12_CAM_POS, 0.3 west of the set's b12, a slight drift); the aim is a keyed
      empty: on his face to "back", tilting down to SL12_HAND_ABOVE over the drumstick, landing ON "Smaller" 807 with
      the rack (his head -> the held item, focus_land 807), then drifting down SL12_DRIFT_DOWN to the cut. He looks up
      at the slot (at us) from 792; on the second "He" (843) he lowers his eyes to rm13's first look, and from
      "amazing" + 2 turns his body into rm13's EAT yaw over 12 frames: his pose on 870 is rm13's on 871. heroes: the
      drumstick (t["item"]) and the farmer. FALLBACK (story risk 2, kept): an insert of the drumstick in the open
      chest from above before he lifts it. A split at b12b ("Smaller", the checks' offer) is not possible: "Then he
      was back." alone is 781-804, 24 frames = 1.0 s, under MIN_SHOT.
    MEASURED (out/test/lavachicken_sl_final_sl12_back_790.png, _807, _830, _852 (+_zones); geo; probe; palette 807): on
      "Smaller" and "Tan" the drumstick x 34-55 / y 54-60 % (100 % inside the safe area), sharp (the rack lands on
      807), his face x 52-80 / y 28-44 %, 142 px, both eyes to the lens (1 degree off); the lid -89 degrees on 790 (a
      white edge at his feet, y 83-87 %, under the caption band), shut (0) from 803; palette 807: stone 0.94, shirt 175,
      trousers 42, planks 0.61. On 790-800 the drumstick is still in the caption band (y 62-70 %) until the tilt lifts
      it. NOT HAD: "the chicks crowd the glass, soft at the frame's edges" on "amazing": at 35 mm the frame is 32
      degrees wide and a chick at the glass is 0.2 from the lens: it covers the whole frame or nothing (geo: the
      narrator at (-17.5, -17.22) projects behind the lens); no chick is in this shot's frame. The cut to rm13
      (scratch probe of the built scene): on 870 | 871 his body yaw -154.2 and head yaw -125.5 / pitch 35.0 degrees on
      both instances (farmer_sl, farmer_rm): nothing moves at the cut.
    """
    f0, f1 = s.frame_start, s.frame_end
    back, smaller, amazing = C.at(s, "back"), C.at(s, "Smaller"), C.at(s, "amazing")
    me = C.actor("farmer", "sl")
    kids = C.home(s, "sl", who=("y1", "me"), y1=("cooker_chick_3_front", LC.TO_ROOM + 0.3),
                  me=("cooker_chick_4_back", LC.TO_ROOM - 0.2))
    C.put(me, f0, "chest_stand")
    me.look_at(f0, (-17.5, -20.0, F - 0.2), ease=0)                 # down at the chest he opens
    # the swing in the dip's black (the shot's first frame): the lid rises over 12 frames, the drumstick is in his
    # hanging right hand ON "back" and the lid is SHUT again by "Smaller" (an open lid seen from the slot is a white
    # slab: the checks measured it on the old stub, whose lid was still open on "Smaller")
    t = C.ck.take(me, f0 + SL12_TAKE_AT, hold_at=back, close_at=back + SL12_CLOSE_AFTER)
    assert t["shut"] <= smaller, (t, smaller)
    me.look_at(back + 2, SL12_LOOK_US, ease=8)                     # he looks up at the slot: at us
    # "HE smelled amazing" (843; the first "he" is 786): he lowers his eyes to rm13's first look (SL12_LOOK_DRUMSTICK,
    # the room's (-17.85, -20.55, F + 0.95)) and on "amazing" turns his body into rm13's EAT yaw under it: the cut to
    # rm13 then changes nothing in his pose
    he = C.at(s, "He", 1)
    me.look_at(he - SL12_SNIFF_BEFORE, SL12_LOOK_DRUMSTICK, ease=10)
    eat_yaw = C.yaw(LC.EAT["place"]) + LC.EAT["turn"]               # "He smelled amazing": he turns to rm13's pose
    me.turn(amazing + SL12_TURN_AFTER, eat_yaw, ease=SL12_TURN_FRAMES)
    # re-aimed after the turn's key (look_at keys the head relative to the body yaw at its end frame): on the cut his
    # head is on SL12_LOOK_DRUMSTICK in the EAT yaw, exactly as rm13's look_at(f0, ..., ease=0) puts it on 871
    me.look_at(amazing + SL12_TURN_AFTER + 2, SL12_LOOK_DRUMSTICK, ease=SL12_TURN_FRAMES - 2)
    st.use(s, me)
    C.slot(s)
    hand = tuple(me.item_point("right", smaller))
    eye = tuple(me.eye_point(f0))
    # the aim: on his face as the picture comes back ("Then he was back": the open lid stays under the frame),
    # tilting down from "back" to between his face and the drumstick, landing ON "Smaller" (the rack lands there
    # too); then a slow drift down onto the drumstick to the cut
    a0 = (eye[0] + 0.05, eye[1], eye[2] - 0.12)
    a1 = (hand[0] + SL12_AIM_X, hand[1], hand[2] + SL12_HAND_ABOVE)
    a2 = (a1[0], a1[1], a1[2] - SL12_DRIFT_DOWN)
    aim = _keyed_empty(s, "aim", [(f0, a0), (back, a0), (smaller, a1), (f1 + 1, a2)])
    C.cam(s, None, **dict(SL12_CAM_POS, target=aim, focus=me.head, focus1=t["item"], focus_land=smaller,
                          rack_s=0.4, lens=SL12_LENS, fstop=2.0), ease="linear")
    st.hero(s, "drumstick", t["item"])
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def sl14_hug(st, s, C, nar):
    """BEAT 14  "I think that's a hug."   frames 948-979 (32 f, 1.33 s), sky under. In the middle of THE EATING: it
    started ON "face" (930, rm13); crumbs every 4 ticks (about 4.8 frames) fall through this shot (from 946); the last
    bite (16 crumbs) at 968, 6 frames after "hug" begins (962); the hand empty from 969. The crumbs are world particles
    emitted ONCE (C.eat, by rm13): they cross the cuts rm13 | sl14 | rm15 (films/lavachicken.py NO_TIME_JUMP).
    Words: I 950, think 952, that's 956, a 961, hug 962 (to about 968). The pause after it is 0.5 s.

    STORY: About 1.8 s. Tighter, from the narrator's side: back inside the slot at its east end (beat 12's position,
    35-40 mm), over the soft yellow narrator in the lower middle of the frame (y 45-60 %, its back to the lens, looking
    up; not at the bottom edge, which the Reels name and description cover), up through the glass at his bearded face
    with the drumstick at his mouth in the upper half, eating: the crumbs fall every 4 ticks from the cut on, and the
    last bite (16 crumbs) lands about 1.2 s into this shot, on or just after 'hug'. Hold.
    Cast: the farmer, the narrator. Effects: eating continues, crumbs, the foreground narrator out of focus.

    MUST BE SEEN, ON WHICH WORD
      frame 948       he is eating (the hand at his mouth, the bob in phase with rm13: C.eat does it), crumbs falling
      "hug" 962 .. 968   the last bite: 16 crumbs, then his hand empty (969)
    SHARED: EAT (C.eat_pose(farmer, f0): the chest stand turned EAT_TURN west, his head on EAT_LOOK until the last bite;
      C.eat(farmer, s) keys the gesture in phase; the drumstick in his hand from f0: farmer.hold("cooked_chicken",
      frame=f0)). NEIGHBOURS: before, rm13_face (the room: the eating starts on "face"); after, rm15_inside (the room,
      on rm13's axis: his hand empty, the tilt to his stomach).
    FIXED BY THE LEAD (Dec 3, the checks): C.eat's mid-bite keying (_eat_from) used to drop the arm from the mouth to
      the side in ONE frame, 3 frames after "hug" and 3 before the last bite. Now its rise is pre-rolled in the 4
      hidden frames before the cut (farmer_sl is not in rm13) and its return eases over 4 frames like rm13's: probed,
      farmer_sl's arm equals farmer_rm's on every frame from 948 to the end (0.0000 rad difference); the hand comes
      down 965-968 and is empty from 969.
    THE LEAD'S STUB STILL (out/test/lavachicken_scout_sl14_hug_955.png, EAT pose): the narrator a big soft yellow
      block over the left third (0.78 from the lens), the farmer at x 60-75 %, his face 25 degrees off the lens (geo),
      the drumstick at his mouth, crumbs falling; his head is small and near the top under the lava's edge: the
      director's framing.
    MEASURED / FALLBACK CHOSEN (the set builder: out/test/lavachicken_set_b14_eat.png, _zones): the story's picture
      (the narrator in the lower middle, his face above) cannot be had: from inside the slot the lava's front edge
      (z -3.0 at y -18) and the chick's head (top z -3.125, 0.4-0.8 from the lens) leave a window of about 4 degrees
      between them for his face; with the chick between lens and face it covers the face. The set's b14: 35 mm f/2.8
      inside the slot's BACK half at the east end, lens 0.1 above the slab: he eats at x 50 / y 46 under the lava edge
      (his face 24 % of the width), the narrator a soft yellow block in the LEFT third. (The set's still had him at
      the chest stand's yaw; the film's EAT pose turns him EAT_TURN west: re-check his face from here.)
    NOW: 35 mm f/2.8 inside slab 3's BACK half, WEST of his face line (SL14_CAM; a slow push 0.06 toward the glass);
      the farmer in the EAT pose (C.eat_pose), the drumstick in his hand from 948, C.eat (in phase with rm13: the bob,
      the crumbs, the last bite 968, the hand empty from 969); the narrator a soft yellow block at the glass on the
      LEFT (SL14_ME, 0.5-0.7 from the lens), its back to the lens, turned to him.
    MEASURED (out/test/lavachicken_sl_final_sl14_hug_958.png, _972 (+_zones); geo; palette 962): his face 124 px at
      x 36-61 / y 39-53 %, 6 degrees off the lens (from the set's east-end lens it was 25 degrees, with the drumstick
      across the middle of his face and the narrator over half the frame); while he eats (948-964) his raised right
      arm and the drumstick still cover the frame-left half of his face (his hair, his left eye, the beard and the
      drumstick read); from 966 the hand comes down and 969-979 his whole bearded face is clear with the 16 crumbs
      falling; the narrator x 0-22 %, soft; palette 962: hero farmer x 37-60 / y 39-50 % (100 % inside), stone 0.93,
      shirt 175, trousers 51. The cuts rm13 | sl14 | rm15: body yaw -154.2, head yaw -156.0 / pitch 7.6 degrees on
      947 | 948 and 979 | 980 (both instances).
    """
    f0 = s.frame_start
    me = C.actor("farmer", "sl")
    C.eat_pose(me, f0)
    me.hold("cooked_chicken", frame=f0)
    C.eat(me, s)
    kid = C.home(s, "sl", who=("me",), me=(SL14_ME, LC.yaw_to(SL14_ME, C.P(LC.EAT["place"]))))["me"]
    st.use(s, me)
    C.slot(s)
    C.cam(s, None, **dict(SL14_CAM, focus=me.head))
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def sl18_eating(st, s, C, nar):
    """BEAT 18  "I've been eating all my seeds."   frames 1141-1176 (36 f, 1.50 s), sky under.
    Words: I've 1143, been 1144, eating 1147, all 1153, my 1157, seeds 1160 (to about 1169). The pause after it is
    0.4 s.

    STORY: About 1.8 s. Back in the slot, from the end wall's column at chick height (cooker_end cutaway, 50-60 mm): the
    narrator in the foreground at the back of slab 3, its back half to the lens, now the chick at the back where the
    farmer's hand reaches; beyond it, through the glass on the left of the frame, Steve's hand with seeds swings down
    past the sign posts, out of focus. It is the narrator's turn to be fed: most of its green sparkles vanish into the
    ceiling, and the lower tip of a glint may show under it for a few frames (about 3 in 10 do; the game shows that
    too: keep it). (No sunrise between beats 17 and 18: risk 7.)
    Cast: the narrator, the farmer (his hand, the seeds). Effects: wheat seeds held, arm swing, the narrator fed.

    MUST BE SEEN, ON WHICH WORD
      frame 1141      the narrator at the back of slab 3, already moving (a slow push; the chick turning a little)
      "eating" 1147   the swing with the seeds past the sign posts (soft), the narrator fed (feed)
      "seeds" 1160    sparkle tips may show under the ceiling over it
    SHARED: PLACES "window_2" (the farmer; slab 3 is in reach). NEIGHBOURS: before, rm17_sign (the insert, the room);
      after, sl19_tall (the same column: the gap over its back).
    RISKS: story 1 (sparkles), 7 (no sunrise).
    MEASURED (the set builder: out/test/lavachicken_set_b18_seeds.png, _zones): PARTLY: 20 mm from the end column, the
      narrator on slab 3 at x 78 / y 48 with its back half to the lens; the farmer's arm and seeds soft at the left edge
      (his hand at x 6 %, outside the safe area). A 50-60 mm lens cannot hold the window from the end column (the
      window is 30-40 degrees off the slot's axis there). The director decides: the story's 50-60 mm with only the
      narrator and the sparkle (the hand off frame), or this 20 mm with the hand at the edge.
    NOW: 18 mm f/2.8 from inside the end wall's column (SL18_CAM: the set's b18 aim at 18 mm, a slow push 0.07): the
      narrator on slab 3 (SL18_ME, on its middle) placed turned toward the lens, turning to the farmer from 1142
      (TemptGoal: seeds), fed ON "eating" 1147 (C.ck.feed from window_2: the swing; the sparkles from 1148, most of
      them inside the lava), turning back to sl19's yaw from "seeds" + 3 (done by 1173: the cut to sl19 matches); the
      farmer pre-rolled down sl08's path (farmer_sl is not in rm17), at window_2 by "eating" - 4, at the left edge,
      his eyes on the narrator.
    MEASURED (out/test/lavachicken_sl_final_sl18_eating_1151.png, _1162 (+_zones); geo; palette 1153): the narrator x
      61-80 / y 45-54 % (75 px), sharp; the farmer's head x -15..17 % (his eyes on the left edge), the seeds of the
      swing x 3-16 % (1150-1153); a sparkle's tip under the ceiling at x 86 % from 1151; palette 1153: hero me 100 %
      inside, stone 0.97, trousers 56. At 20 mm the narrator and his hand are 41 degrees apart from this column: the
      narrator at x 78 % with its body past 82 % (the stub); the story's 50-60 mm cannot hold the hand at all.
    """
    f0, f1 = s.frame_start, s.frame_end
    eating, seeds = C.at(s, "eating"), C.at(s, "seeds")
    # the narrator: on slab 3, at first turned toward the end column, turning to the farmer from the first frame
    # (TemptGoal: a chicken looks at a player holding seeds), fed on "eating", back to sl19's yaw after "seeds"
    kid = C.home(s, "sl", who=("me",), me=(SL18_ME, SL19_YAW + 0.35))["me"]
    win = C.P("window_2")
    kid.face(f0 + 1, (win[0], win[1], F + 0.5), ease=12)
    kid.turn(seeds + SL18_TURN_AFTER, SL19_YAW, ease=10)
    # the farmer: pre-rolled (farmer_sl is not in rm17) down sl08's path from the ladder to window_2, arriving just
    # before "eating", the seeds in his right hand, his eyes on the narrator; the feed swing ON "eating"
    me = C.actor("farmer", "sl")
    path = list(C.v.paths["lc_ladder_to_window"])
    fs = eating - SL18_ARRIVE_BEFORE - C.memo.get("sl_walk_frames", 27)
    me.place(fs, path[0], LC.yaw_to(path[0], path[1]))
    animals.hand_item(me, "wheat_seeds", fs, f1 + 1)
    arrive = me.walk(fs, path + [win])
    me.turn(arrive, C.yaw("window_2"), ease=6)
    me.look_at(arrive - 6, (SL18_ME[0], SL18_ME[1], F + 0.7), ease=6)
    st.use(s, me)
    C.slot(s)
    C.ck.feed(me, kid, eating, camera=s)
    C.cam(s, None, **dict(SL18_CAM, focus=kid.head))
    st.hero(s, "me", kid)
    C.lights(s, "under")


def sl19_tall(st, s, C, nar):
    """BEAT 19  "I'm almost tall enough now."   frames 1177-1223 (47 f, 1.96 s), sky under.
    Words: I'm 1179, almost 1182, tall 1188, enough 1194, now 1198 (to about 1205). The pause after it is 0.9 s (before
    the last line; the music drains through it and is gone at the cut).

    STORY: About 1.7 s. Inside the slot, from the end wall's column at chick height along the slot (cooker_end, 50 mm
    f/2.8): the narrator on slab 3 in near-profile, turned 20-30 degrees toward the lens (in a strict profile its
    zero-depth leg planes are edge-on and it floats, and its eye is a blank cheek), the lava's orange underside
    directly over its back, a sliver (two of the game's pixels) above it, no glass in between. The gap is the subject:
    chick and ceiling fill the middle band (y 40-55 %). Proved: out/test/chickenfarm_v_profile.png.
    Cast: the narrator. Effects: the end column cutaway, 50 mm, the chick turned 20-30 degrees to the lens, the gap.

    MUST BE SEEN, ON WHICH WORD
      "tall" 1188 .. "now" 1198   the sliver between its back and the lava's underside, sharp, in the middle band
    SHARED: none. NEIGHBOURS: before, sl18_eating (the same column); after, nu20_tomorrow (the close-up from the room
      through slab 4's glass: the last shot).
    MEASURED (the set builder: out/test/lavachicken_set_b19_profile.png, _zones): the narrator turned 25 degrees to the
      lens at x 50 / y 49, the underside right over its back. Stone 0.97: ok.
    NOW: 50 mm f/2.8 from inside the end wall's column at F + 0.95, BETWEEN the chick's top (F + 0.875) and the lava
      (F + 1.0) (SL19_CAM; the set's b19 is at F + 0.74, under the chick's top, where its head seems to touch the far
      ceiling line and the gap does not show), a very slow push (0.08) and a 0.002 handheld; the narrator where sl18
      left it (SL18_ME, SL19_YAW: turned 25 degrees from the room toward the lens). The last sparkles of sl18's feed
      (to about 1196) show their tips under the lava.
    MEASURED (out/test/lavachicken_sl_final_sl19_tall_1192(_zones).png, _1179; geo; palette 1192): the narrator x
      17-69 / y 45-67 %, its eye x 38 / y 55 %, 67 degrees off the lens (its eye and beak to it); between its head (y
      44 %) and the lava's underside (y 37 %) the far end of the slot shows as a dark grey band: the gap, sharp at 1.84
      (the focus); palette 1192: stone 0.97, hero 75 % inside (its feet under the caption band).
    """
    kid = C.home(s, "sl", who=("me",), me=(SL18_ME, SL19_YAW))["me"]   # where and how sl18 left it
    C.slot(s)
    C.cam(s, None, **dict(SL19_CAM, focus=kid.head), handheld=0.002)
    st.hero(s, "me", kid)
    C.lights(s, "under")
