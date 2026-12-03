"""Leg Day, sequence TOP: the top of the anvil wall: the twelve sticky pistons, the dust line, the lever. Beats 13,
14, 18 (golden) and 24 (dusk, the film's last shot). Shots tp13_sticky, tp14_why, tp18_lever, tp24_reloading. One
function per shot; the contract is in films/legday_common.py (tags "tp...", C.actor / C.narrator / C.patrol, C.cam,
C.lights, C.appear, st.use / st.hero).

STATUS: SHOT by the top director (from the lead's stubs, Nov 26, for am_michael's 1572-frame film), then RE-TIMED by
him for the client's narrator (Dec 2: am_adam x1.35, the film 1170 frames; tp13 560-605, tp14 606-645, tp18 790-821,
tp24 1099-1170). Every shot docstring carries the beat, its words with their NEW frames, what must be seen on which
word, BEFORE (what the stub did), NOW (what the shot does, frame by frame, on the new frames), RE-VOICE (what the new
timing changed in the code and why) and MEASURED (on the re-timed build: tools/legday_top_retime frame by frame,
tools/legday_top_probe, the stills, the palette check, the motion preview). Frame numbers of the old voice appear
only where they are marked "old".
THE FIX PASS (Dec 2-3, after the independent review of the re-timed sequence, score 6): every finding was confirmed on
the build, and each shot's docstring has a THE REVIEW (fix pass) section:
  tp13  BLOCKER fixed: the held sticky piston was the BLOCK model at scale 1 (a cube wider than his head, stone side
        and oak back to us); it is now the game's item model block/sticky_piston_inventory with block/block's hand
        transform (scale 0.375, the green top up): _hold_item_model. The piston's facing (Minecraft truth: placed
        from the walkway it would face UP) was left to the lead: RE-STAGED BY THE LEAD (Dec 3, see tp13's docstring,
        THE LEAD'S RE-STAGE): placed from east of the gap. Its PLANK (the integration check, Dec 3: the story's
        fallback): in front of the gap from frame 1, pushed out onto the arm by the piston as it fires
  tp18  MAJOR fixed: TP18_CAM moved (24 mm, further north and higher, aimed down the wall top): the lit line runs up
        the middle of the frame (x 60-72 %, nothing past x 82 %; it was 21-53 % outside); the look after the flip is
        now a glance down the handle to its pivot (800-816), his face toward the lens to the cut (was the back of his
        head 806-821)
  tp24  minor fixed: both heads move from frame 1 (Steve's eyes down to the plank 1099-1103, the narrator's from
        Steve to the plank 1099-1106); everything from "call" on is unchanged
  tp14  no finding, no change.
THE PREVIEW REVIEW (Dec 3, the whole film watched at 360x640 / 8 samples with the voice and the music; each finding
confirmed on the preview frames and the build; each shot's docstring has a THE PREVIEW REVIEW section):
  tp13  viewer MAJOR fixed: the integration check's plank in front of the gap hid the green face for the whole shot
        (0 slime-green pixels in the hand and gap region of the preview, 3142 on the lead's bare-arm still at 590):
        "I put a sticky piston" showed a plank lurching at the lens. Back to the lead's re-stage: TP13_CAM =
        TP13_CAM_PRE_PLANK, the green face bare at the arm's end from "put" to the cut; the plank goes on between
        tp13 and tp14 (tp14 shows it from its first frame: the story's fallback "cut the plank placing"); rd19 shows
        the planks held out on their arms
  tp18  motion MAJOR fixed: TP18_CAM from the WEST (32 mm): the narrator's face and thin arm, the lever, the dust
        leaving the pier going dark on 795, and NO part of the row in the frame (tools.legday_state check 13): the
        north-west camera showed the twelve anvils still armed for 24 frames after the lever went off (a dud lever
        to anyone who plays: the game drops them within 2 ticks; the film drops them in rd19 on "pulled")
  tp24  viewer minor: ACCEPTED AS IT IS (measured: his face cannot reach 60 px with the last anvils inside the
        safe area; see tp24's docstring); rd21's acceptance no longer leans on "his face is big in tp24".
THE SECOND PREVIEW REVIEW (Dec 3, the whole film again with the music; viewer and sync lenses, both minor,
confirmed on the preview frames and the build; tp13's and tp18's docstrings have a THE SECOND PREVIEW REVIEW section):
  tp13  the bare green face sat on the caption band (green to y 62.8 %, "sticky" / "piston" from 62.7 %): TP13_CAM =
        TP13_CAM_R2, aimed 0.4 lower (target z 16.55): the green y 46-59 %, the twelfth 100 % inside @590
  tp18  after the flip the lens saw the crown of his head (face 75-79 degrees off the lens, pitch included, 794-821):
        no glance down the handle; his eyes come UP to a point just below the lens over 799-807 (TP18_LOOK_OUT), his
        face 22 degrees off the lens from 807 to the cut ("lever" 805: 29)

THE SEQUENCE NOW
  tp13  from east of the twelfth gap, out over the road: the narrator CROUCHED ON PISTON 11'S HEAD east of the gap
        (the lead's re-stage, Minecraft truth), placing the twelfth sticky piston on "put" (581) looking west into
        the gap; its arm shoots out beside him TOWARD the lens, its slime-green face bare at the arm's end to the cut
        (THE PREVIEW REVIEW: back to the lead's re-stage; the plank goes on between tp13 and tp14, the story's
        fallback); he turns out over the road and looks back along the row; a slow push and pan
  tp14  from the east over the road, above the shelf: the eleven anvils on their planks across the frame, Steve
        walking in along the wall top, setting the twelfth on the bare plank ON "why" (622) and walking back; the
        narrator at the lever watching him all shot (tp24 repeats this angle and this action at dusk)
  tp18  the lever big, from the WEST over the wall top's back edge (THE PREVIEW REVIEW): the narrator's face to the
        lens behind the lever, his thin right arm on the handle, the click on "flipped" (794), the lever's swap and
        the lit dust leaving the pier dark on 795 (the whole line goes dark in the game; the frame holds its first
        blocks, running out at the right edge above the caption band); NO part of the row in the frame (it is still
        armed until rd19's "pulled": the overlapping action of the cut) and NO patrol (see tp18's docstring); his
        eyes on the handle through the click, then UP to just below the lens on "one lever" (799-807, held)
  tp24  the lead's east camera with a longer push: the chipped row on its planks, Steve setting the twelfth on
        "call" (1104) and walking off, the narrator's right hand rising to the lever on "reloading" (1110) and staying
        there, his torch-lit face, a last look down at the empty road; hold, then black (1165-1170)
  Screen direction: tp13 and tp14 both from the road side (east), 45-60 degrees apart; tp18 from the back (west)
  side of the wall top (since the preview review straight from the west, facing him), after the cows (pn17) and
  before the road (rd19); tp24 from the east, the angle of tp14.
TOOLS: tools/legday_top_probe.py (one build: every head in the frame with face px and angle, the lever's handle and
  the hands' distance to it, st.hero's boxes, the wall's named points, static camera variants and quick stills into
  the scratchpad); tools/legday_top_palette.py (palette_check on a still already rendered at 540x960 / 16 samples,
  and its Reels zones); tools/legday_top_state.py (legday_state's "no body inside a block" for these four shots,
  every 2 frames); tools/legday_top_retime.py (the re-voice: every frame of each top shot with its word, the camera's
  travel per frame, every head's turn / pitch and its change per frame (hitches, overlaps), the feet, the hand to the
  lever, and the wall's parts: lever, dust, the twelfth piston, plank and anvils).
THE EVIDENCE OF THE RE-VOICE (Dec 2; 540x960, 16 samples, tools/legday_shots --zones; every one looked at; the old
  voice's stills legday_top_* / legday_pal_* show the 1572-frame film):
  tp13  out/test/legday_toprv_tp13_sticky_569 / _581 / _588 / _594 / _602[_zones].png: the far end of the row on
        "anvil", the piston placed on "put", the green face bare at the arm's end (the moment that carries the shot),
        the plank on, the look back; palette_check @588 passes (G/R 0.94; narrator 100 %, the twelfth 96 % inside)
  tp14  out/test/legday_toprv_tp14_why_606 / _622[_zones].png: Steve walking in on the cut, the twelfth anvil set ON
        "why"; palette_check @622 passes (G/R 0.94; Steve 100 %, the twelfth anvil 100 %)
  tp18  out/test/legday_toprv_tp18_lever_790 / _795[_zones].png: the head turning to the handle on the cut, the lever
        off and the whole line dark; palette_check @795 passes (G/R 0.96; lever 100 %, narrator 100 %)
  tp24  out/test/legday_toprv_tp24_reloading_1104 / _1118 / _1156[_zones].png: the set on "call", the hand on the
        lever and Steve walking off, the look down in the hold; palette_check @1118 passes (G/R 0.95; row 96 %,
        narrator 100 %)
  THE FIX PASS (Dec 3; same settings; every one looked at): out/test/legday_topfix_tp13_sticky_569 / _582 / _584 /
        _588[_zones].png (the piston in his hand at the game's size, green top up; the place swing; the planks in
        hand with the green face bare: palette @588 passes, G/R 0.94, the twelfth 96 % inside);
        legday_topfix_tp18_lever_790 / _795 / _816[_zones].png (the lit line up the middle; the whole line dark; his
        face at the cut: palette @790 and @795 pass, G/R 0.97 / 0.96, lever and narrator 100 % inside);
        legday_topfix_tp24_reloading_1101 / _1104[_zones].png (Steve's eyes on the plank, the anvil on "call":
        palette @1104 passes, G/R 0.95, row 100 %, narrator 100 %); the crop scratchpad/topfix_tp13_hand.png
  MOTION (the fix pass): out/test/legday_top_fix_motion.mp4 (the same layout as the re-voice's: 191 frames, tp13 and
        tp18 every frame, tp14 and tp24 every second frame; render.py re-rendered only the frames whose scene changed:
        tp13 560-584 (the held piston), tp18 790-821 (the camera), tp24 1099-1105 (the heads); tp14 all current);
        looked at as contact strips (scratchpad topfix_strip_tp13a / _tp13b / _tp18a / _tp18b / _tp24.png,
        topfix_crop_tp24_heads.png) with the cuts 559|560, 789|790, 821|822, 1098|1099 from the neighbours' previews.
  MOTION: out/test/legday_top_revoice_motion.mp4 (24 fps in film time, 270x480, 9 samples, render.py previews only:
        tp13 560-605 and tp18 790-821 every frame from out/preview/legday/270x480_9spp, tp14 606-644 and tp24
        1099-1169 every second frame (each shown twice) from 270x480_9spp_step2); looked at as contact strips around
        every action (the look along 560-569, the look down 571-578, the place 580-584, the plank 593-594, the look
        back 597-602, the set 616-622, the flip 790-796, the dark line 795, the look down 800-809, the set 1103-1105,
        the hand and the look out 1108-1118, the look down 1141-1156) and every cut (559|560, 605|606, 645|646,
        789|790, 821|822, 1098|1099, the neighbours from their own sequences' previews).

THE PLACE (films/legday_set.py, "THE ANVIL WALL"): the walkway is z 18 (the wall's three columns x -4..-2, y 27..60).
  The row: twelve sticky pistons in the top course (-2, 46..57, 17) facing EAST over the road; extended, the head at
  (-1, y, 17) and the plank on it at (0, y, 17), two blocks out from the face; the anvils on the planks (0, y, 18).
  C.row.pistons[i] / C.row.blocks[i] (planks) / C.anvils[i] / C.anvils_dusk[i]: i 0 = the south one (y 46), 11 =
  the north one (y 57), next to the lever: "THE TWELFTH". The dust (-3, 46..59, 18) on the blocks behind the
  pistons, lit from the lever: power 15 by the lever .. 2 at the far (south) end. The lever: a floor lever on its
  pier (-3, 60, 19) at the wall top's NORTH end, facing east; lever_narrator (-1.7, 60.28, 18) facing west (east
  of the lever: Lever.stand()), narrator_edge (-1.25, 60.5, 18). place_12th (-2.55, 57.55, 18) facing east (beside
  the twelfth gap), set_anvil_12th (-2.6, 58.45, 18) facing south-east (Steve on the dust, setting anvil 12 on plank
  12), wall_top_north (-2.5, 59.4, 18), wall_top_south (-1.5, 44.6, 18), stair_top (-0.5, 44.75, 18). Paths
  wall_top (x -1.5, over the pistons) and wall_top_dust (x -2.5, on the dust). Lanterns on the wall top: the front
  edge over the stair, (-4, 60, 18) beside the lever (the face key), the back edge over the shelf.
  The terrain north of the wall is carried on to y 150 (a camera on the wall top looking north sees meadow, not
  void); the patrol's road "patrol_road" (0.5, 84 -> 40) comes from there.
THE WORLD STATE IN YOUR HANDS (legday_common "THE WORLD STATE"): the twelfth piston (tp13: place + extend, then its
  plank), the twelfth anvil of the day set (tp14: C.appear), the lever OFF and the dust dark (tp18), the twelfth
  anvil of the dusk set (tp24: C.appear). NOT the row's retraction (rd19's) nor the re-arm (the lead's, before
  cl22). Before tp13 the twelfth piston is retracted and invisible and its plank hidden (the lead keys that in
  LegDay.__init__); Piston.place(f) makes it appear ON f, "a piston placed where it is powered extends in the same
  tick": p.place(f, player=efe); p.extend(f) (the set builder checked: short head ON f, long head f + 1, out by f + 3).
THE SKIES: tp13 / tp14 / tp18 "gold" (the sun due east, low: the wall top's road edge is lit); tp24 "dusk" (the sun
  down in the west, behind the wall top's back: the narrator's face keyed by his own redstone torch at
  LS.B24_TORCH_WATTS (120 W), the redstone "a weak light in the game ... key his face with a boosted lantern beside
  the lever and let the torch be the red accent": the story's alternative, if the torch key is not enough).
  tools/palette_check failed "stone not magenta" on the dusk wall top from the set's b24 (G/R 0.90, warm); the stub's
  TP24_CAM from the east passes (0.95 on the old voice's 1545, the row hero 80 % inside the safe area; the re-timed
  tp24 passes at 0.95 on 1118): if yours fails, known and accepted (films/legday.py SKIES). Do not boost lanterns.
THE PATROL CLOCK (legday_common, after review): (the stub's) the patrol of tp18 was C.march_patrol("tp18"), the same
  march as rd15's and rd19's. NOW tp18 shows no patrol (the lever big; see tp18's docstring, THE CHOICE), and
  legday_common's THE PATROL CLOCK names only rd15 and rd19. On "flipped" (794 since the re-voice; the clock starts on
  424) the captain's feet are at y 56.2 (legday_common), under the shelf's north end (plank 12 is y 57-58), his file
  behind him on the open road past the wall's north end (y 61): the story's "on the open road just short of the
  shelf". FROM ANY CAMERA OVER THE WALL TOP THE WALL ITSELF HIDES THEM (measured with the old voice: out/test/
  legday_tp18var_tp18_lever_1110_v0.png, the set's b18 view: the meadow beyond, empty). Only a camera hanging out
  past the wall top's north-east corner (x > -1.3, y > 60.5) sees the lever and the file below in one frame (old:
  out/test/legday_scout_tp18_lever_1110[_zones].png). The first stub marched a far patrol of its own 20 blocks up
  the road (23 blocks behind rd19's at the same frames): the lever was flipped with nobody near the trap.
  The anvils in hand (C.carry_anvil): whole in tp14 (the morning), CHIPPED in tp24 (the same anvils, carried back
  up after the fall: legday_common THE CHIPPED ANVILS; the dusk set on the shelf is chipped too).
TAGS (twins): efe_tp (tp13: the piston and the plank), efe_tp2 (tp14, soft, his torch), efe_tp3 (tp18: empty right
  hand for the lever), efe_tp4 (tp24: the torch in his LEFT hand, as his key, the right arm for the lever),
  steve_tp (tp14, a whole anvil), steve_tp2 (tp24, a chipped anvil). (No patrol twin: tp18 shows none.)
LIGHT: C.lights(s, "gold" | "dusk", near=(-2.0, 52.0, 18.0), radius=12..14), once per shot; no fill, no boost.
PREVIEW samples for render.py previews: 9 (legday_common.PREVIEW_SAMPLES).
"""
import math

