"""Two Apples, sequence SQUARE: the village square at dusk, the stair mouth by the well. Beats 1, 2, 3 and 20 (shots
sq01_base, sq02_lip, sq03_push, sq20_grow), sky "dusk". One function per shot; the contract is in
films/twoapples_common.py (tags "sq...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE (films/twoapples_set.py "THE SQUARE", engine/underground.py "mouth"): the well's stone x -3..2, y -3..2
  (a 1-high rim, a 2-high core, posts and roof), the bell on its south side, the bell lamps at (-4, -4) and (0, -4), the
  village lamp post at (7, -3). THE STAIR MOUTH: 2 wide (x 4..5), open over y -3..0 east of the well, its rim turned to
  grass (x 3..6, y -4..1), two wall torches just under the rim (group ug_mouth: the glow from below). ug_lip (4.85,
  1.42, 0) is its lip (facing south into it); ug_lip_target (5, -1.5, -1.2) the stairs below; ug_mouth_target (5, -1,
  0.2) the glowing hole; ug_push_start (5, 3.4) dad before the push; path ug_down (the square -> the stairs -> the
  aisle, with the steps' heights), ug_push (to the lip); ta_round_well / ta_round_well_on (sq20).
THE SKY: "dusk" (films/twoapples.py SKIES): the sun just under the western houses; looking west (sq01, sq20) the well
  stands against the orange-pink horizon and the indigo top with the first stars.
LIGHT: C.lights(s, "square") (the village's lamps at the look-dev dusk level, the stairwell's torches at 1; sq01 adds
  C.fill "sq_mouth_deep", a light inside the stairwell: the hole glows from frame 1); sq02
  C.lights(s, "lip") + C.glow(s, "mouth_glow") (the warm glow from below is his key); sq03 C.lights(s, "push").
TAGS: child_sq (sq02, sq03: placed on each shot's first frame, never pre-rolled), steve_sq01, steve_sq03, dad_sq
  (sq03: pre-rolled, in no shot before), kid_sq20a, kid_sq20b, grownup_sq20 (sq20: pre-rolled, in no shot before).
  A new twin: any further "sq..." tag.
SHARED: CAMS["lip"] (sq02) is the mirror of CAMS["box"] (bx24, the last shot of the film): see films/twoapples_common.py
  SHARED. Keep its lens, stop, distance, eye height and the screen direction of the look.
RE-VOICED (Dec 2: the client's narrator, am_adam x1.35; films/twoapples.py): sq01 0.73 x as long, sq02 0.74, sq03
  0.66, sq20 0.84. The frames / words line of each docstring is the new one; every frame number in a MEASURED section
  that does not say "on the new frames" is am_michael's (1568-frame film; tools/twoapples_revoice_retime prints old
  -> new). sq01 and sq03 were restaged in the re-voice (the plan review's findings; their docstrings), sq02 and sq20's
  stubs are word- or shot-relative as they were.
"""
import math

from engine import players
from engine import underground as U
from films import twoapples_common as TC


