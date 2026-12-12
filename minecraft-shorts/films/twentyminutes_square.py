"""Twenty Minutes, sequence SQUARE: the village square by the well and the foot of the tower, golden hour. Beats 1-5
(shots sq01_afraid, sq02_imnot, sq03_grownups, sq04_tilt, sq04_hat, sq05_wave), sky "gold". One function per shot;
the contract is in films/twentyminutes_common.py (tags "sq...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE (films/twentyminutes_set.py, WHERE EVERY BEAT IS FILMED; engine/towers.py ANCHORS): the plaza east of the
  well (the well x -3..2, y -3..2, its rim one block high); the lead's CAMS "plaza" low on the path east of it at
  (9.3, -0.6, 0.55) (the baby's eye height), 40 mm, looking north-west over the well at the tower above the roofs
  (house_c at the left with its door, house_e at the right; this file's PLAZA: 30 mm from z 1.2). The plaza lamp post
  that stood at (-7, 9), right behind the baby's head in this framing, is TAKEN OUT of this film's village
  (films/twentyminutes_set.py LAMP_OUT; both reviews found the tangent).
THIS SEQUENCE OWNS (the contract, amended): CAMS "plaza", "tilt", "hat" and PLACES "baby_square" (nobody else uses
  them): you may redefine each ONCE as a constant here, used by every shot that shares it; say so in your result.
  The baby's spot PLACES "baby_square" (6.38, 1.16) = tm_baby_square, facing north-north-east (C.yaw("tm_baby_square")).
  Steve's paths: tm_steve_square (-1.0, 7.3) -> (8.3, 0.7) (at the lens, passing the baby 1.4 to its right),
  tm_steve_past (4.5, 0.64) -> (6.55, 3.1) (between the b02 lens and the baby), tower_push_square (6.5, 6.0) ->
  (-0.5, 6.0) along the plaza's north path (beat 3); the armorer and the shepherd: tm_flee_armorer / tm_flee_shepherd
  from tm_armorer_from / tm_shepherd_from into house_c through its door (C.v.door_open("house_c", f[, open=False])).
  The foot of the tower (beat 5): towers' foot_front (-20.5, 16.45) at the front of the stone base.
THE SCOUTING STILLS (the set builder's, under this sky; LOOK at them before you shoot):
  out/test/twentyminutes_set_b01_afraid.png, _b01_afraid_door.png, _b02_imnot.png, _b03_push.png, _b04_tilt_b.png,
  _b04_long_hat.png, _b05_arms.png (+ _zones.png each), and the lead's out/test/twentyminutes_scout_*.png.
LIGHT: C.lights(s, "square") on the plaza (every torch at its own level, the pod's lantern and the cell's torch at
  1.0); C.lights(s, "tower") at the foot of the tower (sq05).
TAGS TAKEN (twins): baby_sq (sq01-sq04_tilt, sq05), steve_sq (sq01-sq03), armorer_sq, shepherd_sq (sq01), mom_sq (sq03,
  sq04_tilt, sq04_hat), zombie_sq (sq04_tilt, sq04_hat), cleric_sq, librarian_sq (sq01, sq04_tilt: POD_PAIR, small in
  the pod). A new twin: sq2, sq3 ...
PREVIEWS through render.py: --samples 5 (PREVIEW_SAMPLES["square"]).
REDEFINED HERE (the contract's one redefinition each): CAMS "plaza" (PLAZA, sq01), CAMS "tilt" (TILT, sq04_tilt), CAMS
  "hat" (HAT, sq04_hat); PLACES "baby_square" is used as the lead defined it. sq02, sq03 and sq05 have their own
  cameras (FACE_CAM, PUSH_CAM, FOOT_CAM).
THE SEQUENCE NOW (Dec 11: re-timed to the client's voice, 1180 frames, finished and evidenced; stills
  out/test/twentyminutes_sqf_<shot>_<frame>[_zones].png, 540x960 / 16 samples; palette out/test/twentyminutes_pal_*;
  motion out/test/twentyminutes_square_motion.mp4 from out/preview/twentyminutes/270x480_5spp): sq01 Steve stops on
  "player", the door shuts on "afraid"; sq02 his legs cross on "not", the baby's body turns after its head; sq03 the
  baby runs on "takes", stops 0.7 clear of his legs and is left behind by his second shove (new lens, the trio in
  frame first to last); sq04_tilt the focus is on the pod on "top" (7 frames before the cut), the pod under the
  icons no more, the baby's head above the caption band; sq04_hat unchanged (held, drift); sq05 the hop is in the air
  through "would wave" and lands before "arms".
THE FIX PASS (Dec 11, after the independent review, score 7.5; stills out/test/twentyminutes_sqfx_<shot>_<frame>
  [_zones].png; sheets out/test/check_twentyminutes_square_fix/): sq01 (the MAJOR: the adults' flight and the door
  did not read, heads only behind the well's rim, the door at x 7-13 %) is RE-FRAMED: PLAZA 30 mm with the lens at
  z 1.2 (the top of the baby's head) instead of 40 mm at 0.7, so the rim (top z 1.0) no longer hides the adults and
  they stand ABOVE the baby's head; the two start in the open plaza in front of the tower's pillar (x 44-52 %, whole
  figures, faces to the lens) and run left across the frame into house_c, whose door is now at x 15-22 % (inside the
  safe area); a 0.4-block push and Steve's look down to the cut give the tail life (it was near-frozen 47-59). sq02:
  the body turn spread over the silence (78-96) and a doubled push. sq04_tilt: the lens dollies back 1.4 and trucks
  0.65 right as it tilts, so the baby's head ends a smaller soft shape at the lower left (x 8-38 %, 30 % wide) instead
  of a 40 %-wide blank box at the left centre. sq05: until "do" the head is tilted up AND turned 70 degrees to the
  frame's left (a three-quarter profile looking up, not a look into the lens); on "do" it turns to the lens.
"""
import math

from engine import characters as CH
from engine import towers
from films import twentyminutes_common as TC
from films import twentyminutes_set as TS

# ---------------------------------------------------------------------------------------------------------------------
# THIS SEQUENCE'S OWN CAMERAS AND PLACES (the contract: the square owns CAMS "plaza", "tilt", "hat" and PLACES
# "baby_square"; each redefined at most ONCE, here, and used unchanged by every shot that shares it)
# ---------------------------------------------------------------------------------------------------------------------
# CAMS "plaza" REDEFINED (sq01 only). RE-FRAMED in the fix pass (Dec 11; the review's MAJOR): 30 mm (was 40) with
# the lens at z 1.2 (was 0.7; the lead's 0.55): the top of the baby's head (0.98), still a low lens. The well's rim
# (one block high, top z 1.0, 6.8 blocks out) hid everything below z 1.56 at 19 blocks from a lens at 0.7 (the adults
# were heads only) and the baby's head covered the horizon band at x 26-67 %; from 1.2 the rim hides only z < 0.6
# there and the baby's head top lies BELOW the adults' feet, so the two show as whole figures above it. 30 mm keeps
# the pod in the frame (its people's heads at y 12-16 %) with the lens above the head; it also brings house_c's door
# to x 15-22 % (was 7-13 %, half outside the safe area). Aimed 7.4 degrees down (the baby's head y 45-59 %), with a
# linear push of 0.4 toward the baby (and 0.12 down, the aim 0.65 lower, so its chin stays at y 59-60 %): the
# baby's head grows from 30 to 39 % wide, so the frame lives through the pause after the line (the review measured
# 47-59 near-frozen with the old 0.16-block push). Tried: 32 mm at z 1.05 (the adults' legs still behind the rim),
# 28 mm at z 1.3 (the well's roof post in the top-left corner); out/test/twentyminutes_sqscout2_* / _sqscout3_*.
PLAZA = dict(TC.CAMS["plaza"], pos=(9.3, -0.6, 1.2), target=(-21.85, 18.65, -3.55), pos1=(8.96, -0.39, 1.08),
             target1=(-21.85, 18.65, -4.2), lens=30.0, fstop=4.0, ease="linear")
