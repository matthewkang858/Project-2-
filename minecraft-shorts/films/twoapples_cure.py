"""Two Apples, sequence CURE: the potion, the one golden apple, the wall that shuts, the five minutes, the trade, and
dad who never looks behind him. Beats 13-19 (shots cu13_potion, cu14_apple, cu15_two, cu16_shakes, cu17_emerald,
cu18_saved, cu19_behind), sky "under". One function per shot; the contract is in films/twoapples_common.py (tags
"cu...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE: the hall in front of dad's cell and down the aisle (films/twoapples_turn.py docstring, THE PLACE; the
  set's "THE HALL"). Anchors: ug_cell_dad (dad, 0.18 west of the cell's middle), ug_cell_dad_mid (cu18, cu19: a head
  turned west to its stop puts his nose into the pier from ug_cell_dad), ug_counter_steve (cu13: Steve at the counter
  east of dad), ug_aisle_dad (Steve in front of dad's cell: cu14, cu17), ug_jump_spot (12.3, -11.35: cu16),
  ug_follow_start (14.5, -11.4) -> ug_follow_end (7.2, -11.4) (cu18: Steve walks away up the aisle), ug_door_target.
THE SKY: "under". LIGHT: C.lights(s, "hall") (+ boost "dad13" in cu13, "dad17" in cu17; lever=False in cu13, cu16,
  cu19: they see through "ug_end_pier", the lever would float), C.glow(s, "counter_bounce") and C.glow(s, "dad_side")
  in cu13 (the see-through pier and wall still cast shadows: without them Steve's trousers clip), "dad_side" in cu19.
THE WALL PLAN: OPEN in cu13 and cu14 (the doorway black behind zombie dad); cu15 SHUTS IT on its last word, "two"
  (C.wall_shut(frame, who=s.name): the pistons push the wall shut over the dark; the only shot here that moves it);
  shut in cu16-cu19.
DAD: the zombie villager (C.actor("zdad", "cu"), arms out: C.cells(..., dad_role="zdad") aggro's him) from cu13 to
  the swap inside cu17; there undead.cure(zdad, dad, ...) replaces him "between one frame and the next" with the
  villager (C.actor("dad", "cu")): no burst, only the dark purple Nausea swirls. From then on the villager: cu17 after
  the swap, cu18 and cu19 at ug_cell_dad_mid, his head turned up the aisle to its stop and HELD there.
SWIRLS (engine/undead.py; the game's colours): weakness dark grey (the splash potion's burst, cu13), strength YELLOW
  (the cure: the first ones rise in cu15, streaming in cu16, up to the swap in cu17), nausea dark purple (after the
  swap: cu17, the last ones in cu18). Swirls are emitted per shot, facing that shot's camera (camera=s); particles in
  the air live on into the next shot of this sequence (no time jump between them).
  THE TECHNICAL CHECK (plan review) measured 4-6 carried swirl meshes on the first frames of cu16, cu17, cu18 and
  cu19, still turned to the previous shot's camera. DECIDED (the lead, Dec 2): ACCEPTED. The cure runs on in story
  time across these cuts, the carried swirls are few and gone within a second, and a C.time_jump at each cut would
  empty the air on the first frame of every shot (each shot's own emission starts there): a worse jump. If one reads
  edge-on in motion (cu19's side view of cu18's nausea swirls is the likeliest), call C.time_jump(s.frame_start) in
  that shot only.
ITEMS: the splash potion is thrown by undead.throw_potion (no bottle in his hand: the engine's note); the golden apple
  in Steve's hand (Player.hold("golden_apple")) in cu13 and cu14, GONE in cu15; the emerald (Player.hold("emerald"))
  in cu17; dad's enchanted book on his crossed arms (C.book, with its glint and its end frame) in cu17; the book in
  Steve's hand (Player.hold("enchanted_book", enchanted=True) + C.stamp_glint) as he walks away in cu18.
THE STORY'S RULES: "He only ever brings one": one apple, no montage of repeats (a second cure adds no discount since
  1.20.2: the other three cells make "always" true). "Dad shakes for five minutes": the cure shake enlarged (shake=3)
  so it reads in a wide. Zombie dad does not react to the potion or the apple.
TAGS: zdad_cu, dad_cu, farmer_cu, fletcher_cu, cleric_cu (C.cells(s, "cu"): placed on each shot's first frame),
  steve_cu13 ... steve_cu18 (one Steve per shot: each holds another item). A new twin: any further "cu..." tag.
SHARED: none of the cameras (each is its shot's own; the stubs use the set's b13-b19; cu14 its own beside the hand).
LENS AND TORCH (the technical check): the cu15 lens start (14.75, -10.50, -8.30) and cu17's (14.00, -10.35, -8.05)
  are 0.1-0.3 block in front of the dad torch (14, -11, F+1), inside its (non-solid) block (so are tu09's and
  tu12's): do not move them north, or the lens sits in the torch's model and bloom.
RE-VOICED (Dec 2: the client's narrator, am_adam x1.35; films/twoapples.py): every shot is about 0.7 x as long. The
  frames / words line of each docstring is the new one; every frame number in a MEASURED section that does not say
  "on the new frames" is am_michael's (1568-frame film; tools/twoapples_revoice_retime prints old -> new). The time-
  dependent code of the stubs is word-relative (C.at) or tied to the shot's own frames; nothing absolute.
"""
import math

