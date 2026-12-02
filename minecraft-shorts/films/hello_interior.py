"""The Hello, sequence INTERIOR: the child's house (house_a) at night. Beats 3, 16, 17 (shots in03_bed, in16_empty,
in17_window); sky "night", and beat 3 turns "gold" inside the shot ON the word "ended". Beat 17 is filmed from
OUTSIDE, through the window (the story's own fallback, see in17_window). One function per shot; the contract is in
films/hello_common.py (tags "in...", C.actor, C.cam, C.lights, C.fill, st.use / st.hero).

THE ROOM (hello_common's docstring has it block by block): the bed wing x 15..20, y -14..-8; the beds along the
  east wall, pillows east: Steve's RED bed is the SOUTH one, HC.RED_BED = "house_a_bed_1" (anchor (19.0, -11.5,
  1.56)), the child's white bed the NORTH one, HC.CHILD_BED = "house_a_bed_2" (19.0, -9.5, 1.56); a wall torch
  between the pillows (19, -11, 2); above it, in the east gable, ONE glass pane (20, -11, 4) (the bed wing has no
  ceiling: the roof's ridge is at z 6, so the pane is seen from inside); the two-pane window of the north wall
  (17..18, -8, 2) behind the child's bed. The west wing: the one pane facing the plaza at (10, -11, 2); the film
  moves house_a's chair RIGHT UNDER it (oak stairs facing east at (11, -11): the seat is its west half, z 1.5, the
  back its east half, z 2.0) and the table beside it at (11, -10) (hello_common._edit).
FRAMES: every frame number below is the RE-VOICED film's (Dec 2: the client's narrator, 1220 frames; the delivered
  film had 1544 and these shots at 145-210, 998-1046, 1047-1100). Nothing in the code holds a frame number: the
  shots read their words (C.at), the sky change (C.T) and their own first / last frames, and both pushes are speeds
  or paths, so the re-voice moved every action with its word. Re-timed and re-measured in the re-voice pass.
THE FINAL PASS (Dec 2, the lead after the whole-film preview's reviews; the last change before the final render):
  in03 wakes Steve on "ended". The game's tick that skips the night also wakes every sleeping player (ServerLevel
  -> wakeUpAllPlayers -> LivingEntity.stopSleeping): he stands beside his bed in that same tick, turned to it; a
  player can never lie in a bed by day. From 125 the red bed is EMPTY and he stands at the right edge of the frame
  (WAKE_SPOT, in03_bed's docstring): the night skip as every player knows it, and the empty bed that in16 opens on.
  Only in03's 25 gold frames changed (125-149); in16 / in17 and in03's night frames kept their fingerprints.
THE BED CAMERA of beats 3 and 16 (BED_CAM, ONE constant used by both shots, with the same linear push speed, so
  in16 is exactly the first 40 frames of in03's camera path): inside the room, high at the west end of the bed wing
  and a little toward Steve's side, 21 mm, looking east down both beds to the pillows. The red bed with Steve in
  iron is at the right and nearer, the child's white bed at the left, the wall torch between the pillows, and the
  gable pane above it, through which the camera sees SKY: purple night with stars, then (from "ended") blue sky
  with white clouds. (The plan's camera stood outside the south wall, 32 mm: both heads were 60-80 px blobs
  touching each other in a small lit box in the middle of a dark frame, and its north window showed the lamp-post
  block, never a sky: every line through those panes from a camera that holds both heads ends on a block.)
  MEASURED (tools.hello_geo, 540x960; the child's face is its true width, a quarter block: the docstrings before
  the lead's pass gave it twice that): at 101 the child's head x 19-34 %, y 50-58 %, face 29 px (eyes y 53 %);
  Steve's head x 62-75 %, y 52-61 %, face 64 px (eyes y 55.5 %); a quarter of the frame width between the heads;
  the pane about x 42-64 %, y 10-25 % (sky through its middle and top: ray casts --through; its lowest row shows
  the canopy of a tree east of the house). At 149 (end of in03's push, 0.17 block): child 17-36 %, Steve 63-76 %,
  faces 30 / 66 px.
THE SKIES: "night" (since the lead's pass the moon in the north-east behind the house, azimuth 35, elevation 21;
  it was in the west, azimuth 176: inside the room nothing changed, in03@160 of the delivered film mean luma 80.0
  -> 80.1 (re-voiced: 80.0-80.1 on 101-124), the pane still
  purple night with stars) and, from the word "ended" in beat 3, "gold"
  (sun azimuth 215, elevation 24). The film calls st.sky_change; the shot keys the light on both sides:
  C.lights(s, "night_room", **room) and, from the change, C.lights(s, "gold_room", at=change, **room) (the SAME
  near / radius: Stage.lights at= sets every light again) + C.morning(s, change) (hello_common.MORNING: a warm
  shadowless light inside the north window, behind the child's bed; 600 W since the final QC, was 1300 W).
  MEASURED at the snap with BED_CAM, MORNING at 600 W (the first frames of the film rendered with it; mean luma
  of 540x960 / 16-sample stills, 124 night against 125 gold, boxes of tools/hello_interior_wall.py, the wall box
  the final QC's x 110-440, y 250-440): the east wall 116.6 -> 142.6 (x1.22; p95 193 -> 213; over luma 235 0.34 ->
  0.33 %: the torch flame only, mapped at 137), the pane 91 -> 147 (x1.61), floor 72 -> 104 (x1.43), the child's
  bed 128 -> 164 (x1.28), the red bed's side 63 -> 53 (x0.83: torch-lit, the torches go to 0.35), whole frame
  80.1 -> 107.3 (x1.34). The room gets brighter at the snap and the wall keeps its cobblestone (mean 142.6-143.2 on
  125-149: the sunlit cobblestone of the gold shots is 133-144). At 1300 W (the delivered film, old frames 181 /
  195, other boxes) it was whole frame x1.77, walls x1.56 and the wall cream-white (mean 181, 8.2 % over 235).
  With Steve up from 125 (the final pass; out/test/hello_rv_fix_in03_bed_125 / 137 / 149.png) every box is the
  same to 1 grey level (wall 142.5-143.1, pane 146.5-147.5, floor 103.5-104.0, child's bed 164.6-165.1, frame
  106.7-107.3) but the red bed's side, 41.6-45.6 (his iron legs are off the bed).
  palette_check in03@118 (night), in03@125 / @137 / @149 (gold), in16@751 pass every colour check they make; in03's
  gold frames fail the "steve in safe area" check BY DESIGN (he stands at the right edge, x 91-99 %; numbers in the
  shots' MEASURED).
LIGHT: house_a's torches and its room fill are one group ("house_a"): raise them only together (LIGHTS
  "night_room"); lit cobblestone and villager skin are at the palette limit in there (CONTRACT.md). Film-local
  lights: C.fill("in_<name>", ...) (the name must start with "in"): only "in_pane" (beat 17).
"""
import math

