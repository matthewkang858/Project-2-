"""Lava Chicken, sequence ROOM: the basement room in front of the slot: the farmer lifts Gary to his face, his stomach,
the ladder and the sign with the new name, the sign insert. Beats 13, 15, 16, 17 (shots rm13_face, rm15_inside,
rm16_name, rm17_sign), sky "under". One function per shot; the contract is in films/lavachicken_common.py (tags
"rm...", C.actor, C.cam, C.lights, st.use / st.hero, C.slot, C.eat, C.climb).

STATUS: STUBS by the lead (Dec 3). Every function builds and renders: a scouted camera (films/lavachicken_set.py
CAMERAS b13, b15, b16, b17 and the set builder's stills out/test/lavachicken_set_<beat>_*.png), the cast roughly in
place, the eating on its clock, the light. The docstrings carry the story's picture, the words and their frames, what
must be seen on which word, the shared things, the neighbours, the risks with their fallbacks and what was MEASURED.

THE PLACE (films/lavachicken_set.py THE ROOM): air x -22..-18, y -23..-20, z -4..-2 (3 high), stone bricks, the barn
  floor's planks its ceiling; the slot's glass, sign row and lava on its north side (y -19); the chest sunk in the
  floor (-18, -20) under the EAST sign (-18, -19, -3), whose board reads "Lava / Chicken" (PLACES "sign"); the
  ladder (-18, -23) in the south-east corner on the east wall (PLACES "ladder_foot" faces it: east), the open trapdoor
  above it; one hanging lantern (-20, -21, -2) (light group lc_room: LIGHTS "under" keeps it at 1.0).
  The farmer's key light is the lava's front face glowing between the sign posts (the module's front light): turned
  toward the slot his face is lit orange; turned away, the lantern alone.
THE EATING (rm13 | sl14 | rm15): lavachicken_common EAT and C.eat: the farmer on the chest stand turned EAT_TURN west
  (C.eat_pose), his head on EAT_LOOK, the drumstick in his right hand (farmer.hold("cooked_chicken", frame=f0)), the
  eating ON "face" (930; C.eat keys it on HIS instance: the hand rises, the bob, the hand EMPTY from 969) and the crumbs
  ONCE for the film (C.eat by the first caller: rm13).
THE SIGN: this sequence REVEALS it (rm16's end, rm17). The lead writes "Lava / Chicken" on the blank board ON rm16's
  first frame (films/lavachicken.py SIGN_FROM): "He even gave Gary a new name". rm13 / rm15 look away from it.
TAGS: farmer_rm (rm13, rm15: not consecutive, sl14 between), farmer_rm2 (rm16: rm15 is the shot before, and he must
  already be at the ladder / climbing on its first frame), me_rm (rm16, rm17: placed again on rm17's first frame).
  A new twin: rm3, rm4 ...
"""
from films import lavachicken_common as LC

RM15_ALONG = 0.9            # rm15 is on CAMS["eat_side"]'s axis this much nearer ("a little tighter")
RM16_CAM = "set:b16"
RM17_CAM = "set:b17"
CLIMB_TO = -1.0             # rm16: his feet's height at the top of the climb (the trapdoor is at the barn floor, z 0)
RM16_SETTLE = 6             # rm16: the pan is still from this many frames after "name" (8 frames before the cut)


