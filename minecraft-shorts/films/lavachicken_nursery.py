"""Lava Chicken, sequence NURSERY: the glass-fronted slot seen from the basement ROOM, its east end: the egg thrown at
the wall and the newborn, the nursery whole, the last close-up. Beats 5b, 5c, 6, 20 (shots nu05_pop, nu05_me,
nu06_kids, nu20_tomorrow), sky "under". One function per shot; the contract is in films/lavachicken_common.py (tags
"nu...", C.actor, C.cam, C.lights, st.use / st.hero, C.slot, C.home).

STATUS: SHOT by the nursery director (Dec 3), from the lead's stubs; FIX PASS after review (Dec 3): nu06's pan now
follows the newborn's walk (west) and the walk goes by a point nearer the glass at the game's stroll (its legs show);
the hero egg's seed 9 leaves no crumb in nu05_me's frame. Each shot's docstring has its NOW and MEASURED lines; the evidence is out/test/lavachicken_nu_<shot>_<frame>.png (+ _zones; 540x960 / 16 spp), the palette check
of one frame per shot (out/test/lavachicken_pal_nu*.png) and the motion preview of the four shots
(out/test/lavachicken_nursery_motion.mp4: render.py previews 270x480 / 6 spp, every frame). Tools: my scratch probes
only (no tools/lavachicken_nursery_* file was needed: tools/lavachicken_geo / _shots / _palette did the measuring).
  nu05_pop   24 mm from the room's south-east, a slow pan left to right with the eggs: the first egg ON "throws"
             falls short on slab 4's floor, the hero egg crosses 322-326 and bursts at the wall ON "pop" with the
             newborn standing there (x 76 %, 6 % of the width); y2 turns to it
  nu05_me    50 mm through slab 4's glass: the newborn in profile on the cut, one body turn landing ON "me", eyes
             x 50 / y 45 %
  nu06_kids  22 mm from the room's east side, a slow pull back panning WEST with the newborn: it turns, walks to
             its BORDER spot among the kids by "kids" (Gary tan at x 12 %, the narrator x 72 %), and turns round
             past the lens to BORDER's yaw on "live"
  nu20       100 mm through slab 4's glass, square to the lens, a linear 0.3 push and the handheld to the black
The chicks keep BORDER["nu06_kids|sl07_ceiling"]'s spots through the whole sequence (y2 turns east to the newborn
in nu05_pop, the narrator walks to its spot in nu06), so nothing jumps between nu05_pop, nu05_me, nu06 and sl07.

THE PLACE (engine/chickenfarm.py THE MACHINE; films/lavachicken_set.py THE MACHINE): from the room (x -22..-18, y
  -23..-20, floor top F = -4) the slot is the glowing band at knee height across the north side: the dispenser's face
  at the WEST (frame-left) end (-22, -18, -4), four bottom slabs x -21..-18 (tops z -3.5: the chicks' feet), the lava's
  underside half a block over them (z -3.0: a tenth of a block over a chick's back), the glass in front (y -19, z
  -4..-3: ONE pale border per block, the seams between blocks at x -21, -20, -19), standing oak signs on the glass
  (z -3..-2) with the lava glowing between their posts, the stone cap over them. The EAST board (-18, -19, -3) reads
  "Lava / Chicken" (PLACES "sign"). The end wall (x -17) is where the eggs hit. The chest sunk in the floor under the
  east glass (-18, -20); the ladder in the room's south-east corner; one lantern (-20, -21, -2).
  From the room the dispenser and Gary are on the LEFT and the eggs fly LEFT TO RIGHT (story risk 17): keep it.
THE SKY "under": no sky light; the lava's four lights (C.slot(s): the module's, in the game's block-light colours) and
  the room's lantern (C.lights(s, "under")) are the only light.
THE SIGN: the east board is BLANK until rm16 (films/lavachicken.py SIGN_FROM, the lead's): with its words it was
  READABLE in nu05_pop's frame (out/test/lavachicken_scout_nu05_pop_326.png: 126 px wide, 0.6 blocks off the focus):
  no framing here needs to dodge it any more.
TAGS: me_nu (the narrator: the newborn of nu05_pop, then nu05_me, nu06_kids, nu20), gary_nu, y1_nu, y2_nu. A new
  twin: nu2, nu3 ...
"""
import math

