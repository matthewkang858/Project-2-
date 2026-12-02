"""Two Apples, sequence TURN: the trading hall in front of dad's cell; the look down into the cells, the lever, the
three blows that turn dad. Beats 7, 9, 10, 11, 12 (shots tu07_hall, tu09_lever, tu10_hug, tu11_hard, tu12_green), sky
"under". One function per shot; the contract is in films/twoapples_common.py (tags "tu...", C.actor, C.cam, C.lights,
st.use / st.hero). bx08_slot (the box sequence) is cut in between tu07 and tu09.

THE PLACE (films/twoapples_set.py "THE HALL", engine/underground.py "THE SET"): the aisle x -8..19, y -12..-11 (2
  wide), deepslate walls and ceiling, deepslate-brick floor (F = -10); the cells face north into it from y -14, ONE
  BLOCK WIDE AND TWO HIGH under a stone cap at F+2, the front row (y -13) one long counter: a job block at the floor, a
  window at face height (F+1), iron bars above (F+2): farmer x 7 (composter), fletcher x 9 (fletching table), cleric
  x 11 (brewing stand), the 2-wide pier x 12..13 (a window over it too), DAD x 14 (lectern), the end pier x 15 with
  the LEVER on its north face (15, -12, F+1). Dad's back wall = the piston door (14, -15, F / F+1): two stone blocks
  that slide west into the wall; behind it the zombie box. Torches: over the farmer / fletcher (9, -11, F+1), the
  hanging lantern (10, -11, F+2), the dad torch (14, -11, F+1) facing his cell, the stair foot (5, -10, F+1).
  Anchors: ug_cell_<farmer|fletcher|cleric|dad> (dad 0.18 west of his cell's middle: a strip of the doorway shows
  beside his robe from the east), ug_aisle_<name> (in front of each cell), ug_lever_stand (a block north of the lever,
  facing south), ug_lever_target, ug_door_target (the middle of the doorway).
THE SKY: "under" (no sun, no sky fill: the baked block light at 0.45 of the game's and the torches).
LIGHT: C.lights(s, "hall") (it st.use's the lever: every shot here sees the end pier's north face or does not care);
  tu07 also C.glow(s, "down_fill") (the pockets with the ceiling off).
THE WALL PLAN: shut on tu07's frames; tu09 OPENS it (C.wall_open with Steve's flip: the only shot here that moves
  it); open in tu10, tu11, tu12 (the black doorway beside dad's robe: the attacker is never in the picture).
DAD: a villager (C.actor("dad", "tu")) to tu12's last blow, where U.infect_in_cell swaps him for the zombie villager
  (C.actor("zdad", "tu")) on that frame, no effect, arms out (aggro). His head stays FRONT (the story: "Dad keeps
  facing front", "Dad's eyes stay front", "still looking straight ahead"): only tu07 tips it up at the lens.
  Blows in his capped cell: U.hurt_in_cell / U.infect_in_cell only (undead.hurt with an attacker hops through the
  cap); a blow under 12 frames after the last is dropped (the game's cool-down); during the 12 red frames
  Stage.hero finds his head hidden (stills before or after a blow).
TAGS: dad_tu, zdad_tu, farmer_tu, fletcher_tu, cleric_tu (C.cells(s, "tu"): placed on each shot's first frame),
  steve_tu09. A new twin: any further "tu..." tag.
SHARED: none of the cameras (each is its shot's own; the stubs use the set's b09, b10, b11, b12; tu07 its own ride).
RE-VOICED (Dec 2: the client's narrator, am_adam x1.35; films/twoapples.py): every shot is about 0.72 x as long. The
  frames / words line of each docstring is the new one; every frame number in a MEASURED section that does not say
  "on the new frames" is am_michael's (1568-frame film; tools/twoapples_revoice_retime prints old -> new). The time-
  dependent code of the stubs is word-relative (C.at) except where a constant says otherwise; tu07's ride keys and
  tu09's wall delay were re-tied to the words in the re-voice.
"""
from engine import underground as U
from films import twoapples_common as TC