# sq01: Steve walks at the lens across the plaza (the line from its north-west corner) and STOPS 2.0 blocks short of
# the baby on "player", at the frame's right; he passes it in sq02. RE-TIMED (Dec 11, the 59-frame shot): 7.0 blocks
# at the game's walk (4.317 blocks/s, at speed on frame 1, the game's slide to a halt at the end): his last stride on
# 40 ("afraid" .. "of"), planted (within 0.05) on 43, still on 45 ("player"; the walk's last key 46). From the Nov 26
# start (-3.74, 9.45), 11.1 blocks, he was still walking on the cut, 3.3 short of the stop.
STEVE_IN = [(-0.51, 6.92), (5.0, 2.6)]
# sq01: the armorer and the shepherd stand in the open plaza north of the well, in front of the tower's pillar (x 44
# / 52 %, above the baby's head, whole figures: the rim does not cover x > 45 %), their heads on Steve (faces to the
# lens) on frame 1; they turn from him and hurry south along house_c's east side and in (joining TS.HOUSE_C_IN at
# FLEE_JOIN: the oak-stairs step, the door cell, inside) at the engine's run, 4.4 blocks/s (the game's "go home and
# hide" speed: the bell's hide walk target, 1.25 x 0.5 x the villager's 0.5, about 4.2 blocks/s); across the frame
# from x 44-52 % to the door at 15-22 %. The door snaps open before the first and shuts behind the second just after
# "afraid" (a door has no swing in the game). RE-STAGED in the fix pass (Dec 11): from (-8.4, 7.05) / (-7.1, 7.2),
# right beside house_c and behind the rim, they ran 2 blocks mostly away from the lens (heads only). Now: the door
# opens 20, shuts 40 ("afraid" 35, "of" 43; C.memo sq_door).
FLEE = (("armorer", (-8.3, 9.3), 2), ("shepherd", (-7.3, 9.9), 1))   # (role, spot, frame offset of the run)
FLEE_JOIN = 2              # their run joins TS.HOUSE_C_IN at its node (-9.0, 6.5): the step, the door, inside
STEVE_DIP = 11             # sq01: planted, his look down to the baby's middle takes this many frames (to the tail)
BABY_LOOK_OFF = 70.0       # the baby's nose at most this far from the lens (C.cheat): nose and the near eye show
# sq03: the baby starts 0.9 behind Steve (towers' push_baby) and, on "takes", runs three steps after them to stop with
# its centre this far behind his (0.7 clear of his legs: his half-width 0.3, its 0.15)
# CAMS "tilt" REDEFINED (sq04_tilt only): the lead's linear tilt with its START panned 3 degrees right (heading 150.8
# instead of 153.8; the same 36.7-block aim distance, the same pitch -8.5, the same end): the baby's head box at the
# cut was x 50-88 % (past the safe area's 82); the move is now an almost pure tilt (2.4 degrees of pan, 12.6 of tilt)
# (RE-FRAMED Dec 11: the tilt ends 0.7 higher (1.1 degrees more: the pod's glass roof reached y 10.7 %, under the top
# icons), and the lens cranes down 0.17 over the shot.) FIX PASS (Dec 11, the review's minor: the shot ended on a
# 40 %-wide soft blank pink box, the back of the baby's head, at the left centre, x 11-51 %): as it tilts the lens now
# DOLLIES BACK 1.4 (away from the baby, east-south-east) and trucks 0.65 to the right of the view: the head shrinks
# (3.4 -> 4.8 blocks) and slides to the lower left, ending a soft shape at x 8-38 % / y 44-58 % (30 % wide) with the
# tower and the sharp pod filling the frame. (Trucked 0.6 / 0.8 without the dolly it ended at x 0-41 / -10-32 %: a
# frame-edge shape, but outside the safe area's x 8 % for the hero box.)
TILT = dict(TC.CAMS["tilt"], target=(-22.39, 17.11, -4.87), pos1=(10.82, -0.74, 0.38), target1=(-21.85, 18.65, 3.3))
TILT_RACK = ("lives", 9)   # the rack to the pod: from "lives" over 9 frames (sharp on "top", 7 frames before the cut)
TILT_SIDE = 78.0           # sq04_tilt: the baby's nose this far from the lens on the cut (to its right: the profile)
WAVE_SIDE = 70.0           # sq05: until "do" its head is turned this far from the lens to the frame's left, tilted up
# CAMS "hat" REDEFINED (sq04_hat only): 300 mm instead of 200 from the same spot on the plaza, aimed at her head and
# drifting 0.12 down over the shot (a long lens floats: the sway on the aim is 0.05 at 37 blocks): her head and hat
# fill about half the width; with 200 mm the glass frames of the near wall and the roof and the pillar's stone top
# filled the frame around a small hat (the lead's tile)
HAT = dict(TC.CAMS["hat"], lens=300.0, target=(-20.5, 18.45, 11.47), target1=(-20.5, 18.45, 11.35), ease="linear",
           pos=(8.36, -2.07, 0.9))
# (pos, THE LAST PASS, Dec 12; the first look's flag (a) and two reviews: from the set's spot (9.3, -0.6) every ray
# behind her met the underside of ONE cloud slab 284-327 blocks away (17.5-19.6 degrees up, cloud height 96): a flat
# cream wall, the palest shot of the film (luma 162 against 118 / 96 either side). 1.75 blocks to the left of the
# aim (perpendicular to it, at her 36.7 blocks: her angle to the lens changes by 2.7 degrees) the gap between two cloud
# cells crosses behind her hat: blue sky at y 15-45 %, cloud above and below (scratchpad hat_sky.py ray maps of 180 /
# 196 / 212). 2.5 blocks over, the house's oak planks are 0.45 from the lens and fill it.)
HAT_SWAY = 0.05
# sq05: towers' "foot" axis (front three-quarter, south-east of the baby), 32 mm from 4.8 blocks, slowly pushing in
# (linear) to 2.3 blocks and down to the folded arms: on "wave" the frame has room above it for the game's jump (its
# head's top at the apex, z 2.2, at y 16 %); by "arms" .. "that" the folded arms are the middle of the frame.
# (WAVE_SIDE, fix pass: with its head 33 degrees off the lens and pitched up the 35 degrees the engine allows, the
# lens 0.3 below its eyes, the look read as a frontal look INTO the lens; turned 70 degrees to the frame's left it is
# a three-quarter profile with the nose up: it reads as looking up, away; on "do" it turns to the lens)
FOOT_CAM = dict(pos=(-16.63, 13.61, 0.6), target=(-20.5, 16.45, 0.72), pos1=(-18.57, 15.03, 0.5),
                target1=(-20.5, 16.45, 0.45), lens=32.0, fstop=2.8, ease="linear")
# (start, centre gap to Steve's at the stop, the word it runs on, its run in blocks/s). RE-TIMED (Dec 11): it runs on
# "takes" (it ran 5 frames after "grownups", 120-132, and its stop target was Steve's END position while he was still
# sliding on: centres 0.50 apart on 132, it ran into his heels); now it stops 0.7 clear of his legs while he rests
# between his two shoves, and his second shove carries Mom and him on away from it: "he only takes grownups"
PUSH_BABY = ("push_baby", 1.15, "takes", 3.0)
# sq03: where Steve lets go of the key (towers.push / push_route "release", the centre distance; towers' default 0.45).
# THE LAST PASS (Dec 12, the motion review's minor): at 0.45 he walked one tick deeper into her on each shove, and
# her 1.3-block route ends DEAD while he still coasts (push_route clamps her at the route's end): their centres were
# 0.32 / 0.27 / 0.27 apart on 137-142 (the game's boxes are 0.6 wide), his head inside her straw hat's brim, one
# lump with two heads on the frames into the tilt. At 0.5 he lets go as the boxes touch (both shoves), the same 1.3
# blocks fit (the route's last key 137.2), and he coasts to a stop 0.89 behind her: two figures on the cut. (The
# review's 0.55 fits only 1.2 blocks before the cut; the first contact, 0.36 on 109, comes from his approach and is
# the same at 0.45, 0.5, 0.55 and 0.6: towers.push_route measured for each, scratchpad lastpass/push_sim.py.)
PUSH_RELEASE = 0.5
# sq03: at baby height from the plaza's north side, 20 mm, panning with them (they move to the frame's right); the
# sun behind the lens lights their faces. (The set's b03 stood west of them, 18 mm: three small figures, and its pan
# ran on so Mom left the frame by the cut.) RE-FRAMED (Dec 11; the first check's MAJOR: with the 1.3-block push of
# the 43-frame shot the trio ended 0.6 east of where the fixed pan ended, the baby off the left edge 108-126 and at
# x 4-23 % on the cut): the lens 0.7 WEST of and 0.8 further back than the Nov 26 one (5.0, 10.4), so it sees the
# path a little from the front: the three are spread in depth as well as across (Mom 5.4, Steve 5.8, the baby 6.3-6.9
# blocks from the lens), Mom front three-quarter (hat brim, nose, both eyes), and the baby stays in the frame from
# the first frame to the last after it is left behind (tools.twentyminutes_geo: baby head x 23-35 / 25-38 / 16-29 %,
# Mom 49-74 / 51-78 / 51-79 % at 100 / 118 / 142, nothing between). Moving back from (5.0, 10.4) straight north put
# the lamp post / porch post at (6, 9) in the middle of the frame; from here it is a soft column at the left edge
# for the first frames and pans out.
PUSH_CAM = dict(pos=(4.3, 11.2, 0.5), target=(7.3, 6.0, 0.9), target1=(6.1, 6.0, 0.9), lens=20.0, fstop=2.8,
                ease="linear")