from films import lavachicken_common as LC

F = LC.F


def _aim(pos, yaw_deg, z, dist=4.0):
    """A target `dist` blocks from pos along a compass yaw (degrees, 0 = north (+Y), negative = west of north)."""
    a = math.radians(yaw_deg)
    return (pos[0] + dist * math.sin(a), pos[1] + dist * math.cos(a), z)


# nu05_pop: 24 mm from the room's back wall, 0.5 west of its east wall, aimed WNW along the slot, a slow linear pan
# left-to-right with the egg's flight (16 -> 6 degrees west of north, 6 degrees a second) and a 0.4 push north: the
# dispenser's mouth at x 16 % on "throws", the hero egg at u 2.8 / 3.7 at x 32 / 52 % on 325 / 326, the newborn at x
# 77 % on "pop" and 66 % at the cut (the set's b05b, 20 mm from (-19.0, -22.8), held the whole slot all the time and
# put the newborn at 80-84 % with every chick 5 % of the width)
POP_POS0, POP_POS1 = (-17.5, -22.8, F + 0.62), (-17.3, -22.45, F + 0.62)
NU05_POP_CAM = dict(pos=POP_POS0, target=_aim(POP_POS0, -16.0, F + 0.64), pos1=POP_POS1,
                    target1=_aim(POP_POS1, -6.0, F + 0.64), lens=24.0, fstop=2.8, focus=(-18.4, -17.5, F + 0.62))
POP_FIRST = dict(spread="game", hatch=0, seed=0)    # "throws": the first egg, a game spread that falls short of the
#                                                   wall on slab 4 (tick 4: on 309; 80 % of the eggs hit the floor)
HERO_LAUNCH_BEFORE = 5      # the hero egg reaches the end wall in tick 4: its burst shows on launch + 5 (chickenfarm)
HERO_SEED = 9               # spread "hero" ignores the seed (the flight, "pop" and the hatch spot are the same for any
#                             seed): it draws the eight crumbs and the puff; 9 leaves no crumb in nu05_me's frame
Y2_LOOK_AFTER = 4           # y2 (slab 3, nearest the wall) turns its body to the newborn this many frames after "pop"

# nu05_me: the set's b05c (50 mm f/2 through slab 4's glass), aimed 0.05 higher (eyes y 40 -> 44 %), a 0.2 push
NU05_ME_CAM = dict(pos=(-17.83, -20.42, F + 0.62), target=(-17.15, -17.5, F + 0.66), lens=50.0, fstop=2.0)
ME_TURN = 10                # the newborn's body turn to the lens, landing ON "me" (LivingEntity: about 10 frames)

# nu06_kids: 22 mm from the room's east side at chick height, aimed WNW along the slot, a slow pull back with the pan
# going WEST with the newborn's walk (12.5 -> 15.5 degrees west of north, ease_out): the narrator enters at x 80 %, not
# under the Reels icons; the four chicks x 12 / 31 / 52 / 72 % on "kids"
KIDS_POS0, KIDS_POS1 = (-17.35, -21.3, F + 0.65), (-17.5, -21.9, F + 0.65)
KIDS_AIM0, KIDS_AIM1 = -12.5, -15.5   # the pan WEST with the walk (degrees west of north)
NU06_CAM = dict(pos=KIDS_POS0, target=_aim(KIDS_POS0, KIDS_AIM0, F + 0.6), pos1=KIDS_POS1,
                target1=_aim(KIDS_POS1, KIDS_AIM1, F + 0.6), lens=22.0, fstop=4.0, focus=(-18.6, -17.6, F + 0.65))
KIDS_WALK_SPEED = 2.75      # blocks / s: the game's stroll (CHICKEN_WALK 2.753): the newborn walks to its place
KIDS_VIA = (-17.32, -17.64)   # ... by way of a point nearer the glass: the walk is seen three-quarter, not edge-on
KIDS_TURN = 10              # ... and turns to BORDER's yaw (toward the end column: sl07's lens) before the cut

