"""Lava Chicken, sequence NURSERY: the glass-fronted slot seen from the basement ROOM, its east end: the egg thrown at
the wall and the newborn, the nursery whole, the last close-up. Beats 5b, 5c, 6, 20 (shots nu05_pop, nu05_me,
nu06_kids, nu20_tomorrow), sky "under". One function per shot; the contract is in films/lavachicken_common.py (tags
"nu...", C.actor, C.cam, C.lights, st.use / st.hero, C.slot, C.home).

STATUS: STUBS by the lead (Dec 3). Every function builds and renders: a scouted camera (films/lavachicken_set.py
CAMERAS b05b, b05c, b06, b20 and the set builder's stills out/test/lavachicken_set_<beat>_*.png), the cast roughly in
place, the light. The docstrings carry the story's picture, the words and their frames, what must be seen on which
word, the shared things, the neighbours, the risks with their fallbacks and what was MEASURED.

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


# nu05_pop: 21 mm from the room's south-east corner (the back wall, 0.4 west of the east wall), aimed WNW along the
# slot, a slow pan left-to-right with the egg's flight (16 -> 8 degrees west of north) and a 0.4 push north: the
# dispenser's mouth at x 22 % on "throws", 12 % when the hero egg leaves it, the newborn at x 78 % on "pop" and 70 %
# at the cut (the set's b05b from (-19.0, -22.8) put it at 80-84 %)
POP_POS0, POP_POS1 = (-17.6, -22.8, F + 0.62), (-17.4, -22.45, F + 0.62)
NU05_POP_CAM = dict(pos=POP_POS0, target=_aim(POP_POS0, -16.0, F + 0.64), pos1=POP_POS1,
                    target1=_aim(POP_POS1, -8.0, F + 0.64), lens=21.0, fstop=2.8, focus=(-18.6, -17.5, F + 0.62))
POP_FIRST = dict(spread=None, hatch=0, seed=3)      # "throws": the first egg, on the floor of slab 3 (most eggs do)
HERO_LAUNCH_BEFORE = 5      # the hero egg reaches the end wall in tick 4: its burst shows on launch + 5 (chickenfarm)
Y2_LOOK_AFTER = 4           # y2 (slab 3, nearest the wall) turns its body to the newborn this many frames after "pop"

# nu05_me: the set's b05c (50 mm f/2 through slab 4's glass), aimed 0.05 higher (eyes y 40 -> 44 %), a 0.2 push
NU05_ME_CAM = dict(pos=(-17.83, -20.42, F + 0.62), target=(-17.15, -17.5, F + 0.6), lens=50.0, fstop=2.0)
ME_TURN = 10                # the newborn's body turn to the lens, landing ON "me" (LivingEntity: about 10 frames)

# nu06_kids: 22 mm from the room's east side at chick height, aimed WNW along the slot, a slow pull back with the pan
# easing toward the slot's middle: the four chicks spread x 14 / 34 / 52 / 76 % on "kids"
KIDS_POS0, KIDS_POS1 = (-17.35, -21.3, F + 0.65), (-17.5, -21.9, F + 0.65)
NU06_CAM = dict(pos=KIDS_POS0, target=_aim(KIDS_POS0, -17.5, F + 0.6), pos1=KIDS_POS1,
                target1=_aim(KIDS_POS1, -15.0, F + 0.6), lens=22.0, fstop=4.0, focus=(-18.6, -17.6, F + 0.65))
KIDS_WALK_SPEED = 2.4       # blocks / s: the newborn toddles 0.5 block west to its place among the kids
KIDS_TURN = 10              # ... and turns to BORDER's yaw (toward the end column: sl07's lens) before the cut

NU20_CAM = "set:b20"


def nu05_pop(st, s, C, nar):
    """BEAT 5b  "throws them at a wall, and pop."   frames 304-344 (41 f, 1.71 s), sky under. A cut in running speech:
    the last sound of "machine" (fa05_tube) shares frame 304 with "throws".
    Words: throws 304, them 311, at 314, a 315, wall 317, and 325, pop 327 (to about 333). The pause after it is 0.5
    s (the burst and the newborn settle).

    STORY (one 3.7 s shot in the story, with "That's how you get a me."; split by the lead: films/lavachicken.py THE
    EDIT): from the room through the front glass at chick height: Gary and two yellow chicks parked at the front or
    back of their slabs (off the egg's line: the middle of the slot is its line); the dispenser's face at frame-LEFT
    puffs a wisp of dark smoke, a crisp white egg crosses the slot left to right (the game draws a thrown egg sharp,
    one tick late: on the 5 frames from launch at local u 1.2, 1.2, 1.9, 2.8, 3.7), and on launch + 5 eight white egg
    crumbs burst at the east (right) wall and a yellow chick stands there ON the slab, facing back the way the egg
    came (ThrownEgg puts the chick's centre at the egg's point, out of the wall and above the slab: no drop).
    FRAMING: the mouth (u 1.2) and the end wall (u 5.0) are 4 blocks apart: 20-24 mm from the room's back wall. Keep
    the lens more than 3.5 blocks from the mouth (nearer, the egg is hidden for its first 2 ticks and is seen on 2
    frames only) and the frame's top under the sign boards.
    Cast: Gary (warm chick), two yellow chicks, the narrator (the newborn). Effects: the dispenser's smoke (level
    event 2000), the thrown egg (ck.fire, spread 'hero'), the egg break (8 item particles), the newborn on the slab.

    MUST BE SEEN, ON WHICH WORD
      frame 304       something moving on the first frame: the dispenser fires ON "throws" (the stub: a first egg,
                      spread None, that breaks on the floor at u 3.5 as most of the game's eggs do, hatch 0: "throws
                      them at a wall"; or the director's own choice)
      "pop" 327       the HERO egg's burst at the end wall and the newborn standing there: launched on 322 (pop - 5);
                      the egg must be framed at u 2.8-3.7 on 325-326 and be what the eye follows
      to 344          the newborn on the slab at the wall, facing back the way the egg came (west)
    SHARED: HOME (Gary at the dispenser end, the chicks off the egg's line), the narrator is fire()'s chick (hidden
      from this shot's start until it hatches). C.memo["nu_hatch"] = fire()'s result (its "feet" = where nu05_me's
      newborn stands).
    NEIGHBOURS: before, fa05_tube (dawn, the tube from the west); after, nu05_me (the cut-in on the newborn).
    RISKS: story 4 (80 % of the game's eggs hit the floor; the hero egg is one that reaches the wall; never slow it
      down), 12 (a thin band: the chicks at least 6 % of the frame width; the stub's are 5 %).
    MEASURED (the set builder: out/test/lavachicken_set_b05b_egg_egg.png, _b05b_egg_hatch.png): 20 mm f/2.8 locked
      from the room's south-west (-19.0, -22.8, F + 0.62): the whole slot, the mouth at x 7 %, Gary x 18 %, the
      newborn at x 82 % (the safe area's edge); the chicks only about 5 % of the frame width (the story asks 6 %); the
      east board's "Lava / Chicken" READABLE at the top right: since the lead's SIGN_FROM the board is blank in this
      shot. The story's 30-40 degree view from the room's east end is impossible (the end wall is flush with the
      room's east wall). The lead's stub stills out/test/lavachicken_scout_nu05_pop_326.png (the hero egg crossing at
      x 63 %, the first egg's crumbs and smoke at the mouth, the words still on the board: before SIGN_FROM),
      _330.png (+ _zones: the newborn at the wall at x 80 %, the safe area's edge; the slot a band at y 45-58 %, the
      floor fills the bottom 40 %, the lantern at the top left in the UI zone).
    NOW (stub): the set's b05b camera with a slow push of 0.25 block (life on frame 1); Gary, y1, y2 at HOME; the first
      egg on "throws" (floor, no chick), the hero egg launched on "pop" - 5 with the narrator as its chick.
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
    r = C.ck.fire(pop - HERO_LAUNCH_BEFORE, chick=me, others=others, camera=s, stage=st, shot=s, seed=5)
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
    lens on 'me': its two black eyes in the middle of the frame (y 40-50 %), the orange ceiling a finger above it, the
    other chicks soft at the left.
    Cast: the narrator (C.actor("me", "nu"): the newborn of nu05_pop, placed on its hatch spot on this shot's first
    frame), the other chicks soft. Effects: a slow push.

    MUST BE SEEN, ON WHICH WORD
      frame 345       the newborn at the end wall, as nu05_pop left it (facing west), already in a slow push
      "me" 361        its body turned to the lens (a chick has no head: Animal.turn / face turns the body), both
                      eyes, y 40-50 %, the ceiling a finger above it
    SHARED: the hatch spot C.memo["nu_hatch"]["feet"] (or C.memo["nu_hatch"]["chicks"]). NEIGHBOURS: before, nu05_pop
      (the cut-in: the same chick, nearer); after, nu06_kids (the nursery whole).
    MEASURED (the set builder: out/test/lavachicken_set_b05c_me.png): 50 mm f/2 through the middle of slab 4's glass
      from (-17.83, -20.42, F + 0.62): the newborn at the end wall, turned 25 degrees to the lens, x 50 / y 38, the
      lava's underside a finger above it, the glass's top bar soft at the top, the board out of frame.
    NOW (stub): the set's b05c camera with a slow push; the newborn on its hatch spot facing west, turning its body
      to the lens 6 frames before "me".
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

    STORY: About 1.8 s. The nursery whole, from the room through the front glass at chick height (28 mm, slightly
    along its length from the east): four chicks in the half-block gap under the orange ceiling, the narrator nearest
    the lens at the right (east) end, two more yellow chicks in the middle, Gary at the far left (west) end by the
    dispenser: the striped peach-and-brown chick, hatched from a brown egg. One pale glass border per block in front
    of them, the stone-brick back wall behind them. The slot is a glowing horizontal band across the middle of the
    tall frame (y 38-55 %): the ceiling's light above, the slabs' edge below; the frame's top under the sign boards.
    Cast: the narrator, Gary, two yellow chicks. Effects: the slabs, the lava ceiling, the glass, the four chicks.

    MUST BE SEEN, ON WHICH WORD
      "Downstairs" 380   the glowing band across the frame, already drifting
      "kids" 398      all four chicks readable: Gary (striped, tan) at the left, the narrator (yellow) nearest at the
                      right; check at 360x640 that Gary reads tan against the yellow ones (story risk 5)
    SHARED: BORDER["nu06_kids|sl07_ceiling"] (lavachicken_common): the four chicks stand on its spots at least on the
      last frame (417), where sl07 finds them (the narrator on slab 4 at (-17.65, -17.55), y1 slab 2's back, y2 slab
      3's front, Gary slab 1's back); the stub places them there for the whole shot. NEIGHBOURS: before, nu05_me;
      after, sl07_ceiling (inside the slot, the end wall's column).
    RISKS: story 5 (Gary against the narrator under the lava light), 12 (a thin band).
    MEASURED (the set builder: out/test/lavachicken_set_b06_nursery.png, _zones): 28 mm f/4 from the room's south-east
      at chick height: the whole nursery as a glowing band, Gary at the west end, the narrator at x 78 %, the lantern
      soft at the top left; the east board cut at the right edge. Stone 0.94, planks 0.60: palette ok.
    NOW (stub): the set's b06 camera with a slow drift; the four chicks on BORDER's spots.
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
    C.memo["nu_kids_walk"] = me.walk(f0 + 1, [start, dest], speed=KIDS_WALK_SPEED)   # turns first, then toddles
    me.turn(C.at(s, "live"), yaw_end, ease=KIDS_TURN)          # on BORDER's spot and yaw well before 417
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
    the lava's glowing front face above that, the glow on its yellow top. Place the lens so that no streak texel of
    the glass crosses its eyes (check on a still). A very slow push in; hold 1.5 s after 'chicken', then cut to black.
    Cast: the narrator. Effects: very slow push in, the hold, cut to black.

    MUST BE SEEN, ON WHICH WORD
      frame 1224      the close-up, already pushing (very slowly)
      "chicken" 1254 .. 1305   its eyes in the middle (y 40-52 %), the glass bar over its head, the lava above: no
                      glass streak on its eyes, the board above the frame
    SHARED: none. (The previous shot, sl19_tall, has the narrator on slab 3 in the end column's profile: this
      close-up through slab 4's glass is a new angle; if the director moves the chick to slab 3 to match, the glass
      streaks must be checked again.)
    NEIGHBOURS: before, sl19_tall (inside the slot, the gap over its back); after: black, the Reel loops to frame 1.
    MEASURED (the set builder: out/test/lavachicken_set_b20_closeup.png, _zones): 100 mm f/2 from (-17.5, -21.2,
      F + 0.72) through slab 4's glass at eye level: eyes x 50 / y 46, the glass's top bar soft above and the lava's
      front above that; no streak texel across the eyes on that still; the board above the frame. Stone 0.98: ok.
    NOW (stub): the set's b20 camera with a very slow push (0.2 block); the narrator at slab 4's front, facing the room.
    """
    me = C.actor("me", "nu")
    C.home(s, "nu", who=("me",), me=("cooker_chick_4_front", LC.TO_ROOM))
    C.slot(s)
    spec = C.camera_spec(NU20_CAM)
    C.cam(s, None, ease="linear", focus=tuple(me.eye_point(s.frame_start)), handheld=0.003,
          **dict(spec, pos1=C.on_axis(spec, 0.2)["pos"]))
    st.hero(s, "me", me)
    C.lights(s, "under")