def tu07_hall(st, s, C, nar):
    """BEAT 7  "It's a trading hall, and dad has the last tiny room."
    frames 288-347 (60 f, 2.50 s), sky under, the wall shut. Words: It's 290, a 293, trading 294, hall 300, and 309,
    dad 311, has 318, the 320, last 322, tiny 328, room 334. The last word is spoken until 341; after it 6 frames to
    the cut.

    STORY: A new angle on the hall, not the counter ride of the earlier films: the ceiling is off for the camera and we
    look steeply down along the row. Each cell is a one-block pocket with a hat in it: the farmer's straw hat, the
    fletcher's feathered cap, the cleric's bare head, each behind his job block. The camera slides to the last pocket:
    the red book hat. Dad alone tips his head back and looks up at us. Behind his cell sits one more square of stone,
    sealed with a lid. A lever is on the front pier of his cell. No narrator in frame from here on.
    Cast: Farmer, Fletcher, Cleric, Dad (librarian). Effects: ceiling removed for the camera, one-block cells with
    piers and iron bars, composter, fletching table, brewing stand, lectern, hanging lantern, lever on the pier of
    dad's cell, sealed stone box behind dad's cell, dad's head pitched up to its stop.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the camera already sliding (at speed), at the fletcher's pocket (his feathered cap leaving at
                      frame right; the farmer's pocket is behind the ride's start since the re-voice check)
      "trading hall"  the hats in their pockets, the job blocks
      "dad"           the red book hat coming into the frame
      "last tiny room" dad tips his head back and looks up at us; the box's smooth stone lid behind his cell; the lever
    SHARED: none (the set's b07, see-through "ug_ceiling" + "ug_caps": C.cam keys them). Cast: C.cells(s, "tu").
    NEIGHBOURS: before, ev06_stairs (the stairwell at dusk); after, bx08_slot (the back corner, the floor).
    RISKS (story): the look down may read as a model (wall tops, bars from above, the dark beyond the set; faces under
      hats except dad's). Fallback: the proven ride along the counter, but from a child's eye height, about 0.7 block
      above the floor, looking up at the faces over their job blocks. The set builder's note: a low camera west of
      x 6.5 loses the farmer's window behind the front row's solid pier at x 6: such a ride starts east of it. A
      45-degree look from above the aisle was tried and dropped (the front row's top bars cross every face).
      THE FALLBACK IS NOW THE STUB (the lead's choice in the fix pass of the plan review: the look down read as a
      cutaway model in every look at it, and the technical check measured hats in the caption band and dad out of the
      frame until after "dad"): the counter ride TU07_RIDE at 0.75 above the floor, C.cam_keys on the words.
    MEASURED (the set's stills out/test/twoapples_set_b07_down_start.png, _b07_down.png): hats in the pockets; dad's
      face looks up at us at the end (x 54 / y 50), the box lid and the lever (x 35 / y 74: under the caption band).
      DOWN_FILL (120 W) lifts the pockets (the start still was rendered before it: darker). It still reads partly as a
      cutaway model (weak pass).
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2; the ride at y -11.0, then moved back to -10.55): the
      fletcher's face x 47 / y 45 on "trading" (294), the cleric's x 25 / y 48 on "hall" (300), the hats at y 31-55 %
      (none in the caption band); dad's book hat enters at the left edge on "dad" (311: eyes x 7 %), x 34 / y 48 on
      "last" (322), x 57 / y 46 on "room" (334), looking up into the lens (1 degree off), 117 px. Stills:
      out/test/twoapples_revoice/tu07_300_ride_a_zones.png (y -11.0) and _ride_b_ (y -10.55, kept), tu07_334_ride_b:
      on "hall" the cleric reads, the bars and the counter SMEAR (the ride is 4.1-4.6 blocks/s past faces 2.5-3 blocks
      away: the fast voice gives it 23 frames to "dad" where am_michael gave 35); on "room" dad in the book hat looks up
      into the lens over the lectern, the bars above: reads. DIRECTOR: if the smear on "trading hall" is too much in
      motion, start the ride east of the farmer (fewer hats, slower) or let dad's hat enter after "dad".
    THE RE-VOICE CHECK (Dec 2, minor; confirmed: 4.7-5.1 blocks/s on 289-300, a slide of 35-42 px per frame at 540 px
      wide, 72 % of a 6.2-block ride in the 23 frames to "dad"): the ride is SHORTER and STEADY. It starts at the
      fletcher (TU07_RIDE pos x 9.0, aim x 10.45: the same aim offset as before, so the camera hardly turns) and
      the keys hold one speed from frame 1 to "last" (TU07_AT_DAD 0.57, TU07_AT_LAST 0.82), then settle by "room".
      MEASURED (tools/check_twoapples_revoice_motion --shot tu07_hall): the camera 2.0-2.45 blocks/s (peak 2.45),
      turn 0.11 degrees/frame, the slide at the focus distance 18.2 px/frame on frame 1, PEAK 19.8 (was 35-42); the
      fletcher's face x 85 / y 43 on frame 1, out by 292; the cleric's x 33 / y 47 on "trading", 53 / 46 on "hall";
      dad enters at the left edge on 308, x 8 / y 50 on "dad", 35 / 48 on "last", 58 / 47 on "room" (looking up into
      the lens as before). The farmer is no longer in the shot: "trading hall" is the fletcher's cap leaving, the
      cleric's pocket and job block, then dad's. THE STILL on "hall" (300: out/test/twoapples_revoice/
      ta3_final_tu07_hall_300_zones.png, 540x960, 16 samples): the cleric's face sharp and centred (x 40-64 / y
      35-52 %), the bars over him, his brewing stand soft below; the bars and the pier at the edges are still a little
      blurred by the ride (on the old ride's still at this frame only his face read: bars, counter and the right
      half were blur).
    STUB NOW: the ride (TU07_RIDE, keys on "dad" / "last" / "room": TU07_AT_DAD, TU07_AT_LAST); dad's head front,
      then up at the lens's end position from "last" - DAD_LOOK_LEAD. Hero: dad.
    """
    A = C.A
    cells = C.cells(s, "tu")
    dad = cells["dad"]
    dad.look_at(C.at(s, "last") - DAD_LOOK_LEAD, TU07_RIDE["pos1"], ease=10)     # he looks down at the child
    f0, f1 = s.frame_start, s.frame_end
    keys = [(f0, 0.0), (C.at(s, "dad"), TU07_AT_DAD), (C.at(s, "last"), TU07_AT_LAST),
            (C.at(s, "room") - 3, 0.985), (f1, 1.0)]          # word-relative: the ride is the voice's clock
    C.cam_keys(s, None, keys, handheld=0.004, **TU07_RIDE)
    C.rack(s, dad, C.at(s, "dad"), frames=12)          # the windows sharp on the ride, then dad from "dad"
    st.hero(s, "dad", dad)
    C.lights(s, "hall")