from engine import players, undead
from engine import underground as U
from films import twoapples_common as TC


def cu13_potion(st, s, C, nar):
    """BEAT 13  "The player throws a potion and feeds him a golden apple."
    frames 565-627 (63 f, 2.62 s), sky under, the wall open. Words: The 567, player 568, throws 575, a 581, potion
    582, and 595, feeds 597, him 603, a 606, golden 607, apple 615. The last word is spoken until 622; after it 5
    frames to the cut.

    STORY: Side-on along the counter. One casual arm swing from Steve: a splash potion crosses the counter and breaks
    on zombie dad in a burst of dark grey swirls. Steve's other hand comes up into frame holding a golden apple toward
    the green face. Zombie dad does not react.
    Cast: Steve (the player), Dad as zombie villager (librarian). Effects: splash potion of weakness, thrown; dark grey
    splash burst and bottle shards; golden apple in Steve's raised hand.

    MUST BE SEEN, ON WHICH WORD
      frame 1         zombie dad (arms out) behind the lectern, Steve at the counter; the doorway still open
      "throws a potion"   the swing and the bottle across the counter; the dark grey burst on zombie dad
      "golden apple"  Steve's OTHER hand up with the apple toward the green face; zombie dad does not react
    SHARED: none (the set's b13: side-on along the counter from the east, 20 mm f/2.8, see-through "ug_end_pier" +
      "ug_end_wall": C.cam keys them; the lever left out: C.lights(..., lever=False)). Cast: C.cells(s, "cu",
      dad_role="zdad"), C.actor("steve", "cu13") at ug_counter_steve.
    NEIGHBOURS: before, tu12_green (the swap, the turn sequence); after, cu14_apple (close on the apple).
    MEASURED (the set's still out/test/twoapples_set_b13_potion.png, 3 frames before the impact): zombie dad left
      (x 28 / y 44), Steve right (x 76 / y 45) with the apple, the splash in the air between them. COUNTER_BOUNCE at
      70 W (the engine's 35 W clipped his trousers at the hall's light: min channel 11 against 12; now 16) and
      DAD_SIDE_FILL. Somewhat cramped (the set builder's note).
    THE STORY / TECHNICAL CHECK (plan review): the first stub held the apple in Steve's LEFT hand here and in his RIGHT
      in cu14. FIXED: one hand, the right (the game throws and feeds with the main hand; with an apple in the main hand
      a right-click would eat it): the apple comes into the right hand APPLE_SWITCH frames after the throw starts (the
      hotbar switch), raised from "golden" - 4; cu14 keeps him at ug_counter_steve, the same place.
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): the throw from 572 ("throws" 575), the potion hits on
      576 (C.memo["cu_hit"]); the raise from 603 ("golden" 607).
    STUB NOW: the throw THROW_LEAD frames before "throws"; the apple in the right hand from the throw + APPLE_SWITCH,
      raised from "golden". Heroes: zombie dad, Steve.
    """
    f0 = s.frame_start
    cells = C.cells(s, "cu", dad_role="zdad")
    zdad = cells["dad"]
    steve = C.actor("steve", "cu13")
    C.put(steve, f0, "ug_counter_steve", toward="ug_cell_dad")
    st.use(s, steve)
    throw = max(f0 + 1, C.at(s, "throws") - THROW_LEAD)
    hit = undead.throw_potion(steve, zdad, throw, camera=s)          # his right (main) hand swings
    C.memo["cu_hit"] = int(hit)
    # the golden apple comes into the SAME hand (the hotbar switch, instant): the game throws and feeds with the
    # main hand; with an apple in the main hand a right-click would eat it, not throw an off-hand potion
    steve.hold("golden_apple", hand="right", frame=throw + APPLE_SWITCH)
    steve.raise_arm(C.at(s, "golden") - 4, angle=55.0, ease=8, side="r")
    C.cam(s, "set:b13", focus=zdad.head)
    st.hero(s, "zombie dad", zdad)
    st.hero(s, "steve", steve)
    C.lights(s, "hall", lever=False, boost="dad13")
    C.glow(s, "counter_bounce")
    C.glow(s, "dad_side")


