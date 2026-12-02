"""The Hello, sequence SQUARE: the village square with the well and the bell, golden hour. Beats 1, 9, 10, 11
(shots sq01_guard, sq09_watches, sq10_grownups, sq11_stare), sky "gold". One function per shot; the contract is in
films/hello_common.py (read it first: tags "sq...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE: the well at (-0.5, -0.5), the bell at (-1.5, -2.5, 1.6) with its two player-built lamps at (-3.5, -3.5)
  and (0.5, -3.5); square_center (0.5, -6.0); the south street runs south from (0.4, -9); the exit road (the
  "path" of the story) runs north from (0.5, 6) to the gate at (0.5, 24.5). C.A has every village anchor.
THE SKY: "gold" = a golden sun at azimuth 215 (west-south-west, 35 degrees south of west), elevation 24. Stage each
  camera so the sun is 60-120 degrees off its axis (CONTRACT.md): cameras looking north-west to north are right.
THE WATCHER (beats 9, 10, 11): C.actor("watcher", "sq") is Steve's plain skin, no armor, empty hands, dead still.
  His face must never be readable here: far and out of focus with the face under about ten pixels at 540x960
  (an 85 mm lens at 19 blocks still gives a 58-pixel face: blur it hard or take him further up the road), or seen
  from behind / cropped at the hip (beat 11). If his eye whites read as dots, take him further away.
  AS SHOT: he stands at SQ_WATCH = PLACES["watch_square"] (1.5, 14.0) in all three shots, facing south (this
  file's own spot first; the lead made it the shared place, the stub's (0.5, 9.6) is gone: the comment at
  SQ_WATCH). The cameras are this file's own constants (C.cam(s, None, **SQxx_CAM): the stub CAMS "guard",
  "grownups" and "hip" are gone; CAMS "square_long" is sq09's start, the square's stand-in). Beat 9: face
  25 px, beat 10: 33 px, each under a blur 0.7-0.8 as wide as the face (focus never on him, f/0.95-1.2); beat
  11: from behind, his head above the frame. Rule of thumb used: blur / face width = lens * (D - focus) /
  (140 * fstop * focus) for Shot.lens's f-stop (DOF_FSTOP_SCALE 0.28), D = his distance; keep it near 1 (at
  0.36 two white eye patches showed; 0.63-0.8 rendered a skin blob with no eyes in 3x crops).
THE FARMER (beats 9, 10): one instance, twin "sq9" (_wheat_farmer), wheat on his crossed arms in both shots.
  NOTE for the reviewers' cut check: render.py's preview stamps live in one meta.json per directory; two render.py
  processes writing the same preview directory at once lose each other's stamps (frames re-render, no harm).
LIGHT: C.lights(s, "gold", near=<place>, radius=16) (daylight: the torches at their own level; far ones off);
  beat 11 adds the film-local fill "sq_stare" (palette-checked).
MOTION CHECK: tools/hello_square_motion.py (mp4 of the square's preview frames, contact strips of frames).
RE-VOICED (Dec 2: the client's narrator, am_adam x1.35; films/hello.py THE VOICE IS COMMITTED): the film is 1220
  frames and every frame number in this file is the NEW film's: sq01 1-50, sq09 405-449, sq10 450-500, sq11 501-537
  (they were 1-71, 541-604, 605-672, 673-718; tools/hello_revoice_retime.py maps old -> new). Each shot shows
  what it showed, framed as approved; what the shorter shots broke is re-timed to the words: sq01 Steve's scan ends
  on "player"; sq09 the pre-rolls (the librarian has passed him before "stands", the farmer's walk ends on the
  shot's last frame again, and the two children run in after her and pass at his feet after "stands": in her
  shadow, the first re-timing, they were hidden); sq10 the four nods 11 frames apart (on the old cues they dipped
  together); sq11 the runner's pre-roll (out of the frame before "him"). The pushes of sq01 / sq10 / sq11 are
  shortened (0.6 -> 0.5, 0.36 -> 0.32, 0.38 -> 0.32 block) so they run within 20 % of their approved speed.
  Measure: tools/hello_square_retime_probe.py (no render); the motion mp4: tools/hello_square_motion.py.
"""
from mathutils import Vector

from engine import characters as CH
from films import hello_common as HC

# ---- beat 1 (sq01): Steve on guard south of the bell, the child BEHIND his left leg looking up at him; a low
# long lens from the south-south-east, looking north-north-west (azimuth 115: the sun at 215 is 100 degrees off
# the axis and keys both faces from frame left). The child stands a block further from the lens than he does, so
# its look up at him comes back toward the lens (its face, not the back of its head). The bell lamp post west of
# the bell is at the left edge (at azimuth 135 its lantern sat on his hair; at 145-150 its post stood behind the
# child's head).
SQ01_STEVE = (-1.2, -6.3)                   # = PLACES["guard"]
# his body turned toward the lens (only his head looks down the street): the sword points forward out of his
# right hand, and with the body 37 degrees to frame left (yaw to (-2.4, -12.0), the first version) more than half
# of the blade was outside the frame's left edge (x -17..20 %); now it is at x 7-22 %, pointing up-left
SQ01_STEVE_YAW = HC.yaw_to((-1.2, -6.3), (0.5, -13.0))
SQ01_CHILD = (-0.9, -5.06)                  # 1.0 block behind him (from the lens), 0.8 to his left
SQ01_STREET = (-1.2, -12.3, 1.35)           # where he looks: down the street, 25 degrees off the lens
SQ01_SCAN = (0.05, -12.17, 1.4)             # ... and a little further round toward the lens (15 degrees off it)
# the push: 0.5 block, ease_out (re-voice, Dec 2: the approved 0.6 block over 71 frames would have run over the
# shot's 50 frames 42 % faster on frame 1, 0.024 block a frame; 0.5 block keeps it within 20 % of the approved
# 0.017, and the framing on "player" and "protect" within 0.1 block of the approved one)
SQ01_CAM = dict(pos=(2.18, -13.55, 0.8), target=(-1.07, -5.58, 0.6), lens=60.0, fstop=1.6,
                pos1=(1.97, -13.096, 0.8), target1=(-1.07, -5.58, 0.6))


