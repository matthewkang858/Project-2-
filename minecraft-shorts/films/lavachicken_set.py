"""THE SETS OF "LAVA CHICKEN" (stories/lavachicken.json, SHOTLISTS.md): a film-local set module. The barn above, the
earth and the basement room below, built into the seed-1 village through village.build_village(edit=...) exactly as
engine/sets.py builds hello_set, with engine/chickenfarm.py's machine (cooker) called LAST in the hook. Nothing in
engine/ is changed (engine/chickenfarm.py included).

    from films import lavachicken_set as LS
    v, ck = LS.build_set(scene)          # village.build_village(scene, seed=1, edit=LS.lavachicken_set) + CF.finish(v)
    D = LS.set_data(v, ck)               # anchors, yaws, paths, parts, cutaways, cameras, skies, lights, fills, cells
    st = Stage(scene, film, v, skies=LS.SKIES, sky=sky)     # copy LS.SKIES into films/lavachicken.py (SKIES = ...)
    ck.register(st)                      # chest and lava in st.cast: st.use(s, ck.chest, ck.lava) in every shot below
    LS.CAMERAS["b12"]                    # a suggested camera per beat (b01 .. b20; b02a/b, b05a/b/c): dict(pos, target,
                                         #   lens, fstop[, pos1 / target1 = where a move ends, focus, focus1 = a rack,
                                         #   ease], sky, what, see = cutaways it sees through); its still is
                                         #   out/test/lavachicken_set_<beat>_<what>[_<tag>].png (+ _zones.png)
    LS.LIGHTS["under"], LS.fill(st, v, "section", [(f0, f1)])   # torch levels / film-local fills of the stills

    $BPY -m films.lavachicken_set                 # the self-test (numbers, 3 s): the village's checks, every lc_* and
                                                  #   cooker_* standing anchor on solid ground with the body free,
                                                  #   every camera position (pos, pos1) outside every block and every
                                                  #   cutaway it does not see through, nothing flammable next to the
                                                  #   lava (the barn floor and the sign row counted), the cutaways,
                                                  #   light groups, sign text and the removed oak
    $BPY -m films.lavachicken_set b04 b12 ...     # the proof stills of these beats (one build per sky, one shot per
                                                  #   beat, 540x960, 16 samples, 2 threads, zones; 12-28 s a still here;
                                                  #   at most ~10 stills per call under timeout 290). b03s / b03su: the
                                                  #   crane's sky change from both sides. --res 270x480 --samples 8
                                                  #   --suffix _lo: scouting; --dry: where the heroes land only;
                                                  #   --palette / --palette-only: tools/palette_check on the stills;
                                                  #   b13:lift renders one tag of a beat

DECISIONS (each rendered and looked at)
  THE BARN is the story's player-built barn, NOT a vanilla stable template: the plains stables (plains_stable_1 9 x 16,
    plains_stable_2 7 x 17) are a 3-wide shed behind a fenced paddock with the door in a long SIDE wall; none holds the
    story's layout (a 5 x 7 interior with the coop along the west wall over the machine's tube, a trapdoor and ladder
    into the room under it, the door in the NORTH wall facing the wheat across the 3-block strip). It is built the
    way plains_stable_2 is (oak log posts at the corners and beside the door, a stair roof with a plank ridge, a pane
    in the walls) with oak plank walls, as the story asks: walls x -23..-17, y -24..-16 (7 x 9), floor of oak planks at
    z -1 (top z 0: flush with the grass and with Mom's hopper), walls z 0..3, roof stairs z 3 (eaves, one block out on
    all four sides) to z 6 (ridge planks at x -20, top z 7), gables of planks, the door (-20, -16) an OPEN oak door
    (static block, hinge right: the panel lies on the east jamb so the view in from the north-east is clear), panes at
    (-17, -18, 1), (-17, -22, 1), (-22, -24, 1), (-18, -24, 1), hay in the south-west corner, the coop fences and a
    lantern on the coop's north post (-21, -17, 1) (seen through the door from the wheat), the trapdoor (open) in the
    floor's south-east corner. A reviewer who wants the vanilla stable can have it only with another machine layout.
  THE OAK at (-14, -17) is taken out (sets.remove_tree): its canopy (x -16..-12) grew into the barn's east eave.
  THE WHEAT: the farm's three southern rows (y -11, -10, -9) are all ripe (age 7; b.allow("farm")); the village sets
    58 % ripe at random and the hook's ears were green.
  THE EARTH: the village's terrain is one block (grass at z -1). Under it the set puts dirt (z -2, -3) and stone (z
    -4 .. -10) in the box x -23..-13, y -26..-13: its WEST face (x -23) and SOUTH face (y -26) are the clean sections
    the cutaway cameras see (west of x -23 and south of y -26 there is nothing under the grass: the cameras of beats 3
    and 5a stand in that void, under cut-away grass). Terrain undersides are drawn over x -31..-10, y -36..-11.
  THE ROOM: air x -22..-18, y -23..-20, z -4..-2 (the floor top z -4 = F; the room's floor, walls and the south wall
    of stone bricks; its ceiling the barn floor's planks). 5 wide (the story said about x -22..-17: x -17 is its east
    wall, flush with the machine's end frame). The ladder at (-18, -23, -4..-2) on the east wall facing west, the open
    trapdoor above it (-18, -23, -1) in the barn's south-east corner: TWO blocks south of the chest stand, so a farmer
    at the chest turns round and climbs (beat 16 sees chest, sign and ladder from one place); the story's south-west
    corner would have put the ladder 4 blocks away and behind every chest camera. One hanging lantern (-20, -21, -2),
    light group lc_room.
  THE MACHINE: CF.cooker(b, dispenser=(-22, -18, -4), facing="east", front="south", length=4, tube=3, coop=1), the
    module's defaults otherwise (sign text "Lava / Chicken" on the east board u 4, chest, bounce False). From the room
    the dispenser is on the LEFT. Slabs x -21..-18 at y -18 (top z -3.5), lava over them (underside z -3.0), glass y
    -19 z -4, signs y -19 z -3, cap z -2, collection hoppers z -5, the feed hopper (-18, -19, -5) into the chest
    (-18, -20, -5) sunk in the room floor (top z -4.125); the tube (-22, -18, -3..-1), the coop bowls (-22, -19..-17,
    -1) (hens stand at z -0.3125), the back wall y -17, the end wall x -17.
  LAVA SAFETY: stone over the lava and over the signs (the module's cap z -2), then the barn's floor planks at z -1:
    LavaFluid.randomTick stops at the first block that blocks motion (the cap) and finds no air; the self-test checks
    every neighbour column of the lava.

THE SKIES (copy into films/lavachicken.py; Blender azimuth: degrees counter-clockwise from east)
    dawn   dict(preset="golden", az=62, el=27, bloom=1.0, grade="warm")     beats 1, 2, 4, 5a and the crane's start:
           the series' golden sun in the north-north-east (compass bearing 28), as the story asks. CHECKED on stills
           (out/test/lavachicken_scout_over_dawn.png, _overN_dawn.png, 540x960): house_g's shadow falls south-west of
           it onto the grass south of house_g and does NOT reach the barn; the barn's north wall (the door, the hook)
           is in full sun, its own shadow falls south-west; the strip's grass is lit. The hook (b01) and 'Wheat.' (b02a)
           have the sun 130-150 degrees off the lens (from behind the right shoulder): the north wall is lit from the
           front-right, the wheat's shadows fall away from the lens; this is the price of a door that faces the sun
           (see the beats). b02b (the farmer) has it 62 degrees off: side light on his right cheek.
    under  dict(preset="dusk", az=187, el=5, key=0.0, ambient=0.0, bloom=1.3, grade="neutral", haze=0.0)
           everything below the ground (Two Apples' 'under', = chickenfarm.UNDER): the machine's lava lights, the room
           lantern, nothing else. The crane changes to it inside the shot (THE CRANE below).

WHERE EVERY BEAT IS FILMED (stills: out/test/lavachicken_set_<beat>_<what>[_<tag>].png and _zones.png; x / y % of
the frame from the top-left, as the stills' report printed them)
  b01  hook, dawn: in the farm's southern wheat row at its east end, 28 mm f/2.8, lens 0.1 over the ears, a slow push
       west (pos -> pos1, the aim swinging 5 degrees south): ripe ears across the bottom third and the right edge
       (soft), the barn's north wall on the left receding, its open door x 19 / y 52 (the lantern just inside it is
       NOT visible as a glow at this angle: the open panel and the jamb), roof eave and sky above. The story's lens
       bearing 270 cannot hold the door (29 degrees off it from anywhere in the wheat): the end aim is bearing 237.
  b02a 'Wheat. A barn.', dawn: in the wheat's third row at the farm's west end (over the west frame log), 35 mm f/2,
       looking south-south-east across the two southern rows at the barn's door: ears close at the lower left, sharp
       on 'Wheat.' (focus), the rack (focus1) to the door (x 48 / y 57): the plank wall, its log posts and the dark
       doorway. Tags "" and "door". The story's east-looking 50 mm cannot hold ears and door in one frame (they are
       on opposite sides of the strip, 50-110 degrees apart from anywhere near both); the barn reads as a wall with
       a door, not as a building (its roof is above the frame).
  b02b the farmer, dawn: from beside the barn's north-west corner, 50 mm f/2.8 looking east along the strip: the bearded
       farmer walks toward the lens on path lc_strip with seeds in his right hand (animals.hand_item), face x 60 /
       y 47 at 3.9 blocks (head about 13 % of the width; the beard reads), the barn wall at the right, house_g's
       cobblestone behind, sun on his right cheek. Palette: stone 0.96, shirt hue 178, trousers min 32: ok.
  b03  the crane, dawn -> under: x -20, y -30 (in the void under the cut-away grass, 4 blocks south of the section
       plane y -26), 24 mm f/8, linear from z 14 (aim (-18.5, -6, 0.5): over the barn roof to the ripe wheat and the
       village, the barn ridge leading in; tag start) straight down to z -3.1 (aim (-20, -19, -3.2)): the grass edge,
       then the section (grass block row, dirt beside the window, stone below) slides up, the barn leaves at the top,
       and the window (the room's south wall and two blocks of earth cut away: lc_crane) shows the room: lantern,
       the sign row, the glowing slot with four chicks at y 49 % (tag end). See THE CRANE.
  b04  Mom lays, dawn: inside the barn, 32 mm f/2.4 from over the coop's east fence (2.15 above the floor, 30
       degrees down): Mom (white, facing north-east: profile) in the middle bowl x 67 / y 39, hen3 behind her, the
       brown hen soft at the lower left (x -2: off the safe area, only her back), the bowls and their rims visible (the
       egg pops out of the bowl in view). HEN HEIGHT DOES NOT WORK: the hens stand 0.31 below the floor in the bowls,
       the fence rails (0.375-0.56, 0.75-0.94 above the floor) cross their heads from any lens at their height.
  b05a the tube, dawn: from the west in the void (x -27.5, z -1.4), 65 mm f/4, tilt from aim z -0.55 to z -1.4,
       see lc_west + cooker_west: the barn's west wall and floor edge above, Mom's hopper in a notch of the floor, the
       column of three hoppers in a one-block slot through the dirt, ending with the lowest hopper (the lava shows in
       its gaps: it stands beside the first lava block) and the dispenser's back OUT of frame. Fill "tube" (80 W,
       shadowless) on the slot.
  b05b the egg, under: from the room's south-west, 20 mm f/2.8 at chick height, locked: the slot whole, the mouth at the
       left edge (x 7), Gary x 18, the newborn at the end wall x 82 (the safe area's edge); chicks about 5 % of the
       width. Tags egg (launch + 3) and hatch (hit + 2, the burst at the wall, the newborn on the slab). The east
       board's "Lava / Chicken" is in frame at the top right, small but readable: see THE SIGN.
  b05c 'That's how you get a me', under: the push's end: 50 mm f/2 through the middle of slab 4's glass at the newborn
       at the end wall, turned 25 degrees to the lens: x 50 / y 38, the lava's underside a finger above it, the glass's
       top bar soft at the top, the board out of frame (the frame's top edge under it).
  b06  the nursery whole, under: 28 mm f/4 from the room's south-east at chick height: four chicks in the glowing band,
       Gary at the west end, the narrator at the east end (x 78), the lantern soft at the top left; the east board is
       at the frame's right edge, cut. Stone 0.94, planks 0.60: ok.
  b07  the ceiling, under: 20 mm from the end wall's column (see cooker_end; lens 0.1 into it, so the frame's bottom
       sees the slab, not the column's dark floor), tilt up: the narrator within a block, the lava's underside over
       half the frame (start) to more (end).
  b08  feeding, under: chickenfarm's feed camera (inside the slot's front half at slab height), 24 mm f/5.6: the farmer
       at cooker_window_2, seeds, the arm swing, his bearded face x 50 / y 48 under the lava's front edge; a sign post
       at the left. Shirt hue 175, trousers min 67, stone 0.94: ok.
  b09  'grow up', under: 50 mm f/2, near the glass at the east end: start on the narrator (x 51 / y 41: in strict
       profile, its eye not visible: turn it 20-30 degrees toward the lens), end on Gary at the west end (x 47 / y 45),
       a rack (focus -> focus1) and a 56-degree pan: the stills are both ends at rest (ease smooth); the film's pan must
       be slower than 1.5 s or it smears.
  b10  close on Gary, under: 24 mm f/2.8 at slab height 0.6 off slab 1's glass, aimed 22 degrees east of north: Gary
       (tip_yaw('end') = facing the room) x 32 / y 44, about 14 % of the width, one yellow chick behind him to the
       right; the dispenser's frame column a thin dark band at the left edge.
  b11  same camera locked: tags grown (CF.grow_up on f0 + 4: the warm hen's head and back inside the lava, legs and
       belly under it) and burn (next tick + 6: red, the flames, tipping along the slot to the right).
  b12  'back', under: chickenfarm's v_take camera (inside the slot's east end, front half, 24 mm f/4): the farmer at
       the chest, the open lid, the drumstick in his hanging right hand (focus), his face x 54 / y 42; the ladder and
       the room's back wall behind him. Stone 0.96, shirt 175: ok.
  b13  'held him up to his face', under: 45 mm f/4 from his front-left (the room's front row, 1.85 above the floor),
       the farmer turned 0.45 rad west of the chest stand's yaw: face x 53 / y 29, beard sharp, the drumstick hanging
       (tag "") and at his mouth (tag lift: CF.consume from f0 + 8); stone wall behind, no ladder in frame, no sign.
       Stone 0.95, shirt 174, trousers 46: ok.
  b14  'a hug', under: inside the slot's back half at the east end, 35 mm f/2.8, lens 0.1 above the slab: the farmer
       eating (face x 50 / y 46) under the lava's front edge, the narrator a soft yellow block at the LEFT third. NOT
       the story's picture (the narrator in the lower middle, his face in the upper half): from inside the slot the
       lava's front edge (z -3.0 at y -18) and the chick's head (top z -3.125, 0.4-0.8 from the lens) leave a window
       of about 4 degrees between them for his face; with the chick between lens and face it covers the face, so it
       stands beside the line. His face is small (24 % of the width).
  b15  'on the inside', under: beat 13's side, 50 mm f/4, tilt from his face (start) to his stomach (end: the head
       leaves the top). Stand-in artifact: the drumstick shows in his hand at the shot's start (CONTRACT: hold() items
       come back at shot starts; the film uses consume()'s empty hand).
  b16  'a new name', under: knee height in the room's south-west, 40 mm f/2.8, a pan from the farmer at the ladder
       (start: his back to us, the ladder over him, the lantern) to the chest in the floor and the east sign above it
       (end: the board x 38 / y 33 with its words, the glass and lava under it, the chest's lid a sliver at the bottom);
       rack focus to the board.
  b17  the sign insert, under: straight on at the board's height, 50 mm f/4 from 3.6 blocks: "Lava / Chicken" readable,
       the board x 16-84 % at y 42-55 % (the boards of the four signs touch: the neighbour's fills the left edge), the
       lava between the posts below it, the glass and slot under that. Stone 0.95: ok.
  b18  'eating all my seeds', under: 20 mm from the end wall's column at chick height: the narrator on slab 3 (x 78 /
       y 48, its back half to the lens), the farmer at cooker_window_2 feeding it: his arm and seeds soft at the left
       edge (hand x 6: outside the safe area; a 50-60 mm lens cannot hold him, the window is 30-40 degrees off the
       slot's axis from the end column), the sparkle's tip at the left.
  b19  'almost tall enough', under: chickenfarm's v_profile camera (50 mm f/2.8 from the end column): the narrator on
       slab 3 turned 25 degrees to the lens, x 50 / y 49, the underside right over its back. Stone 0.97: ok.
  b20  the close-up, under: 100 mm f/2 from the room at the narrator's eye level through slab 4's glass: x 50 / y 46,
       the glass's top bar soft over its head and the lava's front above it; no streak texel on its eyes on the still;
       the board is above the frame. Stone 0.98: ok.

THE CRANE (beat 3) AND ITS SKY CHANGE
  The section is the fill's south face (y -26): grass row on top, dirt and stone; the window is lc_crane: the room's
  south wall and the two rows of earth in front of it (x -22..-18, y -26..-24, z -4..-2) and the grass over the void
  (x -23..-17, y -33..-27, z -1: the camera's column and its view up), so the camera passes the grass layer in the
  open. crane_switch_frame(scene, shot) (after Stage.finish, the real camera) or crane_switch_planned(shot) (from the
  spec, linear) gives the frame on which the grass edge GRASS_EDGE (-20, -26, 0) leaves the top of the frame: with
  CAMERAS["b03"]'s linear descent that is the shot's LAST frame (the camera reaches the room level as it leaves).
  MEASURED (270x480 stills, mean grey of the frame / its top fifth / the room / bottom fifth / left eighth): the last
  dawn frame 67.6 / 27.4 / 113.7 / 116.5 / 15.4; the same moment under 'under' WITHOUT help 21.8 / 0.1 / 102 / 0.1 /
  0.1 (the section drops to black: the dawn build lights it with the look's shadowless ground-bounce lamps, the under
  build has none). FILLS["section"] (an area light 8 x 4 facing the section from y -29, z -4.6, 250 W, shadowless,
  keyed on from the switch frame to the end of the shot only) gives 84.4 / 50.9 / 112.3 / 119.0 / 50.9: the section's
  stone and the room within 3 %, the window's earth reveal (top fifth, left eighth) brighter than at dawn (27 -> 51, 15
  -> 51). Stills: lavachicken_set_b03_crane_end.png (dawn), _b03e_crane_under_end.png (under + fill),
  lavachicken_tune_*.png (the tuning). The story's fallback stays available: a hard cut on 'Technically.' from the
  crane (dawn) to the room level (under), which needs neither the switch nor the fill.

THE SIGN (the reveal of beats 16-17)
  The east board reads "Lava / Chicken" from the room at every distance used here; it is readable in b05b (top right,
  small) and b16's end, soft or out of frame in b05c, b06 (cut at the edge), b09, b10, b20, and never seen from inside
  the slot (blank backs). sign_written(st, ck, frame) is an OPTION the story does not use: the words appear on `frame`
  (a player edits a sign at any time; the farmer naming Gary after the fact), so every earlier shot shows a blank
  board. Without it, keep b05b's board out (aim lower / f/2) or accept it small.

ANCHORS (D["anchors"][name] = (x, y, z), D["yaws"][name]; the module's cooker_* are in its docstring)
    lc_strip_east     (-10.60, -14.00, 0.0)  yaw -1.55  b02b: the farmer's start, between the farm and house_g
    lc_strip_stop     (-20.90, -14.20, 0.0)  yaw  1.59  b02b: where he stops, 3 blocks from the lens
    lc_door_out       (-19.50, -15.25, 0.0)  yaw  3.14  outside the barn door, facing in (south)
    lc_door_in        (-19.50, -17.00, 0.0)  yaw  3.14  just inside it
    lc_barn_mid       (-19.50, -19.50, 0.0)  yaw -2.21  the barn floor, facing the coop
    lc_ladder_foot    (-17.50, -22.50, -4.0) yaw  1.57  the room floor at the ladder, facing it (east)
    lc_room_mid       (-20.00, -21.50, -4.0)            lc_room_west (-21.50, -21.60, -4.0)
    targets: lc_ladder_top_target (-17.5, -22.5, 0.0) (the trapdoor), lc_barn_door_target (-19.5, -15.5, 1.0),
             lc_barn_lantern_target (-20.5, -16.5, 1.35), lc_room_lantern_target (-19.5, -20.5, -1.5)
    the module's, used as they are: cooker_window_1..3 (-20 / -19 / -18, -19.4, -4.0) facing the glass,
    cooker_chest_stand (-17.5, -20.8, -4.0), cooker_chick_<u>[_front|_back] (x -20.5 .. -17.5, y -17.5 / -17.78 /
    -17.22, z -3.5), cooker_hen_center (-21.5, -17.5, -0.3125) (Mom), _hen_front_1_center (y -18.5) (the brown hen),
    _hen_back_1_center (y -16.5), cooker_dispenser_target, _wall_target, _ceiling_target, _sign_target (-17.5, -18.5,
    -2.17). ck.tip_yaw("end") = 0.0 (facing the room: tips toward the end wall, along the slot).
  PATHS: lc_strip (-10.6, -14.0) -> (-15.0, -14.1) -> (-20.9, -14.2) on the grass strip; lc_ladder_to_window
    (-17.5, -22.5, -4) -> (-18.6, -20.6, -4) -> (-19.0, -19.45, -4) (the ladder's foot to window 2).

THE PARTS (D["parts"])
    cooker     the Cooker (CF.finish): chest (fixtures.Chest, opens 12 frames), lava (fixtures.Fluid with the module's
               four lights), sign_text (the words' object: sign_written), glass, hoppers (collect_1..4, feed, tube_1..3,
               coop_back_1, coop_front_1), back_fill (unused: no shot is from behind)
    barn_door  (-20, -16): a static OPEN oak door; trapdoor (-18, -23, -1): a static OPEN oak trapdoor over the ladder
               (-18, -23, -4..-2). Nothing in the set moves but the module's parts.
  CUTAWAYS (Stage.see_through; never open the film on a see-through shot): lc_crane (beat 3), lc_west + cooker_west
    (beat 5a), cooker_end (beats 7, 18, 19), cooker_back / cooker_glass (unused).

LIGHT (LIGHTS, FILLS; as the stills were rendered)
    farm   Stage.lights scale 1.0, near the barn door, radius 24 (daylight: the barn's lantern lc_barn at its level)
    barn   scale 1.0, near the coop, radius 16 (beats 4, 5a)
    under  scale 0.0 (no village light), groups {"lc_room": 1.0} (the room's lantern); the machine's lava lights at the
           module's defaults (CEILING / FRONT / BOARD / GLASS watts), st.use(s, ck.chest, ck.lava)
    fills  fill(st, v, name, shots): "tube" (beat 5a: 80 W shadowless point light in front of the section's slot),
           "section" (beat 3: the area light after the sky change, see THE CRANE). Hidden outside the shots named.
  Palette (tools/palette_check on the stills, --palette-only): every check passes on b01, b02b, b04, b06, b08, b12,
  b13 (both tags), b17, b19, b20: lit stone G/R 0.94-0.98, planks s 0.49-0.66, Steve's shirt hue 174-178, trousers min
  32-67.

NOT VERIFIED / LEFT TO THE DIRECTORS
    - Stills only (one or two frames per beat; the stand-ins are single poses). No move, push, pan, walk, climb or
      eating was watched in motion; nothing went through render.py. The crane's switch frame is the LAST frame with
      the suggested linear descent: an eased crane must recompute it (crane_switch_frame after Stage.finish).
    - The section fill is measured on 270x480, 8-sample stills at one frame pair; the reveal's earth still brightens.
    - b14, b18 do not give the story's exact picture (reasons above); b02a's barn reads as a wall; b01's lantern does
      not glow visibly through the door; b05b's chicks are 5 % of the width and its board readable.
    - engine/players.py has no ladder climb (no 'ladder' / 'climb' in it): beats 8 and 16 need one, film-local.
    - Only the house_g shadow and the barn's own were looked at for the morning sun; nothing was measured on the farm.
    - The barn is not a vanilla template (THE BARN above).
"""
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import chickenfarm as CF      # noqa: E402
from engine import village                # noqa: E402

