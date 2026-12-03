"""Leg Day, sequence ROAD: the exit road at the foot of the anvil wall and the meadow beyond it, golden light: the
patrol, the charge, THE DROP, what was left, Steve among the anvils. Beats 15, 16, 19, 20, 21 (shots rd15_pillagers,
rd16_punch, rd19_drop, rd20_banner, rd21_still), sky "gold". One function per shot; the contract is in
films/legday_common.py (tags "rd...", C.actor / C.narrator / C.patrol, C.cam, C.lights, C.stuck_arrow, st.use /
st.hero).

STATUS: SHOT by the road director (Nov 26, for am_michael's 1572-frame film), RE-TIMED by him for the client's
narrator (Dec 2: 1170 frames; every frame number in this file is the re-voiced film's; each docstring has its NOW and
MEASURED lines, re-measured), REVIEWED (Dec 2: 7.5, one major, five minors) and FIXED (Dec 2, the FIX PASS lines):
  rd15  the file from the road's east verge, 40 mm, 22 degrees off its line: five pillagers read as five, the
        captain in front with the banner at the left third, the lone oak at the right edge; his eyes find the lens
        on "pillagers"; a creep back and a pan with them (RE-VOICED: the camera moved 5.4 blocks south with the
        patrol, which the clock now has 5.4 blocks nearer the wall)
  rd16  the three sprint at a low 28 mm that tracks back with them: Kai left, Steve centre, Zuri right (1.1 apart
        sideways, 1.1 / 2.1 back); Steve's attack swings into the air on the way, the last ON "punch"; on "them"
        three arrows thud into the road a block in front of them, each lets go of the sprint and stops dead in 3
        ticks and stares down at his arrow to the cut (RE-VOICED: three swings, not four; the track starts 3.1
        blocks further north and retreats 3.7, not 6.8; the look up the road is gone: it no longer fitted) (FIX
        PASS: Kai's lane 0.75 further east and the aim 0.5 east: the house's lit corner log no longer sits on his
        blond head; Kai's and Zuri's arrows 0.45 / 0.25 nearer the frame's middle)
  rd19  LOCKED 14 mm at knee height beside the strip, 2.4 blocks short of the captain's death: the file walks at
        the lens under the plank row, the planks snap in on "pulled" (836), the captain's head and banner tip up,
        the anvils come down the face as one dark line, the near ones slam in ON "road" (877), red, the five tip
        east (toward the lens's side), the poofs (about 901-906), the drops; held to 916 (b19's 1.5 s pause) (FIX
        PASS: the kill on the landing, at="land", 877, not 3 frames before it as the anvils pass the heads)
  rd20  the push in to the drops (the lead's camera), their spin phased so the banner is broad-side half-way
        between "banner" and the end, the bottle half-way between "bottle" and the end (RE-VOICED: RD20_FACE)
        (FIX PASS: the push is linear, 1.45 blocks/s, the story's slow push, not an ease_out lunge on the cut)
  rd21  low 24 mm south-south-east of Steve: he walks in from the left, stops on "still" with his back to us and
        looks up at the narrator (a small figure at the wall top's corner who swings his torch at him), and on
        "cheating" looks down at the anvil beside him and turns round to the stairs: his face comes to the lens
        (sq10's turn) (RE-VOICED: the look up 2 frames earlier) (FIX PASS: the narrator stands at the wall top's very
        corner, RD21_NARRATOR, a whole figure against clear sky instead of a head under the plank row's end on the
        wall's edge; no focus rack: the focus stays on Steve, the narrator under a pixel soft)
TOOLS: tools/legday_road_probe.py (ground heights, positions, the runners' speeds, Steve's head per 3 frames, where
  the drops lie and their spin); tools/legday_road_zones.py (the Reels zones drawn on legday_palette's own renders);
  tools/legday_road_pick.py (what the lens sees at given pixels: which flower or tuft fills a part of the frame).
MOTION: out/test/legday_road_fix_motion.mp4 (the fix pass: render.py previews, 270x480, 10 samples, joined at the
  film's frame rate); the re-time before the review: out/test/legday_road_revoice_motion.mp4; the am_michael cut:
  out/test/legday_road_motion.mp4.

THE PLACE (films/legday_set.py, "THE ANVIL WALL"): the exit road (dirt path x -1..1) runs north along the wall's road
  face (x = -1, looking EAST into the morning sun). Under the shelf, x -1..1, y 45..57: COBBLESTONE paving (top z 0):
  every anvil of the shelf lands there as a block, in (0, y, 0) under its plank, after a fall of 18 (34 damage; the
  captain, with the banner on his head, 25.5: health 24: all five die). North of y 57 the road is the meadow (z 1
  from y 58, 2 from y 71-72, 3 from y 78): the path C.v.paths["patrol_road"] (0.5, 84 -> 40) has its hops. A lone
  oak LONE_OAK (3, 81) on the meadow's horizon up the road (beat 15). Anchors: road_shelf_south (0.5, 44),
  road_shelf_north (0.5, 58.6), runners_stop (0.55, 39.2), patrol_far (0.5, 82); the path run_out (0.6, 18 -> 40).
  THE DROPS AND STEVE (SHARED, the lead's: one name = one point, C.P(name) = C.A[set anchor]): banner_spot (1.45,
  49.25) and bottle_spot (1.45, 50.05), 1.0 block east of the captain's feet on the landing frame (within the game's
  1.35-block toss; crush_patrol spots=[C.P("bottle_spot"), C.P("banner_spot")]); steve_among_anvils (1.45, 46.9),
  2.35 blocks short of the banner (a player collects an item within about one block: keep him 2 or more away the
  WHOLE shot, tools.legday_state measures his real position). The road between the stair and the east verge is
  only x 0..3 wide.
THE PATROL (engine.illagers): C.patrol(tag) = [captain (the ominous banner on his head), 2..5], crossbows held. EVERY
  patrol of this sequence is C.march_patrol(tag): THE PATROL CLOCK (legday_common), one march on the whole
  patrol_road (0.5, 84 -> 40, with its hops) from one frame (424; 757 with am_michael) for rd15 and rd19 alike (tp18
  shows no patrol), so that the captain's feet are at y 49.6 when the anvils land (877): rd15 646 -> 67.5, 679 ->
  64.8 (on the meadow's z 1: 5.4 blocks nearer the wall than with am_michael, 72.9 -> 70.2); rd19 822 -> 54.0,
  "pulled" 836 -> 52.9, 877 -> 49.62 (all five on the strip: crushed; 49.86 while the kill was keyed 3 frames
  before the landing and stopped his walk there). Do not march a patrol any other way. The file
  walks 2.0 apart at the leader's 1.911 blocks/s, gait "vanilla" (the
  game's short swing, for wide and long-lens shots). A dying pillager tips over to ITS OWN LEFT: walking south, that
  is EAST, toward a camera on the road's east side (rd19's): the illagers builder's measurement. Damage x 0.75 while
  the banner is on: a fall of 17 or more kills the captain (the shelf's 18 does).
THE WORLD STATE IN YOUR HANDS (legday_common "THE WORLD STATE"): rd19 retracts the row and releases the day set ON
  C.release_frame() ("pulled" 836 since the re-voice, "back" before: FIXED, the lead's RELEASE; the patrol clock hangs
  on it; the anvils land 41 frames later, 877, ON "road"): C.row.retract(f); fixtures.release(C.anvils,
  f, world=C.v, chip=list(LC.CHIPPED)) (the frozen draw: 10 of 12 chip; the dusk set carried back up is chipped the
  same way); the anvils then lie on the road through rd21 (the release's keys carry on; the lead's SHELF "twelve"
  shows them). The lever and the dust were switched off in tp18 (not yours); the re-arm before dusk is the lead's.
  THE WORLD REMEMBERS THE LANDED ANVILS for the whole film (fixtures.release writes them into the World, which has no
  time): on the strip x 0..1, y 46..57 do not use C.stand() (it gives z 1, on an anvil, in every shot once rd19 has
  been built): give z 0.0 (the cobblestone) explicitly.
THE SKY: "gold", the sun due EAST: the patrol walking south and the runners going north are lit on their east
  halves; cameras looking north or south along the road have the sun 90 degrees off their axis.
TAGS (twins): patrol_rd15_1..5 (rd15), patrol_rd19_1..5 (rd19), both on the patrol clock; steve / kai / zuri _rd
  (rd16), steve_rd2 (rd21), efe_rd (rd21, his torch); the banner and the bottle: crush_patrol's drops in rd19,
  handed on to rd20 / rd21 through C.memo["rd_drops"].
LIGHT: C.lights(s, "gold", near=<point>, radius=12..16).
PREVIEW samples for render.py previews: 10 (legday_common.PREVIEW_SAMPLES).
"""
from engine import fixtures, illagers
from films import legday_common as LC

