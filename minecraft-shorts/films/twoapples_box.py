"""Two Apples, sequence BOX: everything the twist rests on. The slot of the zombie box seen from the floor of the back
corner (twice: with the hands, then black), the flashback at the foot of the stairs (the zombie finds the child; the
last blow), and the inside of the box. Beats 8, 21, 22, 23, 24 (shots bx08_slot, bx21_small, bx22_found, bx23_kill,
bx24_kept), sky "under". One function per shot; the contract is in films/twoapples_common.py (tags "bx...", C.actor,
C.cam, C.lights, st.use / st.hero). bx08 is cut in between tu07 and tu09 (the order of the film).

THE PLACES (films/twoapples_set.py "THE BACK CORNER AND THE BOX", "THE HALL"):
  THE BACK CORNER: the leg x 16..19, y -17..-13, 4 wide, one block past the slot, its one torch on the east wall
  (19, -14, F+1), 4 blocks from the slot. THE ZOMBIE BOX (14, -16): 1 x 1 x 2 inside, stone, a smooth stone lid at
  F+2, its only opening the SLOT of iron bars at floor level in its east wall (15, -16, F), black inside (BOX_SEALED:
  the game would light it to about level 6 through the bars; a film choice the story needs). The open piston wall
  joins it to dad's cell: the doorway behind dad IS the box. Steve's walk past the slot: U.STEVE_PAST ((17.6, -16.65)
  -> (17.6, -12.2), south to north, frame left to right, 2.15 from the lens). U.SLOT_FACE: the slot's bars (a focus
  point). ug_box / ta_box_baby (14.5, -15.5, F): inside the box (ta_box_baby turned 20 degrees from the door toward
  the bx24 lens). THE STAIR FOOT: ug_stair_foot (5, -9.55, F), where the steps meet the hall; the aisle west of it
  (x -8..4) has no torch and falls off into the dark; ta_zombie_out (2.4, -11, F) the zombie stepping out of it;
  ta_kill_steve (5, -10.3, F) / ta_kill_zombie (3.65, -11.45, F) for the last blow (1.4 blocks apart).
THE SKY: "under". LIGHT: C.lights(s, "box") everywhere here (the hall's fill OFF: it passes walls and would light the
  box and the dark west aisle); bx08 boost "corner" (the corner torch x 1.8 on the hands); bx24 boost "dad24" and
  C.glow(s, "slot_strip") (the whole shot: his only light while the wall is shut) + C.glow(s, "doorway_glow",
  start=r["open"]) (the warm light that falls in when the wall opens).
THE WALL PLAN: shut in bx08 (the slot only), bx21, bx22, bx23; bx24 OPENS it from inside the box (C.wall_open(frame,
  who=s.name, relight=(st, s)): the lever flips off screen; the doorway's floor and ceiling and the box come up lit in
  this shot only).
THE TWIST (films/twoapples_common.py contract): the baby zombie villager in bx08 is a soft green shape and two tiny
  hands, his FACE NEVER READS (U.hands_in_slot(face="away") turns his head down and away; U.shade_face keeps his head
  and robe out of the corner torch, static for the film; focus on the boots); bx21 shows the slot black and EMPTY;
  bx22 shows the child as an ordinary villager for the last time; the first time his green face reads is bx24, framed
  as the child in sq02 (CAMS "box" = the mirror of CAMS "lip"). Story risk: if the small green figure in the dark box
  does not read as the narrator, the ending is lost: match sq02's framing exactly, let the opening wall light him
  fully, hold the full second before he moves.
TAGS: steve_bx08, steve_bx21, steve_bx23, zchild_bx (bx08: shade_face is set on him), zchild_bx24 (bx24: a separate
  model, not shade-linked), child_bx (bx22), zombie_bx22, zombie_bx23, rotten_flesh_bx (bx23), dad_bx (bx24).
  A new twin: any further "bx..." tag.
SHARED: CAMS["slot"] (bx08: CAMS["slot_locked"], focus on its "boot" point; bx21: CAMS["slot"] with the push, focus
  U.SLOT_FACE); CAMS["box"] (bx24, the mirror of sq02's CAMS["lip"]: keep lens, stop, distance, eye height and the
  screen direction of the look).
RE-VOICED (Dec 2: the client's narrator, am_adam x1.35; films/twoapples.py): bx08, bx21 and bx22 are about 0.7-0.8 x
  as long, bx23 0.8 x (b23's pause kept at 1.15 s), bx24 0.88 x. The frames / words line of each docstring is the new
  one; every frame number in a MEASURED section that does not say "on the new frames" is am_michael's (1557 / 1568
  frames: bx24 was 1465-1557, then 1476-1568; tools/twoapples_revoice_retime prints old -> new). The stubs' time-
  dependent code is word-relative (C.at) or relative to the shot's own frames (STEVE_PRE, STEVE_DELAY, ZOMBIE_PRE,
  TURN_BEFORE_END): nothing absolute. THE MUSIC stops on bx24's cut (films/twoapples.py MUSIC: it drains over bx23's
  last second): bx24 plays dry.
"""
import math

