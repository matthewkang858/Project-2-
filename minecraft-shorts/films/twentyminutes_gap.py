"""Twenty Minutes, sequence GAP: the dirt staircase up the back of the tower and the one-block gap in the pod's back
wall: the baby climbs in, the grown narrator cannot get out, the player breaks the top step. Beats 13, 14, 15, 20, 22
(shots gp13_stairs, gp14_gap, gp15_fit, gp20_nofit, gp22_step), sky "gold". One function per shot; the contract is
in films/twentyminutes_common.py (tags "gp...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE (engine/towers.py LAYOUT): ten full dirt blocks, one up and one along, against the pillar's back (north)
  face: the bottom (-17, 23, 0) west to (-21, 23, 4), the turn (-22, 23, 5), then back east one row further out
  (-22, 24, 6) (-21, 24, 7) (-20, 24, 8) to the TOP STEP (-19, 24, 9) outside the gap (C.fm.set["stairs"][0..9]);
  stray dirt at the foot. The doorway in the back wall at (-19, 23): the gap (z 10) under the cobblestone plug (z 11).
  Anchors (C.A / C.P): stairs_foot (-15.4, 24.3) the baby at the foot, stairs_target (a point up the stairs),
  top_step (-18.5, 24.5, 10) on the top step, top_step_baby (-18.28, 24.42, 10) the baby beside the opening,
  one_down (-19.5, 24.5, 9) one step down facing east (Steve breaks the top step from there), gap_in (-18.5, 22.66)
  a baby under the plug, gap_adult (-18.5, 22.3) and gap_down (-18.5, 25.5, 10.2) the set's grown narrator at the
  plug and his look out (not used: in front of the doorway he hides it), gap_side (-19.0, 22.66) half a block west of
  the opening (the cleric in gp15, the grown narrator in gp20), gap_target the gap's middle (-18.5, 23.5, 10.5); the
  film's watch_22_out (-20.6, 20.45, 10) (the narrator in gp22).
THE TOP STEP (P_.top_step, an engine.breaking Breakable): there in gp13-gp20, broken in gp22 by
  C.fm.break_top_step(steve, f, camera=s, until=s.frame_end + 1) (the game's 17 frames by hand, ten crack stages,
  crumbs, 64 dirt particles; Steve on one_down facing it first). NEVER register it with the Stage (registered, it is
  hidden in every shot that does not use it, and the baby of gp14 floats: tools/towers_proof.py's b14 still).
  Its DROP: dirt broken by hand in survival always drops the dirt item; break_top_step(drop="auto") would make that
  item outside the Stage (seen in every later shot), so gp22 pops the twin C.item("dirt", "gp") itself (_pop_dirt:
  breaking.drop_track, the game's spawn and toss) and st.use's it.
THE SCOUTING STILLS (the set builder's, before this shoot): out/test/twentyminutes_set_b13_stairs.png, _b14_gap.png,
  _b15_fit.png, _b20_nofit.png, _b22o_step_out.png, _b22_step.png (+ _zones.png each).
THE STORY'S RISK "THE GAP" (lines 14, 15, 20): the plot hangs on the viewer seeing that the opening is ONE block high.
  Fallback: the cleric beside the gap in line 14 as well (adult, baby and opening measured in one frame); cobblestone
  against glass for contrast; daylight through the gap in every interior shot of it.
  APPLIED: cobblestone against glass in all three; daylight through the gap in gp15 and gp20 (the SAME frame, GP15:
  inside on the floor looking north, the opening in the middle with the sky through it and no glass frame in it,
  every glass block round it framed); the baby's head level with the plug's underside in gp14 and passing under it in
  gp15; the cleric (gp15) and then the grown narrator (gp20) stopped at the wall on the same spot beside the opening.
  The opening from OUTSIDE (gp14) shows the pod's far glass through it: the baby turns from the lens and looks into it
  on "one block high". From the east glass (the stub's gp20) it read as a GLASS BLOCK: the sight line through the
  hole leaves it through its west jamb's framed face (-20, 23, 10), seen face-on (review, Dec 11).
  NOT APPLIED: the cleric in gp14. From outside, the plug hides everything standing behind the doorway: the place
  beside it (gap_side) and anyone within a block west of it project into the plug's shadow from every camera that
  also shows the baby on the top step (measured with towers.frame_xy: the cleric at (-19.0, 22.06) and at
  (-20.3, 22.1) both land inside the plug from top_step_side); gp15, the next shot, measures adult, baby and opening
  in one frame instead.
GLASS (story risk): hide the pane nearest the lens on the lines to faces (C.panes / C.fm.see_through), keep glass
  behind the subjects, check each face at phone size.
LIGHT: C.lights(s, "tower").
TAGS TAKEN (twins): baby_gp (gp13, gp15), baby_gp2 (gp14: keyed from 3 frames before its cut), cleric_gp (gp15, gp22),
  librarian_gp (gp22), narrator_gp (gp20, gp22), steve_gp (gp22), mom_gp (gp14, gp22), zombie_gp (gp14); the dropped
  item dirt_gp (gp22).
THIS SEQUENCE'S CAMERAS are its own constants (GP13 .. GP22 below; no shared ones; GP20 IS GP15: the match). The top
  step is NOT yours alone (the film's order: it stands until gp22).
PREVIEWS through render.py: --samples 9 (PREVIEW_SAMPLES["gap"]).

STATUS: SHOT by the gap director (Dec 11) from the lead's stubs; FIX PASS after the independent review (Dec 11, score
  7: gp20 restaged inside (major), gp14's tail, gp13's first hop, gp22's dirt drop). Every docstring below keeps the
  story's picture, the words and their frames (the re-voiced film, 1180 frames), what must be seen on which word, the
  shared things and the neighbours, and says what the shot NOW does and what was MEASURED on the built film
  (tools/twentyminutes_probe, tools/twentyminutes_gap_probe (this sequence's own: per frame heads, feet, facing, the
  gap / plug / step in frame, a dropped item), tools/twentyminutes_geo, tools/twentyminutes_palette; stills at 540x960
  16 spp, motion at 270x480 9 spp).

THE SEQUENCE NOW
  gp13  GP13: the back of the tower on 20 mm, a linear truck west (0.6 block) aimed 0.45 lower than the set's b13; the
        baby tiny on the grass right in front of the bottom step (clear of the stray dirt, facing its first hop) tilts
        its head up the stairs from frame 1, hops straight up onto the bottom step on "his" (605-616: its feet clear of
        every block's cell below its top) and onto the second on "staircase" (617-628, turned west in the air), its
        head on the stairs above it to the cut.
  gp14  GP14: outside north-east of the top step on 24 mm, a linear push of 0.4; the baby (twin baby_gp2) hops up the
        last step from 3 frames before the cut (in the air on frame 1, above the band), lands on the step's west half
        (643) and turns to the lens by "gap" (651): beside the opening, its head level with the plug's underside, the
        opening clear to its left showing the beds; on "one" (657) it turns from us to the opening and looks in
        (657-664), then its head goes on through the glass to Mom (669-675); Mom's straw hat at the left edge, on the
        zombie.
  gp15  GP15: inside on the floor in the east column on 18 mm, a linear push of 0.2; the cleric (walking from before the
        cut, his back to us) stops against the plug on 690 ("fit" 695), half a block west of the opening, twice the
        baby's height; the baby watches him from outside through the gap (its face to us, the sky behind it), runs
        from 697, is under the plug on "do" (705) without ducking, runs past his robe toward the lens and out at the
        left by 716; the last frames: the cleric at the plug, the empty gap with daylight.
  gp20  GP20 = GP15 (the match): inside on the floor in the east column on 18 mm, the linear push of 0.2; the grown
        narrator (walking from before the cut, his back to us) stops at the wall on gap_side, where the cleric stood
        in gp15, on 924, the open gap at his knees beside him with the sky through it; on "fit" (929) he turns 30
        degrees to it and his head bows to it, a profile (926-934: the eye and the nose at the head's edge).
  gp22  GP22: outside north-east of the stairs on 35 mm, a linear push of 0.5 along the line to the narrator's eyes; Steve
        steps down off the top step (where gr21 has him: keyed from 9 frames before the cut) onto one_down on frame 1,
        turns round to the step (1016-1020), clicks on 1021: cracks 1021-1037, the step bursts ON "player" (1038), he
        walks down out of the frame's right edge (1039-1057); the narrator's face frontal behind the back glass,
        perfectly still, eyes level, the focus racked from the step to him 1030-1038; Mom on 'mom' behind the plug (a
        sliver of hat), the cleric on back_2 (his place in ce23) and the librarian on back_3, all on the zombie; the
        dirt item pops out of the broken step on "player", up toward the lens and falls out of the frame's bottom
        (1038-1053).
  OWNED AND CHANGED: no shared camera or place is redefined; every camera is this file's own constant. The film's
  place watch_22_out is used unchanged.
  Evidence (540x960, 16 spp, with _zones.png): out/test/twentyminutes_gp_gp13_stairs_588 / _607 / _612 / _622,
  gp14_gap_635 / _650 / _660 / _670 / _682, gp15_fit_683 / _695 / _705 / _718, gp20_nofit_917 / _929 / _936 / _954,
  gp22_step_1014 / _1028 / _1030 / _1036 / _1038 / _1041 / _1044 / _1048 / _1050; palette
  out/test/twentyminutes_pal_gp13_stairs_612 / gp14_gap_670 / gp15_fit_705 / gp20_nofit_940 / gp22_step_1044.png (every
  rule passes, every hero 100 % inside);
  motion out/test/twentyminutes_gap_motion.mp4 (every frame of 588-721, 917-954 and 1014-1057, 270x480 / 9 spp
  through render.py, out/preview/twentyminutes/270x480_9spp).
"""
import math