# sq02: Steve walks on from where he stopped, past the baby's north-north-east side, between it and the low sun
# (azimuth 62 = bearing 28, elevation 27), so his shadow falls toward it (the story's "his shadow crosses its face"):
# only on the first 3-4 frames, when he is sun-ward of it (measured Dec 11: a slight dimming at most). The lens
# is on the far side of his path, 2.7 from the baby at bearing 53 (north-east), 50 mm: the baby's face front
# three-quarter, his legs crossing the foreground right to left on "not".
# (RE-TIMED Dec 11: the walk goes on 2 blocks further along the same line, to the cut: the baby's head and then its
# body keep turning after him to the end; with the old end he stood still from 88 and the frame froze 11 frames)
STEVE_PAST = [(7.35, 2.64), (12.15, 0.9), (14.03, 0.22)]
# sq02: once his legs are out of the frame the baby's BODY turns after its head (the game's body rotation: a mob
# standing still brings its body round toward where its head looks once the head is turned far), by this share of the
# angle, from "not" + BODY_AFTER frames over BODY_TURN frames; it turns on the spot: it never steps back. (Fix pass:
# 12 / 18, 78-96, spread over the silence after the line; with 10 / 12 it ended on 88 and 88-99 were near-frozen.)
BODY_SHARE, BODY_AFTER, BODY_TURN = 0.45, 12, 18
# sq01, sq04_tilt: the two the player took before Mom, already in the pod (the story's beat 4 cast: "cleric
# villager and librarian villager as shapes in the pod"), on their THREE places at the far glass, heads on the zombie
# (C.pod); small shapes behind the glass from the plaza (tools.twentyminutes_probe "missing" found the pod's places
# empty). Mom joins them from sq04_tilt on (at the front glass). Not in sq04_hat (see there).
POD_PAIR = (("cleric", "back_1"), ("librarian", "back_2"))
# sq02's own camera: 2.7 from the baby at bearing 53, 45 mm f/2, a linear push of 0.2 toward it over the shot
# (doubled in the fix pass: the tail had too little life)
FACE_CAM = dict(pos=(9.02, 3.15, 0.72), target=(6.40, 1.13, 0.45), lens=45.0, fstop=2.0,
                pos1=(8.86, 3.03, 0.70), ease="linear")


def _track_points(c, f0, f1, point_at, step=2):
    """Keep c's head on point_at(f) (a point that moves with the frame) from f0 to f1 in ONE smooth curve, re-aimed
    every `step` frames (Character.track, for a cheated look). Key look_at(f0, point_at(f0), ease=0) first."""
    yk, pk = [(f0, None)], [(f0, None)]
    f = f0 + step
    while f < f1:
        yaw, pitch = c._aim(point_at(f), f)
        yk.append((f, yaw))
        pk.append((f, -pitch))
        f += step
    yaw, pitch = c._aim(point_at(f1), f1)
    yk.append((f1, yaw))
    pk.append((f1, -pitch))
    CH._segment(c.head, CH._ROT, 2, yk, "BEZIER")
    CH._segment(c.head, CH._ROT, 0, pk, "BEZIER")
    return f1


def _first_frame(c, f0, f1, test):
    """The first frame in f0..f1 at which test(c.pos_at(frame)) holds (f1 when it never does)."""
    for f in range(int(f0), int(f1) + 1):
        if test(c.pos_at(f)):
            return f
    return int(f1)