FPS = 24

# ------------------------------------------------------------------------------------------------------------------
# the skies the set was scouted under (copy into films/lavachicken.py; Blender azimuth: degrees ccw from east)
# ------------------------------------------------------------------------------------------------------------------
SKIES = {
    "dawn": dict(preset="golden", az=62.0, el=27.0, bloom=1.0, grade="warm"),
    "under": dict(preset="dusk", az=187.0, el=5.0, key=0.0, ambient=0.0, bloom=1.3, grade="neutral", haze=0.0),
}

# ------------------------------------------------------------------------------------------------------------------
# where everything is (Blender blocks: +X east, +Y north, +Z up; the grass top is z 0)
# ------------------------------------------------------------------------------------------------------------------
DISPENSER = (-22, -18, -4)        # the machine's dispenser cell; the slot runs east (x -21..-18), the room is south
F = DISPENSER[2]                  # -4: the slab cells / the room's floor TOP (the room's floor blocks are at F - 1)
LENGTH, TUBE, COOP = 4, 3, 1
BARN = (-23, -24, -17, -16)       # x0, y0, x1, y1 of the barn's walls (incl.): 7 x 9, interior x -22..-18, y -23..-17
BARN_FLOOR = -1                   # the barn's floor blocks (top z 0, flush with the grass and Mom's hopper)
WALL_TOP = 3                      # walls z 0..3; the roof's stairs z 3 (eaves) .. 6 (ridge planks at x -20)
DOOR = (-20, -16)                 # the barn's door cell (north wall), z 0..1, open
ROOM = (-22, -23, -18, -20)       # x0, y0, x1, y1 of the room's air (z F .. F + 2); walls stone bricks around it
LADDER = (-18, -23)               # the ladder (z F .. F + 2, on the room's east wall) and the open trapdoor above it
ROOM_LANTERN = (-20, -21, F + 2)  # hanging from the barn floor
BARN_LANTERN = (-21, -17, 1)      # on the coop's north fence post: seen through the open door from the wheat
COOP_FENCES = [(-21, -19), (-21, -18), (-21, -17), (-22, -20), (-21, -20)]
HAY = [(-22, -23, 0), (-21, -23, 0), (-22, -22, 0), (-22, -23, 1)]
FILL = (-23, -26, -13, -13, -10)  # x0, y0, x1, y1, z_bottom of the earth put under the one-block terrain: its WEST
#                                   face (x -23) and SOUTH face (y -26) are the clean sections the cutaway cameras see
OAK = (-14, -17)                  # the village oak whose canopy would grow into the barn's east eave: taken out