# ---------------------------------------------------------------------------------------------------------------
# this sequence's own cameras (C.cam(s, None, **CAM)); every one measured with tools.legday_geo and on stills
# ---------------------------------------------------------------------------------------------------------------
# beat 15: on the road's east verge, 14 blocks short of the captain and 22 degrees off the file's line, 40 mm:
# the five read as five (the 85 mm from 28 blocks stacked them into one shape), a slow creep back and a pan with them.
# RE-VOICED: rd15 is now 231 frames before the landing (was 307), so the patrol clock has the captain 5.4 blocks
# nearer the wall (feet y 67.5 -> 64.8, was 72.9 -> 70.2) and on the meadow's z 1 throughout (he stepped down from
# z 2 before): the whole camera moved 5.4 south (off the meadow, onto the road's verge, ground z 0) and its aim
# 1.1 lower, which gives back the approved frame (the captain and his banner at the left third, the followers
# stacked to the right). The lead's suggestion (the old place, re-aimed) put the captain at x 11 %, 9 blocks away,
# face 61 px, the followers spread across the frame (tools.legday_geo). 3.5 high, not 3.0: from the road the
# meadow's rise (z 1 from y 58) is 4.7 blocks in front of the lens, and at 3.0 two oxeye daisies on its edge
# (4, 58) / (5, 59) stood big and white in the caption band behind "pillagers" (out/test/legday_rdv1_rd15_
# pillagers_654_zones.png; tools/legday_road_pick); at 3.5 the band is the meadow's grass and the daisies are under
# it, the captain's eyes 0.8 under the lens (with am_michael 0.7 over it)
RD15_CAM = dict(pos=(5.8, 54.0, 3.5), target=(1.2, 69.8, 2.4), pos1=(6.0, 53.2, 3.45), target1=(1.05, 68.2, 2.3),
                lens=40.0, fstop=2.8)
# beat 16: a low TRACKING shot (the story's): 28 mm at 0.3 on the road's east half, 9 blocks in front of Steve on
# the first frame and retreating north with them (ease_out: at speed on the first frame, slowing), so that he holds
# 8-9 blocks away while they sprint (faces about 40-50 px: the punches read) and closes to 6 only as they stop; the
# wall and its stair on the right. (The first version crept back 1.9 blocks from 43.3: the three were specks until
# 975 of the old film.) RE-VOICED: the shot is 37 frames (was 52) and the runs are computed back from "them", so
# Steve starts 6.2 blocks short of his stop (was 9.2): the old start (38.6, retreating 6.8) put the lens 5.8 blocks
# from him on the first frame and then out-ran the sprinters (faces 64 -> 57 px). The camera now starts 3.1 blocks
# further north and retreats 3.7 (4.8 blocks/s on the first frame, under the sprint's 5.6): the same distances to
# Steve as before on the same moments (8.7 blocks on the first swing, 7.1 on "punch", 6.3 stopped). FIX PASS (the
# review, Dec 2): the aim 0.5 further east (target x 1.3 -> 1.8, target1 1.4 -> 1.9: the frame pans about 7 % to
# the left, the runners shift right in it) to keep Kai's new lane (RUNNERS) inside the frame; the wall stays on the
# right (its corner at x 81 % on 680, 73 % on 712).
RD16_CAM = dict(pos=(2.3, 41.7, 0.3), target=(1.8, 32.1, 1.1), pos1=(2.4, 45.4, 0.3), target1=(1.9, 36.0, 1.05),
                lens=28.0, fstop=2.8)
# beat 19: LOCKED (the story: only the tiniest handheld), 14 mm f/5.6 at knee height (0.15) on the road right beside
# the strip (x 1.9, 0.9 east of the anvils' cells), 2.4 blocks short of where the captain dies, looking north along
# the wall's foot and up at 23.5 degrees. The file walks at the lens under the plank row (the row at the top of the
# frame), the captain grows to a big low angle, his head and banner tip back as the anvils come down the face, the
# near anvils slam in from above on "fell" and he tips toward the lens's side. Scouted against the set's b19 (2.3,
# 42.5: the file small at the centre-right) and eight others (out/test/legday_rd19var*_rd19_drop_*: from 5 to 10
# blocks back the file stays small, and the planks hide the anvils standing on them from any low camera).
# ITS TWO ACCEPTED LIMITS (the review, Dec 2; for the lead to sign off together): (1) the knee-height lens pitched up
# puts the horizon at about 67 %, so the five tipping over on the road pass through the caption band: with the kill
# on the landing (877) the heads are above the band to about 884 and in it from about 886 (all five on 888-891;
# legday_geo), while "road" is on screen to 890.8: about 5 frames of the word over the red bodies (was about 8 with
# the kill on 874), caption-free from 891, the poofs (901) too. (2) the plank snap on "pulled" and the anvils' hang
# lie in y 0-24 %, half under the Reels top icons. A lower lens (0.8, the reviewer's test) put the heads at y 64-85 %
# and the walking file's eyes at 60-63 %; tilting down loses the snap: no cheap reframe exists.
# SIGNED OFF BY THE LEAD (Dec 3, the final pass), both: (1) the red flash and the start of the tip read above the
# band (877-885) and the poofs after it (901); the word sits on the falling bodies for 5 of its 16 frames, as a
# caption sits on the bed in reference 3. (2) the snap is the row's 2.4-frame move at the top edge; what carries
# "pulled back" is the anvils' fall down the face from 838 into the frame and the captain's look up, all below the
# icons from about 856; the next shot's subject (the drop) is the frame's middle. THE RED FLASH BEFORE THE LANDING
# is gone (the fix pass: at="land", red from 877, checked by the road reviewer on the previews). KNOCK-BACK stays off
# (knockback=False, the director's question, decided by the lead): the game's (falling_anvil is not in no_knockback)
# hops each body about 2 blocks NORTH, over and behind its own landed anvil (measured with the game's knock-back on
# a build: the captain from y 49.62 to 51.61, up 0.92 on 884, all five landing behind the row by 893), and from
# this knee-height lens the landed row then hides the five for the red tip-over and the poofs (a body lying 2
# blocks behind a 1-block anvil 2 blocks from the lens is hidden below 1.9 blocks). The drops are unaffected either
# way (the game spawns them where the mob dies, before the knock-back moves it). A declared departure, kept for the
# payoff: the flash, the tip-over and the poof are the game's own
RD19_CAM = dict(pos=(1.9, 47.5, 0.15), target=(0.16, 57.35, 4.5), lens=14.0, fstop=5.6)
RD20_CAM = dict(pos=(3.7, 45.3, 0.6), target=(1.45, 49.65, 0.3), pos1=(2.75, 47.65, 0.42), target1=(1.45, 49.65, 0.3),
                lens=35.0, fstop=2.8)            # a push in to the banner and the bottle (the set's b20, re-aimed on the
#                                                  lead's drop spots: PLACES banner_spot / bottle_spot)
# the frame on which each drop shows rd20's lens its broad side (it turns a radian a second, like the game's: 2.4
# degrees a frame): the banner half-way between "banner" and the push's end (RE-VOICED: "banner" 928, the end 958:
# 15 frames after the word, 36 degrees off at both, 81 % of its width; with am_michael 21 frames, 50 degrees), the
# bottle half-way between "bottle" and the end (941, 958: 8 frames after the word, about 20 degrees off at both)
RD20_FACE = {"banner": ("banner", 15), "bottle": ("bottle", 8)}      # (word of rd20, frames after it)
# the push's ease: "linear" (the review, Dec 2): the story's SLOW push in, a constant 1.45 blocks/s over the 42 frames
# (ease_out ran the same 2.53 blocks at 2.9 blocks/s on the first frame: the pair grew 1.4x in 10 frames, a lunge
# on the cut after rd19's silence); the two ends (the approved frames) are unchanged
RD20_EASE = "linear"
# beat 21: low (0.22), 3.4 blocks south-south-east of steve_among_anvils, 24 mm f/4, looking up the face at 26
# degrees: Steve big in the lower left third, the narrator (RD21_NARRATOR) above him at the wall top's north-east
# corner against the sky (the retracted plank row runs up toward him); a slow push in. Scouted: 22 mm from 3.5 (Steve
# right under the narrator, 11 px), 28 mm from 3.0 (his back fills the frame), 30 and 35 mm from 2.5-2.7 (his head
# in the caption band, the narrator hardly bigger), this (13-14 px, Steve's eyes 54 %)
RD21_CAM = dict(pos=(3.15, 43.96, 0.22), target=(-0.68, 53.2, 5.21), pos1=(3.07, 44.1, 0.23),
                target1=(-0.64, 53.2, 5.15), lens=24.0, fstop=4.0)
