"""Lava Chicken, sequence FARM: the village's wheat farm and the player-built barn at dawn, the crane down through the
ground into the basement, the coop, the tube. Beats 1-5a (shots fa01_born, fa02_barn, fa02_farmer, fa03_under,
fa04_mom, fa05_tube), sky "dawn" (fa03 changes to "under" ON "Technically": films/lavachicken.py SKY_CHANGE). One
function per shot; the contract is in films/lavachicken_common.py (tags "fa...", C.actor, C.cam, C.lights, st.use /
st.hero, C.slot).

STATUS: SHOT by the farm director (Dec 3), from the lead's stubs; FIX PASS after the review (Dec 3: fa02_farmer's face
fill, his seeds in the game's item pose and no body turn; Mom's glance at the lens in fa04; fa05 reframed over cover
blocks of this file, gone since the lead's final pass: engine/chickenfarm.py keeps those cells solid); FINAL PASS
after the second review (Dec 3: fa05's hopper fill "fa_hop", two chicks turn in fa03's end hold, Mom's head at the
game's turn speed, the farmer's idle arm bob); THE LEAD'S FINAL PASS (Dec 3: the engine's west cut, fa05's lower end
aim and fill in the section's plane, Mom on the lens to the cut in fa04, a third chick's turn in fa03's tail); TAKE 8
(Dec 4, the lead: the client's new line in beat 3, "Okay, I was born under the farm.", 0.44 s longer: fa03's cut 133 ->
131, its sky change 168 -> 175, fa02_farmer's end 132 -> 130; NO code of this file changed, everything moved with its
keys: fa02_farmer and fa03_under, TAKE 8). Each shot's docstring keeps the
story's picture, the words and frames, the MUSTs, the shared things and the stub's history, and ends with NOW (what it
does) and MEASURED
(geometry from tools/lavachicken_farm_probe, stills at 540x960 / 16 spp with zones, tools/lavachicken_palette, the
motion preview out/test/lavachicken_farm_motion.mp4). The sequence now:
  fa01  the set's hook push west through the ripe ears, rising half a block: the barn's door clears the ears by "farm"
  fa02_barn   the ears sharp on "Wheat", a small truck west and up, the rack lands on the open door ON "barn"
  fa02_farmer the bearded farmer walks straight at a 65 mm lens down the strip (pre-rolled), the seeds held in the
        game's item pose, his face lit by a fill of this file; stops, turns his head to the barn door on "morning"
        and holds it, body square to the lens, his arms in the game's idle bob
  fa03  the crane at 28 mm (the lead's), the window's tunnel lit by a fill of this file (no more black band); Gary
        and the narrator turn on the spot in the slot as the crane lands
  fa04  the coop with a slow push; Mom in profile on "Mom", then looks at the lens at the game's head speed (the white
        hen glances first) and back to profile before "eggs"; the egg (seed 55) pops pale and square to the lens in
        front of her white flank on "eggs", a coop fill and a rack to it
  fa05  the tube: a 35 mm tilt from the barn's west wall down the hopper column, landing ON "machine" with the lowest
        hopper and the lava through its gaps mid-frame, over the section's stone (the engine keeps the two cells
        behind and under the dispenser solid since the lead's final pass: its back is never seen); the hoppers lit
        grey by a fill of this file in the section's plane
TOOLS: tools/lavachicken_farm_probe.py (geo per shot with overrides of this file's constants, the egg's track and a
  seed search, strips of frames, the band means of the crane).

THE PLACE (films/lavachicken_set.py: read THE BARN, THE EARTH, THE CRANE, b01-b05a): the farm's three southern rows
  of wheat (y -11, -10, -9) are ripe; the grass strip y -15..-12 between the wheat and the barn; the barn x -23..-17,
  y -24..-16 (walls z 0..3, the open door (-20, -16) in the north wall facing the wheat, the coop's fences along its
  west wall, the lantern on the coop's north post (-21, -17, 1), hay in the south-west corner, the open trapdoor
  (-18, -23, -1) over the ladder); house_g east of it; the oak at (-14, -17) was taken out. Under the one-block
  terrain the set put dirt (z -2, -3) and stone (z -4 .. -10) in x -23..-13, y -26..-13: its west face (x -23) and
  south face (y -26) are the clean SECTIONS the cutaway cameras see from the void beyond them. Cutaways: lc_crane
  (the grass over the crane's column and the window cells of the room's south wall), lc_west + cooker_west (the barn
  floor's edge over the tube, the soil beside the tube and behind the dispenser).
THE SKY "dawn" = the series' golden sun at azimuth 62, elevation 27 (compass bearing 28: north-north-east), played as
  MORNING (story risk 16). The barn's north wall and door are in full sun; house_g's shadow does not reach it.
LIGHT: C.lights(s, "farm") outside (the barn's lantern near the door), C.lights(s, "barn") inside and for the tube;
  FILLS "tube" (C.fill("tube", [s])) for fa05; the crane's "section" fill is the lead's (keyed by build()). This
  file's own fills (shadowless, hidden outside their shot): "fa_face" (fa02_farmer, his face from the lens's side),
  "fa_tunnel" (fa03, the window's tunnel, both skies), "fa_coop" (fa04, the bowls from the lens's side: the egg in
  Mom's shade) and "fa_hop" (fa05, the hopper column from the slot's mouth in the section's plane). (The set
  blocks "fa05_cover_*" of the fix pass are gone: engine/chickenfarm.py no longer cuts those cells.)
TAGS: farmer_fa (fa02_farmer), mom_fa (fa04, fa05) / brown_hen_fa (fa04; white_hen_fa is no longer used), me_fa / gary_fa / y1_fa / y2_fa (the
  chicks in the slot seen at the end of the crane, fa03). A new twin: fa2, fa3 ...
"""
import math

from engine import characters as CH
from films import lavachicken_common as LC

# ---------------------------------------------------------------------------------------------------------------
# this sequence's own cameras (the set's scouted ones: films/lavachicken_set.py CAMERAS; change them freely)
# ---------------------------------------------------------------------------------------------------------------
# beat 1: the set's b01 (low in the southern wheat row at its east end, pushing west along the strip) with a rise
# of FA01_RISE blocks over the push: the lens lifts out of the ears and the door clears them by "farm"
FA01_RISE = 0.5
FA01_CAM = dict(pos=(-12.45, -9.6, 2.05), target=(-21.0, -13.1, 1.35), pos1=(-13.45, -9.75, 2.05 + FA01_RISE),
                target1=(-21.0, -14.6, 1.2), lens=28.0, fstop=2.8, focus=(-19.5, -15.8, 1.0))
# beat 2a: the set's b02a (in the wheat's third row at the farm's west end, looking SSE across the two southern rows at
# the barn's door), with a small truck WEST (frame-right), in and up: the ears near the lens slide left and down off
# the door, which stands clear of them when the rack lands (alive from frame 1)
FA02_BARN_CAM = dict(pos=(-22.55, -9.35, 2.0), target=(-19.6, -15.5, 0.6), pos1=(-22.7, -9.45, 2.1),
                     target1=(-19.6, -15.5, 0.6), lens=35.0, fstop=2.0, focus=(-21.5, -10.5, 1.7),
                     focus1=(-19.5, -15.6, 1.1))
# beat 2b: west of the barn's north-west corner, looking east straight down the grass strip at chest height, a long
# lens; a slow push. He walks at the lens from the village and stops 2 blocks short of the barn's east end
FA02_FARMER_CAM = dict(pos=(-25.5, -14.02, 1.5), target=(-15.5, -14.17, 0.86), pos1=(-25.05, -14.03, 1.5),
                       target1=(-15.5, -14.17, 0.86), lens=65.0, fstop=2.8)
FA02_STOP = (-18.1, -14.15)       # where he stops (7.4 blocks from the lens's start)
FA02_WALK = 7.0                   # blocks walked (pre-rolled: he is walking on the shot's first frame)
FA02_WALK_START = 56              # the walk's first frame (hidden: he is in no shot before)
FA02_LOOK = 4                     # his head starts turning to the barn door this many frames before "morning"
FA02_DOOR = (-19.5, -15.6, 1.55)  # where he looks: the open door's upper half (level: his face stays up)
FA02_TURN = None                  # no body turn: a standing player's body follows his head only past its limit
#                                   (LivingEntity.tickHeadTurn); his 45-degree look holds to the cut, body square to the lens
FA02_FACE = dict(pos=(-23.0, -13.4, 2.2), size=(1.0, 1.0), normal=(4.9, -0.75, -0.6), watts=170.0,
                 color=(1.0, 0.95, 0.88))