# the cutaways of this set (CF.cut, before the cooker): lc_crane = the grass between the crane's column and the
# room's south wall + that wall's middle (the window into the room); lc_west = the barn floor's edge over the tube
CRANE_CUT = ([(x, y, -1) for x in range(-23, -16) for y in range(-33, -26)]
             + [(x, y, z) for x in range(-22, -17) for y in range(-26, -23) for z in range(F, F + 3)])
SECTION_Y = FILL[1]               # -26: the plane of the crane's section (grass block, dirt, stone) with its window
WEST_CUT = ([(-23, -18, BARN_FLOOR)]
            + [(x, y, -1) for x in range(-29, -23) for y in range(-20, -15)])
RIPE_ROWS = (-11, -10, -9)        # the farm's three southern rows of wheat all ripe (age 7): the hook and beat 2


def _barn(b):
    """The player's barn (after the vanilla plains_stable_2: oak log frame, stair roof with a plank ridge; walls of
    oak planks), its door open toward the wheat, the coop fences, the lantern on the corner post, hay, the
    trapdoor."""
    w = b.w
    x0, y0, x1, y1 = BARN
    log = ("oak_log", {"axis": "y"})
    for x in range(x0, x1 + 1):                                  # the floor (the module's hoppers replace 3 of it)
        for y in range(y0, y1 + 1):
            b.clear_plants(x, y)
            w.set(x, y, BARN_FLOOR, "oak_planks")
    posts = {(x0, y0), (x1, y0), (x0, y1), (x1, y1), (x0, -20), (x1, -20), (-21, y1), (-19, y1), (-20, y0)}
    for z in range(0, WALL_TOP + 1):
        for x in range(x0, x1 + 1):
            for y in (y0, y1):
                if (x, y) in posts:
                    w.set(x, y, z, *log)
                else:
                    w.set(x, y, z, "oak_planks")
        for y in range(y0 + 1, y1):
            for x in (x0, x1):
                if (x, y) in posts:
                    w.set(x, y, z, *log)
                else:
                    w.set(x, y, z, "oak_planks")
    # the door, open (a static block: the film never shuts it)
    dx, dy = DOOR
    w.set(dx, dy, 0, "oak_door", {"facing": "south", "half": "lower", "hinge": "right", "open": "true",
                                  "powered": "false"})
    w.set(dx, dy, 1, "oak_door", {"facing": "south", "half": "upper", "hinge": "right", "open": "true",
                                  "powered": "false"})
    # windows: two panes in the east wall, one each side of the south wall's post
    for c in ((x1, -18, 1), (x1, -22, 1), (-22, y0, 1), (-18, y0, 1)):
        w.set(c[0], c[1], c[2], "glass_pane")
    # the gables (north and south)
    for y in (y0, y1):
        for x in range(x0 + 1, x1):
            w.set(x, y, 4, "oak_planks")
        for x in range(x0 + 2, x1 - 1):
            w.set(x, y, 5, "oak_planks")
    # the roof: eaves at z 3 one block out, stepping in to the ridge at z 6; one block of overhang at both gables
    mid = (x0 + x1) // 2
    for y in range(y0 - 1, y1 + 2):
        for k, z in enumerate(range(WALL_TOP, WALL_TOP + 4)):
            xw, xe = x0 - 1 + k, x1 + 1 - k
            if xw < mid:
                w.set(xw, y, z, "oak_stairs", {"facing": "east", "half": "bottom", "shape": "straight",
                                               "waterlogged": "false"})
                w.set(xe, y, z, "oak_stairs", {"facing": "west", "half": "bottom", "shape": "straight",
                                               "waterlogged": "false"})
        w.set(mid, y, WALL_TOP + 3, "oak_planks")
    # inside: the coop's fences (the module puts the three hoppers in the floor at x -22, y -19..-17), the lantern on
    # the corner post, hay in the south-west corner, the open trapdoor over the ladder in the south-east
    for x, y in COOP_FENCES:
        w.set(x, y, 0, "oak_fence")
    b.torch(BARN_LANTERN, "lantern", {"hanging": "false"}, group="lc_barn")
    for c in HAY:
        w.set(c[0], c[1], c[2], "hay_block", {"axis": "y"})
    lx, ly = LADDER
    w.set(lx, ly, BARN_FLOOR, "oak_trapdoor", {"facing": "west", "half": "top", "open": "true", "powered": "false",
                                               "waterlogged": "false"})
    for x in range(x0 - 1, x1 + 2):                               # nothing grows against the walls
        for y in range(y0 - 1, y1 + 2):
            b.clear_plants(x, y)
            b.reserved.add((x, y))