from mathutils import Vector

from engine import characters
from films import hello_common as HC

PANE_FILL = dict(pos=(11.05, -10.85, 2.95), watts=260.0, color=(1.0, 0.88, 0.72))    # in17: on the child's face
# beat 17: the child stands on the HIGH back half of the chair under the pane (oak stairs facing east: x 11.5..12,
# top z 2.0), at the north side of the chair, so the camera from the south-west sees it centred in the pane. On
# the seat ((11.25, -10.5, 1.5), the first PLACES "window_chair") its eyes are at z 2.16, 0.16 above the sill:
# only the eyes showed.
KID_WINDOW = HC.PLACES["window_chair"]     # (11.75, -10.15, 2.0): the shared place since the lead's pass

# THE BED CAMERA of beats 3 and 16 (one constant, both shots): inside the room, high at the west end of the bed
# wing, a little toward Steve's side, looking east down the two beds to their pillows: the red bed and Steve at the
# right and nearer, the child's white bed at the left, the wall torch between the pillows, and the east gable's
# glass pane above it, through which the camera sees SKY (night: stars; from "ended": day). A slow linear dolly in
# (BED_PUSH blocks a frame, the same speed in both shots, so in16 is the first 40 frames of in03's path; a speed,
# not a path: shorter shots push less, 0.17 block over in03's 49 frames, 0.14 over in16's 40, at the approved pace)
BED_CAM = dict(pos=(15.5, -11.95, 3.75), target=(19.6, -10.65, 2.15), lens=21.0, fstop=2.8)
BED_PUSH = 0.0035
BED_SEED = 31
CHILD_TURN = math.radians(35.0)     # the child's head turned toward Steve's pillow (about the body's long axis)
# in03, from "ended": where the night skip stands Steve up, and what he faces. The game's own rule
# (AbstractBedBlock.findStandUpPosition, LivingEntity.stopSleeping): the first free cell beside the bed's HEAD block,
# on the side clockwise of the bed's facing (the red bed faces east, pillow east: SOUTH, cell (19, -13)) unless the
# sleeper's yaw pointed that way (then NORTH, the gap between the beds, cell (19, -11)); he stands on its centre and
# is turned to face the head block. South is the side of a player who got into bed from the room (facing east), and
# the film took the night stand out of that cell (hello_common NIGHT_STAND_OUT), so it is free. The north cell holds
# the wall torch between the pillows: standing there (tried, out/test/hello_rv_fixB_in03_bed_125.png) his head
# covers the torch, his back is to the lens, and he fills the middle of the frame between the two beds.
# South, the frame keeps its composition: the red bed empty in the middle, he at the right edge in profile.
WAKE_SPOT = (19.5, -12.5, 1.0)      # the centre of cell (19, -13), on house_a's floor (z 1.0)
WAKE_FACE = (19.5, -11.5)           # the centre of the red bed's head block: he faces north, across to the child