# where the narrator stands in rd21: the wall top's very north-east CORNER (the cell (-2, 60, 17) is the wall's last:
# its top spans x -2..-1, y 60..61), 0.05 inside both edges (a player's 0.6 box still stands on the block), not the
# set's narrator_edge (-1.25, 60.5): from this lens the wall's top edge runs up the frame through narrator_edge's
# image, so the edge hid him to the chest (legday_geo --through: z 18.3 and 18.75 "before it: stone_bricks") and the
# end of the plank row sat on his head (z 20.0: "wall_row_oak_planks_11"): a head-and-shoulders speck (the review,
# Dec 2, its major). At the corner the whole figure, shins to the top of the head, has nothing before it and only sky
# beyond it (the same measurement), 2 % right of and below the old spot. narrator_edge is shared (legday_set,
# legday_common PLACES) and no other shot uses it: reported to the lead (common_requests)
RD21_NARRATOR = (-1.05, 60.95, 18.0)     # = the set's narrator_edge since the lead's final pass (the anchor moved
#                                          here: one name, one point)
# the release word ("pulled" 836 since the re-voice) and the captain's landing y (49.6) are the LEAD'S: RELEASE /
# CAPTAIN_LAND_Y (the patrol clock of rd15 and rd19 hangs on them): C.release_frame(), C.land_frame()

# beat 16: the three runners, sprinting at speed from the first frame (ramp in False) and letting go of the sprint
# key a frame after their arrow lands (the game's ground friction then stops them dead in about 3 ticks: 0.34 block
# of slide). Their stops are staggered 1.1 sideways and 1.1 / 2.1 back (the CONTRACT: 0.7 block at least, or two
# runners read as one two-headed shape). (role, x, y where they stand still, frame the sprint key is let go, from
# "them"). FIX PASS (the review, Dec 2): Kai's lane x 3.1 -> 3.85 (on the grass verge east of the road; 1.85 from
# Steve sideways): at 3.1 the village house's torch-lit stripped oak log (cell (3, 24, 3), 17 blocks behind him: found
# with tools/legday_road_pick) sat right on his blond head on 680-692, one tall yellow two-headed shape; at 3.85 (with
# RD16_CAM's aim) it stands clear to his right: 3 % between them on 680 (16 px), 4 % or more from 686 (legday_geo
# --pts at the log's face; still out/test/legday_rdfx2_rd16_punch_680_zones.png)
RUNNERS = (("steve", 2.0, 39.0, -1), ("kai", 3.85, 37.9, 1), ("zuri", 0.55, 36.9, 2))
SPRINT_TICK = 5.612 / 20.0                        # engine.players SPRINT_SPEED in blocks per game tick
SLIDE = SPRINT_TICK * 0.546 / (1.0 - 0.546)       # the slide to a halt after the key is let go (GROUND_FRICTION)
# three arrows from the patrol up the road (north) into the road 1.15 in front of each runner's stop, on "them"
# (-2, 0, +1): (dx, dy from the runner's stop, frame offset from "them"). FIX PASS: Kai's 0.35 west of his line (was
# 0.1 east) and Zuri's 0.2 east (was 0.05 west), toward the frame's middle: with Kai's wider lane and the new aim
# they were at x 7-8 % and 81-82 % on 712; now x 18 / 56 / 74 % (legday_geo, 706-716)
ARROWS_16 = ((-0.1, 1.15, -2), (-0.35, 1.1, 0), (0.2, 1.15, 1))
ARROW_DOWN = (0.05, -0.83, -0.55)                         # from the patrol to the north, down into the road:
#   33 degrees down (THE LEAD'S FINAL PASS, the road reviewer's last minor: at (0.05, -0.55, -0.83), 56 degrees, and
#   scale 1.25 the three stood nearly upright at the runners' hips like canes; a pillager's crossbow bolt from 22-30
#   blocks up the road arrives about 20-25 degrees down, so 33 is the game's flight a little steeper, kept readable
#   from this low lens) and at the game's own size (ARROW_SCALE 1.0: was 1.25)
ARROW_SCALE = 1.0


def rd15_pillagers(st, s, C, nar):
    """BEAT 15  "Then the pillagers came."   frames 646-679 (34 f, 1.42 s; was 903-944, 42 f), sky gold.
    Words: Then 648, the 652, pillagers 654, came 663.

    STORY: About 2.0 s. Ground-level long lens from the road, looking out to the meadow and a lone oak on a clean
    horizon: five pillagers walk up the road toward the lens in single file, crossbows held, the captain in front with
    the ominous banner standing over its head.
    Cast: five pillagers, one of them the patrol captain. Effects: five crossbows held, ominous banner on the
    captain's head, pillager walk cycle.

    MUST BE SEEN, ON WHICH WORD
      frame 646       the file already walking (C.march_patrol: on the patrol clock since 424; the captain's
                      feet at y 67.5 on 646, 64.8 on 679; the last follower 8 blocks behind him, on the real road)
      "pillagers" 654 the five in single file, crossbows, the CAPTAIN in front with the banner over his head (the
                      banner must read: it is the drop of beat 20)
      the horizon     clean, the lone oak (3, 81) behind them
    SHARED: none (patrol_road, LONE_OAK).
    NEIGHBOURS: before, tp14_why (the wall top: "Nobody asked why."); after, rd16_punch (the runners).
    MEASURED: the illagers builder: under the look-dev sun (az 62) this beat as written (camera on the road looking
      north, the patrol walking south toward the lens) is BACKLIT; with this film's sun due east (SKIES "gold") their
      faces are lit from the east (the set builder's still). The set builder (out/test/legday_set_b15_patrol
      [_zones].png): 85 mm from 3.9 above the strip, over the meadow's 1-block rises (from ground level they read as
      dirt bands): the file staggered, the captain's banner, the lone oak, a clean horizon, faces lit from the east.
      FALLBACK CHOSEN by the set: the camera 3.9 high, not "ground-level".
      THE REVIEW (technical): the first stub marched from y 76 with only 12 frames of pre-roll: three followers walked
      a full block INSIDE the meadow's rise (z 2 in grass, the ground z 3 at y 78), hidden by the captain in the 85 mm
      frame. Fixed by the patrol clock (the whole road, its hops, from one frame); tools.legday_state now checks
      every body against the World (no character inside a solid block in its shots).
    THE RE-VOICE (Dec 2): rd15 is now 231 frames before the landing (was 307), so the clock has the captain 5.4
      blocks nearer the wall; the old camera (5.8, 59.4, 3.0) then had him out of the frame on every frame (eyes x
      -11 % on 646, -35 % on 679: the lead's measurement and still out/test/legday_revoice_rd15_pillagers_654_zones
      .png, only the four followers in it). Measured choice (tools.legday_geo): the lead's suggestion, the same place
      re-aimed at y 69.5, gives the captain at x 11 %, 9 blocks away, face 61 px, the followers fanned across the
      frame (another picture); the whole camera moved 5.4 south with the patrol gives back the approved frame. At
      3.0 high (the first re-time) two oxeye daisies on the meadow's rise 4.7 blocks in front of the lens stood big
      and white in the caption band (out/test/legday_rdv1_rd15_pillagers_654_zones.png): 3.5 puts them under it.
    NOW: RD15_CAM, 40 mm f/2.8 from the road's east verge (5.8, 54.0, 3.5: 3.5 above the road's ground, south of the
      meadow's rise), 14-15 blocks from the captain and 22 degrees off the file's line, creeping back 0.8 and panning
      left with the file (ease_out: at speed on 646), focus on the captain's head; the aim 1.15 lower than before (the
      captain walks on the meadow's z 1 the whole shot; with am_michael he stepped down from z 2). The patrol is
      C.march_patrol("rd15") untouched (the clock); the captain's head turns to the lens from "pillagers" - 5 (649,
      over 8 frames) and tracks it to the end from 657 (a patrol mob's look-around: eye contact on the word). Heroes:
      the captain, the file. Lights gold near (0.5, 66).
      WHY NOT THE SET'S b15 (85 mm from 28 blocks, 9 degrees off the line): the five stacked into one shape.
    MEASURED (tools.legday_geo on the re-timed build): on 646 the five eyes at x 32 / 41 / 47 / 52 / 57 %, y 42-49 %,
      faces 37 / 33 / 30 / 27 / 25 px; on "pillagers" 654 x 32 / 41 / 49 / 53 / 58 %, y 41-49 %, faces 38 / 33 / 30 /
      28 / 25 px, the captain 6.5 degrees off the lens (his look), the others 15-20 (the am_michael shot on 913: x 32 /
      41 / 49 / 54 / 58 %, 38 / 33 / 30 / 27 / 25 px, 6.5 degrees: the same frame); on 679 the captain at x 26 %,
      eyes y 49 %, head box with the banner y 34-52 %, 42 px, 0.8 degrees off; nothing blocks any face. palette_check
      rd15@654: all ok (the captain x 28-35 %, the file x 38-60 %, 100 % inside). Still out/test/legday_pal_rd15_
      pillagers_654_zones.png: the captain and his banner at the left third, the four stacked to the right, the oak
      at the right edge, the caption band the meadow's grass (a cornflower at his feet, the daisies under the band).
    """
    f0, f1 = s.frame_start, s.frame_end
    pat = C.march_patrol("rd15")                  # THE PATROL CLOCK: marching since 424 (positions untouched here)
    cap = pat[0]
    cam = RD15_CAM["pos"]
    # the captain's eyes find the lens on "pillagers" (a patrol mob's random look-around), and stay on it
    cap.look_at(C.at(s, "pillagers") - 5, cam, ease=8)
    cap.track(C.at(s, "pillagers") + 3, f1, cam, step=4, ease=2)
    st.use(s, *pat)
    C.cam(s, None, focus=cap.head, **RD15_CAM)
    st.hero(s, "captain", cap)
    st.hero(s, "the file", *pat[1:])
    C.lights(s, "gold", near=(0.5, 66.0, 2.0), radius=14.0)