from engine import breaking
from engine import characters as ch
from engine import towers
from films import twentyminutes_common as TC

# ---- gp13: the back of the tower, a slow linear truck west (0.6 block) with the baby's way up, aimed 0.45 lower than
# the set's b13 (the baby's head off the caption band's edge); the baby at the foot, on the grass right in front of
# (north of) the bottom step, clear of the stray dirt (-16, 23) (x -16..-15: the stub's climb() walked the baby INTO
# that block, and a diagonal hop from north-east of the step cut its corner on the way up), facing its first hop
GP13 = dict(pos=(-14.2, 39.0, 3.5), target=(-17.1, 22.5, 2.55), pos1=(-14.8, 39.0, 3.4), target1=(-17.7, 22.5, 2.55),
            lens=20.0, fstop=4.0)
GP13_BABY = (-16.45, 24.55, 0.0)     # 0.55 north of the step's face: the jump's first 3 ticks (up 1.0) clear it first
GP13_CHEAT = math.radians(8.0)       # its body 8 degrees west of the hop (hop() turns only past 10): the head reaches
#                                      stairs_target inside its 70 degrees

# ---- gp14: outside north-east of the top step (towers' top_step_side, 24 mm, 0.25 higher, looking down a little: the
# gap's sill above the caption band), pushing in 0.4 along its axis (ease_out: at speed on frame 1); the baby lands on
# the WEST half of the top step: from here it stands beside the opening's west jamb, its head level with the plug's
# underside, the whole opening clear to its left (on towers' top_step_baby it stood in front of the opening)
GP14 = dict(pos=(-15.3, 26.86, 11.0), target=(-18.3, 24.25, 10.5), pos1=(-15.6, 26.6, 10.95), target1=(-18.3, 24.25, 10.5),
            lens=24.0, fstop=2.8)
GP14_BABY = (-18.72, 24.45, 10.0)
GP14_PREROLL = 3                     # the hop starts 3 frames before the cut: in the air on frame 1, above the band
GP14_CHEAT = math.radians(12.0)      # its body stops 12 degrees short of the lens, the head does the rest
GP14_IN = 7                          # on "one" it turns from the lens to the gap (body and head, 7 frames) ...
GP14_MOM = 12                        # ... and 12 frames later its head goes on past the gap to Mom (6 frames)

# ---- gp15: inside on the floor in the east column (towers' gap, 18 mm, the lens 0.17 lower at z 10.25 looking up:
# the plug's top, the cleric's head and the gap's sill all inside the safe area), pushing in 0.2 (linear) as the baby
# runs at it (pulling back instead, the cleric's head top was at y 10 % on frame 1, 1.7 from the lens)
GP15 = dict(pos=(-18.2, 20.15, 10.25), target=(-18.55, 23.0, 10.62), pos1=(-18.2, 20.35, 10.25),
            target1=(-18.55, 23.0, 10.62), lens=18.0, fstop=4.0)
GP15_CLERIC_RUN = 0.7                # he walks the last 0.7 block into the plug ...
GP15_PREROLL = 4                     # ... starting 4 frames before the cut (mid-stride on frame 1)
GP15_RUN_LEAD = 8                    # the baby starts its run 8 frames before "do": in the gap on the word
GP15_TURN_Y = 21.95                  # it runs straight in to here, then turns for Mom (bed_side), clear of his robe
GP15_WATCH = 2                       # the cleric sees the baby once it is inside, past the plug ("do" + 2), and turns
#                                      after it the game's way (_watch): to his right, the way it passes him (its
#                                      bearing from him sweeps 130 -> -22 degrees clockwise on 707-721), his face a
#                                      three-quarter to the lens by the cut: the lead's check of Dec 11 (721|722 was
#                                      his back cut to Mom's back at the same place and size)
GP15_HEAD_SPEED = math.radians(10.0) / towers.TICK   # LookControl: the head's yaw moves at most 10 degrees a tick
GP15_PITCH_SPEED = math.radians(40.0) / towers.TICK  # ... and its pitch at most 40 (Mob.getMaxHeadXRot)

