"""Lava Chicken, sequence SLOT: INSIDE the glowing slot, the chicks' own view: the ceiling, the farmer feeding through
the sign row, the farmer at the chest with Gary "back", the "hug", the narrator fed, the gap over its back. Beats 7,
8, 12, 14, 18, 19 (shots sl07_ceiling, sl08_seeds, sl12_back, sl14_hug, sl18_eating, sl19_tall), sky "under". One
function per shot; the contract is in films/lavachicken_common.py (tags "sl...", C.actor, C.cam, C.lights, st.use /
st.hero, C.slot, C.home, C.eat).

STATUS: STUBS by the lead (Dec 3). Every function builds and renders: a scouted camera (films/lavachicken_set.py
CAMERAS b07, b08, b12, b14, b18, b19; engine/chickenfarm.py CAMERAS THAT WORK and its proof stills feed, v_take,
v_profile, below), the cast roughly in place, the actions on their words, the light. The docstrings carry the story's
picture, the words and their frames, what must be seen on which word, the shared things, the neighbours, the risks
with their fallbacks and what was MEASURED.

THE PLACE (engine/chickenfarm.py THE MACHINE, CAMERAS THAT WORK): the slot is one block wide (y -18..-17, the glass on
  its south side at y -19, the stone-brick back wall at y -17), four slabs x -21..-18 (tops z -3.5), the lava's
  underside at z -3.0, half a block over the slabs. Two kinds of camera work in here:
  * from inside the slot's FRONT half at slab height (about 0.45 behind the glass, 0.06 above the slab), looking up
    and OUT through the glass between two sign posts at the farmer in the room: his whole head shows under the lava's
    front edge, the glass's slot-side top bar runs above his head (sl08, sl12, sl14); from the BACK half the lava's
    edge cuts him at the chest (no face). Keep the lens 0.2-0.3 off a window's centre (a seam of two glass blocks:
    a double border bar). Looking out, EAST (the chest end) is on the LEFT: the chicks' own view (story risk 17).
  * from INSIDE THE END WALL's column (C.cam with see=("cooker_end",): the set's b07 / b18 / b19 have it), 18-50 mm
    at z F + 0.66 .. F + 0.74, looking back along the slot: the ceiling straight over the chicks (sl07, sl18, sl19).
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
SL07_CAM = dict(pos=(-16.88, -17.70, F + 0.72), pos1=(-16.70, -17.70, F + 0.68), lens=22.0, fstop=4.0,
                see=("cooker_end",))   # sl07: 22 mm from inside the end wall's column (the set's b07, 0.2 south),
#                                        drifting BACK 0.18 into the column as it tilts up: the ceiling grows over the
#                                        narrator, whose body then ends at y 65 % (pushing in, it reached y 73 %)
SL07_AIM = ((-21.0, -17.0, F + 0.80), (-21.0, -17.0, F + 1.45))   # sl07: the aim before / after the tilt up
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
SL12_TURN_AFTER, SL12_TURN_FRAMES = 2, 12        # sl12: he turns to rm13's EAT yaw from "amazing" + 2
SL12_LOOK_DRUMSTICK = (-17.85, -20.55, F + 0.95)  # sl12: ... looking at the drumstick (rm13's first look)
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
    NOW (stub): the set's b07 camera; its tilt held until "glows" and done over TILT_FRAMES (C.window); the four
      chicks on BORDER (Gary was missing from the old stub: the checks).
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
    NOW (stub): the set's b08 camera with a slow drift; the farmer walking lc_ladder_to_window, arriving on "farmer",
      at window_2 facing the glass, looking at Gary; feeds Gary (at slab 2's back) on "throws" and "faster".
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
    NOW (stub, re-planned; out/test/lavachicken_scout_sl12_back_790.png, _807.png, _830(_zones).png): the take in the
      dip's black (782: SL12_TAKE_BEFORE 8 frames before "back"; hold_at + 12, close_at + 13: the lid is open on
      "back" and shut on "Smaller", asserted); the set's b12 position at 35 mm f/2 (SL12_LENS), tilting from his face
      down to the drumstick ('smooth', from the moment it is in his hand to "Smaller"), the focus racking from his
      head to the drumstick (the item object: it follows his hand) and landing ON "Smaller". 807 / 830: the drumstick
      at about x 43 / y 55 %, his face at y 33 %, the lid shut; 790: the open lid white at his feet (y 76 %, under the
      caption band). heroes: the drumstick (t["item"]) and the farmer. FALLBACK (story risk 2, kept): an insert of the
      drumstick in the open chest from above before he lifts it. A split at b12b ("Smaller", the checks' offer) is
      not possible: "Then he was back." alone is 781-804, 24 frames = 1.0 s, under MIN_SHOT; a split at "Tan" (b12c,
      781-822 | 823-870) would be the lead's change of the plan, not a director's.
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
    eat_yaw = C.yaw(LC.EAT["place"]) + LC.EAT["turn"]               # "He smelled amazing": he turns to rm13's pose
    me.turn(amazing + SL12_TURN_AFTER, eat_yaw, ease=SL12_TURN_FRAMES)
    me.look_at(amazing + SL12_TURN_AFTER + 2, SL12_LOOK_DRUMSTICK, ease=10)   # and looks at the drumstick (rm13)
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
    NOW (stub): the set's b14 camera (a slow push); the farmer in the EAT pose with the drumstick, C.eat; the narrator
      a soft block at the left.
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
    NOW (stub): the set's b18 camera (cooker_end see-through) with a slow push; the narrator at the back of slab 3; the
      farmer at window_2 with seeds, feeding it on "eating".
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
    NOW (stub): the set's b19 camera (cooker_end) with a very slow push; the narrator on slab 3 (middle) turned 25
      degrees from facing the room toward the lens.
    """
    kid = C.home(s, "sl", who=("me",), me=(SL18_ME, SL19_YAW))["me"]   # where and how sl18 left it
    C.slot(s)
    C.cam(s, None, **dict(SL19_CAM, focus=kid.head), handheld=0.002)
    st.hero(s, "me", kid)
    C.lights(s, "under")