THROW_LEAD = 3         # cu13: the throw starts this many frames before "throws"
APPLE_SWITCH = 8       # cu13: the apple is in his (right) hand this many frames after the throw starts


def cu14_apple(st, s, C, nar):
    """BEAT 14  "He only ever brings one."
    frames 628-663 (36 f, 1.50 s), sky under, the wall open. Words: He 630, only 632, ever 639, brings 644, one 650.
    The last word is spoken until 656; after it 7 frames to the cut.

    STORY: Close on the single golden apple in Steve's hand, torchlit, the brightest thing in the frame. The green face
    is soft behind it.
    Cast: Steve (the player, hand), Dad as zombie villager (librarian). Effects: golden apple close-up, long lens,
    shallow focus.

    MUST BE SEEN, ON WHICH WORD
      the whole shot  ONE golden apple in his raised hand, sharp, the brightest thing in the frame (a small thing is
                      seen only if it is what is in focus); the green face soft behind it
      "one"           the apple held still (the word lands on it)
    SHARED: none (the set's b14: beside Steve's right hand, 50 mm f/1.8, aimed and focused on the apple:
      steve.item_point("right", f)). Cast: C.cells(s, "cu", dad_role="zdad"), C.actor("steve", "cu14") at ug_aisle_dad.
    NEIGHBOURS: before, cu13_potion; after, cu15_two (the apple gone, the drift to the doorway).
    RISKS (story): if beat 15's inner thought plays flat, hold on the apple leaving Steve's hand here and let "I always
      hope he'll bring two" run over his empty open palm (that would change cu15: the director of this sequence owns
      both).
    MEASURED (the set's still out/test/twoapples_set_b14_apple.png): the apple centred (x 50 / y 50) and the brightest
      thing in the frame; the green face soft at the top-right edge (a little higher aim shows more of it, the apple
      then sinks toward the caption band).
    THE TECHNICAL CHECK (plan review): the hero was his ARM (off the frame: tools/twoapples_palette failed every run),
      the apple's bottom in the caption band, the green face a sliver. FIXED: the hero is the apple itself (the object
      Player.hold returns = C.held(steve)); Steve stays at ug_counter_steve (cu13's place) and the set's b14 camera is
      carried there (_b14_beside), APPLE_BACK times further from the apple, APPLE_CAM_DZ lower (a lower lens brings the
      far face down toward the near apple) and aimed APPLE_AIM_DZ over it.
    MEASURED ON THE NEW FRAMES (tools/twoapples_palette 650 = "one", final quality, Dec 2; out/test/twoapples_revoice/
      cu14_650_pal_a / _b / _c.png): with the set's distance (pal_a) the apple filled x 16-88 / y 33-78 % and only the
      top of the face showed (both heroes FAIL); now (pal_c) the apple x 34-76 / y 37-67 %, sharp and the brightest
      thing in the frame, Steve's sleeve and hand in the soft foreground at the left, the green face with the book hat
      soft behind it in the upper half (its eyes about y 22 %): the apple PASSES (90 % inside the safe area), zombie
      dad FAILS (48 % inside: his hat in the top icon zone; a background, soft by design: the director may take him
      out of st.hero or aim a hair lower, which sinks the apple into the caption band). Steve's shirt hue ok.
    THE RE-VOICE CHECK (Dec 2, minor): zombie dad was still an st.hero, so tools/twoapples_palette failed this shot
      on every run (48 % inside). FIXED: he is no longer a hero (a soft background by design: the apple is the
      subject); the cells are still built (C.cells), so his green face stays soft behind the apple.
    STUB NOW: the apple in his raised right hand, a slow push toward it (APPLE_PUSH) so frame 1 moves. Hero: the
      apple (zombie dad soft behind it, not a hero).
    """
    f0, f1 = s.frame_start, s.frame_end
    C.cells(s, "cu", dad_role="zdad")             # zombie dad: the soft green face behind the apple (not a hero)
    steve = C.actor("steve", "cu14")
    C.put(steve, f0, "ug_counter_steve", toward="ug_cell_dad")     # where he stood in cu13: no jump across the cut
    apple_ob = steve.hold("golden_apple")                          # the right hand, as in cu13
    steve.raise_arm(f0, angle=55.0, ease=0)
    st.use(s, steve)
    apple = tuple(steve.item_point("right", f0 + 6))
    aim = (apple[0], apple[1], apple[2] + APPLE_AIM_DZ)      # aimed a little over it: the green face comes down
    pos = TC.up(_b14_beside(C, steve, f0, "right"), APPLE_CAM_DZ)
    pos = tuple(a + APPLE_BACK * (p - a) for p, a in zip(pos, apple))      # further back: the apple smaller
    pos1 = tuple(p + APPLE_PUSH * (a - p) for p, a in zip(pos, apple))
    C.cam(s, None, pos=pos, target=aim, pos1=pos1, target1=aim, focus=apple,
          lens=C.camera_spec("set:b14")["lens"], fstop=C.camera_spec("set:b14")["fstop"])
    st.hero(s, "apple", apple_ob)                  # the apple itself (the first stub named his arm: off the frame);
    #                                                zombie dad is NOT a hero (the re-voice check: a soft background
    #                                                by design, as a hero he failed tools/twoapples_palette every run)
    C.lights(s, "hall")