#                                   a film-local shadowless area fill (C.fill "fa_face", this shot only) on the lens's
#                                   side, out of frame: the sun is behind him (NNE), his face had sky light only and the
#                                   beard merged with the hair; 150-200 W (600 W washes the face out, the shirt goes cyan)
FA02_BOB = 110                    # the game's idle arm bob (_bob: both arms' sideways channel) from this frame to the
#                                   cut: a standing player's arms are never dead still (AnimationUtils.bobArms)
FA03_CAM = "set:b03"
FA03_LENS = 28.0         # not the set's 24 mm: the grass edge leaves the top of a 28 mm frame 0.53 above the end (24 mm:
#                          0.1), and the window tunnel's west face (black under dawn, dim under 'under') is out of it
FA03_LAND = 4            # the crane is still easing down until this many frames AFTER "Technically": the sky changes
#                          in the last slow frames of the move, not in a dead-still hold (the checks: a held frame
#                          shows the switch's remaining step most), with the edge already out of frame
FA03_TUNNEL = dict(pos=(-20.0, -25.0, -2.8), watts=60.0, color=(1.0, 0.95, 0.88))
#                          the window's tunnel (lc_crane: x -22..-18, y -26..-24, z -4..-2) is see-through for the camera
#                          but still blocks light: its floor, walls and ceiling get none and rendered BLACK (the lower
#                          fifth of the mid-descent frames, then a band across the caption zone at the end). A shadowless
#                          point light inside it (C.fill "fa_tunnel", on for the whole shot in both skies: no step at
#                          the switch) lights them like the room beyond; the section face (normal -Y) is behind it
FA03_CHICKS = (("gary", 1), ("me", 2))   # animals idle seeds from "Technically" - 10 to the cut: a chick has no
#                          head and turns on the spot (take 8: Gary 172-181; the narrator's draw, 18 frames into its
#                          window = 183, no longer fits before the cut: not keyed; take 7: Gary 164-174, the narrator
#                          176-182): the end hold is never dead still
FA03_TAIL = ("y1", 185, 0.5, 8)   # the lead's final pass: the quiet tail (182-194 in take 7; 187-194 after the
#                          longer "Technically" of take 8, which sounds to 186: the turn shows 186-193; only the lava
#                          and the handheld moved): y1 (slab 2) turns 0.5 rad on the spot from 185 over 8 frames (a
#                          chick's look-around turn; an idle() window that late is too short to key anything)
# beat 4: the set's b04 (over the coop's east fence, 30 degrees down at Mom in profile) with a slow push along its axis
FA04_CAM = dict(pos=(-20.25, -19.0, 2.15), target=(-21.45, -17.55, 0.05), pos1=(-20.37, -18.86, 1.95),
                target1=(-21.45, -17.55, 0.05), lens=32.0, fstop=2.4)
FA04_MOM_YAW = 2.356              # Mom faces north-east: her profile to the lens
FA04_EGG_SEED = 55                # Cooker.lay's seed: the toss and the spin's phase (searched with
#                                   tools/lavachicken_farm_probe eggseed: clear of Mom, its flat side square to the lens)
FA04_IDLE = (None, 10)            # animals idle seeds: Mom (None: no idle: her glance below), the hen in the back
#                                   bowl (10: out 198-202, back 227-231, 30 degrees; seed 8 turned out with Mom's glance
#                                   and back with her return). The back bowl's hen is the BROWN hen since the preview
#                                   review (see fa04_mom): the front bowl (hen_brown, the lower-left corner) is empty
FA04_LENS = (-20.3, -18.93, 2.05)  # where Mom looks (the lens, mid-push): LookAtPlayerGoal, the camera as the player
FA04_GLANCE = (("lives", 2), None)   # Mom's head to the lens from "lives" + 2 (ease FA04_GLANCE_EASE: out 205-218)
#                                   and ON THE LENS TO THE CUT (the lead's final pass: the game's LookAtPlayerGoal holds a
#                                   look 40-80 ticks, 2-4 s; laying is no goal and does not end it: 205-266 is 2.5 s). Until
#                                   then she turned back to profile on "job" (234-247), a 1.2 s hold the game cannot give.
#                                   (w, d) as the second entry turns her back from that word + d
FA04_GLANCE_EASE = 13             # frames per head turn: 75 degrees with a smoothstep peak of 8.7 degrees a frame, the
#                                   game's LookControl limit (getHeadRotSpeed 10 degrees a tick = 8.3 a frame; ease 8
#                                   peaked at 13.3, faster than the white hen's idle beside her)
FA04_FILL = dict(pos=(-20.95, -18.3, 0.85), watts=110.0, color=(1.0, 0.97, 0.92))
#                                   a film-local shadowless fill on the bowls from the lens's side (C.fill "fa_coop", this
#                                   shot only): the egg pops on Mom's south side, in her own shade, and read brown-olive
FA04_EGG_FOCUS = (-21.3, -17.7, 0.6)   # the rack's end: the egg's path over the bowl (Mom's flank, the same depth)
FA04_RACK_LAND = 1                # the rack lands this many frames after "eggs" (the egg is clear of Mom from then)
# beat 5a: from the void west of the earth's section (see lc_west + cooker_west), a tilt down from the barn's west
# wall, its floor edge and Mom's bowl, along the column of hoppers, ending (C.window, on "machine") with the lowest
# hopper and the lava through its gaps mid-frame over the section's stone (engine/chickenfarm.py keeps the two cells
# behind and under the dispenser solid since the lead's final pass: its back is never bared)
FA05_CAM = dict(pos=(-28.0, -17.5, -1.2), target=(-22.0, -17.5, -0.6), pos1=(-28.0, -17.5, -1.2),
                target1=(-22.0, -17.5, -2.55), lens=35.0, fstop=4.0, focus=(-22.0, -17.5, -1.5),
                see=("lc_west", "cooker_west"))
FA05_END = "machine"              # the tilt arrives on this word (then the handheld holds it to the cut)
FA05_HOP = dict(pos=(-23.03, -17.5, -1.8), size=(0.75, 2.2), normal=(1.0, 0.0, 0.0), watts=32.0,
                color=(1.0, 0.97, 0.92))
#                                   a film-local shadowless area fill (C.fill "fa_hop", this shot only) in the section's
#                                   plane at the slot's mouth (0.03 west of it, narrower than the 1-block slot), facing
#                                   east onto the hopper column: under "tube" alone the hoppers rendered near-black (mean
#                                   grey 35 against the dirt's 101) and the lowest read as a black box with two orange
#                                   'eyes'. Not inside the slot cell (it lit only the slot's walls). The lead's final
#                                   pass: at x -23.4 (0.4 in front of the section, 0.8 wide, 25 W) it also lit the
#                                   section's dirt face beside the slot (a strip 15 % brighter than the rest); in the
#                                   section's plane that face gets it edge-on (none). 14 W (scaled for the shorter way)
#                                   left the column darker than before (mean grey 38 against 51 on 297), 24 W matched
#                                   it, 32 W reads as grey metal (column 50-76 across its width, the old 46-69)


def _bob(p, f0, f1, seed=0):
    """The game's idle arm bob (AnimationUtils.bobModelPart: zRot +-(cos(age * 0.09) * 0.05 + 0.05)) on both arms'
    sideways channel only (rot 1), which nothing else of this sequence keys (the walk and the item pose key rot 0):
    the arms are never dead still, as in the game. As films/lavachicken_room.py _bob (engine/characters.py idle())."""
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


def fa01_born(st, s, C, nar):
    """BEAT 1  "I was born on a farm."   frames 1-43 (43 f, 1.79 s), sky dawn. The film's FIRST shot (never a
    see-through cutaway here: Stage.see_through re-keys on the film's first frame).
    Words: I 8, was 10, born 13, on 19, a 21, farm 23 (take 7, Dec 4: the whole opening b01-b03b is ONE phrase of the
    voice at speed 0.85, films/lavachicken.py NARRATION; take 6: on 20, a 22, farm 24). The pause after it is 0.57 s
    (b02a starts where take 6's did: the cut 44 stays).

    STORY: HOOK, about 2.0 s. Sunrise (the golden sky: sun azimuth 62, i.e. compass bearing 28, NNE, elevation 27).
    The camera low in the southernmost row of the village farm's ripe wheat at its EAST end, the lens just above the
    ears (28 mm f/2.8), pushing slowly WEST along the grass strip between the wheat and the barn: soft golden wheat
    heads along the right edge and across the bottom third (the caption sits on them), the player-built barn's north
    wall on the left, sharp, its open door with a lantern glowing inside at 40-55 % of the height, the roof ridge at
    about 25 %; the crop's long morning shadows fall across the strip toward frame-left. Nothing hints at the
    basement. On 'farm' the push clears the last ears and the door stands left of centre. Nobody in shot: the film
    opens as the postcard the narrator believes in.
    Cast: none. Effects: the village's vanilla wheat farm (ripe), the barn, door open, a lantern inside, slow push
    through the crop, shallow depth of field.

    MUST BE SEEN, ON WHICH WORD
      frame 1         already moving (the push at speed: C.cam's ease_out)
      "farm" 23       the push clears the last ears; the barn door left of centre, in the safe area (x 8-82 %, y
                      14-60 %); nothing of the basement
    SHARED: none (the camera is this sequence's). NEIGHBOURS: after, fa02_barn (the reverse angle: from the barn's
      north-west, across the wheat).
    MEASURED (the set builder's still out/test/lavachicken_set_b01_hook.png, _zones): ripe ears fill the bottom third,
      the sunlit barn wall recedes on the left, the door at x 19 / y 52 with sky above. The end aim is bearing 237,
      not the story's 270: the door is 29 degrees off that bearing from anywhere in the wheat. The sun is behind-right
      of the lens, 130-150 degrees off it (CONTRACT asks 60-120: the price of a door that faces the sun). The lantern
      does NOT read as a glow through the door at this angle (the open panel and the jamb): a known gap.
    THE STUB: the set's b01 as it is: in the preview the door stayed half behind the ears to the end (its lower half
      under the ears' tops at y 47-52 % from 18 to 43: out/test/lavachicken_fa_prev_fa01.png), so "the push clears
      the last ears" did not happen.
    NOW: FA01_CAM = the set's b01 (28 mm f/2.8, the 1-block push west with the aim swinging 5 degrees south) plus a
      rise of FA01_RISE 0.5 block over the push: the lens lifts out of the crop, the near ears sink in the frame
      faster than the far door (parallax), and by "farm" the door, the strip's grass and the sunlit wall stand clear
      over the ears, which keep the bottom third (the caption sits on them). C.cam's ease_out: at speed on frame 1.
      Focus on the door; nobody; hero the barn door (C.part); LIGHTS "farm". (Rise 0.3 tried: the door's lower half
      still behind the ears on 24: out/test/lavachicken_fa_rise_sheet.png.)
    MEASURED (Dec 3, 540x960 / 16 spp: out/test/lavachicken_fa_fa01_born_24.png, _zones): on 24 (take 6's "farm";
      take 7's starts one frame sooner, 23, the camera unchanged and already clear of the ears from about 14) the door,
      the sunlit plank wall, the strip's grass and a hay bale stand clear over the ears (the ears below y 55 %, soft,
      under the caption); tools/lavachicken_palette fa01@24: hero barn door x 22-31 / y 44-61 %, 92 % inside the
      safe area; planks s 0.54, plants / ground 1.76: every check ok. Motion (out/test/lavachicken_farm_motion.mp4,
      lavachicken_fa_prev_fa01b.png): moving from frame 1 (the water channel at the bottom slides away), the door
      clear of the ears from about 14. Not changed: the lantern still does not glow through the door (the open
      panel and the jamb hide it from the wheat: the set's known gap).
    """
    C.cam(s, None, **FA01_CAM)
    st.hero(s, "barn door", *C.part("barn_door"))
    C.lights(s, "farm")


