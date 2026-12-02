"""The Hello, sequence MEADOW: the exit gate, the meadow road, the dark forest wall at its end and the three signs
(the floating oak, the bare oaks, the sand pyramid). Beats 6, 7, 8, 12, 13, 14 (shots me06_leave, me07_return,
me08_nohello, me12_floating, me13_bare, me14_pyramid), sky "meadow" (me07 and me08: "dawn"). One function per
shot; the contract is in
films/hello_common.py (tags "me...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE (engine/sets.py hello_set, built into the village: read its docstring, "FOR THE DIRECTOR OF THE HELLO"):
  exit_gate (0.5, 24.5); the road runs north to the forest; the tree line at y 58, the gap at forest_gap
  (0.5, 57.6) (he stands there facing the village); forest_approach (0.5, 54.5); the path road_to_forest (exit_gate
  -> gap -> forest_gap_in, behind the east trunk). The floating oak at (-12.5, 47.5) (floating_oak_under: stand
  here; floating_oak_target: the hanging log); the bare oaks at (17, 44), (20, 46), (17, 48) (bare_oaks_among,
  bare_oaks_center); the pyramid at (12, 45) (pyramid_beside; path pyramid_round, half way round by the west;
  C.set["pyramid"]["sides"]). hello_set's proof cameras are C.set["cameras"] (C.cam(s, "set:floating") etc.):
  gate, side, inside, deep, floating, bare, pyramid; proof stills out/test/sets_sheet_a.png, sets_sheet_b.png.
  Plant-free for cameras: the road and the lane west of it (x -3..3) up to the gap, the bay x -11..-4, y 50..57,
  and the ground between each set camera and its subject. Thick grass 3-7 blocks in front of the trunks.
THE SKIES: "meadow" = the look-dev golden sun (azimuth 62: north-east, behind the wood; elevation 27) with NO haze,
  so the gaps between the trunks are black (with the village's haze the wall is dark brown). Every proof still of
  hello_set was made under exactly this sky. Keep the wood behind the subjects.
  "dawn" (me07, me08: "He came back at sunrise"): since the lead's pass dict(preset="dusk", az=75.0, el=4.0,
  bloom=1.0, grade="warm", haze=0.0, cloud_offset=(9, -6)) (this sequence's request, tested with
  tools/hello_meadow_dawn_test.py): a pink horizon over the wood, an indigo top with the last stars, the clouds pink
  and in new places, the wall still black; looking west (me08) a deep blue sky with pink clouds over the village,
  its lanterns lit. The first dawn ('golden', elevation 9) read as beat 6's afternoon side by side with me06 (the
  same blue sky, every cloud in the same place: both reviews). Stills: out/test/hello_lead_me07_return_470_zones.png,
  hello_lead_me08_nohello_505_zones.png; palette_check passes on 460 and 505 (lead's pass; the delivered cut's frame
  numbers; re-voiced: me07@334 and me08@380 pass). The story's risk "if it still feels like the same afternoon" is
  answered by the sky, since its night insert cannot be had (fixed cuts).
THE RE-VOICE (Dec 2, the client's narrator am_adam x 1.35): every cut moved (me06 235-307, me07 308-356 after the
  dip, me08 357-404, me12 538-591, me13 592-630, me14 631-683; the shots are 24-29 % shorter, the pauses the same).
  Every frame number in this file is the re-voiced film's (1220 frames) unless it says "the delivered cut"; each
  shot's docstring says what the new timing changed (THE RE-VOICE) and what was measured on it. Changed in code:
  me07's head drift after the dip (ME07_DRIFT: its speed kept, its reach scaled), me08's stop and look-up
  (ME08_STOP_AFTER 2, the look ends on "crouch"). Kept and decided: me06's walk (STEVE_PRE 32: Steve 10.9 blocks
  off on "woods", not 16), me12's push (1.9 blocks over 54 frames, 37 % faster), me14's walk speed (the child
  enters mid-frame). Preview: out/test/hello_meadow_revoice_motion.mp4.
TAGS TAKEN (twins): child_me (me06, me07, me12, me13: placed on each shot's first frame, never pre-rolled),
  child_me2 (me08: pre-rolled from frame 345, i.e. INSIDE me07: never use it in me07), child_me3 (me14: pre-rolled
  from 555, inside me12), watcher_me (me07, me08, me13), steve_diamond_me (me06: pre-rolled from 203). A new twin:
  me4, me5 ...
THIS SEQUENCE'S OWN PLACES AND CAMERAS are the constants below (GATE_CHILD, STEVE_IN, ME08_CAM, ME12_*, ME13_*,
  ME14_*, ME07_CAM); the only shared camera is CAMS "gate" (me06; since the review of the whole-film preview me07
  has its own ME07_CAM from the same position: 30 mm, a slow push, f/2.0: the dip hides the change). hello_common's
  PLACES "gate_child"
  (since the lead's pass (0.1, 25.9), this file's spot: GATE_CHILD reads it; the stub's (0.15, 26.6) was dead centre
  on the road's axis, the child a brown box from behind) and "road_stop" (me08). me08's camera is its own:
  C.cam(s, None, **ME08_CAM).
LOOKS: _cheat keeps a villager that watches something beyond itself turned at most MAX_OFF (65) degrees from the
  lens (rendered: at 100-118 degrees the nose hides behind the head and the child is a brown box; at 78 only a 2 px
  nose and part of one eye; at 65 the nose stands out and both eyes show, and the look still points at what it
  watches; at 55 it looks at the camera's side instead); _gaze follows a moving target with such a cheated look.
THE WATCHER (beats 7, 8, 13): C.actor("watcher", "me") = plain Steve, dead still; never his face (beat 7: about
  42 px tall at the gap with ME07_CAM's 30 mm, 30 px with the 22 mm gate lens; at f/4 his face showed two pale eye
  whites, so me07 is at f/2.0: an even skin-coloured smudge).
LIGHT: C.lights(s, "gold", near=<point>, radius=12) (daylight; the village's torches are far away: keep them off).
"""
import math

from engine import characters as CH
from films import hello_common as HC