# beat 17 (the story's fallback, from outside): low behind his right shoulder, below his eyes, looking up: the
# starry sky over the roof, his head beside the lit pane, a slow push in. A PATH (0.54 block, start and end framings
# approved): over the re-voiced 45 frames it runs 0.012 block a frame (0.010 over the delivered film's 54)
WINDOW_CAM = dict(pos=(4.8, -12.6, 1.1), target=(10.0, -10.6, 2.7), lens=30.0, fstop=2.0,
                  pos1=(5.3, -12.42, 1.2), target1=(10.0, -10.6, 2.7))
WINDOW_EASE = "linear"   # the push at one speed to the cut: with ease_out it came to a full stop, and the last 13 frames
#                          (the delivered film's preview) changed by only 0.08-0.22 grey levels a frame: a paused picture
#                          before dn18. Linear, re-voiced: 0.50-0.53 a frame from 782 to 826 (270x480 preview)


def _beds(C):
    """(Steve's red bed, the child's bed): anchor points and the yaw a sleeper needs (Character.lie_down)."""
    A, Y = C.A, C.v.yaws
    return (A[HC.RED_BED], Y[HC.RED_BED]), (A[HC.CHILD_BED], Y[HC.CHILD_BED])


def _bed_cam(C, s, focus):
    """BED_CAM on shot s with its linear push (the same speed in every shot that uses it)."""
    p0, t0 = Vector(BED_CAM["pos"]), Vector(BED_CAM["target"])
    d = (t0 - p0).normalized() * (BED_PUSH * (s.frame_end + 1 - s.frame_start))
    return C.cam(s, "bed", focus=focus, handheld=0.003, seed=BED_SEED, ease="linear", lens=BED_CAM["lens"],
                 fstop=BED_CAM["fstop"], pos=tuple(p0), target=tuple(t0), pos1=tuple(p0 + d), target1=tuple(t0 + d))


def _turn_head(c, f0, f1, angle):
    """A lying character's head turned about the body's long axis to `angle` (radians) from f0 to f1 (f1 <= f0:
    already turned on f0). Character.look_at aims with the STANDING yaw, which means nothing for a sleeper."""
    characters._ease(c.head, "rotation_euler", 2, f0, f1, angle)