NU20_CAM = "set:b20"      # 100 mm f/2 through slab 4's glass at the narrator's eye height
NU20_PUSH = 0.3            # a very slow LINEAR push (blocks over the 88 frames): still creeping at the black
NU20_HANDHELD = 0.005      # the hold is never a frozen picture


def nu05_pop(st, s, C, nar):
    """BEAT 5b  "throws them at a wall, and pop."   frames 304-344 (41 f, 1.71 s), sky under. A cut in running speech:
    the last sound of "machine" (fa05_tube) shares frame 304 with "throws".
    Words: throws 304, them 311, at 314, a 315, wall 317, and 325, pop 327 (to about 333). The pause after it is 0.5
    s (the burst and the newborn settle).

    STORY (one 3.7 s shot in the story, with "That's how you get a me."; split by the lead: films/lavachicken.py THE
    EDIT): from the room through the front glass at chick height: Gary and two yellow chicks parked off the egg's
    line; the dispenser's face at frame-LEFT puffs a wisp of dark smoke, a crisp white egg crosses the slot left to
    right (drawn one tick late: on the 5 frames from launch at local u 1.2, 1.2, 1.9, 2.8, 3.7), and on launch + 5
    eight white egg crumbs burst at the east (right) wall and a yellow chick stands there ON the slab, facing back the
    way the egg came (ThrownEgg: no drop). Keep the lens more than 3.5 blocks from the mouth.

    MUST BE SEEN, ON WHICH WORD
      frame 304       something moving on the first frame: the dispenser fires ON "throws"
      "pop" 327       the HERO egg's burst at the end wall and the newborn standing there: launched on 322 (pop - 5);
                      the egg framed at u 2.8-3.7 on 325-326 and what the eye follows
      to 344          the newborn on the slab at the wall, facing back the way the egg came (west)
    SHARED: the chicks stand on BORDER["nu06_kids|sl07_ceiling"]'s spots from this shot on (all off the egg's line:
      Gary slab 1 back, y1 slab 2 back, y2 slab 3 FRONT), so nothing jumps across nu05_pop | nu05_me | nu06 | sl07;
      the narrator is fire()'s chick (hidden from this shot's start until it hatches). C.memo["nu_hatch"] = fire()'s
      result (its "feet" = where nu05_me and nu06 start the newborn).
    NEIGHBOURS: before, fa05_tube (dawn, the tube from the west); after, nu05_me (the cut-in on the newborn).
    RISKS: story 4 (most of the game's eggs hit the floor: the first egg here does; the hero egg is one that reaches
      the wall, never slowed down), 12 (a thin band: the chicks 6 % of the frame width).
    NOW (the nursery director): NU05_POP_CAM, 24 mm f/2.8 from the room's back wall 0.5 west of its east wall (-17.5,
      -22.8, F + 0.62), aimed WNW along the slot, a slow LINEAR pan left to right with the eggs (16 -> 6 degrees west
      of north, 6 degrees a second) and a 0.4 push north to (-17.3, -22.45): at speed on 304. (The set's b05b, 20 mm
      from (-19.0, -22.8), held the whole slot on every frame and put the newborn at x 80-84 %, the chicks 5 % wide.)
      304 ON "throws": the dispenser's smoke and the first egg (POP_FIRST: the game's own spread, seed 0, no chick)
      fly the slot's length and break on slab 4's floor short of the wall on 309, its crumbs on the slab through
      "at a wall". 322: the hero egg (spread 'hero', HERO_SEED 9) leaves the mouth; 325 / 326 crisp at u 2.8 / 3.7; 327
      ON "pop": its eight crumbs at the end wall and the newborn on the slab there, facing west. (The seed draws only
      the crumbs and the puff: 'hero' flies the same path whatever the seed. Seed 5 left a crumb standing by the
      newborn's feet in nu05_me that read as a white matchstick and vanished just after "me"; 9 leaves none there.) 331 (pop + 4): y2, the
      nearest kid, turns its body east to the newborn (BORDER's yaw, kept to 417). Gary leaves the frame at the left
      from about 330 as the pan follows the eggs to the wall.
    MEASURED (tools/lavachicken_geo; stills out/test/lavachicken_nu_nu05_pop_306 / _325 / _327 / _336 (+ _zones),
      540x960 / 16 spp): 304 the mouth x 16 %, Gary x 24 / y1 42 / y2 60 %; 325 the egg crisp at x 37 % between y1 and
      y2 (still), u 3.7 at x 51 % on 326; 327 the newborn x 76 % (box 73-81 %), y 49 %, 33 px = 6.1 % of the width
      (the stub 27 px, 5 %), y2 x 45, y1 27, Gary x 7.5 %; 344 the newborn x 65 %. The slot band y 46-51 %. The eight
      wall crumbs are small at this distance: "pop" reads as the chick appearing; with seed 9 one pale crumb lies at
      its feet on 327-332 (a bit of shell: it helps "pop"). palette_check nu05_pop@327 (fix pass): stone G/R 0.93,
      planks s 0.61, hero 'newborn' x 74-80 %, y 47-50 %, 100 % inside the safe area. Motion (preview
      270x480 / 6, out/test/lavachicken_nursery_motion.mp4): the first egg 304-308, the hero egg 322-326, the newborn
      from 327, y2's turn 331-341; 4.5-5.5 grey levels a frame (the pan).
    
    """
    f0 = s.frame_start
    pop = C.at(s, "pop")
    spots = LC.BORDER["nu06_kids|sl07_ceiling"]
    # the three kids already on the spots where nu06 / sl07 find them (all off the egg's line), y2 facing the room
    kids = C.home(s, "nu", who=("gary", "y1", "y2"), gary=spots["gary"], y1=spots["y1"],
                  y2=(spots["y2"][0], LC.TO_ROOM + 0.4))
    me = C.actor("me", "nu")
    st.use(s, me)
    C.slot(s)
    others = list(kids.values())
    C.ck.fire(f0, others=others, camera=s, stage=st, shot=s, **POP_FIRST)          # ON "throws": the floor egg
    r = C.ck.fire(pop - HERO_LAUNCH_BEFORE, chick=me, others=others, camera=s, stage=st, shot=s, seed=HERO_SEED)
    C.memo["nu_hatch"] = r
    kids["y2"].turn(pop + Y2_LOOK_AFTER, LC.TO_EAST)          # the nearest kid turns to the newborn (BORDER's yaw)
    C.cam(s, None, ease="linear", **NU05_POP_CAM)
    st.hero(s, "newborn", me)
    C.lights(s, "under")