from engine import players, redstone
from films import legday_common as LC
from films import legday_set as LS

WALK_TAIL = 0.26          # blocks a walking player slides after the input is released (engine.players: v g / (1 - g))

# ---------------------------------------------------------------------------------------------------------------
# this sequence's own cameras (starts: the set builder's suggestions; yours to change)
# ---------------------------------------------------------------------------------------------------------------
# tp13: east of the twelfth gap, out over the road, a little north and above the walkway: the twelfth arm shoots out
# TOWARD the lens (its slime-green face to us), the narrator above it, the near anvils on their planks to the left
# (THE RE-VOICE: the shot is 46 frames, was 69; the approved push and pan (0.52 block, 0.72 of aim) over 46 frames
# would run 1.5 x the approved speed per frame, so the move is 0.8 of it: 1.2 x the approved speed, the framings on
# "put" and on the plank within about 0.1 block of the approved ones)
TP13_CAM_PLANK = dict(pos=(3.7, 60.4, 20.3), target=(-1.58, 56.03, 16.35), pos1=(3.42, 60.12, 20.18),
                      target1=(-1.876, 56.526, 16.35), lens=26.0, fstop=4.0)    # (the lead's re-stage: aimed 0.6 further
#                                                                            south, the narrator now east of the gap;
#   the integration check (Dec 3): aimed 0.6 lower (z 16.95 -> 16.35, a 4.5 degree tilt down) since the twelfth plank
#   is in the shot (in front of the gap, then pushed out on its arm): at 16.95 its front face reached y 73 % on 590
#   (the caption band 62-72 %); scouted 16.95 / 16.5 / 16.2 and a camera 0.5 higher (out/test/legday_chkfix_tilt_
#   tp13_sticky_569 / _590 _v0.._v3[_zones].png): 16.35 keeps the narrator's head under the top icons)
#   (TP13_CAM_PLANK is that camera, kept: THE PREVIEW REVIEW (Dec 3) went back to the bare green face, so the shot
#   is TP13_CAM again = the lead's re-stage, TP13_CAM_PRE_PLANK)
TP13_CAM_PRE_PLANK = dict(pos=(3.7, 60.4, 20.3), target=(-1.58, 56.03, 16.95), pos1=(3.42, 60.12, 20.18),
                          target1=(-1.876, 56.526, 16.95), lens=26.0, fstop=4.0)   # the lead's re-stage (bare arm)
# THE SECOND PREVIEW REVIEW (Dec 3, viewer + sync, minor): with the bare face back, its lower rim sat ON the caption
# band (the green to y 62.8 %, the tops of "sticky" / "piston" at 62.7 %) on 586-605; the narrator's hair had 10 %
# of headroom above the top icons. Aimed 0.4 lower (target z 16.95 -> 16.55, a 2.7 degree tilt down; pos, pos1,
# the lens and the push unchanged): the picture rises about 4 % (see tp13's docstring, THE SECOND PREVIEW REVIEW)
TP13_CAM_R2 = dict(pos=(3.7, 60.4, 20.3), target=(-1.58, 56.03, 16.55), pos1=(3.42, 60.12, 20.18),
                   target1=(-1.876, 56.526, 16.55), lens=26.0, fstop=4.0)
TP13_CAM = TP13_CAM_R2     # the green face bare from "put" to the cut, above the caption band
TP13_CAM_DIRECTOR = dict(pos=(3.7, 60.4, 20.3), target=(-1.58, 56.63, 16.95), pos1=(3.42, 60.12, 20.18),
                         target1=(-1.876, 57.126, 16.95), lens=26.0, fstop=4.0)   # the top director's (place_12th)
TP13_CAM_APPROVED_END = dict(pos1=(3.35, 60.05, 20.15), target1=(-1.95, 57.25, 16.95))   # the old voice's end
TP13_PLANK_AFTER = 4      # (UNUSED since the lead's re-stage: the in-shot plank placing of the re-voice, "piston" + 4)
GAP12 = (-1.5, 57.5, 17.5)         # the twelfth gap (-2, 57, 17) in the top course, at the narrator's feet
ARM12_END = (0.0, 57.5, 17.5)      # the end of the twelfth arm, extended: its green face (the plank goes on it)
# THE LEAD'S RE-STAGE (Dec 3): where the narrator places the twelfth piston from, truthfully (PistonBaseBlock faces
# a placed piston opposite to the placer's nearest LOOKING direction): crouched on the head plate of piston 11
# (block (-1, 56, 17), its east 4 px; the hitbox clear of anvil 11 and of the twelfth arm's cell), facing west, his
# eyes (sneaking, 1.27) at (-0.32, 56.42, 19.27). Aimed at the gap's west inner face (GAP12_WEST_FACE) the look is
# (-1.68, 0.88, -1.37): WEST is its largest component (35.8 degrees down), so the piston faces EAST; the ray enters
# the gap through its top at (-1.88, 57.16, 18) and the face is 2.3 blocks away (reach 4.5). From place_12th (on the
# walkway, west of the gap: the stub's staging) every look into the gap is DOWN (64 degrees): the game would have
# faced it UP; an east-facing piston can only be placed by a player east of the gap looking west.
TP13_STAND = (-0.32, 56.42, 18.0)
GAP12_WEST_FACE = (-2.0, 57.3, 17.9)
# tp14: from the EAST over the road, above the shelf (the angle tp24 repeats at dusk: the same action, the twelfth
# anvil set from set_anvil_12th, morning and evening): Steve walks in along the wall top with his anvil, stops at the
# last bare plank, sets it (in front of him, toward the lens) and walks back the way he came; the narrator by the
# lever watches him. The sun (east) is behind the lens: the faces lit, the anvils' shadows short
TP14_CAM = dict(pos=(5.2, 51.6, 20.4), target=(-1.37, 57.47, 17.68), pos1=(4.85, 52.0, 20.35),
                target1=(-1.45, 57.65, 17.75), lens=26.0, fstop=2.8)
TP18_CAM_FILE = dict(pos=(-0.6, 62.0, 21.0), target=(-2.0, 59.6, 13.0), pos1=(-0.7, 61.9, 20.9),
                     target1=(-2.0, 59.55, 13.0), lens=16.0, fstop=5.6)     # the stub's (the lever and the file)
# tp18 (CHOSEN): the lever big, from past the wall top's NORTH-WEST corner, above the walkway: the narrator's face
# three-quarter beside the lever with his thin arm on it, the lit dust line receding south along the wall top
# behind him (it goes dark all along its length on "flipped"), the shelf with its anvils beyond on the left
TP18_CAM_FIRST = dict(pos=(-3.75, 63.4, 20.5), target=(-1.3, 58.0, 18.0), pos1=(-3.55, 63.0, 20.35),
                      target1=(-1.35, 58.0, 18.0), lens=26.0, fstop=2.8)   # the re-voice's: the dust at the right edge