def _earth_and_room(b):
    """The earth under the one-block terrain (dirt two blocks, then stone) in the box FILL, and the basement room
    dug into it: stone bricks, the barn floor its ceiling, the ladder up to the trapdoor, one hanging lantern."""
    w = b.w
    x0, y0, x1, y1, zb = FILL
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(zb, -1):
                if w.get(x, y, z) is None:
                    w.set(x, y, z, "dirt" if z >= -3 else "stone")
    rx0, ry0, rx1, ry1 = ROOM
    for x in range(rx0 - 1, rx1 + 2):                             # walls and floor, then the air
        for y in range(ry0 - 1, ry1 + 2):
            for z in range(F - 1, F + 3):
                if y == ry1 + 1:                                  # the front (y -19) is the machine's
                    continue
                w.set(x, y, z, "stone_bricks")
    for x in range(rx0, rx1 + 1):
        for y in range(ry0, ry1 + 1):
            for z in range(F, F + 3):
                w.set(x, y, z, None)
    lx, ly = LADDER
    for z in range(F, F + 3):
        w.set(lx, ly, z, "ladder", {"facing": "west", "waterlogged": "false"})
    b.torch(ROOM_LANTERN, "lantern", {"hanging": "true"}, group="lc_room")


def _anchors(b, out):
    """This film's own standing spots and look targets (lc_*), beside the module's cooker_* ones."""
    def put(name, pos, yaw=None):
        out[name] = b.anchor(name, pos, yaw)

    put("lc_strip_east", STRIP[0], village.yaw_to(STRIP[0], STRIP[-1]))
    put("lc_strip_stop", STRIP[-1], village.yaw_to(STRIP[-1], STRIP[0]))
    put("lc_door_out", (DOOR[0] + 0.5, DOOR[1] + 0.75), math.pi)            # facing south, into the barn
    put("lc_door_in", (DOOR[0] + 0.5, DOOR[1] - 1.0, 0.0), math.pi)
    put("lc_barn_mid", (-19.5, -19.5, 0.0), village.yaw_to((-19.5, -19.5), (-21.5, -18.0)))
    put("lc_ladder_foot", (LADDER[0] + 0.5, LADDER[1] + 0.5, float(F)), math.pi / 2)    # facing east, the ladder
    put("lc_room_mid", (-20.0, -21.5, float(F)), 0.0)
    put("lc_room_west", (-21.5, -21.6, float(F)), 0.0)
    put("lc_ladder_top_target", (LADDER[0] + 0.5, LADDER[1] + 0.5, 0.0))
    put("lc_barn_door_target", (DOOR[0] + 0.5, DOOR[1] + 0.5, 1.0))
    put("lc_barn_lantern_target", (BARN_LANTERN[0] + 0.5, BARN_LANTERN[1] + 0.5, 1.35))
    put("lc_room_lantern_target", (ROOM_LANTERN[0] + 0.5, ROOM_LANTERN[1] + 0.5, ROOM_LANTERN[2] + 0.5))


STRIP = [(-10.6, -14.0), (-15.0, -14.1), (-20.9, -14.2)]      # Steve's walk along the strip from the village (east)


def lavachicken_set(b):
    """THE HOOK (village.build_village(edit=...)): the barn, the earth under it, the basement room, the cutaways,
    then engine.chickenfarm's machine (cooker LAST). Returns Village.sets["lavachicken"]."""
    from engine import sets
    tree = b.tree_at(*OAK)
    if tree is not None:
        sets.remove_tree(b, tree)
    _earth_and_room(b)
    _barn(b)
    b.allow("farm")                                # the southern rows of the village's wheat, ripe
    w = b.w
    for (x, y, z), sid in list(w.blocks.items()):
        if y in RIPE_ROWS and w._states[sid][0] == "wheat":
            w.set(x, y, z, "wheat", {"age": "7"})
    for x in range(-26, -9):                       # the strip and the crane's ground: no plants at the lenses
        for y in range(-15, -12):
            b.clear_plants(x, y)
    for x in range(-25, -14):
        for y in range(-31, -24):
            b.clear_plants(x, y)
            b.reserved.add((x, y))
    for c in CRANE_CUT + WEST_CUT:                 # nothing may float over a cut cell
        if c[2] == -1:
            b.clear_plants(c[0], c[1])
            b.reserved.add((c[0], c[1]))
    b.show_undersides(FILL[0] - 8, FILL[1] - 10, FILL[2] + 3, FILL[3] + 2)
    CF.cut(b, "lc_crane", CRANE_CUT)
    CF.cut(b, "lc_west", WEST_CUT)
    paths = {}
    paths["lc_strip"] = b.path("lc_strip", STRIP)
    paths["lc_ladder_to_window"] = b.path("lc_ladder_to_window", [
        (LADDER[0] + 0.5, LADDER[1] + 0.5, float(F)), (-18.6, -20.6, float(F)), (-19.0, -19.45, float(F))])
    res = CF.cooker(b, dispenser=DISPENSER, facing="east", front="south", length=LENGTH, tube=TUBE, coop=COOP)
    anchors = {}
    _anchors(b, anchors)
    out = dict(cooker=res, anchors=anchors, paths=paths, oak_removed=tree is not None)
    b.v.sets["lavachicken"] = out
    return out


def set_data(v, ck):
    """What the film plans from, as data (films/lavachicken_common.py calls it once after build_set): dict(anchors,
    yaws, paths, parts, cutaways, cameras, skies, lights, fills, cells). anchors / yaws: every lc_* and cooker_*
    standing spot and look target; parts: the things that move or change (the Cooker and its chest, lava, sign text,
    glass, hoppers; the barn door (static, open), the trapdoor (static, open), the ladder cells); cells: the set's
    block positions the directors stage against."""
    names = sorted(n for n in v.anchors if n.startswith(("lc_", "cooker_")))
    return dict(
        anchors={n: v.anchors[n] for n in names},
        yaws={n: v.yaws[n] for n in names if n in v.yaws},
        paths={n: v.paths[n] for n in ("lc_strip", "lc_ladder_to_window")},
        parts=dict(cooker=ck, chest=ck.chest, lava=ck.lava, sign_text=ck.sign, glass=ck.glass, hoppers=ck.hoppers,
                   back_fill=ck.back_fill, barn_door=DOOR, trapdoor=(LADDER[0], LADDER[1], BARN_FLOOR),
                   ladder=[(LADDER[0], LADDER[1], z) for z in range(F, F + 3)]),
        cutaways=sorted(k for k in v.cutaways if k.startswith(("lc_", "cooker_"))),
        cameras={k: dict(c) for k, c in CAMERAS.items()},
        skies={k: dict(c) for k, c in SKIES.items()},
        lights={k: dict(c) for k, c in LIGHTS.items()},
        fills={k: dict(c) for k, c in FILLS.items()},
        cells=dict(barn=BARN, barn_floor=BARN_FLOOR, door=DOOR, room=ROOM, room_floor_top=F, ladder=LADDER,
                   room_lantern=ROOM_LANTERN, barn_lantern=BARN_LANTERN, coop_fences=list(COOP_FENCES), hay=list(HAY),
                   fill=FILL, section_y=SECTION_Y, dispenser=DISPENSER, machine=ck.cells),
    )


def build_set(scene):
    """The village of "Lava Chicken": seed 1 with lavachicken_set in its hook, then chickenfarm.finish(v).
    Returns (Village, Cooker)."""
    v = village.build_village(scene, seed=1, edit=lavachicken_set)
    ck = CF.finish(v)
    return v, ck