# ---- the watcher in beats 9, 10, 11: one spot for all three shots, on the exit road between the first two houses
# (house_e west, house_f east), 2.5 blocks out from house_f's front. PLACES["watch_square"] (0.5, 9.6) put him in
# front of the gate's west lamp post in beat 9 (its lantern on his head) and 22 blocks from that lens, where a
# rendered face of 27 px with the focus on a villager 11 blocks out still showed two white eye patches. Here he is
# 26.6 blocks from the beat 9 lens with the gate's two lanterns either side of him (x 33 / 74 %).
SQ_WATCH = HC.PLACES["watch_square"]        # (1.5, 14.0): the shared place since the lead's pass (it was this
#                                           file's own spot, PLACES held the stub's (0.5, 9.6))

# ---- beat 9 (sq09): long lens from the south-east corner of the square, past the well's east side, up the road.
# The aim is 0.4 block east of him (he stands at x 42-51 % of the frame), and the farmer walks a lane 1.7 blocks
# further back than the first version's, so a gap of 4.6-6.4 % of the frame stays between them for the whole shot
# (re-voiced: 4.8-6.2 % at the watcher's height; the first farmer grew into him: his shoulder over his arm on
# "watches", half of him hidden at the cut).
# The focus is a FIXED point at the end of the farmer's walk, 8.0 blocks out (on the farmer himself it went out to
# 10 blocks with this lane, and the watcher's face sharpened into two lighter eye patches): blur / face width =
# lens * (D - focus) / (140 * fstop * focus) with D = 26.6 gives 0.69, as in the passed first version (0.63-0.74).
SQ09_CAM = dict(pos=(5.5, -12.3, 1.3), target=(1.9, 14.0, 1.2), lens=50.0, fstop=1.2,
                pos1=(5.36, -12.25, 1.3), target1=(1.9, 14.0, 1.2))
SQ09_LIBRARIAN = ((6.6, -6.75), (2.4, -7.5))   # crosses the foreground right to left, 5.5 blocks from the lens
SQ09_FARMER = ((4.82, 0.3), (4.97, -4.0))      # carries the wheat down past the well's east side, toward us
SQ09_FOCUS = (4.95, -4.3, 1.5)                 # where the farmer's walk ends (8.0 blocks from the lens)
SQ09_KID_A = ((8.0, -4.85), (1.0, -4.85))      # the two children run right to left in front of the well, 7.8
SQ09_KID_B = ((8.0, -4.2), (1.0, -4.2))        # blocks out (their heads at his feet in the frame), 0.65 apart; the
#                                                lanes end out of the frame's left edge (out from x 2.5), so kid A's
#                                                run is over before its sq11 pre-roll
SQ09_KID_LEADS = (11, 5)                       # pre-roll frames: kid A runs in at the right edge on the cut, and
#                                                both pass at his feet after "stands" (415), never over him
SQ09_LIB_LEAD = 38                             # pre-roll frames: the librarian has wiped past him before "stands"
SQ09_FARMER_SPEED = 1.0                        # blocks a second; his pre-roll is worked out so the walk ends on 449
SQ09_KID_LOOK = (-6.0, -12.0, 0.7)             # where the running children glance: toward the lens's side
# the farmer walks straight at the lens: with his head along the walk both green eyes were on the lens for the last
# half of the shot, the sharpest face in the frame right over "watches us", so he read as the "he" who watches
# (review of the whole-film preview). His head is turned to frame RIGHT, away from the watcher's side, cheated to
# SQ09_FARMER_OFF degrees from the lens and a little down: brow, one eye and the nose in profile for the whole walk
# (turned to frame left, toward the well, his nose pointed across the frame at the watcher); the watcher is the only
# figure that faces the camera
SQ09_FARMER_OFF = 65.0                         # degrees from the lens toward frame RIGHT (negative: frame left)
SQ09_FARMER_DOWN = -8.0                        # degrees above level (negative: down, at the well's rim)


# ---- beat 10 (sq10): low (0.72, the child's eyes) from just north-east of the well, on the line from him through
# the middle of the two adults; 35 mm, f/0.95, focus on the child 3.8 blocks out (his face 14 blocks out: blur
# about 0.8 of its width; at f/1.1 a faint pair of lighter eye patches was left in the blur). The gate's two
# lanterns stand behind the adults' heads (a lantern beside his head is a halo).
# A constant-speed push (the first version's ease_out slowed to 0.0008 block a frame, a freeze-frame under
# "sometimes"): 0.32 block over the shot's 51 frames, 0.0064 a frame (re-voice, Dec 2: the approved 0.36 block ran
# at 0.0053 over 68 frames; over 51 it would be 0.0071, a third faster); the aim and the child 0.2 block further to
# frame left, so the child's head keeps clear of him (it covered his left arm and shoulder, then touched him).
SQ10_CAM = dict(pos=(5.0, 0.4, 0.72), target=(2.04, 10.06, 0.32), lens=35.0, fstop=0.95,
                pos1=(4.92, 0.71, 0.72), target1=(2.04, 10.06, 0.32), ease="linear")
SQ10_NOD_STEP = 11                                          # frames between the four nods (each nod is 14)
SQ10_FARMER, SQ10_TOOLSMITH = (3.0, 5.57), (4.26, 5.89)     # 5.5 blocks out, 0.65 either side of the line to him
SQ10_CHILD = (3.45, 3.99)                                   # 3.8 blocks out, 0.6 left of the line


# ---- beat 11 (sq11): behind him and just east of his LEFT hip, 66 mm, looking south down the road at the child
# 1.41 blocks in front of him (close enough for its head to tip all the way back, 35 degrees, to his eyes). His hip
# and hanging hand are at the right edge, soft; his head is far above the frame. The camera is on the same side of
# the child-to-him line as beat 10's (east of it), so the child looks screen-right at him in both shots (from the
# west side, the first version, it looked right in beat 10 and left in beat 11: a crossed line on the cut).
SQ11_CHILD = (2.15, 12.75)                  # at the east edge of the road (the road is x -1..2 here)
# the push: 0.32 block, ease_out (re-voice, Dec 2: the approved 0.38 block over 46 frames would run 25 % faster on
# frame 1 over the shot's 37; 0.32 keeps the approved 0.017 block a frame)
SQ11_CAM = dict(pos=(3.2, 18.0, 0.95), target=(2.15, 12.75, 0.5), lens=66.0, fstop=2.0,
                pos1=(3.134, 17.687, 0.95), target1=(2.15, 12.75, 0.52))