# tu07: THE COUNTER RIDE AT A CHILD'S EYE HEIGHT (the story's fallback, the lead's choice: the look down read as a
# cutaway model in every look at it). East along the aisle 0.75 above the floor, looking up through the windows at
# the faces over their job blocks; from the fletcher's window (x 9.0: the re-voice check halved the ride, which
# smeared at the fast voice) to dad's window.
TU07_RIDE = dict(pos=(9.0, -10.55, TC.F + 0.75), target=(10.45, -13.6, TC.F + 1.45),
                 pos1=(13.05, -10.6, TC.F + 0.78), target1=(14.65, -13.4, TC.F + 1.5), lens=24.0, fstop=2.8)
TU07_AT_DAD = 0.57     # tu07: the share of the ride done on "dad" (dad's window coming in) ...
TU07_AT_LAST = 0.82    # ... and on "last"; 0.985 three frames before "room", 1.0 on the last frame (C.cam_keys). With
#                        am_michael these were fixed offsets (35 / 50 / 68 / 87 frames into an 88-frame shot); the
#                        keys sit on the words. THE RE-VOICE CHECK (the smear): the ride now starts at the fletcher
#                        (x 9.0; it was 6.85, at the farmer: 6.2 blocks, 72 % of them in the 23 frames to "dad", 4.7-5.1
#                        blocks/s) and runs at one steady speed to "last" (these shares), then settles
DAD_LOOK_LEAD = 4      # tu07: dad's head turns down to the lens this many frames before "last"