# ------------------------------------------------------------------------------------------------------------------
# A SUGGESTED CAMERA FOR EVERY BEAT: dict(pos, target, lens, fstop[, pos1 / target1: where a move ends], focus,
# sky, what, see = cutaways it sees through). Each one rendered at 540x960 / 16 samples with --zones:
# out/test/lavachicken_set_<beat>_<what>[_<tag>].png (+ _zones.png)
# ------------------------------------------------------------------------------------------------------------------
CAMERAS = {
    "b01": dict(pos=(-12.45, -9.6, 2.05), target=(-21.0, -13.1, 1.35), pos1=(-13.45, -9.75, 2.05),
                target1=(-21.0, -14.6, 1.2), lens=28.0, fstop=2.8, focus=(-19.5, -15.8, 1.0), sky="dawn",
                what="hook"),
    "b02a": dict(pos=(-22.55, -9.35, 2.0), target=(-19.6, -15.5, 1.5), lens=35.0, fstop=2.0,
                 focus=(-21.5, -10.5, 1.7), focus1=(-19.5, -15.6, 1.1), sky="dawn", what="wheat"),
    "b02b": dict(pos=(-23.6, -13.9, 1.45), target=(-15.0, -14.1, 1.55), lens=50.0, fstop=2.8, sky="dawn",
                 what="farmer"),
    "b03": dict(pos=(-20.0, -30.0, 14.0), target=(-18.5, -6.0, 0.5), pos1=(-20.0, -30.0, F + 0.9),
                target1=(-20.0, -19.0, F + 0.8), lens=24.0, fstop=8.0, sky="dawn", what="crane",
                see=("lc_crane",), ease="linear"),
    "b04": dict(pos=(-20.25, -19.0, 2.15), target=(-21.45, -17.55, 0.05), lens=32.0, fstop=2.4, sky="dawn",
                what="coop"),
    "b05a": dict(pos=(-27.5, -17.5, -1.4), target=(-22.0, -17.5, -0.55), pos1=(-27.5, -17.5, -1.4),
                 target1=(-22.0, -17.5, -1.4), lens=65.0, fstop=4.0, sky="dawn", what="tube",
                 see=("lc_west", "cooker_west")),
    "b05b": dict(pos=(-19.0, -22.8, F + 0.62), target=(-18.79, -18.81, F + 0.66), lens=20.0, fstop=2.8,
                 focus=(-18.5, -17.5, F + 0.7), sky="under", what="egg"),
    "b05c": dict(pos=(-17.83, -20.42, F + 0.62), target=(-17.15, -17.5, F + 0.55), lens=50.0, fstop=2.0,
                 focus=(-17.15, -17.5, F + 0.7), sky="under", what="me"),
    "b06": dict(pos=(-18.3, -22.8, F + 0.65), target=(-19.6, -17.6, F + 0.6), lens=28.0, fstop=4.0, sky="under",
                what="nursery"),
    "b07": dict(pos=(-16.9, -17.5, F + 0.72), target=(-21.0, -17.5, F + 0.8), pos1=(-16.9, -17.5, F + 0.72),
                target1=(-21.0, -17.5, F + 1.45), lens=20.0, fstop=4.0, focus=(-17.7, -17.55, F + 0.7), sky="under",
                what="ceiling", see=("cooker_end",)),
    "b08": dict(pos=(-18.75, -17.55, F + 0.56), target=(-19.0, -19.4, F + 1.55), lens=24.0, fstop=5.6,
                sky="under", what="feed"),
    "b09": dict(pos=(-17.45, -19.7, F + 0.62), target=(-17.5, -17.8, F + 0.68), pos1=(-17.6, -19.75, F + 0.62),
                target1=(-20.5, -17.75, F + 0.68), lens=50.0, fstop=2.0, focus=(-17.5, -17.78, F + 0.7),
                focus1=(-20.5, -17.6, F + 0.7), sky="under", what="push"),
    "b10": dict(pos=(-21.0, -19.6, F + 0.6), target=(-19.50, -15.89, F + 0.62), lens=24.0, fstop=2.8,
                focus=(-20.5, -17.5, F + 0.7), sky="under", what="gary"),
    "b12": dict(pos=(-17.22, -17.58, F + 0.58), target=(-17.38, -20.6, F + 1.15), lens=24.0, fstop=4.0,
                focus=(-17.15, -20.75, F + 0.85), sky="under", what="take"),
    "b13": dict(pos=(-20.6, -19.45, F + 1.85), target=(-17.5, -20.75, F + 1.05), lens=45.0, fstop=4.0,
                focus=(-17.55, -20.6, F + 1.55), sky="under", what="hug"),
    "b14": dict(pos=(-17.42, -17.12, F + 0.6), target=(-17.5, -20.8, F + 1.45), lens=35.0, fstop=2.8,
                focus=(-17.5, -20.6, F + 1.6), sky="under", what="eat"),
    "b15": dict(pos=(-19.6, -19.5, F + 1.75), target=(-17.5, -20.8, F + 1.45), pos1=(-19.6, -19.5, F + 1.65),
                target1=(-17.5, -20.8, F + 0.7), lens=50.0, fstop=4.0, sky="under", what="inside"),
    "b16": dict(pos=(-21.7, -22.85, F + 0.75), target=(-17.6, -22.6, F + 1.3), target1=(-17.5, -18.95, F + 0.9),
                lens=40.0, fstop=2.8, focus=(-17.5, -22.5, F + 1.3), focus1=(-17.5, -18.6, F + 1.85), sky="under",
                what="ladder"),
    "b17": dict(pos=(-17.5, -22.2, F + 1.83), target=(-17.5, -18.6, F + 1.75), lens=50.0, fstop=4.0, sky="under",
                what="sign"),
    "b18": dict(pos=(-16.85, -17.55, F + 0.68), target=(-19.8, -18.12, F + 0.8), lens=20.0, fstop=2.8,
                focus=(-18.5, -17.4, F + 0.7), sky="under", what="seeds", see=("cooker_end",)),
    "b19": dict(pos=(-16.65, -17.5, F + 0.74), target=(-18.5, -17.5, F + 0.78), lens=50.0, fstop=2.8,
                focus=(-18.5, -17.5, F + 0.75), sky="under", what="profile", see=("cooker_end",)),
    "b20": dict(pos=(-17.5, -21.2, F + 0.72), target=(-17.5, -17.85, F + 0.7), lens=100.0, fstop=2.0,
                sky="under", what="closeup"),
}
CAMERAS["b11"] = dict(CAMERAS["b10"], what="poof")
CAMERAS["b03e"] = dict(CAMERAS["b03"], sky="under", what="crane_under")
CAMERAS["b03s"] = dict(CAMERAS["b03"], what="switch_dawn")            # the sky change, both sides of it
CAMERAS["b03su"] = dict(CAMERAS["b03"], sky="under", what="switch_under")
GRASS_EDGE = (-20.0, -26.0, 0.0)  # the top of the section the crane descends past (the sky change: when it leaves)

# torch levels and film-local lights as the stills were rendered (Stage.lights keywords)
LIGHTS = {
    "farm": dict(scale=1.0, near=(-19.5, -16.0, 1.0), radius=24.0),
    "barn": dict(scale=1.0, near=(-19.5, -19.0, 1.0), radius=16.0),
    "under": dict(scale=0.0, groups={"lc_room": 1.0}),
}

# film-local shadowless fills (props.make_light("fill")), each keyed visible in the shots that name it only (a
# hidden light is in no frame's stamp): name -> dict(pos, watts, color)
FILLS = {
    # beat 5a: the tube is in a one-block slot of the section, in the shade of the barn and the soil: a soft light
    # in front of the section lifts it (the game draws a cut-away nothing: this is the cutaway's own light)
    "tube": dict(pos=(-24.6, -17.5, -1.3), watts=80.0, color=(1.0, 0.97, 0.92)),
    # beat 3: the crane's section after the sky change to 'under' (st.sky_change at the switch frame): the dawn
    # build lights the section with the look's shadowless ground-bounce lamps, the under build has none, and the
    # section would drop to black on the switch frame. An area light facing the section, shadowless, keyed on from
    # the switch frame to the end of the crane only, stands in for them (measured: see the docstring, THE CRANE)
    "section": dict(pos=(-20.0, -29.0, -4.6), watts=250.0, color=(0.98, 0.97, 1.0), size=(8.0, 4.0),
                    normal=(0.0, 1.0, 0.0)),
}


def fill(st, v, name, shots, spec=None):
    """A film-local shadowless fill light FILLS[name] (or spec) on in the given shots / (first, last) spans only.
    One light per name and Stage (built on first use, kept in st.cast-like st._lc_fills). Returns it."""
    from engine import props
    reg = st.__dict__.setdefault("_lc_fills", {})
    spec = dict(FILLS[name] if spec is None else spec)
    lamp = reg.get(name)
    if lamp is None:
        import bpy
        from mathutils import Vector
        if "size" in spec:                           # a shadowless area light facing `normal`
            data = bpy.data.lights.new("lc_fill_" + name, "AREA")
            data.shape = "RECTANGLE"
            data.size, data.size_y = spec["size"]
            data.use_shadow = False
            lamp = bpy.data.objects.new("lc_fill_" + name, data)
            v.collection.objects.link(lamp)
            lamp.rotation_euler = Vector(spec["normal"]).to_track_quat("-Z", "Y").to_euler()   # emits along it
        else:
            lamp = props.make_light("fill", v.collection)
            lamp.name = "lc_fill_" + name
        reg[name] = lamp
        lamp.location = spec["pos"]
        lamp.data.color = spec.get("color", (1.0, 1.0, 1.0))
        lamp.data.energy = spec["watts"]
        lamp.visible_camera = False
        lamp.visible_glossy = False
        st.key(lamp, "hide_render", 1, True)
    for s in shots:
        a, b = (s.frame_start, s.frame_end) if hasattr(s, "frame_start") else (int(s[0]), int(s[1]))
        st.key(lamp, "hide_render", a, False)
        st.key(lamp, "hide_render", b + 1, True)
    return lamp


def sign_written(st, ck, frame):
    """OPTION (not the story's default): the east sign's words 'Lava / Chicken' appear on `frame` (the farmer edits
    the sign, as a player can at any time); before it the board is blank. Keys the text object's hide_render (it is
    no cast member: nothing else keys it). The story's default keeps the words in the set from the start and soft
    or out of frame until beat 16."""
    st.key(ck.sign, "hide_render", 1, True)
    st.key(ck.sign, "hide_render", int(frame), False)
    return ck.sign


# ------------------------------------------------------------------------------------------------------------------
# scouting: one build per sky, one shot per beat, stand-ins as the beat's picture says
# ------------------------------------------------------------------------------------------------------------------
TEST_DIR = os.path.join(ROOT, "out", "test")


class Scout:
    """One scene: the set, a Stage with SKIES (sky = the active one), a Film with a one-frame lead-in (Stage
    .see_through keys a cutaway visible on the film's first frame), the cooker registered. For stills only."""

    def __init__(self, sky="dawn", res=(540, 960), samples=16, threads=2):
        import bpy

        from engine import look, shots
        from films import lookdev as L
        self.bpy = bpy
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scene = bpy.context.scene
        look.setup_render(self.scene, res=res, samples=samples, threads=threads)
        t = time.time()
        self.v, self.ck = build_set(self.scene)
        self.A = self.v.anchors
        self.film = shots.Film(self.scene, fps=FPS)
        self.st = L.Stage(self.scene, self.film, self.v, skies=SKIES, sky=sky)
        self.ck.register(self.st)
        self.st.shot("_lead", 1.0 / FPS, sky=sky)
        self.sky = sky
        print("[lavachicken_set] built in %.1f s (sky %s)" % (time.time() - t, sky), flush=True)

    def render(self, frame, name, zones=True):
        """Render `frame` to out/test/<name>.png (+ _zones.png). Returns the path."""
        from PIL import Image

        from engine import post
        os.makedirs(TEST_DIR, exist_ok=True)
        path = os.path.join(TEST_DIR, name + ".png")
        self.film.goto(frame)
        self.scene.render.filepath = path[:-4] + "_part"
        self.scene.render.use_file_extension = True
        t = time.time()
        self.bpy.ops.render.render(write_still=True)
        os.replace(path[:-4] + "_part.png", path)
        if zones:
            with Image.open(path) as im:
                post.draw_zones(im.convert("RGB")).save(path[:-4] + "_zones.png")
        print("[lavachicken_set] %s (frame %d, sky %s) %.1f s" % (path, frame, self.sky, time.time() - t), flush=True)
        return path