def rd16_punch(st, s, C, nar):
    """BEAT 16  "Everyone ran out to punch them."   frames 680-716 (37 f, 1.54 s; was 945-996, 52 f), sky gold.
    Words: Everyone 682, ran 690, out 695, to 698, punch 700, them 706.

    STORY: About 2.2 s. Low tracking shot from the verge: Steve sprints down the road at the lens with a bare fist
    raised, Kai and Zuri staggered behind him, the wall running along one side. On the last beat three arrows thud
    into the ground in front of them and all three stop dead.
    Cast: Steve, Kai, Zuri. Effects: sprint cycle with a raised fist, three arrows sticking into the ground, runners
    staggered by at least 0.7 block.

    MUST BE SEEN, ON WHICH WORD
      frame 680       the three already sprinting (placed on 680, at speed: walk(..., sprint=True, ramp=(False, ..)))
      "ran" 690 .. "punch" 700   Steve at the lens with a bare fist raised, Kai and Zuri staggered (at least 0.7 block
                      apart: two runners 0.2 apart are one two-headed shape), the wall along one side
      "them" 706      three arrows THUD into the road in front of them (they shake 7 ticks) and all three stop dead
      the arrows      ARE THE LINK to pn17 (arrows in the fence post): the story's risk for the jump of place
    SHARED: runners_stop.
    NEIGHBOURS: before, rd15_pillagers; after, pn17_cows (they hid behind the cows).
    MEASURED (the set builder, out/test/legday_set_b16_run[_zones].png): low on the east verge ahead of the runners
      (the stair ramp on the right), 32 mm: the runners coming at the lens, three arrows stuck in the road in front of
      them (y 62 %: the top of the caption band); Kai overlapped Steve (x 64 / 66 %): stagger them more sideways.
    THE RE-VOICE (Dec 2): 37 frames (was 52), "punch" 20 frames in (was 31), "them" 10 frames before the cut (was
      12). The runs are computed back from "them" (Steve now sprints 6.2 blocks, was 9.2), so the old camera (from
      38.6, retreating 6.8) would have started 5.8 blocks from Steve and out-run the sprinters (faces 64 -> 57 px: the
      lead's measurement); the old first swing (punch - 26) fell before the shot; the old look up the road (release +
      6, over 6 frames) would still be turning on the cut.
    THE REVIEW (Dec 2, minor, confirmed): on 680-692 the village house's torch-lit stripped oak log (cell (3, 24, 3),
      17 blocks behind Kai, tools/legday_road_pick) sat right on Kai's blond head: one tall yellow two-headed shape
      (legday_geo: Kai's head x 21.5-28.4 %, the log's face x 21.6-30.1 % on 680), clearing only from about 695.
      FIX PASS: Kai's lane x 3.1 -> 3.85 (the reviewer's 3.4 still overlapped the log by 2.6 %; a camera move barely
      shifts a runner 10.6 blocks away against a log 17 away) and the aim 0.5 east (RD16_CAM target / target1) so he
      stays inside x 8 % to the end; Kai's and Zuri's arrows moved toward the middle (ARROWS_16).
    NOW: RD16_CAM, a low tracking shot: 28 mm f/2.8 at 0.3 on the road's east half, 9 blocks in front of Steve on 680
      and retreating 3.7 blocks north with them (ease_out: 4.8 blocks/s on 680, under the sprint's 5.6, slowing as
      they stop), the wall and the stair on the right, a village house on the left. Kai (x 3.85, on the grass
      verge), Steve (2.0) and Zuri (0.55) sprint north at the game's 5.61 blocks/s from 680 (placed at speed, ramp
      in False), staggered 1.85 / 1.45 sideways and 1.1 / 2.1 back. Steve's attack swings (the game has no
      raised-fist pose: a player who wants to punch clicks) on 683, 692 and ON "punch" 700; Kai swings once on 701.
      On "them": an arrow thuds into the road 1.1-1.15 in front of each (704 Steve's, 706 Kai's 0.35 to his west,
      707 Zuri's 0.2 to his east; C.stuck_arrow, quivering 7 ticks, 33 degrees down from the patrol up the road,
      the game's size (THE LEAD'S FINAL PASS: were 56 degrees at scale 1.25, canes at the runners' hips; now their
      fletching at knee height, the shafts pointing back up the road at the lens: out/test/legday_lead_rd16_punch_712
      [_zones].png, beside the reviewer's check_legday_road_revoice_rd16_punch_712.png in scratchpad lead_final/
      rd16_arrows.png; the preview frames 704-716 re-rendered at 10 spp)); each lets go of the sprint a frame later (705, 707, 708) and the game's ground friction stops him
      dead within 3 ticks (0.34 block, by about 710 / 711 / 713); each looks down at his arrow the frame after it
      lands (over 3 frames: done by 708 / 710 / 711) and holds it to the cut (nothing new in 714-716). Heroes:
      Steve; Kai and Zuri. Lights gold near (0.5, 36). The anchor runners_stop (0.55, 39.2) is not used (no other
      shot or check reads it): Steve stops at (2.0, 39.0), the middle of the three as this camera sees them, Zuri on
      the anchor's line x 0.55.
    MEASURED (tools.legday_geo on the fix-pass build, the tracking camera): on 680 eyes Kai x 22 %, Steve 48 %, Zuri
      63 % (y 45-48 %), faces 37 / 42 / 32 px, Kai's head x 18.6-25.9 % and the lit log x 28.9-37.2 % (3 % apart,
      4 % on 686, growing); on "punch" 700 x 20 / 50 / 68 %, faces 44 / 51 / 37 px; on 712 (stopped, looking down at
      the arrows) x 16 / 51 / 72 %, Kai's head x 11-21 %, Zuri's 68-77 %, faces 52 / 58 / 44 px; the arrows (their
      tips in the road) at x 18 / 56 / 74 %, y 60 % on 706-716 (the re-time: faces 37 / 42 / 31, 43 / 52 / 37, 51 /
      58 / 43 px: the same distances); all within 16 degrees of the lens, none blocked. palette_check rd16@700: all
      ok (Steve x 47-53 %, Kai and Zuri x 16-70 %, 100 % inside). Stills: out/test/legday_rdfx2_rd16_punch_680_zones
      .png (the first frame: Kai's head clear of the lit log, which stands to his right above the house's post),
      out/test/legday_rdfx2_rd16_punch_712_zones.png (stopped: the three looking down at their arrows, Kai at the left
      edge inside x 8 %), out/test/legday_pal_rd16_punch_700.png ("punch"). Motion: the preview frames 680-716 (every
      frame).
    """
    f0, f1 = s.frame_start, s.frame_end
    them = C.at(s, "them")
    runners, stops = [], []
    for role, x, y, off in RUNNERS:
        p = C.actor(role, "rd")
        release = them + off
        run = SPRINT_TICK * (release - f0) / 1.2 + SLIDE      # sprinting from f0, the key let go on `release`
        a, b = C.stand((x, y - run)), C.stand((x, y))          # (south of the strip: the World has no anvils here)
        p.place(f0, a, LC.yaw_to(a, b))
        p.look_at(f0, (x, y + 8.0, 1.4), ease=0)               # eyes up the road
        p.walk(f0, [a, b], sprint=True, ramp=(False, True))
        runners.append(p)
        stops.append((b, release))
    steve, kai, zuri = runners
    # Steve punches the air as he runs (a player's attack swing; the game has no raised-fist pose): one swing
    # every 8-9 frames, the last ON "punch"; Kai swings once with him on "punch". RE-VOICED: "punch" is 20 frames
    # into the shot (was 31): three swings fit (the old first one, punch - 26, would now fall before the shot)
    punch = C.at(s, "punch")
    for f in (punch - 17, punch - 8, punch):
        steve.attack(f)
    kai.attack(punch + 1)
    # three arrows thud into the road just in front of them on "them" (they quiver 7 ticks): each runner lets go of
    # the sprint a frame after his arrow lands and stops dead within 3 ticks, head down to the arrow, and holds it
    # to the cut. RE-VOICED: "them" is 10 frames before the cut (was 12 and a longer tail): the old look up the
    # road (release + 6, 6 frames) would now still be turning on the cut, so the stare at the arrows ends the shot
    for p, (b, release), (dx, dy, df) in zip(runners, stops, ARROWS_16):
        hit = them + df
        point = (b[0] + dx, b[1] + dy, 0.0)
        C.stuck_arrow(s, point, ARROW_DOWN, frame=hit, scale=ARROW_SCALE)
        p.look_at(hit + 1, (point[0], point[1], 0.2), ease=3)
    st.use(s, *runners)
    C.cam(s, None, focus=steve.head, **RD16_CAM)
    st.hero(s, "steve", steve)
    st.hero(s, "kai and zuri", kai, zuri)
    C.lights(s, "gold", near=(0.5, 36.0, 1.0), radius=12.0)