def tu09_lever(st, s, C, nar):
    """BEAT 9  "He pulls a lever, and dad's wall opens."
    frames 395-447 (53 f, 2.21 s), sky under, the wall shut -> open. Words: He 397, pulls 399, a 404, lever 405, and
    413, dad's 416, wall 424, opens 429. The last word is spoken until 439; after it 8 frames to the cut.

    STORY: At the front of dad's cell. Close on Steve's hand flipping the lever on the stone pier. Focus pulls past
    dad's shoulder to the back of the cell: the two stone blocks behind him jerk aside on sticky pistons and a black
    doorway stands open. Dad keeps facing front.
    Cast: Steve (the player, hand and arm), Dad (librarian). Effects: lever switching, two sticky pistons pulling two
    wall blocks sideways into the end wall, rack focus, black doorway behind dad.

    MUST BE SEEN, ON WHICH WORD
      frame 1         close on the lever (the handheld; Steve's arm comes in from the left for the swing)
      "lever"         the lever flips (sync="hand": on the frame his hand is nearest its handle); the swing starts
                      SWING_LEAD frames before the word
      "and dad's wall" the pan right past dad's shoulder onto the back wall (from 2 frames after the flip), the focus
                      pulling there from "dad's"
      "opens"         the wall jerks aside ON the word (the hidden repeater chain: wall_delay(C, s)), the doorway
                      BLACK beside his robe; dad facing front
    THE WALL: THIS SHOT OPENS IT (films/twoapples.py WALL): C.wall_open(frame, who=s.name, player=steve,
      repeater=wall_delay(C, s), sync="hand"); it stays open to cu15.
    THE TECHNICAL CHECK (plan review, am_michael frames): with repeater 4 the pistons moved on "and" (577), 25 frames
      before "opens", after a 9-frame whip pan; the docstring then said "about wall". A repeater chain longer than 4
      is legal in the game (engine.underground open_wall takes the total delay; C.wall_open says so). FIXED: the delay
      is computed from the words ("lever" -> "opens": 24 frames = 9 repeater steps with the fast voice).
    LENS AND TORCH: the b09 lens (14.45, -10.30, -8.65) is 0.1-0.3 block in front of the dad torch (14, -11, F+1),
      inside its (non-solid) block: do not move it north, or the lens sits in the torch's model and bloom.
    SHARED: none (the set's b09: C.cam_hold holds on the lever until the flip, then pans to the wall by the opening).
      Places: ug_lever_stand (Steve, facing south: out of the frame but for his right arm), ug_lever_target,
      ug_door_target. Cast: C.cells(s, "tu"), C.actor("steve", "tu09").
    NEIGHBOURS: before, bx08_slot (the slot, the hands); after, tu10_hug (dad hit from behind).
    NOTES (engine): redstone.flip_by(reach=True): the hand still misses the handle by 0.25-0.31 (it reads in motion:
      the swing smears across the lever); the wall opens 12 frames after the flip, when the pan has arrived; the
      doorway is black on the open frames (DOOR_KEEPS_DARK: mean 11 / 255 against the wall's 83).
    MEASURED (the set's stills out/test/twoapples_set_b09_lever_hand.png, _b09_lever.png): Steve's arm on the lever
      (x 39 / y 45); at the end the doorway open and black beside dad's robe (dad x 72 / y 32). Skin s 0.47.
    MEASURED BY THE LEAD (out/test/twoapples_scout_tu09_lever_592_zones.png, on "wall"): the pan has arrived, the
      doorway stands open and BLACK at the left of dad's robe, dad frontal (eyes x 72 / y 32 at 602, 147 px, 2 degrees
      off the lens); Steve is out of the frame (his arm is in it only around the flip).
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): the flip on 404 (his hand nearest the handle; "lever"
      405), the pistons on 428-431 ("opens" 429), wall_delay 9; the pan 406-427 (0.9 s, from "a" to "wall"; was 9
      frames), the rack from 414; dad x 72 / y 39 from the open on (hero; frontal); the wall log 428 open (tu09).
    STUB NOW: the swing starts SWING_LEAD frames before "lever"; the pan from the flip; the delay from the words.
      Hero: dad.
    """
    f0 = s.frame_start
    A = C.A
    cells = C.cells(s, "tu")
    steve = C.actor("steve", "tu09")
    C.put(steve, f0, "ug_lever_stand")
    st.use(s, steve)
    swing = max(f0, C.at(s, "lever") - SWING_LEAD)
    r = C.wall_open(swing, who=s.name, player=steve, repeater=wall_delay(C, s), sync="hand")
    C.memo["tu_lever"] = r
    flip = r["flip"] if r else C.at(s, "lever")
    opened = r["open"] if r else C.at(s, "opens")
    pan = flip + PAN_AFTER_FLIP                    # the pan leaves the lever right after the click, over "and dad's",
    C.cam_hold(s, "set:b09", pan, frame_end=opened - 1, focus=A["ug_lever_target"])     # and is on the wall by
    C.rack(s, A["ug_door_target"], max(pan, C.at(s, "dad's") - 2), frames=12)          # "wall"; the pistons on "opens"
    st.hero(s, "dad", cells["dad"])
    C.lights(s, "hall")