def rm13_face(st, s, C, nar):
    """BEAT 13  "The farmer was so happy to see him, he held him right up to his face."   frames 871-947 (77 f, 3.21
    s), sky under. Words: The 873, farmer 875, was 882, so 884, happy 888, to 894, see 896, him 900, he 910, held 911,
    him 916, right 919, up 923, to 926, his 927, face 930 (to about 937). The pause after it is 0.5 s. THE EATING
    STARTS ON "face" (930): the hand rises in 4 frames; the first crumbs (5) at 940 fall in this shot's last frames
    (the story's "or let the first puff fall at the end of this shot").

    STORY: About 3.6 s. From the room: medium close-up of Steve three-quarter front from his left (45 mm f/4, the
    module's eat proof out/test/chickenfarm_eat.png), the lava's front face between the sign posts lighting him orange
    from the slot side: he looks at the drumstick in his hand, and on 'face', the last word, he lifts it to his mouth:
    the eating starts there (consume(): the arm rises in 4 frames), 'held him right up to his face' literally. His face
    at 18-35 % of the height, x 30-65 %, the beard sharp. Keep the east sign above the chest out of frame or soft.
    Cast: the farmer. Effects: the eating starts on 'face' (C.eat), the lava glow as the key on his face.

    MUST BE SEEN, ON WHICH WORD
      frame 871       he holds the drumstick (hanging in his right hand), looking at it; something moving (a slow push,
                      his head)
      "happy" 888     his bearded face, three-quarter, sharp, y 18-35 %, x 30-65 %
      "face" 930      the drumstick goes up to his mouth (C.eat: ON this frame)
    SHARED: CAMS["eat_side"] (this camera; rm15 is on its axis); EAT (C.eat_pose, C.eat: his head must be on EAT_LOOK
      from 930 to the last bite: until then it may look at the drumstick).
    NEIGHBOURS: before, sl12_back (inside the slot: he took it out of the chest); after, sl14_hug (inside the slot: the
      eating goes on; the crumbs cross the cut).
    RISKS: story 10 (the eating gesture is a film gesture, the series' own; fallback: hold the drumstick near his
      mouth without the bob, let the crumbs say it), 13 (no sign board edge across his eyes), 9 (the beard: sharp).
    THE LEAD'S CHECK: palette_check rm13@915 (the stub, the timing before the re-speak: now 917) passes: stone G/R 0.95, shirt hue 175, trousers min 46, hero
      farmer x 28-70 %, y 16-43 %, 100 % in the safe area (out/test/lavachicken_pal_rm13_face_915.png).
    MEASURED (the set builder: out/test/lavachicken_set_b13_hug.png, _b13_hug_lift.png): 45 mm f/4 from the room's
      front row (1.85 above the floor), the farmer turned 0.45 rad west (= EAT_TURN): face x 53 / y 29 with the beard
      sharp, the drumstick hanging, then at his mouth; stone wall behind, no sign or ladder in frame. Stone 0.95, shirt
      174, trousers 46: ok.
    NOW (stub): CAMS["eat_side"] with a slow push (0.15 block); the farmer in the EAT pose holding the drumstick,
      looking down at it until 6 frames before "face", then on EAT_LOOK; C.eat.
    """
    f0 = s.frame_start
    me = C.actor("farmer", "rm")
    C.eat_pose(me, f0, look=False)
    me.look_at(f0, (-17.85, -20.55, LC.F + 0.95), ease=0)            # at the drumstick in his hanging hand
    me.look_at(C.eat_frame - 6, LC.EAT["look"], ease=6)
    me.hold("cooked_chicken", frame=f0)
    C.eat(me, s)
    st.use(s, me)
    C.slot(s)
    spec = C.camera_spec("eat_side")
    C.cam(s, "eat_side", pos1=C.on_axis(spec, 0.15)["pos"], focus=me.head)
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def rm15_inside(st, s, C, nar):
    """BEAT 15  "Then Gary went to live with the farmer. On the inside."   frames 980-1058 (79 f, 3.29 s), sky under.
    Words: Then 982, Gary 985, went 992, to 995, live 997, with 1002, the 1004, farmer 1006, On 1029, the 1032, inside
    1034 (to about 1044). The pause after it is 0.6 s (the hold on his stomach). The pause BEFORE "On the inside." is
    0.61 s since the re-speak of Dec 3 (it was 0.4: the darkest punchline gets a beat, the face holds before the
    tilt). The last bite's crumbs (968) may still be falling at the cut: the same moment (no particle stop here).

    STORY: About 3.1 s. Back in the room on beat 13's axis, a little tighter: the drumstick is gone (used up on the last
    bite: his hand is empty); he lowers his empty hand. On 'On the inside.' the camera tilts down from his face to the
    teal shirt over his stomach and holds there.
    Cast: the farmer. Effects: the hand empty, the tilt down to his stomach.

    MUST BE SEEN, ON WHICH WORD
      frame 980       his face, his hand coming down EMPTY (no drumstick: C.eat keyed hold(None) on 969; check the
                      first frame: CONTRACT's known issue "hold() items become visible again at each shot start")
      "On" 1029       the tilt down starts; "inside" 1034 .. 1058: the teal shirt over his stomach, held
    SHARED: CAMS["eat_side"]'s axis (C.on_axis(CAMS["eat_side"], RM15_ALONG)); EAT (the same pose as rm13 / sl14).
    NEIGHBOURS: before, sl14_hug (the last bite); after, rm16_name (he turns to the ladder).
    THE LEAD'S STUB STILL (out/test/lavachicken_scout_rm15_inside_978.png, the first frame): his hand EMPTY (no
      drumstick: C.eat's hold(None) on 969 holds across the cut), the last bite's crumbs still falling by it; but the
      stub's camera (0.9 along the axis) has his face at the left edge, x 10-40 %: re-frame.
    MEASURED (the set builder: out/test/lavachicken_set_b15_inside_start.png, _end.png): 50 mm f/4 from beat 13's side:
      the tilt from his face to his stomach works and the head leaves the top. The drumstick showing at the start of
      that still is a stand-in artifact (it used hold(None) at the shot's start, not the eating's empty hand).
    NOW (stub): CAMS["eat_side"] moved RM15_ALONG along its axis; the farmer in the EAT pose (his eating already
      keyed by C.eat: the hand empty from 969); the tilt down from "On" over 16 frames (C.window).
    """
    f0 = s.frame_start
    me = C.actor("farmer", "rm")
    C.eat_pose(me, f0)
    C.eat(me, s)                                     # (the eating is over: this keys only the empty hand)
    st.use(s, me)
    C.slot(s)
    spec = C.on_axis(C.camera_spec("eat_side"), RM15_ALONG)
    eye = me.eye_point(f0)
    stomach = (eye.x, eye.y, eye.z - 0.85)
    on = C.at(s, "On")
    C.cam(s, None, **dict(spec, target=tuple(eye), target1=stomach, focus=tuple(eye)),
          ease=C.window(s, on, min(s.frame_end, on + 16), "smooth"))
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def rm16_name(st, s, C, nar):
    """BEAT 16  "He even gave Gary a new name."   frames 1059-1096 (38 f, 1.58 s), sky under.
    Words: He 1061, even 1063, gave 1068, Gary 1073, a 1079, new 1080, name 1083 (to about 1089). The pause after it
    is 0.4 s.

    STORY: About 1.9 s. Steve turns away to the ladder and climbs out of the top of the frame; the camera, in the room
    at knee height (40 mm), settles on the chest in the floor, lid shut, and on the east-most of the signs standing on
    the front glass right above it, its face to us: only now are its words in focus.
    Cast: the farmer. Effects: the oak sign with text (out of focus until this shot), the chest closed, the ladder.

    MUST BE SEEN, ON WHICH WORD (relaxed by the lead after the checks: both the climb-out and a landing on "name"
    do not fit in 1.58 s)
      frame 1059      he is at the ladder, climbing (already moving: a twin, C.actor("farmer", "rm2")); the pan to the
                      board STARTS here: he climbs out of the frame as it turns away (out of the top or the side)
      "name" 1083     the board's words "Lava / Chicken" in the frame (safe area) and IN FOCUS (the rack lands ON
                      "name": focus_land), the chest (lid shut) under it
      by ~1089        the pan still; the board held, sharp, to the cut (nothing new in the last 3 frames); rm17's insert
                      then reads the words on "Lava" 1099
    SHARED: PLACES "ladder_foot", "sign"; C.climb (engine/players.py has no ladder climb: a film-local stand-in at the
      game's 2.35 blocks a second, the walk cycle). NEIGHBOURS: before, rm15_inside; after, rm17_sign (the insert).
    THE CHECKS (Dec 3, old stub, old timing + 7): the head left the top at 1070-1073; the board entered only at 1082,
      on "name" it was at x 7 % and 0.75 blocks off the focus (the old focus_at was the rack's START), landing at
      x 39 % on the last frame. Confirmed; re-planned as above.
    THE LEAD'S STUB NOW (C.sign_check; out/test/lavachicken_scout_rm16_name_1083.png, _1089.png): the pan 'smooth'
      from 1059 to "name" + RM16_SETTLE (1089), the rack landing ON "name" (0.4 s). 1083: the board at x 29 / y 34 %,
      128 px wide, 0.07 blocks off the focus (sharp); 1089: x 39 / y 33 %, 127 px, still. The narrator (me_rm) soft
      at slab 4's back under the board. The right half of the end frame is the room's east wall (the set's end aim):
      the director's composition. hero: the sign's words (C.part("sign")).
    MEASURED (the set builder: out/test/lavachicken_set_b16_ladder_start.png, _end.png): 40 mm f/2.8 at knee height in
      the room's south-west: start, the farmer at the ladder, back to us, the lantern above; end, the board x 38 / y 33
      with its words, the glass and lava under it, the chest a sliver at the bottom. The ladder is two cells behind the
      chest (the set moved it there so both fit one place).
    NOW (stub): the set's b16 camera (40 mm f/2.8): the pan from frame 1 to "name" + 6, the rack landing on "name";
      the farmer (rm2) at the ladder's foot facing it, climbing from 6 frames before the shot (pre-rolled) to CLIMB_TO.
    """
    f0 = s.frame_start
    name = C.at(s, "name")
    me = C.actor("farmer", "rm2")
    fs = f0 - 6                                      # pre-rolled (rm2 is in no shot before): climbing on frame 1
    C.put(me, fs, "ladder_foot")
    C.climb(me, fs, CLIMB_TO)
    st.use(s, me)
    C.home(s, "rm", who=("me",), me=("cooker_chick_4_back", LC.TO_ROOM))     # the narrator under the board, soft
    C.slot(s)
    # the pan from the ladder to the board starts on frame 1 (he climbs out of the frame as it turns away) and is
    # still from RM16_SETTLE frames after "name"; the rack lands on the board ON "name"
    C.cam(s, RM16_CAM, ease=C.window(s, f0, min(s.frame_end - 3, name + RM16_SETTLE), "smooth"), focus_land=name,
          rack_s=0.4)
    st.hero(s, "sign", *C.part("sign"))
    C.lights(s, "under")