def fa02_barn(st, s, C, nar):
    """BEAT 2a  "Wheat. A barn."   frames 44-79 (36 f, 1.50 s), sky dawn.
    Words: Wheat 46 (sounding to about 53), A 62, barn 63 (take 7, Dec 4: the same frames; "Wheat" is now said
    inside the opening's one phrase, 1.3 x slower in the model: heard "wheat", not take 6's "wait"). The pause after
    "barn." is 0.38 s.

    STORY: 'Wheat. A barn.' (1.3 s, one shot, the reverse angle of the hook): from beside the barn's north-west
    corner looking EAST along the strip (lens bearing 90: the sun 62 degrees to the left of the lens), 50 mm f/2,
    low: ripe ears (age 7) of the farm's southern row close at frame-left, sharp on 'Wheat.'; on 'barn' the focus
    racks to the barn's open door at frame-right, the lantern inside and the coop's oak fences just visible, the
    sun raking along the plank wall. (Two 0.6 s cuts are too short to register at Reels pace: one shot.)
    Cast: none. Effects: rack focus from the ears to the barn door.

    MUST BE SEEN, ON WHICH WORD
      "Wheat" 46      ripe ears sharp, close, filling a side of the frame
      "barn" 63       the focus has LANDED on the barn's open door (C.cam focus_land=C.at(s, "barn"): the stub's
                      rack runs 55-63, after "Wheat" has sounded; focus_land is the landing frame, not the start)
    SHARED: none. NEIGHBOURS: before, fa01_born (the push west along the strip); after, fa02_farmer (the same strip
      looking east: the farmer walks toward the lens).
    MEASURED / FALLBACK CHOSEN (the set builder): the story's east-looking 50 mm cannot hold the ears and the door in
      one frame (they are on opposite sides of the strip, 50-110 degrees apart from anywhere near both): the set's b02a
      looks SSE across the two southern rows from the farm's west end, 35 mm f/2, ears sharp at the lower left, the
      rack lands on the door at x 48 / y 57 (out/test/lavachicken_set_b02a_wheat.png, _b02a_wheat_door.png). The barn
      reads as a plank wall with a door, not a whole building (its roof is above the frame).
    THE STUB: the set's b02a camera, the rack (0.35 s) landing ON "barn"; hero: the barn door (C.part). (Until
      Dec 3 the stub passed the old focus_at = "barn" - 4, which was the START of a 12-frame rack: it landed at 71,
      eight frames after "barn"; the checks measured it.) Its camera stood still (the handheld only).
    NOW: FA02_BARN_CAM = the set's b02a with a small truck west (frame-right), in and up (0.21 blocks over the shot,
      ease_out: at speed on frame 1): the ears 1.2 blocks from the lens slide left and down against the wall, off the
      door (a first truck EAST slid them over it: out/test/lavachicken_fa_prev_fa02_barn.png; west:
      lavachicken_fa_barnw_sheet.png, the doorway and the open panel clear on 63), aimed at z 0.6 (not the set's 1.5:
      the door was low, half in the caption band); the rack ears -> door (rack_s 0.35 = 8 frames, 55 -> 63) landing
      ON "barn" 63; hero the barn door; LIGHTS "farm".
      Tried and dropped: a lower lens in the third row aimed up at the gable (28-32 mm at z 1.05-1.2, so the barn
      reads as a building): the lens is then inside the ears (a wall of soft wheat) or behind the farm's log frame
      (out/test/lavachicken_fa_barnv_sheet.png).
    MEASURED (out/test/lavachicken_fa_fa02_barn_46.png, _63.png, _zones; motion lavachicken_fa_prev_fa02_barn.png):
      46 the ears sharp across the lower left, the wall soft; 55-63 the rack, the doorway sharp from 59, landed 63
      (the open panel, the coop inside the doorway). The first framing aimed at z 1.5 put the door at y 43-73 %:
      palette FAILED the hero (56 % inside); the aim lowered to z 0.6 (target / target1): tools/lavachicken_palette
      fa02_barn@63: hero barn door x 49-53 / y 31-61 %, 98 % inside; planks s 0.53, plants 1.58: ok.
    """
    C.cam(s, None, focus_land=C.at(s, "barn"), rack_s=0.35, **FA02_BARN_CAM)   # the rack 55 -> 63: "Wheat" (46) sharp
    st.hero(s, "barn door", *C.part("barn_door"))
    C.lights(s, "farm")