# ---- gp20: gp15's frame again (GP15: inside on the floor in the east column, 18 mm, the opening in the middle of the
# frame with daylight through it, the same linear push): the grown narrator walks into the back wall where the cleric
# stopped in gp15 (gap_side, half a block west of the opening) and turns his head down to the gap he came in by. From
# the east glass (the stub's camera) the hole read as a glass block (its west jamb's framed face fills it from there),
# and from every inside camera that sees the opening open his body covers it if he stands in front of it.
GP20 = GP15                          # the match with gp15: "Grownups don't fit" -> "Now I don't fit"
GP20_WALK = 0.5                      # he walks the last half block into the wall ...
GP20_PREROLL = 1                     # ... from the frame before the cut: mid-stride on frame 1 (his head top under
#                                      the top icons: from 0.75 block it was at y 11 %), at the wall on 924
GP20_TURN = math.radians(30.0)       # at the wall his body turns 30 degrees to the opening (east) ...
GP20_LOOK = (-16.0, 22.9, 10.8)      # ... and his head bows 15 degrees, turned to the east (the opening's side, on his
#                                      right): from the lens a profile, the green eye and the nose at the head's edge
#                                      (bowed the game's full 35 degrees to the opening's floor, or 20 degrees, the
#                                      face sank behind his crossed arms from this low lens)

# ---- gp22: the set's b22o (outside north-east of the stairs, 35 mm), 0.5 higher and aimed 0.44 lower: from there the
# cracking top step's top face is above the caption band (y 47-52 % instead of the band: b22o had it at 56-75 %), the
# narrator's face high in the safe area clear of the plug's west edge, Steve's head below-right of it (the boxes
# apart); a linear push of 0.5 block along the line to the narrator's eyes (his face stays put in the frame, Steve and
# the step grow)
# (scouted with the projection: a 45 mm view from further east put the narrator's face behind the plug, and from the
# north the step and the narrator are 90 % of the frame apart)
GP22 = dict(pos=(-17.32, 28.76, 10.75), target=(-19.53, 23.93, 9.72), pos1=(-17.5, 28.3, 10.8),
            target1=(-19.71, 23.47, 9.77), lens=35.0, fstop=4.0)
GP22_BREAK = 17                      # the game's hand-breaking of dirt (14 ticks): the click 17 frames before "player"
GP22_RACK = 8                        # the focus racks from the cracking step to his face, landing on "player"
GP22_OTHERS = (("cleric", "back_2"), ("librarian", "back_3"))
GP22_DROP_AT = (-0.2, 0.2, -0.1)     # Block.popResource: the dirt item spawns in the broken cell's middle +- 0.25 ...
GP22_DROP_VEL = (0.0, 0.09, 0.2)     # ... with ItemEntity's toss (+-0.1, +-0.1, 0.2 per tick): one draw of the game's,
#                                      north, toward the lens: it pops up and falls past the stairs out of the frame's
#                                      bottom, never behind the left edge
GP22_PREROLL = 9                     # Steve steps down off the top step (where gr21 has him) from 9 frames before the
#                                      cut: landing on one_down on frame 1, turned round to the step 4 frames before
#                                      the click (towers.hop down: 3 ticks to the edge, 5 of fall)


def _pop_dirt(C, frame, until):
    """The dirt item a hand-broken dirt block drops in survival (Block.popResource; what breaking.mine(drop="auto")
    does, but that makes its own item outside the Stage, and the contract takes dropped items through C.item): the
    twin "dirt_gp" spawns ON `frame` in the top step's cell (GP22_DROP_AT off its middle, minus half the item's height)
    with the toss GP22_DROP_VEL and falls to the grass under the cell (breaking.drop_track: gravity 0.04, drag 0.98
    per tick), bobbing and spinning until `until`. Registered with the Stage by st.use (hidden in every other shot).
    Returns (item, the frame it lands)."""
    cell = C.P_.top_step.cell
    dirt = C.item("dirt", "gp")
    sp = [cell[i] + 0.5 + GP22_DROP_AT[i] for i in range(3)]
    sp[2] -= breaking.DROP_ITEM_HEIGHT / 2.0
    floor = float(C.fm.L["g"])                 # the grass under the cell: nothing stands below the top step
    track = breaking.drop_track(GP22_DROP_VEL, sp[2] - floor, start=(sp[0], sp[1]))
    dirt.drop(frame, sp, velocity=GP22_DROP_VEL)          # hidden before the break; its age, bob and spin from here
    for i in range(3):                                    # the fall replaces drop()'s toss from the ground
        vals = [(p[i] if i < 2 else p[2] + floor) for _t, p in track]
        ch._segment(dirt.root, "location", i, [(frame + t * towers.TICK, v, "LINEAR")
                                               for (t, _p), v in zip(track, vals)], "LINEAR")
    end = track[-1][1]
    dirt.rest_pos = ch._vec3((end[0], end[1], end[2] + floor))
    dirt.animate(frame, until)
    landed = next((t for t, p in track if p[2] <= 0.0), track[-1][0])
    return dirt, int(math.ceil(frame + landed * towers.TICK))


def _watch(c, f0, f1, target):
    """A standing villager's eyes follow `target` (a Character) from `f0` to `f1` the game's way: LookControl turns
    the head's yaw toward it at most GP15_HEAD_SPEED (10 degrees a tick) and its pitch at most GP15_PITCH_SPEED (40);
    BodyRotationControl drags a standing body round only once the head is more than its reach off it (the engine's
    HEAD_YAW_MAX 70; the game's 75), and nothing moves the legs (a turn on the spot is no walk). Keyed one frame at a
    time with the Character's own calls, in frame order: turn() first, so look_at() aims from the turned body.
    Returns [(frame, gaze yaw, body yaw)] in degrees."""
    reach = ch.HEAD_YAW_MAX
    body = c.yaw_at(f0)
    gaze = body + ch._val(c.head, "rotation_euler", 2, f0)
    pitch = -ch._val(c.head, "rotation_euler", 0, f0)
    rows = []
    for f in range(f0 + 1, f1 + 1):
        eye, p = c.eye_point(f), target.eye_point(f)
        h = math.hypot(p.x - eye.x, p.y - eye.y)
        want = math.atan2(p.x - eye.x, -(p.y - eye.y))
        d = ch._wrap(want - gaze)
        gaze += max(-GP15_HEAD_SPEED, min(GP15_HEAD_SPEED, d))
        wp = max(-ch.HEAD_PITCH_MAX, min(ch.HEAD_PITCH_MAX, math.atan2(p.z - eye.z, h)))
        pitch += max(-GP15_PITCH_SPEED, min(GP15_PITCH_SPEED, wp - pitch))
        off = ch._wrap(gaze - body)
        if abs(off) > reach:                                   # the body is dragged round, the head at its reach
            body = gaze - math.copysign(reach, off)
            c.turn(f - 1, body, ease=1)
        look = (eye.x + math.sin(gaze), eye.y - math.cos(gaze), eye.z + math.tan(pitch))
        c.look_at(f - 1, look, ease=1)
        rows.append((f, math.degrees(gaze), math.degrees(body)))
    return rows