def nu05_me(st, s, C, nar):
    """BEAT 5c  "That's how you get a me."   frames 345-377 (33 f, 1.38 s, ONE action: after sl14 the film's shortest),
    sky under. Words: That's 347, how 352, you 354, get 357, a 360, me 361 (to about 368; spoken at speed 0.95 with
    the stress on "me": NARRATION "say" "mee"). The pause after it is 0.49 s.

    STORY: (the end of the story's 3.7 s shot) A slow push in as the newborn, the narrator, turns its body to the
    lens on 'me': its two black eyes in the middle of the frame (y 40-50 %), the orange ceiling a finger above it.
    (The story's "other chicks soft at the left" cannot be had at 50 mm: y2, the nearest, is 25 degrees outside the
    frame's edge from any lens that sees the newborn at the end wall through slab 4's glass.)

    MUST BE SEEN, ON WHICH WORD
      frame 345       the newborn at the end wall, as nu05_pop left it (facing west), already in a slow push
      "me" 361        its body turned to the lens (a chick has no head: Animal.turn turns the body), both eyes,
                      y 40-50 %, the ceiling a finger above it
    SHARED: the hatch spot C.memo["nu_hatch"]["feet"]; the kids on BORDER's spots (out of frame). NEIGHBOURS: before,
      nu05_pop (the cut-in: the same chick, nearer, the same profile); after, nu06_kids (the nursery whole).
    NOW (the nursery director): NU05_ME_CAM = the set's b05c, 50 mm f/2 through slab 4's glass from (-17.83, -20.42,
      F + 0.62), aimed 0.06 higher than the set's (the eyes y 40 -> 45 %), pushing 0.2 along its axis (ease_out: at
      speed on 345); the focus on the newborn's eye point as it stands turned (depth of field about 0.1 block). The
      newborn placed on its hatch spot with nu05_pop's yaw (west: its profile on the cut), still until 351, then ONE
      body turn of 10 frames (ME_TURN, the game's LivingEntity rate) landing ON "me" 361, facing the lens to the cut.
      No crumb of nu05_pop's burst lands in this frame (HERO_SEED 9: with seed 5 one stood by its feet, a white
      "matchstick" that vanished just after "me").
    MEASURED (tools/lavachicken_geo; stills out/test/lavachicken_nu_nu05_me_345, _361 (+ _zones), _363, 540x960 /
      16 spp): 345 profile (78 degrees off the lens), x 45 %; 361 0 degrees off, eyes x 50 % / y 45 % (the render:
      the eye texels y 40-46 %), body 119 px (22 % of the width), the lava's underside a finger above it, the glass's
      top bar soft in the top band; 377 eyes x 50 / y 45.5 %, 122 px. Motion (preview 270x480 / 6): profile on
      345-352, the turn 352-360, square to the lens from 360 (out/test/lavachicken_nursery_motion.mp4); fix pass:
      345-377 re-rendered with seed 9, no crumb by its feet on any frame (stills _345 / _361 / _363 re-rendered).
      The periodic 2-3 grey-level jumps every 2-3 frames are the lava's own texture animation.
      palette_check nu05_me@361: stone G/R 0.96, hero 'me' x 40-60 %, y 39-51 %, 100 % inside the safe area.
    
    """
    f0 = s.frame_start
    me = C.actor("me", "nu")
    hatch = C.memo.get("nu_hatch") or {}
    feet = hatch.get("feet")
    pos = tuple(feet) if feet is not None else C.P("cooker_chick_4")
    me.place(f0, pos, me.yaw_at(f0 - 1))                     # as nu05_pop left it: facing back along the slot
    st.use(s, me)
    spots = LC.BORDER["nu06_kids|sl07_ceiling"]
    C.home(s, "nu", who=("gary", "y1", "y2"), gary=spots["gary"], y1=spots["y1"], y2=spots["y2"])   # out of frame
    spec = dict(NU05_ME_CAM, pos1=C.on_axis(NU05_ME_CAM, 0.2)["pos"])
    on_me = C.at(s, "me")
    me.turn(on_me - ME_TURN, LC.yaw_to(pos, spec["pos1"]), ease=ME_TURN)     # lands ON "me"
    C.slot(s)
    C.cam(s, None, focus=tuple(me.eye_point(on_me)), **spec)
    st.hero(s, "me", me)
    C.lights(s, "under")