# ---------------------------------------------------------------------------------------------------------------
# this sequence's own places and cameras (the SHARED ones are hello_common's: CAMS "gate" in me06 / me07)
# ---------------------------------------------------------------------------------------------------------------
# the child's block at the gate, beats 6 and 7 (the same in both): left of the road's axis, so that Steve walks past
# it on its right and the lens sees it in three-quarter (hello_common's "gate_child", (0.15, 26.6), is dead centre:
# the child was a brown box from behind)
GATE_CHILD = HC.PLACES["gate_child"]        # (0.1, 25.9): the shared place since the lead's pass
# Steve's walk in beat 6: from the village, past the lens's right shoulder and the child, onto the road's axis and
# up the meadow road (road_to_forest's own nodes from y 35 on: they follow the terrain)
STEVE_IN = ((1.55, 19.6), (1.5, 23.0), (1.3, 26.5), (0.9, 29.5), (0.6, 32.5))
STEVE_PRE = 32                   # he starts this many frames before beat 6 (in no shot before: a pre-roll is allowed)
ME07_FSTOP = 2.0                 # beat 7's depth of field (beat 6's gate camera keeps its f/4): the watcher soft
# beat 7's OWN camera (the review of the whole-film preview): from the gate camera's position, behind the dip to
# black, a 30 mm lens (the gate's 22 mm left him 30 px tall at 540x960, 3 % of the frame: on a phone the road read as
# empty) aimed 2.5 blocks west of him and low (the child whole at the left, its chin over the caption band), and a
# slow linear push of ME07_PUSH blocks along the aim with a pan that keeps the child where it is (the locked gate
# camera was a still photograph after the dip: 0.07-0.21 grey levels from frame to frame). The aim's z was 1.6 / 1.0
# until the last review of the preview: the head-down child's chin then reached 64 % of the frame height, 2 % into
# the caption band (0.62-0.72), and "came", "back", "sunrise" sat on its nose and chin; one block lower (about 1.6
# degrees more tilt) its head ends at 61-62 %, above the band
ME07_PUSH = 0.3
_G = HC.CAMS["gate"]["pos"]
_T0, _T1 = (-2.0, 57.6, 0.6), (-3.1, 57.6, 0.0)     # (z 1.6 / 1.0 until the last review: see me07)
_D = math.dist(_G, _T0)
ME07_CAM = dict(pos=_G, target=_T0, pos1=tuple(g + ME07_PUSH * (t - g) / _D for g, t in zip(_G, _T0)), target1=_T1,
                lens=30.0, fstop=ME07_FSTOP)
ME07_HANDHELD = 0.012            # as dg22's hold (TWO_SHOT_HANDHELD): a slow float of a few pixels, never still
ME07_DRIFT = 15                  # frames of the approved head drift after the dip (24 degrees, the delivered cut): its
#                                  speed is kept, its reach scales with the frames the re-voiced shot has for it
# beat 8: in the forest gap behind his right shoulder (he faces the village, so his right is west), a little below
# his shoulder, 28 mm tilted 4 degrees down: his teal shoulder and the back of his head soft at the left edge, the
# child down the road in the middle of the frame; a slow push
ME08_STOP_AFTER = 2              # the child stops this many frames after "didn't" (361 + 2 = 363; "crouch" is 366:
#                                  5 frames after "didn't", 7 before the re-voice, when it was 3)
ME08_CAM = dict(pos=(-0.6, 59.0, 1.2), target=(0.5, 54.6, 0.88), pos1=(-0.52, 58.72, 1.18),
                target1=(0.5, 54.6, 0.86), lens=28.0, fstop=2.0)
# beat 12: low in the meadow east-north-east of the floating oak (the side of hello_set's own 'floating' proof
# camera: the ground behind falls away, sky and clouds under the canopy; from due east a grassy bank filled the gap
# and the wood's south-west trunk stood under the canopy's edge like its own trunk), looking west-south-west; a slow
# linear push from the whole floating canopy and its hanging log to the child under its east edge, lit by the sun
# behind the lens
ME12_CHILD = (-9.5, 48.35)
ME12_CAM = dict(pos=(-4.2, 50.2, 0.3), target=(-12.0, 47.5, 2.0), pos1=(-6.0, 49.6, 0.3),
                target1=(-12.0, 47.3, 1.4), lens=24.0, fstop=2.8)
# beat 13: from the forest edge north-north-east of the bare oaks (hello_set's 'bare' camera, lower, pushing in
# half a block and drifting left), his back among the trunks, the village roofs beyond him; the child at the left edge, east of him
ME13_FACING = (14.0, 30.0)               # where he looks: the village's north-east roofs
ME13_CHILD = (19.3, 46.0)               # between the left trunk and him (at (19.6, 45.7) the trunk cut it in half
#                                         and a dandelion sat behind its crossed arms)
ME13_CHILD_TOWARD = (19.85, 47.35)      # its body faces north-north-east, about at the lens: both its looks (up the
#                                         trunk on its right, him on its left) lie inside the head's 70 degrees
ME13_TURN = 14                          # frames of its head turn from the trunk to him ("takes" - 3 .. "leaves" + 2)
ME13_CAM = dict(pos=(21.1, 55.0, 1.9), target=(18.3, 46.5, 2.35), pos1=(21.2, 54.42, 1.9),
                target1=(18.4, 46.5, 2.35), lens=30.0, fstop=3.2)
# beat 14: from the meadow west of the pyramid (the bare trunks behind it), low, a slow sideways track north with
# the child, who walks round the south-west corner and along the west face and stops past the north-west corner
ME14_WALK = ((9.3, 41.4), (7.7, 42.4), (7.7, 46.6))
ME14_STOP = "in"                 # the word on which the child stops (it walks on "Nobody built the sand pyramid")
ME14_SPEED = 1.35
ME14_OFF = 65.0                  # its head on the wood, cheated to at most this far from the lens (walk and stop)
ME14_CAM = dict(pos=(2.6, 44.6, 0.75), target=(12.0, 45.2, 0.95), pos1=(2.6, 45.7, 0.75),
                target1=(12.0, 45.7, 0.95), lens=26.0, fstop=2.8)
MAX_OFF = 65.0           # a villager watching something beyond itself is turned at most this far from the
#                                  lens (degrees between its nose and the lens): its nose stands out and both eyes
#                                  show, never the brown box from behind (CONTRACT: villagers from behind; at 78 only
#                                  a 2 px nose and part of one eye showed, review: check_hello_meadow_me06_off65/78)


def _road(C, y0, y1):
    """The points of road_to_forest between y0 and y1 (on the ground: the path follows the terrain)."""
    pts = [p for p in C.v.paths["road_to_forest"] if y0 <= p[1] <= y1]
    return pts