SWING_LEAD = 4         # tu09: Steve's swing starts this many frames before "lever" (the flip lands on it)
PAN_AFTER_FLIP = 2     # tu09: the pan from the lever to the wall starts this many frames after the flip


def wall_delay(C, s):
    """tu09: the hidden repeater delay (engine.underground open_wall `repeater`, in repeater steps of 2 game ticks
    = 2.4 frames, after the torch's 2 ticks) that moves the pistons on "opens" when the lever flips on "lever":
    from the words, so it follows the voice. A chain of repeaters behind the pier (4 + 4 + 1 for 9) is legal in the
    game; open_wall takes the total. With am_michael it was 14 (36 frames); with the fast voice "lever" 405 ->
    "opens" 429 is 24 frames: 9. (With 4 the pistons moved 25 frames before "opens", after a 9-frame whip pan: the
    technical check of the plan.)"""
    from engine import redstone
    ticks = (C.at(s, "opens") - C.at(s, "lever")) / U.TICK
    return max(1, int(round((ticks - redstone.TORCH_TOGGLE_TICKS) / redstone.REPEATER_TICKS_PER_DELAY)))


def tu10_hug(st, s, C, nar):
    """BEAT 10  "The zombie runs in and hugs him."
    frames 448-485 (38 f, 1.58 s), sky under, the wall open. Words: The 450, zombie 451, runs 458, in 465, and 469,
    hugs 470, him 475. The last word is spoken until 479; after it 6 frames to the cut.

    STORY: From the aisle, low and a little to one side, the lectern filling the bottom third. Dad is hit from behind:
    he flashes red and hops forward against the lectern, the short hop of a mob struck in a one-block cell. The
    attacker is not in the picture at all: beside his robe there is only the black doorway. Dad's eyes stay front.
    Cast: Dad (librarian). Effects: red hurt flash, short knock-back hop toward the lectern, lectern as foreground,
    attacker not rendered in this shot.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "runs in"   dad facing front, the BLACK doorway beside his robe (the wall is open: WALL)
      "hugs"          the blow: red for 12 frames, the jolt (0.05 up for one tick under the cap, 0.05 forward against
                      the lectern: U.hurt_in_cell); his eyes stay front
      NEVER           the attacker (not built, not in the shot); a hop through the cap
    SHARED: none (the set's b10: low and east of the cell axis, 28 mm f/2.8). Cast: C.cells(s, "tu").
    NEIGHBOURS: before, tu09_lever; after, tu11_hard (the portrait, the second blow).
    RISKS (story): the black doorway must stay black at phone size; the attacker is simply not rendered.
    MEASURED (the set's still out/test/twoapples_set_b10_hit.png, just before the blow): dad x 61 / y 36, the black
      doorway beside him x 44 / y 53, the lectern in the bottom third. The engine: dad's head moves 1.0-1.3 % of the
      frame height in the jolt.
    STUB NOW: the blow on "hugs". A slow push would give frame 1 its life: the stub has the handheld. Hero: dad.
    """
    cells = C.cells(s, "tu")
    dad = cells["dad"]
    U.hurt_in_cell(dad, C.at(s, "hugs"), attacker=C.A["ug_door_target"])
    C.cam(s, "set:b10", focus=dad.head, handheld=0.008)
    st.hero(s, "dad", dad)
    C.lights(s, "hall")