from engine import players, undead
from engine import underground as U
from films import twoapples_common as TC


def _steve_past(C, s, tag, start):
    """Steve walking U.STEVE_PAST (south to north past the slot, under the slot camera's line) from `start` (a twin
    may start before the shot). Returns him (st.use'd)."""
    steve = C.actor("steve", tag)
    path = U.STEVE_PAST
    steve.place(start, path[0], TC.yaw_to(path[0], path[1]))
    steve.walk(start, path, speed=players.WALK_SPEED)
    C.st.use(s, steve)
    return steve


def _legs(steve):
    """Steve's legs (what the slot shots are about)."""
    return [o for o in (getattr(steve, "leg_l", None), getattr(steve, "leg_r", None)) if o is not None]


def bx08_slot(st, s, C, nar):
    """BEAT 8  "The player keeps one zombie down here."
    frames 348-394 (47 f, 1.96 s), sky under, the wall shut. Words: The 350, player 351, keeps 357, one 363, zombie
    367, down 375, here 379. The last word is spoken until 384; after it 10 frames to the cut.

    STORY: The back corner of the hall, camera on the floor, focus on Steve's boots as his legs walk past. Behind them,
    soft, the sealed stone box: its only opening is a slot of iron bars at floor level, one block high, black inside.
    In the black something green shifts, and two tiny hands rest between the bars at the height of Steve's knees.
    Steve does not look down.
    Cast: Steve (the player, legs only), Baby zombie villager (a soft green shape and two hands, face never readable).
    Effects: sealed stone box with a floor-level iron bar slot, one torch well away from the slot so the inside stays
    black, the focus held on the boots, the slot defocused.

    MUST BE SEEN, ON WHICH WORD
      frame 1         Steve's legs already walking (a twin pre-rolled STEVE_PRE frames), the slot soft behind
      "player"        the boots crossing the lens's line, SHARP (legs-together frames: walking legs smear in motion
                      blur), the slot black and soft behind them
      "one zombie"    in the black a green shape shifts; the two tiny hands between the bars (the corner torch on them)
      NEVER           his face (it must not read: the twist); Steve looking down
    SHARED: CAMS["slot_locked"] (= CAMS["slot"] without its push; bx21 uses the push), focus on its "boot" point. Cast:
      C.actor("steve", "bx08"), C.actor("zchild", "bx") with U.hands_in_slot(zv, frame 1) + U.shade_face(C.v, zv).
    NEIGHBOURS: before, tu07_hall (dad looks up at us); after, tu09_lever (the lever: the turn sequence).
    RISKS (story): a soft green shape behind low bars has to say zombie without showing a face or a size. If it reads
      as nothing, bring the green head one step closer to the torch strip while keeping it out of focus. If it gives
      the twist away, show the slot black and empty of everything but the two hands. Do not use a full-size zombie
      arm: it would be a lie on second viewing.
    MEASURED (the set's stills out/test/twoapples_set_b08_slot_boots.png, _slot_boots_hands.png): his leg near the lens
      on the legs-together frame, the slot soft behind (x 51 / y 51); 16 frames later two green hands between the bars
      (a few green pixels), the head a dark green shape; CORNER_KEY x 1.8; trousers ok.
    MEASURED BY THE LEAD (out/test/twoapples_scout_s40_bx08_slot_516_zones.png, on "zombie"): Steve has passed; the
      slot soft at the frame's middle, a dark green head shape and a green hand between the bars; the face does not
      read (his head 78 degrees off the lens, turned down, out of the corner torch). By the path (not rendered) Steve's
      boots cross the lens's line about frame 495, 1.25 blocks into his walk from 488, around "player" (493): pick the
      legs-together frames there.
    STUB NOW: the set's staging; his head shifts a little at "zombie" (still turned away). Heroes: Steve's legs, the
      hands.
    """
    f0 = s.frame_start
    steve = _steve_past(C, s, "bx08", f0 - STEVE_PRE)
    zv = C.actor("zchild", "bx")
    U.hands_in_slot(zv, f0)
    U.shade_face(C.v, zv)
    hx, hy, hz = U.HIDE_FACE_LOOK
    zv.look_at(C.at(s, "zombie") - 4, (hx + 0.15, hy - 0.25, hz), ease=10)
    st.use(s, zv)
    cam = TC.CAMS["slot_locked"]
    C.cam(s, "slot_locked", focus=cam["boot"], handheld=0.004)
    st.hero(s, "boots", *_legs(steve))
    C.lights(s, "box", boost="corner")