def _b14_beside(C, steve, frame, hand):
    """The set's b14 camera (framed beside Steve's RIGHT hand with him at ug_aisle_dad) carried to where Steve
    stands on `frame`, turned with him, and mirrored to his LEFT hand for hand="left"."""
    spec = C.camera_spec("set:b14")
    ref, ref_yaw = C.A["ug_aisle_dad"], C.yaw("ug_aisle_dad", 0.0) or 0.0
    off = [spec["pos"][i] - ref[i] for i in range(3)]

    def axes(y):                                   # forward and right of a character at yaw y (yaw 0 faces -Y)
        return (math.sin(y), -math.cos(y)), (-math.cos(y), -math.sin(y))
    (fx, fy), (rx, ry) = axes(ref_yaw)
    a_f, a_r = off[0] * fx + off[1] * fy, off[0] * rx + off[1] * ry
    if hand == "left":
        a_r = -a_r
    p, y = steve.pos_at(frame), steve.yaw_at(frame)
    (fx, fy), (rx, ry) = axes(y)
    return (p.x + a_f * fx + a_r * rx, p.y + a_f * fy + a_r * ry, p.z + off[2])


APPLE_PUSH = 0.08      # cu14: the camera moves this share of the way to the apple over the shot
APPLE_AIM_DZ = 0.03    # cu14: the aim this much over the apple (the apple sinks a little, zombie dad comes into y 14+)
APPLE_BACK = 1.45      # cu14: the camera this many times the b14 distance from the apple (at 1.0 the apple filled x
#                        16-88 / y 33-78 % and the green face was cut at the top: tools/twoapples_palette 650 failed)
APPLE_CAM_DZ = -0.25   # cu14: the camera this much lower than the set's b14 (zombie dad lower in the frame)