def _cam(sc, s, beat, moving=True, **over):
    """CAMERAS[beat] on shot s: its move (pos -> pos1) when it has one, its focus (default the target), the
    cutaways it sees through. Returns the spec used."""
    c = dict(CAMERAS[beat], **over)
    s.lens(c["lens"], c.get("fstop", 2.8))
    if moving and ("pos1" in c or "target1" in c):
        s.move(c["pos"], c["target"], c.get("pos1", c["pos"]), c.get("target1", c["target"]),
               ease=c.get("ease", "smooth"))       # the stills' moves start and end at rest (the crane: linear)
    else:
        s.move(c["pos"], c["target"])
    s.focus(c.get("focus", c["target"]))
    if moving and "focus1" in c:                   # a rack focus over the shot
        s.focus(c["focus1"], at_s=s.film.seconds(s.frame_start + (s.frame_end - s.frame_start) // 3), rack_s=0.5)
    for cut in c.get("see", ()):
        sc.st.see_through(s, cut)
    return c


def _chick(sc, name, variant="temperate"):
    return CF.add_chicken(sc.st, name, baby=True, variant=variant)


def _hen(sc, name, variant="temperate"):
    return CF.add_chicken(sc.st, name, baby=False, variant=variant)


def _farmer(sc):
    return CF.add_farmer(sc.st, "farmer")


def _under(sc, s, extra=()):
    """Below the ground: no village light but the room's lantern; the machine's lava lights at their own level."""
    sc.st.lights(s, extra=extra, **LIGHTS["under"])
    sc.st.use(s, sc.ck.chest, sc.ck.lava)


def _up(p, dz):
    return (p[0], p[1], p[2] + dz)


def _eyes(c, f):
    return tuple(c.eye_point(f))


def _chicks_in_slot(sc, s, spots, look=None):
    """The four chicks of the slot on their spots: {name: (variant, anchor or point, yaw)}."""
    f0 = s.frame_start
    out = {}
    for name, (variant, spot, yaw) in spots.items():
        c = _chick(sc, name, variant)
        p = sc.A[spot] if isinstance(spot, str) else spot
        c.place(f0, p, sc.v.yaws.get(spot, 0.0) if yaw is None else yaw)
        sc.st.use(s, c)
        out[name] = c
    return out


TO_ROOM = 0.0                      # a chick's yaw facing the room (south, -Y): characters face -Y at yaw 0
TO_EAST = math.pi / 2.0            # facing +X (yaw: rotation about Z; -Y rotated +90 degrees is +X)
TO_WEST = -math.pi / 2.0


def stage_b01(sc, s):
    """Beat 1, the hook: nobody in shot; low in the wheat's southern row at its east end, a slow push west."""
    _cam(sc, s, "b01")
    sc.st.lights(s, **LIGHTS["farm"])
    return [(s.frame_end - 2, "")], {"door": CAMERAS["b01"]["focus"], "lantern": sc.A["lc_barn_lantern_target"]}


def stage_b02a(sc, s):
    """Beat 2a, 'Wheat. A barn.': ears close at frame-left (sharp), the barn's open door at frame-right."""
    _cam(sc, s, "b02a")
    sc.st.lights(s, **LIGHTS["farm"])
    return [(s.frame_start + 2, ""), (s.frame_end - 1, "door")], {"ear": CAMERAS["b02a"]["focus"],
                                                                "door": sc.A["lc_barn_door_target"]}


def stage_b02b(sc, s):
    """Beat 2b: the bearded farmer walks along the strip toward the lens, seeds in his right hand."""
    from engine import animals
    f0 = s.frame_start
    me = _farmer(sc)
    path = sc.v.paths["lc_strip"]
    start = (path[-1][0] + 4.0, path[-1][1], path[-1][2])
    me.place(f0, start, village.yaw_to(start, path[-1]))
    me.walk(f0, [start, path[-1]])
    animals.hand_item(me, "wheat_seeds", f0, s.frame_end + 1)
    sc.st.use(s, me)
    _cam(sc, s, "b02b", focus=me.head)
    sc.st.lights(s, **LIGHTS["farm"])
    f = f0 + 12
    return [(f, "")], {"farmer": _eyes(me, f)}


def stage_b03(sc, s):
    """Beat 3, the crane: start (over the barn to the wheat) and end (the room through the section's window)."""
    _cam(sc, s, "b03")
    sc.st.lights(s, **LIGHTS["farm"])
    sc.st.use(s, sc.ck.chest, sc.ck.lava)
    chicks = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_front", TO_ROOM),
                                     "gary": ("warm", "cooker_chick_1_front", TO_ROOM),
                                     "y1": ("temperate", "cooker_chick_2_back", TO_ROOM + 0.4),
                                     "y2": ("temperate", "cooker_chick_3_front", TO_ROOM - 0.3)})
    sw = crane_switch_planned(s)
    if sw is not None:                               # the section's light after the sky change (FILLS "section")
        fill(sc.st, sc.v, "section", [(sw, s.frame_end)])
    print("[lavachicken_set] crane: the grass edge leaves the top of the frame on frame %s (shot %d-%d)"
          % (sw, s.frame_start, s.frame_end))
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {"slot": sc.A["cooker_ceiling_target"]}


def stage_b03e(sc, s):
    """Beat 3's crane under the 'under' sky: the end of the descent (the room through the section's window)."""
    fr, heroes = stage_b03(sc, s)
    return [(s.frame_end, "end")], heroes            # the switch frame of the linear crane: the section's fill on


def crane_switch_frame(scene, s, edge=GRASS_EDGE):
    """The first frame of the crane shot s on which the grass edge of the section (GRASS_EDGE) has left the top of
    the frame (the story's frame for st.sky_change(frame, 'under')). Evaluates the shot's camera frame by frame."""
    cam = getattr(s, "camera", None) or scene.camera
    for f in range(s.frame_start, s.frame_end + 1):
        scene.frame_set(f)
        x, y, front = project(scene, cam, edge)
        if front and y < 0.0:
            return f
    return None


def crane_switch_planned(s, spec=None, edge=GRASS_EDGE):
    """The same frame as crane_switch_frame, worked out from the camera's spec (pos -> pos1, target -> target1,
    linear over the shot, as _cam keys it) without evaluating the scene: usable while the shot is being staged
    (before Stage.finish). A shot with another move (an eased crane) uses crane_switch_frame after the build."""
    c = dict(CAMERAS["b03"] if spec is None else spec)
    half = math.atan(18.0 / c["lens"])                     # the vertical half angle of a 9:16 frame (36 mm sensor)
    p0, p1 = c["pos"], c.get("pos1", c["pos"])
    t0, t1 = c["target"], c.get("target1", c["target"])
    n = max(1, s.frame_end - s.frame_start)
    for f in range(s.frame_start, s.frame_end + 1):
        k = (f - s.frame_start) / float(n)
        p = [a + (b - a) * k for a, b in zip(p0, p1)]
        t = [a + (b - a) * k for a, b in zip(t0, t1)]
        aim = math.atan2(t[2] - p[2], math.hypot(t[0] - p[0], t[1] - p[1]))
        el = math.atan2(edge[2] - p[2], math.hypot(edge[0] - p[0], edge[1] - p[1]))
        if el - aim > half:
            return f
    return None


def _switch(s, k):
    """A frame evaluated after the build: the crane's switch frame + k."""
    def at(sc):
        return (crane_switch_planned(s) or s.frame_end) + k
    return at


def stage_b03s(sc, s):
    """Beat 3's sky change: frames switch - 1 and switch (dawn build); see stage_b03su for the under side."""
    stage_b03(sc, s)
    return [(_switch(s, -1), "a"), (_switch(s, 0), "b")], {"edge": GRASS_EDGE}


def stage_b03su(sc, s):
    """Beat 3's sky change, the under side: frames switch and switch + 1."""
    stage_b03(sc, s)
    return [(_switch(s, 0), "b"), (_switch(s, 1), "c")], {"edge": GRASS_EDGE}


def stage_b04(sc, s):
    """Beat 4: the coop inside the barn, three hens in the floor hoppers behind the fences, Mom in profile; seen from
    the south-east over the fence's top rail (at hen height the rails cross their heads)."""
    f0 = s.frame_start
    mom = _hen(sc, "mom")
    brown = _hen(sc, "brown", "warm")
    hen3 = _hen(sc, "hen3")
    mom.place(f0, sc.A["cooker_hen_center"], 2.356)              # facing north-east: profile to the lens
    brown.place(f0, sc.A["cooker_hen_front_1_center"], 0.785)    # facing south-east, nearest the lens
    hen3.place(f0, sc.A["cooker_hen_back_1_center"], TO_WEST)
    sc.st.use(s, mom, brown, hen3)
    _cam(sc, s, "b04", focus=mom.head)
    sc.st.lights(s, **LIGHTS["barn"])
    f = f0 + 2
    return [(f, "")], {"mom": _eyes(mom, f), "brown": _eyes(brown, f)}


def stage_b05a(sc, s):
    """Beat 5a: the tube, from the west through the soil's section: the tilt down ends above the dispenser."""
    f0 = s.frame_start
    mom = _hen(sc, "mom")
    mom.place(f0, sc.A["cooker_hen_center"], TO_EAST + math.pi / 2.0)
    sc.st.use(s, mom)
    _cam(sc, s, "b05a")
    sc.st.lights(s, **LIGHTS["barn"])
    fill(sc.st, sc.v, "tube", [s])
    sc.st.use(s, sc.ck.chest, sc.ck.lava)
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {"tube": sc.A["cooker_hen_center"]}