def _bearing(a, b):
    """Compass bearing (degrees clockwise from north, +Y) from a to b."""
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _cheat(c, frame, target, cam_pos, max_off=MAX_OFF):
    """The point c looks at instead of `target` so that its nose is never more than `max_off` degrees from the lens:
    the target itself while it is within that, otherwise the same point turned toward the camera (about the eyes)."""
    eye = c.eye_point(frame)
    t = (target[0], target[1], target[2]) if len(target) == 3 else (target[0], target[1], eye.z)
    to_t = _bearing(eye, t)
    to_cam = _bearing(eye, cam_pos)
    off = (to_t - to_cam + 180.0) % 360.0 - 180.0          # signed: target relative to the camera direction
    if abs(off) <= max_off:
        return t
    b = math.radians(to_cam + math.copysign(max_off, off))
    flat = math.hypot(t[0] - eye.x, t[1] - eye.y)
    return (eye.x + flat * math.sin(b), eye.y + flat * math.cos(b), t[2])


def _gaze(c, f0, f1, target_of, step=3):
    """Keep c's head on target_of(frame) from f0 to f1 (re-aimed every `step` frames, smooth: Character.track with
    a target that is a function of the frame). The head is already on target_of(f0) at f0 (no ease-in)."""
    yk, pk = [], []
    f = int(f0)
    while True:
        yaw, pitch = c._aim(target_of(f), f)
        yk.append((f, yaw))
        pk.append((f, -pitch))
        if f >= f1:
            break
        f = min(int(f1), f + step)
    CH._segment(c.head, "rotation_euler", 2, yk, "BEZIER")
    CH._segment(c.head, "rotation_euler", 0, pk, "BEZIER")
    return f1