def cu15_two(st, s, C, nar):
    """BEAT 15  "I always hope he'll bring two."
    frames 664-705 (42 f, 1.75 s), sky under, the wall open -> shut. Words: I 666, always 668, hope 674, he'll 678,
    bring 681, two 685. The last word is spoken until 692; after it 13 frames to the cut.

    STORY: The apple is gone from Steve's hand, which drops out of frame. The first yellow swirls rise off zombie dad.
    The camera drifts past his shoulder toward the black doorway behind him. Nothing comes out of it. On the last word
    the pistons push the wall shut over the dark.
    Cast: Dad as zombie villager (librarian), Steve (the player, hand). Effects: slow drift toward the dark doorway,
    sticky pistons closing the wall, yellow Strength swirls starting, nothing visible in the doorway.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the drift already moving (ease_out); Steve's empty hand dropping out of frame (NOT IN THE STUB:
                      Steve at ug_aisle_dad stands where this camera passes; he needs a spot beside the lens path)
      "hope"          the first yellow swirls off zombie dad; the black doorway beside / behind him, nothing in it
      "two"           THE WALL SHUTS (C.wall_shut on "two": the pistons push the two blocks back over the dark)
    THE WALL: THIS SHOT SHUTS IT (films/twoapples.py WALL), on its last word.
    SHARED: none (the set's b15: past his shoulder toward the doorway, 32 mm f/2.4, a drift pos0 -> pos, focus on the
      doorway (14.6, -15.0, F+1)). Cast: C.cells(s, "cu", dad_role="zdad").
    NEIGHBOURS: before, cu14_apple; after, cu16_shakes (wide down the aisle).
    MEASURED (the set's still out/test/twoapples_set_b15_drift.png): the black doorway x 60 / y 50 beside the
      zombie's face (x 81 / y 24: near the icon column's edge), the first yellow swirls.
    STUB NOW: the set's staging; swirls from frame 1; the wall shut on "two". Hero: zombie dad.
    """
    f0, f1 = s.frame_start, s.frame_end
    cells = C.cells(s, "cu", dad_role="zdad")
    zdad = cells["dad"]
    undead.effect_swirls(zdad, f0, f1, effect="strength", camera=s)
    C.wall_shut(C.at(s, "two"), who=s.name)
    C.cam(s, "set:b15", focus=(14.6, -15.0, TC.F + 1.0))
    st.hero(s, "zombie dad", zdad)
    C.lights(s, "hall")


def cu16_shakes(st, s, C, nar):
    """BEAT 16  "Dad shakes for five minutes."
    frames 706-741 (36 f, 1.50 s), sky under, the wall shut. Words: Dad 708, shakes 712, for 718, five 721, minutes
    727. The last word is spoken until 734; after it 7 frames to the cut.

    STORY: Wide down the aisle. Zombie dad shakes in his cell on the left, yellow swirls streaming up off him. In the
    middle of the aisle Steve jumps on the spot, again and again, looking at nothing. Farmer, fletcher and cleric
    stare straight ahead out of their cells.
    Cast: Dad as zombie villager, Steve, Farmer, Fletcher, Cleric. Effects: zombie villager cure shake, enlarged about
    three times so it reads in a wide; yellow swirl particles; Steve jump loop.

    MUST BE SEEN, ON WHICH WORD
      frame 1         Steve already in the air (the jump loop starts before the shot: a new twin), zombie dad shaking
                      with yellow swirls in his window on the left
      "shakes"        the shake reads (undead.shake 3.0: enlarged on purpose, the story's choice)
      "five minutes"  the three others staring straight ahead; the aisle falling off into the dark
    SHARED: none (the set's b16: wide from the aisle's east end, 20 mm f/4, see-through "ug_end_pier": the lever left
      out). Cast: C.cells(s, "cu", dad_role="zdad"), C.actor("steve", "cu16") at ug_jump_spot.
    NEIGHBOURS: before, cu15_two (the wall shut); after, cu17_emerald (the swap, the trade).
    RISKS (story): the game's cure shake is a fine tremble that vanishes in a wide: enlarged here; if it still does
      not read, move in to a medium shot of dad with Steve jumping soft in the background.
    THE TECHNICAL CHECK (plan review): U.jump_loop keys the open-air jump: Steve's head went up to 0.167 into the
      aisle's ceiling on 13 of 51 frames (visible: his hair cut flat at the top of a jump). FIXED: C.under_ceiling
      clamps the root's height keys so the head stays under F + 3 (the game's hitbox stops at 1.2 under a 3-high
      ceiling). MEASURED ON THE NEW FRAMES (tools/twoapples_probe --ceiling cu16_shakes, Dec 2): the highest head
      point -7.010 against the ceiling's -7.000: 0 frames into it.
    MEASURED (the set's still out/test/twoapples_set_b16_aisle.png, the top of a jump): zombie dad with yellow swirls
      at the left (x 16 / y 44), the three in their windows, Steve at the top of a jump (x 74 / y 31), the lantern
      right of him, the aisle falling into darkness; Steve's trousers 36: ok.
    STUB NOW: the set's staging. Heroes: zombie dad, Steve.
    """
    f0, f1 = s.frame_start, s.frame_end
    cells = C.cells(s, "cu", dad_role="zdad")
    zdad = cells["dad"]
    undead.shake(zdad, f0, f1, 3.0)
    undead.effect_swirls(zdad, f0, f1, effect="strength", camera=s)
    steve = C.actor("steve", "cu16")
    C.put(steve, f0 - JUMP_PRE, "ug_jump_spot")
    U.jump_loop(steve, f0 - JUMP_PRE, f1)
    C.under_ceiling(steve, f0 - JUMP_PRE, f1 + 1)      # the head stays under the aisle's ceiling (it poked 0.17 in)
    st.use(s, steve)
    C.cam(s, "set:b16", focus=steve.head)
    st.hero(s, "zombie dad", zdad)
    st.hero(s, "steve", steve)
    C.lights(s, "hall", lever=False)