# (THE REVIEW, the fix pass: aimed 24 degrees east of south, the dust's vanishing point fell off the right edge and 53 %
# of the lit dust lay at x > 82 %. Now a little further north and higher, aimed down the wall top, 24 mm: the line runs
# up the middle of the frame from the pier, the lanterns along it; the same push (0.2, -0.4, -0.15))
TP18_CAM_FIX = dict(pos=(-3.4, 63.8, 21.0), target=(-1.8, 57.9, 17.9), pos1=(-3.2, 63.4, 20.85),
                    target1=(-1.85, 57.9, 17.9), lens=24.0, fstop=2.8)   # the fix pass's (the line up the middle)
# THE PREVIEW REVIEW (Dec 3, major): from the north-west the shelf stood beyond him on the left, twelve anvils on
# their planks in plain view for the 24 frames after the lever went off (797-821): in the game the sticky pistons
# retract within 2 ticks of the dust going dark and the anvils drop at once, so the lever read as a dud; the row
# answers only in rd19 ("pulled" 836, the overlapping action of the cut), so the row must not be in this frame.
# From the WEST, over the wall top's back edge, 3.6 above the walkway, looking east and down at the lever and his
# face (he stands east of it facing west: the lens is in front of him; his right arm on the handle seen beside his
# body), 32 mm: the shelf lies 3-5 blocks behind his right shoulder and out of the frame's right edge on every
# frame (tools.legday_state check 13); the dust leaves the pier toward the right edge above the caption band (lit
# 15 .. dark on 795); a slow push of 0.3 block along the look (ease_out). Scouted: scratchpad rvfix/t18a-d.
TP18_CAM = dict(pos=(-5.2, 59.2, 22.5), target=(-2.3, 60.0, 18.35), pos1=(-5.03, 59.247, 22.257),
                target1=(-2.3, 60.0, 18.35), lens=32.0, fstop=2.8)
TP18_CAM_LEVER = dict(LC._set_cam("b18"), pos1=(-3.55, 58.05, 20.25))   # the set's b18: the lever big, NO patrol
TP18_PREROLL = 2          # efe_tp3 placed 2 frames before the cut: "flipped" is only 4 frames into the shot now
TP18_DROP_EASE = 16       # (UNUSED since THE SECOND PREVIEW REVIEW: the glance down the handle, t + 5 .. t + 21)
# THE SECOND PREVIEW REVIEW (Dec 3, viewer, minor): the glance down the handle pitched his head 28-33.5 degrees down
# under a lens 37 degrees above his eyes: from 794 to the cut his face was 75-79 degrees off the lens (pitch
# included; the probe's 33-45 was the yaw alone) and "one lever" showed the crown of his purple head. NOW his eyes
# stay on the handle through the click and the dust going dark (794-798), then come UP to a point just below the
# lens (TP18_LOOK_OUT: west, 1 block above his eyes; the lens is 2.6 above): t + 4 .. t + 12 (799-807), held to
# the cut: his face 20-25 degrees off the lens on "lever" and after (not into the lens: no wink at the viewer)
TP18_LOOK_OUT = (-5.2, 59.2, 20.6)
TP18_LIFT_AT = 4          # frames after the lever's swap (t = 795): the lift starts on 799
TP18_LIFT_EASE = 8        # ... and arrives on 807 ("lever" 805 spoken to about 813)
# tp24: from the EAST, over the road, looking back WNW and down at the row: every anvil of the re-armed row reads as
# standing on its plank, receding to the narrator at the lever (out/test/legday_scout_tp24_*): the row is the hero
TP24_CAM = dict(pos=(5.9, 50.6, 20.6), target=(-1.6, 58.4, 16.7), pos1=(5.1, 52.0, 20.7),
                target1=(-1.75, 58.8, 16.45), lens=32.0, fstop=4.0)


PLANK12_TOP = (0.5, 57.5, 18.1)     # the top of the twelfth plank: where the twelfth anvil is set (tp14, tp24)
ROW_OUT = (0.6, 52.0, 18.6)         # tp24: out over the armed row
ROAD_BELOW = (1.6, 50.0, 13.0)      # tp24: down toward the empty road at the wall's foot


def _hand_on(p, frame, target, ease=8):
    """A player's empty right hand lifted to `target` (a lever's handle) over `ease` frames from `frame` and held
    there: the arm's forward lift (rotation x, as Character.raise_arm) and its sideways swing (rotation z) are searched
    on the evaluated rig (a pattern search like engine.redstone's reach) so that the grip is nearest the target on
    frame + ease. Returns (miss in blocks, lift degrees, swing degrees)."""
    from mathutils import Vector

    from engine import characters as CH
    arm, f1 = p.arm_r, frame + ease
    tgt = Vector(target)

    def put(ax, az):
        CH._ease(arm, "rotation_euler", 0, frame, f1, -math.radians(ax))
        CH._ease(arm, "rotation_euler", 2, frame, f1, math.radians(az))
        return (Vector(p.item_point("right", f1)) - tgt).length

    best = (put(60.0, 0.0), 60.0, 0.0)
    step = 16.0
    while step >= 1.0:
        moved = False
        for dx, dz in ((step, 0.0), (-step, 0.0), (0.0, step), (0.0, -step)):
            ax, az = min(120.0, max(0.0, best[1] + dx)), min(80.0, max(-80.0, best[2] + dz))
            d = put(ax, az)
            if d < best[0] - 1e-4:
                best, moved = (d, ax, az), True
                break
        if not moved:
            step *= 0.5
    put(best[1], best[2])
    return best


def _hold(p, item, frame=None):
    """p.hold(item) when engine.players knows the item (a block item it cannot build raises ValueError)."""
    try:
        return p.hold(item, frame=frame)
    except ValueError as e:
        print("[legday_top] %s cannot hold %s: %s" % (p.name, item, e))
        return None


def _hold_item_model(p, item_id, model, frame=None):
    """A block item in the right hand as the game draws it: items/<item_id>.json names `model` (sticky_piston ->
    block/sticky_piston_inventory: cube_bottom_top -> block/block), and the hand takes that chain's
    display.thirdperson_righthand (block/block: rotation (75, 45, 0), translation (0, 2.5, 0), scale 0.375).
    (THE REVIEW, the fix pass: p.hold("sticky_piston") falls back to the BLOCK model block/sticky_piston, whose parent
    template_piston has no display: a full-size cube with the stone side and oak back to us, 2.7 x too big. The
    engine is frozen, so the item model is built here with the engine's own baker and hand transform.)"""
    from engine import mcassets as mc
    from engine.blocks import block_material

    quads = mc.bake_part(mc.ModelPart("minecraft:" + model))
    ob = mc.quads_object("%s_%s_r" % (p.name, item_id), quads,
                         lambda q: block_material(q.texture, mc.block_tint(item_id, q.tintindex),
                                                  shade=getattr(q, "shade", None)),
                         None, origin=(8.0, 8.0, 8.0))
    p.hold(ob, frame=frame)
    display = players._display(players._model_chain(model), "thirdperson_righthand")
    ob.matrix_basis = players.hand_matrix(display, slim=p.slim, scale=p.model_scale)
    return ob