def sq01_base(st, s, C, nar):
    """BEAT 1  "In this town, the player has an underground base."
    frames 1-61 (61 f, 2.54 s), sky dusk, the wall shut. Words: In 8, this 9, town 13, the 21, player 23, has 29, an
    32, underground 34, base 44. The last word is spoken until 52; after it 9 frames to the cut.

    STORY: Dusk on the square, lamp posts lit. From a child's eye height beside the well: a two-wide stone stair cut
    into the grass, torchlight glowing up out of it. Steve crosses in profile and walks down into it without slowing
    until his head sinks below the grass. Slow push in on the glowing hole.
    Cast: Steve (the player). Effects: stair mouth cut into the grass with wall torches, torch glow and bloom from
    below, lit lamp posts, well in soft foreground.

    MUST BE SEEN, ON WHICH WORD
      frame 1         Steve already walking (the FILM'S FIRST FRAME: nothing can be pre-rolled before it; he is placed
                      a few steps north of the mouth on frame 1 and walks from there), the glowing hole, the dusk sky
      "player"        Steve in profile at the lip, in the safe area (x 8-82 %, y 14-60 %)
      "underground"   his head sinking below the grass; the camera pushing in on the glow
      "base" .. end   the empty glowing hole (nothing important in the last 3 frames)
    NO SEE-THROUGH CUTAWAY in this shot: it is the film's first (Stage.see_through loses it there).
    SHARED: none (the set's b01 position and push pos0 -> pos; the aim is the stub's own, SQ01_AIM0, then the set's
      target on the hole).
    NEIGHBOURS: none before (the film opens here); after, sq02_lip (the child alone at the same lip).
    MEASURED (engine/underground.py BEATS 1 and the set's still out/test/twoapples_set_b01_mouth.png): with the walk
      from (5, 6.5) his head is in the picture on frames 0-60 of the shot and in the safe area on 0-53; at the lip
      (frame 36) head x 67 / y 35 in profile, the well and the sunset behind; the hole with its torch at x 25 / y 63
      on that frame (in the caption band: the push-in ends on it, lower).
    MEASURED BY THE LEAD (render.py --still 0.1 = frame 3: out/test/twoapples_0.1.png; tools/twoapples_geo): on the
      film's first frames the aim is on Steve walking TOWARD the lens among the houses (frontal), the well and the
      mouth are not in the frame yet; at the lip ("player" 31) his eyes x 67 / y 40 in profile (47 degrees off the
      lens: three-quarter), the well and the sunset behind (sheet tile at 42); on frame 60 his head is at y 62-77 %
      (sinking, in the caption band). (Those are am_michael's frames: the lead's first stub.)
    THE STORY CHECK (plan review): "the first second does not show the glowing hole" (the thing that holds a cold
      scroller); the lead's decision: frame 1 shows the glowing mouth low in the frame, above the caption band, and
      Steve walks into the frame toward it. DONE IN THE STUB (re-voice, Dec 2): the aim held on SQ01_AIM0 to
      "player", then the set's push and the aim easing onto the hole (C.cam_keys: SQ01_U_PLAYER, SQ01_U_BASE); Steve
      placed so that he reaches the lip LIP_LEAD frames before "player" (from (5, 4.25), at players.WALK_SPEED).
      A 28 mm lens cannot hold the hole and his start four blocks up the path at once from this side (44 degrees
      apart): he walks INTO the frame from the right.
    MEASURED ON THE NEW FRAMES (tools/twoapples_geo, Dec 2): the hole (5, -1, 0.2) at x 23 / y 57 on frame 1 and 12,
      x 26 / y 56 on "player", x 49 / y 46 on "base", 54 / 44 at the end; Steve enters at the right edge about frame 12
      (eyes x 108 there), on "player" (23) eyes x 72 / y 30, 55 degrees off the lens (three-quarter; profile is ~65),
      83 px; on "underground" (34) eyes x 40 / y 45, his head sinking; on "base" (44) under the grass (the eyes behind
      the grass, the top of his head at the caption band); gone by 52. Still: out/test/twoapples_0.02.png (_zones).
    THE RE-VOICE CHECK (Dec 2, MAJOR): that still did NOT show a glowing hole: the well's cobblestone filled the upper
      half of the safe area, the mouth was a thin grey stair edge at y 56-62 % on the caption band's top edge, no glow
      (the stairwell's torches at the look-dev dusk level do not read from here; sq01 had no glow light). FIXED, by
      scouting (out/test/twoapples_revoice/ta3_sq01*_scout_row.png, 270x480, frame 1): (1) a torch-coloured light
      INSIDE the stairwell under the rim, SQ01_DEEP (5.5, -1.0, -0.6) at SQ01_DEEP_WATTS 600 (C.fill "sq_mouth_deep",
      this shot only): it lights the hole's far inner wall (the dirt under the grass, then stone) and the top steps
      warm, and the hole's walls keep it off the well (GLOWS "mouth_glow", sq02's light over the hole, washed the
      well's face white at 1000 W and did nothing visible at 240 W); (2) SQ01_AIM0 lowered from z 0.55 to 0.05, so the
      lit mouth sits in the middle of the safe area. A higher frame-1 camera (1.15-1.35) shows more of the steps but
      leaves the child's eye height the story asks for; it was not taken. The well still fills the frame's middle
      behind the mouth: from this side (the sunset behind it, Steve in profile at the lip on "player") the line to the
      mouth runs into the well. MEASURED (tools/twoapples_geo, Dec 2): the mouth (5, -1, 0.2) x 23 / y 49 on frame 1
      (the lit far wall x 15 / y 54), 26 / 48 on "player", 49 / 44 on "base", 55 / 43 at the end; Steve's eyes x 72 /
      y 22 on "player" (head top y 15: inside the safe area), 40 / 40 on "underground", under the grass on "base".
      THE STILL (frame 1: out/test/twoapples_revoice/ta3_final_sq01_base_1_zones.png, 540x960, 16 samples): the cut
      in the grass reads lit from inside, above the caption band: the dirt under the grass rim glowing orange (x 5-50
      / y 47-57 %) and the top stone steps lit white beside it (x 50-80 / y 46-55); the dusk sky and the lamp post
      above; the well's cobblestone still fills y 22-45 behind the mouth (not taken out: see above).
    STUB NOW: as above. Hero: Steve.
    """
    f0 = s.frame_start
    steve = C.actor("steve", "sq01")
    lip = C.paths["ug_down"][1]                     # (5, 1.0): the lip of the stair, where his head starts to sink
    # he is at the lip just before "player" (LIP_LEAD): placed that far back along his line, already walking (the
    # film's first frame)
    start = (lip[0], lip[1] + players.WALK_SPEED * (C.at(s, "player") - LIP_LEAD - f0) / TC.FPS, 0.0)
    path = [start] + list(C.paths["ug_down"][1:10])
    steve.place(f0, C.stand(start[:2]), math.pi)
    steve.walk(f0, path, speed=players.WALK_SPEED)
    st.use(s, steve)
    # THE GLOWING HOLE FROM FRAME 1 (the story check: the stub's aim rode his head among the houses and the hole came
    # into the frame only on "player"): the aim held on SQ01_AIM0 (the mouth low in the frame, the lip on the right:
    # he walks into the frame toward it and is at the lip in profile on "player"), then the set's b01 push
    # (pos0 -> pos) and the aim easing onto the hole (the set's target) as his head sinks, on it by "base".
    # A 28 mm lens cannot hold the hole and his start 4 blocks up the path at once from here (44 degrees apart).
    cam = C.camera_spec("set:b01")
    keys = [(f0, 0.0), (C.at(s, "player"), SQ01_U_PLAYER), (C.at(s, "base"), SQ01_U_BASE), (s.frame_end, 1.0)]
    C.cam_keys(s, None, keys, pos=cam["pos"], target=SQ01_AIM0, pos1=cam["pos1"], target1=cam["target1"],
               lens=cam["lens"], fstop=cam["fstop"], focus=SQ01_FOCUS, handheld=0.004)
    st.hero(s, "steve", steve)
    C.lights(s, "square")
    C.fill("sq_mouth_deep", SQ01_DEEP, SQ01_DEEP_WATTS, [s], color=U.POINT_COLOR, kind="torch")   # the hole glows