def sq01_afraid(st, s, C, nar):
    """BEAT 1  "In this village, everyone is afraid of the player."   frames 1-59 (59 f, 2.46 s), sky gold. The film's
    FIRST shot.
    Words: In 8, this 9, village 13, everyone 25, is 33, afraid 35, of 43, the 44, player 45. The voice ends on 53 (the
    pause after the line is 0.40 s).
    Before: the film's start; after: sq02_imnot.

    STORY: Hook. Camera at baby height on the path by the well, long lens. Steve walks across the square straight at
    the lens. Behind him an armorer and a shepherd turn and hurry to a house, and the door shuts behind the second. In
    the lower middle of the frame, above the caption band, a baby villager stands still, three-quarter from behind so
    its nose shows, and tilts its big head up as he comes. The glass tower is a soft bright shape above the roofs.
    Cast: Steve (the player), baby villager (narrator), armorer villager, shepherd villager. Effects: house door
    closing, iron farm tower out of focus in the background.

    MUST BE SEEN, ON WHICH WORD
      frame 1           already moving: Steve walking at the lens (at speed), the push; the armorer and the shepherd
                        as WHOLE figures in the open plaza in front of the tower's pillar (x 41-55 %, y 35-45 %, just
                        above the baby's head), faces to the lens, their heads on him
      2-12              they turn from him and hurry left across the frame (profile, running)
      "everyone" .. "afraid"  into house_c: its door (x 15-22 %, inside the safe area) opens 20 for the first, the
                        second goes in, it SHUTS behind the second on 40 ("afraid" 35, "of" 43)
      "player" 45       Steve planted 2 blocks short of the baby, looking down at it, at the frame's right
      the whole shot    the baby lower middle, above the caption band, its nose and near eye (profile), its head
                        tilting up as he comes; the tower a bright shape above the roofs
      the tail 46-59    the push goes on (the baby's head grows to 39 % wide); Steve's head drops to its middle 46-57
    OWNED (this sequence's): CAMS "plaza" (PLAZA: sq01 only), PLACES "baby_square".
    NEIGHBOURS: first shot of the film; after, sq02_imnot (the baby's face, Steve's legs crossing).
    THE REVIEW'S MAJOR (Dec 11, fixed here, not left to the lead): "the adults' flight and the door shutting do not
      read; this framing cannot show them" (heads only behind the well's rim, the door at x 7-13 %). True of a lens at
      z 0.7: the rim (one block high, 6.8 blocks out) hid z < 1.56 at the adults' 19 blocks and the baby's head covered
      the horizon band at x 26-67 % (the reviewer's 9 spots). PLAZA is this sequence's: it is now 30 mm with the lens
      at z 1.2 (the top of the baby's head; see PLAZA), the adults start in the open (FLEE), and the door is inside the
      safe area. The cost: the story's "long lens" (40 mm before) is now 30 mm (with the lens above the head the pod
      stays in the frame only that way), and the lens is at the top of the baby's head, not at its eyes.
    KNOWN: the two are 19-22 blocks out (house_c is the only door in this view): whole figures about 8 % of the
      frame's height (faces 20 px at 540x960); from the well's corner on (x < 45 %, frames 9-40) the rim hides them
      below the hips. The pod (people's heads y 12-16 %) holds the cleric and the librarian (POD_PAIR), not Mom (she
      is taken in sq03). The well's corner post is a soft column at the far left edge.
    NOW (Dec 11, fix pass): PLAZA (30 mm f/4, the lens at z 1.2, aimed 7.4 degrees down, a linear push of 0.4 toward
      the baby and 0.12 down), focus on the baby. Steve along STEVE_IN from (-0.51, 6.92): 7.0 blocks at the game's
      walk, at speed on frame 1, his last stride about 40, planted (within 0.05) on 43, still from 45 ("player"; the
      walk's last key 46); he watches the baby from "afraid" - 6 and, planted, looks it up and down (his head drops to
      its middle from 46 over STEVE_DIP 11 frames, to 57). The baby's head on his eyes, cheated to BABY_LOOK_OFF 70
      from the lens, tilting up from +6 to +26 degrees. The armorer at (-8.3, 9.3) and the shepherd at (-7.3, 9.9)
      look at him from frame 1, turn and run (FLEE: f0 + 2 / f0 + 1, 4.4 blocks/s) south along house_c's east side
      and in; the door opens 20 and shuts 40 (C.memo sq_door (20, 40, 43, 46)). POD_PAIR in the pod. Hero: the baby.
    MEASURED (Dec 11, fix pass; tools/twentyminutes_square_probe, tools/twentyminutes_geo, tools/twentyminutes_probe
      heroes, C.memo): the baby's head box x 33-63 / y 45-59 % (1), 29-63 / 42-59 (30), 24-63 / 40-59 (59), its nose
      70 degrees off the lens all shot; the armorer's / shepherd's heads x 42-46 / 49-55 %, y 36-39 % on 1 (faces 12 /
      9 degrees off the lens, eye lines clear), x 25-31 / 31-37 % on 14 (profiles, 81 / 91 degrees, clear), in the
      door 20-38; Steve's head x 62-68 / y 35-38 % (1), 54-72 / 24-36 % from 45 to the cut (his arm to x 80 %); the
      pod's heads y 12-16 %. Frame differences 47-59 (out/preview/twentyminutes/270x480_5spp): mean 1.1-1.2 with 1.5 %
      of pixels changing (the review measured 0.25-0.51 and at most 0.14 % on the old push). Stills (540x960 / 16 spp,
      looked at): out/test/twentyminutes_sqfx_sq01_afraid_1 / _12 / _24 / _40 / _45 / _59 (+ _zones): the two whole
      figures facing the lens in front of the pillar, Steve walking at the right (1); the two running left, heads and
      shoulders over the rim (12); the first in the open doorway (24); the door shut, Steve big at the right (40);
      Steve planted looking down, the door shut at x 15-22 % (45). Sheets: out/test/check_twentyminutes_square_fix/
      sq01_all.png (every frame) and sq01_flight.png (the background crop, every second frame 1-45: the flight and
      the door). tools/twentyminutes_palette 45: every check ok (hero baby x 26-60 / y 42-59 %, 100 % inside).
    """
    f0, f1, v = s.frame_start, s.frame_end, C.v
    baby = C.actor("baby", "sq")
    steve = C.actor("steve", "sq")
    adults = [(C.actor(role, "sq"), spot, delay) for role, spot, delay in FLEE]
    # place() everybody on the first frame, then the looks
    C.put(baby, f0, "baby_square", yaw=C.yaw("tm_baby_square"))
    steve.place(f0, C.stand(STEVE_IN[0]), TC.yaw_to(STEVE_IN[0], STEVE_IN[1]))
    for c, spot, _d in adults:
        C.put(c, f0, spot, toward=STEVE_IN[0])          # they stand facing the player coming across the plaza
    # Steve: at speed on frame 1, straight at the lens, slowing to a stop 2 blocks short of the baby on "player"
    steve.walk(f0, [C.stand(p) for p in STEVE_IN], ramp=(False, True))
    stop = _first_frame(steve, f0, f1, lambda p: (p.x - STEVE_IN[1][0]) ** 2 + (p.y - STEVE_IN[1][1]) ** 2 < 1e-4)
    planted = _first_frame(steve, f0, f1,
                           lambda p: (p.x - STEVE_IN[1][0]) ** 2 + (p.y - STEVE_IN[1][1]) ** 2 < 0.05 ** 2)
    steve.look_at(f0, (STEVE_IN[1][0], STEVE_IN[1][1], 1.62), ease=0)        # eyes ahead while he walks
    steve.watch(C.at(s, "afraid") - 6, planted + 2, baby, ease=10)           # ... down at the baby from "afraid"
    # planted, he looks it up and down (his head drops from its eyes to its middle: the frame's last motion besides
    # the push; the baby's head, on his eyes, follows the small dip)
    bp0 = baby.pos_at(f0)
    steve.look_at(planted + 3, (bp0.x, bp0.y, bp0.z + 0.35), ease=STEVE_DIP)
    # the baby: its head on him all shot, cheated to BABY_LOOK_OFF from the lens (its body is 99 degrees off the
    # lens: from behind its looked-at-him head was a blank pink box), so its nose and near eye show; it tilts up
    # as he comes (his eyes rise from 4 to 25 degrees above its own)
    cam_pos = PLAZA["pos"]

    def at_him(f):
        return C.cheat(baby, f, tuple(steve.eye_point(f)), cam_pos, max_off=BABY_LOOK_OFF)

    baby.look_at(f0, at_him(f0), ease=0)
    _track_points(baby, f0, f1, at_him, step=3)
    # the two adults: heads on him from frame 1, turn and hurry into house_c; the door snaps open before the first
    # and shuts behind the second, on "afraid"
    ins = []
    for c, spot, delay in adults:
        c.look_at(f0, steve, ease=0)
        c.track(f0, f0 + delay, steve, step=3, ease=2)
        route = [C.stand(spot)] + [tuple(p) for p in TS.HOUSE_C_IN[FLEE_JOIN:]]
        ins.append(c.walk(f0 + delay, route, run=True))
    first_at_door = _first_frame(adults[0][0], f0, f1, lambda p: p.x < -9.3)
    last_in = _first_frame(adults[1][0], f0, f1, lambda p: p.x < -11.25)
    v.door_open("house_c", first_at_door - 2, open=True, frames=1)
    v.door_open("house_c", last_in + 2, open=False, frames=1)
    C.memo["sq_door"] = (first_at_door - 2, last_in + 2, planted, stop)   # door open, shut, Steve planted, last key
    st.use(s, baby, steve, *[c for c, _s, _d in adults])
    C.pod(s, "sq", POD_PAIR)                       # the two already in the farm (small, soft, at the top)
    C.cam(s, None, focus=baby.head, **PLAZA)
    st.hero(s, "baby", baby)
    C.lights(s, "square")