def tp13_sticky(st, s, C, nar):
    """BEAT 13  "Under each anvil, I put a sticky piston."   frames 560-605 (46 f, 1.92 s), sky gold.
    Words: Under 562, each 566, anvil 570, I 579, put 581, a 584, sticky 585, piston 590 (spoken to about 599).
    (The old voice: 784-852, 69 f, "put" 819, "piston" 833.)

    STORY: About 3.0 s. Camera just outside the top of the wall, looking back along the row: sticky pistons in the top
    course, each with its arm out over the drop, one oak plank on the end of each arm and an anvil standing on each
    plank, eleven in all. In the last gap the narrator sets the twelfth sticky piston, slime-green face showing for an
    instant. The dust behind it is already lit, so its arm shoots out at once, bare, and he sets one oak plank on the
    end. Behind the pistons a lit line of redstone dust runs to one lever, bright at the lever and duller toward the
    far end.
    Cast: Narrator (Efe, slim-arm model). Effects: twelve sticky pistons, eleven already extended; sticky piston
    placed and extending at once, slime-green face visible; oak plank blocks on the piston arms, one placed in shot;
    eleven anvils as blocks; lit redstone dust line fading with distance from the lever; lever; block placing.

    MUST BE SEEN, ON WHICH WORD
      frame 560       the row of eleven armed pistons with planks and anvils (SHELF "eleven"), the narrator at the
                      twelfth gap, moving
      "anvil" 570     the anvils on their planks, read as standing ON the planks held out by the arms
      "put" 581       the twelfth sticky piston placed (the green slime face toward the lens for an instant), its arm
                      shooting out at once, BARE (the dust is lit)
      "piston" 590 .. ~599   he sets one oak plank on the end of the arm (C.row.blocks[11].show(f, True), a swing)
                      (SINCE THE LEAD'S RE-STAGE, again since THE PREVIEW REVIEW: the story's fallback "cut the plank
                      placing": the green face bare to the cut, the plank on its arm from tp14's first frame)
      the dust        lit, bright by the lever, duller toward the far end (power 15 .. 2: the set does it)
    SHARED: place_12th. THE WORLD STATE: you key C.row.pistons[11].place / extend and C.row.blocks[11].show here.
    NEIGHBOURS: before, cl12_legday (the legs on the stair); after, tp14_why (Steve brings the twelfth anvil).
    RISKS (story): "the viewer must understand that each anvil stands on a plank held out by a piston arm, or the drop
      makes no sense. The green face going in, the arm shooting out and the plank going on must all be in the one
      shot. Fallback: cut the plank placing and show the twelfth piston already carrying its plank; he only places
      the green-faced piston behind it in a first take from the wall top."
    BEFORE (the set builder's b13 / the stub): from beyond the north end, 24 mm, looking back along the row; the green
      head a soft blur in the still (it is mid-extension on the frame: motion blur), the narrator's eyes at x 78-80 %.
    NOW: TP13_CAM, 26 mm f/4, from EAST of the twelfth gap out over the road, a little north and 2.3 above the walkway
      (3.7, 60.4, 20.3), with a slow push in and a small pan right (ease_out: at speed on frame 1): the twelfth arm
      shoots out TOWARD the lens, so its slime-green face is square to us and stays bare at the end of the arm from
      "put" to the plank (584-593), the narrator above it in the top third, anvil 11 on its plank with its arm under it
      at the left, the lit dust on the walkway.
      560-569   "Under each anvil": the sticky piston in his hand, his eyes sweeping along the row from frame 1, at the
                far end by "anvil" (570); held 569-571
      571-578   his head goes down to the gap at his feet (the game's 35 degree pitch limit), there before "I" (579)
      580 / 581 the swing; the piston there ON "put" and firing at once (short head 581, long head 582, out by 584:
                the face square to the lens); his head follows the arm out (582-586)
      585       the planks in his hand (the hotbar); 593 the swing, 594 the plank on the arm ("piston" + 4, inside the
                spoken "piston" 590-599)
      597-602   his eyes back along the row: twelve; held 602-605 (nothing moves but the settling camera in the last
                3 frames before the cut)
      focus a point between the arm's end (5.2 blocks) and his face (6.5); heroes the narrator, the twelfth piston.
    RE-VOICE (Dec 2; old frames 784-852): the shot is 46 frames, two thirds of the old 69. Every action is tied to its
      word as before ("put", "piston"); what the new timing broke and what changed:
      - the look along the row (old: f0 + 2 with ease 14, ending 14 frames before the look down) would have run into
        the look down (f_put - 11) for 6 frames: the first look was cut short on 570. NOW it starts ON frame 1 (the
        head moves from the first frame) and ends the frame before "anvil" (ease = "anvil" - 1 - f0 = 9); the look
        down starts on f_put - 10 (571) with ease 7, so the two never overlap (held 569-571) and he is looking at the
        gap two frames before the swing.
      - the plank: "piston" + 6 (596) left 9 frames and the look back along the row ran 600-610, past the cut (605):
        the head was turning at 8.9 degrees a frame on the cut. NOW TP13_PLANK_AFTER 4: the swing on 593, the plank on
        594 (the green face bare 584-593, 10 frames: the old 17 x 0.67), the look back 597-602 (ease 5), held to 605.
      - TP13_CAM: the approved push and pan (0.52 block, aim 0.72) over 46 frames would run 1.5 x the approved speed;
        the move is now 0.8 of it (pos1 (3.42, 60.12, 20.18), target1 (-1.876, 57.126, 16.95); the approved end is
        kept as TP13_CAM_APPROVED_END): 0.0175 block on frame 1 (old 0.015), 1.17 x; the framing on the plank is
        within 0.1 block of the approved one.
    MEASURED (re-timed build; tools/legday_top_retime frame by frame, tools/legday_top_probe, the stills): head turn
      -45 -> -69 degrees over 560-569 (at most 4.4 a frame), held 569-571, down to the 35 degree limit over 571-578
      (at most 16 a frame), held 578-581; the piston R (not there) to 580, S on 581, L (out) from 582; the plank shown
      from 594; the look back -1 -> -63 degrees over 597-602, then 0.0 a frame 602-605. Camera 0.0175 block on 560
      falling to 0.0006 on 605. tools/legday_top_probe: his eyes x 73 % y 21 % on 569 (face 57 px, 93 degrees
      off the lens: along the row), x 66-67 % y 20 % on 588-594 (58 px, 23-25 degrees off: following the arm); head box
      y 15-24 % (inside the top of the safe area); the twelfth (hero) x 24-69 % y 39-63 % on 588-594 (the plank's foot
      touches the caption band's top edge, as in the approved shot).
      Light: the sun (az 0) is 150 degrees off the lens axis (front light, as the face of the wall is lit; short
      shadows). Stills and palette: see the module docstring, THE EVIDENCE.
    THE LEAD'S RE-STAGE (Dec 3, the lead's final pass; the facing question the top director and his reviewer left to
      the lead): A PISTON FACES OPPOSITE TO ITS PLACER'S NEAREST LOOKING DIRECTION (PistonBaseBlock.
      getStateForPlacement: context.getNearestLookingDirection().getOpposite()). From place_12th (on the walkway,
      west of and 2.1 above the gap) every look into the gap is mostly DOWN (64 degrees), so the game would place it
      facing UP; a flatter look east would face it WEST, toward him. NOT DEFENSIBLE: an east-facing piston can only be
      placed by a player EAST of the gap looking WEST, more across than down. CHANGED: the narrator is crouched
      (sneak: at the edge of the 18-block drop, as players stand there) on the head plate of piston 11 (TP13_STAND
      (-0.32, 56.42, 18), the east 4 px of block (-1, 56, 17); his hitbox clear of anvil 11 and of the twelfth arm's
      cell), facing west; aimed at the gap's west inner face (GAP12_WEST_FACE) his look from his eyes (sneaking
      1.27: z 19.27) is (-1.68, 0.88, -1.37): WEST largest, 35.8 degrees down: the piston faces EAST, and the ray
      enters the gap through its top (reach 2.3 of 4.5). The arm then shoots out beside his feet toward the lens,
      green face bare. THE PLANK: from that spot neither face a plank can be set against (the arm's east face, anvil
      11's plank's north face) is in his sight, so it goes on between tp13 and tp14 (the story's own fallback: "cut
      the plank placing and show the twelfth piston already carrying its plank"): C.row.blocks[11] shown from tp14's
      first frame (606; tools.legday_state check 3) [SUPERSEDED by THE INTEGRATION CHECK below: the plank in
      front of the gap from frame 1, pushed onto the arm on "put"; that fallback IS the story's]. His look along
      the row on "Under each anvil" is from the row's side now (the back of his head to the lens), down into the
      gap at his side before "put", the swing, the hand empty (the last piston of his stack), then (586-594) he
      turns on the plate to face out over the road (ENE: his face to the lens, 17 degrees off on 594) and looks back
      along the row to the cut. TP13_CAM aimed 0.6 further
      south (the director's camera kept as TP13_CAM_DIRECTOR) so he stays inside the safe area.
      MEASURED (tools.legday_geo; the stills out/test/legday_lead_tp13_sticky_569 / _580 / _583 / _590 / _602[_zones]
      .png, 540x960, 16 samples, and the 360x640 strip scratchpad lead_final/tp13_360.png; the preview 270x480_9spp
      560-605 re-rendered, strip lead_final/strip_tp13.png): his head x 17-43 %, y 24-35 % all shot (inside), face
      63-72 px; 177 degrees off on 562 (along the row), 108 on "put" 581, 48 on 586, 17 on 594, 81 on 605; the
      green face bare at the arm's end from 583, beside anvil 11's plank. palette_check @590: stone G/R 0.94, planks
      s 0.49, the narrator 100 % inside, the twelfth 90 % inside: all pass. NOT DONE: no viewer or motion review of
      the re-stage; he is partly behind anvil 11 on 560-580 (head and shoulders seen).
    THE REVIEW (fix pass, Dec 3):
      - BLOCKER, confirmed and fixed: THE HELD STICKY PISTON. players.hold("sticky_piston") builds the BLOCK model
        block/sticky_piston (parent template_piston: no display), so the hand transform was identity at scale 1: a
        full-size cube wider than his head (105 px against a 58 px head on 569), its stone side and oak back to the
        lens, tumbling across his chest in the place swing (581-584). The game holds items/sticky_piston.json ->
        block/sticky_piston_inventory (cube_bottom_top -> block/block: thirdperson_righthand (75, 45, 0), (0, 2.5, 0),
        0.375). NOW _hold_item_model builds that model with the engine's own baker and players.hand_matrix: on 569
        the piston is three quarters of his head, the green sticky top up with its oak rim, the cobblestone sides
        (out/test/legday_topfix_tp13_sticky_569, crop scratchpad/topfix_tp13_hand.png); the same size through the
        swing (582, 584); the planks from 585 as before. The engine's _build_item is left to the lead (common
        request: it should use the model named by items/<id>.json; piston, fences, walls, buttons break the same way).
      - Minor, confirmed, NOT re-staged by the director (the lead's call; RE-STAGED BY THE LEAD, see above): a
        piston faces away from where its placer LOOKS
        (PistonBaseBlock: the nearest looking direction, opposite). From place_12th (west of and 2.1 above the gap)
        the look down into the gap is about 64 degrees below level, so the game would face it UP; an east-facing
        piston needs a westward look, which only a placer on the arm side of the gap has (for example sneaking on
        piston 11's head). Re-staged that way his face would be away from this camera and the shared place_12th
        unused, and the green face toward the lens is the shot's point, so the approved staging stays and is
        reported. A viewer sees a piston placed and firing toward the road, which is how the row is built.
      - The timing, the camera and every frame after 585 are unchanged (tools/legday_top_retime: the same table as
        MEASURED above).
    THE INTEGRATION CHECK (Dec 3, the independent check of the lead's pass; minor, CONFIRMED): after the lead's
      re-stage the twelfth arm ended the shot BARE and no shot showed the twelfth plank with its arm (it simply
      existed from tp14's 606), so "the story's own fallback" was not true: the fallback is "show the twelfth piston
      already carrying its plank; he only places the green-faced piston behind it". FIXED, true to the game: the
      plank is set before the film IN FRONT OF THE GAP, in the twelfth head's cell (-1, 57, 17), placed against
      piston 11's head (its only solid neighbour; LegDay.__init__ moves it there before frame 1, hidden); this shot
      shows it from frame 1 (pl12.show(f0)); he places the piston behind it on "put" (his look still enters the gap
      over the plank: the check's ray reaches y 57 at x -1.43, z 18.17, above the plank's cell) and the piston, powered,
      fires at once and PUSHES THE PLANK one block out onto its spot on the arm (0, 57, 17) over 581-583.4: the
      engine's own push (Piston.extend, push "auto": the plank is the kit's movable in front of the head), so rd19's
      retraction pulls it back and the re-arm pushes it out as before. The arm shooting out now carries the plank:
      "the plank held out by a piston arm" is shown, not told. What it costs: the green face is never bare (the
      plank is in front of it; the held item shows the green top, 569-580). The hero "the twelfth" is the piston and
      its plank. TP13_CAM aimed 0.6 lower (target z 16.35, was 16.95: the bare-arm framing is kept as
      TP13_CAM_PRE_PLANK): at 16.95 the plank's front face reached y 73 % on 590 (palette_check: the twelfth 64 %
      inside, a fail); now 68 % (85 % inside: passes) and the narrator's head y 17.7-29.2 % all shot (tools.legday_geo
      every 3 frames 560-605; the top icons end at 14 %). (The checker's own probe moved only the show() call: the
      plank floated at its armed spot from 560 and the head went through it on 582; here the cell is the engine's.)
      MEASURED: tools.legday_state check 3: the plank hidden on 559, seen from 560, x -1 on 560 and on "put" 581, x 0
      on 584 and on tp14's 606. Stills (540x960, 16 samples, looked at): out/test/legday_chkfix_tp13_sticky_566 /
      _581 / _583 / _590 / _602[_zones].png; the tilt scouted on legday_chkfix_tilt_tp13_sticky_569 / _590 _v0.._v3.
      palette_check @590: stone G/R 0.94, planks s 0.49, narrator 100 % inside, the twelfth 85 %; @583: the twelfth
      91 %. Previews: render.py 270x480_9spp 560-605 re-rendered (46 frames); strips scratchpad chk_fix/
      strip_tp13_plank.png (576-591, the push) and strip_tp13_ends.png.
      [REVERTED by THE PREVIEW REVIEW below.]
    THE PREVIEW REVIEW (Dec 3, the whole film at 360x640 / 8 samples with the voice and the music; viewer lens,
      MAJOR, CONFIRMED): with the plank in front of the gap the green face was never seen: on the preview "put" shows
      the twelfth plank lurching toward the lens, motion-blurred (581-584), then a plank with anvil 11 behind it; the
      held item reads as a small beige-and-grey cube at preview size; the reviewer counted 0 slime-green pixels (G >
      R + 25, G > B + 25, G > 110) in the hand and gap region on 566-602 against 3142 on the lead's bare-arm still at
      590 (out/test/check_legday_review_viewer/tp13_green_face_compare.png, which I looked at: the green face square
      to the lens just above the caption band). It was the only picture of a sticky piston in the film, on "I put a
      sticky piston", the set-up of the trap; "a plank held out by a piston arm" is shown by rd19 (the planks on
      their arms with sky between them, 826-836, snapped back on "pulled"). FIXED: back to THE LEAD'S RE-STAGE above:
      TP13_CAM = TP13_CAM_PRE_PLANK (the integration check's lower aim kept as TP13_CAM_PLANK), no pl12.show here, no
      pre-film move of C.row.blocks[11] (LegDay.__init__), tp14 shows the plank on its arm from its first frame (the
      story's fallback "cut the plank placing"; the cut and "Nobody asked why" cover the time); the hero "the twelfth"
      is the piston. tools.legday_state check 3: the plank hidden on 560 and 605, at x 0 on tp14's 606, pulled back to
      x -1 by rd19's retraction (840). Stills (540x960, 16 samples, looked at): out/test/legday_review_fix_
      tp13_sticky_583 / _590[_zones].png (the green face bare at the arm's end from 583, above the caption band).
      palette_check @590: stone G/R 0.94, planks s 0.49, the narrator x 22-37 % y 25-34 % 100 % inside, the twelfth
      x 35-77 % y 41-64 % 90 % inside: all pass (as the lead's first run of this framing). Previews: render.py
      360x640_8spp 560-605 re-rendered (46 frames); in the new preview mp4 (looked at, 558-607) the green face reads
      from "put" 581 to the cut, and tp14 opens on the plank on its arm.
      [the camera aimed 0.4 lower by THE SECOND PREVIEW REVIEW below; the numbers above are of TP13_CAM_PRE_PLANK]
    THE SECOND PREVIEW REVIEW (Dec 3, the whole film again at 360x640 / 8 samples with the music; viewer and sync
      lenses, minor, CONFIRMED): the bare green face, the film's only sticky piston, sat ON the caption band: on the
      preview frames the slime green (G > R + 25, G > B + 25, G > 110) ran to y 62.7-62.8 % on 590-605 (my count on
      the source PNGs 590 / 596 / 600 / 605: y 49.8-62.8 %), the tops of "sticky" / "piston" at 62.7 %, and its wood
      and pale rim about 1 % lower, behind the tall strokes; palette_check @590 had the twelfth only 90 % inside. The
      narrator's hair had 10 % of headroom above the top icons. FIXED: TP13_CAM = TP13_CAM_R2, TP13_CAM_PRE_PLANK aimed
      0.4 lower (target and target1 z 16.95 -> 16.55, a 2.7 degree tilt; pos, pos1, the lens, the focus and the push
      unchanged; between the two reviewers' 16.7 and 16.55, the lower one so the rim clears the band too).
      MEASURED (540x960, 16 samples, looked at: out/test/legday_review_fix_tp13_sticky_562 / _580 / _583 / _590 /
      _600[_zones].png): the green y 46.2-59.1 % on 590 and 46.4-59.2 % on 600 (was 49.8-62.7), its rim to about
      60 %, the caption band's top 62 % clear of it; the narrator's head box y 19.7-31.0 % over 560-605 (every 3
      frames, scratchpad r2fix/face3d.py; was 23.8-34.7), the top icons end at 14 %; anvil 11's plank foot at about
      61 % on 562 (not a hero). palette_check @590: stone G/R 0.94, planks s 0.48, the narrator x 20-37 % y 21-30 %
      100 % inside, the twelfth x 35-77 % y 37-61 % 100 % inside (was 90 %); @583: the twelfth 100 %, the narrator
      100 %: all pass. Previews: render.py 360x640_8spp 560-605 re-rendered (46 frames) and the preview re-encoded.
    """
    f0, f1 = s.frame_start, s.frame_end
    efe = C.actor("efe", "tp")
    # THE LEAD'S RE-STAGE (Dec 3, Minecraft truth: a piston faces the way its placer LOOKS, reversed; see the
    # docstring): crouched on the head of piston 11 (out over the road, east of the gap), facing back WEST into the
    # gap; aimed at the gap's west inner face his look is west (1.7) more than down (1.4): the piston faces EAST
    efe.place(f0, TP13_STAND, LC.yaw_to(TP13_STAND, GAP12_WEST_FACE))
    efe.sneak(f0)                                          # crouched at the edge of the 18-block drop, as players do
    _hold_item_model(efe, "sticky_piston", "block/sticky_piston_inventory")   # the game's item model and size
    f_anvil = C.at(s, "anvil")
    f_put = C.at(s, "put")
    efe.look_at(f0, (0.5, 53.5, 18.6), ease=0)             # "Under each anvil": his eyes on the row beside him ...
    efe.look_at(f0, (0.5, 49.5, 18.6), ease=f_anvil - 1 - f0)   # ... along it from frame 1, at the far end by "anvil"
    efe.look_at(f_put - 10, GAP12_WEST_FACE, ease=7)       # back into the gap at his side, there before the swing
    p12 = C.row.pistons[11]
    p12.place(f_put, player=efe)                           # his swing on f_put - 1; there ON f_put
    p12.extend(f_put)                                      # ... and it fires at once (the dust is lit): the arm
    #                                                        shoots out beside his feet toward the lens, its
    #                                                        slime-green face BARE at the arm's end to the cut
    #                                                        (THE PREVIEW REVIEW, Dec 3: the plank in front of it,
    #                                                        the integration check's version, hid the only sticky
    #                                                        piston of the film; its plank goes on between tp13
    #                                                        and tp14: tp14 shows it, the story's fallback)
    efe.hold(None, frame=f_put)                            # the last piston of the stack: his hand empty
    efe.look_at(f_put + 1, ARM12_END, ease=4)              # following the arm out (toward the lens)
    efe.face(f_put + 5, (3.0, 58.6), ease=8)               # turning on the plate to face out over the road (ENE) ...
    efe.look_at(f_put + 12, (2.5, 50.5, 18.6), ease=8)     # ... and back along the row, out over the road: twelve
    st.use(s, efe)
    C.cam(s, None, focus=(-1.0, 57.6, 18.3), **TP13_CAM)   # between the arm's end (5.2) and his face (7.0)
    st.hero(s, "narrator", efe)
    st.hero(s, "the twelfth", *p12.objects)                # the piston, its green face
    C.lights(s, "gold", near=(-1.0, 54.0, 18.0), radius=12.0)