def gp13_stairs(st, s, C, nar):
    """BEAT 13  "He never took down his dirt staircase."   frames 588-634 (47 f, 1.96 s), sky gold.
    Words: He 590, never 592, took 596, down 601, his 605, dirt 608, staircase 613. The voice ends on 625 (the pause
    after the line is 0.50 s).
    (RE-VOICED Dec 2: was 772-833, 62 f. Every frame below is the new film's.)
    Before: gm12_iron; after: gp14_gap.

    STORY: Locked tall frame of the back of the tower. A rough one-block-wide staircase of full dirt blocks zigzags up
    the clean stone and glass, stray dirt at its foot. The baby, tiny at the bottom, looks up it, then hops up the first
    two steps.
    Cast: baby villager (narrator). Effects: dirt block staircase, stray dirt blocks at the foot, baby hop up one block,
    twice.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the zigzag up the back, the pod on top, the baby tiny at the foot looking up it (already moving:
                        a slow drift, or its head)
      "dirt staircase"  the baby hops up the first two steps (the game's jump, 11 frames each)
    SHARED: none.
    NEIGHBOURS: before, gm12_iron (the baby among the poppies at the hopper: the same, north, side of the tower); after,
      gp14_gap (the top of the stairs: a jump in time).
    THE STUB (before): the set's b13 locked (only the handheld), the baby on stairs_foot, C.fm.climb from "took": its
      approach walk ended INSIDE the stray dirt block (-16, 23, 0) (climb's edge point (-15.55, 23.5) lies in it), a
      4-frame turn on it, the first hop 616-627 and the second 630-641, past the cut (634): one hop on "dirt
      staircase", the baby's head box y 57-60 % on frame 1 (the probe: OUT).
    REVIEW (Dec 11, minor, confirmed): from GP13_BABY (-15.55, 24.2) the diagonal first hop cut the stray block
      (-16, 23, 0)'s north-west corner: the feet 0.08 and 0.14 inside its north face, below its top, on 607-608 (gap
      probe gp13_stairs@605..611).
    NOW: GP13 (20 mm, the set's b13 aimed 0.45 lower), a LINEAR truck west of 0.6 block (the tower slides against the
      village: alive from frame 1, still the story's tall locked frame); focus on the baby. The baby on GP13_BABY
      (-16.45, 24.55), on the grass right in front of (north of) the bottom step, x -16.6..-16.3: clear of the stray
      block's x -16..-15; 0.55 from the step's face, so the jump has risen past the step's top (1.0 after 3 ticks)
      before its front edge (half-width 0.15) reaches the face; its body 8 degrees west of the hop (GP13_CHEAT: hop()
      turns only past 10; the head reaches stairs_target inside its 70 degrees); its head looks low at the stairs on
      588 and tilts up them over 589-599 ("He never took"); hop 1 straight up onto the bottom step from "his"
      (605-616), turned west in the air (611-615), hop 2 onto the second step 617-628 ("staircase"; towers.hop: the
      game's jump, no turn on the step); its head tracks stairs_target to the cut.
      C.memo["gp_stairs_hops"] = (605, 616, 617, 628). Hero: the baby.
    MEASURED (probe and gap probe on the built film; stills out/test/twentyminutes_gp_gp13_stairs_588 / _607 / _612 /
      _622 (+ _zones)): the feet on 606 / 607 / 608 / 609 at y 24.45 / 24.36 / 24.26 / 24.16, z 0.35 / 0.64 / 0.88 /
      1.06: the front edge (y - 0.15) stays north of the step's face (24) until the feet are above its top, and x never
      enters -16..-15 (no block entered, frame by frame 605-628); the baby's head box x 45-50 / y 56-59 % on 588,
      42-48 / 51-54 on 611, 47-52 / 48-51 on 634 (in the safe area all shot; 5 % wide: the story's "tiny", in focus);
      its head 75-106 degrees off the lens (looking up the stairs: a profile at this size); the camera heading -100,
      pitch -3.2 -> -2.9. The stills: the zigzag, the stray dirt and the pod with its plug at the top (the pod's roof
      reaches into the top icons, scenery only); the baby small but readable in front of the bottom step (588), rising
      in front of its face (607), over it (612) and on the second step (622). palette_check 612: every rule passes
      (stone G/R 0.94, planks s 0.50, plants 0.86), hero baby x 44-47 / y 52-54 %, 100 % inside.
    THE LAST PASS (Dec 12; the truth review's minor): at the right edge (x 92-100 / y 31-36 %, 588-634) the lava's top
      face was seen from BELOW (an orange top over a dark box) through the kill slot's open inner side; the set's
      SLOT_WALL closes it: stone there now (still out/test/twentyminutes_review_fix_gp13_stairs_600 (+ _zones); the
      preview re-rendered).
    """
    f0, f1 = s.frame_start, s.frame_end
    steps = C.fm.set["stairs"]
    up = C.A["stairs_target"]
    baby = C.actor("baby", "gp")
    C.put(baby, f0, GP13_BABY, yaw=TC.yaw_to(GP13_BABY, steps[0]) - GP13_CHEAT)    # facing its first hop
    b = baby.eye_point(f0)
    baby.look_at(f0, (up[0], up[1], b.z + 1.0), ease=0)       # looking at the stairs, low ...
    e = baby.look_at(f0 + 1, up, ease=10)                     # ... its head tilting up them from frame 1
    h1 = C.at(s, "his")                                       # the two hops on "his dirt staircase"
    e1 = towers.hop(baby, h1, steps[0])                       # up onto the bottom step (the game's jump, 11 frames)
    baby.turn(e1 - 5, TC.yaw_to(steps[0], steps[1]), ease=4)  # turning west in the air: no 4-frame turn on the step
    e2 = towers.hop(baby, e1 + 1, steps[1])                   # up onto the second step
    baby.track(e, f1 + 1, up, step=3, ease=4)                 # its head stays on the stairs above it
    C.memo["gp_stairs_hops"] = (h1, e1, e1 + 1, e2)
    st.use(s, baby)
    C.cam(s, None, focus=baby.head, ease="linear", handheld=0.004, **GP13)
    st.hero(s, "baby", baby)
    C.lights(s, "tower")