def sq02_imnot(st, s, C, nar):
    """BEAT 2  "I'm not."   frames 60-99 (40 f, 1.67 s), sky gold.
    Words: I'm 62, not 66. The voice ends on 75 (the pause after the line is 1.15 s).
    Before: sq01_afraid; after: sq03_grownups.

    STORY: About 1.7 seconds; the pause after the line is opened to fill the shot. Tight on the baby's face from the
    front, three-quarter, in the upper half of the frame, head tilted up. Steve's legs stride through the foreground
    and his shadow crosses its face. It does not step back. Its head turns to follow him.
    Cast: baby villager (narrator), Steve (legs only). Effects: Steve's shadow passing over the baby.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the baby's face, already looking at him (its head moving); his torso entering from the right
      "not" 66          his legs cross the foreground (61-68: a blur of blue across the lower half); the baby does NOT
                        step back
      to the end        its head, then its body on the spot, follow him (he has walked behind the lens)
    SHARED: PLACES "baby_square" (the same spot as sq01). Own camera FACE_CAM (north-east of the baby, 45 mm f/2).
    NEIGHBOURS: before, sq01_afraid (Steve planted over the baby at the right); after, sq03_grownups (the push).
    RISKS / KNOWN: "his shadow crosses its face": his path is on the sunny (north-north-east) side, so his shadow
      falls toward the baby, but only on the first frames (60-63, when he is sun-ward of it, 1.8 blocks away) and then
      sweeps off to its side: in the stills (_60 vs _70) it reads at most as a slight dimming of the top of its head:
      not had as a visible beat; the legs are the beat. Between
      the cut and frame 1 he has walked on 2.35 blocks from where he stood in sq01 (an ellipsis across the cut: he
      cannot pass the lens on "not", 6 frames in, from a standstill).
    NOW (Dec 11, fix pass): FACE_CAM (a 0.2-block linear push, doubled in the fix pass; handheld 0.004), focus on the
      baby. Steve along STEVE_PAST at the game's walk from the cut, at speed, on past the old end 2 blocks further
      (14.03, 0.22) so he is still walking on the cut; level with the baby's north-north-east on "not". The baby's head
      on his eyes, cheated to 70 from the lens; from "not" + BODY_AFTER 12 (78) its body turns on the spot BODY_SHARE
      0.45 of the way toward him over BODY_TURN 18 frames, to 96 (the game's body rotation: a standing mob brings its
      body round after its head), -32 degrees (C.memo sq_body (78, 96, -32.1)). The review's minor (88-99 nearly
      frozen: the turn ended on 88, Steve out of frame since 68, a 0.1-block push) is answered by the longer turn and
      the doubled push; the last 3 frames are the calmest. Hero: the baby.
    MEASURED (Dec 11, fix pass; tools/twentyminutes_square_probe, tools/twentyminutes_probe heroes): the baby's head
      box x 29-75 / y 28-54 % (60), 27-79 / 28-52 (79), 26-79 / 28-52 (99), its nose 20-44 degrees off the lens (front
      three-quarter) all shot; his legs x -84..158 % on 64 and gone left of the frame by 68. Frame differences
      (out/preview/twentyminutes/270x480_5spp) 85-95: mean 0.49-0.68 with 0.35-0.73 % of pixels changing (the review:
      0.36-0.48 and 0.02-0.17 % on 88-99); 96-99: 0.42-0.46 / 0.10-0.23 % (the push only, before the cut). Stills
      (540x960 / 16 spp, looked at): out/test/twentyminutes_sqf_sq02_imnot_62 / _66 (+ _zones): his teal arm across
      half its face on 62, his blue legs blurred across the lower half and its face clear on 66;
      out/test/twentyminutes_sqfx_sq02_imnot_94 / _99 (+ _zones): its body turned toward him on the spot, its face
      front three-quarter. Sheet: out/test/check_twentyminutes_square_fix/sq02_all.png.
      tools/twentyminutes_palette 94: every check ok (hero baby x 30-78 / y 29-51 %, 100 % inside).
    """
    f0, f1 = s.frame_start, s.frame_end
    baby = C.actor("baby", "sq")
    steve = C.actor("steve", "sq")
    C.put(baby, f0, "baby_square", yaw=C.yaw("tm_baby_square"))
    a, b = (C.stand(p) for p in STEVE_PAST[:2])
    steve.place(f0, a, TC.yaw_to(a, b))
    # he walks at the game's speed from the cut and is level with the baby's north-north-east (its face in his
    # torso's shadow) on "not"; past the lens he walks out of the frame's left edge
    c_end = C.stand(STEVE_PAST[2])
    steve.walk(f0, [a, b, c_end], ramp=(False, False))
    steve.look_at(f0, (b[0] + 1.0, b[1] - 0.36, 1.62), ease=0)        # he looks where he walks: never at it
    # the baby's head follows him, cheated to BABY_LOOK_OFF from the lens while he is behind its shoulder; tilted up;
    # once he is out of the frame its body turns on the spot after its head (BODY_SHARE of the way toward him)
    cam_pos = FACE_CAM["pos"]

    def at_him(f):
        return C.cheat(baby, f, tuple(steve.eye_point(f)), cam_pos, max_off=BABY_LOOK_OFF)

    baby.look_at(f0, at_him(f0), ease=0)
    ft = C.at(s, "not") + BODY_AFTER
    y0 = baby.yaw_at(ft)
    want = TC.yaw_to(tuple(baby.pos_at(ft)), tuple(steve.pos_at(f1)))
    baby.turn(ft, y0 + BODY_SHARE * ((want - y0 + math.pi) % (2.0 * math.pi) - math.pi), ease=BODY_TURN)
    _track_points(baby, f0, f1, at_him, step=2)
    C.memo["sq_body"] = (ft, ft + BODY_TURN, round(math.degrees(baby.yaw_at(ft + BODY_TURN) - y0), 1))
    st.use(s, baby, steve)
    C.cam(s, None, focus=baby.head, handheld=0.004, **FACE_CAM)
    st.hero(s, "baby", baby)
    C.lights(s, "square")