def tp14_why(st, s, C, nar):
    """BEAT 14  "Nobody asked why."   frames 606-645 (40 f, 1.67 s), sky gold.
    Words: Nobody 608, asked 615, why 622 (spoken to about 629). The pause after it (0.8 s) is the story's turn: the
    patrol comes next. (The old voice: 853-902, 50 f, "why" 876.)

    STORY: About 2.0 s. Ground-level on the wall top beside the lever, the glowing dust line leading away from the
    lens. Steve's feet step right over the lit dust, past the lever and the piston backs. He sets his anvil down on
    the last bare plank and walks on, never once looking down. Soft in the background the narrator stands and
    watches him go.
    Cast: Steve, Narrator (Efe, slim-arm model). Effects: anvil held, then placed as the twelfth block; sticky pistons
    extended with planks; lit redstone dust line in the foreground; lever.

    MUST BE SEEN, ON WHICH WORD
      frame 606       Steve already walking over the dust, the anvil in his hand
      "Nobody" 608 .. "asked" 615   his feet stepping right over the lit dust (the answer under his feet)
      "why" 622       he sets the anvil on the last bare plank (plank 12, beside the lever): C.appear(s,
                      C.anvils[11], f) with his swing on f - 1 and his hand empty from f (hold(None, frame=f))
      to 645          he walks on, never once looking down; the narrator soft in the background, watching him go
    SHARED: set_anvil_12th (= tp24's), the lever.
    THE WORLD STATE: you key the twelfth anvil's appearance (C.appear); SHELF "eleven" shows the other eleven. SINCE
      THE PREVIEW REVIEW (Dec 3), again as after THE LEAD'S RE-STAGE: this shot shows the twelfth plank on its arm
      from its first frame (C.row.blocks[11].show(f0)); tp13 ends on the bare green face. (After THE INTEGRATION
      CHECK the plank was shown from tp13's first frame and pushed onto its arm there on "put".) (Before, THE LEAD'S RE-STAGE OF tp13 (Dec 3): the twelfth
      plank (C.row.blocks[11]) was shown from this shot's first frame; before that it was on the arm from tp13's 594.)
      Every frame of this shot shows the same picture in all three versions.
    NEIGHBOURS: before, tp13_sticky; after, rd15_pillagers (the meadow: the patrol).
    BEFORE (the set's b14 / the stub): on the walkway by the lever looking south, Steve walking toward the lens; the
      anvil's set happened OUT of the frame (plank 12 at x -114 %, Steve's face 82 px at 1.2 blocks from the lens).
      Every camera on the wall top near the lever has the same problem: set_anvil_12th (shared) is 3.1 blocks west of
      plank 12, so from within 6 blocks the two are 40-60 degrees apart. Scouted and rejected (scratchpad stills
      r1/r2/r3_tp14_*): low on the piston column looking north (the walkway a blur over half the frame, the set at the
      far end of a row seen end-on: the twelfth anvil does not separate from the eleven); the plank in the foreground
      from the east at plank height (the new anvil hides Steve).
    NOW: TP14_CAM, 26 mm f/2.8, from the EAST over the road, 2.4 above the walkway (5.2, 51.6, 20.4) looking WNW and
      down at the row, a slow push (ease_out). THE SAME ANGLE AS tp24 (the last shot repeats this action at dusk: the
      twelfth anvil set from set_anvil_12th, morning and evening). The eleven anvils on their planks across the
      middle of the frame, plank 12 bare at the right end of the row (under the narrator), the dust a red line on the
      walkway behind the pistons.
      606       Steve already walking north along the dust at the game's pace (no ramp in), the whole anvil in his
                right hand, at the left of the frame (eyes x 22 %); head level (he never looks down)
      616-622   the input released on 618 (the slide eases him onto set_anvil_12th by 626), he turns to the last bare
                plank (616-620), swings (621) and the anvil stands on plank 12 ON "why" (622), his hand empty from 622;
                his head level again 625-630
      629-645   he walks back south the way he came (the only way down: the stair), toward the left edge, head level;
                eyes x 14 % on the cut
      the narrator (efe_tp2, his redstone torch: the redstoner) at lever_narrator facing down the wall top, his head
                following Steve all shot (track): he watches him come, set it and go.
      focus Steve's head; heroes Steve, the twelfth anvil.
    RE-VOICE (Dec 2; old frames 853-902): everything here was already tied to "why" and to the game's walking pace,
      so the code is unchanged: the walk-in is computed back from "why" (now 2.42 blocks from y 56.03, was 3.68), the
      turn, swing and set follow "why", the walk back starts when the slide is over (628). TP14_CAM's push (0.53
      block) now runs over 40 frames (was 50): 1.25 x the approved speed, kept because its last 2 degrees of pan are
      what bring the twelfth anvil inside the safe area on "why". What moved: Steve is in the frame from the cut at
      x 22 % (was entering at 16 %), the set is 16 frames into the shot (was 23).
    MEASURED (re-timed build; tools/legday_top_retime frame by frame, tools/legday_top_probe, the stills): Steve's feet
      y 56.03 on 606, 0.17 block a frame to 616; body yaw -179 -> 87 degrees over 616-620 (the turn to the plank, at
      most 33 a frame) while the slide carries him 57.69 -> 58.29; still 626-628; the anvil shown from 622 (hidden on
      621); body back to 1 degree over 629-633 and walking south, feet y 55.70 on 645. Eyes x 22 % (606), 48 %
      (622), 14 % (645), y 33.6-34.9 % all shot; the narrator's eyes x 72 % y 33 % all shot. tools/legday_top_probe:
      Steve 40 px on 608 (122 degrees off: walking away three-quarter), 35 px and 26 degrees off on 622, 46 px on 645; the narrator
      33-35 px, 49-64 degrees off; the twelfth anvil (hero) x 60-83 % y 41-54 % on 622 and 645, inside the safe area.
      Light: the sun (az 0) 135 degrees off the lens axis (frontal; the faces lit). Stills: see the module docstring,
      THE EVIDENCE.
    """
    f0, f1 = s.frame_start, s.frame_end
    # the twelfth plank on its arm from this shot's first frame (THE PREVIEW REVIEW, Dec 3: back to the lead's
    # re-stage of tp13: the green face bare at the arm's end there; the plank goes on between the two shots, the
    # story's fallback "cut the plank placing"; the cut and "Nobody asked why" cover the time)
    C.row.blocks[11].show(f0, True)
    steve = C.actor("steve", "tp")
    e = C.P("set_anvil_12th")
    f_set = C.at(s, "why")
    # at the game's walking pace from the first frame (no ramp in), the input released so that the slide (0.26 block)
    # ends on the spot four frames before "why": the start is that far back along the dust
    run = WALK_TAIL + players.WALK_SPEED * (f_set - 4 - f0) / 24.0
    a = (e[0] + 0.05, e[1] - run, LS.WALK_Z)
    efe = C.narrator("tp2")                                # his redstone torch: the redstoner, soft at the lever
    C.put(steve, f0, a, toward=e)
    C.put(efe, f0, "lever_narrator", toward=(-1.7, 52.0))   # facing down the wall top: toward Steve, the lens
    C.carry_anvil(steve)                                   # the morning: whole
    efe.look_at(f0, steve.eye_point(f0), ease=0)
    steve.look_at(f0, (e[0], e[1] + 2.0, 19.4), ease=0)    # straight ahead, level: never looking down
    end1 = steve.walk(f0, [a, e], ramp=(False, True))
    plank_top = (0.5, 57.5, 18.05)
    steve.face(f_set - 6, plank_top, ease=4)               # turned to the last bare plank ...
    steve.look_at(f_set - 6, plank_top, ease=4)
    steve.attack(f_set - 1)                                # ... the swing, and the anvil stands on it ON "why"
    C.appear(s, C.anvils[11], f_set)
    steve.hold(None, frame=f_set)
    steve.look_at(f_set + 3, None, ease=5)                 # head level again: he never looks at what is under it
    back = (-2.5, 51.5, LS.WALK_Z)
    steve.walk(max(f_set + 5, end1), [e, back], ramp=(True, False))   # and walks on, back down the wall top
    efe.track(f0, f1, steve, step=3, ease=3)               # the narrator watches him come, set it and go
    st.use(s, steve, efe)
    C.cam(s, None, focus=steve.head, **TP14_CAM)
    st.hero(s, "steve", steve)
    st.hero(s, "the twelfth anvil", *C.anvils[11].objects())
    C.lights(s, "gold", near=(-2.0, 56.0, 18.0), radius=12.0)