def gp14_gap(st, s, C, nar):
    """BEAT 14  "At the top there's a gap, one block high."   frames 635-682 (48 f, 2.00 s), sky gold.
    Words: At 637, the 639, top 640, there's 646, a 649, gap 650, one 657, block 662, high 668. The voice ends on
    675 (the pause after the line is 0.40 s).
    (RE-VOICED Dec 2: was 834-902, 69 f. Every frame below is the new film's.)
    Before: gp13_stairs; after: gp15_fit.

    STORY: Top of the dirt staircase at the pod's back wall. The two-block doorway is plugged with one cobblestone at
    head height, and the lower block is open. The baby hops up the last step and stands beside the opening, exactly as
    tall as it. Through the glass: beds and a straw hat.
    Cast: baby villager (narrator), Mom (farmer villager) as a shape through the glass. Effects: cobblestone plug at
    head height, one-block gap at floor level, top of the dirt staircase, baby hop up one block.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the baby on the step below (already moving: it hops up the last step early in the shot)
      "gap"             the baby beside the opening, its head just under the plug: exactly as tall as the gap
      "one block high"  the plug, the gap, the baby, in one frame; beds and the straw hat through the glass
    SHARED: none. Mom on 'mom', head on the zombie.
    NEIGHBOURS: before, gp13_stairs (the first two steps: a jump in time to the last); after, gp15_fit (inside: the baby
      seen through the gap from the floor).
    THE STUB (before): the set's b14 locked; the baby on the step below until 637 with its head box x 71-92 / y 59-70 %
      on 635 (in the caption band and the icon column), landing on top_step_baby (in front of the opening) on "gap".
    REVIEW (Dec 11, minor, confirmed): from outside the opening, outlined by its jambs' glass frames, looked almost
      like the glass block beside it, and from 651 to the cut the baby faced the lens and did not visibly move
      (idle(seed 14) over 26 frames keyed no glance; the ease_out push settled): "one block high" played over a frozen
      tableau, and the baby ended facing the lens although gp15 opens with it facing into the pod.
    NOW: GP14 (towers' top_step_side, 24 mm, 0.25 higher and looking down a little: the gap's sill above the caption
      band), a LINEAR push of 0.4 along its axis (moving from frame 1 to the cut), focus on the baby (f/2.8: Mom soft
      behind the glass). The baby is the twin baby_gp2 (baby_gp is in gp13): placed on stairs[8] on 632 and hopping from there
      (GP14_PREROLL 3: in the air on frame 1, its head above the band) onto the WEST half of the top step (GP14_BABY
      (-18.72, 24.45, 10)), landing on 643 ("top" .. "there's"); from here it stands beside the opening's west jamb,
      its head level with the plug's underside and the whole opening clear to its left (on top_step_baby it covered
      the opening); it turns to the lens 645-651 (body 12 degrees short of it, the head on the lens: "gap" 650); on
      "one" (657) it turns from us to the opening (body and head on gap_target, GP14_IN 7 frames: 657-664, "block"
      662), leading the eye into the hole and facing into the pod as gp15 opens; on 669 its head goes on past the hole,
      through the glass, to Mom (6 frames, 33 degrees: 669-675) and holds to the cut under the linear push. Mom on
      'mom', C.on_zombie f0 -> f1; the zombie in its cell (off the frame's left); the pane on the line to Mom hidden.
      C.memo["gp_gap_hop"] = (632, 643, 651, 657, 675). Hero: the baby.
    MEASURED (probe and gap probe; stills out/test/twentyminutes_gp_gp14_gap_635 / _650 / _660 / _670 / _682
      (+ _zones)): the baby's head box x 62-80 / y 43-51 % on 635 (mid-hop), 55-71 / 41-50 on 657 (5 degrees off the
      lens), 48-71 / 40-52 on 664 (113 degrees off: looking into the hole), 52-76 / 40-51 on 676-682 (141 degrees off:
      on Mom); the camera's heading -139.0, its push linear to the cut. The stills: the cobblestone plug big at the
      upper left, the opening under it showing the pod's floor and the beds (no pane frame in it, glass frames all
      round), the baby on the dirt step at its west side, its head top on the plug's bottom edge, facing us (650),
      turning (660), its head bowed into the hole (670), then turned on to Mom (682); the gap's sill at y 55-59 %, just
      above the caption band; Mom's straw hat a shape at the left edge (x 14-17 %; her head is behind the plug's east
      face, the probe's "missing": 'mom' x 20 / y 36 cobblestone). Mom's look: 0.0 degrees off the zombie all shot
      (probe "looks"). palette_check 670: every rule passes (stone G/R 0.95, robe hue 14, skin s 0.44), hero baby
      x 51-72 / y 40-50 %, 100 % inside.
    """
    f0, f1 = s.frame_start, s.frame_end
    st8 = C.fm.set["stairs"][8]
    baby = C.actor("baby", "gp2")              # a twin: its hop starts before the cut (baby_gp is in gp13)
    f_hop = f0 - GP14_PREROLL
    baby.place(f_hop, st8, TC.yaw_to(st8, GP14_BABY))
    e = towers.hop(baby, f_hop, GP14_BABY)     # the last step: in the air on frame 1, on the top step by "the top"
    lens_yaw = TC.yaw_to(GP14_BABY, GP14["pos1"])
    t = baby.turn(e + 2, lens_yaw - GP14_CHEAT, ease=6)   # turns to the lens (a little short of it) beside the opening
    ey = baby.eye_point(t)
    baby.look_at(t, (GP14["pos1"][0], GP14["pos1"][1], ey.z + 0.1), ease=4)
    mom = C.actor("mom", "gp")
    C.put(mom, f0, "mom")
    gt = C.A["gap_target"]
    one = C.at(s, "one")                       # "one block high": it turns from us to the gap and looks in ...
    baby.turn(one, TC.yaw_to(GP14_BABY, gt), ease=GP14_IN)
    baby.look_at(one, (gt[0], gt[1], gt[2] - 0.2), ease=GP14_IN)
    m = baby.look_at(one + GP14_MOM, mom, ease=6)            # ... then past it, through the glass, to Mom
    C.memo["gp_gap_hop"] = (f_hop, e, t, one, m)
    C.on_zombie(mom, f0, until=f1)
    C.zombie(s, "gp", look=mom)
    st.use(s, baby, mom)
    c = C.cam(s, None, focus=baby.head, ease="linear", handheld=0.005, **GP14)
    C.fm.see_through(st, s, c, points=[mom])
    st.hero(s, "baby", baby)
    C.lights(s, "tower")


