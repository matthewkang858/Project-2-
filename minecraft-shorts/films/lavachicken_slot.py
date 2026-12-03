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
from engine import animals
from films import lavachicken_common as LC

SL07_CAM = "set:b07"
SL08_CAM = "set:b08"
SL12_CAM = "set:b12"
SL14_CAM = "set:b14"
SL18_CAM = "set:b18"
SL19_CAM = "set:b19"
TILT_FRAMES = 22            # sl07: the tilt up from "glows" (the story: "a slow tilt up")
SL12_TAKE_BEFORE = 8        # sl12: the take's arm swing this many frames before "back" (in the black of the dip: the
#                             lid is rising as the picture comes back, open on "back", the drumstick in his hand as it
#                             is fully open (+ 12) and the lid shut again (+ 13 .. + 25) by "Smaller")
SL12_HAND_ABOVE = 0.12      # sl12: the tilt ends this far above the drumstick (in the middle of the frame)
SL12_LENS = 35.0            # sl12: not the set's 24 mm: at 3.2 blocks the drumstick is about 16 % of the width (24 mm:
#                             a dark lump of about 10 %, which the checks found does not carry "Smaller. Tan.")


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
    f0 = s.frame_start
    glows = C.at(s, "glows")
    kids = C.border(s, "sl")       # BORDER nu06 | sl07: the narrator right in front of the lens, Gary far at slab 1
    C.slot(s)
    C.cam(s, SL07_CAM, ease=C.window(s, glows, min(s.frame_end, glows + TILT_FRAMES), "smooth"))
    st.hero(s, "me", kids["me"])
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
    me = C.actor("farmer", "sl")
    end = LC.BORDER["sl08_seeds|ga09_touch"]        # y1, y2 and the narrator already where ga09 finds them
    kids = C.home(s, "sl", gary=("cooker_chick_2_back", LC.TO_ROOM), y1=end["y1"], y2=end["y2"],
                  me=(end["me"][0], LC.TO_ROOM - 0.3))
    kids["me"].turn(C.at(s, "faster") + 4, end["me"][1])          # ... and turned as ga09 needs it by the cut
    path = list(C.v.paths["lc_ladder_to_window"])
    win = C.P("window_2")
    length = sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in zip(path, path[1:]))
    fs = C.at(s, "farmer") - int(round(length / 4.317 * 24)) - 6          # walking on frame 1, arriving on "farmer"
    me.place(fs, path[0], LC.yaw_to(path[0], path[1]))
    end = me.walk(fs, path[1:] + [win])
    me.turn(end, C.yaw("window_2"), ease=6)
    me.look_at(end, (kids["gary"].pos_at(end)[0], kids["gary"].pos_at(end)[1], LC.F + 0.7), ease=6)
    animals.hand_item(me, "wheat_seeds", fs, f1 + 1)
    st.use(s, me)
    C.slot(s)
    C.ck.feed(me, kids["gary"], C.at(s, "throws"), camera=s)
    C.ck.feed(me, kids["gary"], C.at(s, "faster"), camera=s, seed=1)
    # Gary goes back to slab 1 after the second feed (behind the lens): where BORDER puts him for ga09
    home, yaw = C.border_spots(s, side="last")["gary"]
    g0 = kids["gary"].pos_at(C.at(s, "faster") + 2)
    back = kids["gary"].walk(C.at(s, "faster") + 2, [tuple(g0), home])
    kids["gary"].turn(back, yaw)
    spec = C.camera_spec(SL08_CAM)
    C.cam(s, None, **dict(spec, pos1=(spec["pos"][0] + 0.05, spec["pos"][1], spec["pos"][2]), focus=me.head))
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
    f0 = s.frame_start
    smaller = C.at(s, "Smaller")
    me = C.actor("farmer", "sl")
    kids = C.home(s, "sl", who=("y1", "me"), y1=("cooker_chick_3_front", LC.TO_ROOM + 0.3),
                  me=("cooker_chick_4_back", LC.TO_ROOM - 0.2))
    C.put(me, f0, "chest_stand")
    me.look_at(f0, (-17.5, -20.0, LC.F - 0.2), ease=0)
    # the swing in the dip's black: the lid rises over 12 frames (open on "back"), the drumstick is in his hanging
    # right hand when it is fully open and the lid is SHUT again by "Smaller" (an open lid seen from the slot is a
    # white slab: the checks measured it on the old stub, whose lid was still open on "Smaller")
    f_take = C.at(s, "back") - SL12_TAKE_BEFORE
    t = C.ck.take(me, f_take, hold_at=f_take + 12, close_at=f_take + 13)
    assert t["shut"] <= smaller, (t, smaller)
    me.look_at(t["hold"] + 2, (-17.4, -19.0, LC.F + 0.9), ease=8)
    st.use(s, me)
    C.slot(s)
    spec = C.camera_spec(SL12_CAM)
    hand = tuple(me.item_point("right", smaller))
    # the tilt from his face (at the chest: "Then he was back") down to the drumstick (ON "Smaller"), the focus
    # racking with it to the drumstick; held on it through "Tan" and "He smelled amazing"
    C.cam(s, None, **dict(spec, pos1=(spec["pos"][0] - 0.04, spec["pos"][1], spec["pos"][2] + 0.02),
                          target1=(hand[0], hand[1], hand[2] + SL12_HAND_ABOVE), focus=me.head, focus1=t["item"],
                          focus_land=smaller, rack_s=0.4, lens=SL12_LENS, fstop=2.0),
          ease=C.window(s, t["hold"] - 4, smaller, "smooth"))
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
    kid = C.home(s, "sl", who=("me",), me=((-17.25, -17.82, LC.F + 0.5), LC.TO_ROOM + 0.3))["me"]
    st.use(s, me)
    C.slot(s)
    spec = C.camera_spec(SL14_CAM)
    C.cam(s, None, **dict(spec, pos1=(spec["pos"][0], spec["pos"][1] - 0.04, spec["pos"][2]), focus=me.head))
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
    kid = C.home(s, "sl", who=("me",), me=((-18.5, -17.4, LC.F + 0.5), 0.6))["me"]
    me = C.actor("farmer", "sl")
    C.put(me, f0, "window_2")
    me.look_at(f0, (kid.pos_at(f0)[0], kid.pos_at(f0)[1], LC.F + 0.7), ease=0)
    animals.hand_item(me, "wheat_seeds", f0, f1 + 1)
    st.use(s, me)
    C.slot(s)
    C.ck.feed(me, kid, C.at(s, "eating"), camera=s)
    spec = C.camera_spec(SL18_CAM)
    C.cam(s, None, **dict(spec, pos1=(spec["pos"][0] - 0.06, spec["pos"][1], spec["pos"][2]), focus=kid.head))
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
    import math
    kid = C.home(s, "sl", who=("me",), me=("cooker_chick_3", LC.TO_ROOM + math.radians(25.0)))["me"]
    C.slot(s)
    spec = C.camera_spec(SL19_CAM)
    C.cam(s, None, **dict(spec, pos1=(spec["pos"][0] - 0.08, spec["pos"][1], spec["pos"][2]), focus=kid.head,
          handheld=0.002))
    st.hero(s, "me", kid)
    C.lights(s, "under")