def fa02_farmer(st, s, C, nar):
    """BEAT 2b  "A farmer who visits every single morning."   frames 80-130 (51 f, 2.12 s), sky dawn.
    Words: A 82, farmer 84, who 92, visits 94, every 101, single 106, morning 114 (sounding to about 122; take 7, Dec 4:
    the opening's one phrase; take 6: farmer 83, who 91, visits 93, single 107, the same cut and "morning"). The pause
    after it is 0.43 s (before the correction: "Okay, I was born under the farm."; take 8, Dec 4, the client's new line:
    the shot ends 2 frames sooner, see TAKE 8 below; until then 80-132, 53 frames, the pause 0.55 s).

    STORY: (1.8 s) The same axis, looking east along the strip: Steve, with his short beard, walks toward the lens
    from the village (east), wheat seeds in his right hand; medium shot at chest height (50 mm f/2.8), the sun on the
    screen-left side of his face (his right cheek), his face in the upper third (x 35-60 %, head at least 12 % of the
    frame width so the beard reads); on 'morning' he turns his head to the barn door (frame-right). THIS IS THE SHOT
    THAT HAS TO SELL THE BEARD: Steve at once, plus the beard (out/test/chickenfarm_farmer.png reads at phone size).
    Cast: the farmer (C.actor("farmer", "fa")). Effects: wheat seeds held (the stub: engine.animals.hand_item
    'wheat_seeds'; now Player.hold), player walk.

    MUST BE SEEN, ON WHICH WORD
      frame 80        he is already walking (pre-rolled: he is in no shot before)
      "farmer" 84     his face, sharp, head 12 % of the width or more, the beard readable at phone size (360x640)
      "morning" 114   his head turns to the barn door (frame-right); keep his eyes on the lens's side of profile
    SHARED: none now (the stub walked to PLACES "strip_stop"; this shot stops him at FA02_STOP, 2.8 east of it).
    NEIGHBOURS: before, fa02_barn; after, fa03_under (the crane: from roof height down through the ground).
    RISKS (story 9): the beard at phone size is two rows of an 8-texel face: this shot gives it at least 12 % of the
      frame width; fallback (engine): a third row. He must read as Steve first.
    MEASURED (the set builder, stand-in: out/test/lavachicken_set_b02b_farmer.png, _zones): face x 60 / y 47 at 3.9
      blocks, head about 13 % of the width, the beard reads, sun on his right cheek, palette ok (stone 0.96, shirt hue
      178, trousers min 32). The story asks the face at x 35-60 %: 60 is its edge.
    THE STUB: the set's b02b camera (50 mm at 3.9 blocks); the farmer walked to strip_stop and stopped 2.7 blocks from
      the lens: his face 40 % of the width at the right edge (out/test/lavachicken_scout_fa02_farmer_86_zones.png).
    NOW: FA02_FARMER_CAM: 65 mm f/2.8 from west of the barn's north-west corner (x -25.5) at chest height (1.5),
      looking straight east down the strip, a slow push of 0.45 block (ease_out: moving on frame 1), the handheld at
      0.004, focus on his head (it follows him). The farmer (farmer_fa: the game's Steve with the short pixel beard)
      is placed on FA02_WALK_START 56 (pre-roll: he is in no shot before) 7 blocks east of FA02_STOP and walks the
      strip at the game's 4.317 blocks/s straight at the lens, wheat seeds in his right hand; the walk (with the
      game's slide to a halt) ends on 104, 7 blocks from the lens; his head turns to the barn door's upper half
      (FA02_DOOR, level: the face stays up) from "morning" - 4 (110-118, mid-turn ON "morning"), about 45 degrees to
      frame-right (his eyes on the lens's side of profile); (first pass: from 124 his body followed with face()'s
      shuffle step: dropped, see THE REVIEW). Hero: the farmer.
    MEASURED (first pass, Dec 3; tools/lavachicken_farm_probe geo; out/test/lavachicken_fa_fa02_farmer_83.png,
      _116.png, _zones): frame 80 walking at 11.1 blocks, head box 13.9 % of the width; 83 (take 6's "farmer"): 9.8 blocks, head
      box 15.8 % (57 px at 360x640), eyes x 48 / y 36 %, facing the lens (1 degree), sharp; 100: 21.9 %; the walk
      ends 104 at 7.0 blocks; "morning" 114 mid-turn (24 degrees off the lens), 122 on 47 degrees, both eyes and the
      beard still to the lens. Behind his head at 80-90 house_g's window frame (soft, at f/2.8 and 20 blocks)
      touches his head's top edge; his head covers it as he nears.
    THE REVIEW (Dec 3), three findings, all confirmed and fixed:
      (1) the face in shade: the sun (NNE) is behind him, his face had sky light only: head box mean rgb (70, 47, 37)
          on 83 against the wall's 113 grey, and on 116 face, hair and beard one dark brown block;
      (2) the seeds swung like an empty arm: animals.hand_item keyed after the walk lands its item-pose pitch on a
          hidden frame (56), and the walk's arm cycle (players._limbs) knows nothing of hand items: arm_r = -arm_l;
      (3) the body turn with a shuffle step (124-132) is no game behaviour (LivingEntity.tickHeadTurn drags the body
          only once the head passes its limit; 45 degrees does not) and was still turning on the cut's last frames.
    NOW (the fix pass): the same camera, walk and head turn; plus
      - FA02_FACE: a film-local shadowless 1 x 1 area fill (C.fill "fa_face", this shot only) 2.5 blocks in front of
        the lens, up and to the left, out of frame, 170 W warm white, aimed down the strip at him (the reviewer's
        test: 600 W washed the face out and turned the shirt cyan; 150-200 W);
      - me.hold("wheat_seeds", frame=56) BEFORE the walk (farmer_fa is in no other shot: the hold is hidden with
        him everywhere else, checked on 56, 133, 140, 300, 1000): the walk swings the arm around the game's item
        pose (ArmPose.ITEM: carried 18 degrees forward, half the swing): arm_r -0.31 +- 0.43 walking, -0.31 at rest;
      - FA02_TURN = None: no body turn; his 45-degree look at the door holds from 118 to the cut, body square to
        the lens, both eyes and the beard to it.
    MEASURED NOW (540x960 / 16 spp: out/test/lavachicken_fa_fa02_farmer_83.png, _116.png, _zones; preview strip
      lavachicken_fa_prev_fa02_farmer.png, the mp4): geo as above (83: head box 15.8 %, eyes x 48 / y 36 %, 1 degree;
      100: 21.9 %; 116: 40 degrees off the lens; 130: 47); at 360x640 the head box mean rgb 83 (90, 62, 47), its
      lower two thirds (face and beard) (100, 69, 56), against the wall behind at about 100 grey; 116 (80, 58, 42)
      / (86, 63, 47): skin, eyes and the beard's rows separate at phone size. The body yaw is -89.2 degrees on every
      frame 80-132. tools/lavachicken_palette fa02_farmer@100: stone G/R 0.96, planks s 0.49, shirt hue 176,
      trousers min 52, hero farmer x 41-62 / y 29-40 %, 100 % inside: every check ok.
    THE SECOND REVIEW (Dec 3, confirmed in the built scene): from 114 to the cut his arms stood dead still (arm_r
      rot -0.314 / 0.050, arm_l 0.000 / -0.050 on every frame), unlike the game (a standing player's arms always
      bob: AnimationUtils.bobArms) and unlike this farmer in the room and slot shots.
    NOW (the final pass): _bob (films/lavachicken_room.py's, copied: the game's idle bob on both arms' sideways
      channel, rot 1, which neither the walk nor the item pose keys) from FA02_BOB 110 to the cut.
    MEASURED (keys dumped from the built scene): arm_r rot 1 0.050 on 110, 0.099 on 114, 0.141 on 118, 0.101 on
      126, 0.050 on 132 (arm_l mirrors it); arm_r rot 0 stays on the item pose (-0.314) from 112 on; nothing before
      110 changes (56: -0.314 / 0.050, 90: -0.165 / 0.050). Preview frames 110-132 re-rendered (the mp4).
    TAKE 8 (Dec 4, the lead; the client's one change of line, beat 3 "Okay, under the farm." -> "Okay, I was born under
      the farm.", 0.44 s longer; films/lavachicken.py's voice paragraph): b01 .. b02c are take 7's samples and words
      bit for bit, so this shot's words and their frames are as they were; only its END moved: the cut to fa03 is two
      frames before "Okay", now on 131 (was 133), so this shot is 80-130 (51 frames, 2.12 s). NO code changed. What is
      keyed to the end moves with it: the push (FA02_FARMER_CAM over the shot: the same 0.45 block in 51 frames
      instead of 53; render.py found the camera changed on 80-130 and nothing else) and _bob's last key (on the cut,
      130). The walk (56-104), the stop, the head turn to the door from "morning" - 4 (110-118), the seeds and the
      face fill are unchanged; "morning"'s caption is on 114-130 (was to 132). Looked at on the 360x640 / 8 spp
      preview (frames 128-133): the farmer at his stop looking at the door, then the cut to the barn roof.
    """
    f0, f1 = s.frame_start, s.frame_end
    me = C.actor("farmer", "fa")
    stop = (FA02_STOP[0], FA02_STOP[1], 0.0)
    start = (stop[0] + FA02_WALK, stop[1] + 0.1, 0.0)
    fs = FA02_WALK_START                                      # pre-roll: walking on frame 1
    me.place(fs, start, LC.yaw_to(start, stop))
    me.hold("wheat_seeds", frame=fs)                          # before the walk: the arm swings in the game's ITEM pose
    end = me.walk(fs, [start, stop])
    C.memo["fa_farmer_stop"] = end
    me.look_at(C.at(s, "morning") - FA02_LOOK, FA02_DOOR, ease=8)
    if FA02_TURN is not None:
        me.face(FA02_TURN, FA02_DOOR, ease=8)
    if FA02_BOB is not None:
        _bob(me, FA02_BOB, f1)
    st.use(s, me)
    C.cam(s, None, focus=me.head, handheld=0.004, **FA02_FARMER_CAM)
    if FA02_FACE:
        C.fill("fa_face", [s], **FA02_FACE)
    st.hero(s, "farmer", me)
    C.lights(s, "farm")