LIP_LEAD = 4           # sq01: Steve reaches the lip this many frames before "player" (in profile there on the word)
SQ01_AIM0 = (5.03, -0.09, 0.05)  # sq01: the aim to "player" (the lit mouth at x ~23 / y ~49 on frame 1, the lip at
#                                  x ~80; the re-voice check: at z 0.55 the mouth was a grey edge on the band's top)
SQ01_U_PLAYER, SQ01_U_BASE = 0.12, 0.85   # sq01: the share of the push and pan done on "player" and on "base"
SQ01_DEEP = (5.5, -1.0, -0.6)    # sq01: a torch-coloured light INSIDE the stairwell, under the rim (the re-voice check:
SQ01_DEEP_WATTS = 600.0          # no glow on frame 1); the hole's walls shield the well from it
SQ01_FOCUS = (5.0, 0.6, 0.9)     # sq01: the focus (the lip at head height: Steve there on "player", the hole soft-sharp)


def sq02_lip(st, s, C, nar):
    """BEAT 2  "My dad got taken down there."
    frames 62-101 (40 f, 1.67 s), sky dusk, the wall shut. Words: My 64, dad 67, got 72, taken 76, down 82, there
    87. The last word is spoken until 92; after it 9 frames to the cut.

    STORY: Close on the baby villager alone at the lip of the stairs, three-quarter front with his look cheated toward
    the lens, staring down. The warm glow from below is his key light. The square behind him is empty and out of
    focus. Remember this framing: the last shot of the film repeats it.
    Cast: Baby villager (narrator). Effects: torch glow from the stairwell as key light, shallow depth of field.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. end  the child's face (nose, brow, both eyes) three-quarter, looking DOWN to frame right into the
                      glow, lit warm from below; the square soft behind; something already moving on frame 1 (the
                      handheld float and his head's slow drift down)
      "down" .. "there"  his look on the stairs below (the head tipped down a little further)
    SHARED: CAMS["lip"], exactly (the mirror of CAMS["box"], bx24: 50 mm f/2.0, 2.4 blocks, eye height, head x 50 /
      y 44 %). Place: ug_lip (the child; yaw south, into the mouth). Cast: C.actor("child", "sq").
    NEIGHBOURS: before, sq01_base (Steve gone down the same hole); after, sq03_push (the event itself, side-on).
    MEASURED (the set's still out/test/twoapples_set_b02_lip.png, frame 12 of a stand-in shot): head x 50 / y 44,
      about half the frame wide; skin s 0.43, stone G/R 0.93; the face lit warm from below by MOUTH_GLOW (240 W; the
      torches alone, under the ground, gave +2 % on the face).
    STUB NOW: the set's staging: the child at ug_lip, look at U.cheat(ug_lip_target, ug_lip, lens, 0.35) on frame 1,
      then a slow drift a little further down over the shot. Hero: the child.
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.actor("child", "sq")
    C.put(kid, f0, "ug_lip")
    cam = TC.CAMS["lip"]["pos"]
    look = U.cheat(C.A["ug_lip_target"], C.A["ug_lip"], cam, 0.35)
    kid.look_at(f0, look, ease=0)
    kid.look_at(f0 + 1, (look[0], look[1] - 0.3, look[2] - 0.35), ease=max(4, f1 - f0 - 6))
    st.use(s, kid)
    C.cam(s, "lip", focus=kid.head, handheld=0.006)
    st.hero(s, "child", kid)
    C.lights(s, "lip")
    C.glow(s, "mouth_glow")


def sq03_push(st, s, C, nar):
    """BEAT 3  "The player walked into him until he was downstairs."
    frames 102-161 (60 f, 2.50 s), sky dusk, the wall shut. Words: The 104, player 105, walked 111, into 116, him
    120, until 125, he 129, was 131, downstairs 134. The last word is spoken until 149; after it 12 frames to the
    cut.

    STORY: The event itself, side-on and low. Dad, a librarian in the book hat, arms crossed, is shoved along the path
    by Steve, who just keeps walking into his back. Dad slides ahead of him in small smooth nudges, as pushed mobs do,
    reaches the stair mouth and bumps down the first step, his head turned back toward the lens the whole way. The
    baby's big head is soft in the bottom corner of the foreground, watching.
    Cast: Steve, Dad (librarian), Baby villager (narrator). Effects: smooth push slide (no walk cycle on dad), dad's
    head held turned back to the last frame.

    MUST BE SEEN, ON WHICH WORD
      frame 1         dad already sliding (the push is pre-rolled: dad and Steve are in no shot before), Steve at his
                      back, the child's head soft in the bottom right corner (watching dad)
      "walked into"   Steve's walk into dad's back (the taps of U.push: about 1.1 blocks/s in small nudges)
      "downstairs"    dad bumps down the first step (U.push's first drop: 59 frames after the push begins)
      the whole shot  dad's head turned back toward the lens (look_at held; never the back of his hat)
    SHARED: none of the camera (the set's b03: side-on and low from the east, the well behind them). Places:
      ug_push_start (dad), path ug_push + the lip, ta_push_kid (the child). Cast: C.actor("dad", "sq"),
      C.actor("steve", "sq03"), C.actor("child", "sq") (in sq02 before: placed on frame 1, never pre-rolled).
    NEIGHBOURS: before, sq02_lip; after, ev04_bed (that evening, the bedroom). Hard cuts.
    MEASURED (the set's still out/test/twoapples_set_b03_push.png, 10 frames before dad's drop): dad x 46 / y 38 (book
      hat, face to the lens), Steve x 72 / y 39 at his back, the child's head a soft brown block bottom right (x 88 /
      y 67). Palette ok.
    THE STORY / TECHNICAL CHECK (plan review, MEASURED PROBLEM of the first stub, am_michael frames): with the set's
      LOCKED b03 dad's eyes were at x 126 % and Steve's at 150 % on the first frame (both out of the picture: the
      camera sees the push path only from y 1.9 south), dad entered about 157-160, and nothing moved for 1.7 s after
      his drop. FIXED IN THE STUB (re-voice, Dec 2): the camera position stays the set's b03, but the aim RIDES THE
      PUSH (C.cam_keys): from between dad and Steve on frame 1 (PAN_LEAD) to dad's eyes just after his drop
      (PAN_END_DY / _DZ: Steve stays in), on him 4 frames after the drop, then the handheld; the push starts
      PUSH_TO_DROP frames before "downstairs". The extra 2-3 steps down (the review's suggestion) are NOT in it:
      engine.underground.push stops the player at the lip (he never follows him down) and the game's friction stops
      dad after one step; with the fast voice the hold after the drop is 23 frames (was 40), inside the 0.65 s pause
      the story asks for (the drop).
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): U.push drops dad on 134 = "downstairs" exactly
      (C.memo["sq_push"]: drops [134], about 1.16 blocks/s); dad's eyes x 43 / y 49 on frame 1 (102), 43 / 48 on
      "walked" (111), 48 / 44 on "until" (125), 40 / 51 on the drop, 38 / 52 held to the cut; Steve at his back x 63 / y
      51 on frame 1, 67-69 / 43 from the drop; dad 24-53 degrees off the lens (his head turned back to us), Steve 87-111
      (profile); the child's soft head bottom middle on frame 1 (eyes x 40 / y 78, head x 16-61 %), sliding right
      with the pan to the corner (x 92 % on 125, out of the frame's right edge from the drop). Heroes inside the safe
      area: dad x 38-43 / y 53-56, Steve x 63-69 / y 47-55. Still: out/test/twoapples_4.208.png (_zones).
    STUB NOW: as above. Heroes: dad, Steve.
    """
    f0, f1 = s.frame_start, s.frame_end
    A = C.A
    dad = C.actor("dad", "sq")
    steve = C.actor("steve", "sq03")
    kid = C.actor("child", "sq")
    drop = C.at(s, "downstairs")
    fp = drop - PUSH_TO_DROP                      # pre-rolled: dad and Steve are in no shot before
    path = list(C.paths["ug_push"]) + [(A["ug_push_start"][0], -2.0, 0.0)]
    r = U.push(steve, dad, fp, path, C.v.world)
    C.memo["sq_push"] = r
    cam = C.camera_spec("set:b03")
    dad.look_at(fp, (cam["pos"][0], cam["pos"][1] - 0.6, 1.4), ease=0)
    C.put(kid, f0, "ta_push_kid")
    kid.look_at(f0, dad, ease=0)
    st.use(s, dad, steve, kid)
    # THE PAN RIDES THE PUSH (the story check: the set's locked b03 sees the path only from y 1.9 south, so on the
    # first frame dad was at x 126 % and Steve at 150 %, and nothing moved for 1.7 s after the drop): the same
    # camera position, the aim from between them on frame 1 to dad's head just after his drop on "downstairs"
    # (C.cam_keys: at speed on frame 1, on him by the drop, then the hold with the handheld)
    d0, p0 = dad.eye_point(f0), steve.eye_point(f0)
    t0 = tuple(d0[i] + PAN_LEAD * (p0[i] - d0[i]) for i in range(3))
    landed = (r.get("drops") or [drop])[0]
    t1 = tuple(dad.eye_point(landed + 4)[i] + (0.0, PAN_END_DY, PAN_END_DZ)[i] for i in range(3))
    C.cam_keys(s, None, [(f0, 0.0), (landed + 4, 1.0), (f1, 1.0)], pos=cam["pos"], target=t0, pos1=cam["pos"],
               target1=t1, lens=cam["lens"], fstop=cam["fstop"], focus=dad.head, handheld=0.008)
    st.hero(s, "dad", dad)
    st.hero(s, "steve", steve)
    C.lights(s, "push")


PUSH_TO_DROP = 59      # sq03: U.push's first drop comes this many frames after the push begins (ug_push_start -> the
#                        lip at about 1.1 blocks/s in the game's taps): the push starts that long before "downstairs"
PAN_LEAD = 0.35        # sq03: the first frame's aim: this share of the way from dad's eyes toward Steve's
PAN_END_DY, PAN_END_DZ = 0.35, 0.1   # sq03: the pan's end: dad's eyes after the drop, this much north / up (Steve in)


def sq20_grow(st, s, C, nar):
    """BEAT 20  "Babies grow up in twenty minutes."
    frames 882-938 (57 f, 2.38 s), sky dusk, the wall shut. Words: Babies 884, grow 891, up 896, in 899, twenty 902,
    minutes 908. The last word is spoken until 914; after it 24 frames to the cut.

    STORY: The square at the same dusk. Two baby villagers chase each other round the well, staggered. The one in front
    runs behind the well as a baby and comes out the other side full size, and slows to a walk. The other keeps
    running, alone, past the glowing stair mouth.
    Cast: Second baby villager, Third baby villager, Adult villager (the one who grew up). Effects: baby swapped for an
    adult while hidden behind the well, lamp posts, stair mouth glow in the background.

    MUST BE SEEN, ON WHICH WORD
      frame 1         both children already running (pre-rolled: in no shot before), staggered 0.7 block (two runners
                      0.2 apart are one two-headed shape)
      "grow up"       the front child behind the well (hidden: U.swap_hidden picks the middle of its hidden run)
      "twenty minutes" the grown-up coming out at the well's other side, slowing to a walk; the other child running on,
                      alone, past the glowing mouth
    SHARED: none (the set's b20: from the east over the glowing mouth, 22 mm f/4). Paths: ta_round_well (the first),
      ta_round_well_on (the second, on past the mouth toward the lens). Cast: C.actor("kid", "sq20a"), ("kid",
      "sq20b"), ("grownup", "sq20").
    NEIGHBOURS: before, cu19_behind (the seam behind dad's back, under the ground); after, bx21_small (the slot, black).
      The only dusk shot between them: it must read as the square of sq01-03 at the same dusk (the same sky).
    RISKS (story): if the wipe behind the well is missed at phone size, do the swap in the open on a single frame
      with no effect, which is what the game does.
    MEASURED PROBLEM (the set's stills out/test/twoapples_set_b20_grow.png, _grow_grown.png, on a 5 s stand-in shot):
      the children are about 40 px tall; both are in the safe area together on 9 frames (1.6-2.0 s into the run), the
      swap 3.0 s in, the grown-up and the other child together on 8 frames (4.6-4.9 s in). THIS SHOT IS ABOUT 2.8 s:
      the whole circuit does not fit. The stub pre-rolls the run RUN_PRE frames so the shot opens on both children on
      the north side; the grown-up may come out only at the very end or after it. The director must restage: a
      shorter circuit (a path that goes behind the well's west side within the first second), the grown-up out by
      "minutes", and / or a longer lens that follows them (the story's picture is the swap, not the circuit).
    MEASURED BY THE LEAD ON THIS STUB (tools/twoapples_geo; out/test/twoapples_scout_sq20_grow_1222_zones.png and the
      sheet tile at 1244): the children are INVISIBLE at phone size: 16 blocks from the 22 mm lens, faces 9-11 px, at x
      80-83 % and from behind (160 degrees off) on frame 1210, then behind the well's stone from about 1230; the swap
      lands about 1245; the second child is ALSO hidden behind the well (ta_round_well_on is the same circuit) from
      1230 to past 1262; with the grown-up at the children's run (ADULT_SPEED 4.4; the set's 2.4 brought him out after
      the shot's end) he comes out at the well's south-west corner only on 1274 (x 14 %, facing the lens, 20 px), 3
      frames before the cut. THE DIRECTOR MUST RESTAGE: (1) a camera much nearer or a longer lens (40-60 mm) so the
      children are 25 px or more; (2) open on the front child a block or two before its hiding point, the swap early in
      the hidden run (undead.vanish / appear by hand instead of swap_hidden's middle), the grown-up out by "minutes"
      (1247) and slowing to a walk; (3) the second child on its OWN route that stays in the open and runs past the
      glowing mouth (not the same circuit). The story's fallback stands: the swap in the open on a single frame.
    RE-VOICED (Dec 2): every frame above is am_michael's (1210-1277). Now 882-938: "Babies" 884, "grow" 891, "up" 896,
      "minutes" 908, the words end on 914 and 24 frames follow (b20's pause opened from 0.9 to 1.1 s for this shot:
      the grown-up out and slowing to a walk, the other child running on, after the words). The stub on the new frames
      (C.memo["sq_swap"]): the front child hidden 898-937, the swap on 918, so the grown-up comes out only at the cut:
      THE RESTAGE ABOVE IS STILL THE DIRECTOR'S (the grown-up out by "minutes", 908). The music's turnaround hit lands
      on 937 (films/twoapples.py MUSIC): the cut to bx21 two frames later.
    STUB NOW: the set's staging pre-rolled. Heroes: the two children.
    """
    f0, f1 = s.frame_start, s.frame_end
    path = C.paths["ta_round_well"]
    p2 = C.paths["ta_round_well_on"]
    k1 = C.actor("kid", "sq20a")
    k2 = C.actor("kid", "sq20b")
    adult = C.actor("grownup", "sq20")
    fr = f0 - RUN_PRE
    k1.place(fr, path[0], TC.yaw_to(path[0], path[1]))
    k1.walk(fr, path, speed=4.4, run=True)
    k2.place(fr, p2[0], TC.yaw_to(p2[0], p2[1]))
    k2.walk(fr + 4, p2, speed=4.4, run=True)
    cam = C.cam(s, "set:b20", handheld=0.006)
    try:
        r = U.swap_hidden(k1, adult, cam["pos"], fr, f1, C.v.world, then=list(path[2:]), speed=ADULT_SPEED)
        C.memo["sq_swap"] = r
    except ValueError as e:                     # the well never hides him in this window: no swap (the director's)
        print("[twoapples] sq20_grow: %s" % e)
    st.use(s, k1, k2, adult)
    st.hero(s, "children", k1, k2)
    C.lights(s, "square", near="well", radius=24.0)


RUN_PRE = 36           # sq20: the children start running this many frames before the shot (in no shot before)
ADULT_SPEED = 4.4      # sq20: the grown-up comes out at the children's run (the set's TS.ADULT_SPEED 2.4 brought him out
#                        after the shot's end); "slows to a walk" is the director's (a second walk from his exit)