def stage_b05b(sc, s):
    """Beat 5b: the egg crosses the slot left to right, the burst at the end wall, the newborn on the slab (the
    camera at its start: the push in to the newborn is b05c)."""
    f0 = s.frame_start
    others = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1_back", TO_ROOM),
                                     "y1": ("temperate", "cooker_chick_2_front", TO_ROOM + 0.3),
                                     "y2": ("temperate", "cooker_chick_3_back", TO_ROOM - 0.4)})
    me = _chick(sc, "me")
    sc.st.use(s, me)
    _cam(sc, s, "b05b", moving=False)
    _under(sc, s)
    r = sc.ck.fire(f0 + 6, chick=me, others=list(others.values()), camera=s, stage=sc.st, shot=s)
    fl, fh = r["frame_launch"], r["frame_hit"]
    return [(fl + 3, "egg"), (fh + 2, "hatch")], {"newborn": sc.A["cooker_wall_target"],
                                                  "mouth": sc.A["cooker_dispenser_target"],
                                                  "gary": _up(sc.A["cooker_chick_1_back"], 0.3)}


def stage_b05c(sc, s):
    """Beat 5b's end ('That's how you get a me'): pushed in on the newborn at the end wall, turned to the lens."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-17.15, -17.5, F + 0.5), -0.45),
                                 "y2": ("temperate", "cooker_chick_3_back", TO_ROOM - 0.4),
                                 "y1": ("temperate", "cooker_chick_2_front", TO_ROOM + 0.3)})
    _cam(sc, s, "b05c")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.3)}


def stage_b06(sc, s):
    """Beat 6: the nursery whole from the room: Gary at the west end, two yellow chicks, the narrator east."""
    _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1", TO_ROOM + 0.3),
                            "y1": ("temperate", "cooker_chick_2_back", TO_ROOM - 0.5),
                            "y2": ("temperate", "cooker_chick_3", TO_ROOM + 0.6),
                            "me": ("temperate", "cooker_chick_4_front", TO_ROOM - 0.25)})
    _cam(sc, s, "b06")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"slot": sc.A["cooker_ceiling_target"]}


def stage_b07(sc, s):
    """Beat 7: inside the gap from the end wall's column, the ceiling over the narrator, a tilt up."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-17.65, -17.55, F + 0.5), TO_EAST - 0.4),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM),
                                 "y2": ("temperate", "cooker_chick_3_front", TO_EAST)})
    _cam(sc, s, "b07")
    _under(sc, s)
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.3)}


def stage_b08(sc, s):
    """Beat 8: from inside the slot's front half: the farmer at the window, seeds, his face lit by the lava."""
    from engine import animals
    f0 = s.frame_start
    ch = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_2_back", TO_ROOM),
                                 "y1": ("temperate", "cooker_chick_2_front", TO_ROOM)})
    me = _farmer(sc)
    w = sc.A["cooker_window_2"]
    me.place(f0, w, sc.v.yaws["cooker_window_2"])
    me.look_at(f0, _up(sc.A["cooker_chick_2_back"], 0.2), ease=0)
    animals.hand_item(me, "wheat_seeds", f0, s.frame_end + 1)
    sc.st.use(s, me)
    _cam(sc, s, "b08", focus=me.head)
    _under(sc, s)
    sc.ck.feed(me, ch["gary"], f0 + 6, camera=s)
    f = f0 + 9
    return [(f, "")], {"farmer": _eyes(me, f)}


def stage_b09(sc, s):
    """Beat 9: the narrator in profile at the east end, a push along the slot to Gary at the west end."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_front", TO_WEST),
                                 "gary": ("warm", "cooker_chick_1_front", TO_ROOM + 0.3),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM)})
    _cam(sc, s, "b09")
    _under(sc, s)
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {
        "me": _up(ch["me"].pos_at(s.frame_start), 0.3), "gary": _up(ch["gary"].pos_at(s.frame_start), 0.3)}


def stage_b10(sc, s):
    """Beat 10: close on Gary at the west end through the glass, the yellow chicks shrinking away to the right."""
    ch = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1", sc.ck.tip_yaw("end")),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM + 0.3),
                                 "y2": ("temperate", "cooker_chick_3_front", TO_ROOM - 0.3),
                                 "me": ("temperate", "cooker_chick_4", TO_ROOM)})
    _cam(sc, s, "b10")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"gary": _up(ch["gary"].pos_at(s.frame_start), 0.3)}


def stage_b11(sc, s):
    """Beat 11: the same camera locked: Gary grows (one frame), burns one tick later, tips along the slot."""
    f0 = s.frame_start
    ch = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1", sc.ck.tip_yaw("end")),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM + 0.3),
                                 "y2": ("temperate", "cooker_chick_3_front", TO_ROOM - 0.3),
                                 "me": ("temperate", "cooker_chick_4", TO_ROOM)})
    big = _hen(sc, "gary_big", "warm")
    sc.st.use(s, big)
    _cam(sc, s, "b11")
    _under(sc, s)
    g = CF.grow_up(ch["gary"], big, f0 + 4, since=f0)
    c = sc.ck.cook(big, CF.next_tick(g), camera=s, village=sc.v, stage=sc.st, shot=s)
    return [(g, "grown"), (CF.next_tick(g) + 6, "burn")], {"gary": _up(sc.A["cooker_chick_1"], 0.3)}


def stage_b12(sc, s):
    """Beat 12: from inside the slot at the east end, the farmer takes the cooked chicken out of the chest."""
    f0 = s.frame_start
    _chicks_in_slot(sc, s, {"y1": ("temperate", "cooker_chick_3_front", TO_ROOM + 0.3),
                            "me": ("temperate", "cooker_chick_4_back", TO_ROOM - 0.2)})
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"])
    me.look_at(f0, (-17.5, -20.0, F - 0.2), ease=0)
    t = sc.ck.take(me, f0 + 2)
    me.look_at(t["hold"] + 2, (-17.4, -19.0, F + 0.9), ease=6)
    sc.st.use(s, me)
    _cam(sc, s, "b12")
    _under(sc, s)
    f = t["hold"] + 6
    return [(f, "")], {"farmer": _eyes(me, f), "drumstick": CAMERAS["b12"]["focus"]}


def stage_b13(sc, s):
    """Beat 13: the farmer three-quarter front from his left, the drumstick lifted to his mouth."""
    f0 = s.frame_start
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"] + 0.45)   # turned a little west
    me.look_at(f0, (-18.3, -19.0, F + 1.35), ease=0)            # at the drumstick's height, toward the slot
    me.hold("cooked_chicken", frame=f0)
    sc.st.use(s, me)
    _cam(sc, s, "b13")
    _under(sc, s)
    e = CF.consume(me, f0 + 8, camera=s, village=sc.v)
    return [(f0 + 4, ""), (f0 + 14, "lift")], {"farmer": _eyes(me, f0 + 4)}


def stage_b14(sc, s):
    """Beat 14: back inside the slot, over the soft narrator up at his face, eating, the crumbs falling."""
    f0 = s.frame_start
    from engine import fx
    fx.stop_particles(f0)
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-17.25, -17.82, F + 0.5), TO_ROOM + 0.3)})
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"])
    me.look_at(f0, (-17.45, -20.1, F + 0.9), ease=0)
    me.hold("cooked_chicken", frame=f0)
    e = CF.consume(me, f0, camera=s, village=sc.v)
    sc.st.use(s, me)
    _cam(sc, s, "b14", focus=me.head)
    _under(sc, s)
    f = f0 + 22
    return [(f, "")], {"farmer": _eyes(me, f), "me": _up(ch["me"].pos_at(f0), 0.3)}


def stage_b15(sc, s):
    """Beat 15: the room on beat 13's axis, tighter: the hand empty, the tilt down to his stomach."""
    f0 = s.frame_start
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"])
    me.hold(None, frame=f0)
    me.look_at(f0, (-17.45, -19.0, F + 1.4), ease=0)
    sc.st.use(s, me)
    _cam(sc, s, "b15", focus=me.head)
    _under(sc, s)
    return [(f0 + 1, "start"), (s.frame_end - 1, "end")], {"farmer": _eyes(me, f0 + 1)}


def stage_b16(sc, s):
    """Beat 16: knee height in the room: the farmer turns to the ladder beside the chest and goes up; the camera
    settles on the chest in the floor and the east sign above it (start: the ladder; end: the sign)."""
    f0 = s.frame_start
    me = _farmer(sc)
    me.place(f0, sc.A["lc_ladder_foot"], sc.v.yaws["lc_ladder_foot"])
    me.hold(None, frame=f0)
    sc.st.use(s, me)
    _cam(sc, s, "b16")
    _under(sc, s)
    return [(f0 + 1, "start"), (s.frame_end - 1, "end")], {"sign": sc.A["cooker_sign_target"],
                                                            "ladder": sc.A["lc_ladder_foot"]}


def stage_b17(sc, s):
    """Beat 17: the sign insert, straight on: 'Lava' / 'Chicken', the lava's glow behind and below the board."""
    _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_back", TO_ROOM)})
    _cam(sc, s, "b17")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"sign": sc.A["cooker_sign_target"]}


def stage_b18(sc, s):
    """Beat 18: from the end wall's column, the narrator at the back of slab 3, the farmer's seed swing beyond it."""
    from engine import animals
    f0 = s.frame_start
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-18.5, -17.4, F + 0.5), 0.6)})
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_window_2"], sc.v.yaws["cooker_window_2"])
    me.look_at(f0, _up(ch["me"].pos_at(f0), 0.2), ease=0)
    animals.hand_item(me, "wheat_seeds", f0, s.frame_end + 1)
    sc.st.use(s, me)
    _cam(sc, s, "b18")
    _under(sc, s)
    sc.ck.feed(me, ch["me"], f0 + 4, camera=s)
    f = f0 + 7
    return [(f, "")], {"me": _up(ch["me"].pos_at(f), 0.3), "hand": tuple(me.item_point("right", f))}


def stage_b19(sc, s):
    """Beat 19: the narrator in near-profile on slab 3 (turned 25 degrees to the lens), the sliver over its back."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_3", TO_ROOM + math.radians(25.0)),
                                 "gary2": ("temperate", "cooker_chick_1_back", TO_ROOM)})
    _cam(sc, s, "b19")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.3)}


def stage_b20(sc, s):
    """Beat 20: the close-up through the glass at the narrator's eye level, 100 mm."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_front", TO_ROOM)})
    _cam(sc, s, "b20")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.25)}


SECONDS = {"b01": 2.0, "b02a": 1.3, "b03": 2.4, "b03e": 2.4, "b03s": 2.4, "b03su": 2.4, "b05a": 1.3, "b05b": 1.5,
           "b07": 1.5, "b09": 1.5, "b11": 2.0, "b12": 1.6, "b14": 1.4, "b15": 1.0, "b16": 1.5}