JUMP_PRE = 6           # cu16: the jump loop begins this many frames before the shot


def cu17_emerald(st, s, C, nar):
    """BEAT 17  "Then he's dad again, and Mending costs one emerald."
    frames 742-797 (56 f, 2.33 s), sky under, the wall shut. Words: Then 744, he's 746, dad 749, again 754, and 763,
    Mending 764, costs 772, one 778, emerald 782. The last word is spoken until 791; after it 6 frames to the cut.

    STORY: Over Steve's shoulder at the counter. Between one frame and the next the shaking stops and the librarian
    stands there again: pink skin, same hat, no burst, only dark purple swirls drifting off him. Steve holds up a single
    emerald. Dad's arm comes up at once, holding out an enchanted book with its glint.
    Cast: Dad as zombie villager, Dad (librarian), Steve. Effects: instant zombie villager to villager swap, no effect;
    dark purple Nausea swirls; one emerald held so it reads from behind; enchanted book with glint.

    MUST BE SEEN, ON WHICH WORD
      frame 1         zombie dad shaking with yellow swirls, over Steve's shoulder
      "dad"           THE SWAP on this word: undead.cure(zdad, dad, frame 1, swap) (no burst; the shake stops; the
                      nausea swirls begin)
      "Mending"       Steve holds up the emerald (big, LOW in the frame, readable from behind: flat items lie along
                      the hand; raise_arm 55 puts it below the caption band, 80 put it in the band and hid the book)
      "costs" .. "emerald"   dad holds out the enchanted book on his crossed arms, its glint; his face above it
    SHARED: none (the set's b17: over Steve's shoulder at ug_aisle_dad, 35 mm f/2.8). Cast: C.cells(s, "cu",
      dad_role="zdad"), C.actor("dad", "cu") (from the swap), C.actor("steve", "cu17").
    NEIGHBOURS: before, cu16_shakes; after, cu18_saved (the portrait: his head follows Steve).
    RISKS (story): this packs the end of the cure and the trade into one shot. The story's fallback (two shots under
      the sentence, the swap on "dad again", the emerald and book on "one emerald") is NOT available: the plan has one
      shot here (the cure sequence already has seven). The word Mending only reads in the caption; the picture says
      book for one emerald, which is enough.
    MEASURED (the set's still out/test/twoapples_set_b17_trade.png): the emerald big and low (x 49 / y 80, below the
      caption band), dad with the glinting book (x 50 / y 45). palette: "robe hue" fails on a few near-black robe
      pixels (rgb 24, 16, 19: hue undefined there); the face s 0.47.
    MEASURED BY THE LEAD (out/test/twoapples_scout_cu17_emerald_1092_zones.png, on "emerald"): dad cured, the
      glinting book on his arms (its top at y 55-65 %: touching the caption band), the emerald big and low (y 70-90 %),
      dad's eyes x 50 / y 45, 11 degrees off the lens; the zombie villager is gone from the swap on (geo at 1090).
    STUB NOW: the swap on "dad", the emerald raised from "Mending", the book from "costs" to the end; the nausea swirls
      from the swap to the end of THIS shot (cu18 emits its own, facing its camera). Heroes: dad, the emerald.
    """
    f0, f1 = s.frame_start, s.frame_end
    cells = C.cells(s, "cu", dad_role="zdad")
    zdad = cells["dad"]
    dad = C.actor("dad", "cu")
    steve = C.actor("steve", "cu17")
    C.put(steve, f0, "ug_aisle_dad")
    steve.hold("emerald")
    st.use(s, steve, dad)
    swap = C.at(s, "dad")
    cure = undead.cure(zdad, dad, f0, swap, camera=s, player=None, shake=1.0, nausea=f1 - swap + 1)
    C.memo["cu_cure"] = cure
    dad.look_at(swap, steve, ease=0)
    steve.raise_arm(C.at(s, "mending") - 4, angle=EMERALD_RAISE, ease=6)
    C.book(dad, C.at(s, "costs"), f1 + 1)
    C.cam(s, "set:b17", focus=zdad.head)
    C.rack(s, dad, swap, frames=4)
    st.hero(s, "dad", dad)
    C.lights(s, "hall", boost="dad17")