def nu06_kids(st, s, C, nar):
    """BEAT 6  "Downstairs is where the kids live."   frames 378-417 (40 f, 1.67 s), sky under.
    Words: Downstairs 380, is 392, where 394, the 397, kids 398, live 404 (to about 410). The pause after it is 0.4 s.

    STORY: About 1.8 s. The nursery whole, from the room through the front glass at chick height, slightly along its
    length from the east: four chicks in the half-block gap under the orange ceiling, the narrator nearest the lens
    at the right (east) end, two more yellow chicks in the middle, Gary at the far left (west) end by the dispenser:
    the striped peach-and-brown chick. One pale glass border per block in front of them. The slot a glowing band
    across the middle of the tall frame; the frame's top under the sign boards.

    MUST BE SEEN, ON WHICH WORD
      "Downstairs" 380   the glowing band across the frame, already drifting
      "kids" 398      all four chicks readable: Gary (striped, tan) at the left, the narrator (yellow) nearest at the
                      right; at 360x640 Gary reads tan against the yellow ones (story risk 5)
    SHARED: BORDER["nu06_kids|sl07_ceiling"] (lavachicken_common): Gary, y1 and y2 stand on its spots the whole shot
      (as in nu05_pop); the narrator WALKS to its spot (-17.65, -17.55) and turns to its yaw (toward the end column:
      sl07's lens) by 414, held to 417, where sl07 finds them. NEIGHBOURS: before, nu05_me; after, sl07_ceiling
      (inside the slot from the end wall's column: the narrator right in front of that lens).
    NOW (the nursery director, fix pass): NU06_CAM, 22 mm f/4 from the room's east side at chick height (-17.35,
      -21.3, F + 0.65), a slow pull back to (-17.5, -21.9) with the aim panning WEST with the newborn's walk, 12.5 ->
      15.5 degrees west of north (KIDS_AIM0 / KIDS_AIM1, ease_out: at speed on 378). (The first version panned EAST,
      17.5 -> 15, against the walk: the narrator entered at x 90 %, under the Reels icon column, for 15 frames, and
      the move repeated nu05_pop's pan. The set's b06, 28 mm from (-18.3, -22.8), put its BORDER spot at x 105 %.
      22 mm is the longest lens that holds Gary and the narrator inside x 12-78 % from this room.) Gary enters from
      the left edge with the pan during "Downstairs". The newborn starts where nu05_me left it (at the wall, facing
      the room: x 80 % on the cut), turns 380-387 to face the walk (-50 degrees), walks 388-402 at the game's stroll
      (KIDS_WALK_SPEED 2.75) by KIDS_VIA (-17.32, -17.64), a point nearer the glass, on a rounded corner to its
      BORDER spot (the first version walked due west, edge-on to the lens, and its zero-thickness legs vanished: it
      glided); 0.008 block short on "kids" 398, still from 402; on "live" 404 it turns round the short way, its face
      passing the lens about 410, to BORDER's yaw at 414 (KIDS_TURN 10 frames); nothing moves on 415-417 but the
      camera. y2 faces east at the narrator the whole shot; Gary and y1 face the room.
    MEASURED (fix pass; tools/lavachicken_geo; stills out/test/lavachicken_nu_nu06_kids_379, _393, _398, _409 (+
      _zones), 540x960 / 16 spp): 378 the narrator's eyes x 79.8 % (head 74-86 %, 10 degrees off the lens), Gary at
      the left edge (eyes -1.7 %); the narrator's eyes at most 82.6 % (388, head to 89 %), out of the icon column
      (x 84-93 %), and under 80 % from 390; Gary 5 % on 386, 8 % on 390; 398 Gary x 12.0 % (head 8.0-16.8 %, 31 px),
      y1 31 %, y2 52 %, the narrator x 72 % (head 68-78 %, 36 px, walking away three-quarter, 108 degrees off), the
      band y 46-50 %; 410 the narrator 6 degrees off the lens, x 76 %; 417 the narrator x 77.6 % (head 71.7-82.0 %)
      on BORDER's spot and yaw (-17.65, -17.55, 67.1 degrees: probed), Gary 16 %. Mean rgb of the chick boxes on the
      540 398 still: Gary (134, 100, 61), y1 (153, 120, 44), y2 (175, 132, 33), narrator (173, 126, 26); at 360x640
      Gary reads peach-tan beside three yellow chicks. palette_check nu06_kids@398: stone G/R 0.95, planks s 0.61,
      hero 'kids' x 9-77 %, y 46-49 %, 100 % inside. Motion (preview 270x480 / 6): the turn 380-387, the walk
      388-402 with its legs showing as dark sticks, the turn round 404-414; 8.3 grey levels a frame on 379 (the
      pan at speed), median 4.5, 0.4 on 417. The cut to sl07 (its 418 / 421 at 270x480 / 6, rendered from its file
      as it stands) finds the narrator facing that lens.
    
    """
    f0 = s.frame_start
    spots = LC.BORDER["nu06_kids|sl07_ceiling"]
    me = C.actor("me", "nu")
    hatch = C.memo.get("nu_hatch") or {}
    start = tuple(hatch["feet"]) if hatch.get("feet") is not None else C.P("cooker_chick_4")
    me.place(f0, start, me.yaw_at(f0 - 1))                   # as nu05_me left it: at the wall, turned to the room
    st.use(s, me)
    kids = C.home(s, "nu", who=("gary", "y1", "y2"), gary=spots["gary"], y1=spots["y1"], y2=spots["y2"])
    dest, yaw_end = C.border_spots(s, side="last")["me"]
    via = (KIDS_VIA[0], KIDS_VIA[1], start[2])
    end = me.walk(f0 + 1, [start, via, dest], speed=KIDS_WALK_SPEED)    # turns first, then walks a rounded corner
    C.memo["nu_kids_walk"] = end
    me.turn(max(C.at(s, "live"), end), yaw_end, ease=KIDS_TURN)  # on BORDER's spot and yaw well before 417
    C.slot(s)
    C.cam(s, None, **NU06_CAM)
    st.hero(s, "kids", me, kids["gary"])
    C.lights(s, "under")