def rm17_sign(st, s, C, nar):
    """BEAT 17  "Lava chicken."   frames 1097-1140 (44 f, 1.83 s), sky under.
    Words: Lava 1099, chicken 1106 (to about 1116). The pause after it is 1.1 s ("hold a full second after the words").

    STORY: About 1.6 s. Insert, straight on: the oak sign fills the middle of the frame (x 15-80 %, y 28-50 %): 'Lava'
    on the second line, 'Chicken' on the third, in the game's black letters, the lava's glow behind and below the
    board, the glass and the chick slot under it. Hold a full second after the words.
    Cast: none (a chick soft in the slot below is fine). Effects: the standing oak sign with its text (engine/
    chickenfarm.py sign_text), the lava light behind the board.

    MUST BE SEEN, ON WHICH WORD
      "Lava" 1099 .. 1140   the board's words sharp and readable, the board in the safe area (x 8-82 %, y 14-60 %),
                      the caption under it ("Lava", "chicken" over the glass and the slot)
    SHARED: PLACES "sign". NEIGHBOURS: before, rm16_name (the pan landed on the board); after, sl18_eating (inside the
      slot: the narrator fed).
    MEASURED (the set builder: out/test/lavachicken_set_b17_sign.png, _zones): 50 mm f/4 straight on from 3.6 blocks:
      the board spans x 16-84 % at y 42-55 % (the boards of the four signs touch: the neighbour's fills the left edge),
      readable, the lava glowing between the posts below, the glass and slot under it. Stone 0.95: ok. The story asks
      the board at y 28-50 %: the set's is a little lower (42-55 %): clear of the caption band (62-72 %).
    NOW (stub): the set's b17 camera with a very slow push (0.25 block); the narrator soft in the slot under the board;
      hero: the sign's words (C.part("sign")).
    """
    C.home(s, "rm", who=("me",), me=("cooker_chick_4_back", LC.TO_ROOM))
    C.slot(s)
    spec = C.camera_spec(RM17_CAM)
    C.cam(s, None, **dict(spec, pos1=C.on_axis(spec, 0.25)["pos"], focus=C.P("sign"), handheld=0.003))
    st.hero(s, "sign", *C.part("sign"))
    C.lights(s, "under")