STEVE_PRE = 2          # bx08: Steve starts walking this many frames before the shot


def bx21_small(st, s, C, nar):
    """BEAT 21  "I'm still small."
    frames 939-972 (34 f, 1.42 s), sky under, the wall shut. Words: I'm 941, still 944, small 949. The last word is
    spoken until 958; after it 14 frames to the cut.

    STORY: The back corner again, camera on the floor. The slot of iron bars at floor level, black inside, no hands this
    time. Steve's legs walk past: the whole slot ends at his waist. Slow push in on the bars.
    Cast: Steve (the player, legs only). Effects: floor-level iron bar slot, slow push in, black interior.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the push already moving (ease_out), the slot black and EMPTY (no hands, no green)
      "still"         Steve's legs passing between the lens and the slot: the slot ends at his waist
      "small" .. end  the bars, black inside, the push in
    SHARED: CAMS["slot"] (the same camera as bx08, with its push to pos1), focus U.SLOT_FACE. Cast:
      C.actor("steve", "bx21").
    NEIGHBOURS: before, sq20_grow (the square at dusk); after, bx22_found (the flashback at the stair foot).
    MEASURED (the set's still out/test/twoapples_set_b21_slot.png): the black slot (x 51 / y 51), legs passing,
      trousers ok (15).
    STUB NOW: the set's staging; Steve's walk begins on frame 1 + STEVE_DELAY (his crossing on "still"). Heroes: the
      slot (its bars are the hero: Steve's legs as the moving thing).
    """
    f0 = s.frame_start
    steve = _steve_past(C, s, "bx21", f0 + STEVE_DELAY)
    C.cam(s, "slot", focus=U.SLOT_FACE, handheld=0.004)
    st.hero(s, "legs", *_legs(steve))
    C.lights(s, "box")


STEVE_DELAY = 2        # bx21: Steve's walk begins this many frames after the shot's first