def tp18_lever(st, s, C, nar):
    """BEAT 18  "I flipped one lever."   frames 790-821 (32 f, 1.33 s), sky gold.
    Words: I 792, flipped 794, one 801, lever 805 (spoken to about 813). (The old voice: 1103-1141, 39 f, "flipped"
    1108.) Under 1.3-1.4 s a shot carries ONE action (films/legday.py THE SHOT LENGTHS): the flip and the line going
    dark in the same tick; his look down to the dust is a beat after, not a second action.

    STORY: About 2.0 s. Close on the lever on the wall top: the narrator's thin arm reaches in and flips it. The whole
    glowing line of redstone dust goes dark in the same instant, as it does in the game. Soft and far below, on the
    open road just short of the shelf, the captain's banner moves toward it.
    Cast: Narrator (Efe, slim-arm model), patrol captain far below, out of focus. Effects: lever switching off,
    redstone dust line going dark all at once, ominous banner on the captain's head.

    MUST BE SEEN, ON WHICH WORD
      frame 790       the lever big, the dust lit, the narrator's thin arm coming in
      "flipped" 794   the lever flips (redstone.flip_by(efe, C.lever, f, ...): the click on f, the game's model swap
                      the frame after) and the WHOLE dust line goes dark on that frame (C.wire.unpower(t))
      the patrol      (the stub's brief; NOT SHOWN since THE CHOICE below) on the clock: on "flipped" 794 the
                      captain's feet at y 56.2 under the shelf's north end, his file behind him on the open road past
                      the wall's north end, walking toward the trap (legday_common THE PATROL CLOCK; rd19's 822: 54.0)
    SHARED: lever_narrator; THE PATROL CLOCK. THE WORLD STATE: you key the lever off and the dust dark; NOT the row:
      the pistons snap back IN rd19 (the overlapping action of the cut: the row is not in this frame, the lever not
      in rd19's; true since THE PREVIEW REVIEW below, checked by tools.legday_state check 13 on every frame). TIME RUNS STRAIGHT THROUGH THE CUT (never compressed): the lever goes off on 795, the patrol walks
      on, the row answers on "pulled" 836 in rd19 (legday_common RELEASE since the re-voice; the edit's overlap: rd19
      replays the moment from the road).
    NEIGHBOURS: before, pn17_cows; after, rd19_drop (the money shot from the road).
    THE REVIEW (story, the patrol clock; confirmed on the build; old frames): the first stub's patrol walked 20 blocks
      up the road at the flip, 23 blocks behind rd19's twin on the same frames, and its docstring called the patrol's
      position "free (time compressed across the cut)" while the plan calls the same cut an overlapping action (time
      EXPANDED: flip 1108, retraction 1169). The trap read as fired early and saved by the edit. Now one clock.
    THE CAMERA (measured, the lead's scouting, old frames; out/test/legday_tp18var*_tp18_lever_1110_v*.png): from the
      lever's side of the wall top (the set's b18, TP18_CAM_LEVER) the lever is big but the wall hides the road at its
      foot: no patrol in the frame. The stub hangs the camera out past the NORTH-EAST corner, 16 mm, looking back down
      (TP18_CAM; out/test/legday_scout_tp18_lever_1110[_zones].png): the narrator at the lever from above and behind,
      his arm on it, the dust line dark along the wall top, the corner of the wall dropping 18 blocks, and the file on
      the road at its foot walking into the trap. TO FIX: the file sits at y 55-75 % (in the caption band) and is small
      (the banner does not read at this size; "soft and far below" as written); the narrator's face is not seen (the
      story asks for his thin arm only). Choose between the two (the lever big, or the lever and the file), or find a
      third, but keep the clock.
    THE CHOICE (the top director's): THE LEVER BIG, NO PATROL IN THE FRAME. Measured on the build (tools/
      legday_top_probe; quick stills in the scratchpad, t18_*/t18b_*): the file is 18 blocks below the lever and 3-8
      blocks from it, so from any camera that holds both, the angle between them is 40-55 degrees: the stub's 16 mm and
      a steeper 14 mm vertigo (narrator y 16-22 %, captain y 54 %, followers 56-66 %, faces 8-10 px, the banner a
      speck) still put the rear of the file in the caption band, the narrator seen from behind, and the dust line in
      the top corner; pulled back to 15-25 blocks (24 mm, 18 mm) the narrator's face is 23-28 px with his back to us
      and the file at y 59-82 %. A truthful patrol cannot be "soft and far below" AND above the caption band in one
      frame with the lever close. So the patrol is not in this shot (it is not marched here: THE PATROL CLOCK is kept by
      rd15 and rd19, which show it on the same frames, and nothing here contradicts it); rd19 (the next shot, from the
      road) shows the file under the shelf. What carries the line: his thin arm, the lever, and the whole lit line
      going dark along its length.
    THE FIX PASS'S CAMERA (NOW: see THE PREVIEW REVIEW at the end): TP18_CAM_FIX (it was TP18_CAM), 24 mm f/2.8, from
      past the wall top's NORTH-WEST corner, 3.0 above the walkway
      (-3.4, 63.8, 21.0), aimed down the wall top at (-1.8, 57.9, 17.9), a slow push in (0.2, -0.4, -0.15; ease_out):
      the narrator three-quarter at the left (his face to the lens: he stands east of the lever facing west), his
      thin right arm reaching to the handle, the lever in the middle, the lit dust line running away south up the
      middle of the frame from the pier with the wall-top lanterns beside it, the shelf with its anvils beyond on the
      left. The lens never sees the road at the wall's foot (the wall top hides it). (The re-voice's camera,
      TP18_CAM_FIRST, (-3.75, 63.4, 20.5) 26 mm aimed 24 degrees east of south, put the line's vanishing point off the
      right edge: see THE REVIEW below.)
      788-794   his head turns to the handle (flip_by look: 6 frames from his place() on 788, TP18_PREROLL: a quarter
                of the way round on the cut 790, on the handle ON the click 794)
      794       "flipped": the click, his arm lifted onto the handle (flip_by reach=True, nearest on 797); 795 the
                lever's model swap and THE WHOLE LINE DARK on the same frame (C.wire.unpower(t))
      795-800   the swing's own head counter-turn
      800-816   over "one lever" (801, 805) his eyes drop down the handle he has pulled to its pivot on the pier, where
                the line now starts dark (TP18_DROP_EASE 16), his face kept toward the lens; held 816-821 with the
                camera settling
      focus the lever's handle; heroes the lever, the narrator.
    RE-VOICE (Dec 2; old frames 1103-1141): 32 frames, "flipped" only 4 frames into the shot (was 5). flip_by's head
      turn starts no earlier than the narrator's place(): placed on the cut it had 4 frames (790-794, 12 degrees a
      frame, starting from rest on the cut) and arrived ON the click, not after it (the lead's note feared 795).
      NOW efe_tp3 (in no shot before) is placed 2 frames before the cut (TP18_PREROLL), so the turn has flip_by's own
      6 frames, 788-794, and is already moving on 790. The click, the swap and the dark line follow "flipped"; the look
      down follows the swap (t + 5) as before. TP18_CAM's push (0.47 block) now runs over 32 frames (was 39): 1.22 x
      the approved speed, kept.
    MEASURED (re-timed build; tools/legday_top_retime frame by frame, tools/legday_top_probe, the stills): head -5 / -7
      degrees on 790 (turn / pitch; under way), -21 / -28 on 794 (the handle), held; lever on to 794, off from 795; the
      dust by the lever 15 and at the far end 2 to 794, both 0 from 795; the right hand 0.76 from the handle's middle to
      794, 0.42 on 797 (the reach); the look down 800-809 (at most 17.6 degrees a frame), head 70 / -35 from 809 to the
      cut. Eyes x 30 % y 38 % on 790 to x 26.5 % y 37 % on 821. tools/legday_top_probe: face 93 px on 790 (52 degrees
      off the lens), 97 px on 795 (36 off), 105 px on 809 (126 off: he looks down at the dark dust behind his left
      shoulder and turns his face from us, as in the approved shot); the lever (hero) x 35-74 % y 41-57 %, the narrator
      x 16-46 % y 29-46 %. Camera 0.029 block on 791 falling to 0.002 on 821. Light: the sun (az 0) 115 degrees off the
      lens axis (his face side-lit). Stills and palette: see the module docstring, THE EVIDENCE.
      (These numbers are of the re-voice's camera and look down; the fix pass's are below.)
    THE REVIEW (fix pass, Dec 3):
      - MAJOR, confirmed and fixed: the line going dark happened at the right edge. On the re-voice's still
        (legday_toprv_tp18_lever_790) the lit dust lay at x 72-91 % (21 % of its red pixels past x 82 % by my
        threshold, 53 % by the reviewer's), where the Reels buttons sit, because TP18_CAM aimed 24 degrees east of
        south and the dust's vanishing point fell off the right edge. NOW TP18_CAM is the reviewer's tested framing
        (re-measured here): the lit dust x 60-72 %, y 35-50 %, 0 % outside the safe area on 790 (legday_topfix_
        tp18_lever_790); on 795 no lit-red pixel is left (the whole line dark).
      - Minor, confirmed and fixed: the last 13 frames ended on the back of his head (the look down at the dust SOUTH
        of him turned his face 126 degrees from the lens from 806). NOW the look after the flip goes down the handle
        to its pivot (C.lever.hand_point(t + 5, 0.0): west and down, toward the lens side), 800-816; his face is 39-49
        degrees off the lens and 87-91 px to the cut (legday_topfix_tp18_lever_816).
    MEASURED (the fix pass; tools/legday_top_retime, tools/legday_top_probe, the stills): head -5 / -7 on 790,
      -21 / -28 on 794 (the handle), the swing 795-800, the glance -31 / -28 -> -15 / -33.5 over 800-816, held to
      821; lever on to 794, off from 795; dust 15 / 2 to 794, 0 / 0 from 795; the right hand 0.76 from the handle's
      middle to 794, 0.42 on 797. Face 80 px and 59 degrees off on 790, 83 px / 43.5 on 795, 87 px / 39 on 805,
      90-91 px / 49 on 812-821; eyes x 26-29 %, y 41-42 %; the lever (hero) x 35-58 % y 45-56 % on 790 (x 41-66 %
      after the swap), the narrator x 16-43 % y 35-49 %; the dust points: far end x 76 % y 29 %, middle x 72 % y 36 %,
      by the pier x 56 % y 58 %. Camera 0.029 block on 791 to 0.002 on 821 (the same push length, 0.47 block).
      Palette @790 (G/R 0.97) and @795 (G/R 0.96) pass, lever and narrator 100 % inside the safe area. The pier's
      lower half and the near lantern sit in the caption band (y 62-72 %): nothing essential.
      [SUPERSEDED by THE PREVIEW REVIEW below: TP18_CAM_FIX is that camera, kept.]
    THE PREVIEW REVIEW (Dec 3, motion lens, MAJOR, CONFIRMED on the preview and the build): from the north-west the
      shelf stood beyond him on the left, twelve anvils on their planks, sharp enough to count, from the flip to the
      cut (preview 797-821; out/test/check_legday_review_motion/tp18_row.png, my sheet scratchpad rvfix/tp18_prev.png;
      my probe of that camera: all 12 anvils, planks and pistons inside the frame on every frame). In the game the
      sticky pistons lose power with the dust and retract within 2 ticks, the anvils fall at once: the lever read as
      a dud, and the docstring's "the row is not in this frame" (the premise of the cut 821|822, an overlapping
      action) was not true. The other cure (retract on the flip and re-time rd19 and RELEASE) would move the money
      shot. FIXED: THE ROW OUT OF THE FRAME. The narrator stands east of the lever facing west (Lever.stand()), his
      right arm on his north side, the row south-east of him: from the north (his arm) the row is behind him, from the
      south-west (b18) his arm is hidden behind his body (scouted: scratchpad rvfix/t18a.png). From the WEST, over the
      wall top's back edge, he faces the lens and both arms show: TP18_CAM (-5.2, 59.2, 22.5) -> (-2.3, 60.0, 18.35),
      32 mm f/2.8, a 0.3-block push along the look (ease_out); the shelf is 3-5 blocks behind his right shoulder,
      off the right edge (scouted 12 variants with a row-in-frame probe and 270x480 stills: scratchpad rvfix/
      tp18_scout.py, t18a-e.png; higher cameras brought piston 12 and plank 12 in at the lower right). What it costs:
      the frame holds only the first blocks of the dust line (from the pier to the right edge, just above the
      caption band, lit 15 to 794, dark from 795), not the whole line running away; the game darkens the whole line
      in the same tick, as before. NOW: 788-794 his head turns to the handle, the click on "flipped" 794, the swap
      and the dust dark on 795, his eyes down the handle (toward the lens) 800-816, held to the cut.
      MEASURED (tools.legday_top_probe on the built shot): face 95 px on 790 (22 degrees off the lens), 97 on 795
      (38), 100 on 805 (45), 102 on 821 (33); eyes x 45.6-46.2 %, y 23-25 %; head box y 15.9-33.5 %; the lever (hero)
      x 18-40 %, y 29-51 %; the dust's first block (-2.5, 59.5) at x 63 %, y 58 %. tools.legday_state check 13: no
      anvil, plank or piston of the row inside the frame on 790-821 (94 row meshes, every frame), both skies.
      Stills (540x960, 16 samples, looked at): out/test/legday_review_fix_tp18_lever_790 / _797 / _816[_zones].png
      (his thin arm on the handle and the lit dust on 790; the dust dark on 797; his eyes down the handle on 816).
      palette_check @797: stone G/R 0.96, plants 0.83, lever 100 % and narrator 100 % inside: all pass. Previews:
      render.py 360x640_8spp 790-821 re-rendered; in the new preview mp4 (looked at, 788-836): the cut from the cows
      to his face, the lever's swap and the dust stub dark under "flipped", the cut to the road with the planks out.
      [his look after the flip changed by THE SECOND PREVIEW REVIEW below; the camera and everything to 798 kept]
    THE SECOND PREVIEW REVIEW (Dec 3, viewer lens, minor, CONFIRMED): from the glance down the handle (800-816, held
      to 821) the lens, 3 blocks above his eyes, looked onto the crown of his head: on the preview (the reviewer's 2x
      crops 790 / 800 / 810 / 821, which I looked at) "one lever" showed a purple square with a sliver of face at its
      lower edge. The probe's "39-49 degrees off" was the yaw alone: measured with the pitch (scratchpad r2fix/
      face3d.py, the head's forward axis against the line to the lens) his face was 75 degrees off from the click 794,
      77-79 over 801-821 (head pitch -28 to -33.5, the lens 37 degrees above his eyes). It matters because after tp13
      his face reads nowhere else big (rd21 13-18 px, tp24 36-42 px). FIXED: no glance down the handle (his eyes are
      on the handle from 794 through the click and the dust going dark, 795); on swap + 4 (799) they come UP, west,
      to TP18_LOOK_OUT (-5.2, 59.2, 20.6), a point 1 block above his eyes and just below the lens (ease 8: there on
      807), held to the cut. Not into the lens: a look out over the village, not a wink at the viewer. One move, one
      hold (a 4-frame glance down before it, as suggested, was a 5 degree twitch before a 43 degree move).
      MEASURED (face3d.py, gold, every frame): head pitch -27.9 on 794-799, -6.4 on 803, +8.8 on 805, +15.1 from 807;
      face off the lens (pitch included) 74.6 on 799, 49.6 on 803, 29.4 on "lever" 805, 24.0 on 806, 22.1-22.3 on
      807-821 (the pitch at most 8.2 degrees a frame, 802-804); eyes x 45.6-46.2 %, y 23.1-24.9 %; head box y 15.1-17.3 % at
      its top (the top icons end at 14 %). The camera is unchanged, so tools.legday_state check 13 (no part of the
      row in the frame) is unaffected; re-run: 0 failures on both skies. Stills (540x960, 16 samples, looked at):
      out/test/legday_review_fix_tp18_lever_797 / _803 / _805 / _816[_zones].png (eyes and mouth to the lens from
      805). palette_check @805: stone G/R 0.96, plants 0.83, the lever 100 % and the narrator 100 % inside: all pass.
      Previews: render.py 360x640_8spp 790-821 re-rendered (32 frames) and the preview re-encoded.
    """
    f0, f1 = s.frame_start, s.frame_end
    efe = C.actor("efe", "tp3")                            # empty-handed: his right hand is for the lever
    # placed TP18_PREROLL frames before the cut (efe_tp3 is in no shot before: a pre-roll is allowed), so flip_by's
    # head turn to the handle takes its full 6 frames and is already under way on frame 1, arriving on the click
    C.put(efe, f0 - TP18_PREROLL, "lever_narrator")        # facing west, the lever in front of him
    t = redstone.flip_by(efe, C.lever, C.at(s, "flipped"), look=True, reach=True)   # head to the handle, 6 frames
    C.wire.unpower(t)                                      # the WHOLE line dark on the frame the lever goes off
    # his eyes stay on the handle through the click and the dust going dark, then come UP, west, to a point just
    # below the lens (THE SECOND PREVIEW REVIEW: the glance down the handle showed the crown of his head 800-821)
    efe.look_at(t + TP18_LIFT_AT, TP18_LOOK_OUT, ease=TP18_LIFT_EASE)
    st.use(s, efe)
    C.cam(s, None, focus=C.lever.hand_point(f0), **TP18_CAM)
    st.hero(s, "lever", *C.lever.objects)                  # (a property of the kit parts)
    st.hero(s, "narrator", efe)
    C.lights(s, "gold", near=(-3.0, 57.0, 18.0), radius=10.0)