def me06_leave(st, s, C, nar):
    """BEAT 6  "One day he put on his best armor and walked into the woods."   frames 235-307 (73 f, 3.04 s), sky
    meadow. Words: One 237, day 240, he 244, put 246, on 248, his 251, best 253, armor 259, and 270, walked 271,
    into 277, the 280, woods 282 (sounding to 291). The pause after it is 0.8 s; the encoder dips to black on 308
    (fading out over 304-307). (The delivered cut, am_michael: 319-420, 102 f; "woods" 391: the re-voice of Dec 2.)

    STORY: Golden hour at the exit gate, low wide lens, camera still. Steve in full enchanted diamond armor, the
    glint sliding over it, diamond sword in hand, walks away from the camera down the meadow road toward the black
    wall of dark oak trunks at its far end, getting small and bright against it. In the foreground the baby
    villager stands on the last path block in three-quarter profile, watching him go. About 4 seconds. The next
    shot repeats this framing.
    Cast: Steve, baby villager (narrator). Effects: full diamond armor with enchantment glint, diamond sword, dark
    oak forest wall at the end of the road.

    MUST BE SEEN, ON WHICH WORD
      frame 235       Steve already walking away (pre-rolled: he is in no shot before), the glint on the armor
      "best" 253 .. "armor" 259    Steve still big enough for the diamond armor to read (cyan, helmet, sword)
      "woods" 282 .. 307   Steve small and bright against the black trunks, NOT yet past the tree line (y 58): the
                      sets notes: a figure inside the wood stays fully lit, so the shot ends before he reaches it
      the whole shot  the child on the last path block in three-quarter profile (its nose against the meadow:
                      cheat its look toward the lens, C.to_lens; never the brown box from behind)
    SHARED: CAMS "gate" (= hello_set's gate camera): no move, only the handheld (0.004). me07_return, after the dip,
      has its own ME07_CAM from the same position (30 mm, a slow push, f/2.0: the review of the whole-film
      preview). The child's block in both shots: GATE_CHILD (replaces PLACES "gate_child").
      Cast: C.actor("steve_diamond", "me"), C.actor("child", "me").
    NEIGHBOURS: before, dg05_nod (the doorstep, the child runs off); after, me07_return: the same place from the
      same spot, a little tighter, after a dip to black (the night that passed).
    RISKS (story): "He came back at sunrise without it": at distance diamond armor and the teal shirt are both in
      the cyan family: keep Steve near enough while the armor must read (he walks 4.3 blocks a second). The glint:
      players.equip(enchanted=True) is on (C.actor did it, and the stamp work-around).
    NOW: CAMS "gate" exactly (22 mm f/4, no move, handheld 0.004), focus on Steve's head (it follows him). Steve
      (pre-rolled STEVE_PRE = 32 frames, from 203, in the village) is at speed on frame 235, 2.7 blocks from the lens,
      past its right shoulder and beside the child, his back filling the right half (diamond helmet and glint at y
      22-40 %); he walks up the road's axis at the player's 4.32 blocks/s and is 6.8 blocks off on "armor" (the suit
      reads cyan, helmet, sword), 10.9 on "woods", 15.4 at 307: small and bright against the black trunks, 20 blocks
      short of the tree line (never inside the wood). The child on GATE_CHILD (its own block, left of the axis), body
      toward the road ahead: its head is on Steve as he passes (three-quarter face, looking up at him, 235-238), then
      follows him up the road cheated to MAX_OFF, 65 degrees (nose in profile toward him, both eyes), and sinks a
      little from "woods" + 3 (285-301, ending 3 frames before the fade): beat 7 finds it with its head down. Hero:
      Steve.
      THE RE-VOICE (Dec 2): the shot is 29 frames shorter and "woods" comes 47 frames after the cut (72 before): at
      the same walk he is 10.9 blocks off on "woods" (16 before) and 15.4 at the end (20.6): the size he had on
      "woods" in the delivered cut is now reached at the cut. Kept so, decided: a longer pre-roll puts him past the
      child before frame 1 (the pass and the child's look up at him, the opening image, are lost: each extra frame
      is 0.18 block); a faster pace is the sprint, another mood. Rendered at 282 he still reads small and bright
      against the black trunks, his feet above the caption band; "walked into the woods" (271-282) has him walking.
    MEASURED (re-voice; tools.hello_geo; stills out/test/hello_meadow_revoice_me06_leave_235/282[_zones].png at
      540x960 / 16 samples, preview out/preview/hello/270x480_10spp 235-307): Steve's head x 58-90 %, y 22-40 % at 235
      (119 px wide), x 46-57 %, y 43-48 % on "armor" (259, 43 px; it was 32 px), x 45-51 %, y 47-50 % on "woods" (282,
      27 px; was 18), 19 px at 307 (was 14 at 420), 166-179 degrees off his nose (his back, always); his feet at y
      58 % on "woods". The child's eyes x 25 %, y 56 %, head y 48-62 %, face 46 px; its head 51 degrees off the lens at
      235, 65-68 from 238 on (hello_meadow_probe's 'off'; hello_geo's: 44 at 235, 65 on "armor"). palette_check
      me06_leave@259 ("armor") passes everything (hero steve x 49-55 %, y 47 %, 100 % inside the safe area).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve_diamond", "me")
    kid = C.actor("child", "me")
    cam = C.camera_spec("gate")["pos"]
    # Steve: pre-rolled from the village, at speed on frame 1, past the lens's right shoulder and the child, then
    # up the road's axis toward the wall (never past the tree line: the walk is cut by the dip long before)
    pts = [C.stand(p) for p in STEVE_IN] + list(_road(C, 34.0, 53.0))
    fs = f0 - STEVE_PRE
    steve.place(fs, pts[0], HC.yaw_to(pts[0], pts[1]))
    steve.walk(fs, pts, ramp=(True, False))
    # the child on its block, body toward the road ahead of it; its head on Steve as he passes, then following him
    # up the road, turned no further from the lens than MAX_OFF (its nose in profile against the meadow)
    C.put(kid, f0, GATE_CHILD, yaw=HC.yaw_to(GATE_CHILD, (GATE_CHILD[0] + 0.94, GATE_CHILD[1] + 0.34)))
    look = lambda f: _cheat(kid, f, steve.eye_point(f), cam)
    kid.look_at(f0, look(f0), ease=0)
    down = C.at(s, "woods") + 3
    _gaze(kid, f0, down, look, step=3)
    # as he reaches the black wall ("woods") the child's head sinks a little: it is how beat 7 finds it at dawn
    d = look(down + 14)
    kid.look_at(down, (d[0], d[1], d[2] - 2.2), ease=16)
    st.use(s, steve, kid)
    C.cam(s, "gate", focus=steve.head, handheld=0.004)
    st.hero(s, "steve", steve)
    C.lights(s, "gold", near=C.A["exit_gate"], radius=12.0)


def me07_return(st, s, C, nar):
    """BEAT 7  "He came back at sunrise without it."   frames 308-356 (49 f, 2.04 s), sky dawn; the encoder dips
    to black ON frame 308 (dip out 4, hold 1, back 4: fading 304-307, black on 308-309, up again by 313).
    Words: He 310, came 311, back 316, at 321, sunrise 322, without 333, it 339 (sounding to 342; 0.7 s after it).
    (The delivered cut: 421-484, 64 f; "sunrise" 442.)

    STORY: A six-frame dip to black, then the identical framing. The road is empty except for one figure in
    Steve's plain teal shirt, no armor, empty hands, standing dead still at the far end where the trees begin,
    facing the village. He is out of focus and too small for a face to be read, but large enough that bare arms
    and a bare head show. The child, on the same path block, lifts its head. No camera move. About 3 seconds.
    Cast: the watcher (far, face unreadable), baby villager (narrator). Effects: dip to black to mark the night
    that passed, same camera as beat 6, focus held on the child.

    MUST BE SEEN, ON WHICH WORD
      frame 313 on    (the picture is back) the same place as me06, a little tighter (ME07_CAM): the empty
                      road, him at forest_gap
      "sunrise" 322   the child lifts its head toward him (a slow look_at up, held)
      "without" 333 .. "it" 339    bare arms, bare head, teal shirt: no armor, no sword
    SHARED: none of the camera since the review (ME07_CAM starts at CAMS "gate"'s position; me06 keeps CAMS
      "gate" itself). GATE_CHILD, C.A["forest_gap"]
      (he stands there facing the village; yaw 0 faces south). Cast: C.actor("watcher", "me"), and the child: the
      child of me06 is in the shot before: place it on f0 (no pre-roll needed: the frame is black until 309), or a
      FRESH twin C.actor("child", "me4"). NOT "me2": me08 pre-rolls child_me2 from frame 345, inside this shot.
    SKY: "dawn" (the module docstring): the same place, another light.
    NEIGHBOURS: before, me06_leave; after, me08_nohello (the same road from the side: the child runs up to him).
    RISKS (story): the golden sky plays both evening and morning: answered by the "dawn" sky, the dip and the
      figure large enough that bare arms and a bare head show; beat 8's teal shoulder confirms it. The night insert
      the story offers is not available (the narration fixes every cut). Plain Steve skin (sets notes: his eye
      whites are two pale dots at 30 px: the white-eyed skin would be brighter).
    NOW (since the review of the whole-film preview): ME07_CAM, its own camera behind the dip: the gate camera's
      position, 30 mm f/2.0 (ME07_FSTOP) aimed 2.5 blocks west of him and low (_T0 z 0.6; since the last review of
      the preview one block lower than it was, z 1.6, about 1.6 degrees more tilt: the head-down child's chin sat
      2 % inside the caption band and "came" / "back" / "sunrise" touched its nose and chin; now its whole head is
      above the band from the first frame), a slow LINEAR push of 0.3 block along the aim (ME07_PUSH) with a pan
      of 1.1 blocks west and 0.6 down at his distance that holds the child in place, handheld 0.012
      (ME07_HANDHELD, dg22's); focus on the child. With the gate camera exactly (22 mm,
      locked, handheld 0.004) he was 30 px tall at 540x960, 3 % of the frame: on a phone the road read as empty on
      "He came back"; and the frame changed by 0.07-0.21 grey levels a frame for 2.6 s, a still photograph after
      the dip. The change of lens is hidden by the dip (black 308-309); the place is the same (the gate, the road,
      the black wall), the frame is a little tighter. He stands at forest_gap, yaw 0 (facing the village), dead
      still, nothing keyed but his place. The child on GATE_CHILD (the same block as me06), its body turned back
      toward the gate, head down toward the ground (its face, looking down, three-quarter to the lens): it waited
      all night. Its head drifts a little from 310 to 318 (alive as the dip lets the picture back), and from 320 to
      334 ("sunrise" 322) it lifts and turns up the road to him, cheated to MAX_OFF (nose in profile, both eyes);
      then it keeps peering at him, the head rising and turning a few degrees more to the cut (336-354). Hero: the
      child.
      THE RE-VOICE (Dec 2): every key was already word-relative ("sunrise", f0, f1); one thing broke: the drift
      after the dip had 8 frames instead of 15 for the same 24 degrees, 3 degrees a frame: a head turn, not a drift.
      Now ME07_DRIFT keeps the approved drift's speed and its reach scales with its frames (8 of 15: 12 degrees, rel
      -9 -> +3), and the lift on "sunrise" does the rest of the turn with the tip (14 frames: 16 degrees of yaw, 26
      up). The push (0.3 block, linear) now runs over 49 frames, 30 % faster: still a slow float.
    MEASURED (re-voice; tools.hello_geo at 310 / 314 / 322 / 334 / 339 / 356, tools.hello_meadow_probe keys; stills
      out/test/hello_meadow_revoice_me07_return_314/322/334[_zones].png at 540x960 / 16 samples, preview
      out/preview/hello/270x480_10spp 308-356): him eyes x 61 -> 65 %, y 47.7 -> 46.3 %, face 11-12 px, 35 blocks: at
      f/2.0 an even smudge (teal shirt, bare arms, bare head, blue legs against the black trunks); the child's eyes x
      27-29.5 %, y 52.6-53.5 %, head x 11-51 %, y 42.8-61.3 % head down (310-322), 41.7-58.2 % once lifted (334 on),
      face 61-66 px; its head 44 degrees off the lens at 310, 49 at 314, 55 on "sunrise" 322, 64-65 from 332, 68 at
      350-356 (hello_meadow_probe's 'off'). palette_check me07_return@334 passes everything (robe hue 10, skin s 0.43,
      plants 0.75 of the grass, hero child x 13-41 %, y 43-57 %, 100 % inside).
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.actor("child", "me")
    cam = C.camera_spec("gate")["pos"]
    him = C.watcher(s, "me", place=C.A["forest_gap"], yaw=0.0)
    # the child waited on its block all night: body turned back toward the gate, head down; it drifts a little
    # (alive from the first frame the dip lets through), and on "sunrise" it lifts its head and turns it up the road
    # to him (cheated toward the lens: the nose in profile)
    C.put(kid, f0, GATE_CHILD, yaw=HC.yaw_to(GATE_CHILD, (GATE_CHILD[0] + 0.87, GATE_CHILD[1] - 0.5)))
    gx, gy = GATE_CHILD
    kid.look_at(f0, (gx + 1.1, gy - 0.9, 0.0), ease=0)
    up = C.at(s, "sunrise")
    # the drift keeps the approved one's SPEED (24 degrees over ME07_DRIFT frames in the delivered cut): with less
    # time before "sunrise" it goes less far (the re-voice: 8 frames, half the way; at the full 24 degrees in 8
    # frames it was a head turn, not a drift), and the lift on "sunrise" does the rest of the turn up the road
    drift = up - 4 - f0 - 2
    k = min(1.0, drift / float(ME07_DRIFT))
    kid.look_at(f0 + 2, (gx + 1.1 + 0.2 * k, gy - 0.9 + 0.55 * k, 0.0), ease=drift)
    lift = kid.look_at(up - 2, _cheat(kid, up + 12, him.eye_point(up), cam), ease=14)
    # then it keeps peering at him: a slow settle of the head, a few degrees higher and nearer him, to the cut (the
    # locked gate camera gives the tail no other life)
    e = him.eye_point(f1)
    kid.look_at(lift + 2, _cheat(kid, f1, (e.x, e.y, e.z + 3.5), cam, max_off=MAX_OFF + 4.0), ease=f1 - lift - 4)
    st.use(s, kid)
    # its own camera (ME07_CAM): the gate camera's place, 30 mm, a slow linear push with a pan, the handheld of
    # dg22's hold; f/2.0 (at f/4 his face 35 blocks off showed two pale eye whites; at f/2.0 it is an even smudge)
    C.cam(s, None, focus=kid.head, handheld=ME07_HANDHELD, ease="linear", **ME07_CAM)
    st.hero(s, "child", kid)
    C.lights(s, "gold", near=C.A["exit_gate"], radius=12.0)