def sq03_grownups(st, s, C, nar):
    """BEAT 3  "He only takes grownups."   frames 100-142 (43 f, 1.79 s), sky gold.
    Words: He 102, only 104, takes 109, grownups 115. The voice ends on 126 (the pause after the line is 1.2 s: the
    tilt of sq04 starts in it).
    Before: sq02_imnot; after: sq04_tilt.

    STORY: Side-on at baby height. Steve walks into the back of Mom, a farmer in a straw hat, and pushes her step by
    step along the path toward the tower, the way players move villagers. Her head is turned to give hat brim and nose
    in profile. The baby runs three steps after them, 0.7 block clear of his legs, and stops. He passes it without
    turning his head.
    Cast: Steve (the player), Mom (farmer villager, straw hat), baby villager (narrator). Effects: villager pushed
    along by the player (slow continuous shuffle), baby run and stop.

    MUST BE SEEN, ON WHICH WORD
      frame 1           already moving: Steve shoving her (towers.push, his first shove 100-117), the pan
      "takes" 109       the baby runs after them: three short steps, 109-118
      "grownups" 115    Mom's straw hat, brim and nose (front three-quarter), x 54-80 %; the baby stopping
      to the end        his second shove (124-136) carries Mom and him on; the baby stays, 0.7 clear of his legs where
                        it stopped and 1.8 behind him (centres) on the cut: left behind
    SHARED: none (towers' push_baby, tower_push_square). Own camera PUSH_CAM.
    NEIGHBOURS: before, sq02_imnot; after, sq04_tilt (Mom at the top of the tower).
    KNOWN (the set builder, and the lead's geo probe): towers.push keys the WHOLE route at about 0.9 blocks/s and keys
      past the shot's end override the next shot's place(): push only as far as the shot lasts (_push_length: the
      longest route whose last key is 2 frames before the cut: 1.3 blocks, two shoves). towers.push place()s both ON
      its frame: start it ON f0. In sq03 (on the plaza, before the pod) Mom may look where the push takes her.
      The story says "side-on": from the north side at the lens' 20 mm the three span 2.6 blocks at the end (Mom 5.2,
      the baby 7.8), wider than the safe area (the first check's MAJOR); the lens is now west of them and sees the
      path a little from the front (see PUSH_CAM): still side-on to the push, Mom's face three-quarter.
    NOW (Dec 12, the last pass): PUSH_CAM (4.3, 11.2, 0.5) 20 mm f/2.8, a linear pan from (7.3, 6.0) to (6.1, 6.0),
      focus on Mom. towers.push of 1.3 blocks from f0 with release=PUSH_RELEASE 0.5 (he lets go as the boxes touch;
      towers' 0.45 drove him one tick deeper into her and, her route ending dead under his coast, left their centres
      0.27-0.32 apart on 137-142: his head inside her hat's brim on the frames into the tilt, the motion review's
      minor): Mom 6.50 -> 5.20, Steve 8.00 -> 6.09, two shoves (Steve walks 100-117 and 124-136; Mom slides 107-119
      and 125-134), the route's last key 137. Mom's head on the pod (WNW, 18 degrees up: the place the push takes
      her). Steve's eyes level along the path, never on the baby. The baby on push_baby (8.9, 6.0), 0.9 behind Steve,
      head on Mom; on "takes" it runs (PUSH_BABY: 3.0 blocks/s, run gait) to 1.15 behind Steve's centre where he rests
      between shoves (0.7 clear of his legs), stops on 118 at x 7.83 and stays (C.memo sq_push). Hero: Mom.
    MEASURED (Dec 12, the last pass; scratchpad lastpass/push_gap.py on the built film, tools/twentyminutes_geo,
      tools/twentyminutes_probe heroes / cams): the centre gap Steve-Mom (the game's boxes 0.6 wide) 0.38 / 0.36 on
      108-109 (the first contact, his eyes behind her head on 109: one tick of the shove), 0.83 resting 117-124, 0.51 /
      0.50 / 0.49 on 128-130 (the second shove), 0.87-0.89 from 134 to the cut (was 0.32 / 0.27 / 0.27 on 137-142);
      Mom's head box x 49-74 / y 37-48 % (100), 51-76 (118), 52-79 (142); Steve's head x 45-56 / y 40-46 % on 118 and
      142, clear of her; the baby's head x 19-31 (109), 27-40 (118), 15-29 (142), y 49-55 %; the centre gap
      baby-Steve 0.90 (100), 1.15 (118, the stop), 1.83 (142: left behind; 2.33 when Steve stood inside Mom);
      heading -60.1 -> -70.6. Stills of the last pass (540x960 / 16 spp, + _zones, looked at):
      out/test/twentyminutes_review_fix_sq03_grownups_130 / _136 / _142: two figures on the cut, his face behind her
      brim's back corner, 0.89 behind her. tools/twentyminutes_palette 136: every check ok (hero Mom x 58-77 / y 38-46
      %). Earlier stills (540x960 / 16 spp, looked at): out/test/twentyminutes_sqf_sq03_
      grownups_100 / _109 / _115 / _124 / _139 (+ _zones): the porch post a soft column at the left edge for the first
      frames (pans out), the trio in the middle at y 38-57 %, Mom's hat and nose and green eye on 115, the baby left
      behind at x 18-30 % on 139. tools/twentyminutes_palette 115: every check ok (hero Mom x 58-76 / y 39-46 %).
      Tried: the lens straight back to (5.6, 11.5) put the lamp / porch post at (6, 9) across the middle of the frame
      and hid the baby (out/test/twentyminutes_sqscout_sq03_grownups_100_v0 / _v1 are this lens).
    """
    f0, f1, v = s.frame_start, s.frame_end, C.v
    steve, mom = C.actor("steve", "sq"), C.actor("mom", "sq")
    baby = C.actor("baby", "sq")
    r0 = v.paths["tower_push_square"][0]
    route = [tuple(r0), (r0[0] - _push_length(f1 - 2 - f0), r0[1], r0[2])]
    towers.push(steve, mom, f0, route, release=PUSH_RELEASE)     # place()s both ON f0
    C.put(baby, f0, PUSH_BABY[0], toward=r0)
    end = mom.pos_at(f1)
    # Mom: her head up and to the side, toward the tower she is pushed to (WNW, 18 degrees up): the straw hat's
    # brim and her nose to the lens three-quarter (she may look where the push takes her: before the pod)
    pod = C.A["pod_target"]
    mom.look_at(f0, pod, ease=0)
    _track_points(mom, f0, f1, lambda f: pod, step=4)
    # Steve looks where he pushes, never at the baby (eyes level along the path)
    steve.look_at(f0, (end.x - 6.0, end.y, 1.62), ease=0)
    # the baby: its head on Mom; on "takes" it runs three short steps after them and stops 0.7 clear of Steve's legs
    # while he rests between shoves (his position where it stops: two passes), its head still on her; his second
    # shove carries them on and it stays
    baby.look_at(f0, mom, ease=0)
    fb = C.at(s, PUSH_BABY[2])
    here = baby.pos_at(fb)
    e = fb + 8
    for _i in range(2):
        stop = (steve.pos_at(e).x + PUSH_BABY[1], here.y, here.z)
        e = fb + int(round(abs(here.x - stop[0]) / PUSH_BABY[3] * TC.FPS))
    baby.track(f0, fb, mom, step=3, ease=2)
    e = baby.walk(fb, [tuple(here), stop], speed=PUSH_BABY[3], run=True)
    baby.track(e, f1, mom, step=3, ease=3)
    C.memo["sq_push"] = (fb, e, round(stop[0] - steve.pos_at(e).x, 2), tuple(round(c, 2) for c in end),
                         tuple(round(c, 2) for c in stop))
    st.use(s, steve, mom, baby)
    C.cam(s, None, focus=mom.head, **PUSH_CAM)
    st.hero(s, "mom", mom)
    C.lights(s, "square")


def _push_length(frames):
    """The longest push (blocks, towers.push "tap") whose last key falls within `frames` frames: towers.push keys the
    WHOLE route, and a key after the shot's end overrides the next shot's place() (measured: with 0.85 blocks per
    second of shot from f0, Mom was still being pushed on the plaza in sq04_tilt, 8 blocks from the lens)."""
    total = 3.0
    while total > 0.3:
        track = towers.push_route(total, release=PUSH_RELEASE)
        if track[-1][0] * towers.TICK <= frames:
            return total
        total -= 0.1
    return total