def rd19_drop(st, s, C, nar):
    """BEAT 19  "Twelve pistons pulled back, and twelve anvils fell on the road."   frames 822-916 (95 f, 3.96 s; was
    1142-1249, 108 f), sky gold. THE MONEY SHOT. Words: Twelve 824, pistons 829, pulled 836, back 841, and 852, twelve
    854, anvils 859, fell 867, on 871, the 874, road 875. The pause after it (1.5 s since the re-voice, was 0.8: the
    lead's, for the game's clocks) holds the landing, the poofs and the drops inside this shot.

    STORY: About 3.8 s, the money shot. Locked low wide angle from the road, looking along the foot of the wall and
    up, the five pillagers marching in a clean file on the cobblestone strip directly under the shelf. All twelve
    sticky pistons snap back at once and pull their planks one block in against the wall. Twelve anvils hang on air
    for two frames, then drop in a receding line. The captain tips its head up. On impact each pillager flashes red
    and tips over, and the road fills with white puffs of smoke.
    Cast: five pillagers, one of them the patrol captain. Effects: twelve sticky pistons retracting with their planks,
    twelve anvils as falling blocks, red hurt flash and tip-over on five pillagers, white smoke puffs, ominous banner
    on the captain's head, cobblestone paving under the shelf.

    MUST BE SEEN, ON WHICH WORD
      frame 822       the file marching in a clean line on the strip under the shelf, the planks out with the anvils
      "pulled" 836    ALL TWELVE pistons snap back at once, the planks one block in (C.row.retract(f)); the anvils hang
                      on air for two frames (fixtures.release(C.anvils, f, world=C.v): they stand still on f, f+1,
                      f+2), then drop in a receding line; the captain tips his head up (with am_michael: "back")
      "fell" 867      the anvils falling down the face over the file
      "road" 875-877  IMPACT (41 frames after the release: 877): ON THE LANDING each pillager flashes red and tips
                      over (to his own left: east, toward this camera's side); the anvils stand on the cobblestones
                      (with am_michael: on "fell")
      ~901-916        the white death puffs (24 frames after the kill) fill the road; the captain's drops (the ominous
                      bottle and the banner) on their spots
    SHARED: banner_spot / bottle_spot (the drops: they lie there in rd20 and rd21). THE WORLD STATE: the row's
      retraction and the release are yours, here only.
    NEIGHBOURS: before, tp18_lever (the flip seen on the wall top: this shot replays that instant from the road, the
      overlapping action of the edit); after, rd20_banner (the smoke thinning: NO time jump between them, the poofs
      carry on: do not call fx.stop_particles in rd20).
    RISKS (story): "twelve falling blocks, five mobs and smoke in under four seconds can turn to mush. Keep the camera
      locked, the pillagers in a clean file, the two-frame hang before the drop. Fallback: two cuts inside the
      sentence, the planks snapping in seen from the wall top, then the impact from the road with only six anvils in
      frame on a longer lens."
    MEASURED (the set builder, out/test/legday_set_b19_drop[_zones].png, and its self-test): low on the road south
      of the shelf, 16 mm, looking along the wall's foot: a clean file on the strip (faces 50-55 %), the far anvils
      mid-fall in frame, the near ones entering from above, the pillagers' shadows on the face. All five struck, all
      lethal (captain 25.5). The march window: the captain's feet at y 45.71 .. 50.29 (x 0.5) on the landing frame.
      THE LEAD (the stub in am_michael's film, measured by tools.legday_state): all five crushed, the captain's feet
      at y 49.86, the drops within the toss; 4 frames before the impact the twelve anvils a motion-blurred line
      falling along the face over the file; the file small at the centre-right (x 50-60 %, y 47-60 %). THE LEAD'S
      RE-VOICE (Dec 2): RELEASE "pulled" 836, the landing 877 ON "road" 875; his still out/test/legday_revoice_rd19_
      drop_877_zones.png (the landing frame, the five red and tipping, the near anvils in).
    THE CHIPS: release(..., chip=list(LC.CHIPPED)): the frozen draw (10 of 12 chip, 3 and 4 stay whole); the dusk
      set that "came back up" is chipped the same way (legday_common THE CHIPPED ANVILS). Do not change it.
    THE RE-VOICE (Dec 2): every key of this shot is relative to C.release_frame() (the lead's RELEASE, now "pulled"
      836) and the patrol clock (from 424): nothing here had to move for the drop. Changed: the drops' spin phase
      follows rd20's new words (RD20_FACE), and their bob and spin are keyed to rd21's end (was kill + 320, past the
      film's end now).
    THE REVIEW (Dec 2), three minors on this shot, each checked:
      - the kill came 3 frames before the landing (CONFIRMED: crush_patrol's default at="head" keys it when each anvil
        passes the head, red on 874 with the near anvils still a block above; the game deals the damage on landing,
        FallingBlockEntity.causeFallDamage, crushed_by's own docstring). FIXED: at="land": red ON 877 (inside "road"),
        the poofs 901 (15 frames before the cut; rd20's smoke on 917 is 16 frames old, was 19).
      - "road" (874.8-890.8) on the dying heads (CONFIRMED, legday_geo): ACCEPTED, see RD19_CAM; with the kill on the
        landing the bodies reach the band about 3 frames later: about 886-890 under the word, was 882-890.
      - the snap on "pulled" half under the Reels top icons (CONFIRMED, as listed before): ACCEPTED, see RD19_CAM.
    NOW: RD19_CAM LOCKED (handheld 0.002), 14 mm f/5.6 at knee height beside the strip, 2.4 blocks short of the
      captain's death, looking north along the wall's foot and up at 23.5 degrees (see RD19_CAM for the scouting);
      focus on the captain's head. C.march_patrol("rd19") (the clock: the captain at y 54.0 on 822, 52.9 on "pulled"
      836, 49.62 on the landing 877, tools.legday_state: he now walks to the landing, 49.86 with the old kill on
      874; the drops 1.02 / 1.04 from his feet), all five on the strip in a clean file walking at the lens under the
      planks.
      On C.release_frame() ("pulled" 836) the row retracts (C.row.retract) and the day set is released
      (fixtures.release, chip=list(CHIPPED): they hang 2.4 frames, then drop); the captain's eyes go up to the anvil
      over him from 837 (5 frames; the pillager's head stops at 40 degrees up: his banner tips back with it). The
      anvils come down the face as one dark line over the file ("fell" 867) and land on 877 (ON "road" 875), the
      near ones slamming in from the top of the frame: illagers.crush_patrol (at="land", knockback False) kills all
      five on the landing (877, as the game deals the damage), red, each tips over to its left = EAST = toward the
      lens's side; the poofs 24 frames later (901, rising and thinning to the cut) and the
      captain's bottle and banner on bottle_spot / banner_spot, 2-3 blocks in front of the lens (small at 14 mm:
      rd20 is their close-up) (C.memo["rd_drops"]), their spin phased for rd20 (RD20_FACE); held to 916 (landing +
      39, as before: 1210 -> 1249). Heroes: the captain, the file. Lights gold near (0, 50, 4).
    MEASURED (tools.legday_geo on the re-timed build): on 822 the captain's face 28 px at x 47 %; on "pulled" 836 33
      px, x 45 %, eyes y 56 %, the four behind him 25-15 px in a line to x 55 %; on 862 (falling) 50 px at x 36 %; on
      the impact 877 66 px, red, tipping toward the lens's side (head box x 37-58 %) (the am_michael shot: 33 / 55 /
      65 px on "back" / 1200 / 1210: the same picture on the new frames). The planks snap in at the top of the frame
      on 836-838 (y 0-20 %, partly under the Reels top icons); with the planks in, the row of anvils shows as a
      dark strip at the frame's top beside them from 838 (the hang) and slides down the face, still mostly under
      the Reels icons until about 856 (y 0-33 % on 856), a blurred dark line over the file on "fell" 867, the near
      ones slamming in 872-876; THE FIX PASS: the five red from 877, the landing (the near anvil on the cobblestones
      at the captain's feet, the captain upright at x 14-35 %), tipping from there: the heads above the caption band
      to 884 (the captain y 46-61 %), the followers' heads entering it from 886, all five in it 888-891 (the captain
      y 54-67 % on 888) while "road" is up to 890.8 (legday_geo 874-891); the poofs 901.
      palette_check rd19@879 (the fix pass): all ok (the captain x 31-48 %, y 42-48 %: two frames into his tip,
      100 % inside).
      Stills (540x960, 16 samples, zones): out/test/legday_rdfx_rd19_drop_877_zones.png (the landing: all five red,
      the near anvils down), out/test/legday_rdfx_rd19_drop_886_zones.png (the captain tipping toward the lens
      across the caption band, the accepted overlap), out/test/legday_pal_rd19_drop_879.png (two frames after the
      landing: all five red, blurred, tipping toward the lens's side); from the re-time (unchanged before 877):
      out/test/legday_rdrv_rd19_drop_837_zones.png (the planks snapping in at the top, the captain's head and banner
      tipping up), _867_zones.png ("fell": the anvils a dark blurred line down the face over the file). Motion: the
      preview frames 822-916 (EVERY frame since the fix pass: the landing and the red on 877, the poofs from 901).
    """
    f0, f1 = s.frame_start, s.frame_end
    f_back = C.release_frame()
    C.row.retract(f_back)
    drops = fixtures.release(C.anvils, f_back, world=C.v, chip=list(LC.CHIPPED))
    land = int(drops[0]["frame_land"])
    C.memo["rd_falls"] = drops                    # (tools.legday_state reads which anvils chipped)
    pat = C.march_patrol("rd19")
    start = C.patrol_clock()["start"]
    cam = RD19_CAM["pos"]
    # "the captain tips its head up" (the story): on the planks' snap his eyes go up to the anvil over him (the
    # pillager's head stops at 40 degrees up) and stay there until it lands
    cap = pat[0]
    above = cap.pos_at(f_back + 3)
    cap.look_at(f_back + 1, (above.x, above.y - 1.0, 18.0), ease=5)
    # the kill ON THE LANDING (at="land": FallingBlockEntity.causeFallDamage, when the game deals the damage), not
    # as the anvil passes the head (the engine's default, 3 frames early: the review, Dec 2)
    res = illagers.crush_patrol(pat, drops, at="land", camera=s, stage=st, knockback=False, village=C.v,
                                spots=[C.P("bottle_spot"), C.P("banner_spot")], face=cam)
    C.memo["rd_drops"] = list(res.get(pat[0].name, {}).get("items", []))
    # the drops spin as the game spins them (a radian a second): choose their phase so that each shows rd20's lens
    # its broad side at the moment its word needs it (the banner face-on between "banner" and the push's end, the
    # bottle just after "bottle"); without it the banner was edge-on ON "banner" (the lead's scout of the stub)
    kill = res[pat[0].name]["frame"] if pat[0].name in res else None
    for it in C.memo["rd_drops"]:
        word, off = RD20_FACE["banner" if "banner" in it.name else "bottle"]
        f_face = C.T["rd20_banner"].at(word) + off
        it.face(f_face, _rd20_cam_at(C, f_face))
        it.animate(kill, C.T["rd21_still"].frame_end + 1)      # (they lie there through rd21; was kill + 320)
    C.memo["rd_crush"] = dict(land=land, struck=sorted(res), start=start)
    st.use(s, *pat)
    C.cam(s, None, focus=cap.head, handheld=0.002, **RD19_CAM)
    st.hero(s, "captain", pat[0])
    C.lights(s, "gold", near=(0.0, 50.0, 4.0), radius=14.0)