def fa03_under(st, s, C, nar):
    """BEAT 3  "Okay, I was born under the farm. Technically."   frames 131-194 (64 f, 2.67 s), sky dawn, and "under"
    from "Technically" (175: films/lavachicken.py SKY_CHANGE; 20 frames under). Words: Okay 133, I 141, was 143, born
    147, under 151, the 157, farm 159 (to about 168), Technically 175 (to about 186). The pause after it is 0.48 s (the
    joke lands on the slot). (Take 8, Dec 4: the client's new line in a call of its own after the approved passage,
    "under" stressed and stretched 1.8 in the model; 0.44 s longer than take 7's line, so the cut moved from 133 to 131
    and "Technically" from 168 to 175: TAKE 8 below. Take 7: the opening's one phrase, "Okay, under the farm.", Okay on
    135, under 145, the 150, farm 152 to about 160, Technically 168 to about 178, the pause after it 0.78 s; take 6:
    under 144, the 148, farm 150 to about 157, Technically to about 180.)

    STORY: About 2.4 s, one move. The camera stands south of the barn at roof height, looking north over it to the
    sunlit wheat, and on 'Okay,' drops straight down: the grass edge passes, then a clean cross-section of the ground
    (grass block, dirt, then stone: the soil between the lens and the basement is see-through for this camera only)
    slides up through the frame while the barn leaves at the top, and the descent settles on 'Technically.' four
    blocks under the barn floor, level with a dim stone room: across it, at knee height, a long glass slot glowing
    orange from inside with small yellow shapes standing in it, a row of oak signs above the glass and orange light
    between their posts. The east-most board reads 'Lava / Chicken' and is legible from the room: keep it out of
    frame or soft here; the words belong to beat 17. The glow is the brightest thing in the picture, in its middle
    (y 40-55 %). (The board is blank in this film until rm16: films/lavachicken.py SIGN_FROM.) SKY: the crane
    starts under 'dawn' and must end under 'under' (no daylight in the room). Check a
    3-frame strip across the switch for a jump in the section's brightness. Fallback: a hard cut on 'Technically.'
    from the crane (dawn) to the room level (under).
    Cast: the chicks, small and soft in the slot. Effects: vertical crane through a see-through section of the ground
    (lc_crane), the nursery glowing (C.slot), one lantern in the room, the sky change (the lead's).

    MUST BE SEEN, ON WHICH WORD
      frame 131       over the barn roof to the sunlit wheat (already descending: at speed on frame 1)
      "Okay" 133 .. "farm" 159   the drop: the barn wall, the grass edge (the lens passes the grass line on "the
                      farm"), then the section slides up, the barn leaves at the top
      BEFORE 175      the grass edge (PLACES "crane_edge", (-20, -26, 0)) and every sunlit surface OUT of the frame: the
                      sky changes to "under" ON 175 (the lead's; the 'section' fill keeps the section lit from 175)
      "Technically" 175 .. 179   the last slow frames of the descent (the switch happens while the picture still
                      moves: the lead's decision after the checks, not in a dead-still hold)
      179 .. 194      settled: the room through the section's window, the slot glowing in the middle of the frame
                      (y 40-55 %), the handheld drift alive
      (take 7, before the client's new line: frame 133, Okay 135 .. farm 152, the switch on 168, landed on 172)
    SHARED: the sky change (films/lavachicken.py SKY_CHANGE, "Technically") and FILLS "section" (the lead's, keyed
      by build() from the sky change, 175 since take 8, to 194, tuned to THIS stub's 28 mm end framing: a different
      end position or lens must be re-measured as below and reported, the fill is the lead's); C.lights twice:
      "farm" from the first frame, "under" at C.T[s.name].change.
    NEIGHBOURS: before, fa02_farmer (the strip, dawn); after, fa04_mom (inside the barn, dawn: the film goes back up
      for "Mom lives upstairs").
    RISKS: story 19 (a pop in the section's brightness at the switch: the fill; the fallback is a hard cut), 12 (a
      thin band in a tall frame).
    MEASURED (the set builder; films/lavachicken_set.py THE CRANE): with the set's LINEAR descent the grass edge
      leaves the top of the frame only on the LAST frame (the edge is 4 blocks in front of the lens: it leaves a 24 mm
      frame's top once the lens is about 3 blocks under it, i.e. at the room level). So the crane must ARRIVE before
      the sky change: the FIRST stub descended with C.window(s, f0, change - 4, "ease_out") (at speed on frame 1,
      arriving 4 frames before "Technically", then held; replaced, see THE LEAD'S DECISION below). Section brightness at the switch (270x480, 8 samples): last dawn frame 67.6 mean / 27.4 top fifth /
      113.7 room / 116.5 bottom fifth / 15.4 left eighth; the same moment under 'under' with the 250 W fill 84.4 /
      50.9 / 112.3 / 119.0 / 50.9: the stone and the room within 3 %, the window's earth reveal brighter (27 -> 51).
      THE LEAD'S CHECK at this shot's switch (the stub's camera, 540x960 / 16 spp, mean grey of the frame / top dirt
      band / the window tunnel's west face at the left edge / the room / the stone section): 167 (dawn) 72.3 / 22.0 /
      4.5 / 108.3 / 118.6, 168 (under, the lead's 'section' fill: 8 x 3 at z -7) 72.5 / 30.1 / 29.3 / 111.0 / 106.3
      (the FIRST stub at 24 mm, before the re-plan). The one change left then: the tunnel face at the left edge from
      black to dim dirt (now framed out by the 28 mm lens). palette_check fa03@168: stone 0.99, planks 0.54, ok. The fill's
      strength: tools/lavachicken_shots render ... --fill section=W (a scouting variant); a change is the lead's.
    THE CHECKS (Dec 3): (1) the drop was front-loaded: 17 blocks in 31 frames, 26 blocks/s on frame 134, the section
      smearing, then 30 frames dead still, with the switch inside that hold where its step shows most; (2) the
      mid-descent frames have a BLACK BAND in the lower frame (150: rows 80-90 % at grey 1.2): the rays pass the
      see-through window cells, which still block light, and meet an unlit floor; (3) the story's "at roof height"
      start is z 14 here (7 above the ridge: from roof height the ridge hides the wheat).
    THE LEAD'S DECISION: the one continuous move stays (the visual joke; the story's hard-cut fallback stays the
      fallback), re-timed and re-lensed: 28 mm (FA03_LENS: the edge leaves the top 0.53 above the end, at 165; the
      window tunnel's west face is out of the frame), the descent eased into "Technically" + FA03_LAND (172): at 168
      the lens is 0.18 above its end and still creeping down; then held with the handheld. The lead re-tuned the
      'section' fill for it (lavachicken_common FILLS: 150 W at (-20, -27.8, -6)).
    MEASURED NOW (540x960 / 16 spp, mean grey of the frame / top fifth (dirt) / left eighth / middle 40-60 % (the
      room) / bottom fifth (stone); out/test/lavachicken_scout_crane_switch.png = 167 | 168 side by side):
      167 (dawn) 71.9 / 22.8 / 43.7 / 94.4 / 116.4; 168 (under + fill) 73.4 / 25.4 / 50.9 / 96.9 / 115.1; 172 75.2 /
      34.2 / 51.9 / 94.9 / 107.5 (the old fill there). geo: the grass edge at y -8 % on 167 and -9 % on 168 (out of the
      top), the slot (-20, -19, -3.2) at x 50 / y 50 %. Speeds now: 0.88 blocks/frame on frame 1, 0.37 at the grass
      line (z 0, about frame 151), slowing to 0.05 at 168. 150 (out/test/lavachicken_scout_fa03_under_150.png): the
      barn wall, the grass edge, the dirt, the window's lintel and the BLACK lower fifth (mean 16): STILL THERE, the
      farm director's to judge in motion (a preview strip 140-165); if it reads: descend faster through z 2 .. -1, or
      st.remove the lc_crane window cells instead of seeing through them (re-measure the 167 | 168 pair after), or a
      framing whose lower edge stays on the section face.
    THE STUB: the set's b03 positions (z 14 -> the room level (-20, -30, F + 0.9)) at 28 mm, 'ease_out' in a
      C.window from frame 1 to "Technically" + 4; the four chicks at HOME; C.slot(s); hero: the slot's glass.
    WHAT THE BLACK BAND WAS (found, not guessed): the floor of the window's TUNNEL (lc_crane cuts the room's south
      wall and two rows of earth, x -22..-18, y -26..-24, z -4..-2). Those cells are invisible to the camera but still
      block light (Stage.see_through), so the tunnel's floor (the stone's top at z -4), its side walls and its ceiling
      are enclosed and get no light at all: black. From above (mid-descent) the floor fills the lower fifth; at the
      end it is the band under the room's floor, across the caption zone (y 61-69 %), in both skies.
    NOW: the lead's move and lens unchanged (the 'section' fill is tuned to this framing), plus FA03_TUNNEL: a
      shadowless point light of this file (C.fill "fa_tunnel", 60 W at (-20, -25, -2.8), warm white) inside the tunnel,
      on for the WHOLE shot in both skies (the same light either side of the switch: it adds no step); shadowless, it
      passes the invisible cells and lights the tunnel's floor, walls and ceiling like the room beyond; the section
      face (normal -Y) is in front of it and gets nothing. The four chicks at HOME, C.slot(s), hero the slot's glass.
    MEASURED (540x960 / 16 spp, mean grey of the frame / top fifth / left eighth / middle 40-60 % / bottom fifth,
      tools/lavachicken_farm_probe bands; out/test/lavachicken_fa_fa03_under_150.png, _167, _168, _180 (+ _zones),
      lavachicken_fa_crane_switch.png = 167 | 168): 150 70.1 / 99.7 / 66.5 / 83.2 / 34.8 (the lead's still: bottom
      fifth 16.1; now the tunnel's lit stone floor under the lintel); 167 (dawn) 79.8 / 30.6 / 57.3 / 99.4 / 116.5;
      168 (under + 'section') 80.0 / 32.2 / 60.1 / 100.5 / 115.0 (the switch's step: whole +0.2, dirt +1.6, left
      +2.8, room +1.1, stone -1.5; the lead's pair without the tunnel fill: +1.5 / +2.6 / +7.2 / +2.5 / -1.3);
      180 82.2 / 35.6 / 62.2 / 97.8 / 116.6. The band under the room's floor (y 61-69 %, the caption zone) is now a
      dim stone floor, not black. tools/lavachicken_palette fa03@180: stone G/R 0.99, planks s 0.55, hero slot x
      38-87 / y 49-55 %, 90 % inside: ok. Motion (lavachicken_fa_prev_fa03.png, the mp4): roof 133, barn wall
      137-149, the grass line 149-153, the section and the room 153-165, the switch on 168 not visible at preview
      size, settled from 172 with the handheld; Gary (tan) at slab 1, three yellow chicks. The 'section' fill and
      the move are the lead's and unchanged.
    THE SECOND REVIEW (Dec 3, confirmed): from 173 to the cut the picture was a frozen frame for 0.9 s (the camera
      landed, the handheld 0.0001-0.0005 a frame at 28 mm; only the lava flickers) while it carries "Technically"
      and the pause where the joke lands; the chicks were placed by C.home and keyed nothing.
    NOW (the final pass): FA03_CHICKS: animals idle for Gary (seed 1) and the narrator (seed 2) from 158 (ten frames
      before the switch) to the cut, after C.home: a chick has no head and turns its whole body on the spot (the
      game's look-around, at its turn speed). The chicks stay on their HOME spots; the camera, the 'section' fill and
      the tunnel fill are unchanged.
    MEASURED (keys dumped from the built scene): Gary (slab 1) turns from 17 to -28 degrees over 165-174, the
      narrator (slab 4) from -14 to -38 over 177-181; y1 / y2 unchanged. out/test/lavachicken_fa_fa03_chicks_176_184.png
      (540x960 / 16 spp, the slot cropped): on 176 Gary already turned, on 184 the narrator turned from three
      quarters to near profile. Preview frames 165-194 re-rendered (the mp4).
    THE LEAD'S FINAL PASS (Dec 3; the open issue "from 182 to the cut only the lava flicker and the handheld move"):
      FA03_TAIL: y1 (slab 2) turns 0.5 rad on the spot from 185 over 8 frames (Animal.turn: an idle() window that
      late keys nothing). The camera and the fills are unchanged; the chicks are tiny at this size (the turn is a
      flicker of life in the glowing slot, not an event). Judged in the preview frames 180-194 (270x480 / 5 spp).
    THE LAST PASS (Dec 3; the preview review's motion minor "the sky switch relights two bands; the fifths averaged
      the stone band's step away", confirmed): MEASURED NOW in bands of 5 % (32 px of the 360x640 / 8 spp preview,
      48 px at 540x960), mean grey 167 (dawn) -> 168 (under): the dirt rows y 10-30 % 36.7 / 45.0 / 47.2 / 63.5 ->
      47.1 / 51.1 / 55.0 / 71.1 (+6 to +10), the dark strip under the room's floor y 65-70 % 42.8 -> 54.0 (+11),
      the top of the stone face y 70-85 % 115.9 / 118.7 / 120.9 -> 96.9 / 105.4 / 110.2 (-19 / -13 / -11; the
      crane's own move there is +25 a frame in the 70-75 % band on 166 -> 167), the room y 30-60 % within 4, the
      lower stone y 85-100 % within 6. Over the whole frame the switch's change (mean |diff| 167 -> 168: 11.1) is
      about the camera's own (9.5 on 166 -> 167, 8.6 on 168 -> 169): no held frame, the crane is moving 0.10 a
      frame at 168. TRIED AND NOT TAKEN: FA03_LAND 8 (the review's cheap option; the grass edge still out of the
      top on 168, y -4.3 %) moves the crane 0.16 a frame at 168 but leaves the step the same (mean |diff| 11.07,
      the stone face 80-90 % -14 / -10, the dirt 15-30 % +14 / +6 / +12; out/test/lavachicken_fa_land8_fa03_under_
      166..170.png against _land4_); raising the 'section' fill from z -6 to -5 / -4.6 turns the stone's step to
      +5..+12 and brightens the dirt more (+11..+20; mean |diff| 11.9 / 12.9; out/test/lavachicken_fa_fz-5.0_ /
      _fz-4.6_fa03_under_168.png). ACCEPTED as is: the light changes on "Technically", the word that takes us
      under the farm, inside the moving crane; the move, the fills and the switch frame are unchanged.
    TAKE 8 (Dec 4, the lead; the client's one change of line, "Okay, under the farm." -> "Okay, I was born under the
      farm.", 0.44 s longer; films/lavachicken.py's voice paragraph). NO CODE OF THIS SHOT CHANGED: everything in it is
      keyed to its cut and to "Technically", and moved with them. The cut (two frames before "Okay") 133 -> 131; the
      sky change and the 'section' fill and "under" lights 168 -> 175; the crane's C.window from the cut to
      "Technically" + FA03_LAND: 131 -> 179, 48 frames (was 133 -> 172, 39): the same ease_out move from the same
      start to the same end, a fifth slower; the chicks' idle windows from 165. The words now ride the move: the lens
      passes the barn wall on "Okay, I was born", the grass line on "the farm" and lands on "Technically".
    MEASURED NOW (tools/lavachicken_farm_probe cam / geo on the built scene; the 360x640 / 8 spp preview): the lens
      0.71 blocks a frame on 132 (was 0.88), at z 0 (the grass line) between 158 and 159, 0.067 a frame on 175 (the
      switch: still moving, was 0.10 on 168), landed on 179 at z -3.10 as before (handheld only from there). The grass
      edge (-20, -26, 0) leaves the top of the frame on 168 (y -0.1 %) and is at y -10.1 % on 175 (take 7: -9 % on
      168); the slot (-20, -19, -3.2) at x 50 / y 50 % from 179. The switch in bands of 5 % (mean grey 174 -> 175):
      the dirt rows y 10-30 % +6.7 / +6.6 / +7.6 / +6.3, the strip under the room's floor y 65-70 % +2.9, the top of the
      stone face y 70-85 % -20.7 / -12.2 / -8.7, the room y 30-60 % within 4, the lower stone within 3; mean |diff|
      174 -> 175 10.3, the camera's own 9.0 / 8.7 on 172 -> 173 -> 174 and 6.9 on 175 -> 176 (take 7: 11.1 against 9.5 /
      8.6): the same step as before, inside the moving crane. The chicks (keys dumped from the built scene): Gary
      turns 17 -> -28 degrees over 172-181 (was 165-174); the narrator's idle draw (seed 2, 18 frames into its window:
      183) no longer fits before the cut and nothing is keyed for it (it turned 176-182); y1's tail turn (FA03_TAIL,
      kept on 185) shows 186-193, after "Technically" (sounding to 186). So 182-185 are the only frames with nothing
      but the lava and the handheld moving: the end hold is still never dead still. Looked at (the preview, frames
      128-133, 140-165, 172-179, 182-195 and the captions of the new words on the encoded mp4): the cut 130 | 131 from
      the farmer to the roof, the barn wall on "I was born", the grass line on "under", the room by "farm", 174 | 175
      no step seen at that size, 194 | 195 the cut to the coop as before. Preview frames 131-194 re-rendered; frames
      195-1311 unchanged (render.py at final settings: 0 to render).
    """
    f0, f1 = s.frame_start, s.frame_end
    change = C.T[s.name].change
    C.home(s, "fa")
    C.slot(s)
    for role, seed in FA03_CHICKS or ():                    # after C.home: the chicks turn on their HOME spots
        C.actor(role, "fa").idle(change - 10, f1, seed=seed)
    if FA03_TAIL:                                           # ... and one more in the quiet tail (the lead's)
        who, fr, d_yaw, ease = FA03_TAIL
        c = C.actor(who, "fa")
        c.turn(fr, c.yaw_at(fr) + d_yaw, ease=ease)
    C.cam(s, FA03_CAM, lens=FA03_LENS, ease=C.window(s, f0, change + FA03_LAND, "ease_out"), handheld=0.004)
    if FA03_TUNNEL:
        C.fill("fa_tunnel", [s], **FA03_TUNNEL)
    st.hero(s, "slot", *C.part("glass"))
    C.lights(s, "farm")
    C.lights(s, "under", at=change)