def me08_nohello(st, s, C, nar):
    """BEAT 8  "He didn't crouch."   frames 357-404 (48 f, 2.00 s), sky dawn (the morning of beat 7).
    Words: He 359, didn't 361, crouch 366 (sounding to 375). The pause after it is 1.3 s (frames 376-404: nothing
    comes back). (The delivered cut: 485-540, 56 f; "didn't" 490, "crouch" 497.)

    STORY: The same road from the side, at child height. The shot opens on the child's last two running steps. It
    stops three blocks short of him, tips its head back and nods twice. His teal shoulder and the back of his head
    sit out of focus at the edge of the foreground. Nothing comes back. Hold on the child with its head still tipped
    up. About 2.5 seconds.
    Cast: baby villager (narrator), the watcher (shoulder and back of head only). Effects: baby villager run and
    stop, nod twice, unanswered, strong defocus on the foreground figure.

    MUST BE SEEN, ON WHICH WORD
      frame 357       the child running (two last steps: a twin pre-rolled, C.actor("child", "me2"))
      "didn't" 361    it stops at "road_stop", three blocks short of him
      "crouch" 366 .. 380   head tipped back (look_at his face), two nods (C.hello_nod)
      to frame 404    hold: the head still tipped up; he does not move at all
      the whole shot  his teal shoulder and the back of his head soft at the foreground edge; NEVER his face
    SHARED: C.A["forest_gap"] (his place, as in me07), PLACES "road_stop". Cast: C.actor("watcher", "me"),
      C.actor("child", "me2") (a twin: the "me" child is in me07, the shot before, and this one must already run).
    NEIGHBOURS: before, me07_return (the gate camera); after, sq09_watches (the square). Hard cuts.
    NOTES: the last 20 blocks of road lie in the wood's shadow under this sky (sun in the north-east): the child
      at road_stop is in shade; a camera from the west side of the road ("from the side") puts the low sun behind
      the lens's left shoulder. The 'side' proof camera (C.set["cameras"]["side"]) is a start.
    NOW: ME08_CAM: in the forest gap behind his right shoulder, at his shoulder height (z 1.2), 28 mm f/2.0 tilted
      4 degrees down, a slow push (0.3 block); focus on the child. His head (back and ear side) and teal shoulder
      soft at the left edge, his head turned to the child (only his head: he is placed once, still). The child
      (child_me2, pre-rolled from 345) runs the last 3.3 blocks of the road toward him, running on frame 357, stops
      on road_stop at 363 ("didn't" 361 + ME08_STOP_AFTER 2), its head goes up to his face from 361 and is there ON
      "crouch" (366), and nods twice on "crouch" (366-380); then holds, head up, to 404 (24 frames). Nothing comes
      back. The village beyond in the low sun, the child in the wood's shade. Hero: the child.
      THE RE-VOICE (Dec 2): "didn't" -> "crouch" is 5 frames (7 before). With the old stop (+3, 364) and the 6-frame
      look from the stop - 2, the nods began 2 frames before the look ended: Character.nod's keys are offsets from
      the pose on their first frame and cut the look short (the head held 15 degrees up, not 18). Now the child
      stops one frame sooner (still on the run's last step: 6 running frames on screen, 7 before) and the look runs
      from stop - 2 to "crouch" exactly (5 frames): the whole tip, then the nods.
    MEASURED (re-voice; tools.hello_geo at 357 / 363 / 366 / 395, tools.hello_meadow_probe keys; stills
      out/test/hello_meadow_revoice_me08_nohello_357/363/366[_zones].png at 540x960 / 16 samples, preview
      out/preview/hello/270x480_10spp 357-404): the child running 357-363 (eyes x 56 -> 50 %), then eyes x 50 %,
      y 53-55 %, head y 48-58 %, face 33-44 px, 10-17 degrees off the lens; its head 18 degrees up on 366 and in the
      hold (380-404), the nods 366-380; his head x -70..19 %, y -3..41 % (the edge of the frame), 138-142 degrees
      off his nose: never his face. palette_check me08_nohello@380 passes everything (stone G/R 0.94, skin
      rgb(73,47,39) s 0.46: darker in the wood's shade, its face and eyes still read; steve shirt hue 182, pants min
      channel 15; hero child x 41-59 %, y 48-57 %, 100 % inside).
    """
    f0, f1 = s.frame_start, s.frame_end
    him = C.watcher(s, "me", place=C.A["forest_gap"], yaw=0.0)
    kid = C.actor("child", "me2")
    stop = C.P("road_stop")
    # the child's last running steps (a twin, pre-rolled: the "me" child is in me07): it stops on "didn't"
    a = (stop[0] + 0.1, stop[1] - 3.3, stop[2])
    run = int(round(3.3 / 4.4 * 24))                      # frames of the run (Character's run speed 4.4)
    fr = C.at(s, "didn't") + ME08_STOP_AFTER - run        # pre-rolled from before the shot: running on frame 1
    kid.place(fr, a, HC.yaw_to(a, stop))
    end = kid.walk(fr, [a, stop], run=True)
    # the head goes back to his face as it stops, and is there ON "crouch" (the nods are offsets from the pose on
    # their first frame: a look still easing then is cut short) ...
    nod = C.at(s, "crouch")
    kid.look_at(end - 2, him, ease=max(4, nod - (end - 2)))
    C.hello_nod(kid, nod)                                 # ... and nods twice on "crouch": nothing comes back
    him.look_at(f0, kid, ease=0)                          # his head on the child (only his head: dead still)
    st.use(s, kid)
    C.cam(s, None, focus=kid.head, handheld=0.006, **ME08_CAM)
    st.hero(s, "child", kid)
    C.lights(s, "gold", near=C.A["forest_gap"], radius=12.0)