def _rd20_cam_at(C, f):
    """Where RD20_CAM's lens is on frame f (C.cam's move from pos to pos1 over rd20_banner, RD20_EASE: engine.shots
    _u, the span to frame_end + 1)."""
    r = C.T["rd20_banner"]
    u = min(1.0, max(0.0, (f - r.frame_start) / float(r.frame_end + 1 - r.frame_start)))
    e = u if RD20_EASE == "linear" else 1.0 - (1.0 - u) * (1.0 - u)
    a, b = RD20_CAM["pos"], RD20_CAM["pos1"]
    return tuple(a[i] + (b[i] - a[i]) * e for i in range(3))


def _drops(st, s, C, tag):
    """The banner and the bottle on their spots in shot s: rd19's drops (C.memo["rd_drops"]), or, when rd19 did not
    build them, a fresh pair (illagers.add_dropped_banner / _bottle) placed and turning."""
    items = C.memo.get("rd_drops") or []
    if items:
        st.use(s, *items)
        return items
    ban = illagers.add_dropped_banner(st, name="ominous_banner_%s" % tag, shot=s)
    bot = illagers.add_dropped_bottle(st, name="ominous_bottle_%s" % tag, shot=s)
    for it, where in ((ban, "banner_spot"), (bot, "bottle_spot")):
        it.place(s.frame_start, C.P(where))
        it.animate(s.frame_start, s.frame_end + 1)
    return [ban, bot]