EMERALD_RAISE = 55.0   # cu17: Steve's arm (degrees): the emerald low in the frame (the set builder's measure)


def cu18_saved(st, s, C, nar):
    """BEAT 18  "Dad thinks the player saved him."
    frames 798-836 (39 f, 1.62 s), sky under, the wall shut. Words: Dad 800, thinks 806, the 810, player 812, saved
    818, him 825. The last word is spoken until 829; after it 7 frames to the cut.

    STORY: Portrait of dad. His head follows Steve walking away up the aisle with the book until it reaches its stop,
    and stays turned that way. The book's glint goes soft in the distance.
    Cast: Dad (librarian), Steve (the player, walking away, out of focus). Effects: head follow to the seventy-degree
    stop and hold, enchanted book in Steve's hand, last purple swirls.

    MUST BE SEEN, ON WHICH WORD
      frame 1         dad's face, his head already turning after Steve (who walks from frame 1, under the lens)
      "saved"         his head at its stop (70 degrees), turned up the aisle, HELD to the last frame
      the whole shot  the last purple swirls
    SHARED: place ug_cell_dad_mid (here and cu19: a head turned west to its stop). Camera: the set's b18 (from in front,
      a little above his eyes, 50 mm f/2.0). Cast: C.cells(s, "cu", dad_at="ug_cell_dad_mid"), C.actor("steve", "cu18")
      walking ug_follow_start -> ug_follow_end with the book.
    NEIGHBOURS: before, cu17_emerald; after, cu19_behind (the same cell from the side, through the end wall).
    KNOWN LIMIT (the set builder; the story's own): the book's glint in the distance and dad's face are not in one
      frame (Steve walks under the lens). Left out, as the story allows.
    MEASURED (the set's still out/test/twoapples_set_b18_follow.png, near the end): his face turned to profile at the
      stop (x 35 / y 47). Check his head against the 26-degrees-beyond-profile rule with tools/twoapples_geo: a head
      at its stop must still show the nose to this lens.
    THE RE-VOICE CHECK (Dec 2, minor): Steve walked from frame 1, so dad's head (following him) reached its stop
      12 frames after "saved" (60 degrees on the word, 70 at about 830: a 6-frame hold). FIXED: Steve sets off
      STEVE_TO_STOP = 32 frames before "saved" (786: a pre-roll; steve_cu18 is in no shot before). MEASURED
      (tools/check_twoapples_revoice_probe --who dad_cu, head against body): 44.9 degrees on frame 1 (798: already
      turning), 60.2 on "thinks", 66.6 on "player", 70.0 (the stop) on "saved" (818), held at 70.0 to the last frame
      (836: 19 frames); geo: his nose 37 degrees off the lens on frame 1, 62 from "saved" to the cut (the nose reads,
      under the 116 limit); Steve reaches ug_follow_end about 829, out of the frame (under the lens).
    STUB NOW: the set's staging, Steve's walk on "saved" (above). Hero: dad.
    """
    f0, f1 = s.frame_start, s.frame_end
    A = C.A
    steve = C.actor("steve", "cu18")
    a, b = A["ug_follow_start"], A["ug_follow_end"]
    # his walk is tied to "saved": dad's head (dad.track, step 2, ease 4) reaches its 70-degree stop STEVE_TO_STOP
    # frames after Steve sets off, so he sets off that long before the word (a pre-roll at the fast voice:
    # steve_cu18 is in no shot before; from frame 1 the head reached the stop 12 frames after "saved")
    fw = C.at(s, "saved") - STEVE_TO_STOP
    steve.place(fw, a, TC.yaw_to(a, b))
    steve.hold("enchanted_book", enchanted=True)
    C.stamp_glint(steve)
    steve.walk(fw, [a, b], speed=players.WALK_SPEED)
    st.use(s, steve)
    cells = C.cells(s, "cu", dad_at="ug_cell_dad_mid", look=lambda n: steve if n == "dad"
                    else TC.up(A["ug_aisle_%s" % n], TC.LOOK_FRONT_DZ))
    dad = cells["dad"]
    dad.track(f0, f1, steve, step=2, ease=4)
    undead.effect_swirls(dad, f0, f1, effect="nausea", camera=s)
    C.cam(s, "set:b18", focus=dad.head)
    st.hero(s, "dad", dad)
    C.lights(s, "hall")


