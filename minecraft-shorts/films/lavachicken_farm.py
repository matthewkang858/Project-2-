"""Lava Chicken, sequence FARM: the village's wheat farm and the player-built barn at dawn, the crane down through the
ground into the basement, the coop, the tube. Beats 1-5a (shots fa01_born, fa02_barn, fa02_farmer, fa03_under,
fa04_mom, fa05_tube), sky "dawn" (fa03 changes to "under" ON "Technically": films/lavachicken.py SKY_CHANGE). One
function per shot; the contract is in films/lavachicken_common.py (tags "fa...", C.actor, C.cam, C.lights, st.use /
st.hero, C.slot).

STATUS: SHOT by the farm director (Dec 3), from the lead's stubs. Each shot's docstring keeps the story's picture, the
words and frames, the MUSTs, the shared things and the stub's history, and ends with NOW (what it does) and MEASURED
(geometry from tools/lavachicken_farm_probe, stills at 540x960 / 16 spp with zones, tools/lavachicken_palette, the
motion preview out/test/lavachicken_farm_motion.mp4). The sequence now:
  fa01  the set's hook push west through the ripe ears, rising half a block: the barn's door clears the ears by "farm"
  fa02_barn   the ears sharp on "Wheat", a small truck west and up, the rack lands on the open door ON "barn"
  fa02_farmer the bearded farmer walks straight at a 65 mm lens down the strip (pre-rolled), stops, turns his head
        to the barn door on "morning", his body follows with a shuffle step
  fa03  the crane at 28 mm (the lead's), the window's tunnel lit by a fill of this file (no more black band)
  fa04  the coop with a slow push; Mom in profile on "Mom"; the egg (seed 55) pops pale and square to the lens in
        front of her white flank on "eggs", a coop fill and a rack to it
  fa05  the tube: a tilt from the barn's west wall down the hopper column, landing ON "machine" with the frame's
        lower edge at the dispenser's top (never its back)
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
  file's own fills (shadowless, hidden outside their shot): "fa_tunnel" (fa03, the window's tunnel, both skies) and
  "fa_coop" (fa04, the bowls from the lens's side: the egg in Mom's shade).
TAGS: farmer_fa (fa02_farmer), mom_fa / brown_hen_fa / white_hen_fa (fa04, fa05), me_fa / gary_fa / y1_fa / y2_fa (the
  chicks in the slot seen at the end of the crane, fa03). A new twin: fa2, fa3 ...
"""
import math

from engine import animals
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
FA02_TURN = 124                   # his body follows his head round to the door (a shuffle step) from this frame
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
# beat 4: the set's b04 (over the coop's east fence, 30 degrees down at Mom in profile) with a slow push along its axis
FA04_CAM = dict(pos=(-20.25, -19.0, 2.15), target=(-21.45, -17.55, 0.05), pos1=(-20.37, -18.86, 1.95),
                target1=(-21.45, -17.55, 0.05), lens=32.0, fstop=2.4)
FA04_MOM_YAW = 2.356              # Mom faces north-east: her profile to the lens
FA04_EGG_SEED = 55                # Cooker.lay's seed: the toss and the spin's phase (searched with
#                                   tools/lavachicken_farm_probe eggseed: clear of Mom, its flat side square to the lens)
FA04_IDLE = (None, 3, 8)          # animals idle seeds: Mom (None: no idle), the brown hen, the white hen
FA04_FILL = dict(pos=(-20.95, -18.3, 0.85), watts=110.0, color=(1.0, 0.97, 0.92))
#                                   a film-local shadowless fill on the bowls from the lens's side (C.fill "fa_coop", this
#                                   shot only): the egg pops on Mom's south side, in her own shade, and read brown-olive
FA04_EGG_FOCUS = (-21.3, -17.7, 0.6)   # the rack's end: the egg's path over the bowl (Mom's flank, the same depth)
FA04_RACK_LAND = 1                # the rack lands this many frames after "eggs" (the egg is clear of Mom from then)
# beat 5a: from the void west of the earth's section (see lc_west + cooker_west), a tilt down from the barn's west
# wall, its floor edge and Mom's bowl, along the column of hoppers, ending (C.window, on "machine") with the frame's
# lower edge at the dispenser's top: its back face is never in the frame
FA05_CAM = dict(pos=(-28.0, -17.5, -1.2), target=(-22.0, -17.5, 0.9), pos1=(-28.0, -17.5, -1.2),
                target1=(-22.0, -17.5, -0.76), lens=50.0, fstop=4.0, focus=(-22.0, -17.5, -1.5),
                see=("lc_west", "cooker_west"))
FA05_END = "machine"              # the tilt arrives on this word (then the handheld holds it to the cut)