STAGES = {b: globals()["stage_" + b] for b in CAMERAS}


def project(scene, cam, point):
    """(x %, y % from the top) of a world point in the camera's frame, and whether it is in front of the lens."""
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    co = world_to_camera_view(scene, cam, Vector(point))
    return 100.0 * co.x, 100.0 * (1.0 - co.y), co.z > 0.0


def _report(sc, beat, frame, heroes):
    cam = sc.scene.camera
    for label, p in heroes.items():
        x, y, front = project(sc.scene, cam, p)
        flag = "" if (8 <= x <= 82 and 14 <= y <= 60 and front) else "   (outside the safe area)"
        print("[lavachicken_set]   %-10s x %5.1f %%  y %5.1f %%%s" % (label, x, y, flag), flush=True)


def stills(beats, res=(540, 960), samples=16, threads=2, suffix="", dry=False, frames=None, zones=True,
           palette=False, palette_only=False):
    """Stage and render the proof stills of these beats: one build per sky, one shot per beat.
    out/test/lavachicken_set_<beat>_<what>[_<tag>]<suffix>.png (+ _zones.png). frames: {beat: [tags]}."""
    from engine import fx
    by_sky = {}
    for b in beats:
        by_sky.setdefault(CAMERAS[b]["sky"], []).append(b)
    paths = []
    for sky, bs in by_sky.items():
        sc = Scout(sky, res=res, samples=samples, threads=threads)
        staged = []
        for b in bs:
            s = sc.st.shot(b, SECONDS.get(b, 1.0), sky=sky)
            fx.stop_particles(s.frame_start)
            fr, heroes = STAGES[b](sc, s)
            staged.append((b, fr, heroes))
        sc.st.finish()
        for b, fr, heroes in staged:
            for f, tag in fr:
                if frames and b in frames and tag not in frames[b]:
                    continue
                if callable(f):
                    f = f(sc)
                name = "lavachicken_set_%s_%s%s%s" % (b, CAMERAS[b]["what"], ("_" + tag) if tag else "", suffix)
                sc.film.goto(f)
                cp = tuple(sc.scene.camera.matrix_world.translation)
                print("[lavachicken_set] %s frame %d camera (%.2f, %.2f, %.2f)" % (b, f, cp[0], cp[1], cp[2]))
                _report(sc, b, f, heroes)
                if dry:
                    continue
                path = os.path.join(TEST_DIR, name + ".png")
                if not palette_only:
                    path = sc.render(f, name, zones=zones)
                paths.append(path)
                if palette or palette_only:                  # tools/palette_check on the still (its frame's scene)
                    from tools import palette_check as pc
                    sc.film.goto(f)
                    rep = pc.evaluate(pc.probe(sc.scene), path, heroes=sc.st.heroes.get(b, ()))
                    pc.print_report("%s@%d" % (b, f), rep)
        sc.bpy.ops.wm.read_factory_settings(use_empty=True)
    return paths


# ------------------------------------------------------------------------------------------------------------------
# the self-test (numbers, no render): $BPY -m films.lavachicken_set
# ------------------------------------------------------------------------------------------------------------------
THIN = ("_fence", "_fence_gate", "lantern", "iron_bars", "torch", "_pane", "_sign", "ladder", "_trapdoor",
        "pressure_plate", "short_grass", "tall_grass", "poppy", "dandelion", "oxeye_daisy", "cornflower", "wheat")
NOT_STANDING = ("_target", "_center", "_cam")
FLAMMABLE = ("_planks", "_log", "_wood", "_wool", "_fence", "_fence_gate", "_sign", "_stairs", "chest", "hay_block",
             "_door", "_trapdoor", "ladder", "_slab")


def block_at(v, c):
    """The block id at a cell, cutaway cells included (they are out of the World, in meshes of their own)."""
    bid = v.world.block_id(*c)
    if bid is not None:
        return bid
    for got in v.sets.get(CF._CUTS, {}).values():
        if c in got:
            return v.world._states[got[c]][0]
    return None


def cut_cells(v):
    """{cell: cutaway name} of every cutaway cell of the set (their blocks live in meshes of their own)."""
    out = {}
    for name, got in v.sets.get(CF._CUTS, {}).items():
        for c in got:
            out[c] = name
    return out


def _solid(w, cuts, x, y, z, seen=()):
    """Is the point inside something solid: a World block (thin ones excepted; bottom slabs by their lower half,
    hoppers by their bowl floor) or a cutaway cell the camera does not see through."""
    c = (int(math.floor(x)), int(math.floor(y)), int(math.floor(z)))
    if c in cuts:
        return cuts[c] not in seen
    if not w.is_solid(*c):
        return False
    bid, props = w.get(*c)
    if bid.endswith(THIN):
        return False
    props = props or {}
    if bid.endswith("_slab") and props.get("type", "bottom") == "bottom":
        return z - c[2] < 0.5 - 1e-6
    if bid == "hopper":
        return z - c[2] < CF.HOPPER_BOWL - 1e-6
    return True


def check(verbose=True):
    """Build the set and test it: the village's own checks, every standing anchor of the set (lc_*, cooker_*) on
    solid ground with the body free (a chick 0.4, a hen 0.7, a player 1.8; cutaway cells count as solid), every
    camera position (pos, pos1) outside every block and every cutaway it does not see through, the cutaways and
    the lights the beats need, no flammable block next to the lava (the barn's floor and the sign row included).
    Returns the list of failures."""
    import bpy

    from engine import quick
    bad = []
    say = print if verbose else (lambda *a: None)
    t = time.time()
    scene = quick.reset()
    v, ck = build_set(scene)
    w = v.world
    faces = sum(len(o.data.polygons) for o in scene.objects if o.type == "MESH")
    say("[lavachicken_set] built in %.1f s: %d faces" % (time.time() - t, faces))
    for p in v.validate() + list(v.edit_problems):
        bad.append("village: " + p)
    cuts = cut_cells(v)
    # 1. anchors
    n_ok = 0
    for name, (x, y, z) in sorted(v.anchors.items()):
        if not name.startswith(("lc_", "cooker_")) or name.endswith(NOT_STANDING):
            continue
        tall = 0.4 if "_chick_" in name else 1.8
        under = _solid(w, cuts, x, y, z - 0.05)
        body = [round(zz - z, 2) for zz in (z + 0.05, z + tall / 2.0, z + tall - 0.05) if _solid(w, cuts, x, y, zz)]
        if not under or body:
            why = "nothing solid under it" if not under else "body in a block at %s" % body
            bad.append("anchor %s at %s: %s" % (name, tuple(round(c, 2) for c in (x, y, z)), why))
        else:
            n_ok += 1
    say("[lavachicken_set] standing anchors on solid ground, body free: %d" % n_ok)
    # 2. cameras
    n = 0
    for beat, c in sorted(CAMERAS.items()):
        see = c.get("see", ())
        for key in ("pos", "pos1"):
            if key not in c:
                continue
            n += 1
            x, y, z = c[key]
            cell = (int(math.floor(x)), int(math.floor(y)), int(math.floor(z)))
            if cell in cuts and cuts[cell] not in see:
                bad.append("camera %s %s %s is inside the cutaway %s, which it does not see through" % (
                    beat, key, c[key], cuts[cell]))
            elif cell not in cuts and _solid(w, cuts, x, y, z):
                bad.append("camera %s %s %s is inside %s" % (beat, key, c[key], w.block_id(*cell)))
        for cut in see:
            if cut not in v.cutaways:
                bad.append("camera %s sees through %s, which does not exist" % (beat, cut))
    say("[lavachicken_set] camera positions checked: %d (%d beats)" % (n, len(CAMERAS)))
    # 3. the lava's neighbours: nothing flammable beside it or above it within 3 (LavaFluid.randomTick), the sign
    #    row excepted where stone caps it (the module's own check covers the machine; this one sees the barn)
    for (x, y, z) in ck.cells["lava"]:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (0, 1):
                    bid = block_at(v, (x + dx, y + dy, z + dz)) or ""
                    if bid.endswith(FLAMMABLE) and not (bid == "oak_sign" and dz == 0):
                        bad.append("flammable %s next to the lava at %s" % (bid, (x + dx, y + dy, z + dz)))
                above = [block_at(v, (x + dx, y + dy, z + k)) for k in (1, 2, 3)]
                if above[0] is None:
                    bad.append("air over the lava's neighbour column %s: the lava's random tick could reach the barn"
                               % ((x + dx, y + dy, z + 1),))
    # 4. what the beats need
    for name in ("lc_crane", "lc_west", "cooker_end", "cooker_west", "cooker_back", "cooker_glass"):
        if not v.cutaways.get(name):
            bad.append("cutaway %s missing or empty" % name)
    for g in ("lc_room", "lc_barn"):
        if not v.lights.get(g):
            bad.append("light group %s missing" % g)
    if ck.sign is None:
        bad.append("the sign's text is missing")
    if v.sets["lavachicken"]["oak_removed"] is not True:
        bad.append("the oak at %s was not taken out" % (OAK,))
    say("[lavachicken_set] cutaways %s" % sorted(k for k in v.cutaways if k.startswith(("lc_", "cooker_"))))
    for b_ in bad:
        print("[lavachicken_set] FAIL " + b_)
    print("[lavachicken_set] check %s (%d failures)" % ("ok" if not bad else "FAILED", len(bad)))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bad


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args == ["check"]:
        sys.exit(1 if check() else 0)
    res, samples, suffix, dry, beats, only, zones = (540, 960), 16, "", False, [], {}, True
    palette = palette_only = False
    it = iter(args)
    for a in it:
        if a == "--res":
            res = tuple(int(c) for c in next(it).split("x"))
        elif a == "--samples":
            samples = int(next(it))
        elif a == "--suffix":
            suffix = next(it)
        elif a == "--dry":
            dry = True
        elif a == "--no-zones":
            zones = False
        elif a == "--palette":
            palette = True
        elif a == "--palette-only":
            palette_only = True
        elif ":" in a:
            b, tags = a.split(":", 1)
            beats.append(b)
            only[b] = ["" if t == "main" else t for t in tags.split(",")]
        else:
            beats.append(a)
    stills(beats, res=res, samples=samples, suffix=suffix, dry=dry, frames=only or None, zones=zones,
           palette=palette, palette_only=palette_only)