def in03_bed(st, s, C, nar):
    """BEAT 3  "When he slept, the night just ended."   frames 101-149 (49 f, 2.04 s): sky night on 101-124, GOLD
    from 125 (the word "ended") to 149 (25 frames). Words: When 103, he 105, slept 107, the 115, night 116,
    just 121, ended 125 (sounding to 133). The pause after it is 0.8 s: the morning is seen (134-149).
    (The delivered film: 145-210, gold 182-210, 29 frames.)

    STORY: Inside the house, locked off from beside the foot of the nearer bed, looking across both beds to the
    side wall, whose two-pane window sits just behind the far bed. Steve lies in the red bed in the foreground, the
    baby villager in the far bed with its head turned toward him and the lens. The window is moonlit blue with
    stars. On the word ended the window and the light in the room snap to golden morning inside the same frame,
    and in that same frame Steve is up, standing beside his bed at the edge of the frame, as the game wakes every
    sleeping player on the tick that skips the night: his bed is empty, as it will be in beat 16. The child has not
    moved. About 2.0 seconds. (Until the final pass: "Neither of them has moved.")
    Cast: Steve, baby villager (narrator). Effects: red hero bed in the foreground and the white bed beyond, Steve
    and the child in the lying pose, Steve standing beside his bed from the word ended, one camera rendered under
    the night sky and the golden sky, hard cut between them on a word boundary, wall torch scaled down so the
    window carries the change.

    WHAT IT NOW DOES (BED_CAM, module docstring): from the west end of the bed wing, high, looking east down both
    beds: Steve in iron (chestplate, leggings, boots, no helmet, empty hands) asleep on the red bed at the right,
    nearer; the child in its white bed at the left; the wall torch between the pillows; above it the gable pane,
    the room's window to the sky. A slow linear dolly in (0.0035 block a frame, 0.17 block over the shot: the
    approved speed, so the shorter shot pushes less) and a tiny handheld: moving on frame 101.
      101 .. 104      both lie still, the child's face up (only its brow and eyes reach the lens)
      "slept" 107     the child turns its head 35 degrees toward him (105 .. 117 = "slept" -2 .. +10, about the
                      body's long axis; it starts on "he" 105 and is round on 117, under "night"): its face comes round to him
                      and to the lens and stays there to the end of the shot (7 frames held before the change)
      101 .. 124      night: purple sky with stars in the pane, the torch-lit cobblestone wall, warm floor
      "ended" 125     the SAME frame in gold (the film's st.sky_change): blue sky and white clouds in the pane, the
                      torches down to 0.35 (C.lights "gold_room", at=125, same near / radius) and C.morning on
                      (600 W): the whole room brighter (whole frame x1.34, pane x1.61, floor x1.43, wall x1.22, the
                      child's bed x1.28). In the SAME frame Steve is up (C.put on the change, a hard cut like the
                      game's one tick): the red bed empty and made in the middle of the frame, he standing on its
                      south side beside the pillow (WAKE_SPOT, the game's stand-up cell), turned to the bed and so
                      to the child, in profile at the right edge (head x 91-99 %), dead still to the cut. The child
                      stays down, its head turned to his empty pillow (the game wakes a baby villager at day time
                      10, half a second later; it lies 12 frames longer here: the narrator watches). The push and
                      the handheld go on through the change; 25 gold frames, 16 of them after the word.
    WHY IRON: the brief has him in iron in beats 1 to 5 and a player sleeps in his armor; with this camera his face
      reads on the pillow (64 px, eyes y 55 %), and the plain teal shirt stays the watcher's sign (beats 7 onward).
      The sword is taken out of his hand for the night (Player.hold(None)).
    SHARED: BED_CAM is the bed camera of in16_empty too (same constant, same push speed, same handheld seed); the
      night light ("night_room", near house_a_center, radius 14) is in16's. HC.RED_BED / HC.CHILD_BED.
      Cast: C.actor("steve_iron", "in"), C.actor("child", "in"). Player.sleep = Character.lie_down.
    NEIGHBOURS: before, dn02_fight (the door at night); after, dg04_hello (the doorstep in golden morning: he is up
      and crouches at the child; in03 now ends with him up beside his bed). Hard cuts. in16_empty opens on this
      camera with the red bed empty: in03's last 25 frames show the same empty bed with him beside it.
    WHY HE STANDS UP (the final pass, a reviewer's finding confirmed in the game's code): the tick that skips the
      night calls ServerLevel.wakeUpAllPlayers; LivingEntity.stopSleeping puts the sleeper on
      AbstractBedBlock.findStandUpPosition and turns him to the bed; Player.tick also gets a sleeper out of bed as
      soon as the bed's rule no longer lets him sleep (BedRule.canSleep: by day). Steve asleep in the gold room for
      a second (the preview, 125-149) is something a player never sees.
    RISK (story): the hard change from night to gold inside one frame can read as a glitch: the camera keeps moving
      through it; the "four-frame dissolve" is not available (one sky per frame). With the bed emptying in the
      same frame it reads as the game's night skip (light and sleeper change on one tick), which is what it is.
      He is outside the Reels safe area once up (x 91-99 %, the icon column): the beat is carried by the empty bed
      and the light in the middle of the frame; his profile at the edge only says he is up, not gone.
    MEASURED (re-voice pass): hello_geo at 101: child's head x 19-34 %, y 50-58 %, face 29 px; Steve's head x 62-75
      %, y 52-61 %, face 64 px; at 149: 17-36 % / 63-76 %, 30 / 66 px. palette_check in03@118 (night): stone G/R
      0.97, planks s 0.48, heroes steve x 63-74 % and child x 22-34 %, 100 % inside the safe area; in03@137 (gold):
      stone G/R 0.94, planks s 0.56, robe hue 16, steve x 63-76 %, child x 20-34 %, 100 % inside; in03@149 the
      same (G/R 0.94, s 0.56, hue 16). (The shirt check of the plan's night still is not made any more: the
      chestplate covers the shirt.) THE MORNING LAMP at 600 W (hello_common.MORNING; never rendered in the film
      before this pass): the east wall box (x 110-440, y 250-440) mean 142.6 / 142.8 / 143.2 at 125 / 137 / 149,
      p95 213, 0.33-0.35 % over luma 235 = the torch flame only (the pixels over 235 mapped at 137); the night before
      it (124) 116.6 / 193 / 0.34 %. The white bed's blanket is the brightest thing in the room (luma up to 240,
      max rgb 250 / 244 / 233: near-white wool in the morning light, no channel clipped). No change to MORNING.
      Stills (540x960 / 16, zones): out/test/hello_in_rv_in03_bed_118_zones.png (night, after the head turn),
      hello_in_rv_in03_bed_124_zones.png (the last night frame), hello_in_rv_in03_bed_125_zones.png (the change,
      "ended"), hello_in_rv_in03_bed_137_zones.png, hello_pal_in03_bed_149_zones.png (the last frame).
      Motion (270x480 / 7 preview): frame-to-frame 0.55-0.56 grey levels on 101-104, the head turn on top
      105-117, 30.99 on the snap 124 -> 125, 0.86 a frame in gold to 149 (no stop before dg04).
    MEASURED (the final pass, Steve up from 125; the numbers above for 101-124 are unchanged, those frames kept
      their fingerprints): hello_geo at 125: Steve's head x 90-108 %, y 42-52 % (eyes x 98 %, y 47 %), 82 px,
      off 82 (profile, turned to the bed), clear; the child x 18-36 %, 30 px, as before; the pane (20, -11, 4..5)
      x 62-63 %, y 7-24 %: nothing in front of it. At 149: Steve x 91-110 %, 84 px. palette_check in03@125 / @137 /
      @149: stone G/R 0.94, planks s 0.56, robe hue 16 (137, 149), child x 20-34 %, 100 % inside the safe area;
      "steve in safe area" FAILS by design (x 91-99 %, y 42-50 %, 0 % inside). The room's boxes at 125 / 137 / 149
      within 1 grey level of the frames before (module docstring); the red bed's side 41.6-45.6 (was 52.7).
      Stills (540x960 / 16): out/test/hello_rv_fix_in03_bed_125.png, _137.png, _149.png (each with _zones.png;
      hello_pal_in03_bed_125 / 137 / 149.png are the palette renders, now of this version); the rejected north
      cell: out/test/hello_rv_fixB_in03_bed_125.png. Motion (the whole-film preview 360x640 / 8, re-rendered
      125-149): 0.54-0.62 grey levels a frame on 102-124, 33.8 on the snap 124 -> 125, 0.78-0.87 a frame in gold
      to 149 (no stop before dg04; 56.4 on the cut 149 | 150).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve_iron", "in")
    steve.hold(None)                                      # asleep with an empty hand (no sword in bed)
    kid = C.actor("child", "in")
    (red, red_yaw), (mine, my_yaw) = _beds(C)
    change = C.T[s.name].change
    steve.sleep(f0, red, red_yaw)
    C.put(steve, change, WAKE_SPOT, toward=WAKE_FACE)    # the tick that ends the night wakes him: up beside his bed
    kid.lie_down(f0, mine, my_yaw)
    a = C.at(s, "slept")
    _turn_head(kid, a - 2, a + 10, CHILD_TURN)            # on "slept" the child turns its head to him
    st.use(s, steve, kid)
    _bed_cam(C, s, focus=steve.head)
    st.hero(s, "steve", steve)
    st.hero(s, "child", kid)
    room = dict(near=C.A["house_a_center"], radius=14.0)
    C.lights(s, "night_room", **room)
    C.lights(s, "gold_room", at=change, **room)          # the torches nearly out from "ended" ...
    C.morning(s, change)                                  # ... and the morning light in through the north window


def in16_empty(st, s, C, nar):
    """BEAT 16  "He doesn't sleep anymore."   frames 742-781 (40 f, 1.67 s), sky night.
    Words: He 744, doesn't 746, sleep 751, anymore 757 (sounding to 767). The pause after it is 0.7 s.
    (The delivered film: 998-1046, 49 frames.)

    STORY: Night inside the house, the exact camera of beat 3. The red bed in the foreground is empty. Beyond it the
    baby villager lies in its own bed with its head turned toward the empty one. The window behind stays moonlit
    blue. Locked off, nothing moves. About 1.7 seconds.
    Cast: baby villager (narrator). Effects: red hero bed, empty; same camera as beat 3, night only; moonlit window
    that does not change.

    WHAT IT NOW DOES: BED_CAM exactly as in03 (the same start, the same linear push speed and handheld seed: these
    40 frames are in03's first 40; the handheld's noise runs on the film's clock, so it is not the same wobble),
    the same night light. The red bed at the right is EMPTY and made; the child lies in its bed at the left with its
    head already turned 35 degrees to the empty pillow (and so to the lens) from the first frame, held to the last:
    in03's pose after "slept", without him. The pane above the torch shows the purple night sky with stars for the
    whole shot. Moving on frame 742: the push and the handheld. Nothing is timed but the shared push. (Since the
    final pass in03 ends on this bed empty in the morning, with him standing beside it: here it is empty at night.)
    SHARED: BED_CAM, the night light of in03 ("night_room", near house_a_center, radius 14), CHILD_TURN.
      Cast: C.actor("child", "in") (placed again on 742: lie_down is a cut).
    MEASURED (re-voice pass): hello_geo at 742: the child's head x 18-36 %, y 49-59 %, face 29 px, camera exactly
      in03's at 101 (15.50, -11.95, 3.75); at 781: 17-36 %, 30 px, camera (15.62, -11.91, 3.70). palette_check
      in16@751 ("sleep"): stone G/R 0.97, planks s 0.49, hero child x 22-34 %, y 50-57 %, 100 % inside the safe
      area. Still: out/test/hello_pal_in16_empty_751_zones.png. Motion (270x480 / 7 preview): 0.52-0.62 grey levels
      a frame from 742 to 781, luma 79.3-79.5 (in03's night 80.0-80.1).
    NEIGHBOURS: before, dg15_c (late gold at the door: he is at the corner of the house); after, in17_window (the same
      night, the child at the window). Hard cuts.
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.actor("child", "in")
    _red, (mine, my_yaw) = _beds(C)
    kid.lie_down(f0, mine, my_yaw)
    _turn_head(kid, f0, f0, CHILD_TURN)                  # already turned to the empty pillow
    st.use(s, kid)
    _bed_cam(C, s, focus=kid.head)
    st.hero(s, "child", kid)
    C.lights(s, "night_room", near=C.A["house_a_center"], radius=14.0)


def in17_window(st, s, C, nar):
    """BEAT 17  "The nights last all night."   frames 782-826 (45 f, 1.88 s), sky night.
    Words: The 784, nights 786, last 792, all 797, night 801 (sounding to 807). The pause after it is 0.9 s.
    (The delivered film: 1047-1100, 54 frames.)

    STORY: The same room, the other end. The baby villager stands on the chair beside the table under the west
    window, the one window that faces the plaza, its big nose in profile close to the pane. Through the glass, small
    on the moonlit plaza, he stands facing the house. Very slow push toward the window. About 1.9 seconds.
    Cast: baby villager (narrator), the watcher (through the window, a dark shape eight blocks out). Effects: child
    standing on the oak stairs chair, single glass pane, moonlit plaza outside, slow push in.
    RISK (story) AND ITS FALLBACK, WHICH THIS SHOT USES: "the plaza is seen through a single glass pane past the
    child's big head. Fallback: shoot from outside instead, over his dark shoulder toward the house, with the
    child's face in the torch-lit window pane."
    WHY THE FALLBACK (measured): the pane's sill is 2 blocks above the plaza; from any camera inside at the child's
    height a standing figure out on the plaza is wholly below the sill line (rays to his knees, chest and eyes hit
    the wall or the table: out/test/hello_scout_night_in17_window_1075.png, the old film's frame, showed no figure). From outside the
    picture also keeps his progression: the corner (15c), under the window (17), beside the door (19).

    WHAT IT NOW DOES (WINDOW_CAM): low on the plaza behind his right shoulder, below his eyes (z 1.1), 30 mm f/2.0,
    looking up at the house front: the starry night sky over the roof fills the top third; the
    lit pane below the eaves with the CHILD'S WHOLE FACE in it (brow, eyes, nose, crossed arms below), looking out
    and down at him; his head (from behind, tipped up at the pane: Player.watch from the first frame) beside the
    pane at the same height, his teal shoulder and arm big and soft in the lower left; his body dead still. A slow
    LINEAR push in (WINDOW_EASE, 0.54 block over the shot: 0.012 block a frame to the cut since the re-voice, 0.010
    over the delivered film's 54 frames) with the handheld on top (0.004). Nothing else moves: the two of them look
    at each other through "nights" 786 .. "night" 801 and the 0.9 s after it. Since the review of the whole-film
    preview the push is linear: with ease_out it came to a full stop and its last 13 frames changed by 0.08-0.22
    grey levels a frame, a paused picture before the cut (linear: 0.43-0.45 at the old length).
    RE-VOICED: the PATH is kept (the approved first and last framings, 782 = the old 1047, 826 = the old 1100 to
    0.002 block), so the push is 20 % faster: 0.50-0.53 grey levels a frame on the 270x480 / 7 preview from 782 to
    826, even, no stop; at this size the window and the child's face hardly grow (face 27 -> 29 px), and it reads as
    the same slow drift. Keeping the old speed instead would have ended 0.09 block short of the approved end frame.
    THE CHILD STANDS ON THE CHAIR'S BACK (KID_WINDOW (11.75, -10.15, 2.0), the high east half of the oak stairs,
      top z 2.0; PLACES "window_chair" since the lead's pass), not on its seat: on the seat (11.25, -10.5, 1.5) its
      eyes are at z 2.16 (the first PLACES comment said 2.3), 0.16 above the sill, and from any camera outside only
      the eyes and the top of the nose showed (the plan's still). On the back its eyes are at z 2.66, in the middle
      of the pane. It stands at the north side of the chair so that the camera, south-west of the pane, sees it
      centred in the opening.
    WHY LOW: the night reads at once (stars over the roof; since the lead's pass the moon is behind the house and the
      front is in its shadow: the lit pane and the child's face are the brightest warm patch), he stands under
      the window as a figure (head, shoulder, arm), and the lens sees his head from behind and below: his face is
      never seen (153-157 degrees off the lens).
    SHARED: PLACES "watch_window" (7.3, -10.95), unchanged, facing the pane; the night light of the room
      ("night_room": the torch-lit room seen through the pane). WINDOW_CAM is this shot's own camera
      (C.cam(s, None, **WINDOW_CAM); the stub CAMS "window_out" is gone). Cast: C.actor("child", "in") (in in16
      before: placed again on 782: lie_down / place are cuts), C.actor("watcher", "in") via C.watcher.
      Film-local light PANE_FILL ("in_pane", 260 W, torch colour) in the room between the glass and the child's
      face: without it the face is a dark brown shape; at 120 W it was a muddy mauve no brighter than the logs
      around the pane (face rgb 75,59,65 against 66,55,57); at 260 W it is
      about 1.3x the logs (face rgb 99,76,75 against 74,61,59 and 78,65,60 at the old 1065) and the green eyes read.
    MEASURED (re-voice pass; hello_geo, true child face widths): at 782 the child's eyes x 54 %, y 56 %, head x
      48-60 %, y 52-58 %, face 27 px, 9 degrees off the lens; his head x -1..32 %, y 51-66 %, 157 degrees off; at
      826: child head x 48-60 %, y 52-59 %, face 29 px; his head x -13..28 %, y 50-69 % (the caption band crosses his
      head and the wall: a big soft foreground shape). palette_check in17@800 (between "all" and "night"): stone G/R
      1.00, planks s 0.19, Steve shirt hue 190, his trousers min channel 13 (limit 12: his legs are in the moon's
      shadow), plants value ratio 1.12, hero child x 49-59 %, y 53-57 %, 100 % inside the safe area; in17@826 (the
      last frame): G/R 1.00, planks s 0.20, the child's skin rgb(114,83,78) s 0.32, shirt hue 191, trousers min
      channel 12 (AT the limit, as the approved old 1100), hero child x 49-60 %, y 53-58 %, 100 % inside: all pass.
      Stills (540x960 / 16, zones): out/test/hello_pal_in17_window_800_zones.png, hello_pal_in17_window_826_zones.png.
      Motion: whole frame luma 58.6-60.9 (the delivered film's 59-62).
      Before the re-voice (old frames): PANE_FILL 260 W with the look-dev moon in the west: in17@1065 G/R 1.01, skin
      s 0.32, trousers 37; under the lead's moon (north-east, behind the house) whole frame luma 59 (was 79), trousers
      13; stills out/test/hello_lead_in17_window_1065_zones.png, hello_review_fix_in17_window_1100_zones.png.
    NEIGHBOURS: before, in16_empty; after, dn18_knock (outside: the zombie at the door, the same night). Hard cuts.
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.actor("child", "in")
    him = C.watcher(s, "in", place="watch_window", yaw=HC.yaw_to(HC.PLACES["watch_window"], HC.PLACES["window"]))
    C.put(kid, f0, KID_WINDOW, toward=(KID_WINDOW[0] - 1.0, KID_WINDOW[1]))
    kid.look_at(f0, him, ease=0)                          # out through the pane at him (and so nearly at the lens)
    him.watch(f0, f1, kid)                                # his head up at the pane from the first frame; body still
    st.use(s, kid)
    # the child's face is turned away from the room's torch (11, -8, 3): a small warm film-local light inside the
    # pane, in front of its face, stands in for the torch light the game would show on it (shadowless, invisible)
    C.fill("in_pane", PANE_FILL["pos"], PANE_FILL["watts"], [s], color=PANE_FILL["color"])
    C.cam(s, None, focus=kid.head, handheld=0.004, ease=WINDOW_EASE, **WINDOW_CAM)
    st.hero(s, "child", kid)
    C.lights(s, "night_room", near=C.A["house_a_center"], radius=14.0)