def fa01_born(st, s, C, nar):
    """BEAT 1  "I was born on a farm."   frames 1-43 (43 f, 1.79 s), sky dawn. The film's FIRST shot (never a
    see-through cutaway here: Stage.see_through re-keys on the film's first frame).
    Words: I 8, was 10, born 13, on 20, a 22, farm 24 (the line at speed 0.9: the storyteller opens calmly). The
    pause after it is 0.5 s.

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
      "farm" 24       the push clears the last ears; the barn door left of centre, in the safe area (x 8-82 %, y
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
    MEASURED (Dec 3, 540x960 / 16 spp: out/test/lavachicken_fa_fa01_born_24.png, _zones): on "farm" 24 the door,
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
    Words: Wheat 46 (sounding to about 53), A 62, barn 63. The pause after "barn." is 0.35 s.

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
    """BEAT 2b  "A farmer who visits every single morning."   frames 80-132 (53 f, 2.21 s), sky dawn.
    Words: A 82, farmer 83, who 91, visits 93, every 101, single 107, morning 114 (sounding to about 121). The pause
    after it is 0.6 s (before the correction: "Okay, under the farm.").

    STORY: (1.8 s) The same axis, looking east along the strip: Steve, with his short beard, walks toward the lens
    from the village (east), wheat seeds in his right hand; medium shot at chest height (50 mm f/2.8), the sun on the
    screen-left side of his face (his right cheek), his face in the upper third (x 35-60 %, head at least 12 % of the
    frame width so the beard reads); on 'morning' he turns his head to the barn door (frame-right). THIS IS THE SHOT
    THAT HAS TO SELL THE BEARD: Steve at once, plus the beard (out/test/chickenfarm_farmer.png reads at phone size).
    Cast: the farmer (C.actor("farmer", "fa")). Effects: wheat seeds held (engine.animals.hand_item 'wheat_seeds'),
    player walk.

    MUST BE SEEN, ON WHICH WORD
      frame 80        he is already walking (pre-rolled: he is in no shot before)
      "farmer" 83     his face, sharp, head 12 % of the width or more, the beard readable at phone size (360x640)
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
      frame-right (his eyes on the lens's side of profile); from 124 his body follows (face(): a shuffle step, the
      head re-centres, the face stays on the door) to the cut. Hero: the farmer.
    MEASURED (tools/lavachicken_farm_probe geo; out/test/lavachicken_fa_fa02_farmer_83.png, _116.png, _zones;
      motion lavachicken_fa_prev_fa02_farmer.png): frame 80 walking at 11.1 blocks, head box 13.9 % of the width;
      "farmer" 83: 9.8 blocks, head box 15.8 % (57 px at 360x640), eyes x 48 / y 36 %, facing the lens (1 degree),
      sharp (the focus is his head), the beard's dark-brown rows read; 100: 21.9 %, eyes x 51 / y 35 %; the walk
      ends 104 at 7.0 blocks; "morning" 114: the head mid-turn (24 degrees off the lens), 122 on: 47 degrees, both
      eyes and the beard still to the lens; from 124 the body follows with a shuffle step; the face 3/4 at the cut.
      tools/lavachicken_palette fa02_farmer@100: hero farmer x 41-62 / y 29-40 %, 100 % inside; shirt hue 179,
      trousers min 26, stone 0.95, planks 0.49: every check ok. Behind his head at 80-90 house_g's window frame
      (soft, at f/2.8 and 20 blocks) touches his head's top edge; his head covers it as he nears.
    """
    f0, f1 = s.frame_start, s.frame_end
    me = C.actor("farmer", "fa")
    stop = (FA02_STOP[0], FA02_STOP[1], 0.0)
    start = (stop[0] + FA02_WALK, stop[1] + 0.1, 0.0)
    fs = FA02_WALK_START                                      # pre-roll: walking on frame 1
    me.place(fs, start, LC.yaw_to(start, stop))
    end = me.walk(fs, [start, stop])
    animals.hand_item(me, "wheat_seeds", fs, f1 + 1)
    C.memo["fa_farmer_stop"] = end
    me.look_at(C.at(s, "morning") - FA02_LOOK, FA02_DOOR, ease=8)
    me.face(FA02_TURN, FA02_DOOR, ease=8)
    st.use(s, me)
    C.cam(s, None, focus=me.head, handheld=0.004, **FA02_FARMER_CAM)
    st.hero(s, "farmer", me)
    C.lights(s, "farm")


def fa03_under(st, s, C, nar):
    """BEAT 3  "Okay, under the farm. Technically."   frames 133-194 (62 f, 2.58 s), sky dawn, and "under" from
    "Technically" (168: films/lavachicken.py SKY_CHANGE; 27 frames under). Words: Okay 135, under 144, the 148, farm
    150 (to about 157), Technically 168 (to about 180). The pause after it is 0.7 s (the joke lands on the slot).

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
      frame 133       over the barn roof to the sunlit wheat (already descending: at speed on frame 1)
      "Okay" 135 .. "farm" 150   the drop: the grass edge, then the section slides up, the barn leaves at the top
      BEFORE 168      the grass edge (PLACES "crane_edge", (-20, -26, 0)) and every sunlit surface OUT of the frame: the
                      sky changes to "under" ON 168 (the lead's; the 'section' fill keeps the section lit from 168)
      "Technically" 168 .. 172   the last slow frames of the descent (the switch happens while the picture still
                      moves: the lead's decision after the checks, not in a dead-still hold)
      172 .. 194      settled: the room through the section's window, the slot glowing in the middle of the frame
                      (y 40-55 %), the handheld drift alive
    SHARED: the sky change (films/lavachicken.py SKY_CHANGE, "Technically") and FILLS "section" (the lead's, keyed
      by build() from 168 to 194, tuned to THIS stub's 28 mm end framing: a different end position or lens must be
      re-measured as below and reported, the fill is the lead's); C.lights twice: "farm" from the first frame,
      "under" at C.T[s.name].change.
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
    """
    f0, f1 = s.frame_start, s.frame_end
    change = C.T[s.name].change
    C.home(s, "fa")
    C.slot(s)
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
    Cast: Mom (white hen), the brown hen (warm, Gary's mother), a second white hen. Effects: three floor hoppers, the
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
      (animals idle, seeds 3 / 8: their heads look about from frame 1); Mom holds her profile. ck.lay(mom) ON "eggs"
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
      its region on 254 median rgb (118, 105, 72) with its dark outline (seed 0 had rendered (54, 46, 25)). The brown
      hen's head moves from frame 1 (idle), the push moves the frame. tools/lavachicken_palette fa04@254: planks s
      0.57, hero mom x 62-85 / y 29-45 %, 93 % inside: ok (the 110 W fill passes the palette; Mom stays white, not
      clipped, by eye). Mom's own idle was tried (seeds 1 / 5 / 11) and left out: her eye point moved by under 1 %.
    """
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "fa")
    brown = C.actor("brown_hen", "fa")
    white = C.actor("white_hen", "fa")
    mom.place(f0, C.P("hen_mom"), FA04_MOM_YAW)             # facing north-east: profile to the lens
    brown.place(f0, C.P("hen_brown"), 0.785)
    white.place(f0, C.P("hen_white"), LC.TO_WEST)
    st.use(s, mom, brown, white)
    eggs = C.at(s, "eggs")
    brown.idle(f0, f1, seed=FA04_IDLE[1])
    white.idle(f0, f1, seed=FA04_IDLE[2])
    if FA04_IDLE[0] is not None:                            # Mom glances about between "Mom" and the laying
        mom.idle(C.at(s, "Mom") + 6, eggs - 4, seed=FA04_IDLE[0])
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
    NOW: FA05_CAM: 50 mm f/4 from the void at x -28 (6 blocks from the column), z -1.2: a tilt from the barn's west
      wall and its floor's edge (Mom's bowl in the floor's notch at the bottom of the first frame) down the column,
      ease_out in a C.window from the first frame to "machine" 296 (at speed on frame 1, landing ON the word), then
      held with the handheld (0.003) to the cut. The end frame: Mom's bowl y 31-54 %, the middle hopper 54-78 %, the
      lowest hopper 78-100 % with the lava glowing through its gaps (the machine), the dispenser's top edge at y 102 %
      on 296-303 (geo): its back never in frame. FILLS "tube"; C.slot(s) (the lava); Mom placed in her bowl (behind
      the barn's west wall: only her feet could show in the notch). Hero: the tube (C.part).
    MEASURED (out/test/lavachicken_fa_fa05_tube_284.png, _297.png, _zones; motion lavachicken_fa_prev_fa05.png;
      probe geo): 267 the barn's west wall with the floor's notch and Mom's bowl at the bottom; "tube" 284 the column
      from y 36 % down, the lava's glow appearing through the lowest hopper; 296-303 held: the dispenser's top edge
      at y 103 % (never in frame), the lava glow at y 88-97 % (under the Reels' bottom bar). tools/lavachicken_palette
      fa05@289: planks s 0.51 ok; hero tube x 30-70 / y 36-100 %, 39 % inside: FAILS, by THE CONFLICT above.
    """
    f0 = s.frame_start
    mom = C.actor("mom", "fa")                              # (in fa04, the shot before: placed on f0, no pre-roll)
    mom.place(f0, C.P("hen_mom"), math.pi)
    st.use(s, mom)
    C.slot(s)
    C.cam(s, None, handheld=0.003, ease=C.window(s, f0, C.at(s, FA05_END), "ease_out"), **FA05_CAM)
    st.hero(s, "tube", *C.part("tube"))
    C.fill("tube", [s])
    C.lights(s, "barn")