def gp15_fit(st, s, C, nar):
    """BEAT 15  "Grownups don't fit, but I do."   frames 683-721 (39 f, 1.62 s), sky gold.
    Words: Grownups 685, don't 691, fit 695, but 700, I 702, do 705. The voice ends on 711 (the pause after the line
    is 0.55 s).
    (RE-VOICED Dec 2: was 903-954, 52 f. Every frame below is the new film's.)
    Before: gp14_gap; after: gr16_mom.

    STORY: Inside at floor level, the opening in the middle of the frame with daylight through it. The cleric walks into
    the cobblestone plug and stops, half a block to the side of the opening, twice its height. The baby runs in
    underneath, past his robe, without ducking.
    Cast: baby villager (narrator), cleric villager. Effects: one-block gap seen from inside, daylight through it,
    cobblestone plug.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the cleric already walking at the plug (from inside), the gap with daylight
      "fit"             the cleric stopped against the plug, half a block west of the opening, twice the baby's height
      "do"              the baby running in under the plug, past his robe, without ducking
    SHARED: none.
    NEIGHBOURS: before, gp14_gap (outside); after, gr16_mom (the baby at Mom's side).
    THE STUB (before): the set's b15 locked; the cleric placed FACING THE LENS and spun round by his walk (yaw 0 ->
      180 in the first frames), his head box x -10..34 / y -5..29 % on frame 1 (cut by the top-left corner); the baby
      outside facing away from the pod (its back through the gap).
    NOW: GP15 (towers' gap, 18 mm, the lens 0.17 lower at z 10.25 looking up 7.5 degrees: the plug's top, the cleric's
      head and the gap's sill all inside the safe area), a linear push of 0.2 (pulling back instead put the cleric's
      head top at y 10 % on frame 1); focus on the gap. The cleric (not in gp14: keyed from 4 frames before the cut)
      facing north into the plug (his back to us) walks the last 0.7 block from 679 and stops on gap_side on 690
      (C.memo["gp_fit_cleric"]): half a block west of the opening, his head level with the plug. The baby (baby_gp,
      not in gp14) on the top step 0.4 north of top_step, facing into the pod: its face to the lens through the gap,
      the sky behind it, its head on the cleric as he walks in (C.track to 693); it runs from "do" - 8 (697)
      straight in under the plug (in the gap 703-707: "do" 705), past his robe (0.05 clear of it), to GP15_TURN_Y and
      on toward bed_side (Mom), past the lens at the left (C.memo["gp_fit_run"] = (697, 727)). Hero: the baby.
    THE LEAD'S CHECK (Dec 11; the independent check of the lead's final pass, minor, confirmed on the previews 714 /
      717 / 721 | 722 / 723 / 726): the cleric's back stood at x 15-45 % to the cut, and gr16 opens on Mom's back in
      the same box under the same glass roof, the cell's cobblestone at her upper right as the plug was at his: at phone
      speed a jump cut, or the cleric turning into Mom. NOW he watches the baby go (a villager looks at a villager
      near it: the villager brain's look-target task), _watch from "do" + GP15_WATCH (707, the baby inside past the
      plug) to the cut: the game's LookControl (yaw 10 degrees a tick, pitch 40, the engine's limits 70 / 35) and
      BodyRotationControl (a standing body dragged round only once the head is at its reach; the legs still). The
      baby passes him on his RIGHT (its bearing from him sweeps 130 -> -22 degrees clockwise on 707-721: the checker's
      "toward its exit at the left" would have turned him the long way, his head whipping across his back), so he
      turns to his right, head bowed to it (it runs at his feet), the body following from 716 (180 -> 133 degrees by
      721): a back to 707, a bowed profile on 716, his eye and nose to the lens on 721, still turning through the cut
      (C.memo["gp_fit_watch"]: [(frame, gaze, body)]). gr16 then opens on Mom's upright back with the straw hat.
    MEASURED (probe and gap probe; stills out/test/twentyminutes_gp_gp15_fit_683 / _695 / _705 / _718 (+ _zones)): the
      cleric's head box x 13-41 / y 15-37 % on 683 (mid-stride), x 21-45 / y 21-38 from 692 (stopped), 146-150 degrees
      off the lens (his back); the baby's head box x 49-61 / y 48-55 % on 683 (outside, 26 degrees off the lens: its
      face), 47-60 / 46-54 on 702, 42-60 / 42-53 on 707 (under the plug, its head top at the plug's underside), out
      of the frame's left edge by 719 (721: x -172..-39: the probe's OUT on the last frame is that exit). The stills:
      the plug in the middle with the sky through the gap under it, the cleric at its left twice the baby's height
      (695), the baby under the plug without ducking (705), the cleric alone at the plug and the empty gap with the
      sky (718). palette_check 705: every rule passes (stone G/R 0.96, robe hue 17, skin s 0.46), hero baby x 45-59 /
      y 44-53 %, 100 % inside.
      AFTER THE LEAD'S CHECK (gap probe, the evaluated head; stills out/test/twentyminutes_lead2_gp15_fit_712 / _717 /
      _719 / _721 (+ _zones) at 540x960 / 16; previews 707-721 re-rendered at 9 spp; the cut sheet
      out/test/twentyminutes_lead2_cut721.png): the cleric's head off3 150 on 707 (his back), 97 on 712, 73 on 716, 60
      on 718, 39 on 721; its box x 19-56 / y 19-41 % (inside the safe area, above the band); the baby's numbers
      unchanged. palette_check 716: every rule passes (stone G/R 0.94, robe hue 13, skin s 0.44), hero baby x 1-31 / y
      26-50 %, 70 % inside (running out at the left); 719 has the baby out of the frame (its designed exit).
    """
    f0, f1 = s.frame_start, s.frame_end
    gs = C.A["gap_side"]
    cl = C.actor("cleric", "gp")               # not in gp14: walking before the cut, in mid-stride on frame 1
    start = (gs[0], gs[1] - GP15_CLERIC_RUN, gs[2])
    cl.place(f0 - GP15_PREROLL, start, math.pi)      # facing north, into the plug (his back to the lens)
    arrive = cl.walk(f0 - GP15_PREROLL, [start, gs])
    C.memo["gp_fit_cleric"] = arrive
    baby = C.actor("baby", "gp")               # not in gp14 (baby_gp2 is): outside on the top step, facing in
    ts = C.A["top_step"]
    here = (ts[0], ts[1] + 0.4, ts[2])
    baby.place(f0, here, 0.0)
    baby.look_at(f0, cl, ease=0)
    ga = C.A["gap_in"]
    run = C.at(s, "do") - GP15_RUN_LEAD
    baby.track(f0 + 1, run - 4, cl, step=3)                  # it watches him walk into the plug ...
    baby.look_at(run - 3, None, ease=3)                       # ... and looks ahead to run (keys in frame order)
    e = baby.walk(run, [here, ga, (ga[0], GP15_TURN_Y, ga[2]), C.A["bed_side"]], run=True)
    C.memo["gp_fit_run"] = (run, e)
    # the cleric sees it once it is inside and turns after it to his right, the game's head speed, the body dragged
    # round at the head's reach: his face a three-quarter to the lens by the cut, not a back like Mom's in gr16
    C.memo["gp_fit_watch"] = _watch(cl, C.at(s, "do") + GP15_WATCH, f1 + 1, baby)
    st.use(s, cl, baby)
    C.cam(s, None, focus=C.A["gap_target"], ease="linear", handheld=0.004, **GP15)
    st.hero(s, "baby", baby)
    C.lights(s, "tower")