def rd20_banner(st, s, C, nar):
    """BEAT 20  "That left a banner and a bottle."   frames 917-958 (42 f, 1.75 s; was 1250-1306, 57 f), sky gold.
    Words: That 919, left 922, a 927, banner 928, and 937, a 940, bottle 941. (Spoken at 0.9: the review measured
    it the fastest line of the film, 5.4 syllables a second, on the hardest picture: the bottle.)

    STORY: About 2.5 s. The smoke thins over a silent road: twelve anvils stand in a line on the cobblestones, most
    of them chipped, and between two of them the ominous banner and one ominous bottle turn slowly side by side as
    dropped items. No crossbows, no other drops. Slow push in until the pair fills the middle of the frame.
    Cast: none. Effects: twelve anvils as blocks, most in the chipped variant; ominous banner as a turning dropped
    item; ominous bottle as a turning dropped item; thinning smoke.

    MUST BE SEEN, ON WHICH WORD
      frame 917       the last of the smoke thinning (rd19's poofs: no time jump), the anvils on the strip, moving in
      "banner" 928    the ominous banner turning, readable
      "bottle" 941 .. 958   the push ends with the banner and the bottle TOGETHER filling the middle third of the
                      frame (the bottle must be recognised: "a small thing is seen only if it is what is in focus")
      no crossbows, no other drops (plain pillagers killed by an anvil drop nothing: illagers does it)
    SHARED: banner_spot / bottle_spot (rd19's drops: C.memo["rd_drops"]).
    NEIGHBOURS: before, rd19_drop; after, rd21_still (Steve among the anvils).
    RISKS (story): "the ominous bottle is a small dropped item and must be recognised. End the push-in with banner and
      bottle together filling the middle third of the frame. Fallback if it still does not read: change the line to
      They left a banner on the road (same word count) and leave the bottle in the picture" (the line is committed:
      only the picture can carry it now).
    MEASURED (the set builder, out/test/legday_set_b20_drops_a / _b[_zones].png): the push in, 35 mm: _a the twelve
      anvils on the cobblestones, _b the banner and the bottle side by side filling the middle; palette passes.
    THE LEAD'S SCOUT of the stub (am_michael's film, the push's end): the banner and the bottle side by side
      filling the middle (x 25-75 %, y 33-55 %), the chipped anvils behind them: it reads.
    THE RE-VOICE (Dec 2): 42 frames (was 57). The old phases (banner + 21, bottle + 8) both fell on 949, the banner
      broad side only 9 frames before the end; now each is half-way between its word and the end (RD20_FACE). The push
      is the same move over 42 frames (36 % faster: 2.9 blocks/s on the first frame, was 2.1); kept, since its two
      ends are the approved frames (the twelve anvils at the start, the pair filling the middle at the end); judged
      on the motion preview.
    THE REVIEW (Dec 2, minor, confirmed): the story's "slow push in" had become a lunge on the cut (the pair 1.4x in
      the first 10 frames; a frame-difference median of 14.7 per 2-frame step against rd16's 6.3 per frame). FIXED:
      RD20_EASE "linear", a constant 1.45 blocks/s (half the old first-frame speed, under am_michael's 2.1), both ends
      unchanged; _rd20_cam_at mirrors the ease, so RD20_FACE's phases follow the lens. With rd19's kill on the landing
      (877) the poofs come 3 frames later, so rd19's smoke on 917 is 16 frames old (was 19): denser on the first
      frames, above and over the drops, thinning by "banner".
    NOW: RD20_CAM (the lead's: the set's b20 re-aimed on the drop spots), 35 mm f/2.8, a LINEAR push in from (3.7,
      45.3, 0.6) to (2.75, 47.65, 0.42) (1.45 blocks/s, moving on 917), focus between the two. rd19's drops
      (C.memo["rd_drops"], no time jump: rd19's poofs still drifting on 917). The drops turn as the game turns them
      (a radian a second);
      rd19 sets their phase (RD20_FACE) so that the banner shows the lens its broad side 15 frames after "banner"
      (943: 36 degrees off on the word itself and at the push's end, 81 % of its width) and the bottle 8 frames after
      "bottle" (949: about 20 degrees off on the word and at the end). Heroes: the banner and the bottle. Lights gold
      near (1, 51).
    MEASURED (the fix pass): palette_check rd20@955: all ok (the pair x 27-70 %, y 42-61 %, 100 % inside). Stills:
      out/test/legday_rdfx_rd20_banner_917_zones.png (the first frame: the poofs' smoke thick over the twelve anvils,
      the banner edge-on), _929_zones.png (on "banner": the smoke above, the banner's illager face readable at x
      37-45 %, the bottle beside it), _941_zones.png (on "bottle": the bottle face-on, the banner beside it), out/test/
      legday_pal_rd20_banner_955.png (near the end: the pair side by side in the middle, the chipped anvils behind).
      Motion: the preview frames 917-958 (every frame): a steady push; the lens closes on the pair 4.90 -> 4.30 blocks
      in the first 10 frames (1.14x; ease_out had 4.90 -> 3.84, 1.28x) and keeps moving to the cut (the last 10
      frames 3.04 -> 2.45). A frame-difference scan of the previews still gives a median 14.0 per 2-frame step (the
      review: 14.7): it is carried by the defocused grass sliding and the smoke, not by the push's speed.
    """
    items = _drops(st, s, C, "rd20")
    C.cam(s, None, focus=(1.45, 49.65, 0.3), ease=RD20_EASE, **RD20_CAM)
    st.hero(s, "banner and bottle", *[getattr(it, "sprite", it) for it in items])     # their drawn meshes
    C.lights(s, "gold", near=(1.0, 51.0, 1.0), radius=10.0)