SQ11_FILL = dict(pos=(2.9, 13.4, 1.5), watts=120.0, color=(1.0, 0.93, 0.82))
# ONE child runs past behind it: up the road's east side, then off east toward house_f, out of the frame's left
# edge by frame 509, so the stare holds alone from "him" (511) through "back" (514) and the pause. (Two runners, the
# first version, ran straight at the lens: one stuck out from behind the child's head, the other ended half out.)
SQ11_KID_A = ((2.0, 5.0), (2.6, 8.6), (5.2, 10.6))
SQ11_KID_LEAD = 34                          # pre-roll frames: near the turn on the cut (32 on the old voice; 21
#                                           ran at the lens for 15 frames). At most 57: its sq09 run ends on 443
SQ11_KID_LOOK = (9.0, 5.0, 0.7)             # its head turned away east-south-east: a profile, never a 2nd stare


def _wheat_farmer(C):
    """The farmer of beats 9 and 10 (one instance, twin "sq9"), with wheat on his crossed arms: the game draws a
    villager's held item there (C.held_item: Character.hold of props.make_item; C.item makes a dropped item on the
    ground, not a held one). st.use shows and hides the wheat with him (405-500)."""
    return C.held_item(C.actor("farmer", "sq9"), "wheat")


def _look_dir(c, frame, cam_pos, right, up, dist=3.0):
    """A look point for villager `c` that turns its head `right` degrees from the lens toward FRAME RIGHT (negative:
    frame left) and `up` degrees above level. The adults of beat 10 and the watcher stand behind the child, and a
    true eyeline would show the lens the back of its head; a cheated one is a head turn that reads, with its face
    (or, at 60 degrees, its nose in profile) toward the side of the frame the one it looks at stands on."""
    import math
    eye = c.eye_point(frame)
    a = math.atan2(cam_pos[1] - eye.y, cam_pos[0] - eye.x) + math.radians(right)
    return (eye.x + dist * math.cos(a), eye.y + dist * math.sin(a), eye.z + dist * math.tan(math.radians(up)))


def _aside(c, f0, f1, cam_pos, right, up, step=3):
    """Keep c's head turned `right` degrees from the lens toward frame right (negative: frame left) and `up` above
    level from f0 to f1 while it walks (_look_dir re-aimed every `step` frames, smooth; already turned on f0)."""
    yk, pk = [], []
    f = int(f0)
    while True:
        yaw, pitch = c._aim(_look_dir(c, f, cam_pos, right, up), f)
        yk.append((f, yaw))
        pk.append((f, -pitch))
        if f >= f1:
            break
        f = min(int(f1), f + step)
    CH._segment(c.head, "rotation_euler", 2, yk, "BEZIER")
    CH._segment(c.head, "rotation_euler", 0, pk, "BEZIER")
    return f1


