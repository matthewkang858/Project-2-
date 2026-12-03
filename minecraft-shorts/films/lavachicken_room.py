"""Lava Chicken, sequence ROOM: the basement room in front of the slot: the farmer lifts Gary to his face, his stomach,
the ladder and the sign with the new name, the sign insert. Beats 13, 15, 16, 17 (shots rm13_face, rm15_inside,
rm16_name, rm17_sign), sky "under". One function per shot; the contract is in films/lavachicken_common.py (tags
"rm...", C.actor, C.cam, C.lights, st.use / st.hero, C.slot, C.eat, C.climb).

STATUS: SHOT by the room director (Dec 3, from the lead's stubs); FIX PASS after the review (Dec 3): rm16 re-staged
(no whip pan), rm15's tilt made a push-tilt, the narrator's spot under the board moved off the glass streak, the
limbs still on the ladder. Each shot's docstring has its NOW and MEASURED lines. Measured with
tools/lavachicken_room_probe.py (per frame: the camera's angular speed, the farmer's eyes, his face's width and angle to
the lens, the narrator, the board), tools.lavachicken_geo and tools.lavachicken_palette; stills
out/test/lavachicken_rm_<shot>_<frame>(_zones).png (540x960, 16 spp); motion: every frame of the four shots at
270x480 / 10 spp (out/preview/lavachicken/270x480_10spp) joined in out/test/lavachicken_room_motion.mp4 (24 fps, the
four shots back to back, 238 frames).
THE SEQUENCE NOW
  rm13  CAMS["eat_side"] pushing in 0.4 block at a constant speed: the bearded Steve at the chest looking down at the
        drumstick hanging in his hand, his face almost to the lens; two quick crouches (the player's own joy) on
        "so happy", his head up to EAT_LOOK, the drumstick to his mouth ON "face", the first crumbs in the last frames
  rm15  on that axis 0.6 nearer: his face high in the frame (eyes y 31 %), the last bite's crumbs falling past his
        empty hand at the cut; his head comes off the drumstick's place to a contented look almost into the lens; on
        "On" a push-tilt along the same axis down to the teal shirt over his stomach (it fills the frame), held
  rm16  knee height in the south-west: he stands beside the chest, his bearded face frontal to the lens, the board
        soft behind his shoulder; on "gave" he turns to the ladder and walks out of the right edge (he climbs it off
        screen); the camera drifts slowly (about 9 degrees, 'ease_out') onto the board, sharp ON "name", the narrator
        in the slot at the left under the sign row
  rm17  the insert: the board straight on, "Lava / Chicken" sharp, a slow push, the lava animating below it, the
        narrator left of the sign's post under the caption band; in the held second it turns toward slab 3 (sl18)
  Screen direction: the narrator is on the LEFT of the frame in rm16 and rm17 (the same spot, ME_UNDER_BOARD on slab 4).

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
import math

from engine import characters as CH
from films import lavachicken_common as LC

F = LC.F

# ---- rm13 / rm15: the eating's camera (CAMS["eat_side"], shared) and his acting
RM13_PUSH = 0.4             # rm13 pushes this far along CAMS["eat_side"]'s axis, at a constant speed (linear: moving
#                             on frame 1 and still moving through the held stretch before "face")
DRUMSTICK = (-17.85, -20.55, F + 0.95)   # where the drumstick hangs in his right hand in the EAT pose (he looks at it)
RM13_HAPPY = ((0, 1), (4, 0), (6, 1), (10, 0))   # "so happy": two quick crouches (frames after "so": on / off), the
#                                                   player's own way to show joy (sneak toggles)
RM15_ALONG = 0.6            # rm15 is on CAMS["eat_side"]'s axis this much nearer ("a little tighter")
RM15_FACE_DROP = 0.42       # rm15 starts aimed this far below his eyes (his eyes high in the frame, the chin clear
#                             of the caption band)
RM15_PUSH = 1.2             # on "On" it pushes this much further along that axis as it tilts down (a push-tilt:
#                             the frame is 2.2 blocks tall at rm15's distance, so a tilt alone ended on his knees)
RM15_STOMACH = 0.75         # ... and tilts down to this far below his eyes: the teal shirt over his stomach
RM15_TILT = 20              # frames of the push-tilt from "On" (1029-1049), held to the cut
CONTENT_LOOK = (-20.0, -18.9, F + 1.8)  # rm15: after the last bite his head comes off the drumstick to a contented
#                                         look over the room toward the slot's west end (near the lens: his face)

# ---- rm16: the farmer by the chest, the board behind him; he walks out to the ladder and the board is left
RM16_LENS = 40.0
RM16_POS = (-21.55, -22.8, F + 0.85)     # knee height in the room's south-west ...
RM16_POS1 = (-21.2, -22.7, F + 0.85)     # ... drifting 0.36 east along the south wall
RM16_TARGET = (-17.9, -19.6, F + 1.25)   # start: him right of the middle, the board soft behind his shoulder ...
RM16_TARGET1 = (-17.64, -18.86, F + 1.03)  # ... end: the board over the chest, a little left of the middle (a slow
#                                           drift of about 9 degrees over the whole shot, 'ease_out': no whip pan)
RM16_START = (-18.55, -20.45)            # he stands beside the chest (on its west side), where rm15 left him eating
RM16_YAW = 0.25                          # his body this much off facing the lens: his face frontal, three-quarter body
RM16_LOOK0 = (-21.2, -22.3, F + 1.5)     # his look on the first frame: just over the lens (both eyes, the beard) ...
RM16_LOOK = (-21.0, -21.9, F + 1.4)      # ... drifting a little (from the second frame: his head moves on frame 2)
RM16_HEAD = 1
RM16_LADDER_LOOK = (-17.5, -23.0, F + 1.5)  # on "gave" he turns to the ladder (body and head) ...
RM16_WALK = 2               # ... and walks to its foot this many frames later, out of the right edge (1074); he climbs
#                             it off screen (C.climb, the limbs still: _still_limbs)
CLIMB_TO = -1.0             # rm16: his feet's height at the top of the climb (the trapdoor is at the barn floor, z 0)
ME_UNDER_BOARD = ((-17.72, -17.78, F + 0.5), LC.TO_ROOM - 0.15)  # the narrator on slab 4's front under the board,
#                                         left of the sign's post (straight behind it the post splits it in two:
#                                         rm17), on the left of the frame in both rm16 and rm17; no streak texel of
#                                         the glass across its eyes in either (at y -17.3 rm16's end had one across
#                                         its left eye; the review's -17.8 / -17.6 has it there on rm16's new camera;
#                                         here it only touches the head's top-left corner; scratch crops of 8 spots)

# ---- rm17: the insert
RM17_CAM = "set:b17"
RM17_PUSH = 0.45
RM17_TURN = (14, LC.TO_ROOM - 0.75)     # rm17: 14 frames after "chicken" (in the held second, after the words) the
#                                         narrator turns toward slab 3 (west), where sl18 finds it


def _bob(p, f0, f1, seed=0):
    """The game's idle arm bob (AnimationUtils.bobModelPart: zRot +-(cos(age * 0.09) * 0.05 + 0.05)) on both arms'
    sideways channel only (rot 1), which nothing else of this sequence keys (the eating and the crouch key rot 0):
    the arms are never dead still, as in the game. As engine/characters.py idle() keys it."""
    phase = (seed * 7.31) % 40.0
    for arm, sgn in ((p.arm_r, 1.0), (p.arm_l, -1.0)):
        base = CH._val(arm, CH._ROT, 1, f0)
        keys = [(f0, None)]
        for f in range(f0 + 4, f1 - 3, 4):
            ticks = (f - f0) * 20.0 / LC.FPS + phase
            env = min(1.0, (f - f0) / 8.0, (f1 - f) / 8.0)
            keys.append((f, base + sgn * 0.05 * (math.cos(ticks * 0.09) + 1.0) * env))
        keys.append((f1, base))
        CH._segment(arm, CH._ROT, 1, keys, "BEZIER")


def _still_limbs(p, f0, f1):
    """A player on a ladder: no limb swing. The game drives the swing from HORIZONTAL movement only
    (LivingEntity.calculateEntityAnimation(includeHeight) is false for players), so a straight climb hangs the limbs
    still; C.climb (a players.walk with a vertical leg) keys the walk cycle on the way up. This keys the legs and arms'
    swing channel (rot 0) back to rest over 3 frames from f0 and holds it to f1."""
    for part in (p.leg_l, p.leg_r):
        CH._segment(part, CH._ROT, 0, [(f0, None), (f0 + 3, 0.0), (f1, 0.0)])
    for side, arm in (("l", p.arm_l), ("r", p.arm_r)):
        rest = p._arm_base(side, f0)
        CH._segment(arm, CH._ROT, 0, [(f0, None), (f0 + 3, rest), (f1, rest)])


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
    THE LEAD'S CHECK: palette_check rm13@915 (the stub, the timing before the re-speak: now 917) passes: stone G/R
      0.95, shirt hue 175, trousers min 46, hero farmer x 28-70 %, y 16-43 %, 100 % in the safe area
      (out/test/lavachicken_pal_rm13_face_915.png).
    MEASURED (the set builder: out/test/lavachicken_set_b13_hug.png, _b13_hug_lift.png): 45 mm f/4 from the room's
      front row (1.85 above the floor), the farmer turned 0.45 rad west (= EAT_TURN): face x 53 / y 29 with the beard
      sharp, the drumstick hanging, then at his mouth; stone wall behind, no sign or ladder in frame. Stone 0.95, shirt
      174, trousers 46: ok.
    NOW (the room director): CAMS["eat_side"] exactly on frame 1, pushing RM13_PUSH 0.4 block along its own axis at a
      constant speed (ease linear: moving on frame 1 and through the held stretch before "face"), focus on his head,
      the handheld. The farmer (farmer_rm) placed in the EAT pose on 871 with the drumstick, his head on DRUMSTICK (the
      hanging hand); the game's idle arm bob on both arms' sideways channel (_bob); "so happy": two quick crouches
      (RM13_HAPPY: down ON "so" 884, up 888 = "happy", down 890, up 894: a player's joy is a crouch-spam, nothing
      invented); his head up to EAT_LOOK over 924-930; C.eat: the drumstick to his mouth ON "face" 930 (the arm up by
      934), the bob, the first crumbs from 940 (C.eat emits the film's crumbs: rm13 is the first caller).
    MEASURED (Dec 3, tools/lavachicken_room_probe rm13, renders out/test/lavachicken_rm_rm13_face_888_zones.png,
      _942_zones.png (and _886.png crouched, _934.png of the first take with a 0.25 push), motion 871-947 in
      out/test/lavachicken_room_motion.mp4): 871 eyes x 53
      / y 29.5, face 179 px, 12 degrees off the lens (looking down at the drumstick: both eyes and the beard to the
      lens); on "happy" 888 standing again, eyes y 28.8, 185 px; crouched (886, 892) the eyes drop to y 43; on "face"
      930 the head is on EAT_LOOK, 42 degrees off (three-quarter), 198 px; the arm's pitch -0.31 -> -1.68 rad from 930
      to 934; crumbs falling 940-947. The push takes the face from 179 to 203 px. No sign, no ladder in frame.
      palette_check rm13@888: stone G/R 0.94, shirt hue 174, trousers min 46, hero farmer x 28-70 % / y 17-43 %, 100 %
      inside the safe area. Seen in motion (contact sheets of every frame): the two crouches read at once, the hand
      rises in 4 frames, the crumbs fall from his mouth. KNOWN: the hanging drumstick is drawn edge-on (a flat item
      lies along the hand, as in the game) and its tip reaches the left edge (x 0-30 %, y 54-58 %): the shared camera's
      framing, kept; it reads as the cooked chicken while he crouches (the arm swings forward) and at his mouth.
    """
    f0, f1 = s.frame_start, s.frame_end
    me = C.actor("farmer", "rm")
    C.eat_pose(me, f0, look=False)
    me.look_at(f0, DRUMSTICK, ease=0)                                 # at the drumstick in his hanging hand
    me.hold("cooked_chicken", frame=f0)
    so = C.at(s, "so")
    for df, on in RM13_HAPPY:                                         # "so happy": two quick crouches
        me.sneak(so + df, bool(on))
    me.look_at(C.eat_frame - 6, LC.EAT["look"], ease=6)               # up to EAT_LOOK: the drumstick to his mouth
    C.eat(me, s)                                                      # ON "face" (930); the crumbs from 940
    _bob(me, f0, f1, seed=13)
    st.use(s, me)
    C.slot(s)
    spec = C.camera_spec("eat_side")
    C.cam(s, "eat_side", pos1=C.on_axis(spec, RM13_PUSH)["pos"], focus=me.head, ease="linear")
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
    NOW (the room director): CAMS["eat_side"] moved RM15_ALONG 0.6 along its axis (nearer than rm13's push ends: "a
      little tighter"), aimed RM15_FACE_DROP 0.42 below his eyes (his face high in the frame, his chin clear of the
      caption band; the stub aimed at his eyes and had them at y 50 %, the chin in the band), focus on his eyes; on
      "On" 1029 a PUSH-TILT (C.window 'smooth', RM15_TILT 20 frames, 1029-1049): RM15_PUSH 1.2 further along the same
      axis (C.on_axis: CAMS["eat_side"]'s line kept) while the aim tilts to RM15_STOMACH 0.75 below his eyes, held from
      1049 to the cut (the handheld, the arm bob). (Fix pass: the first take tilted only, to 1.22 below his eyes: the
      frame is 2.2 blocks tall at that distance, so "On the inside." landed on his knees and the floor, the shirt in
      the top third and the caption between his feet; the review measured it, and its push-tilt is this one.)
      The farmer (farmer_rm again: sl14 is between) in the EAT pose, his head on EAT_LOOK as
      sl14 leaves him, C.eat (only the empty hand: the eating ended at 968); from "Gary" 985 + 2 his head eases (16
      frames) to CONTENT_LOOK, a contented look over the room almost into the lens; the idle arm bob (_bob).
      The story's "he lowers his empty hand": sl14's eating eases the hand down 964-968 (C.eat, shared), so at this
      cut it is already down and empty; continuity wins (the last bite's crumbs falling past it say it).
    MEASURED (Dec 3, tools/lavachicken_room_probe rm15, renders out/test/lavachicken_rm_rm15_inside_980.png,
      _1012_zones.png, _1050_zones.png, motion 980-1058): 980 eyes x 50 / y 31.3, face 217 px, 42 degrees off
      (EAT_LOOK), the hand empty and down, crumbs falling at the left 980-984; the head turns 987-1003 to 14 degrees
      off (both eyes, the beard, frontal: Steve at once); head box y 18-44 % to 1028. FIX PASS (renders
      _1036.png mid-move, _1050_zones.png on the hold; previews 1026-1058): the push-tilt peaks at 0.71 degrees a frame
      (1042; the tilt alone peaked at 1.38), his frontal bearded face grows from 217 to 340 px through 1043 (it reads
      as a push in on him), the eyes leave the top at 1045; held 1049-1058: the beard's lower edge and the neck at the
      top edge, the teal shirt and both sleeves fill the safe area (the shirt's hem at y 55-65 %), the caption band
      on the belt and trousers. palette_check rm15@1012: stone G/R 0.94, shirt hue 174, trousers min 45, hero farmer x
      27-72 % / y 18-41 %, 100 % inside the safe area; @1050: stone 0.94, shirt 174, trousers 45 ok, and the hero
      check FAILS there by design (it measures his head: y 0-8 %, out of the top on the stomach hold).
    """
    f0, f1 = s.frame_start, s.frame_end
    me = C.actor("farmer", "rm")
    C.eat_pose(me, f0)                                                # head on EAT_LOOK, as sl14 leaves him
    C.eat(me, s)                                     # (the eating is over: this keys only the empty hand)
    me.look_at(C.at(s, "Gary") + 2, CONTENT_LOOK, ease=16)            # a contented look up over the room
    _bob(me, f0, f1, seed=15)
    st.use(s, me)
    C.slot(s)
    spec = C.on_axis(C.camera_spec("eat_side"), RM15_ALONG)
    pos1 = C.on_axis(C.camera_spec("eat_side"), RM15_ALONG + RM15_PUSH)["pos"]   # the same line, nearer
    eye = me.eye_point(f0)
    face = (eye.x, eye.y, eye.z - RM15_FACE_DROP)
    stomach = (eye.x, eye.y, eye.z - RM15_STOMACH)
    on = C.at(s, "On")
    C.cam(s, None, **dict(spec, target=face, pos1=pos1, target1=stomach, focus=tuple(eye)),
          ease=C.window(s, on, min(f1 - 3, on + RM15_TILT), "smooth"))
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
    THE LEAD'S STUB (C.sign_check; out/test/lavachicken_scout_rm16_name_1083.png, _1089.png): the pan 'smooth' from
      1059 to "name" + 6 (1089); 1083: the board x 29 / y 34 %, 128 px, in focus but the pan still moving (smeared by
      the motion blur in the stub's own 1083 still); the farmer's back to us; the right half of the end frame the east
      wall.
    MEASURED (the set builder: out/test/lavachicken_set_b16_ladder_start.png, _end.png): 40 mm f/2.8 at knee height in
      the room's south-west: start, the farmer at the ladder, back to us, the lantern above; end, the board x 38 / y 33
      with its words, the glass and lava under it, the chest a sliver at the bottom. The ladder is two cells behind the
      chest (the set moved it there so both fit one place).
    NOW (the room director): HIS FACE (the client: the farmer must read as Steve at once wherever he matters, rm16
      included): farmer_rm2 is placed 6 frames before the shot at the ladder's foot with his BACK to the rungs
      (RM16_YAW: facing the room, west and 20 degrees north), looking down at the floor before his feet; from 2 frames
      before the shot his head lifts over the room (RM16_LOOK, 10 frames: moving on frame 1) and he climbs the ladder
      BACKWARD from 1063 (C.climb, the game's 2.35 blocks a second; a player walks backward into a ladder and goes up
      it facing the room), his head tracking that point as he rises. THE CAMERA: 40 mm f/2.8 at knee height from the
      room's south-west, RM16_POS -> RM16_POS1 (a 0.67-block truck east along the south wall, so the board is less
      oblique at the end), aimed from him (right of the middle) to the board over the chest (left of the middle): a
      42-degree pan, eased 'smooth' from RM16_PAN_FROM (1066) and ending ON "name" 1083 (C.window), still after it; the
      rack from his head to the board lands ON "name" (focus_land, 0.5 s). Why not the stub's pan from frame 1 to
      "name" + 6: at 1083 that pan still turned about 1.8 degrees a frame and the 0.5-frame shutter smeared the words
      (the stub's own still); and a pan from frame 1 blurs his face from the second frame. The narrator (me_rm) on slab
      4 at ME_UNDER_BOARD (x -17.72: left of the sign's post, as in rm17), still: the cut to rm17 keeps it in place.
      hero: the sign's words (C.part("sign")).
    MEASURED (Dec 3, tools/lavachicken_room_probe rm16 every frame, renders out/test/lavachicken_rm_rm16_name_1060_zones
      .png, _1066.png, _1083_zones.png, _1086_zones.png, motion 1059-1096): 1059 his eyes x
      60 / y 40, face 130 px (24 % of the width), 19 degrees off the lens (looking down: both eyes, the beard, lit by
      the lantern), 34 degrees on 1063, 43 from 1066 (three-quarter); the camera still to 1065 (pan <= 0.02 degrees a
      frame), 0.46 on 1066, 1.34 on 1067: his face sharp 1059-1066 (8 frames), then smeared by the pan and out of the
      right edge by 1071 (his head through the ceiling by 1075); the pan peaks at 3.9 degrees a frame (1073: a quick
      swing across the stone wall), the board enters at 1075, 0.32 degrees a frame on 1082, 0.00 ON "name" 1083: the
      board at x 45 / y 34 %, 153 px, 0.00 blocks off the focus, the words readable ("Lava / Chicken"); 1083-1096 still
      (<= 0.02), the handheld and the lava's animation alive; the narrator at x 16 / y 56 %, the chest's lid an orange
      sliver at the bottom right. palette_check rm16@1090: stone G/R 0.94, planks s 0.62, hero sign x 44-49 % / y
      32-35 %, 100 % inside the safe area. KNOWN: the face is on screen for about a third of a second (the climb and a
      landing on "name" in 1.58 s leave no more; the face was seen for 3 s in rm15 just before); the out-of-focus
      hanging lantern is a dark shape in the top-left corner of the end frame (under the Reels' top icons).
    """
    f0, f1 = s.frame_start, s.frame_end
    name, gave = C.at(s, "name"), C.at(s, "gave")
    me = C.actor("farmer", "rm2")
    start, foot = (RM16_START[0], RM16_START[1], F), C.P("ladder_foot")
    me.place(f0, start, LC.yaw_to(start, RM16_POS) + RM16_YAW)      # by the chest, his face to the lens
    me.look_at(f0, RM16_LOOK0, ease=0)
    me.look_at(f0 + RM16_HEAD, RM16_LOOK, ease=7)                    # his head drifts (1060-1067)
    me.turn(gave, LC.yaw_to(start, foot), ease=4)                    # on "gave": he turns to the ladder ...
    me.look_at(gave, RM16_LADDER_LOOK, ease=4)
    arrive = me.walk(gave + RM16_WALK, [start, foot])                # ... walks out of the right edge to its foot
    C.climb(me, arrive, CLIMB_TO)                                    # ... and climbs out, off screen
    _still_limbs(me, arrive, f1)
    st.use(s, me)
    C.home(s, "rm", who=("me",), me=ME_UNDER_BOARD)                 # the narrator under the board, in the slot
    C.slot(s)
    # a slow drift from him (the board soft behind his shoulder) onto the board as he leaves: 'ease_out', at speed on
    # frame 1 and nearly still ON "name"; the rack from his head lands on the board ON "name"
    C.cam(s, None, pos=RM16_POS, target=RM16_TARGET, pos1=RM16_POS1, target1=RM16_TARGET1, lens=RM16_LENS,
          fstop=2.8, focus=me.head, focus1=C.P("sign"), focus_land=name, rack_s=0.5, ease="ease_out")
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
    NOW (the room director): the set's b17 camera (50 mm f/4, straight on at the board's height from 3.6 blocks, focus
      on the board) pushing RM17_PUSH 0.45 block along its axis (ease_out: at speed on frame 1), handheld 0.003; the
      lava's texture animates under the board (the game's lava_still frames: fixtures). The narrator (me_rm) placed
      again on rm16's spot (ME_UNDER_BOARD: slab 4, left of the sign's post, so the post does not split it; in the stub
      it stood straight behind the post), facing the lens; 14 frames after "chicken" 1106, in the held second, it turns
      toward slab 3 (RM17_TURN, Animal.turn), where sl18 finds it. The board kept where the set put it (y 42-55 %, not
      the story's 28-50 %): the caption "Lava" / "chicken" then sits on the lava's orange, and the narrator just under
      the caption band. hero: the sign's words (C.part("sign")).
    MEASURED (Dec 3, tools/lavachicken_room_probe rm17, tools.lavachicken_geo, renders out/test/lavachicken_rm_rm17_sign
      _1106_zones.png, motion 1097-1140): the board's middle x 50 / y 47 % all through, 361 px wide on 1097, 410 px on
      1140 (the push); its words x 37-63 % / y 42-49 %, sharp (0.00 blocks off the focus), readable on every frame; the
      narrator x 38 / y 78 % (below the caption band, clear of the post), 11 degrees off the lens until it turns
      (1120-1126, 46 degrees after). palette_check rm17@1106: stone G/R 0.95, hero sign x 37-63 % / y 43-49 %, 100 %
      inside the safe area.
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.home(s, "rm", who=("me",), me=ME_UNDER_BOARD)["me"]      # as rm16 left it
    kid.turn(C.at(s, "chicken") + RM17_TURN[0], RM17_TURN[1])          # toward slab 3 in the held second
    C.slot(s)
    spec = C.camera_spec(RM17_CAM)
    C.cam(s, None, **dict(spec, pos1=C.on_axis(spec, RM17_PUSH)["pos"], focus=C.P("sign"), handheld=0.003))
    st.hero(s, "sign", *C.part("sign"))
    C.lights(s, "under")