def nu20_tomorrow(st, s, C, nar):
    """BEAT 20  "Tomorrow, I get to be lava chicken."   frames 1224-1311 (88 f, 3.67 s), sky under; THE LAST SHOT.
    Words: Tomorrow 1226, I 1237, get 1240, to 1243, be 1245, lava 1248, chicken 1254 (to about 1263; the line at
    speed 0.9: the punchline); the caption "chicken" holds to about 1275; the image holds; the last 6 frames
    (1306-1311) are black (END_BLACK, the encoder's). The music has drained before this shot: it plays dry.

    STORY: About 3.6 s. Close-up from the room through the front glass, the lens at the narrator's eye level (100 mm
    f/2): its face, two black eyes, in the middle of the frame (y 40-52 %), the glass's top bar just over its head and
    the lava's glowing front face above that, the glow on its yellow top. No streak texel of the glass across its
    eyes. A very slow push in; hold 1.5 s after 'chicken', then cut to black.

    MUST BE SEEN, ON WHICH WORD
      frame 1224      the close-up, already pushing (very slowly)
      "chicken" 1254 .. 1305   its eyes in the middle (y 40-52 %), the glass bar over its head, the lava above: no
                      glass streak on its eyes, the board above the frame
    SHARED: none. (sl19_tall has the narrator on slab 3 in the end column's profile; this close-up through slab 4's
      glass is a new angle: the move from slab 3 to slab 4 is the lead's accepted cut, unseen at this scale.)
    NEIGHBOURS: before, sl19_tall (inside the slot, the gap over its back); after: black, the Reel loops to frame 1.
    NOW (the nursery director): the set's b20, 100 mm f/2 from (-17.5, -21.2, F + 0.72) through slab 4's glass at the
      narrator's eye height, a LINEAR push of 0.3 block along its axis (NU20_PUSH: at speed on 1224 and still creeping
      at the black; the stub's ease_out 0.2 all but stopped in the hold) with handheld 0.005 (NU20_HANDHELD); the focus
      on its eye point (at f/2 the depth of field is under a tenth of a block). The narrator on slab 4's front facing
      the room square to the lens (a chick's face is its body's front), nothing keyed after 1224: only the camera.
    MEASURED (tools/lavachicken_geo; stills out/test/lavachicken_nu_nu20_tomorrow_1226, _1275 (+ _zones), _1300,
      540x960 / 16 spp): eyes x 50 / y 45.5 % on 1224, 45.6 % on "chicken" 1254, 45.9 % on 1275; the body 199 px on
      1224 -> 216 px on 1305 (37 -> 40 % of the width), box y 34-57 %; the legs reach into the caption band (not
      essential). The glass's top bar a soft pale band at y 14-20 %, the lava's front above it, the lava's underside
      a band at y 22-30 % over its head; no glass streak texel on the face (the nearest streak a soft blob at the left
      edge, y 28-35 %). palette_check nu20_tomorrow@1254: stone G/R 0.96, hero 'me' x 31-69 %, y 35-56 %, 100 %
      inside the safe area. Motion (preview 270x480 / 6, 1225-1311): 0.24-0.62 grey levels a frame (median 0.38),
      never frozen. The six black frames are the encoder's: the preview frames 1306-1311 still show the image.
    
    """
    me = C.actor("me", "nu")
    C.home(s, "nu", who=("me",), me=("cooker_chick_4_front", LC.TO_ROOM))
    C.slot(s)
    spec = C.camera_spec(NU20_CAM)
    C.cam(s, None, ease="linear", focus=tuple(me.eye_point(s.frame_start)), handheld=NU20_HANDHELD,
          **dict(spec, pos1=C.on_axis(spec, NU20_PUSH)["pos"]))
    st.hero(s, "me", me)
    C.lights(s, "under")