def rd21_still(st, s, C, nar):
    """BEAT 21  "Steve still says redstone is cheating."   frames 959-1010 (52 f, 2.17 s; was 1307-1372, 66 f), sky
    gold. Words: Steve 961, still 967, says 972, redstone 976, is 985, cheating 988. The pause after it (0.7 s) and
    the DIP to black into cl22 (fading out from 1008: nothing important on 1008-1010) carry the day to dusk.

    STORY: About 2.2 s. Tall frame from the road: Steve walks out and stops among the anvils in the foreground, two
    blocks short of the banner and bottle so he does not collect them. High above him on the wall top, small against
    the sky, the narrator stands by the lever with his redstone torch. Steve looks up at him and holds it for a beat,
    then turns his head away, to the anvils and then to the stairs.
    Cast: Steve, Narrator (Efe, slim-arm model). Effects: anvils as blocks on the cobblestones; banner and bottle as
    dropped items at the frame edge, out of his reach; redstone torch held and glowing; lever.

    MUST BE SEEN, ON WHICH WORD
      frame 959       Steve walking out among the anvils (a twin, pre-rolled if he must be moving)
      "still" 967 .. "says" 972   he stops at steve_among_anvils (two blocks short of the drops) and looks UP at the
                      narrator high on the wall top (at its front corner, so he is seen from below: RD21_NARRATOR)
      "cheating" 988  he turns his head away, to the anvils and then to the stairs: the same turn as sq10's "He said
                      that's cheating" (the story's rhyme)
      the drops       at the frame's edge, out of his reach
    SHARED: steve_among_anvils, banner_spot / bottle_spot (rd19's drops); narrator_edge is NOT used since the fix
      pass (RD21_NARRATOR, 0.5 north-east of it; reported to the lead).
    NEIGHBOURS: before, rd20_banner; after, cl22_dusk (the climb at dusk, after the dip).
    RISKS (story): "an attitude, not an action. It reads through the look up at the narrator and the head turning
      away, the same turn as He said that's cheating. Fallback: have Steve walk out of the frame with his back to the
      wall exactly as he walked away from the piston."
    FALLBACK CHOSEN (the set builder, measured): the narrator stands at the wall top's north-east FRONT corner
      (narrator_edge), not at the lever's own spot: seen from the road the edge hides anyone 0.7 further back. The
      retracted planks hide a figure further south from below.
    MEASURED (the set builder, out/test/legday_set_b21_cheating[_zones].png): low 16 mm three blocks from Steve among
      the anvils, up the face: Steve looking up (face 56 %), the wall face, the narrator TINY at the top's NE corner;
      the drops below the frame. THE LEAD: in that still Steve is seen from behind (his face away, up the wall): his
      look up and his head turning away must show his face (cheat the camera round to his side, C.to_lens).
      tools.legday_geo on the stub (am_michael's film): Steve's eyes x 7 % (the left edge), 130 degrees off the lens
      (from behind), face 84 px; the narrator's face 10 px at x 64 %, y 31 % (a figure, as the story says "small
      against the sky", but no face).
      THE WORLD: the landed anvils are in the World (z 1 on the strip from C.stand): Steve's z is given (0.0).
    THE RE-VOICE (Dec 2): 52 frames (was 66); "still" -> "cheating" 21 frames (was 28). The walk is computed back
      from "still" (1.70 blocks, was 2.06); the old focus racks overlapped (the second, cheating - 9 = 979, began
      before the first, still + 2 for 0.5 s, had ended on 981): now 967-976 and 982-991; the look up starts 2 frames
      earlier (still - 4) so it is held 12 frames before the head drops.
    THE REVIEW (Dec 2, MAJOR, confirmed): the narrator Steve looks up at did not read: at narrator_edge (-1.25, 60.5)
      the wall's top edge runs up the frame through his image, so it hid him to the chest (legday_geo --through: his
      shins and hips "before it: stone_bricks"), and the end of the plank row sat on his head (z 20.0 "before it:
      wall_row_oak_planks_11"): a head-and-shoulders speck half against the wall and the planks; the focus racks to
      him (967-976, back 982-991) softened the hero for him. FIXED in this file: (1) he stands at the wall top's very
      corner, RD21_NARRATOR (-1.05, 60.95), 0.05 inside both edges: from the shins up the whole figure has nothing in
      front of it and only sky behind it (legday_geo --through 959-1007), clear of the plank row's end; (2) no focus
      rack: the focus stays on Steve (the narrator 26 blocks away is soft by under a pixel at f/4). NOT FIXED (a
      limit of the geometry, for the lead): his size, face 13 px: from the road, with Steve in the frame and his
      head out of the caption band, the narrator 18 blocks up cannot be bigger than about 13-18 px (the scouting
      under RD21_CAM); a bigger narrator needs another shot design (a reverse from the wall top), which needs a cut.
      DECIDED BY THE LEAD (Dec 3): ACCEPTED as the story's own picture ("High above him on the wall top, SMALL
      AGAINST THE SKY, the narrator stands by the lever"): a whole figure against clear sky, his torch swinging twice;
      no cut is added (the narrator's face is big in tp18, and Steve's turn to the lens carries the line).
      The set's narrator_edge anchor was moved to RD21_NARRATOR (one name, one point). THE PREVIEW REVIEW (Dec 3):
      "big in tp24" was not true (his face there is 36-42 px at 540, eyes in the top third) and is dropped from this
      reasoning; after tp18 (now 95-105 px, from the west) his face is never bigger than tp24's. The acceptance
      stands on the story's "small against the sky" and Steve's turn.
    NOW: RD21_CAM, 24 mm f/4 low (0.22) 3.4 blocks south-south-east of steve_among_anvils, looking up the face at 26
      degrees, a slow push in. steve_rd2 (a twin not in rd20) walks in from the lens's left at walking speed from
      959 (placed at speed) and lets go of the key so that he stands at steve_among_anvils (z 0: the road beside the
      strip) on "still" 967 (2.35 from the banner: legday_state measures 2.35 or more all shot). From 963 he looks
      up at the narrator (over 8 frames; his head stops at 35 degrees up: the wall top) and holds it, his back to the
      lens, the narrator above him in the frame, the focus on Steve throughout. On "cheating": his head drops to the
      anvil beside him
      (983-988), then he turns round to the stair (989-998, body and head: engine.players face / look_at) and his face
      comes to the lens (the rhyme of sq10's turn away), held to the end; nothing new from 998 (the dip fades from
      1008). efe_rd at the wall top's corner (RD21_NARRATOR), a whole small figure against the sky, his redstone torch
      in his LEFT hand (the lens's side: it stands against the sky), tracks Steve with his head and swings his torch
      hand on "still" + 3 (970) and on "redstone" + 1 (977) (a player's arm swing: he reads by moving). The drops on
      their spots at the frame's bottom right.
      Heroes: Steve, the narrator. Lights gold near (0, 50, 8), radius 16.
    MEASURED (tools.legday_geo on the re-timed build): on 959 Steve enters at the left edge (eyes x -14 %, head box x
      -38..7 %, 2.6 blocks from the lens); on "still" 967 eyes x 29 %, y 52 %, 97 px, 152 degrees off (looking up);
      975 / 983 x 35 %, y 54 %, 91 px, 161 degrees off (his back: the look reads by his head tipping toward the
      narrator above him); 1000 / 1007 x 35 %, y 54 %, 92 px, 42 degrees off (his face, three-quarter, nose up), head
      box y 48-62 % (the re-time; Steve is unchanged by the fix pass: 967 x 29 %, 97 px; 975 / 983 x 35 %, 91 px; 1000
      / 1007 42 degrees off). THE FIX PASS: the narrator at x 62.5-63 %, eyes y 23 %, face 13 px all shot, 2 degrees
      or less off the lens, the whole figure from y about 22 % (the top of his head) to 26 % (his shins) against the
      sky, the plank row's end above and to his left, apart. LIMIT (reported): from any road camera with Steve in the
      frame the narrator 18 blocks up stays this small (scouted 22 / 24 / 28 / 30 / 35 mm: 11-18 px, the closer ones
      put Steve's head in the caption band). palette_check rd21@978 (the fix pass): all ok (Steve x 23-44 %, y 48-59
      %; the narrator x 62-63 %, y 22-23 %; 100 % inside). Stills: out/test/legday_rdfx_rd21_still_970_zones.png (his
      torch swing on "still" + 3: the whole figure at the corner against the sky, Steve looking up at him),
      _975_zones.png (the look up held), out/test/legday_rdrv_rd21_still_1000_zones.png (the re-time: turned, his
      face three-quarter to the lens). Motion: the preview frames 959-1010 (every frame).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve", "rd2")
    # the narrator's torch in his LEFT hand: facing Steve (south) his left side is the lens's side, so the glowing
    # torch stands against the sky instead of behind his body
    efe = C.narrator("rd", hand="left")
    b = C.P("steve_among_anvils")                 # (1.45, 46.9): 2.35 short of the banner; z 0 (the World has the
    b = (b[0], b[1], 0.0)                         # landed anvils on the strip, not here: x 1.45 is the road beside it)
    still, cheat = C.at(s, "still"), C.at(s, "cheating")
    # he walks out from the south (from the lens's left, at walking speed on the first frame: a twin not in rd20)
    # and lets go of the key so that he stands on "still"
    run = 0.21585 * (still - f0) / 1.2 + 0.2596   # walk 4.317 blocks/s, the slide after the key (engine.players)
    a = (b[0] - 0.15, b[1] - run, 0.0)
    steve.place(f0, a, LC.yaw_to(a, b))
    C.put(efe, f0, RD21_NARRATOR, toward=b)
    efe.look_at(f0, steve.eye_point(f0), ease=0)
    steve.look_at(f0, (b[0] - 0.2, b[1] + 6.0, 1.3), ease=0)          # where he walks: the anvils ahead
    steve.walk(f0, [a, b], ramp=(False, True))
    # on "still" he looks up at the narrator (the head stops at 35 degrees up: the wall top) and holds it.
    # RE-VOICED: from 4 frames before "still" (was 2), as he arrives: "still" -> "cheating" is 21 frames (was 28),
    # and the look must be held a beat before the head drops (12 frames)
    steve.look_at(still - 4, efe.eye_point(still), ease=8)
    # on "cheating" he turns away: the head down to the anvil beside him, then the body round to the stairs (his
    # face comes round to the lens: the same turn away as sq10's "He said that's cheating")
    anvil = (0.5, b[1] + 0.3, 0.6)
    steve.look_at(cheat - 5, anvil, ease=5)
    stair = (-0.5, 37.5, 9.0)                    # the stair he carries them back up (step 10 at y 37, z 10)
    steve.face(cheat + 1, stair, ease=9)
    steve.look_at(cheat + 1, stair, ease=9)
    efe.track(f0 + 1, f1, steve, step=4, ease=4)
    # from the road he can only be small (18 blocks up, under the end of the plank row): he reads by moving. When
    # Steve looks up he swings his torch hand at him (a player's arm swing: the game's "use"), and again on "redstone"
    efe.attack(still + 3, hand="left")
    efe.attack(C.at(s, "redstone") + 1, hand="left")
    items = _drops(st, s, C, "rd21")
    st.use(s, steve, efe)
    C.cam(s, None, focus=steve.head, **RD21_CAM)
    # NO focus rack (the review, Dec 2: a rack to a figure this small read as a soft hero and nothing gained): the
    # focus stays on Steve; at 24 mm f/4 focused 3.5 blocks away the narrator, 26 away, is blurred by under a pixel
    # at 540x960 (circle of confusion f^2 / (N s) * (1 - s / d) = 0.034 mm on the 36 mm sensor height: 0.9 px)
    st.hero(s, "steve", steve)
    st.hero(s, "efe", efe)
    C.lights(s, "gold", near=(0.0, 50.0, 8.0), radius=16.0)
    del items