def bx22_found(st, s, C, nar):
    """BEAT 22  "The night I came down, the zombie found me first."
    frames 973-1029 (57 f, 2.38 s), sky under, the wall shut. Words: The 975, night 976, I 980, came 983, down 988,
    the 998, zombie 1000, found 1007, me 1011, first 1013. The last word is spoken until 1022; after it 7 frames to
    the cut.

    STORY: Flashback at the foot of the stairs. The baby villager, still an ordinary villager, stops where the steps
    meet the hall, three-quarter front. In the dark aisle behind him a full-size zombie steps out, arms raised,
    rim-lit by one torch. He turns his big head toward it. Cut before it reaches him.
    Cast: Baby villager (narrator), Zombie (adult). Effects: torch rim light on the zombie, zombie arms raised,
    walking, cut before contact.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the child at the stair foot, three-quarter front (an ordinary villager: the flashback); the
                      zombie already walking out of the dark (pre-rolled: in no shot before)
      "came down"     the child stops where the steps meet the hall
      "zombie"        the zombie stepping out, arms raised, rim-lit by the stair foot's torch against the black aisle
      "found me first"  the child's big head turns toward it (cheated toward the lens: never the blank box); CUT
                      before it reaches him (the last frames: the zombie still 1.5 blocks or more away)
    SHARED: none (the set's b22: 24 mm f/2.8 from the east along the aisle). Places: ug_stair_foot, ta_zombie_out.
      Cast: C.actor("child", "bx"), C.actor("zombie", "bx22").
    NEIGHBOURS: before, bx21_small; after, bx23_kill ("Same spot": the last blow).
    RISKS (story): a dark mob on a dark set: the adult zombie needs a torch rim light or it disappears into the
      deepslate (the stair foot's torch, ug_foot, is his rim). If the loose zombie raises the question of why it is
      out, stage it stepping out of the open piston doorway at the end of the aisle.
    MEASURED (the set's still out/test/twoapples_set_b22_foot.png): the child three-quarter (x 72 / y 54); the zombie
      with arms raised against the dark west aisle (x 22 / y 42).
    MEASURED BY THE LEAD (tools/twoapples_geo): the stub's zombie reaches ta_zombie_out 11 frames into the shot and
      STANDS there for the rest of it (eyes x 22 / y 42 from 1340 to 1395: the story wants him stepping out toward the
      child, cut before contact: stretch his walk over the shot); the child's eyes x 72 / y 54 (37 px), looking into the
      lens on 1340, 65 degrees off it once turned to the zombie (1395).
    THE STORY CHECK (plan review, am_michael frames): the zombie was in the frame from the first frame and stood still
      from about 1340; the child was placed standing, so "he stops" on "came down" was not staged. RESTAGED IN THE STUB
      (the lead's fix pass): the child walks down the last half steps (pre-rolled at CHILD_SPEED: child_bx is in no
      shot before) and stops at ug_stair_foot ON "down", half turned to the lens; the zombie stands in the black of the
      west aisle (ZOMBIE_FROM, no torch west of the stair foot), walks out to ta_zombie_out arriving 2 frames after
      "zombie" (into the stair foot torch's rim light), then creeps on toward ZOMBIE_TO (ZOMBIE_CREEP): still 2.0 blocks
      from the child at the cut; the child's head turns to him from "zombie" (C.cheat, max_off 65).
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): the child stops on "down" (988: eyes x 72 / y 54, 37 px),
      0 degrees off the lens on 996-1000, turned to the zombie by "found" (1007: 63 degrees off), 65 to the cut; the
      zombie's eyes x 15 / y 45 on frame 1 (973, 38 px: IN the frame, in the black: not rendered yet, whether he is
      invisible there is the director's first still), 21 / 43 on "zombie" (1000), 26 / 41 at the cut (still creeping).
      The child is behind the landing's east wall on frame 1 (973: the eyes blocked by deepslate) and steps into view
      within the first frames (clear on 988); --bodies finds his body touching the bottom stair block on 973-977 (the
      walk's straight line between two step points cuts the step's corner). DIRECTOR: frame 1 of the story wants him
      at the stair foot: start his walk on the last step if the first frames must show him.
    STUB NOW: as above. Heroes: the child, the zombie.
    """
    f0, f1 = s.frame_start, s.frame_end
    cam = C.camera_spec("set:b22")
    # the child comes down the last two half steps of ug_down and stops at the stair foot on "down" (pre-rolled:
    # child_bx is in no shot before; he is walking on frame 1)
    kid = C.actor("child", "bx")
    path = [p for p in C.paths["ug_down"] if -8.0 <= p[1] <= -7.5] + \
        [p for p in C.paths["ug_down"] if -9.4 < p[1] < -8.0] + [C.P("ug_stair_foot")]
    stop = C.at(s, "down")
    length = sum(math.dist(a, b) for a, b in zip(path, path[1:]))
    fk = stop - int(round(length / CHILD_SPEED * TC.FPS))
    kid.place(fk, path[0], TC.yaw_to(path[0], path[1]))
    kid.walk(fk, path, speed=CHILD_SPEED)
    kid.look_at(fk, C.to_lens(kid, fk, C.P("ug_stair_foot"), cam["pos"], 30.0), ease=0)
    kid.turn(stop, 0.5 * TC.yaw_to(C.P("ug_stair_foot"), cam["pos"]), ease=6)   # he stops, half turned to us
    kid.look_at(stop, C.to_lens(kid, stop + 6, (cam["pos"][0], cam["pos"][1], kid.eye_point(stop).z),
                                cam["pos"], 30.0), ease=6)
    # the zombie: black in the dark west aisle (no torch west of the stair foot) until he steps into the stair
    # foot torch's rim light on "zombie", then one step more toward the child; still 1.5+ blocks away at the cut
    z = C.actor("zombie", "bx22")
    a, b, c = ZOMBIE_FROM, C.P("zombie_out"), ZOMBIE_TO
    zw = C.at(s, "zombie") + 2 - int(round(math.dist(a, b) / 2.33 * TC.FPS))
    z.place(f0, a, TC.yaw_to(a, b))
    z.aggro(f0, ease=0)
    z.look_at(f0, kid, ease=0)
    end = z.walk(zw, [a, b])
    z.walk(end + 6, [b, c], speed=ZOMBIE_CREEP)
    turn = C.at(s, "zombie")
    kid.look_at(turn, C.cheat(kid, turn + 8, z.eye_point(turn + 8), cam["pos"], max_off=65.0), ease=8)
    st.use(s, kid, z)
    C.cam(s, "set:b22", focus=kid.head)
    st.hero(s, "child", kid)
    st.hero(s, "zombie", z)
    C.lights(s, "box")