def fa04_mom(st, s, C, nar):
    """BEAT 4  "Mom lives upstairs. Her whole job is laying eggs."   frames 195-266 (72 f, 3.00 s), sky dawn.
    Words: Mom 197, lives 203, upstairs 208, Her 228, whole 230, job 234, is 242, laying 244, eggs 250 (to about
    256). The pause after it is 0.44 s.

    STORY: About 2.6 s. Inside the barn at hen height (40 mm f/2.4), morning light from the door on the right, a
    lantern on a fence post: the coop along the west wall, three hens each standing in a hopper sunk in the floor (they
    stand a little low, in the hoppers' bowls) behind oak fences. Mom, a white hen, in profile and sharp, her head at
    35-45 % of the height; the brown hen soft beside her. On 'eggs' Mom lays: the egg pops up from her feet
    (ItemEntity toss, 0.2 a tick) and is gone 9 frames later while still rising (0.38 up), taken in the air by the
    hopper under her; it never drops back into the bowl (chickenfarm Cooker.lay(): the egg is seen only while that
    hopper is cooling down, at most 8 ticks after passing the brown hen's egg along the chain).
    Cast: Mom (white hen), the brown hen (warm, Gary's mother; since the preview review in the back bowl, the second
    white hen out of this shot: see THE PREVIEW REVIEW). Effects: three floor hoppers, the
    egg laid and taken in the air (ck.lay), oak fences, a lantern, morning light through the door.

    MUST BE SEEN, ON WHICH WORD
      frame 195       alive at once (a slow push or drift; a hen's head moving: animals idle)
      "Mom" 197       Mom, white, in profile, sharp, in the safe area
      "eggs" 250      the egg pops up at her feet and is taken while rising, 9 frames: it must be in focus and in frame
                      (a small thing is seen only if it is what is in focus)
    SHARED: PLACES "hen_mom" / "hen_brown" / "hen_white" (the set's bowls). NEIGHBOURS: before, fa03_under (the room,
      under); after, fa05_tube (the tube from the west).
    RISKS (story 3): the egg is visible at most 8 ticks; fallback: cut on the egg popping up and let the tube and the
      dispenser shots carry the eggs.
    THE CHECKS (Dec 3, MUST): the egg must READ AS A PALE EGG at 360x640 on 2-3 of its 9 frames. On the stub it is in
      frame and in focus by the numbers (254: x 28 / y 38 %, 2.56 blocks off, the focus at 2.75) but renders as a flat
      sprite nearly edge-on in the west wall's shade: a dark olive disc (mean RGB 54, 46, 25;
      out/test/check_lavachicken_technical_fa04_mom_254_dawn.png, _fa04_egg_crop.png). Try other ck.lay seeds, or a
      camera further east so it pops toward the lens and the door's light; else take the fallback above.
    MEASURED / FALLBACK CHOSEN (the set builder: out/test/lavachicken_set_b04_coop.png, _zones): HEN HEIGHT DOES NOT
      WORK: the hens stand 0.31 below the floor in the bowls and the fence rails (0.375-0.56 and 0.75-0.94 above the
      floor) cross their heads from any lens at their height. The set's b04 shoots over the fence's top rail, 32 mm
      f/2.4, 30 degrees down: Mom x 67 / y 39 in profile, the bowls visible (the egg will show), the brown hen soft at
      the lower left (outside the safe area). Planks palette ok.
    THE STUB: the set's b04 camera; the three hens in their bowls (Mom facing north-east: profile); ck.lay(mom) ON
      "eggs" (the hopper busy since one tick before: the egg drawn 9 frames), seed 0.
    WHY THE EGG READ AS AN OLIVE DISC (measured): seed 0 tosses it to the bowl's west wall, into the barn wall's shade,
      its flat side 60-66 degrees off the lens; and wherever it pops, it is on Mom's south side, in her own shade from
      the door and the coop's lantern (both north / north-east of her): even square to the lens it rendered (88, 77,
      50) against the texture's (179, 165, 125) with a 40 W fill.
    NOW: FA04_CAM = the set's b04 with a slow push of 0.27 block along its axis (ease_out: moving on frame 1). The
      three hens placed on the first frame (Mom FA04_MOM_YAW: profile to the lens); the brown and the white hen idle
      (animals idle, first pass seeds 3 / 8); Mom held her profile (see THE REVIEW below). ck.lay(mom) ON "eggs"
      with seed FA04_EGG_SEED = 55 (tools/lavachicken_farm_probe eggseed over seeds 0-150: the game's toss and spin,
      re-run: 55 sends it to the bowl's south-east corner, in FRONT of her white flank, clear of her from 251, its flat
      side within 0-8 degrees of square to the lens on 253-258). FA04_FILL: a shadowless 110 W fill of this file
      (C.fill "fa_coop", this shot only) low on the lens's side of the bowls: the egg reads pale (the coop's dark
      shadow band across Mom's back goes with it). The focus racks from Mom's head to the egg's path (FA04_EGG_FOCUS)
      landing on "eggs" + 1 (rack 0.4 s). Hero: Mom.
    MEASURED (out/test/lavachicken_fa_fa04_mom_197.png, _254.png, _zones; motion lavachicken_fa_prev_fa04.png;
      probe egg / eggseed): "Mom" 197: Mom in profile, beak to frame-right, head x 60-78 / y 30-45 %, sharp. The egg
      (seed 55): hidden by Mom on 250, a sliver on 251, then a pale egg in front of her white flank on 252-258 (x
      40-62 / y 38-50 % on 254, 1.9-2.1 blocks off, square to the lens within 0-8 degrees on 253-258), gone on 259;
      its region on 254 median rgb (118, 105, 72) with its dark outline (seed 0 had rendered (54, 46, 25)). The
      push moves the frame. tools/lavachicken_palette fa04@254: planks s 0.57, hero mom x 62-85 / y 29-45 %, 93 %
      inside: ok (the 110 W fill passes the palette; Mom stays white, not clipped, by eye).
    THE REVIEW (Dec 3, confirmed): Mom, the hero, was a statue for all 72 frames (head yaw / pitch 0 on every frame).
      The first pass's reason for leaving her idle out was wrong: animals.idle needs a start offset of 2-26 frames,
      a turn, a hold of 24-48 frames and the return inside its window, and the window tried ("Mom" + 6 .. "eggs" - 4,
      43 frames) keyed nothing for any seed; the probe's '< 1 % eye point' could not see a head turn anyway
      (Animal.eye_point follows the body only). Also wrong: "the brown hen's head moves from frame 1" (seed 3 first
      turns at 212, and her head is off the frame's left edge: eyes x -2 to -6 %).
    NOW (the fix pass): Mom looks at the lens: the game's LookAtPlayerGoal with the camera as the player
      (FA04_GLANCE, FA04_LENS: look_at from "lives" + 2 = 205, on the lens to 234, back to profile (look_at None)
      from "job" 234, before the egg on "eggs" 250; the eases: see THE SECOND REVIEW). Her
      head turns to the clamp (75 degrees of yaw, 40 of pitch: Animal.look_at): both eyes, the beak and the wattle
      to the lens on "upstairs / Her whole". The white hen's idle seed 10 (was 8, whose glance went out 200-204 and
      back 236-240, with Mom's): out 198-202 (30 degrees), back 227-231: the white hen glances first, Mom follows,
      the white hen turns back while Mom still looks, then Mom: no two heads move together. Brown hen seed 3
      unchanged (out 212-218, back 258-264, at the frame's left edge).
    MEASURED NOW (keys dumped from the built scene; out/test/lavachicken_fa_fa04_mom_220.png, _zones; preview strip
      lavachicken_fa_prev_fa04.png and lavachicken_fa_actions.png, the mp4): Mom's head yaw / pitch 0 / 0 to 205,
      -75 / -40 from 213 to 234, back to 0 / 0 by 242 and so to the cut (the egg's frames 250-258 unchanged:
      profile, the seed-55 egg as measured above). "Mom" 197: unchanged (profile; the push moves the frame, the white
      hen turns from 198). 220: Mom's face to the lens, eyes, beak and wattle, sharp; geo: head x 52-79 / y 28-44 %,
      2.5 blocks, focus off 0.12. tools/lavachicken_palette fa04@220: planks s 0.57, hero mom x 52-76 / y 29-43 %,
      100 % inside: ok.
    THE SECOND REVIEW (Dec 3, confirmed): with ease 8 Mom's head turned at up to 13.3 degrees a frame (a smoothstep
      over 75 degrees in 8 frames), 1.6 times the game's limit (LookControl: getHeadRotSpeed 10 degrees a tick = 8.3
      a frame), visibly faster than the white hen's idle beside her (8.35 a frame).
    NOW (the final pass): FA04_GLANCE_EASE 13 on both look_at calls: out 205-218, on the lens 218-234, back 234-247.
    MEASURED (keys dumped from the built scene): head yaw / pitch 0 / 0 to 205, -16.2 / -8.6 on 209, -50.8 / -27.1
      on 213, -75 / -40 from 218 to 234, back through -42.0 / -22.4 on 240 to 0 / 0 on 247, three frames before the
      egg; the largest step 8.8 degrees a frame (212-213). The white hen (seed 10): out 198-202, back 227-231, so
      the two hens' heads still never turn together. The egg (seed 55) is untouched by the head keys: visible
      250-258 as measured above. Preview frames 205-247 re-rendered (the mp4); 220 still as above (Mom on the lens).
    THE LEAD'S FINAL PASS (Dec 3; the open issue "Mom looks at the lens for about 1.2 s, shorter than the game's 2-4
      s LookAtPlayerGoal"): a chicken's look at a player lasts 40 + random(40) ticks (LookAtPlayerGoal), and laying
      is no goal (Chicken.aiStep): nothing in the game turns her back after 1.2 s. FA04_GLANCE's second entry is now
      None: out 205-218 at the game's head speed, then ON THE LENS TO THE CUT (2.5 s from the goal's start, inside
      2-4 s); she lays on "eggs" while staring at us (the hen does not care). MEASURED (out/test/
      lavachicken_lead_fa04_mom_254.png, 540x960 / 16 spp; palette fa04@254): her face, beak and wattle to the lens,
      the seed-55 egg a pale disc in front of her white flank right under her head, readable; hero mom x 52-77 / y
      28-43 %, 100 % inside; planks s 0.57.
    THE PREVIEW REVIEW (Dec 3; viewer, truth and motion minors, confirmed on the preview's 197-266): the brown hen
      in the FRONT bowl (hen_brown, the lower-left corner, 1.9 from the lens) showed only her soft orange back, wing
      and leg stubs for the whole shot, her head off the frame's left edge (geo 230: eyes x -8 / y 75 %, head box x
      -43..8 %): an unreadable orange block in the caption band, never a hen. Turning her head in would put it in the
      caption band and the Reels' bottom zone. NOW: the brown hen (warm: Gary's mother, the warm variant's setup)
      stands in the BACK bowl behind Mom (hen_white's place, yaw TO_WEST, idle seed 10: out 198-202, back 227-231, as
      the white hen there did), the front bowl is empty (a hopper with no hen passes Mom's egg chain the same way:
      Cooker.lay uses only Mom and the tube's hopper), the third, white hen is not in this shot. MEASURED (geo 197 /
      215 / 230 / 254: the brown hen's head x 58-81 / y 10-29 %, 3.2-3.4 from the lens, 120-150 degrees off it (her
      back and side, behind and above Mom's head), blocked None; Mom unchanged, head x 51-84 / y 27-46 %; stills
      out/test/lavachicken_review_fix_fa04_mom_230 / _254 (+ _zones), 540x960 / 16 spp: the warm hen reads as a
      hen behind Mom (orange-checked body, her head), the lower-left corner is the empty, dark bowl and the fence;
      the egg on 254 as before; palette 230 / 254: hero mom x 52-77 / y 28-43 %, 100 % inside, planks s 0.56-0.57).
    """
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "fa")
    brown = C.actor("brown_hen", "fa")
    mom.place(f0, C.P("hen_mom"), FA04_MOM_YAW)             # facing north-east: profile to the lens
    # the brown hen (warm: Gary's mother) in the BACK bowl, behind Mom, where the white hen stood (the preview review:
    # in the front bowl only her soft back showed, a headless orange block in the lower-left corner and the caption
    # band); the front bowl stays empty (a hopper with no hen in it passes Mom's egg chain the same way); the third,
    # white hen is not in this shot
    brown.place(f0, C.P("hen_white"), LC.TO_WEST)
    st.use(s, mom, brown)
    eggs = C.at(s, "eggs")
    if FA04_GLANCE:                                         # Mom looks at the lens (the player) [and back]
        (w0, d0), back = FA04_GLANCE
        mom.look_at(C.at(s, w0) + d0, FA04_LENS, ease=FA04_GLANCE_EASE)
        if back is not None:
            mom.look_at(C.at(s, back[0]) + back[1], None, ease=FA04_GLANCE_EASE)
    brown.idle(f0, f1, seed=FA04_IDLE[1])
    if FA04_IDLE[0] is not None:
        mom.idle(C.at(s, "Mom") + 2, f1, seed=FA04_IDLE[0])
    egg = C.ck.lay(mom, eggs, seed=FA04_EGG_SEED, stage=st, shot=s)
    C.memo["fa_egg"] = egg
    C.cam(s, None, focus=mom.head, focus1=FA04_EGG_FOCUS, focus_land=eggs + FA04_RACK_LAND, rack_s=0.4, **FA04_CAM)
    if FA04_FILL:
        C.fill("fa_coop", [s], **FA04_FILL)
    st.hero(s, "mom", mom)
    C.lights(s, "barn")