STEVE_TO_STOP = 32     # cu18: dad's head is at its stop this many frames after Steve sets off (measured: 31.8 degrees
#                        16 frames in, 60.2 at 20, 67.4 at 27, 70 at about 32)


def cu19_behind(st, s, C, nar):
    """BEAT 19  "He never looks behind him."
    frames 837-881 (45 f, 1.88 s), sky under, the wall shut. Words: He 839, never 841, looks 846, behind 851, him
    859. The last word is spoken until 864; after it 17 frames to the cut.

    STORY: Same cell from the side and lower, through the end wall, so the wall behind him is in the picture. Dad still
    gazes up the aisle. The camera slides slowly off his face onto the stone directly behind his back, the seam of the
    piston wall, and holds there.
    Cast: Dad (librarian). Effects: see-through end wall for the camera, slow lateral slide and focus pull to the wall,
    visible seam in the back wall.

    MUST BE SEEN, ON WHICH WORD
      frame 1         dad in profile gazing up the aisle (his head at its stop, as cu18 left it); the slide moving
      "looks"         the camera sliding off his face
      "behind him" .. end   the stone behind his back: the seam between the piston wall's two blocks (PLACES "seam"),
                      in focus, HELD (the pause after the line is 0.85 s: the story turns)
    THE WALL: shut (WALL): the seam is the closed door; nothing moves.
    SHARED: place ug_cell_dad_mid. Camera: the set's b19 (through the see-through "ug_end_wall" + "ug_end_pier" from the
      north-east, lower than his face, 32 mm f/2.4, the slide pos0 -> pos; the lever left out). Cast: C.cells(s, "cu",
      dad_at="ug_cell_dad_mid") with dad looking at the camera spec's "look" point (up the aisle).
    NEIGHBOURS: before, cu18_saved; after, sq20_grow (the square at dusk: the only daylight in the second half).
    MEASURED (the set's stills out/test/twoapples_set_b19_behind_start.png, _b19_behind.png): profile at the start
      (x 44 / y 48); the slide ends on the piston wall's stone (seam x 50 / y 50), dad at the right edge. Dark; the
      palette's "robe hue" fails on near-black pixels of his shaded side (DAD_SIDE_FILL 10 W lifts it a little).
    STUB NOW: the set's staging; the focus racks from his head to the seam on "behind". Hero: dad.
    """
    cam = C.camera_spec("set:b19")
    cells = C.cells(s, "cu", dad_at="ug_cell_dad_mid", look=lambda n: cam["look"] if n == "dad"
                    else TC.up(C.A["ug_aisle_%s" % n], TC.LOOK_FRONT_DZ))
    dad = cells["dad"]
    C.cam(s, "set:b19", focus=dad.head)
    C.rack(s, C.P("seam"), C.at(s, "behind") - 2, frames=14)
    st.hero(s, "dad", dad)
    C.lights(s, "hall", lever=False)
    C.glow(s, "dad_side")