CHILD_SPEED = 1.6                            # bx22: the child walks the last steps (Character WALK_SPEED)
ZOMBIE_FROM = (-0.4, -11.1, float(TC.F))     # bx22: the zombie stands in the black of the west aisle ...
ZOMBIE_TO = (3.25, -10.85, float(TC.F))      # ... steps out to ta_zombie_out on "zombie", then on to here (2.0
ZOMBIE_CREEP = 0.75                          #     blocks from the child) at this speed: the cut comes first


def bx23_kill(st, s, C, nar):
    """BEAT 23  "The player only needs one zombie."
    frames 1030-1089 (60 f, 2.50 s), sky under, the wall shut. Words: The 1032, player 1033, only 1040, needs 1045,
    one 1051, zombie 1056. The last word is spoken until 1064; after it 25 frames to the cut.

    STORY: Same spot. Steve with an iron sword: one swing, the last blow. The big zombie flashes red, is knocked back,
    tips over sideways and is gone in a white puff a second later. A piece of rotten flesh spins on the floor. Steve
    lowers the sword and looks down at something small at his feet, below the frame.
    Cast: Steve (the player), Zombie (adult). Effects: iron sword, single swing; the game's death: red, knock-back, tip
    over, white poof; rotten flesh as a spinning dropped item; Steve's head tilting down.

    MUST BE SEEN, ON WHICH WORD
      frame 1         Steve with the iron sword facing the zombie (arms raised), 1.4 blocks apart, already moving
      "only needs"    ONE swing (the last blow: a zombie has 20 health, an iron sword does 6; never a fight)
      "one zombie"    red, knocked back, tipping over sideways (undead.die: 25/51/72/90 degrees at 2/5/9/13.5 ticks)
      after it        the white puff (24 frames after the blow), the rotten flesh spinning on the floor, Steve lowering
                      the sword and looking DOWN at something small at his feet, below the frame (never shown)
    SHARED: places ta_kill_steve, ta_kill_zombie (the stair foot: "Same spot" as bx22). Camera: the set's b23 (24 mm
      f/2.8, the stair foot wider). Cast: C.actor("steve", "bx23"), C.actor("zombie", "bx23"),
      C.item("rotten_flesh", "bx").
    NEIGHBOURS: before, bx22_found; after, bx24_kept (inside the box).
    MEASURED (the set's still out/test/twoapples_set_b23_kill.png, 12 frames after the blow): Steve with the sword
      (x 73 / y 39); the zombie red and tipping over.
    THE STORY CHECK (plan review, am_michael frames): the blow on "needs" left 15 frames for the poof, the flesh, the
      lowered sword and the look down (done in the last 3 frames). THE TECHNICAL CHECK: the knock-back ended inside
      the aisle's south wall and the rotten flesh dropped inside it. RESTAGED IN THE STUB (the lead's fix pass): the
      zombie (a twin) steps in along the aisle to KILL_ZOMBIE, south of Steve, and turns to him (so he tips over to the
      west, along the aisle); the blow on "only" (undead.die with max_back=MAX_BACK: the room before the south wall);
      the poof 24 frames later; the flesh dropped where he fell (z F); Steve turns and looks DOWN at the stair foot,
      cheated to LOOK_OFF from the lens. b23's pause was opened to 1.15 s for this (the longest of the film: the poof,
      the look down, the music draining).
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): the blow on 1040 ("only"); the zombie's head tipping
      (y 53-61 % on 1052), the poof on 1064 (hidden from 1064: "zombie" 1056, the words end 1064); --bodies: nothing in a
      wall (the first stub's zombie was inside the south wall 1428-1464); his head box goes half under the FLOOR on
      1054-1063 while he lies on his side (the game's own death pose: the model turns 90 degrees about its feet); the
      flesh drops at (4.52, -12.07) and comes to rest at (4.52, -11.65, F) in the aisle (on the floor, not in a wall);
      Steve 139 degrees off the lens (his back, facing the zombie) to the poof, 61 on 1070, 72 from 1077 held to the
      cut (12 frames). Heroes: Steve x 72 / y 42 throughout. Not rendered after the restage: the director's first
      stills are 1052, 1066 and 1080.
    STUB NOW: as above. Heroes: Steve, the zombie.
    """
    f0, f1 = s.frame_start, s.frame_end
    cam = C.camera_spec("set:b23")
    steve = C.actor("steve", "bx23")
    z = C.actor("zombie", "bx23")
    ze = KILL_ZOMBIE
    C.put(steve, f0, "ta_kill_steve", toward=ze)
    steve.hold("iron_sword")
    steve.look_at(f0, z, ease=0)
    # the zombie (a twin: zombie_bx22 is in the shot before) is still stepping in on frame 1, along the aisle from
    # the west; at his mark he turns to Steve (north): side-on to the lens, both in profile
    zs = ZOMBIE_IN
    z.place(f0 - ZOMBIE_PRE, zs, TC.yaw_to(zs, ze))
    z.aggro(f0 - ZOMBIE_PRE, ease=0)
    there = z.walk(f0 - ZOMBIE_PRE, [zs, ze])
    z.face(there, C.P("ta_kill_steve"), ease=4)
    # THE LAST BLOW on "only": the swing, red, the knock-back (clamped to the room before the aisle's south wall:
    # unclamped it ended inside the deepslate, and the flesh with it), tipping over; the poof 24 frames later, on
    # "zombie"; the rotten flesh spinning where he fell
    blow = C.at(s, "only")
    steve.attack(blow - 1)
    poof = undead.die(z, blow, camera=s, attacker=steve, max_back=MAX_BACK)
    flesh = C.item("rotten_flesh", "bx")
    feet = z.pos_at(poof - 1)
    flesh.drop(poof, (feet.x, feet.y, float(TC.F)), rest=True)
    flesh.animate(poof, f1 + 1)
    st.use(s, flesh)
    # then he turns to what stands behind him at the stair foot and looks DOWN at it (below the frame; never
    # shown): the look cheated toward the lens (from the zombie's side his face is 116 degrees off the lens)
    low = (C.P("ug_stair_foot")[0], C.P("ug_stair_foot")[1], float(TC.F) + 0.35)
    look = C.cheat(steve, poof, low, cam["pos"], max_off=LOOK_OFF)
    steve.face(poof + 1, (look[0], look[1], steve.pos_at(poof).z), ease=12)
    steve.look_at(poof + 1, look, ease=12)
    st.use(s, steve, z)
    C.cam(s, "set:b23", focus=steve.head)
    st.hero(s, "steve", steve)
    st.hero(s, "zombie", z)
    C.lights(s, "box")