def sq01_guard(st, s, C, nar):
    """BEAT 1  "In this town, the player used to protect us."   frames 1-50 (50 f, 2.08 s), sky gold.
    Words: In 8, this 9, town 13, the 21, player 22, used 29, to 32, protect 33, us 41 (its sound to 45; 0.35 s to
    the cut). (The old voice: frames 1-71, "player" 32, "protect" 49.)

    STORY: Golden hour. Steve in iron chestplate, leggings and boots, no helmet, iron sword in hand, stands guard by
    the well looking out along the path. The baby villager stands at his leg, about half his height, big head
    tipped back to look up at him. Low camera at child height from the front three-quarter, long lens, both faces
    in the upper half of the frame, two adult villagers soft in the background. Slow push in. About 3 seconds.
    Cast: baby villager (narrator), Steve, farmer (background), librarian (background). Effects: iron chestplate,
    leggings and boots on Steve, iron sword held, shallow depth of field, slow push in.

    MUST BE SEEN, ON WHICH WORD
      frame 1         already moving: the push in has begun, Steve's idle and the adults' idle are running
      "player" 22     Steve's face clearly readable (it is the hook: the player, the protector), the sword in hand
      "protect" 33    the child looking up at him (head tipped back, cheated toward the lens: C.to_lens)
      the whole shot  both faces in the upper half of the frame (y 14-60 %), the adults soft behind them
    SHARED: none with other sequences. PLACES "guard" (the torches' near point); the camera is SQ01_CAM.
      Cast: C.actor("steve_iron", "sq"), C.actor("child", "sq"), C.actor("farmer", "sq"), C.actor("librarian", "sq").
    NEIGHBOURS: the film's first shot; after it dn02_fight (night, the zombie at the child's door). Hard cut.
    NOTES: a villager's head turned more than about 26 degrees from the lens is a blank box; the child is half his
      height, so a camera at child height looks up at Steve: keep his face out of the top 14 %.
    NOW: SQ01_CAM, 60 mm f/1.6 from 8 blocks, 0.8 above the ground (the child's eye height), looking north-north-
      west: Steve in iron with the sword, full length, the bell glowing on the well behind him, the child BEHIND
      his left leg (a block further from the lens, so that its look up at him comes back toward the lens). His body
      faces the lens's side (SQ01_STEVE_YAW; only his head looks down the street), so the sword, pointing forward
      out of his right hand, is in the frame, pointing up-left against the lamp post (with the body turned 37
      degrees to frame left and a 70 mm lens, the first version, more than half the blade was off the left edge).
      A 0.5-block ease_out push, at speed on frame 1 (0.020 block a frame; re-voice: the approved 0.6 block over
      the old 71 frames ran 0.017, and over 50 frames it would have run 0.024). Both head turns started before the
      film (keys from frame -11): on frame 1 the child's head is already tipping back from the street to him (pitch
      12 -> 35 degrees by frame 15, held), and Steve is scanning down the street, his face coming round to 13
      degrees off the lens ON "player" (22; the scan's ease is worked out from the word: on the old fixed 44 frames
      it ended 10 frames after the word) and held to the cut. Focus on Steve, pulled to the child from frame 28
      ("protect" - 5, over 0.4 s) for "protect" (33). Idles on both (Steve's arm bob, the child's breathing; their
      heads are keyed over them).
      THE ADULTS ARE NOT IN THE FRAME (accepted omission): from a lens 0.8 above the ground, a standing adult's head
      15-30 blocks away lands at y 33-41 % of the frame (projected), i.e. behind his chest and arms (x 8-57 %), the
      child (x 51-77 %), the lamp post (x 0-12 %) or the well (x 77-100 %); the open house front left of his head
      (y 12-30 %) would need a head 3 blocks above the ground. Nearer, an adult's head sits at his shoulder line
      (tried, old voice: renders out/test/sqB/sqC/sqD_sq01_guard_49.png); an eye-level camera (1.55) showed them, but as two
      heads tucked beside his and lost the low, heroic angle. The village is in the shot as the well, the bell,
      the lamp and the houses, soft; the adults are seen in beats 9 and 10.
    MEASURED (re-voice, Dec 2; tools.hello_geo frames 1 / 22 / 33 / 50, tools.hello_square_retime_probe every 3rd
      frame; renders out/test/hello_sqrv_sq01_guard_22_zones.png and _33_zones.png at 540x960/16): Steve's eyes
      x 34.7-35.4 %, y 29.2-30.5 %, head x 22.4-46.5 % y 22.5-35.1 %, face 101 -> 107 px, 21.5 degrees off the
      lens on frame 1 -> 13.0 on "player" (22), held; the sword in his hand, about x 8-19 % y 39-52 % (read off the 22 still);
      the child's eyes x 61.6-62.4 %, y 50 %, head x 50.3-76.3 % y 41.8-55.3 %, face 44-47 px (a baby's face at
      its own width: 89-94 px in the measures before the lead's pass), 23 degrees off the lens, head pitch 35
      degrees from frame 15; nothing between the lens and either face. The push: 0.494 block, 0.020 block on frame
      1 -> 2. hello_palette sq01@28: every check passes (stone G/R 0.94, planks s 0.51, robe hue 15, villager
      skin s 0.42; Steve x 23-44 %, child x 52-76 %: both 100 % inside the safe area).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve_iron", "sq")
    kid = C.actor("child", "sq")
    cam = SQ01_CAM
    C.put(steve, f0, SQ01_STEVE, yaw=SQ01_STEVE_YAW)
    C.put(kid, f0, SQ01_CHILD, toward=SQ01_STEVE)
    steve.idle(f0, f1 + 1, seed=11)
    kid.idle(f0, f1 + 1, seed=4)
    # the heads are keyed over the idles (a look_at segment drops the idle's head keys it covers), and both turns
    # began before the film did, so they are at speed on frame 1:
    # the child looked where he looks (down the street), and is tipping its head right back to him (frames -5..14)
    up = C.to_lens(kid, f0 + 14, tuple(steve.eye_point(f0 + 14)), cam["pos"], degrees=10.0)
    kid.look_at(f0 - 6, SQ01_STREET, ease=0)
    kid.look_at(f0 - 6, up, ease=20)
    kid.look_at(f0 + 14, up, ease=f1 + 1 - (f0 + 14))
    # Steve scans the street, slowly, his face coming round toward the lens while the narrator names him: the
    # scan ends ON "player" (22: 13 degrees off the lens), and holds from there to the cut
    player = C.at(s, "player")
    steve.look_at(f0 - 12, SQ01_STREET, ease=0)
    steve.look_at(f0 - 12, SQ01_SCAN, ease=player - (f0 - 12))
    steve.look_at(player, SQ01_SCAN, ease=f1 + 1 - player)
    st.use(s, steve, kid)
    C.cam(s, None, focus=steve.head, handheld=0.006, **cam)
    # "protect" (33): the focus pulls from his face to the child looking up at him
    s.focus(kid.head, at_s=s.film.seconds(C.at(s, "protect") - 5), rack_s=0.4)
    st.hero(s, "steve", steve)
    st.hero(s, "child", kid)
    C.lights(s, "gold", near="guard", radius=16.0)


def sq09_watches(st, s, C, nar):
    """BEAT 9  "Now he just stands around and watches us."   frames 405-449 (45 f, 1.88 s), sky gold.
    Words: Now 407, he 411, just 412, stands 415, around 421, and 428, watches 430, us 438 (its sound to 443; 0.4 s
    to the cut). (The old voice: frames 541-604, "stands" 558, "watches" 579.)

    STORY: Village square, long lens, locked off. A farmer carries wheat past the well and a librarian crosses in
    the foreground, both sharp, and two baby villagers run past playing, staggered so they do not merge. Far
    behind them at the mouth of the path he stands facing this way, small and soft, the only thing in the picture
    that does not move. Nobody looks at him. About 3 seconds.
    Cast: the watcher (far background, face unreadable), farmer, librarian, two baby villagers. Effects: wheat
    held by the farmer, focus held on the villagers, never on him.

    MUST BE SEEN, ON WHICH WORD
      frame 405       the village already busy (everybody walking or running on the first frame: pre-roll them,
                      none of them is in the shot before)
      "stands" 415    him, small and still at the mouth of the road, in a gap between the moving villagers
      "watches" 430   still there, nobody looking at him
    SHARED: PLACES "watch_square" (also beats 10 and 11: the same spot all three shots). The camera is SQ09_CAM
      (CAMS "square_long" = its start, the stand-in). Cast: C.actor("watcher", "sq"), C.actor("farmer", "sq9"),
      C.actor("librarian", "sq"), C.actor("kid", "sq_a"), C.actor("kid", "sq_b"). Wheat: C.held_item(farmer,
      "wheat") (Character.hold of props.make_item); a held flat item lies along the hand (edge-on from the side).
    NEIGHBOURS: before, me08_nohello (the meadow: the child's hello unanswered); after, sq10_grownups (the same
      square, the same watcher, from the well). Hard cuts.
    RISKS (story): "His face before the reveal": two white eye pixels can show as bright dots even at distance and
      spoil the ending: beyond focus with a face under about ten pixels, else use him further away. Two children
      0.2 block apart are one two-headed shape: stagger them by 0.7 block. The well (x -2..1, y -2..1) and the
      bell stand between the south of the square and the road: check the line of sight (CAMS "square_long" looks
      past the well's east side).
    NOW: SQ09_CAM, 50 mm f/1.2 from the square's south-east corner past the well's east side up the road, nearly
      locked (a 0.15-block linear drift and a 0.004 handheld), aimed 0.4 block east of him. He stands at SQ_WATCH
      (1.5, 14.0), facing south, 26.6 blocks out, the gate's two lanterns either side of him. Everybody is
      pre-rolled and moving on 405: the librarian (SQ09_LIB_LEAD 38 frames, from 367) crosses the foreground right
      to left (5.3 blocks out, sharp), covering him on the cut, and wipes past him by 412, three frames before
      "stands" (her walk ends on 449, out of the frame); the farmer (twin "sq9", wheat on his crossed arms:
      _wheat_farmer) walks toward us down the well's east side, pre-rolled so that his walk ends on 449, the
      shot's last frame (the lead is worked out from the lane: 103 frames of walk less the shot's 44 = 59, from
      346; on the old voice's 40 he stopped 0.8 block short and sq10's place cut his walk), on a lane that keeps a
      gap of 4.8-6.2 % of the frame between him and the watcher at the watcher's height, his head turned to frame
      RIGHT, 65 degrees off the lens and 8 down (SQ09_FARMER_OFF / _DOWN, _aside, keyed from his pre-roll to 449:
      brow, one eye and the nose in profile, looking away from the watcher's side of the frame; since the review
      of the whole-film preview: with his head along the walk both green eyes were on the lens for the last half of
      the shot, the sharpest face in the frame over "watches us", and he read as the "he" who watches); the two
      children run right to left in front of the well, 7.8 blocks out (their heads at his feet in the frame, 0.65
      apart in depth, 6 frames apart), AFTER the librarian (SQ09_KID_LEADS 11 / 5, from 394 / 400): kid A runs in
      at the right edge on the cut, is beside him, in front of the farmer, on "stands", and the two pass at his
      feet 416-429, never over him ("around", "and"), and have passed him to the left by "watches" (kid A out of
      the frame from 432, kid B from 440); glancing toward the lens's side as they run (SQ09_KID_LOOK: their faces
      in profile). Their lanes end at x 1.0, out of the frame's left edge (out from x 2.5), so kid A's run ends on
      443, before its sq11 pre-roll (467). (On the first re-voice, leads 31 / 23, they cleared his box with the
      librarian before "stands" and ran in her shadow: she is 5.3 blocks out, they 7.8, and she hid kid B for 14
      frames; on screen the two were a few pink shapes at the left edge on 405-408.) Focus on the librarian, racked
      from 413 (f0 + 8, over 0.5 s) to SQ09_FOCUS, a fixed point 8.0 blocks out where the farmer's walk ends (he is
      10.2 -> 8.3 blocks out: soft-sharp, sharp at the end; the children, 7.8 out, are sharp from then on). Nobody
      looks at him, and he is the only figure facing the camera. From 440 the foreground is clear: the farmer
      walks, he stands.
      HIS FACE: the first fix (focus on a farmer 11.5 blocks out, f/1.3) still rendered two white eye patches on a
      27 px face (old voice, out/test/sqA_sq09_watches_579.png): blur / face width = lens * (D - focus) / (140 * fstop *
      focus) must be near 1, so the focus stays within 8 blocks and he moved 4.4 blocks further up the road.
    MEASURED (re-voice, Dec 2; tools.hello_geo 405 / 415 / 430 / 449 and tools.hello_square_retime_probe every
      frame 405-449: whole-body boxes of everybody against his, children at his feet or OVER him, how much of
      each child the librarian covers; renders out/test/hello_sqrv_sq09_watches_405, _449 and (the children's
      fix pass) hello_sqfx_sq09_watches_409, _415, _421, _427, _430 (_zones) at 540x960/16, captioned
      hello_17.5833_cap ("around") and hello_17.8333_cap ("and")): his eyes x 46 %, y 48 %, body x 41.7-51.0 % y
      46.8-56.6 %, face 25 px, 9 degrees off his nose, blur about 0.69 of the face width (as before: the camera,
      the focus and his place are unchanged; in the stills a skin-coloured blob, no eye patches). The librarian
      touches his box 405-411 (over him on the cut); 412-415 nothing does ("stands" 415: he stands alone in the
      gap between the librarian leaving at the left, x < 33 %, and kid A running in front of the farmer at x
      52-77 %); the children's boxes touch only his feet, kid A 416-422 and kid B 422-429 (their tops at y
      54.4-55.5 %, below his knees at 54.2 %; in the stills his whole figure shows above their heads), never over
      him. Kid A is in the frame 406-431 (its edge on 405), kid B 411-439, the librarian to 431; she covers
      neither child except the last 3-48 % of kid A at the frame's left edge 421-431, as both leave (the first
      re-voice's leads 31 / 23 hid kid B behind her for 14 frames). The two are distinct: 6 frames, 0.65 block in
      depth and 30 % of the frame apart, kid A 55-71 and kid B 51-67 degrees off the lens while in the frame. The
      captions "around" and "and" stay legible over their bodies (white with the dark shadow on brown robes). The
      farmer: 10.2 -> 8.3 blocks out, face 66 -> 81 px, eyes x 69.2-70.6 %, y
      45-46 %, 65-66 degrees off the lens for the whole walk; his walk's last key on 449.0 at (4.97, -4.0) (SQ09_FOCUS
      is where it ends), sq10's place on 449.75; the gap to the watcher's body at the watcher's height (vertices
      of the farmer's posed meshes) 6.2 % on 405 -> 4.8 % on 449; his box with the hat brim x 53.6-86.0 % (405) ->
      51.5-91.2 % (449: the brim's corner above the watcher's head, as approved on the old voice's last frame,
      which this one now repeats). The children's heads cross y 54-66 % (into the caption band: running extras,
      nothing essential; brow, eye and nose in profile; looking ahead they were 86-110 degrees off the lens, two
      blank pink cubes). hello_palette sq09@430: every check passes (stone G/R 0.96, planks s 0.49, robe hue 16,
      villager skin s 0.47, plants 1.34; watcher x 45-48 % 100 % inside the safe area, farmer x 58-85 % 99 %
      inside: the back of his turned head past x 82 % late in his walk, as on the old voice's last frames);
      sq09@421 (both children in front): every check passes, farmer x 62-80 % and watcher 100 % inside. Preview
      motion (tools/hello_square_motion.py diff 405 449): 3.13 a frame (2.17 with the children in the
      librarian's shadow, 2.22 on the approved old voice): the children add it.
      THE FARMER'S HEAD (review of the whole-film preview, old voice; stills
      out/test/hello_review_fix_sq09_watches_579_zones.png and _600.png): it was 0-10 degrees off the lens (both eyes
      on the lens); turned to frame LEFT (the well) his nose pointed across the frame at the watcher, 1.4 % from
      his head: rejected; to frame RIGHT, 65 degrees: kept.
    """
    f0, f1 = s.frame_start, s.frame_end
    him = C.watcher(s, "sq", place=SQ_WATCH, yaw=0.0)
    ada, bo = _wheat_farmer(C), C.actor("librarian", "sq")
    k1, k2 = C.actor("kid", "sq_a"), C.actor("kid", "sq_b")
    # everybody is pre-rolled (none of them is in the shot before): already walking or running on frame 405 (kid
    # A runs in at the right edge; kid B, 6 frames behind, from 411). The farmer's walk ends on 449, the shot's
    # last frame (he stands in sq10, put there on its first frame): his lead is the length of his walk in frames
    # (Character.walk's count) less the shot's. The children cross after the librarian (in her shadow they were
    # hidden) and pass at his feet after "stands"
    lead_a, lead_b = SQ09_KID_LEADS
    lane = (Vector(C.stand(SQ09_FARMER[1])) - Vector(C.stand(SQ09_FARMER[0]))).length
    lead_f = max(2, int(round(lane / SQ09_FARMER_SPEED * HC.FPS))) - (f1 - f0)
    for c, (p0, p1), lead, speed, run in ((bo, SQ09_LIBRARIAN, SQ09_LIB_LEAD, 1.25, False),
                                          (ada, SQ09_FARMER, lead_f, SQ09_FARMER_SPEED, False),
                                          (k1, SQ09_KID_A, lead_a, 3.4, True), (k2, SQ09_KID_B, lead_b, 3.4, True)):
        c.place(f0 - lead, C.stand(p0), HC.yaw_to(p0, p1))
        c.walk(f0 - lead, [C.stand(p0), C.stand(p1)], speed=speed, run=run)
    # the children glance toward the lens's side while they run (54-69 degrees off the lens: brow, eye and nose in
    # profile, never at the camera); looking straight ahead they were 86-110 degrees off it, two blank pink cubes
    for c, lead in ((k1, lead_a), (k2, lead_b)):
        c.track(f0 - lead, f1 + 1, SQ09_KID_LOOK, step=3, ease=1)
    # the farmer's head off the lens to frame right (away from the watcher's side) for his whole walk: never a
    # stare into the lens on "watches us" (his keys end on 449: sq10 keys him from 450)
    _aside(ada, f0 - lead_f, f1, SQ09_CAM["pos"], SQ09_FARMER_OFF, SQ09_FARMER_DOWN)
    st.use(s, ada, bo, k1, k2)
    cam = SQ09_CAM
    C.cam(s, None, focus=bo.head, handheld=0.004, ease="linear", **cam)
    # the focus stays on the villagers: the librarian, then (once she has passed) the farmer's lane, on the fixed
    # point where his walk ends (never on him: on the farmer's head it reached 10 blocks, too near the watcher's)
    s.focus(SQ09_FOCUS, at_s=s.film.seconds(f0 + 8), rack_s=0.5)
    st.hero(s, "farmer", ada)
    st.hero(s, "watcher", him)
    C.lights(s, "gold", near=C.A["square_center"], radius=18.0)


def sq10_grownups(st, s, C, nar):
    """BEAT 10  "The grownups say players stand still sometimes."   frames 450-500 (51 f, 2.12 s), sky gold.
    Words: The 452, grownups 453, say 460, players 464, stand 471, still 476, sometimes 482 (its sound to 494; 0.35 s
    to the cut). (The old voice: frames 605-672, "grownups" 608, "players" 625, "still" 641, "sometimes" 649.)

    STORY: By the well, camera at child height looking up. A farmer and a toolsmith face each other, heads nodding,
    arms crossed, noses in profile. The baby villager stands between and in front of them, clear of their arms,
    looks from one to the other, then turns its head past them toward the path, where he is a small still shape in
    the gap between the two adults. About 2.5 seconds.
    Cast: farmer, toolsmith, baby villager (narrator), the watcher (small in the background gap). Effects:
    villager head nods, child head turn held to the last frame.

    MUST BE SEEN, ON WHICH WORD
      "grownups" 453  the two adults nodding at each other, noses in profile
      "players" 464 .. "stand" 471    the child looks from one to the other
      "still" 476 .. the end          the child's head turned past them toward the road and HELD to the last frame
                      (cheated about 21 degrees toward the lens: C.to_lens), him small and still in the gap
    SHARED: PLACES "watch_square" (the same spot as beats 9 and 11); the camera (SQ10_CAM), the adults and the
      child are this file's (the stub's PLACES "grownups" / "grownups_child" and CAMS "grownups" are gone): they
      line up on him, from watch_square through the middle of the two adults. Cast: C.actor("farmer", "sq9"),
      C.actor("toolsmith", "sq"), C.actor("child", "sq"), C.actor("watcher", "sq").
    NEIGHBOURS: before, sq09_watches; after, sq11_stare (the child alone on the road, staring at him). Hard cuts.
    RISKS (story): the line is a thought with no action: keep him visible in the gap between the two adults and hold
      the child's head turn toward him to the last frame. The child stands in front of the adults, not tucked
      between them (a face tucked against a neighbour is a third hidden: CONTRACT.md).
    NOW: SQ10_CAM, 35 mm f/0.95, 0.72 above the ground (the child's eye height) just north-east of the well, on the
      line from him (SQ_WATCH) through the middle of the two adults; a 0.32-block push at constant speed (0.0064
      block a frame to the last frame; the approved 0.36 block ran 0.0053 over the old 68 frames, 0.0071 over these
      51). The farmer (beat 9's, the wheat on his crossed arms: a thin soft stalk in profile, as the game draws a
      held item edge-on) and the toolsmith stand 5.5 blocks out, 0.65 either side of that line, facing each other
      (profiles, noses toward the gap), and nod in turn, farmer / toolsmith / farmer / toolsmith, every
      SQ10_NOD_STEP = 11 frames from 450 (the cut frame: "grownups" - 3), ending 497: each 14-frame nod dips on its
      3rd and 10th frame, so the dips land on 453 "grownups", 460 "say", 464 "players", 471 "stand", 475 ("still"
      476), 482 "sometimes", 486 and 493, one head at a time (on the old voice's cues, "say" / "stand" /
      "sometimes" - 2, the nods overlapped by 3-6 frames on this voice and both heads dipped together on 460-462
      and 480-483); he stands small in the gap between their noses. The child stands 3.8 blocks out in front of
      the farmer, facing the lens, 0.6 left of the line (its head clear of him), and its looks are cheated
      (_look_dir): up and to frame left at the farmer, on "players" (464) across to frame right at the toolsmith
      (over 7 frames), from "still" - 2 (474, over 9) round to frame right past them toward him (62 degrees, nose
      in profile), held from 483 to the last frame (18 frames). Focus on the child; the adults are soft. Idles on
      all three (heads keyed over them).
    MEASURED (re-voice, Dec 2; tools.hello_geo 450 / 476 / 500, tools.hello_square_retime_probe every 2nd frame
      (head pitch of the adults, the child's angle); renders out/test/hello_sqrv_sq10_grownups_453, _464, _471,
      _486 (_zones) at 540x960/16): him eyes x 58 %, y 40 %, body x 51.6-64.5 % y 38-51.6 %, face 33-34 px, 14
      degrees off his nose, blur about 0.8 of the face width (f/0.95; in the stills a skin blob, no eyes); the
      child's head x 15.0-49.8 % (450) -> 9.1-45.8 % (500), y 38-56 %: 1.8 % clear of his body on 450, 5.8 % from
      476; the adults' eyes y 30-31.5 %, farmer x 36-37.5 % (head 17-57 % with hat brim and nose), toolsmith x
      79-80 % (head 67-90 %), 83 degrees off the lens (profiles); the child's eyes x 28.7-31 %, y 49-50 %, 35
      degrees off the lens to 464, 10 at the middle of its turn across (468), 40-42 at the toolsmith, 61 from 483
      to the cut; the nods' dips (head pitch -13..-17 degrees) on 452-454, 460 (farmer), 464, 471-472
      (toolsmith), 474-476, 482 (farmer), 486, 493-494 (toolsmith), never two at once; nothing between the lens and
      any face. hello_palette sq10@482: every check passes (planks s 0.48, robe hue 10, villager skin s 0.42,
      plants 0.76; child x 10-42 %, farmer x 24-53 %: both 100 % inside the safe area). The wheat was not
      re-measured (staging unchanged: x 48.7-50.4 % on the old voice).
    """
    f0, f1 = s.frame_start, s.frame_end
    him = C.watcher(s, "sq", place=SQ_WATCH, yaw=0.0)
    # the farmer is beat 9's (same wheat on his arms: an identical farmer without it read as the same man who had
    # dropped it on the cut); his walk there ends on 449, and he is put here on 450, keys in frame order
    ada, tom = _wheat_farmer(C), C.actor("toolsmith", "sq")
    kid = C.actor("child", "sq")
    cam = SQ10_CAM
    C.put(ada, f0, SQ10_FARMER, toward=SQ10_TOOLSMITH)
    C.put(tom, f0, SQ10_TOOLSMITH, toward=SQ10_FARMER)
    C.put(kid, f0, SQ10_CHILD, toward=cam["pos"])
    pos = cam["pos"]
    at_f = _look_dir(kid, f0, pos, -35.0, 28.0)       # up at the farmer (frame left, above it)
    at_t = _look_dir(kid, f0, pos, 40.0, 26.0)        # up at the toolsmith (frame right, above it)
    at_him = _look_dir(kid, f0, pos, 62.0, 10.0)      # round past them to the road: him, right of it, small, far
    # every head is cut to its first look BEFORE the idle (the idle's head glances start from it), then held over
    # the idle by a segment from f0 (which drops the idle's head keys): the adults hold each other's eyes (profiles)
    ada.look_at(f0, tom, ease=0)
    tom.look_at(f0, ada, ease=0)
    kid.look_at(f0, at_f, ease=0)
    for c, seed in ((ada, 3), (tom, 7), (kid, 9)):
        c.idle(f0, f1 + 1, seed=seed)
    ada.look_at(f0, tom, ease=f1 + 1 - f0)
    tom.look_at(f0, ada, ease=f1 + 1 - f0)
    # four nods in turn, farmer / toolsmith / farmer / toolsmith, SQ10_NOD_STEP apart from the shot's first frame
    # (450 = "grownups" - 3: something moves on the cut itself). A nod dips on its 3rd and 10th frame: the dips land
    # 453 "grownups", 460 "say", 464 "players", 471 "stand", 475 "still", 482 "sometimes", 486, 493, and never two
    # heads dip together (anchored on "say" / "stand" / "sometimes" - 2, the old voice's cues, the 14-frame nods
    # overlapped by 3-6 frames on the faster voice: both heads down together on 460-462 and 480-483)
    first = C.at(s, "grownups") - 3
    for i in range(4):
        (ada if i % 2 == 0 else tom).nod(first + i * SQ10_NOD_STEP)
    # the child: up at the farmer (frame left), "players" (464) to "stand" (471) across to the toolsmith (frame
    # right), and from "still" (476) round past them toward the road, to him, held to the last frame. The adults are
    # behind it: every look is cheated toward the lens (its face stays 30-45 degrees off the lens: a head turn that
    # reads, never the back of its head)
    kid.look_at(f0, at_f, ease=C.at(s, "players") - f0)
    kid.look_at(C.at(s, "players"), at_t, ease=7)
    kid.look_at(C.at(s, "still") - 2, at_him, ease=9)
    kid.look_at(C.at(s, "still") + 7, at_him, ease=f1 + 1 - (C.at(s, "still") + 7))
    st.use(s, ada, tom, kid)
    C.cam(s, None, focus=kid.head, handheld=0.006, **cam)
    st.hero(s, "child", kid)
    st.hero(s, "farmer", ada)
    C.lights(s, "gold", near=(3.6, 5.6, 0.0), radius=16.0)


def sq11_stare(st, s, C, nar):
    """BEAT 11  "I watch him back."   frames 501-537 (37 f, 1.54 s), sky gold.
    Words: I 503, watch 506, him 511, back 514 (its sound to 521). The pause after it is 0.8 s (to frame 537): the
    stare holds. (The old voice: frames 673-718, "watch" 679, "him" 687, "back" 691.)

    STORY: Portrait lens past his hip and still hand at the foreground edge of the frame. The baby villager stands
    alone in the middle of the path, three-quarter to the lens, head tipped all the way up, staring. Two children
    run past behind it. Slow push in on the big head. About 2 seconds.
    Cast: baby villager (narrator), the watcher (hip and hand only), two baby villagers (background). Effects: slow
    push in, defocused foreground hip and hand.

    MUST BE SEEN, ON WHICH WORD
      frame 501       the push in under way, the two children already running behind
      "watch" 506 .. "back" 514    the child's face, head tipped all the way up (HEAD_PITCH_MAX 35 degrees), sharp
      the whole shot  his hip and still hand soft at the foreground edge; nothing of his face (cropped at the hip)
    SHARED: PLACES "watch_square" (he stands where he stood in beats 9 and 10); the child's place SQ11_CHILD and
      the camera SQ11_CAM are this file's. Cast:
      C.actor("child", "sq"), C.actor("watcher", "sq"), C.actor("kid", "sq_a"), C.actor("kid", "sq_b").
    NEIGHBOURS: before, sq10_grownups (the same child, the same watcher: placed on f0, nothing keyed before);
      after, me12_floating (the meadow, the floating oak). Hard cuts.
    CUT PRIORITY (story): if the narration had to be shortened this line went first; it was kept (63.8 s).
    NOW: SQ11_CAM, 66 mm f/2.0, 0.95 above the ground behind him and east of his LEFT hip (the same side of the
      child-to-him line as beat 10's camera, so the child looks screen-right at him in both shots), looking south
      down the road; a 0.32-block ease_out push on the head (0.018 block a frame on frame 1: the approved 0.38 block
      ran 0.017 over the old 46 frames and would run 0.021 over these 37). The child stands at the road's east edge
      1.41 blocks in front of him, facing him, its head tipped all the way back on his face from frame 501 to 537
      (3/4 to the lens). His hip, hanging hand and teal shirt are soft at the right edge; his head is above the
      frame. ONE child (kid "sq_a", pre-rolled SQ11_KID_LEAD = 34 frames, from 467: it is not in sq10, and its sq09
      run ended on 443) is already near the turn of its run on 501, soft, at the frame's left edge behind the
      child, its head turned away east-south-east (SQ11_KID_LOOK: the side of its head, never a second stare), and
      darts off east toward house_f out of the frame's left edge: half out on 504, gone from 509, so the stare holds
      alone from before "him" (511) through "back" (514) and the pause. (On the old voice's lead of 32 it left on
      510, the frame before "him"; the lead's note asked for 43, which would have put it out of the frame on the
      cut, never seen. Pre-rolled 21 frames, the version before, it ran straight at the lens, a second face
      staring at us on "I watch".) The second runner of the story is left out (only
      one fits left of the child's head, and the right side is his arm; two ran straight at the lens and one stuck
      out from behind the child's head): the two children are seen together in beat 9. A warm shadowless fill
      (C.fill "sq_stare", 120 W, out of frame in front of the child) lifts its backlit face to beat 10's level
      (skin rgb 97,66,50 -> 134,93,70).
    MEASURED (re-voice, Dec 2; tools.hello_geo 501 / 514 / 537, tools.hello_square_retime_probe every frame (the
      runner's whole-body box); renders out/test/hello_sqrv_sq11_stare_501, _506, _511, _535 (_zones) at
      540x960/16): the child's eyes x 50 %, y 44.5-45 %, head x 20.3-72.5 % y 29.7-55.0 %, face 82 -> 87 px (a
      baby's face at its own width: 164-177 in the measures before the lead's pass), 39 degrees off the lens; his
      head box above y 19 %, seen from behind (156 degrees off his nose), his shirt and hip soft at the right edge
      in the stills; the runner's body x -6.1..15.9 % y 33-53 % on 501, 75-78 degrees off the lens 501-502 (91 on
      503, 108-122 from 504), right edge 8.0 % on 506, 0.1 % on 509, out of the frame from 509 (the stills: a soft
      figure at the left edge on 501, a sliver on 506, nothing on 511); nothing between the lens and the child's
      face. The push: 0.32 block. hello_palette sq11@520 (with the fill): every check passes (stone G/R 0.96,
      planks s 0.46, robe hue 16, villager skin s 0.48, Steve shirt hue 177; child x 22-69 %, 100 % inside the safe
      area). The camera looks 56 degrees off the sun (the contract asks 60-120): the child is backlit, hence the
      fill.
    """
    f0, f1 = s.frame_start, s.frame_end
    him = C.watcher(s, "sq", place=SQ_WATCH, yaw=0.0)
    kid = C.actor("child", "sq")
    k1 = C.actor("kid", "sq_a")
    cam = SQ11_CAM
    C.put(kid, f0, SQ11_CHILD, toward=SQ_WATCH)
    # the stare: its head right back (HEAD_PITCH_MAX), on his face, from the first frame to the last (cut before
    # the idle, held over it)
    kid.look_at(f0, him, ease=0)
    kid.idle(f0, f1 + 1, seed=12)
    kid.look_at(f0, him, ease=f1 + 1 - f0)
    # one child, pre-rolled (not in sq10, so the pre-roll may start inside sq10's frames): near the turn on frame
    # 501, darting off east (frame left) out of the frame by 509; beat 9's other child is not here. Started 21 frames
    # before the cut it ran straight at the lens for 15 frames, a second face staring at us on "I watch": now it
    # starts SQ11_KID_LEAD frames before, and its head is turned away east-south-east all the way (a profile)
    k1.place(f0 - SQ11_KID_LEAD, C.stand(SQ11_KID_A[0]), HC.yaw_to(SQ11_KID_A[0], SQ11_KID_A[1]))
    k1.walk(f0 - SQ11_KID_LEAD, [C.stand(p) for p in SQ11_KID_A], speed=2.4, run=True)
    k1.track(f0 - SQ11_KID_LEAD, f1 + 1, SQ11_KID_LOOK, step=3, ease=1)
    st.use(s, kid, k1)
    C.cam(s, None, focus=kid.head, handheld=0.005, **cam)
    st.hero(s, "child", kid)
    C.lights(s, "gold", near=C.stand(SQ_WATCH), radius=16.0)
    # the sun is behind the child (it faces him, north-north-west): its face, in the shade of its own head, came out
    # 0.6 of beat 10's (skin rgb 97,66,50 against 155,110,90). A warm shadowless bounce from the sunlit road, out of
    # frame in front of it, for this shot only
    C.fill("sq_stare", SQ11_FILL["pos"], SQ11_FILL["watts"], [s], color=SQ11_FILL["color"])