def tu11_hard(st, s, C, nar):
    """BEAT 11  "On Hard, we always turn."
    frames 486-521 (36 f, 1.50 s), sky under, the wall open. Words: On 488, Hard 491, we 498, always 500, turn 506.
    The last word is spoken until 514; after it 7 frames to the cut.

    STORY: Tight three-quarter portrait of dad: big nose, brow, book hat. A second blow: the red flash again, a small
    jolt. His colours come back. He is still looking straight ahead. He does not fall and there is no smoke.
    Cast: Dad (librarian). Effects: second red hurt flash, portrait lens, shallow focus.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the portrait (nose, brow, book hat), the black doorway behind his head
      "Hard"          the second blow: red, the jolt (U.hurt_in_cell, 12+ frames after tu10's)
      "turn"          his own colours back; still looking straight ahead
    SHARED: none (the set's b11: 40 mm f/2.0 from the aisle east of his axis). Cast: C.cells(s, "tu").
    NEIGHBOURS: before, tu10_hug; after, tu12_green (the third blow: the swap).
    RISKS (story): "On Hard" heard aloud is two short syllables (only the capital in the caption says difficulty);
      the narration is committed as written.
    MEASURED (the set's still out/test/twoapples_set_b11_portrait.png): tight portrait x 48 / y 42, the black doorway
      behind his head; the engine: the jolt moves his head 2.2 % of the frame height (45-52 %).
    STUB NOW: the blow on "Hard". Hero: dad.
    """
    cells = C.cells(s, "tu")
    dad = cells["dad"]
    U.hurt_in_cell(dad, C.at(s, "hard"), attacker=C.A["ug_door_target"])
    C.cam(s, "set:b11", focus=dad.head, handheld=0.006)
    st.hero(s, "dad", dad)
    C.lights(s, "hall")


def tu12_green(st, s, C, nar):
    """BEAT 12  "Dad goes green under his hat."
    frames 522-564 (43 f, 1.79 s), sky under, the wall open. Words: Dad 524, goes 529, green 534, under 541, his
    544, hat 547. The last word is spoken until 553; after it 11 frames to the cut.

    STORY: Frontal, symmetrical, locked off on the whole cell. One more jolt, and on that frame dad is simply replaced
    where he stands, exactly as in the game: a zombie villager in the very same book hat and robe, green face, arms out
    over the lectern, finishing the little hop. No particles. The black doorway is still open behind him. Hold on the
    hat.
    Cast: Dad (librarian), Dad as zombie villager (librarian). Effects: instant villager to zombie villager swap on
    the blow, no effect, arms-forward zombie pose, locked-off camera.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "goes"   dad (the villager) frontal in the whole cell
      "green"         the swap ON the blow frame: U.infect_in_cell(dad, zdad, frame) and zdad.aggro(frame, ease=0):
                      green face, arms out over the lectern, the jolt finished by the zombie villager
      "hat" .. end    hold on the hat (the pause after the line is 0.6 s); the doorway still open behind him (a strip
                      at his side: dead ahead he hides most of it)
    SHARED: none (the set's b12: frontal, 26 mm f/3.2, locked off: handheld only). Cast: C.cells(s, "tu"),
      C.actor("zdad", "tu").
    NEIGHBOURS: before, tu11_hard; after, cu13_potion (the cure sequence: zombie dad from its first frame).
    RISKS (story): a viewer who does not play may take the instant swap for a glitch. Fallback: make the swap on the
      cut from beat 11 to beat 12 (this shot would then open on zombie dad, finishing the hop).
    MEASURED (the set's still out/test/twoapples_set_b12_turn.png, after the swap): frontal and centred; zombie dad
      with arms out over the lectern (x 58 / y 33); the engine: his head moves 1.0 % of the frame in the jolt.
    THE TECHNICAL CHECK (plan review): the first stub declared only zombie dad as the hero, hidden for the first 17
      frames: FIXED (st.hero for dad, then zombie dad).
    LENS AND TORCH: the b12 lens (14.50, -10.25, -8.75) is 0.1-0.3 block in front of the dad torch (14, -11, F+1),
      inside its (non-solid) block: do not move it north.
    STUB NOW: the swap on "green". Heroes: dad, then zombie dad (st.hero for both; the palette check reads the one
      visible on its frame).
    """
    cells = C.cells(s, "tu")
    dad = cells["dad"]
    zdad = C.actor("zdad", "tu")
    f = C.at(s, "green")
    U.infect_in_cell(dad, zdad, f, attacker=C.A["ug_door_target"])
    zdad.aggro(f, ease=0)
    st.use(s, zdad)
    C.cam(s, "set:b12", focus=dad.head, handheld=0.004)
    st.hero(s, "dad", dad)                         # the villager until "green" (hidden from the swap)
    st.hero(s, "zombie dad", zdad)                 # the zombie villager from the swap (hidden before it)
    C.lights(s, "hall")