def fa05_tube(st, s, C, nar):
    """BEAT 5a  "The eggs roll down a tube, a machine"   frames 267-303 (37 f, 1.54 s), sky dawn.
    Words: The 269, eggs 270, roll 275, down 279, a 283, tube 284, a 295, machine 296 (its last sound shares frame 304
    with "throws", the first frame of nu05_pop: a cut in running speech, nar.cut_before's own choice).

    STORY: 'The eggs roll down a tube,' (1.3 s): the cutaway again, from the west: under Mom's hopper a column of
    hoppers, each pointing down, runs through dirt and stone from the barn floor toward the dispenser; a slow tilt down
    along it that ENDS on the lowest hopper's spout, before the dispenser's back face enters the frame (the west
    cutaway also bares the dispenser's back, and a bare dispenser with nothing behind it reads as broken to players;
    the redstone clock that fires it stays in an uncut cell). A hopper never shows what it carries: the egg's ride is
    the narrator's picture, not ours.
    Cast: (Mom in her bowl at the top, in the floor's notch). Effects: the vertical stack of hoppers facing down (the
    tube), the tilt ending above the dispenser.

    MUST BE SEEN, ON WHICH WORD
      frame 267       the barn floor's edge and Mom's hopper at the top, the column below it; already tilting
      "tube" 284      the column of three hoppers in its one-block slot through the dirt
      "machine" 296 .. 303   the tilt ends on the lowest hopper's spout; the dispenser's back face NEVER in frame
    SHARED: FILLS "tube" (C.fill("tube", [s])). NEIGHBOURS: before, fa04_mom; after, nu05_pop (the room, under: the
      dispenser throws ON "throws", the first frame of that shot).
    RISKS (story 20): the tube shot must end above the dispenser (nothing fires it: no redstone is built).
    MEASURED (the set builder: out/test/lavachicken_set_b05a_tube_start.png, _end.png): 65 mm f/4 from the void at
      x -27.5: the barn's west wall and floor edge at the top with Mom's hopper in a notch, the column of three hoppers
      in a one-block slot through the dirt; the tilt ends on the lowest hopper with the dispenser's back out of frame;
      the lava shows through that hopper's gaps (it stands beside the first lava block: C.slot(s) keeps the lava in).
    THE STUB: the set's b05a camera (lc_west + cooker_west see-through), its tilt over the whole shot, the fill;
      hero: the tube's three hoppers (C.part("tube")). MEASURED (the lead, tools/lavachicken_palette fa05@289): the
      hero FAILS the safe area as the stub frames it: the column runs the tall frame's full height (y 9-100 %, 50 %
      inside x 8-82 / y 14-60), so its lower hoppers sit in the caption band and the Reels' bottom zone. Frame the
      hopper that carries "tube" / "machine" inside y 14-60 % (a tighter lens, or the tilt ending higher), or name a
      narrower hero; planks saturation 0.59: ok.
    THE CONFLICT (measured, geometry of the set, not of a framing): the column is continuous from Mom's bowl (z -1..0)
      down to the dispenser (z -4..-3) directly under the lowest hopper (z -3..-2), and nothing stands between the
      void and the dispenser's back but the cut cell (-23, -18, -4) of cooker_west. So a frame that keeps the
      dispenser's back out (its lower edge at or above z -3 on the column) always has a hopper on its lower edge:
      the hoppers then run from wherever they enter the frame down to 100 %, and at most (60 - 14) / (100 - 14) =
      53 % of them can lie in y 14-60 % (palette_check asks 70 %); a tighter lens or a tilt ending higher changes the
      share, never past it (worked through with the hopper model's bowl / box / spout widths: 40-60 %). The hero
      passes only with the dispenser in the frame (out/test/lavachicken_fa_tubev_sheet.png, the 45 mm variant: hoppers
      y 18-75 %, the dispenser's back y 75-95 %), which the story forbids (a dispenser with nothing behind it reads
      broken). A camera low enough to hide the dispenser behind the stone below the cut must look up at more than 63
      degrees from 10 blocks under the column (the slot then reads as a chute to the sky: tried, dropped). KEPT: the
      story's rule; the hero stays C.part("tube") and its palette line fails by this measure (reported).
    FIRST PASS (Dec 3): FA05_CAM 50 mm f/4 from the void at x -28, z -1.2, the tilt landing ON "machine" with the
      dispenser's top edge at y 103 %: the lowest hopper and the lava glow at y 88-97 % (under the Reels' bottom
      bar), the hero 39 % inside the safe area (palette FAIL, by THE CONFLICT), and on "The eggs" 269-272 the frame
      was 60-70 % the barn's plank wall. Reported as a request: engine/chickenfarm.py cooker() should cut only the
      cells beside the hoppers (local z 1 .. tube - 1), not the two under them.
    THE REVIEW (Dec 3, both reviewers): confirmed; one gave a tested in-file stand-in for that engine change.
    NOW (the fix pass): the stand-in, in this file only. _cover(st, s, C) puts the World's own blocks (stone, the
      states CF.cut took out) back in cooker_west's two cells FA05_COVER = (-23, -18, -4) and (-23, -18, -5) (behind
      and under the dispenser), meshed as engine/chickenfarm.py _submesh meshes the cutaway itself, nudged 0.01
      west and down (FA05_COVER_NUDGE: flush with the cutaway's own faces, which the camera does not see but which
      still cast shadow, they rendered BLACK), and shown in this shot's frames only (hide_render keyed like C.fill's
      lamps: hidden objects are in no other frame's stamp). Built with the engine modules the film has loaded
      already (engine.blocks, engine.mcassets): importing engine.breaking for its place_block was tried and made
      render.py judge EVERY frame of the film "rendered with other engine sources" (the engine stamp covers the
      loaded modules). Once the engine change lands, those cells are no longer cut and _cover builds nothing. The
      column now ends on the section's plain stone; the dispenser's back is never in frame (geo: its west face
      blocked by the cover on every frame), only its top face, dark under the lowest hopper. FA05_CAM: 35 mm f/4
      from the same place, a tilt from z -0.6 to z -2.35 (ease_out in a C.window from the first frame to "machine"
      296, landing ON the word), then held with the handheld (0.003) to the cut. FILLS "tube"; C.slot(s) (the lava);
      Mom placed in her bowl (behind the barn's west wall). Hero: the tube (C.part).
    MEASURED (the fix pass; 540x960 / 16 spp: out/test/lavachicken_fa_fa05_tube_268.png, _284.png, _297.png, _zones;
      preview strip lavachicken_fa_prev_fa05.png, the mp4; probe geo of the hopper cells' west edges): 267-268 the
      barn's west wall at the top, the floor's notch with Mom's hopper at y 35-55 %, the column below it, the lava
      already glowing through the lowest hopper near the bottom; "tube" 284: Mom's hopper y 16-33 %, the middle one
      33-49 %, the lowest 49-65 % with the lava through its gaps; "machine" 296-303 held: Mom's hopper y 10-28 %, the
      middle 28-45 %, the lowest 45-60 % (its middle at y 51 %), the lava glow at y 50-56 %, the stone section (and the
      cover) from y 62 % down through the caption band. tools/lavachicken_palette fa05@297: stone G/R 0.98, planks s
      0.56, hero tube x 35-65 / y 11-58 %, 86 % inside: every check ok. The cut to nu05_pop (304, the nursery's own
      preview): the lava glow mid-frame on both sides.
    THE SECOND REVIEW (Dec 3, confirmed): the hoppers, the shot's hero, rendered near-black (the column x 37-63 %
      / y 9-62 % at mean grey 35 on 297 against the dirt's 101; the hopper texture averages 66): at phone size the
      lowest hopper read as a black box with two orange 'eyes' (the lava through its gaps) on "machine".
    NOW (the final pass): FA05_HOP, a film-local shadowless 0.8 x 2.2 area fill (C.fill "fa_hop", this shot only) at
      x -23.4, just west of the section, facing east onto the column, 25 W warm white (the reviewer's tested light;
      a fill inside the slot cell lit only the slot's walls). Tried: x -23.75 at 38 W (out/test/
      lavachicken_fa_hopvar_cmp.png: 284 and 297, each 25 W | 38 W): the column a little brighter (58 against 49 on
      297) but the whole frame flatter (102 against 93) and the same soft brightening of the dirt at the slot's
      edges: kept 25 W at x -23.4.
    MEASURED (the final pass; 540x960 / 16 spp, re-rendered: out/test/lavachicken_fa_fa05_tube_268.png, _284.png,
      _297.png, _297_zones; mean grey at 360x640): the column 49 on 297 (the three hoppers 46 / 50 / 56) and 56 on
      284 (was 35 and 39): the funnels, rims and spouts read as grey metal, the lowest hopper as a hopper with the
      lava glowing through its gaps; the dirt 111-125, a soft brighter strip (135-140) within a few pixels of the
      slot's edges; the frame 93 (was 85). tools/lavachicken_palette fa05@297: stone G/R 0.98, planks s 0.56, hero
      tube x 35-65 / y 11-58 %, 86 % inside: every check ok. Preview 267-303 re-rendered (the mp4).
    THE LEAD'S FINAL PASS (Dec 3): (1) the engine change the farm director asked for: engine/chickenfarm.py cooker()
      now cuts cooker_west only beside the hoppers above the dispenser (local z 1 .. tube - 1); the two cells behind
      and under the dispenser stay solid stone (role "shell"), so this file's cover blocks (_cover, FA05_COVER,
      FA05_COVER_NUDGE) are gone: the dispenser's back is behind the section's own stone (geo: its cell's middle
      'blocked stone' from the lens). (2) The end aim lowered 0.2 (target1 z -2.35 -> -2.55; geo at 297: Mom's bowl top
      y 8.5 %, the lowest hopper y 40-55 %, the lava glow through its gaps y 46 %: the hopper that carries "machine"
      and the glow now sit in the middle of the safe area, clear of the caption band, not on its lower edge). (3)
      FA05_HOP moved into the section's plane at the slot's mouth (x -23.03, 0.75 wide, 32 W): the dirt beside the
      slot no longer gets the fill (the 15 % brighter strip is gone: a row profile across y 26-54 % on 297 reads the
      dirt at the slot's edges 101-113 against 134-154 before) and the column is grey metal (50-76 across its width,
      was 46-69; 14 W left it at 38-61). MEASURED (out/test/lavachicken_lead_fa05_tube_284 / _297 (+ _zones),
      lavachicken_lead_hop24 / _hop32_fa05_tube_297; 540x960 / 16 spp): palette fa05@297: stone G/R 0.98, planks s
      0.58, hero tube x 35-65 / y 7-55 %, 78 % inside the safe area (>= 70 %: ok).
    """
    f0 = s.frame_start
    mom = C.actor("mom", "fa")                              # (in fa04, the shot before: placed on f0, no pre-roll)
    mom.place(f0, C.P("hen_mom"), math.pi)
    st.use(s, mom)
    C.slot(s)
    C.cam(s, None, handheld=0.003, ease=C.window(s, f0, C.at(s, FA05_END), "ease_out"), **FA05_CAM)
    st.hero(s, "tube", *C.part("tube"))
    C.fill("tube", [s])
    if FA05_HOP:
        C.fill("fa_hop", [s], **FA05_HOP)
    C.lights(s, "barn")