ZOMBIE_IN = (2.6, -11.5, float(TC.F))         # bx23: the zombie steps in along the aisle from here ...
KILL_ZOMBIE = (4.95, -11.55, float(TC.F))     # ... to here, south of Steve (ta_kill_steve), and turns to him: he
#                                               faces north, so he tips over to his LEFT = west, along the aisle
#                                               (from ta_kill_zombie, facing north-east, he tipped into the north wall)
ZOMBIE_PRE = 10                              # ... starting this many frames before the shot
MAX_BACK = 0.12        # bx23: the knock-back's room before the aisle's south wall (y -12; the zombie 0.3 wide)
LOOK_OFF = 72.0        # bx23: Steve's look down at the stair foot, cheated to this far from the lens


def bx24_kept(st, s, C, nar):
    """BEAT 24  "He kept the smaller one."
    frames 1090-1171 (82 f, 3.42 s), sky under, the wall shut -> open. Words: He 1092, kept 1094, the 1099, smaller
    1101, one 1109. The last word is spoken until 1115; after it 56 frames to the cut (the last 6 frames of the film
    are black: END_BLACK).

    STORY: Inside the box for the first time, seen through its see-through side wall from his own eye height: the
    camera of beat nineteen moved to the other side of the wall. A baby zombie villager, framed where the baby villager
    stood in beat two: the same big head, now green, the same brown robe, small arms out, lit only by the strip of
    torchlight from the floor-level bars. Hold a full second. The wall in front of him pulls aside and warm light falls
    across his face. He runs, and a short pan with his first step brings dad's back and book hat into frame beyond the
    doorway. Cut to black.
    Cast: Baby zombie villager (narrator), Dad (librarian, from behind). Effects: see-through box wall for the camera,
    sticky pistons opening the wall, light falling across him as it opens, baby zombie run start, short pan, cut to
    black.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "smaller"  the baby zombie villager framed EXACTLY as the child in sq02 (CAMS "box" = the mirror of
                      "lip": head x 50 / y 46, three-quarter, looking down to frame right), lit from below by the slot's
                      strip; a full second of hold (the handheld's float is the only motion)
      "one"           the wall pulls aside (C.wall_open with relight: the doorway and the box come up lit), the warm
                      light falls across his face
      after the line  his run (the first step), the short pan RIGHT (north) to dad's back and book hat beyond the
                      doorway; dad facing front (his back to us)
      the last 6 frames  black (films/twoapples.py END_BLACK: the encoder's "cut to black"); nothing important in the
                      3 frames before them
    THE WALL: THIS SHOT OPENS IT (films/twoapples.py WALL), from inside: the lever flips off screen.
    SHARED: CAMS["box"] exactly (the mirror of CAMS["lip"]: 50 mm f/2.0, 2.4 blocks, eye height; see-through
      "ug_box_side", "ug_end_wall", "ug_slot": C.cam_hold keys them); the pan with C.cam_hold (U.hold_then_move) from
      his first step. Places: ta_box_baby, ug_cell_dad. Cast: C.actor("zchild", "bx24"), C.actor("dad", "bx").
    NEIGHBOURS: before, bx23_kill; after, nothing: the end in black, the Reel loops to sq01 (Steve at the mouth).
    RISKS (story): this is the reveal. If the small green figure in the dark box does not read as the narrator, match
      sq02's framing exactly, let the opening wall light him fully, hold the full second before he moves. If the pan
      cannot show dad's back as well, drop it: the light across his face and the run are enough (beat 19 already
      showed what is on the other side of that wall).
    MEASURED (the set's stills out/test/twoapples_set_b24_box.png, _b24_box_open.png): the hold mirrors sq02 (head
      x 50 / y 46 against x 50 / y 44), lit from below by the slot strip; the open still: warm light across his face.
      THE PAN TO DAD'S BACK WAS NOT RENDERED from this camera (the set builder's open issue): look at it first.
    MEASURED BY THE LEAD (tools/twoapples_geo, out/test/twoapples_scout_*bx24_kept_*.png, tools/twoapples_palette):
      THE MIRROR HOLDS: on 1480 his eyes x 50.0 / y 46.2, head 130 px, 32 degrees off the lens; sq02's child on 110 x 49.4
      / y 44.0, 138 px, 27 degrees off (side by side: the same place in the frame, the same size, the same look down to
      frame right). THE HOLD WAS BLACK with the engine's 6 W strip (face box p95 luma 16 of 255:
      out/test/twoapples_scout_bx24_kept_1480.png): the lead set GLOWS slot_strip to 120 W and doorway_glow to 180 W
      (films/twoapples_common.py SLOT_STRIP_WATTS / DOORWAY_WATTS): the green face, red eyes and robe read in the hold
      (p95 69; out/test/twoapples_scout_s120_bx24_kept_1480.png), fully lit once the wall opens (p95 130, 1500:
      _s120_bx24_kept_1500.png); tools/twoapples_palette 1484 1500: hero 'baby' 93 / 96 % inside the safe area, no
      failure. THE PAN IS A PROBLEM: on 1511 (the sheet tile) the frame is grey mush (pan + focus rack + his run); at
      the end (1545, out/test/twoapples_scout_bx24_kept_1545_zones.png) dad's back fills the right edge (eyes x 73 /
      y 36, head top at y 10 %, into the icon column) and the baby has left the frame at the left (x -92 %): aim the pan's
      end between his last step and dad (both in the frame), or drop the pan as the story allows.
    THE STORY CHECK (plan review, MAJOR, am_michael frames): the lit green face was on screen about 5 frames (he turned
      away 64-97 degrees and ran out of the frame within 20 frames of the opening), then 1.5 s of dad alone. RESTAGED
      IN THE STUB (the lead's fix pass), decided here: the wall opens ON "one" (the lever off screen FLIP_LEAD frames
      before); his look lifts into the light (C.cheat, LIFT_OFF 45) and the LIT FACE IS HELD toward the lens; TURN_
      BEFORE_END frames before the black his head turns toward dad (TURN_OFF 70: under the 78-degree blank-box limit),
      his first steps 8 frames later at FIRST_STEPS, and a short pan RIGHT with them (PAN_TO: him in the doorway) that
      keeps him in the picture to the black. DAD IS NOT IN THE PICTURE: the story's own fallback ("If the pan cannot
      show dad's back as well, drop it: the light across his face and the run are enough; beat 19 already showed what
      is on the other side of that wall"); C.time_jump on frame 1 (the flashback's poof does not live on: the technical
      check).
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): the hold 1090-1108 (19 frames: "He kept the smaller"
      at the fast voice; was 28), his eyes x 50 / y 46, 130 px, 32 degrees off (the mirror of sq02); the wall opens on
      1109 = "one" (C.wall_log), his look lifted to 45 degrees off from about 1113, HELD to 1146 (34 frames of the lit
      face toward the lens); the turn 1147-1155 (62 degrees off on 1152), the steps from 1155 (87 off on 1158, 70 on
      1165); the baby inside the frame on every frame measured (hero x 50 / y 55 on 1100, 1120, 1150; x 62 / y 53 on
      1164); --bodies: nothing in a block. dad_bx is out of the frame throughout (eyes x 234-330 %). Not rendered after
      the restage: the director's first stills are 1100, 1120, 1150 and 1164 (the light at 120 W / 180 W as scouted).
    STUB NOW: as above. Hero: the baby zombie villager.
    """
    f0, f1 = s.frame_start, s.frame_end
    A = C.A
    C.time_jump(f0)                     # back to the present: nothing of the flashback's poof lives on
    cam = TC.CAMS["box"]
    zv = C.actor("zchild", "bx24")
    C.put(zv, f0, "ta_box_baby")
    head = TC.up(A["ug_box"], 0.6)
    zv.look_at(f0, U.cheat(C.P("box_look"), head, cam["pos"], 0.5), ease=0)       # the mirror of sq02's look
    dad = C.actor("dad", "bx")
    C.put(dad, f0, "ug_cell_dad")
    dad.look_at(f0, TC.up(A["ug_aisle_dad"], TC.LOOK_FRONT_DZ), ease=0)
    st.use(s, zv, dad)
    # the hold (a full second and more), then the wall pulls aside ON "one": the lever flips off screen 3 frames
    # before (the hidden torch's 2 ticks) and the warm light falls across his face
    r = C.wall_open(C.at(s, "one") - FLIP_LEAD, who=s.name, relight=(st, s))
    opened, open_end = (r["open"], r["open_end"]) if r else (C.at(s, "one"), C.at(s, "one") + 3)
    # his look lifts into the light, and the lit face is HELD toward the lens (the story's picture; the first
    # version turned him away 5 frames after the light came: the story check)
    door_mid = (14.55, -14.6, float(TC.F) + 0.9)
    zv.look_at(open_end + 1, C.cheat(zv, open_end + 9, door_mid, cam["pos"], max_off=LIFT_OFF), ease=8)
    turn = f1 - END_BLACK_FRAMES - TURN_BEFORE_END
    zv.look_at(turn, C.cheat(zv, turn + 8, TC.up(A["ug_cell_dad"], 1.2), cam["pos"], max_off=TURN_OFF), ease=8)
    # his first steps: out through the doorway toward dad (the game's baby speed), a short pan after him;
    # the black (END_BLACK) comes while he is still in the picture
    run = turn + 8
    there = zv.walk(run, [A["ug_box"], RUN_TO], speed=FIRST_STEPS)
    zv.look_at(there, C.cheat(zv, there + 4, TC.up(A["ug_cell_dad"], 1.2), cam["pos"], max_off=TURN_OFF), ease=4)
    C.cam_hold(s, "box", run - 1, frame_end=f1 - END_BLACK_FRAMES, focus=zv.head, target1=PAN_TO,
               pos1=cam["pos"])           # the short pan goes with his first steps and keeps him in the picture
    st.hero(s, "baby", zv)
    C.lights(s, "box", boost="dad24")
    C.glow(s, "slot_strip")
    C.glow(s, "doorway_glow", start=opened)


FLIP_LEAD = 3          # bx24: the lever (off screen) flips this many frames before "one": the wall moves on the word
LIFT_OFF = 45.0        # bx24: his look lifts toward the opening, the nose at most this far from the lens
TURN_OFF = 70.0        # bx24: his head turns toward dad (the doorway), cheated to this far from the lens (78 = the
#                        blank-box limit of The Hello)
TURN_BEFORE_END = 18   # bx24: the turn starts this many frames before the black; the run 8 frames after it
END_BLACK_FRAMES = 6   # = films/twoapples.py END_BLACK (the last 6 frames are black)
RUN_TO = (14.6, -14.85, float(TC.F))         # bx24: his first steps, into the doorway ...
FIRST_STEPS = 2.6      # ... at half the game's baby speed (5.24: the first ticks of a start are slower; at full speed
#                        he crossed the frame in 3 frames, faster than any pan)
PAN_TO = (14.6, -14.95, float(TC.F) + 0.55)   # bx24: the short pan's end: him in the doorway, not dad (see MEASURED)