def sq04_tilt(st, s, C, nar):
    """BEAT 4  "My mom lives at the top of his" (of: My mom lives at the top of his glass tower now.)   frames 143-179
    (37 f, 1.54 s), sky gold. The shot starts in the silence after "grownups", 12 frames before "My".
    Words: My 155, mom 158, lives 163, at 168, the 169, top 171, of 176, his 178.
    Before: sq03_grownups; after: sq04_hat (the cut inside the line, before "glass").

    STORY (beat 4, the first of its two shots): Over the baby's shoulder, slow tilt up from the well and the bell to the
    iron farm tower above the roofs: stone pillar, low glass pod with lantern light, an orange glow under the platform
    rim, a brown zigzag of dirt blocks up its flank. At the front glass the straw hat, in profile, looking sideways at
    something inside the pod, not down. Rack focus from the baby to her.
    Cast: baby villager (narrator), Mom (farmer villager, straw hat), cleric villager and librarian villager as shapes
    in the pod. Effects: iron farm tower exterior, lantern in the pod, lava glow under the platform rim, dirt staircase
    visible on the tower's flank, rack focus.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the tilt already moving (linear), aimed down past the baby's shoulder at the ground, the well's
                        mossy wall at the left, the baby in profile (nose and eye), the tower above the frame
      "mom" .. "lives"  the tower entering from the top; the baby's head turning up to it
      "lives" .. "top"  the focus racks from the baby to the pod (163 -> sharp on 172, "top" 171)
      the last frames   the pod in the upper part of the frame, inside the safe area (its glass roof y 15 %), sharp,
                        with Mom at the front glass and the two shapes behind her
    OWNED (this sequence's): CAMS "tilt" (TILT), PLACES "baby_square".
    NEIGHBOURS: before, sq03_grownups; after, sq04_hat: THE CUT INSIDE THE LINE (before "glass") to the straw hat.
    FALLBACKS APPLIED (story risk "MOM AT THE TOP OF THE TOWER"): from the square she is a few pixels: the cut inside
      the line to the 300 mm straw hat (sq04_hat). The orange glow under the rim and the dirt zigzag CANNOT be seen
      from the square (the slot is behind the pod's west side, the stairs on its back): they are seen in gm09-gm11 and
      gp13 instead. The bell (-1.5, -2.5) is 36 degrees left of the tilt's start: the well only.
    NOW (Dec 11, fix pass): TILT: the lead's linear tilt (heading 150.8 -> 149.4, pitch -8.5 -> +4.1, 12.6 degrees
      over 37 frames) ending 1.1 degrees higher than the lead's, while the lens DOLLIES BACK 1.4 (east-south-east,
      away from the baby), trucks 0.65 to the right of the view and cranes down 0.17 (pos1 (10.82, -0.74, 0.38)): the
      baby's head shrinks and slides to the lower left as the tower comes in. Focus on the baby (3.4 -> 4.1 blocks),
      racked to the pod's front from "lives" over 9 frames (TILT_RACK; sharp on 172, "top" 171). The baby: its nose
      TILT_SIDE 78 degrees from the lens at the start (profile against the well's wall), on "mom" its head turns up to
      the pod (ease 14, the back of its head, soft by then). Mom on mom_glass on the zombie (C.on_zombie), the zombie
      in its cell, POD_PAIR on back_1 / back_2. Hero: the baby. The review's minor (the shot ended on a 40 %-wide soft
      blank pink box at the left centre, x 11-51 %) is answered by the dolly and the truck: the head ends 30 % wide in
      the lower-left corner of the safe area. (The reviewer's 0.5-0.6 truck alone left the head box at x 0-41 %,
      outside the safe area for the hero; trucked 0.8 it was a frame-edge shape at x -10-32 %.)
    MEASURED (Dec 11, fix pass; tools/twentyminutes_square_probe, tools/twentyminutes_probe heroes / cams, C.memo
      sq_rack): the baby's head box x 40-77 / y 19-38 % (143), 26-53 / 32-47 (161), 13-44 / 39-55 (172), 8-38 / 44-58
      (179); Mom's eyes x 53 / y 24 % on the cut (y -4 on 143: the tower enters from the top); the rack 163 -> 172
      (focus 37.6 from 172). Stills (540x960 / 16 spp, looked at): out/test/twentyminutes_sqf_sq04_tilt_143 (+ _zones):
      the profile with nose and green eye at the well's wall; out/test/twentyminutes_sqfx_sq04_tilt_168 / _179
      (+ _zones): the tower in, the pod sharp at the top (its glass roof y 16 %, Mom at the front glass, the two shapes
      behind her), the baby's head a smaller soft shape in the lower-left corner over house_c (179). Sheet:
      out/test/check_twentyminutes_square_fix/sq04t_all.png. tools/twentyminutes_palette 176: every check ok (hero
      baby x 10-38 / y 43-57 %, 100 % inside).
      THE LAST PASS (Dec 12): the small orange patch under the platform's west edge beside house_c's roof (x 35-43 % /
      y 17-35 % on 143-179, and in sq01 1-59 at x 35-43 / y 20-27 %) in every preview before Dec 12 was NOT the glow
      this docstring says cannot be seen: it was the lava blade seen from BELOW through the kill slot's open inner side
      (geometry the game cannot have; the truth review). The set's SLOT_WALL closes the slot: stone there now (the
      Dec 12 preview against the Dec 11 mp4, scratchpad takeover/diffold.py; the frames otherwise unchanged).
    """
    f0, f1 = s.frame_start, s.frame_end
    baby = C.actor("baby", "sq")
    mom = C.actor("mom", "sq")
    bp = C.put(baby, f0, "baby_square", yaw=C.yaw("tm_baby_square"))
    C.put(mom, f0, "mom_glass")
    # the baby: on the cut its head is turned to its right, level, the nose TILT_SIDE degrees from the lens (its
    # profile against the well's wall: from behind, looking at the pod, it was a blank pink box at 165 degrees);
    # on "mom" it turns and lifts its head to the pod over 14 frames (the head stops 70 degrees from its body: from
    # here a lost profile tipped back, the back of its head, soft by then) and holds it there
    eye = baby.eye_point(f0)
    lens = TILT["pos"]
    b = math.atan2(lens[0] - eye.x, lens[1] - eye.y) - math.radians(TILT_SIDE)
    baby.look_at(f0, (eye.x + 2.0 * math.sin(b), eye.y + 2.0 * math.cos(b), eye.z - 0.15), ease=0)
    up = C.at(s, "mom")
    baby.look_at(up, C.A["pod_target"], ease=14)
    C.on_zombie(mom, f0, until=f1)
    C.zombie(s, "sq", look=mom)
    C.pod(s, "sq", POD_PAIR)
    st.use(s, baby, mom)
    C.cam(s, None, focus=baby.head, **TILT)
    sharp = C.rack(s, TC.TS.POD_FRONT, C.at(s, TILT_RACK[0]), frames=TILT_RACK[1])
    C.memo["sq_rack"] = (C.at(s, TILT_RACK[0]), sharp)
    st.hero(s, "baby", baby)
    C.lights(s, "square")


def sq04_hat(st, s, C, nar):
    """BEAT 4  "glass tower now." (of: My mom lives at the top of his glass tower now.)   frames 180-212 (33 f, 1.38
    s, the film's shortest), sky gold.
    Words: glass 180, tower 187, now 194. The voice ends on 199 (the pause after the line is 0.65 s).
    Before: sq04_tilt; after: sq05_wave.

    STORY (beat 4, the second shot: the story's own fallback "cut inside the line to a long-lens view of the straw hat
    at the glass"): At the front glass the straw hat, in profile, looking sideways at something inside the pod, not
    down.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the straw hat in profile behind the glass (the drift and the sway: something moving)
      "glass" .. "now"  her face and nose in profile, clear of pane lines, the glass roof's frames above her (it reads
                        as glass); her head on the ZOMBIE (sideways, not down): from here on, every frame of Mom in the
                        pod has her head on C.zombie_eye
    OWNED (this sequence's): CAMS "hat" (HAT: 300 mm instead of the set's 200 mm, 1.75 blocks left of the set's spot
      on the plaza: see HAT's pos).
    NEIGHBOURS: before, sq04_tilt (the same line, the cut before "glass"); after, sq05_wave (the foot of the tower).
    KNOWN (the set builder): every pane between the lens and her head, face and shoulders is hidden (C.panes, n=3);
      the frames of the roof and the far walls stay, so it reads as glass. POD_PAIR is NOT here: at 300 mm the
      cleric's robe and the librarian's hat stuck out beside her, cut by her and the pod's floor (clutter, not
      people: out/test/twentyminutes_sqpod_sq04_hat_196.png).
    NOW (Dec 12, the last pass; the Nov 26 staging kept: one held image fits the 33 frames): HAT 300 mm f/2.8 from
      (8.36, -2.07, 0.9), 1.75 blocks left of the set's spot (9.3, -0.6), aimed at her head (the first look's flag (a)
      and two reviews: from the set's spot every ray behind her met ONE cloud slab's underside, a flat cream wall, the
      film's palest shot; from here the gap between two cloud cells, blue sky, crosses behind the glass roof and the
      right of her hat), a linear 0.12 drift down (0.004 a frame), handheld HAT_SWAY 0.05; focus on Mom; Mom on
      mom_glass on the zombie (C.on_zombie); the zombie in its cell (out of the frame: its cobblestone cell's edge at
      the right); the panes on the lines to her hidden. Hero: Mom.
    MEASURED (Dec 12, the last pass; tools/twentyminutes_probe heroes / looks, scratchpad lastpass/hat_sky.py ray
      maps): Mom's head box x 24-77 / y 33-57 % (180), 22-75 / 32-55 (196), 24-77 / 30-54 (212) (the box holds the
      hat's brim; her face x 45-60 %); her look misses the zombie's eyes by 0.0 degrees (looks); the rays that meet no
      cloud (blue sky) form a diagonal band from x 70-100 % at y 15 % to x 0-95 % at y 30-35 %, and beside her head at
      the right down to y 45 %, on 180, 194 and 212 alike (from the set's spot only x 60-85 / y 30-35 and a sliver at
      x 25-35 / y 45). On the preview (tools/check_twentyminutes_review_viewer_luma): whole-frame luma 162 / 160 / 159
      and saturation 0.13 on 180 / 194 / 212 (162 / 0.11 from the set's spot), behind her (x 0-85 / y 0-40 %) 193 /
      0.16 on 180 (200 / 0.12): still the brightest shot of the film (179: 130, 213: 100), the game's cloud, but the
      roof's cyan frames now cross blue sky (it reads as glass) and the yellow brim meets blue. Stills of the last pass
      (540x960 / 16 spp, + _zones, looked at): out/test/twentyminutes_review_fix_sq04_hat_180 / _194 / _212;
      tools/twentyminutes_palette 194: every check ok (hero Mom x 26-70 / y 35-50 %). Tried: the lens also 0.75 lower
      (the band behind her face instead of the roof; the roof's frames back on cream) and 2.0-2.5 over (a house's oak
      planks 0.45-0.6 from the lens). The cut 179|180 stays: the tilt's last frame has the pod against the white cloud
      on the 40 mm, the hat on the 300 mm a part of the sky beside it (two lenses, two crops of one sky). Earlier
      still (540x960 / 16 spp, looked at): out/test/twentyminutes_sqf_sq04_hat_180 / _194 (+ _zones): the straw hat,
      nose and green eye in profile toward the zombie, the glass roof's grid above her, the pod floor's stone edge
      across her chest at y 62-90 % (her body in the caption band, not her face). tools/twentyminutes_palette 194:
      every check ok (hero Mom x 27-70 / y 35-50 %).
    """
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "sq")
    mp = C.put(mom, f0, "mom_glass")
    C.on_zombie(mom, f0, until=f1)
    C.zombie(s, "sq", look=mom)
    st.use(s, mom)                  # (not POD_PAIR here: at 300 mm the cleric's robe and the librarian's hat stuck
    #                                 out beside her, cut by her and the pod's floor: clutter, not people:
    #                                 out/test/twentyminutes_sqpod_sq04_hat_196.png)
    c = C.cam(s, None, focus=mom.head, handheld=HAT_SWAY, **HAT)
    # every pane of the near wall and the roof in the picture is hidden (a grid of lines from the lens to her depth):
    # only the far walls' frames stay behind her, so it reads as glass without lines across the frame
    d = (mp[0] - c["pos"][0], mp[1] - c["pos"][1])
    n = math.hypot(*d)
    right = (d[1] / n, -d[0] / n)
    eye = mom.eye_point(f0)
    pts = [(eye.x + a * right[0], eye.y + a * right[1], eye.z + b)
           for a in (-1.2, -0.9, -0.6, -0.3, 0.0, 0.3, 0.6, 0.9, 1.2)
           for b in (-1.0, -0.7, -0.4, -0.1, 0.2, 0.5, 0.8, 1.1, 1.4)]
    C.panes(s, c["pos"], pts, n=3)
    st.hero(s, "mom", mom)
    C.lights(s, "square")