def gp20_nofit(st, s, C, nar):
    """BEAT 20  "Now I don't fit."   frames 917-954 (38 f, 1.58 s), sky gold.
    Words: Now 919, I 924, don't 926, fit 929. The voice ends on 936 (the pause after the line is 0.85 s).
    (RE-VOICED Dec 2: was 1210-1255, 46 f. Every frame below is the new film's.)
    Before: gr19_ended; after: gr21_count.

    STORY: Inside, low side view at the back wall, from far enough back that the opening sits in the middle of the
    frame and his head stays under the top icons. The grown narrator walks into the cobblestone plug and stops.
    Daylight comes through the opening at his knees. His head tilts down to it, nose in profile.
    Cast: grown narrator (unemployed adult villager). Effects: one-block gap at knee height, cobblestone plug, daylight
    through the gap onto the floor.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the narrator already walking at the plug
      "fit"             he has stopped against the plug, the gap at his knees with daylight through it; his head tilts
                        down to it, nose in profile (gap_down)
    SHARED: none.
    NEIGHBOURS: before, gr19_ended (he has just grown up beside Mom); after, gr21_count (Steve counts them).
    THE STUB (before): the set's b20 locked; the narrator from 0.7 south walking from f0 + 1: his head box x -15..15 % on
      frame 1 (entering at the left edge).
    THE FIRST SHOOT (Dec 11): GP20 outside the east glass on 28 mm, a truck north with him, the narrator walking 0.9 to
      gap_adult, his head down to gap_down, nose in profile (101-110 degrees off the lens).
    REVIEW (Dec 11, MAJOR, confirmed on the stills 917 / 929 / 940 and the review's zoom): from the east the one-block
      gap read as a GLASS BLOCK under the plug. The doorway opens north and the lens saw it edge-on: the sight line
      through the hole's middle reaches x -19 at y 23.9, before it can leave through the open north face, so the gap's
      west jamb (-20, 23, 10) fills it with its framed face (frame and streaks), seen face-on. No east camera cures it
      (the review's two). An inside camera behind his left shoulder (the review's) shows it open only beside his body
      (the rest leaves through the east jamb's face, hidden by him) and turns his head to a three-quarter back; from
      straight behind him, standing in front of the doorway, his body covers it.
    NOW: GP20 = GP15, the match with gp15 ("Grownups don't fit" -> "Now I don't fit"): inside on the floor in the east
      column, 18 mm, the lens at z 10.25 looking up 7.5 degrees, the linear push of 0.2; seen from there the sight
      lines through the opening leave it by its open north face: the sky in it and no glass frame, every glass block
      round it framed. Focus on his head; no pane to hide (an inside lens, nothing between). The narrator
      (narrator_gp, not in gr19: keyed from the frame before the cut) walks the last half block north to gap_side,
      the cleric's spot in gp15 (half a block west of the opening, his east half against the plug), in mid-stride on
      frame 1, at the wall on 924 (C.memo["gp_nofit_at"]), his back to us; the opening beside him at his knees. From
      926 he turns 30 degrees to the opening (GP20_TURN, 926-934, "fit" 929) and his head bows 15 degrees to the east
      (GP20_LOOK): a profile, the green eye and the nose at the head's edge. Held to the cut under the push.
      Hero: the narrator. (gap_adult / gap_down are no longer used: in front of the doorway he hides it.)
    MEASURED (probe, gap probe and geo; stills out/test/twentyminutes_gp_gp20_nofit_917 / _929 / _936 / _954
      (+ _zones)): his head box x 15-41 / y 15-36 % on 917 (mid-stride, its top under the icons), 23-44 / 21-38 on 924
      (stopped), 22-48 / 21-40 on 929, 25-56 / 21-41 from 934 to the cut; his head 146-150 degrees off the lens to 926
      (his back), 81 on 934, 80 on 954 (geo 954: 88.9, a profile, clear); the opening x 44-67 / y 44-60 % (its sill
      above the caption band), the gap marker 53 / 53 all shot. The stills: him walking in large at the left (917),
      stopped at the wall with the plug over the opening beside him (929), turned to it with his head bowed, eye and
      nose at its edge (936, 954); the opening under the cobblestone the only unframed square in the glass wall, the
      sky through it at his knees. palette_check 940: every rule passes (stone G/R 0.96, robe hue 14, skin s 0.45),
      hero narrator x 24-47 / y 21-33 %, 100 % inside.
    """
    f0, f1 = s.frame_start, s.frame_end
    him = C.actor("narrator", "gp")           # not in gr19: in mid-stride on frame 1
    gs = C.A["gap_side"]
    start = (gs[0], gs[1] - GP20_WALK, gs[2])
    him.place(f0 - GP20_PREROLL, start, math.pi)           # facing north, the wall (his back to the lens)
    e = him.walk(f0 - GP20_PREROLL, [start, gs])
    C.memo["gp_nofit_at"] = e
    him.turn(e + 2, math.pi - GP20_TURN, ease=8)           # he turns to the opening ...
    him.look_at(e + 2, GP20_LOOK, ease=8)                  # ... and his head bows down to it, nose in profile
    st.use(s, him)
    C.cam(s, None, focus=him.head, ease="linear", handheld=0.004, **GP20)
    st.hero(s, "narrator", him)
    C.lights(s, "tower")