def tp24_reloading(st, s, C, nar):
    """BEAT 24  "I call it reloading."   frames 1099-1170 (72 f, 3.00 s), sky DUSK. The film's last shot.
    Words: I 1101, call 1104, it 1109, reloading 1110 (spoken to about 1122; its caption holds about a second, to
    1134). Then the last image holds to 1164 and the last 6 frames (1165-1170) are black (END_BLACK): the story's cut
    to black. The music has drained before the cut (films/legday.py MUSIC "end": "b24"): this shot plays dry. (The old
    voice: 1491-1572, 82 f, "call" 1498, "reloading" 1510.)

    STORY: About 3.0 s. Wall top at last light, looking along the row: Steve sets the twelfth anvil on the last plank
    and walks off without a glance. The narrator stays beside the lever, the redstone torch lighting his face, his
    free arm lifting to the lever and stopping there, looking out over the armed row of twelve anvils and the empty
    road below. Hold one second after the last word, then cut to black.
    Cast: Narrator (Efe, slim-arm model), Steve. Effects: twelve anvils as blocks on planks, the last one placed in
    shot; sticky pistons extended; lit redstone dust line; lever; redstone torch held and glowing as the key light on
    his face; lanterns as light.

    MUST BE SEEN, ON WHICH WORD
      frame 1099      the armed row (SHELF "dusk_eleven": eleven of the DUSK set, chipped as they landed), Steve
                      with the twelfth anvil (chipped), the narrator at the lever with his torch, the dusk sky
      "call" 1104 .. "it" 1109   Steve sets the twelfth anvil on the last plank (C.appear(s, C.anvils_dusk[11], f))
                      and walks off without a glance
      "reloading" 1110 .. 1164   the narrator's free arm lifts to the lever and stops there; he looks out over the
                      armed row and the empty road below; his face lit by his torch; HOLD (1.75 s), then black
                      from 1165
      THE ROW IS THE HERO (the review): the anvils standing on their planks must be INSIDE y 14-60 % and clear of
                      the caption band (y 62-72 %, where "reloading" sits 1110-1134) together with the torch-lit face
                      at the lever: st.hero(s, "row", ...) is declared, so --zones / palette_check flag it. PRIORITY:
                      the row first, then the narrator's face size
    SHARED: lever_narrator (= tp18), set_anvil_12th (= tp14). THE WORLD STATE: the twelfth dusk anvil (C.appear).
      The lever is ON again (the lead's re-arm, 1011, inside the dip before cl22): no flip here.
    NEIGHBOURS: before, cl23_legday (the legs at dusk); after, the end (the Reel loops to sq01).
    RISKS (story): "At dusk the narrator's face is only as bright as his practical. The redstone torch is a weak light
      in the game: key his face with a boosted lantern beside the lever and let the torch be the red accent."
      "Long caption words (... reloading) need the reduced letter size ... Check that reloading with its full stop
      fits inside the caption width and hold it a full second." (The lead: the caption system draws long words
      smaller by itself; "reloading" is on screen 1110-1134, see tools/legday_timeline.)
    MEASURED (the set builder, old frames, out/test/legday_set_b24_reloading[_zones].png): above the road south-east of
      the lever, 35 mm: the armed row (dusk set) receding to Steve setting the twelfth and the narrator at the lever
      with his arm up, the dusk sky behind. palette_check fails "stone not magenta" at G/R 0.90: the warm dusk sky on
      the wall top, not the lanterns (0.87 with them off): ACCEPTED (films/legday.py SKIES).
    THE REVIEW (story, confirmed on the lead's first stub still, old frames, out/test/legday_scout_tp24_reloading_1530):
      the set's b24 camera put the anvil row at y 52-100 % (under the caption and the Reels UI) and the road out of the
      frame; "come closer to the narrator" would have dropped the row. THE LEAD'S SCOUTING (out/test/legday_tp24var*
      _tp24_reloading_1535_v*.png: from the south end along the row the row hides the narrator, the anvils overlap; at
      the anvils' height the near ones block him; from the EAST over the road, looking back WNW and down, every anvil
      reads as standing on its plank): TP24_CAM from the east, 24 mm (out/test/legday_scout_tp24_reloading_ 1500 /
      _1545[_zones].png): five chipped anvils on their planks receding to the narrator at the lever, y 43-58 %; the
      planks in the caption band; the lanterns; the dusk sky. TO FIX: the narrator's face is 28 px (tools. legday_geo
      tp24_reloading:1545: eyes x 63 %, y 37 %, 23 degrees off the lens): once Steve has gone the push may end closer on
      him, as long as the last anvils stay inside y 14-60 %. The empty road below is not in this frame.
    THE STAGING: the torch in his LEFT hand (C.narrator(..., hand="left"): toward this camera, the key on his face),
      his body toward the south-west (the lever at his front right), his head on the row; his RIGHT arm lifts to
      the lever on "reloading" (raise_arm side "r"). Check on stills that the hand reaches the lever.
      (THE STUB'S raise_arm(60) left his hand 0.42-0.62 block short of the handle: raise_arm only lifts forward, and
      the lever is at his front RIGHT. Now _hand_on: the forward lift AND the sideways swing searched on the rig.)
    NOW: TP24_CAM, 32 mm f/4 (the stub: 24 mm), from the lead's east position over the road (5.9, 50.6, 20.6), a slow
      push (ease_out: at speed on frame 1, settling into the hold) to (5.1, 52.0, 20.7), aimed lower than the stub: the
      narrator in the top third against the dusk, the last four chipped anvils on their planks across the middle of
      the frame, their planks and the wall face below them (the caption sits on the wall). WHY 32 mm FROM AFAR: pushing
      the 24 mm in to (3.4, 54.0, 20.1) made his face 39 px but brought the nearest anvils down to y 51-82 % (palette
      check FAILED the row hero, 33 % inside: out/test/legday_pal_tp24_reloading_1550 of that version was replaced);
      the longer lens from further back gives the same face size with the row inside the safe area. The same angle as
      tp14 (the morning set of the twelfth): the rhyme of the ending.
      1099      the narrator (efe_tp4, the torch in his LEFT hand at LS.B24_TORCH_WATTS: his key) at lever_narrator facing
                south-west; steve_tp2 on set_anvil_12th with the chipped twelfth. From frame 1 (the fix pass): Steve's
                eyes come down from level to the last plank (1099-1103, 20 degrees of pitch), the narrator's from
                Steve to the plank (1099-1106: he follows the anvil onto it)
      1103/1104 Steve's swing; the twelfth (chipped) anvil stands on plank 12 ON "call"; his hand empty
      1107-1112 Steve's head level (without a glance); from 1110 he turns and walks south along the dust at the game's
                pace, out of the frame's left edge by about 1131 (the push helps)
      1108-1118 the narrator's eyes go from the plank out over the armed row (and the road beyond), 2 frames ahead
                of his hand
      1110-1118 "reloading": his free RIGHT hand rises to the lever's handle and STAYS there (_hand_on: lift and swing
                searched so the grip is nearest the handle's middle)
      1140-1156 a last slow look down at the empty road at the wall's foot; hold 1156-1164; black from 1165 (END_BLACK)
      focus his head; heroes the row (anvils 9-12 of the dusk set: the last four, the review's "last 4-5"), the
      narrator.
    RE-VOICE (Dec 2; old frames 1491-1572): 72 frames (was 82), "call" 5 frames in (was 7), "call" -> "reloading" 6
      frames (was 12). Steve's set (on "call"), his walk (f_set + 6), the hand (on "reloading") and the look down
      ("reloading" + 30, ending 9 frames before the black) are word-relative and still fit. CHANGED: the look out over
      the row was tied to the set (f_set + 8 = 1112, after the hand had started on 1110: the old order was eyes 4 frames
      BEFORE the hand); it is now tied to "reloading" (f_rel - 2 = 1108, ease 10 -> 1118): his eyes lead, his hand
      follows, both settle on 1118. TP24_CAM's push (1.62 blocks) runs over 72 frames (was 82): 1.14 x the approved
      speed, kept. The hold after "reloading" is 1.75 s as before.
    MEASURED (re-timed build; tools/legday_top_retime frame by frame, tools/legday_top_probe, the stills): the dusk
      anvil 12 hidden to 1103, shown from 1104; Steve's swing 1103 (his head's counter-turn 1105-1107), head level
      1107-1112, body 45 -> 1 degree 1110-1113, walking south from 1111: eyes x 40 % to 1110, 22 % on 1119, past the
      left edge on 1127 (feet on 1128); the narrator's right grip 0.62 from the handle's middle to 1110, 0.23 from 1117
      to the end; his head 70 / -23 (turn / pitch) on the plank to 1108, the look out 1108-1118 (70 / -23 -> 61 / -7, at
      most 2.9 degrees a frame), the look down 1141-1156 to 63 / -32, still 1156-1170. Camera 0.044 block on 1100 (the
      approved 0.040), 0.001 on 1170. tools/legday_top_probe: his face 36 px on 1099, 39 px on 1118, 42 px on 1156-1164,
      13-23 degrees off the lens, eyes x 66-67 % y 21-26 % (head box y 18-28 %); the row (hero) x 6-78 % y 34-57 % on
      1104 and y 32-62 % on 1156-1164 (the nearest anvil cut by the left edge, as approved). Stills: see the module
      docstring, THE EVIDENCE.
    THE REVIEW (fix pass, Dec 3):
      - Minor, confirmed and fixed: 1099-1102 moved only by the camera push (both still until Steve's swing on 1103,
        after a cut from the moving climbers of cl23). NOW both heads move from frame 1: Steve looks from level
        (toward the shelf) down to the plank he is about to set on (head 18 / -5 -> 28 / -25 over 1099-1103, at most
        7.7 degrees a frame), as a player aims a placement; the narrator looks from Steve's face to the plank
        (19 / 0 -> 70 / -23 over 1099-1106, at most 12.5 degrees a frame), held 1106-1108, then the look out as
        before. Steve's "without a glance" is after the set and is unchanged. Everything from "call" on is the same
        (tools/legday_top_retime: anvil on 1104, hand 0.62 -> 0.23 over 1110-1117, look out 1108-1118, look down
        1141-1156). Stills out/test/legday_topfix_tp24_reloading_1101 / _1104[_zones].png; palette @1104 passes
        (G/R 0.95; row x 8-76 % y 35-56 %, 100 % inside; narrator 100 %).
    THE PREVIEW REVIEW (Dec 3, viewer lens, minor: the punchline's speaker is a small figure in the top third; the
      film never shows his face big after tp18): CONFIRMED (his face 42 px at 540 on 1156, eyes y 21.5 %) and
      ACCEPTED AS IT IS after measuring the docstring's own TO FIX (a second push after Steve has gone): on the built
      camera of 1156 (tools.legday_top_probe, static variants) a zoom to 38 mm gives 50 px but puts the top of his
      head at y 12.6 % (under the Reels icons); 40 mm re-aimed 0.34 higher, 52 px with his head at 14.3 % and the row
      to y 68 %; 42 mm re-aimed, 54 px with the row's planks to y 72 %. The head-to-planks span is 43 % of the frame
      at 32 mm and grows with the lens, so about 60 px (the review's aim) cannot be had with the last anvils inside y
      14-60 %, and the best gain (52 px, +24 %) would sit his head on the icons' edge in the film's last image. The
      row stays the hero; rd21's acceptance no longer cites his face in tp24 (films/legday_road.py rd21).
    """
    f0, f1 = s.frame_start, s.frame_end
    f_set, f_rel = C.at(s, "call"), C.at(s, "reloading")
    efe = C.narrator("tp4", watts=LS.B24_TORCH_WATTS, hand="left")    # the torch on the camera's side: his key
    steve = C.actor("steve", "tp2")
    p = C.P("lever_narrator")
    a = C.P("set_anvil_12th")
    C.put(efe, f0, "lever_narrator", toward=(p[0] - 1.0, p[1] - 1.0))   # south-west: the lever at his front right
    steve.place(f0, a, C.yaw("set_anvil_12th"))
    C.carry_anvil(steve, dusk=True, index=11)              # the twelfth, carried back up: chipped (CHIPPED)
    # THE REVIEW (fix pass): both stood still for 4 frames after the cut; now both heads move from frame 1:
    efe.look_at(f0, steve.eye_point(f0), ease=0)           # from Steve ...
    efe.look_at(f0, PLANK12_TOP, ease=f_set + 2 - f0)      # ... to the last plank (toward the lens), following the
    #                                                        anvil onto it 2 frames after "call" ...
    efe.look_at(f_rel - 2, ROW_OUT, ease=10)               # ... then out over the armed row and the road below,
    #                                                        his eyes leading his hand by 2 frames (re-voice: tied to
    #                                                        "reloading", not to the set: "call" -> "reloading" is 6 f)
    _hand_on(efe, f_rel, C.lever.hand_point(f_rel, 0.5), ease=8)   # his free (right) hand to the lever, and it stays
    efe.look_at(f_rel + 30, ROAD_BELOW, ease=16)           # a last slow look down at the empty road
    steve.look_at(f0, (a[0] + 2.0, a[1] - 1.0, 19.4), ease=0)   # level, toward the shelf ...
    steve.look_at(f0, PLANK12_TOP, ease=f_set - 1 - f0)    # ... his eyes down to the plank, there for the swing
    steve.attack(f_set - 1)
    C.appear(s, C.anvils_dusk[11], f_set)
    steve.hold(None, frame=f_set)
    steve.look_at(f_set + 3, None, ease=5)                 # without a glance: head level, straight ahead
    away = (-2.5, 50.0, LS.WALK_Z)
    steve.walk(f_set + 6, [a, away])                       # at the game's pace, off the frame's left edge
    st.use(s, efe, steve)
    C.cam(s, None, focus=efe.head, **TP24_CAM)
    st.hero(s, "row", *[an.objects()[0] for an in C.anvils_dusk[8:12]])  # THE PAYOFF: the last four of the
    #                                                                       re-armed row (9-12) first
    st.hero(s, "narrator", efe)
    C.lights(s, "dusk", near=(-2.0, 52.0, 18.0), radius=14.0)