def sq05_wave(st, s, C, nar):
    """BEAT 5  "I would wave, but our arms don't do that."   frames 213-262 (50 f, 2.08 s), sky gold.
    Words: I 215, would 217, wave 219, but 227, our 229, arms 232, don't 239, do 242, that 245. The voice ends on 251
    (the pause after the line is 0.60 s).
    Before: sq04_hat; after: ce06_bed.

    STORY: Full figure of the baby at the foot of the tower, front three-quarter, camera at its own height, the folded
    arms at the centre of the frame and the stone base behind it. Its head is tilted far up. It rocks forward, makes one
    small hop and lands. The arms never unfold. Hold a beat on the stillness.
    Cast: baby villager (narrator). Effects: baby hop, stone base of the tower.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the baby, head coming up (moving), the push already moving
      "I" .. "don't"    its head tilted far up and turned away to the frame's left (a three-quarter profile, nose up):
                        it looks up, away from us, at the tower above it
      "would" .. "wave" the try: one hop a fifth of a block forward (towers.hop: the game's jump, 0.42 up), in the air
                        216-231 (apex 222: its head's top y 15 %), so it is airborne through both words
      "arms" 232        landed (231), the folded arms still, never unfolding
      "do" .. "that"    nothing moves but the head: it gives up and turns to the lens (242-256, still tilted up: the
                        narrator's glance after the failed try), then the stillness
    SHARED: none (towers' foot_front). Own camera FOOT_CAM.
    NEIGHBOURS: before, sq04_hat (Mom at the glass); after, ce06_bed (inside the pod).
    RISKS (story "THE WAVE LINE"): a rock and a hop may not read as trying to wave. Fallback built in: the push ends
      tight on the folded arms for the second half of the line, nothing moving but the head.
    KNOWN: the pod is straight above the baby and behind its back (its body faces south-south-east, the head turns
      at most 70 degrees from it), and the engine pitches a head 35 degrees at most (engine/characters.py
      HEAD_PITCH_MAX; the game itself allows 90: a common request): it cannot look AT the pod. The review's minor
      ("the head looks into the lens, not tilted far up at Mom": 33 degrees off the lens, the lens 0.3 below its eyes,
      it read as a frontal look into the camera) is answered by turning the tilted head WAVE_SIDE 70 degrees to the
      frame's left until "do": the 35-degree tilt is seen in three-quarter profile, as a look up and away.
    NOW (Dec 11, fix pass): FOOT_CAM 32 mm f/2.8, linear push from 4.8 to 2.3 blocks and down to the arms (0.05 block
      a frame), focus on the baby. Its head up from f0 (ease 10, +23 -> +35 degrees by 223) and turned WAVE_SIDE 70
      degrees from the lens to the frame's left (its own right; 36 degrees from its body). The hop takes off on
      "would" - 1 (216), lands 231 (C.memo sq_hop). On "do" the head eases round to the lens (ease 14, done 256), then
      holds. LIGHTS "tower". Hero: the baby.
    MEASURED (Dec 11, fix pass; tools/twentyminutes_square_probe, tools/twentyminutes_probe heroes): the baby's head
      box x 39-65 / y 43-56 % (213), 37-67 / 15-32 (222, the apex: inside the top of the safe area), 33-68 / 39-56
      (231, landed), 31-71 / 35-55 (242), 23-62 / 26-53 (262); its nose 70-72 degrees off the lens (flat; 71-84 with
      the pitch) and pitched up 23 -> 35 degrees 213-242, then 28 (250) and 0 from 256 (the lens), pitch +35 held.
      Stills (540x960 / 16 spp, looked at): out/test/twentyminutes_sqf_sq05_wave_213 (+ _zones): the baby small at the
      stone pillar's foot (213); out/test/twentyminutes_sqfx_sq05_wave_222 / _238 / _250 (+ _zones): in the air at the
      apex, its head tilted up and away to the left (222); landed, arms folded, the nose and one eye up and to the left
      in three-quarter profile (238); turning to the lens (250); out/test/twentyminutes_sqf_sq05_wave_259: tight on
      the face and folded arms, looking at the lens. Sheet: out/test/check_twentyminutes_square_fix/sq05_all.png. The
      "platform's orange rim" in the top-left corner under the icons (213-232) was the lava blade seen from BELOW
      through the slot's open inner side (the truth review); since the set's SLOT_WALL (Dec 12) that corner shows the
      slot's stone wall from below (still out/test/twentyminutes_review_fix_sq05_wave_215, preview 213-232).
      tools/twentyminutes_palette 238: every check ok (hero baby x 34-69 / y 38-55 %, 100 % inside).
    """
    f0, f1 = s.frame_start, s.frame_end
    baby = C.actor("baby", "sq")
    up = C.put(baby, f0, "foot_front")
    yaw = baby.yaw_at(f0)
    fwd = (math.sin(yaw), -math.cos(yaw))
    # its head comes up on the cut (moving on frame 1) and is tilted as far up as a head goes (35 degrees) by "I",
    # turned WAVE_SIDE degrees from the lens to the frame's left (its face in three-quarter profile, nose up: it
    # reads as looking up at the tower, not into the lens; the pod is straight above it, behind its back)
    lens = FOOT_CAM["pos"]
    b = math.atan2(lens[0] - up[0], lens[1] - up[1]) + math.radians(WAVE_SIDE)
    side = (up[0] + 2.0 * math.sin(b), up[1] + 2.0 * math.cos(b))
    baby.look_at(f0, (side[0], side[1], up[2] + 1.5), ease=0)
    baby.look_at(f0, (side[0], side[1], up[2] + 4.0), ease=10)
    # "wave": the try: one jump, a hop a fifth of a block forward (the game's jump: 1.25 up, 14 frames), and it lands
    # with its arms still folded (they never unfold)
    # RE-TIMED (Dec 11): it takes off one frame before "would" and is in the air through "would" and "wave" (apex
    # 7 frames after take-off), landing one frame before "arms" (from "wave" itself it landed 2 frames after "arms")
    w = C.at(s, "would") - 1
    land = towers.hop(baby, w, (up[0] + 0.2 * fwd[0], up[1] + 0.2 * fwd[1], up[2]))
    # "do that": nothing moves but the head: it gives up on the tower and turns to the lens (the narrator's glance
    # after the failed try), still tilted up, and holds
    baby.look_at(C.at(s, "do"), (up[0] + 1.6, up[1] - 1.2, up[2] + 4.0), ease=14)
    C.memo["sq_hop"] = (w, land)
    st.use(s, baby)
    C.cam(s, None, focus=baby.head, **FOOT_CAM)
    st.hero(s, "baby", baby)
    C.lights(s, "tower")