def gp22_step(st, s, C, nar):
    """BEAT 22  "I'm still not afraid of the player."   frames 1014-1057 (44 f, 1.83 s), sky gold.
    Words: I'm 1016, still 1019, not 1025, afraid 1028, of 1035, the 1037, player 1038. The voice ends on 1046 (the
    pause after the line is 0.60 s).
    (RE-VOICED Dec 2: was 1338-1399, 62 f. Every frame below is the new film's. The break by hand is the game's 17
    frames: from "still" (1019) to "afraid" (1028) is only 9 now, so the cracks climb through "afraid" and the step
    bursts on "player".)
    Before: gr21_count; after: ce23_afraid.

    STORY: Past the narrator's three-quarter face, through the back glass. Steve stands one step down the dirt
    staircase, head and shoulders above the floor line. He swings at the top dirt step until it cracks and bursts into
    crumbs, then walks down out of sight. The narrator watches, perfectly still, eyes level.
    Cast: grown narrator, Steve (the player). Effects: dirt block breaking with crack stages and crumbs, at its real
    length by hand; top of the dirt staircase seen through glass; mining arm swings.

    MUST BE SEEN, ON WHICH WORD
      frame 1           Steve on one_down already swinging (the click on f0 or a few frames in)
      "afraid"          the cracks climbing the top step (17 frames by hand, ten stages)
      "player"          the step bursts into crumbs (64 particles; until= the next shot), Steve walks down out of sight;
                        the narrator's face behind the back glass, perfectly still, eyes level
    SHARED: the top step (P_.top_step: standing until this shot breaks it; never registered with the Stage).
    FALLBACK APPLIED (the set builder): from inside, a three-quarter face and Steve through the back glass cannot share
      a frame; the reverse from OUTSIDE: Steve big breaking the step in the foreground, the narrator's face FRONTAL
      behind the back glass (every pane in front of his face hidden).
    NEIGHBOURS: before, gr21_count (Steve on the top step, sneaking, the second bed); after, ce23_afraid (the window
      camera: his head snaps to the zombie).
    THE STUB (before): the set's b22o (35 mm) locked; the top step at y 56-75 %: its cracks IN the caption band on
      "afraid"; Steve's head box overlapping the narrator's chin (x 38-73 / y 32-49 vs 34-46 / 27-36); Steve standing on
      one_down from frame 1 although gr21 left him on the top step; the click on f0 + 6 (the step gone on 1037).
    NOW: GP22 (b22o 0.5 higher, aimed 0.44 lower, 35 mm f/4), a linear push of 0.5 along the line to the narrator's eyes
      (his face stays put, Steve and the step grow); the focus on the top step, racked to the narrator's head over
      1030-1038 (GP22_RACK: sharp on "player"); every pane in front of his face hidden from both ends of the push.
      (Scouted with the projection: from further east on 45 mm the plug hides his face; from the north the step and
      he are 90 % of the frame apart.) Steve (steve_gp, not in gr21: keyed from 9 frames before the cut) on the top
      step facing down the stairs steps off it (towers.hop down: 3 ticks to the edge, 5 of fall) and lands on one_down
      on 1015 (in the air on frame 1: the continuity from gr21), turns round to the step 1016-1020 (his face passing
      the lens), eyes down on it, and clicks on "player" - 17 = 1021: C.fm.break_top_step (the game's 14 ticks: ten
      crack stages 1021-1037, the arm swinging), the step gone ON "player" (1038, checked in the code: "!!!" if not),
      64 dirt particles until the cut; he turns and walks down stairs[7], [6], [5] from 1039 (towers.walk_down), out
      of the frame's right edge by the cut. The narrator on watch_22_out facing one_down, his eyes level on one_down's
      eye height (Steve standing on the top step's level), still. Mom on 'mom' on the zombie (behind the plug from
      here: a sliver of her hat at his left); the cleric on back_2 (his place in ce23, the next shot: from this lens it
      is in the frame, x 74 / y 25 %) and the librarian on back_3 (behind the narrator's head), C.pod: on the zombie.
      THE DROP (review Dec 11, minor, confirmed: dirt mined by hand in survival always drops its item, and
      break_top_step was called without drop): _pop_dirt pops the twin C.item("dirt", "gp") out of the broken cell ON
      "player" (Block.popResource: the cell's middle + GP22_DROP_AT, minus half the item's height; ItemEntity's toss
      GP22_DROP_VEL, north toward the lens) and lets it fall to the grass under the cell (breaking.drop_track: down
      on 1072) with the game's bob and spin; st.use'd here, so hidden in every other shot
      (break_top_step(drop="auto") would make it outside the Stage, lying under the stairs for the rest of the film).
      Steve never gets near it (it leaves the frame long before the 10-tick pickup delay could matter).
      C.memo["gp_step_drop"] = (1038, 1072).
      C.memo["gp_step"] = (1015, 1021, 1038, 1077). Heroes: the narrator, Steve.
    MEASURED (probe and gap probe; stills out/test/twentyminutes_gp_gp22_step_1014 / _1028 / _1030 / _1036 / _1038 /
      _1050 (+ _zones)): the narrator's head box x 35-46 / y 16-25 % all shot, 7.7 degrees off the lens (frontal),
      clear (geo); Steve's head box x 45-74 / y 25-38 % on 1014, 39-70 / 28-43 on 1035 (apart from the narrator's),
      x 92-121 / y 48-62 on 1057 (walking out at the right edge: the probe's OUT on the last frame is that exit); Mom,
      the cleric and the librarian 0.0 degrees off the zombie (probe "looks"). The stills: Steve landing on one_down
      (1014), the cracks over the step's face with the arm swinging (1028, 1030, 1036), the burst of dirt where the
      step was (1038), Steve walking down out of the right side with the narrator still and level behind the glass
      (1050); the step's top face and the upper half of its cracked face above the caption band (y 47-62 %), its lower
      half in it. The probe's "missing": back_1 (x 65 / y 23) and row_2 (x 57 / y 22) clear: places nobody uses after
      gr21's count (in ce23 the four stand on back_2, librarian_23, mom_23, narrator_23). palette_check 1030: every
      rule passes (stone G/R 0.95, robe hue 17, skin s 0.43, shirt hue 177, pants min 53), heroes narrator x 35-45 /
      y 17-24 % and Steve x 40-69 / y 28-42 %, 100 % inside. THE DROP (gap probe; stills _1038 / _1041 / _1044 /
      _1048 (+ _zones)): dirt_gp hidden to 1037; shown from 1038 at x 27-38 / y 57-65 % in the burst, rising to
      y 49-58 on 1044 (toward the lens, in front of Steve's legs), falling through y 68-79 on 1050, out of the frame's
      bottom by 1054 (nothing of it in the last 3 frames); hidden in ce23 (1058, 1080) and gm24 (1115, 1150, 1180).
      palette_check 1044: every rule passes (stone G/R 0.94, robe hue 16, skin s 0.42, shirt hue 177, pants min 70),
      heroes narrator x 35-45 / y 17-24 % and Steve x 53-83 / y 29-39 %, 100 % inside.
    """
    f0, f1 = s.frame_start, s.frame_end
    him = C.actor("narrator", "gp")
    C.put(him, f0, "watch_22_out", toward="one_down")
    od = C.A["one_down"]
    top = C.P_.top_step.center
    steve = C.actor("steve", "gp")             # not in gr21 (steve_gr is): keyed from before the cut
    f_pre = f0 - GP22_PREROLL
    steve.place(f_pre, C.A["top_step"], -math.pi / 2)                  # where gr21 left him, facing down the stairs
    steve.look_at(f_pre, (od[0] - 2.0, od[1], od[2] + 1.0), ease=0)
    land = towers.hop(steve, f_pre, od)          # steps off it onto the next step down: landing on frame 1 ...
    steve.turn(land + 1, math.pi / 2, ease=4)    # ... turns round to the step he stood on ...
    steve.look_at(land + 1, top, ease=4)         # ... eyes down on it
    him.look_at(f0, (od[0], od[1], TC.F + 1.62), ease=0)                # eyes level, on him, perfectly still
    m = C.fm.break_top_step(steve, C.at(s, "player") - GP22_BREAK, camera=s, until=f1 + 1)
    if m["frame"] != C.at(s, "player"):
        print("[twentyminutes] !!! gp22_step: the top step breaks on %d, not on \"player\" (%d)"
              % (m["frame"], C.at(s, "player")))
    dirt, landed = _pop_dirt(C, m["frame"], f1 + 1)         # the dirt item pops out and falls off the stairs
    stairs = C.fm.set["stairs"]
    d = towers.walk_down(steve, m["frame"] + 1, [stairs[7], stairs[6], stairs[5]])
    C.memo["gp_step"] = (land, m["start"], m["frame"], d)
    C.memo["gp_step_drop"] = (m["frame"], landed)
    mom = C.actor("mom", "gp")                 # Mom is always at the zombie: on 'mom' behind him, head on it
    C.put(mom, f0, "mom")
    C.on_zombie(mom, f0, until=f1)
    # the other two of the four: the cleric on back_2 (his place in ce23, the next shot; from this lens it is in the
    # frame at x 74 / y 25, clear: an empty pod there would lose him for a shot), the librarian on back_3 (behind
    # the narrator's head from here), both on the zombie
    C.pod(s, "gp", GP22_OTHERS)
    st.use(s, him, steve, mom, dirt)
    c = C.cam(s, None, focus=top, ease="linear", handheld=0.004, **GP22)    # the cracks sharp ...
    C.rack(s, him, C.at(s, "player") - GP22_RACK, frames=GP22_RACK)          # ... then his still face
    e = him.eye_point(f0)
    face = [(e[0] + dx, e[1], e[2] + dz) for dx in (-0.3, 0.0, 0.3) for dz in (-0.45, -0.2, 0.0, 0.25)]
    for p in (c["pos"], c["pos1"]):                       # every pane in front of his face, from both ends of the push
        C.panes(s, p, face, n=2)
    st.hero(s, "narrator", him)
    st.hero(s, "steve", steve)
    C.lights(s, "tower")