def me12_floating(st, s, C, nar):
    """BEAT 12  "He used to take the trunk and leave the tree floating."   frames 538-591 (54 f, 2.25 s), sky
    meadow. Words: He 540, used 541, to 545, take 547, the 552, trunk 553, and 563, leave 566, the 571, tree 572,
    floating 577 (sounding to 586; 0.35 s after it). (The delivered cut: 719-792, 74 f; "trunk" 741, "floating" 774.)

    STORY: Meadow, low wide shot against a clean horizon. A lone oak with its lower trunk gone: the leafy canopy and
    its last two logs hang in mid-air three blocks above the grass. The baby villager stands in the gap underneath,
    looking straight up at it. About 3.5 seconds.
    Cast: baby villager (narrator). Effects: floating oak (canopy plus top logs, air below), clean sky visible
    through the gap.

    MUST BE SEEN, ON WHICH WORD
      frame 538       already alive: a slow drift or push, the child's head moving
      "trunk" 553     the gap under the canopy: clean sky through it, the hanging log
      "floating" 577  the child under it looking straight up (its face toward the lens, head tipped back)
    SHARED: none. C.A["floating_oak_under"], C.A["floating_oak_target"]; camera "set:floating" (hello_set's: 26 mm
      from 10 blocks east-north-east, 0.5 above the grass; proof still sets_floating in sets_sheet_b.png).
    NOTES (sets): hello_set's oak has air=3, logs=4: one log hangs under the canopy over two blocks of air, the
      canopy three blocks up ("two logs over three blocks of air" cannot both be seen on a vanilla oak).
    RISKS (story): the canopy must read as hanging in the air, not as a tree behind a rise: three clear blocks of
      sky under it, the camera low, the child in the gap for scale.
    NEIGHBOURS: before, sq11_stare (the square); after, me13_bare. Hard cuts.
    NOW: ME12_CAM: low (z 0.3) in the meadow east-north-east of the oak (the side of hello_set's own 'floating'
      proof camera), looking west-south-west, 24 mm f/2.8, a slow LINEAR push of 1.9 blocks from the whole floating
      canopy (sky and clouds above and under it, the hanging log over the gap, the ground behind falling away) to
      the child under the canopy's east edge (ME12_CHILD), the hanging log above and behind its head; focus on the
      child. The child faces the lens and looks up at the leaves over it (pitch at the head's 35-degree stop: its
      face tipped back), turning to its right from frame 539 to "trunk" (553), and on "floating" (571-583) about 12
      degrees back toward
      the lens and higher, still some 30 degrees off it in yaw: tipped up and away, looking up at the leaves (at
      8-15 degrees off, from this low lens, it stared into the camera with a black slot under its nose). The sun is
      behind the lens: its face is lit. Hero: the child.
      THE RE-VOICE (Dec 2): the keys were word-relative: the turn on "trunk" now takes 14 frames (21 before), the
      one on "floating" still 12. The push keeps its path (1.9 blocks, linear) in 54 frames instead of 74: 0.035
      block a frame, 37 % faster (0.84 block/s). Kept so, decided: with the same path every word lands on the
      framing it had ("trunk" at 28 % of the push, 30 % before; "floating" at 74 %, 75 % before); a push cut to the
      old speed (1.4 blocks) would end on the old "floating" framing and give the new "floating" a wider one. In the
      preview it is still a slow, steady push-in (mean frame-to-frame change 4.7-5.2 grey levels against 3.8-4.3
      in the delivered cut's preview).
    MEASURED (re-voice; tools.hello_geo at 538 / 553 / 577 / 580 / 591, tools.hello_meadow_probe keys; stills
      out/test/hello_meadow_revoice_me12_floating_538/553/580[_zones].png at 540x960 / 16 samples, preview
      out/preview/hello/270x480_10spp 538-591): on frame 538 the whole canopy (y 9-50 %), the hanging log and sky
      with clouds under it; the child's eyes x 50 %, y 59 %, face 29 px at 538; x 50.5 %, y 58.5 %, 32 px, its head
      turned 41 degrees from its body on "trunk" (553: 55 off the lens with the tip); x 52 %, y 56 %, 38-39 px,
      turned 29 degrees on "floating" (580 on: 49 off the lens with the tip; both eyes and the nose show), always
      tipped back 35 degrees; 43 px at 591. The aim lowers during the push (target z 2.0 -> 1.4): the tipped-back
      chin is at 62.8 % on frame 538, 62.3 % on "trunk" (the top edge of the caption band, as approved), 61.0 % on
      "floating" and 60.2 % at the cut. A leaf block of another tree at the right edge (under the Reels icon column).
      palette_check me12_floating@580 passes everything (hero child x 44-63 %, y 50-61 %, 99 % inside).
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.actor("child", "me")
    c = ME12_CAM
    # the child under the canopy's east edge, body toward the lens; it looks up at the leaves over it (the head's
    # pitch stops at 35 degrees: its face tipped back toward the lens), and a little higher on "floating"
    C.put(kid, f0, ME12_CHILD, toward=(c["pos1"][0], c["pos1"][1]))
    kx, ky = ME12_CHILD
    kid.look_at(f0, (kx + 0.6, ky + 0.25, 2.6), ease=0)
    kid.look_at(f0 + 1, (kx + 0.5, ky - 0.2, 3.2), ease=C.at(s, "trunk") - f0 - 1)
    # on "floating" the head comes back about 12 degrees toward the lens but stays some 30 degrees off it in yaw (its
    # right): 8-15 degrees off, from the low lens, the tipped-back face stared into the camera with a black slot under
    # its nose; 30 off it reads as looking up at the leaves (review: check_hello_meadow_me12_look_y30_778.png)
    kid.look_at(C.at(s, "floating") - 6, (kx + 0.3, ky - 0.05, 4.0), ease=12)
    st.use(s, kid)
    C.cam(s, "set:floating", pos=c["pos"], target=c["target"], pos1=c["pos1"], target1=c["target1"],
          lens=c["lens"], fstop=c["fstop"], focus=kid.head, handheld=0.006, ease="linear")
    st.hero(s, "child", kid)
    C.lights(s, "gold", near=C.A["floating_oak_under"], radius=12.0)


def me13_bare(st, s, C, nar):
    """BEAT 13  "Now he only takes the leaves."   frames 592-630 (39 f, 1.62 s), sky meadow.
    Words: Now 594, he 599, only 601, takes 605, the 611, leaves 614 (sounding to 623; 0.4 s after it).
    (The delivered cut: 793-843, 51 f; "takes" 812, "leaves" 823.)

    STORY: Three lone oaks stripped to bare logs against the sky, not one leaf block left. He stands among them with
    his back to the camera, facing the village roofs in the distance. The baby villager is small at the edge of the
    frame, nose in profile, looking at him. About 2.2 seconds.
    Cast: the watcher (from behind), baby villager (narrator). Effects: three leafless oaks, logs only.

    MUST BE SEEN, ON WHICH WORD
      "Now" 594       the bare trunks against the sky, him among them, his back to us
      "leaves" 614    the child at the frame's edge, nose in profile, looking at him (cheated toward the lens)
    SHARED: none. C.A["bare_oaks_among"] (his place, facing the village), camera "set:bare" (30 mm; proof still
      sets_bare in sets_sheet_b.png). Cast: C.actor("watcher", "me"), C.actor("child", "me").
    NEIGHBOURS: before, me12_floating; after, me14_pyramid. Hard cuts.
    NOW: ME13_CAM: hello_set's 'bare' camera lowered a little (z 1.9), 30 mm f/3.2, pushing in 0.5 block (ease_out:
      at speed on frame 1) with a slight drift left;
      focus on him. He stands at bare_oaks_among, his back to the lens, facing the village's north-east roofs
      (ME13_FACING), dead still. The child (ME13_CHILD) small at the left edge, east of him, between the left trunk
      and him, its body facing about the lens (ME13_CHILD_TOWARD: both its looks inside the head's 70 degrees; facing
      west-south-west both were past the stop and the head never moved): it looks up the nearest trunk (on its right,
      the frame's left), then from "takes" - 3 (602-616) turns its head 88 degrees to him, cheated 21 degrees toward
      the lens (nose and both eyes: three-quarter), there 2 frames after "leaves" (614). Heroes: him, the child.
      THE RE-VOICE (Dec 2): nothing changed. Every key is word-relative and ME13_TURN (14 frames) is unchanged: the
      turn takes 14 of the shot's 39 frames (it was 14 of 51), the child looks up the trunk for 10 frames before it
      (17 before); the push (ease_out: at speed on frame 1) covers the same 0.58 block in 39 frames (51): the shot
      is alive from frame 1 and still slow.
    MEASURED (re-voice; tools.hello_geo at 594 / 602 / 609 / 614 / 616 / 630, tools.hello_meadow_probe keys;
      stills out/test/hello_meadow_revoice_me13_bare_594/616[_zones].png at 540x960 / 16 samples, preview
      out/preview/hello/270x480_10spp 592-630): his eyes x 47-48.4 %, y 47.4 %, 176-178 degrees off his nose (his
      back); the child's eyes x 32-32.4 %, y 56.5-56.8 %, face 22-24 px, its head 50 degrees off the lens on the
      trunk (592-602), 36 as it turns past the lens (607-610), 57 from 616 to the cut (hello_meadow_probe's 'off',
      as before; hello_geo's nose-to-lens angle: 40 / 5 / 50); nothing
      between the lens and either; its body hides the dandelion on the bank. palette_check me13_bare@614 passes
      everything (heroes: watcher x 45-52 %, y 45-49 %, child x 24-37 %, y 54-59 %, both 100 % inside the safe
      area).
    """
    f0, f1 = s.frame_start, s.frame_end
    c = ME13_CAM
    among = C.A["bare_oaks_among"]
    # him among the bare trunks, his back to the lens, facing the village roofs; dead still
    him = C.watcher(s, "me", place=(among[0], among[1]), yaw=HC.yaw_to(among, ME13_FACING))
    # the child small at the frame's left edge, beside him on the rise (east of him, a little nearer the village):
    # it looks up the nearest trunk first, then turns its head to him on "takes" (nose in profile toward him, cheated
    # a little toward the lens)
    kid = C.actor("child", "me")
    C.put(kid, f0, ME13_CHILD, toward=ME13_CHILD_TOWARD)
    kid.look_at(f0, (20.3, 46.8, 4.5), ease=0)              # up the trunk's west side (its face toward the lens)
    kid.look_at(C.at(s, "takes") - 3, C.to_lens(kid, C.at(s, "the"), him.eye_point(f0), c["pos1"], degrees=21.0),
                ease=ME13_TURN)
    st.use(s, kid)
    C.cam(s, "set:bare", pos=c["pos"], target=c["target"], pos1=c["pos1"], target1=c["target1"], lens=c["lens"],
          fstop=c["fstop"], focus=him.head, handheld=0.006)
    st.hero(s, "watcher", him)
    st.hero(s, "child", kid)
    C.lights(s, "gold", near=among, radius=12.0)


def me14_pyramid(st, s, C, nar):
    """BEAT 14  "Nobody built the sand pyramid in the meadow."   frames 631-683 (53 f, 2.21 s), sky meadow.
    Words: Nobody 633, built 641, the 645, sand 646, pyramid 654, in 663, the 666, meadow 667 (sounding to 674).
    The pause after it is 0.5 s. (The delivered cut: 844-914, 71 f; "pyramid" 877, "in" 890.)

    STORY: A neat three-layer pyramid of sand blocks sits on the grass, taller than the child, with the bare trunks
    behind it. The baby villager walks half way around it and stops, nose in profile. Slow sideways track. About
    2.7 seconds.
    Cast: baby villager (narrator). Effects: sand pyramid, five by five base, three layers, slow sideways track.

    MUST BE SEEN, ON WHICH WORD
      frame 631       the child already walking: the "me" child is in me13, the shot before, so the walker is the
                      twin C.actor("child", "me3"), pre-rolled a few frames (it is in no shot before)
      "pyramid" 654   the whole pyramid, the bare trunks behind it
      "meadow" 667 .. 683   the child stopped, nose in profile
    SHARED: none. C.A["pyramid_beside"], path C.v.paths["pyramid_round"], camera "set:pyramid" (35 mm; proof still
      sets_pyramid in sets_sheet_b.png).
    NEIGHBOURS: before, me13_bare; after, dg15_a (late gold at the child's door). Hard cuts.
    NOW: ME14_CAM: low (z 0.75) in the meadow west of the pyramid, 26 mm f/2.8, a slow LINEAR sideways track 1.1
      blocks north (the track lags the child a little, so it walks slightly away from the lens); focus on the
      child. The whole pyramid with the bare trunks above and behind it. The child (child_me3, pre-rolled from 555:
      it walks round the south-west corner before the cut) walks north along the west face, right to left across
      the frame at a slow 1.35 blocks/s, its head on the wood ahead and to its left, cheated to at most ME14_OFF (65)
      from the lens for the whole walk (nose and eye in profile; with the head straight along the walk it was a
      blank pink box); it stops on "in" (663) and lifts its head up the meadow toward the wood he went into (the
      forest gap: nose and eye toward the lens) over 662-676, for "meadow" (667-683). Hero: the child.
      THE RE-VOICE (Dec 2): the stop is on its word ("in"), so the walk ends where it did; with 32 frames of it on
      screen (46 before) the child enters further along the west face: in the middle of the frame on 631 (eyes x
      53 %, was 71 %), in profile, in front of the pyramid's lower layers, and walks left out of the middle, so the
      whole pyramid stands clear beside it on "pyramid". Kept so, decided: the approved slow walk (1.35 blocks/s) is
      the mood of the beat; the old entry at 71 % would need 1.95 blocks/s, a brisk trot. The track (1.1 blocks,
      linear) now runs over 53 frames (71): 0.5 block/s against the child's 1.35, still lagging it a little.
    MEASURED (re-voice; tools.hello_geo at 631 / 654 / 663 / 667 / 672 / 683, tools.hello_meadow_probe keys; stills
      out/test/hello_meadow_revoice_me14_pyramid_631/654/672[_zones].png at 540x960 / 16 samples, preview
      out/preview/hello/270x480_10spp 631-683): the child's eyes x 53 % (631), 29 % (654), 20 % (663), 23 % (672),
      27 % (683), y 53 %, head x 11-61 % over the shot, face 34-35 px; its head 63-70 degrees off the lens for the whole
      walk (69 on "pyramid"), lifted 21 degrees on 662-676 and 67-69 off to 683 (hello_meadow_probe's 'off'); the
      pyramid's base x 5-91 % on "pyramid" (read off the still), the child clear of it at its left end. A grass tuft
      one block from the lens at the left edge (x 0-10 %) at the end, soft. palette_check me14_pyramid@672 passes
      everything (hero child x 17-33 %, y 47-56 %, 100 % inside).
    """
    f0, f1 = s.frame_start, s.frame_end
    c = ME14_CAM
    kid = C.actor("child", "me3")
    # the child (a twin: the "me" child is in me13) round the pyramid's south-west corner and along its west face,
    # right to left across the frame, in profile; it stops past the north-west corner and turns to the pyramid
    pts = [C.stand(p) for p in ME14_WALK]
    stop = C.at(s, ME14_STOP)
    length = sum(math.dist(a[:2], b[:2]) for a, b in zip(pts, pts[1:]))
    fs = stop - int(round(length / ME14_SPEED * 24.0))          # pre-rolled: it stops on the word
    kid.place(fs, pts[0], HC.yaw_to(pts[0], pts[1]))
    end = kid.walk(fs, pts, speed=ME14_SPEED)
    # while it walks its head is on the wood ahead and to its left (the lens's side), cheated to at most ME14_OFF
    # from the lens: nose and eye in profile for the whole walk (with the head straight along the walk it was a blank
    # pink box from 848 on: 83-104 degrees from the lens); on "in" it stops and lifts its head to the wood he went
    # into (the forest gap)
    gap = C.A["forest_gap"]
    cam = c["pos1"]
    look = lambda f: _cheat(kid, f, (gap[0], gap[1], 1.0), cam, max_off=ME14_OFF)
    kid.look_at(fs, look(fs), ease=0)
    _gaze(kid, fs, end - 1, look, step=4)
    kid.look_at(end - 1, _cheat(kid, end + 13, (gap[0], gap[1], 6.0), cam, max_off=ME14_OFF), ease=14)
    st.use(s, kid)
    C.cam(s, "set:pyramid", pos=c["pos"], target=c["target"], pos1=c["pos1"], target1=c["target1"],
          lens=c["lens"], fstop=c["fstop"], focus=kid.head, handheld=0.006, ease="linear")
    st.hero(s, "child", kid)
    C.lights(s, "gold", near=C.A["pyramid_beside"], radius=12.0)
