"""Leg Day, sequence SQUARE: the village square in golden light. Beats 1, 2+3 (one take), 7, 8, 9, 10 (shots sq01_squats,
sq02_reps, sq07_bench, sq08_arms, sq09_lifts, sq10_cheating), sky "gold". One function per shot; the contract is in
films/legday_common.py (tags "sq...", C.actor / C.narrator, C.cam, C.lights, st.use / st.hero).

STATUS: SHOT by the square director (from the lead's stubs), then RE-TIMED for the re-voiced film (Dec 2: the
client's narrator, am_adam x1.35; 1170 frames, was 1572; every cut moved, the square's shots 0.65-0.83 of their old
length). Each shot's docstring keeps the beat, its words, what must be seen on which word, the neighbours and the
risks, and ends its NOW (what the shot does) with a MEASURED line (tools.legday_square_probe / legday_geo numbers,
pixels on the stills, tools.legday_palette). ALL FRAME NUMBERS BELOW ARE THE RE-VOICED FILM'S (the old ones:
`$BPY -m tools.legday_revoice --map F` gives the same moment now).
RE-VOICE (what the new timing broke and what was changed): the camera keys of sq02 / sq08 / sq09 were the old film's
absolute frames (sq08 and sq09 dead still on the new frames, sq02 never pulled back): they now hang on the words
(_key_frames: (word, offset, fraction)); sq08's pre-roll 21 -> 24 frames (its own assert: square before "arms");
sq07's plant on "redstoner" - 4 (the repeater's 2.4 frames put the lamp ON "redstoner"; "a" - 2 lit it a frame late)
and its look to the lens done 9 frames before the cut; sq02's step on "and" - 2 and the pickaxe broadside on "one
rep"; sq01's push shortened to its old speed and Kai's lap pre-rolled 11 frames (out at the left by the cut); sq08's
push ends 0.9 block in (both faces inside the safe area now); sq09's tilt after the flip, by "blocks".
FIX PASS (Dec 2, after the square review: 7.5, one major, two minors): sq02 HOLDS the empty spot through "nothing"
(SQ02_KEYS: 9 % on "drops", 17 % on "nothing" + 4, the pull-back after it; the re-time had started the pull on the
burst) and its start aim is 0.35 lower (the bare grass at y 60 % on "nothing", above the caption band; was 65 %);
sq08, sq09 and sq10 call idle() (the game's idle arm bob and a weight shift: no statue arms; sq08's last 11 frames
were a frozen picture) with the heads keyed over it (a look_at segment drops the idle's head glances); sq01's
narrator stays at x 89 % (the review's minor, the lead's call: legday_geo finds every spot behind the trio blocked
by Steve's anvil arm or Ari: (1.8, 3.7) (2.6, 4.4) (-2.9, 4.4) (3.3, 3.2) (-3.6, 3.6); sq07 introduces him).

THE SEQUENCE NOW (stills out/test/legday_sqrv_<shot>_<frame>[_zones].png, 540x960, 16 samples, and the fix pass's
legday_sqfx_* (sq02 75 / 93 / 101 / 127, sq08 323 / 362, sq09 402, sq10 465); motion
out/test/legday_square_fix_motion.mp4 (was legday_square_revoice_motion.mp4); the old film's: legday_sq_* /
legday_square_motion.mp4):
  sq01  a wedge at the foot of the well, 18 mm at chest height from the south: Steve big in front with his anvil,
        Zuri and Ari squatting behind him on either side, all three in unison (crouch every 12 frames), faces to the
        lens; the two bell lanterns stand clear beside their heads (the fixed line the crouch drops against); Kai
        sprint-jumps a lap round the well behind them (right of Ari on frame 1, out at the left by the cut 49); the
        narrator stands still at the square's east edge beyond the well (x 89 %), his torch glowing; a slow push in
  sq02  ONE take: close from the south-east on Steve's lit three-quarter face and fist and the cracked stone; the
        burst on "drops" 93 (crumbs, nothing dropped), the bare grass held through "nothing" (the camera still to
        104), Steve looks down at it; on "and he counts" one block north, square to stone 2 and punching it from
        "one" 127; the camera pulls back to the south (104-131): Steve at the row, the iron pickaxe turning on the
        path three blocks behind his back on "one rep"
  sq07  from the north-east, down onto the bench: the narrator (face 3/4, lit) looks up the dust to the torch spot,
        his swing on "I'm" 282 goes off the frame's right edge (the spot is beyond it); the red line lights from
        there on 283, the repeater and the lamp beside him on "redstoner" 286; his head turns to the lamp, then to us
  sq08  frontal two-shot, a push in timed on the words: both faces on the cut (Steve squares up by 310, pre-rolled),
        then the two near arms side by side over the lamp's glow from "arms" 314, three texels against four, each
        more than an eighth of the frame, both faces inside the safe area; Steve's head tilts to the thin arm on
        "three" 321, the narrator's turns to the wide one on "four" 353; both idle (arm bob, weight shift) to the cut
  sq09  from the east-south-east, low: Steve at the column's south-west foot looking at the piston (a glance at
        the narrator on "asked"), the column, the pier with the lever beside it, the narrator behind the lever
        facing us; on "said" 414 he flips it, the column rises one block, Steve's head tips back and the camera tilts
        up (415-435) to the top against the sky on "blocks" 424; both idle (arm bob, weight shift)
  sq10  low beside the well: Steve walks at the lens, the column up against the sky behind him, the narrator small
        at the lever following him with his head; on "cheating" 452 Steve turns his head 60 degrees away, nose up,
        held to the end 473; both idle (the arm bob and hip shift go on after Steve stops)
NEW PLACES (this file's constants; the set's anchors are unchanged): SQUATS (the wedge), NARRATOR_FAR (4.6, 2.6),
  BENCH_NARRATOR (-7.25, 6.25), COLUMN_STEVE (-5.0, 8.6), LEVER_NARRATOR (-3.5, 11.6), KAI_LAP; each says why.
IDLE (fix pass): sq08 / sq09 / sq10 call c.idle(f0, f1 + 1, seed) after look_at(f0, ..., ease=0) (the contract's
  order) and key the heads over it: a look_at segment drops the rest of the idle's head segment (engine.characters
  _begin), so a head that must hold gets a look_at at the start of the hold (efe on the lens from 310 in sq08, on
  Steve from 370 in sq09, Steve's head from 440 in sq10); a walk drops the idle's body roll and arm swing keys
  (sq10: the arms' sideways bob and the hips' shift stay).
CAMERA TIMING: _ease(s, C, KEYS) registers a monotone curve through (frame, fraction of the move) in
  engine.shots.EASES at run time under "legday_<shot>" and C.cam bakes the move with it (Film.finalize re-bakes every
  camera, so keys edited after C.cam would be lost). KEYS are (word, offset, fraction) ("start" / "end" = the shot's
  first frame / one past its last), resolved by _key_frames on the shot's own words: a re-voice moves them with the
  words. Used by sq02, sq08, sq09.
TOOL: $BPY -m tools.legday_square_probe SHOT:F ... [--sweep SHOT:A-B:STEP] [--obs NAME] [--pts=...]: heads, bodies,
  objects and points in the frame without rendering; for sq08 the arms gate (each arm's projected width).

THE PLACE (films/legday_set.py, its docstring "THE SQUARE"; anchors C.A[...], facings C.Y[...]):
  squats      the plaza south of the well (the well x -3..2, y -3..2; the bell on its south side; the two bell lamps
              at (-4, -4) and (0, -4) behind the squatters): squat_steve (-0.55,-5.55), squat_zuri (-1.75,-6.45),
              squat_ari (0.75,-6.35), all facing SOUTH (the lens); narrator_far (-6.0, 3.2) by his bench. Kai's lap: a
              ring round the well (the set builder's (1.3,-5.3)->(2.9,-3.0)->(3.6,0.4)->(2.4,3.6); the village's
              square_loop is wider).
  stone row   C.stones: eight engine.breaking Breakables (5, -16..-9, 0) on bare grass; [0] = the south one, mined
              first; mine_1 (4.22,-15.5) / mine_2 (4.22,-14.5) facing EAST (Steve west of the row); pickaxe_target
              (1.25,-14.5): 3 blocks behind his back, out of pick-up reach. The oak and the lamp post that stood in
              front of the row are gone. The stones are NOT registered with the Stage: they are part of the set in
              every shot, and stone 1 stays gone after sq02 (do not st.use them; their break keys persist).
  bench       C.bench (engine.redstone parts): torch spot (-6, 8, 0), dust (-6, 7..6, 0), repeater (-6, 5, 0) toward
              south, the lamp (-6, 4, 1) on a stone block, the piston (-5, 4, 0) facing east. bench_narrator
              (-7.3, 6.6) facing east. The honest circuit: t = C.bench["torch"].plant(f, player=efe);
              redstone.signal(t, C.bench["wire"], C.bench["repeater"], (C.bench["lamp"], C.bench["piston"])). From then
              on the lamp is lit (sq08 stands in front of it): key it ONCE, in sq07.
  arms        arms_narrator (-5.98, 3.15) / arms_steve (-5.02, 3.15) facing SOUTH, the lamp's centre (x -5.5) between
              their near arms
  column      C.column: piston up (-4, 9, 0), twelve iron blocks (-4, 9, 1..12) (kit movables), the floor lever on
              its pier (-4, 10, 1) facing north; t = redstone.flip_by(efe, C.column["lever"], f); C.column["piston"]
              .power(t) lifts the twelve one block in 2 ticks (key it ONCE, in sq09; it stays up after).
              column_steve (-5.25, 9.45) facing east, column_narrator (-2.95, 11.25), column_walk_end (-2.8, 5.4).
              redstone's Lever.stand() puts a body INTO the pier for this lever (the set builder's bug report): use
              column_narrator, checked clear.
THE SKY: "gold" (films/legday.py SKIES): the sun due EAST at 27 degrees: faces turned east or south are lit; a
  camera looking north or south has it 90 degrees off its axis. The anvil wall's south end is a grey slab beyond the
  houses in every northward view from the square (b02, b10): it is the set, keep it soft.
TAGS (twins): steve_sq (sq01, with the anvil), steve_sq2 (sq02: pre-rolled, mining from frame -87),
  steve_sq3 (sq08 pre-rolled 24 frames (285), sq09, sq10: empty-handed; a held item stays on its instance),
  zuri_sq, ari_sq, kai_sq (sq01; Kai pre-rolled 11 frames), efe_sq (the narrator with his torch: sq01, sq07, sq08,
  sq09, sq10), pickaxe
  iron_pickaxe_sq. A new twin: sq3, sq4 ...
LIGHT: C.lights(s, "gold", near=<point>, radius=10..14) (daylight; the bench lamp is a kit light, untouched by it).
PREVIEW samples for render.py previews: 5 (legday_common.PREVIEW_SAMPLES).
"""
import math

from engine import breaking, fx, redstone
from films import legday_common as LC

# ---------------------------------------------------------------------------------------------------------------
# this sequence's own cameras (C.cam(s, None, **CAM)); a move's timing per shot: _ease (KEYS)
# ---------------------------------------------------------------------------------------------------------------
SQ01_CAM = dict(pos=(-0.43, -10.3, 1.645), target=(-0.55, -6.6, 0.17), pos1=(-0.47, -9.85, 1.63),
                target1=(-0.55, -6.6, 0.17), lens=18.0, fstop=2.8)    # re-voiced: the push starts 0.15 nearer (0.45
#                               block over 49 frames: the old 0.6-over-72 speed on frame 1, the same end). FINAL QC:
#                               0.7 higher (was z 0.945 / 0.93), aimed 0.25 lower (was z 0.42): from chest height the
#                               well roof's underside sat on Steve's standing head (4-9 % of the frame deep); from here
#                               it clears it by 7.5-8 %, and the lower aim keeps the crouched anvils above the band
SQUATS = {"steve": (-0.55, -7.5), "zuri": (-1.72, -5.85), "ari": (0.6, -5.8)}   # a wedge: Steve forward
NARRATOR_FAR = (4.6, 2.6)     # sq01: at the square's east edge beyond the well: the one spot of the far square the
#                               trio does not cover from SQ01_CAM (narrator_far (-6.0, 3.2) is behind Zuri's anvil)
SQ02_CAM = dict(pos=(6.45, -19.0, 1.25), target=(4.85, -15.45, 0.5), pos1=(3.45, -20.5, 1.8),
                target1=(3.1, -14.2, 0.7), lens=22.0, fstop=2.8)    # fix pass: the start aim 0.35 lower (was z
#                               0.85): stone 1's bare grass at y 60 % on "nothing", above the caption band (was 65 %)
SQ02_KEYS = [("start", 0, 0.0), ("fists", 5, 0.05), ("drops", 0, 0.09), ("nothing", 4, 0.17), ("rep", 2, 0.90),
             ("end", 0, 1.0)]       # fix pass (the review): HOLD the empty spot through "nothing", then pull back
BENCH_NARRATOR = (-7.25, 6.25)  # sq07: bench_narrator (-7.3, 6.6) 0.35 south: nearer the lamp (2.5 blocks), so lamp
#                                 and face share the frame from the north-east; the torch spot is 2.9 away (in reach)
SQ07_CAM = dict(pos=(-3.12, 8.29, 1.68), target=(-6.4, 5.6, 0.45), pos1=(-3.35, 8.1, 1.62),
                target1=(-6.4, 5.6, 0.45), lens=18.0, fstop=2.4)
SQ08_APART = 0.06      # THE LEAD'S FINAL PASS (the square reviewer's last minor): the narrator 0.06 west of
#                        arms_narrator (Steve stays on arms_steve: moving him 0.03 east put his eyes at x 81.5 %). At
#                        rest the slim arm's outer edge and Steve's inner edge were 0.02 block apart and the idle arm
#                        bob (+-0.037 at the hand) swung them into each other on "and theirs are four" (342-363):
#                        0.08 apart now, more than the two bobs together
SQ08_CAM = dict(pos=(-5.5, -1.66, 1.12), target=(-5.5, 3.15, 1.12), pos1=(-5.485, -0.76, 0.955),
                target1=(-5.485, 3.15, 0.955), lens=50.0, fstop=2.8)   # re-voiced: the push ends 0.9 block in (was
#                               1.35): the slim arm still over the eighth, both faces inside the safe area; 0.015 east
#                               and 0.03 lower than the old line (the faces off the icon column, the hands above 62 %)
SQ08_KEYS = [("start", 0, 0.08), ("arms", 1, 0.45), ("three", 1, 0.85), ("pixels", 5, 0.97), ("end", 0, 1.0)]
SQ09_CAM = dict(pos=(0.6, 7.2, 0.5), target=(-3.6, 9.7, 1.1), pos1=(0.45, 7.05, 0.45),
                target1=(-3.55, 9.6, 11.5), lens=18.0, fstop=4.0)
COLUMN_STEVE = (-5.0, 8.6)    # sq09: at the column's SOUTH-WEST foot (column_steve (-5.25, 9.45) is behind the column
#                               from any camera that sees the lever beside it), facing the piston
LEVER_NARRATOR = (-3.5, 11.6)  # sq09 / sq10: on the north side of the lever's pier, facing south onto the handle (1.1
#                               in front of him: the plain swing meets a floor lever on a pier), his face to SQ09_CAM
SQ09_KEYS = [("start", 0, 0.0), ("twelve", 0, 0.06), ("twelve", 3, 0.14), ("blocks", 1, 0.30), ("blocks", 4, 0.52),
             ("blocks", 8, 0.78), ("blocks", 11, 0.95), ("end", 0, 1.0)]
#   THE PREVIEW REVIEW (Dec 3, minor): the tilt started on "said" + 1 = 415, the frame the piston began its 2-tick
#   push (415-417), so the one block it lifts was only seen through the tilt's motion blur. Now the low frame holds
#   (the drift only) through the push and the tilt leaves on "twelve" 418, 3 frames later, reaching the same top by
#   the same frame ("blocks" + 11 = 435, 95 %) in 17 frames instead of 20 (the old keys' fractions on the old
#   frames, scaled 17/20 from 418: 421 0.14, 425 0.30, 428 0.52, 432 0.78). Was: [("start", 0, 0.0), ("said", 1,
#   0.06), ("said", 5, 0.14), ("twelve", 5, 0.30), ("blocks", 3, 0.52), ("blocks", 7, 0.78), ("blocks", 11, 0.95),
#   ("end", 0, 1.0)]
SQ10_CAM = dict(pos=(-0.8, 3.4, 0.6), target=(-3.7, 7.8, 2.3), pos1=(-0.98, 3.68, 0.6),
                target1=(-3.75, 7.85, 2.3), lens=16.0, fstop=4.0)
KAI_LAP = [(3.38, -1.3), (3.45, 0.6), (3.25, 2.95), (1.4, 3.95), (-2.6, 3.95), (-4.5, 1.6), (-4.55, -3.0),
           (-4.5, -6.0)]              # sq01: Kai's sprint-jump lap round the well, clear of its corners (legday_state)
KAI_PRE = 11                  # sq01: Kai's lap starts this many frames before frame 1 (he is in no shot before: a
#                               pre-roll is allowed), so that he is out at the left before the 49-frame shot ends
MINE_BREAK = "drops"          # the first stone bursts on this word (sq02): "It DROPS nothing"
MINE_FRAMES = breaking.break_frames("stone")   # click -> break of stone by hand: THE GAME'S 180 frames (7.5 s; the
#                               review: the first stub compressed it to 114, and punching stone being slow is the joke
#                               of the beat). The click is on frame "drops" - 180 = -87 (a pre-roll before the film:
#                               the stone row is in no earlier frame); on frame 50 the cracks are at stage 7 of 10


def _curve(keys):
    """A monotone cubic through keys [(frame, value), ...] (Fritsch-Carlson: no overshoot), held outside them:
    returns e(frame)."""
    xs = [float(k[0]) for k in keys]
    ys = [float(k[1]) for k in keys]
    n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [d[0]] + [0.0 if d[i - 1] * d[i] <= 0 else (d[i - 1] + d[i]) / 2.0 for i in range(1, n - 1)] + [d[-1]]
    for i in range(n - 1):
        if d[i] == 0.0:
            m[i] = m[i + 1] = 0.0
            continue
        a, b = m[i] / d[i], m[i + 1] / d[i]
        h = a * a + b * b
        if h > 9.0:
            t = 3.0 / math.sqrt(h)
            m[i], m[i + 1] = t * a * d[i], t * b * d[i]

    def e(f):
        if f <= xs[0]:
            return ys[0]
        if f >= xs[-1]:
            return ys[-1]
        i = max(k for k in range(n - 1) if xs[k] <= f)
        h = xs[i + 1] - xs[i]
        t = (f - xs[i]) / h
        h00, h10 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t
        h01, h11 = -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
        return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]
    return e


def _key_frames(s, C, keys):
    """keys [(mark, offset, fraction of the move), ...] -> [(film frame, fraction), ...]: mark "start" = the shot's
    first frame, "end" = one past its last (frame_end + 1: the bake's last key), any other = the frame a word of the
    shot appears on (C.at(s, word)). RE-VOICED: the keys hang on the words, not on absolute frames (the old film's
    absolute keys left sq08 and sq09 dead still on the new frames)."""
    out = []
    for mark, off, v in keys:
        f = s.frame_start if mark == "start" else s.frame_end + 1 if mark == "end" else C.at(s, mark)
        out.append((f + off, v))
    for (fa, _a), (fb, _b) in zip(out, out[1:]):
        assert fb > fa, "%s: camera keys out of order %s" % (s.name, out)
    return out


def _ease(s, C, keys):
    """A camera move of shot s timed by keys [(mark, offset, fraction of the move), ...] (_key_frames; a monotone
    cubic through them: one shot can drift, then move, then settle) instead of one of engine.shots' four eases. The
    curve is registered in engine.shots.EASES under the shot's own name (at run time: no engine file changes), so
    the move is baked with it by C.cam and again by Film.finalize. Returns that name:
    C.cam(s, None, ease=_ease(s, C, KEYS))."""
    from engine import shots as SH
    e = _curve(_key_frames(s, C, keys))
    span = float(max(1, s.frame_end + 1 - s.frame_start))
    name = "legday_" + s.name
    SH.EASES[name] = lambda u, e=e, f0=s.frame_start, span=span: e(f0 + u * span)
    return name


def _head_dir(c, frame, yaw_deg, pitch_deg=0.0, dist=3.0):
    """A look target that turns c's head `yaw_deg` from its body (+ = to its left) and `pitch_deg` up at `frame`."""
    eye = c.eye_point(frame)
    yaw = c.yaw_at(frame) + math.radians(yaw_deg)
    return (eye.x + math.sin(yaw) * dist, eye.y - math.cos(yaw) * dist,
            eye.z + math.tan(math.radians(pitch_deg)) * dist)


def _stone(C, i):
    return C.stones[i]


def _begin_mining(player, block, f0, f_end):
    """A block only BEGUN: the player clicks it on f0 and holds the button to f_end (the game's crack stages for
    block and hand, the mining arm), then lets go off-screen: the cracks clear on f_end + 1 and the block stays (a
    block nobody breaks inside the shot is never keyed broken outside it)."""
    track = breaking.progress_track(block.block_id, "hand")
    cur = None
    for f in range(int(f0), int(f_end) + 1):
        done = min(int((f - f0) / breaking.TICK + 1e-6) + 1, len(track) - 1)
        stage = -1 if done < 1 else min(9, int(track[done - 1] * 10.0))
        if stage != cur:
            block.crack(f, stage)
            cur = stage
    block.crack(int(f_end) + 1, -1)
    return fx.mining_swings(player, f0, f_end)


def sq01_squats(st, s, C, nar):
    """BEAT 1  "In this town, everyone wants to get ripped."   frames 1-49 (49 f, 2.04 s), sky gold. (Re-voiced; the
    old film's 1-72.) Words: In 8, this 9, town 13, everyone 21, wants 28, to 32, get 33, ripped 37. The film's first
    frame: the HOOK (the Reel's thumbnail is near here).

    STORY: HOOK, about 2.8 s. Ground-level wide lens at the foot of the well, sun from the side. Steve, Zuri and Ari
    stand in a staggered row facing the lens, an anvil in each one's hand, and do squats in unison: the player sneak
    pose, down, up, down, exactly like players spamming crouch. Kai sprint-jumps a lap around the well behind them.
    Far back at the edge of the square, soft, the narrator stands perfectly still with a glowing redstone torch, the
    only one not moving. Steve's face upper middle of frame, anvils above the caption band.
    Cast: Steve, Zuri, Ari, Kai, Narrator (Efe, slim-arm model). Effects: three anvils as held items, redstone torch
    held and glowing, player sneak pose cycled as squats, sprint-jump cycle.

    MUST BE SEEN, ON WHICH WORD
      frame 1         already moving: the squat cycle under way (down on frame 1 or 2), Kai mid-hop, the camera on
                      its way (ease_out)
      "everyone" 21   all three squatters' faces readable (y 14-60 %, x 8-82 %), the anvils in their hands above the
                      caption band (y < 62 %)
      "ripped" 37     the squat in unison still going (down on 38); the narrator soft and still at the back with the
                      torch's glow
      the whole shot  the narrator NOT moving (he is placed, nothing else: no idle)
    SHARED: none. Anchors squat_steve / squat_zuri / squat_ari (facing south), narrator_far.
    NEIGHBOURS: the film's first shot; after, sq02_reps (Steve at the stone row: a new place, the same Steve).
    RISKS (story): "the sneak pose for players (squats in the hook ...) is new. Fallback for the hook: Draft 3's
      sprint-jump laps around the well with one anvil carrier walking at the lens." Players.sneak is built and
      proved (out/test/players_sneak_poses.png): the fallback is not needed unless the squat reads weakly from the
      front (the set builder: "the crouch reads weakly from the front": consider a camera a little higher, or 20-30
      degrees off the front, so the bend at the hips shows).
    MEASURED (the set builder, out/test/legday_set_b01_squats[_zones].png, stand-ins, sky gold): faces y 45 %, anvils
      54 %; the narrator small at x 12 % (further right the well hides him); Kai mid-jump at the right. THE LEAD:
      the lower half of that frame is empty dirt path (the camera at z 0.32 looking level from 7 blocks): fill it,
      lower the trio in the frame or come closer; the bell lamps stand behind the squatters' heads (tangents).
      THE LEAD'S SCOUT of the stub: out/test/legday_scout_sq01_squats_36[_zones].png (the same: faces y 38-42 %,
      the anvils at y 48 %, the lower 45 % empty path).
    NOW: SQ01_CAM, 18 mm f/2.8 at a player's eye height (z 1.645; FINAL QC: it was chest height, z 0.945) from 3
      blocks south of Steve, tilted down onto the target (-0.55, -6.6, 0.17) (FINAL QC: was z 0.42), a slow
      push (0.45 block over the 49 frames, ease_out: at speed on frame 1; RE-VOICED: it was 0.6 over 72, the start
      now 0.15 nearer: the same speed on frame 1, the same end). THE WEDGE (SQUATS): Steve forward in the middle
      (-0.55, -7.5), Zuri (-1.72, -5.85) and Ari (0.6, -5.8) behind him on either side, all three facing south, whole
      anvils, heads on the lens; squats in unison from frame 2 (down 6 frames, up 6: down 2, 14, 26, 38; up 44, then
      standing to the cut). Kai sprint-jumps KAI_LAP at speed, pre-rolled KAI_PRE = 11 frames (RE-VOICED: from frame
      1 the 49-frame shot cut him off behind Zuri's head): right of Ari on frame 1, across behind the three, out at
      the left edge by the cut. The narrator at NARRATOR_FAR, placed only (no idle: the only one not moving), his
      torch glowing.
      Heroes: the three squatters. WHY: three players side by side in a 9:16 frame stay a small band with half the
      frame empty path (the stub); the wedge lets Steve fill the frame from y 26 to 65 % (FINAL QC: 22-61 %) and puts
      the path under the caption. The lanterns of the bell sat behind Zuri's and Ari's heads in every frontal low
      view; from here they stand beside them (FINAL QC: x 5-13 % and 64-71 %, y 18-28 %, up and left of Ari's head;
      was y 31 %), the fixed line their heads drop against. WHY THE HEIGHT (FINAL QC): from chest height the well's
      cobblestone roof (its underside: the band at z 4, y -2..2, x 28-80 % of the frame) sat on Steve's standing
      head, 4.4 % of the frame deep on frame 1 (the thumbnail) and 8.6 % on 44-49 (the roof's front edge on his hair
      to the cut), and his head bobbed into it and out 4 times. A near head falls against a far roof as the lens
      rises: lowering, aiming or a 0.5 sideways slide made it worse or left it (QC skeptic, legday_geo); 0.4 higher
      left a 0.8 % gap (a new tangent); 0.7 clears it by about half a head on every frame. The set builder's note
      ("the crouch reads weakly from the front: a camera a little higher") is met on the way.
    MEASURED (RE-VOICED, from chest height: superseded by the FINAL QC lines below; legday_square_probe --sweep,
      out/test/legday_sqrv_sq01_squats_21_zones.png / _1_zones.png):
      "everyone" 21 (standing): Steve's eyes x 49 %, y 29 %, face 111 px; Zuri x 25 %, Ari x 76 %, y 35 %, faces 64-65
      px; crouched (16, 28) Steve's eyes y 37-38 %; the anvils above the caption band (the old measures: anvil y 42-51
      % standing, 50-62 % crouched); the feet in the band, the bottom 30 % grass. Kai (legday_geo, 18-38 px, a
      background figure): clear right of Ari on frame 1 (x 81 %, from behind), behind Ari's head 4-8, behind Steve
      12-24, behind Zuri about 36, behind a house at the left edge 44-47, half out at x 2 % on 49 (seen in the gaps
      between: as in the old film he is mostly hidden by the trio). The narrator x 89 %, y 40 %, clear all shot.
      palette (tools.legday_square_palette on the frame-1 still): all ok, hero x 22-78 %, y 26-38 %, 100 % inside.
      Motion (render.py preview, every frame): down 2-7, 14-19, 26-31, 38-43, standing 44-49. (The old film's:
      legday_sq_sq01_squats_32_zones.png, Steve's face 109 px, Zuri's and Ari's 64, the narrator's 22.)
    MEASURED (FINAL QC, legday_geo sq01_squats:1/16/21/28/41/49 and stills out/test/legday_0[_zones|_cap].png,
      legday_0.8333, legday_1.125, legday_1.6667, legday_2.0 at final quality; pixels of the re-rendered mp4 agree:
      hair top 500 / 422 px, underside bottom 347 / 277 px of 1920 on 1 / 49): Steve's head top 26.0 % on frame 1, 23.4
      on 21, 21.9 on 49 against the roof underside's lower edge at 18.1 / 15.7 / 14.4 %: 7.9 / 7.7 / 7.5 % clear (his
      head is 13 % tall); crouched (16, 28, 41) his head top 32-33 %. Steve's eyes x 49 %, y 32 % (1), 30 % (21), 29.5
      % (49), crouched 38 %; face 91-110 px. Zuri and Ari eyes x 22-26 % and 75-78 %, y 29-31 % standing, 34-35 %
      crouched, faces 59-67 px. The anvils: Steve's 45-60 % standing, its crouched bottom 61 % (41, the nearest
      crouch), above the caption band; the feet 59-61 %. The roof now sits in the top 18 % (its top edge 2 % under
      the frame top on frame 1, out of the frame from about 16: under the Reels header). The bell under the roof
      shows beside Steve's left ear standing and above his head crouched (background, small). The narrator x 91-92 %,
      y 28-30 % (above the icon column, his head inside the 95 % line), now his head AND chest clear above the
      cobblestone block (was a head over it at x 89 %, y 40 %), the torch's glow at his hand. Kai: as before, behind
      the trio between (behind Steve's head about 21). palette (tools.legday_square_palette 1, 41, 49): all ok, hero
      x 20-80 % / 17-83 % / 16-85 %, 100 / 98 / 95 % inside (Ari's head edge at 85.7 % on 49; it was 83.6 %).
    FIX PASS (the review's minor: the narrator, the hook's still figure with the torch, is a 21 px head at x 89 %,
      his torch hidden): not changed (the lead's call). legday_geo sq01_squats:21 --spots: every place behind the
      trio where he would be inside the safe area is blocked: (1.8, 3.7) x 67 % by Steve's left arm and Ari's arm,
      (2.6, 4.4) x 72 % and (3.3, 3.2) x 78 % by Ari, (-2.9, 4.4) x 37 % and (-3.6, 3.6) x 32 % by Steve's anvil arm
      (at 13-14 blocks his eyes are at y 40 %, the height of the squatters' chests). A clear place needs the wedge
      opened (Ari 0.4 west, the review's suggestion): a restaging of the hook not made in this pass. sq07 is where
      he is introduced.
    """
    f0, f1 = s.frame_start, s.frame_end
    lens_at = SQ01_CAM["pos"]
    trio = []
    for role in ("steve", "zuri", "ari"):
        p = C.actor(role, "sq")
        C.put(p, f0, SQUATS[role], yaw=C.yaw("squat_" + role))      # facing south (the lens)
        C.carry_anvil(p)                                 # the morning: whole anvils
        trio.append(p)
    kai = C.actor("kai", "sq")
    lap = [C.stand(q) for q in KAI_LAP]
    kai.place(f0 - KAI_PRE, lap[0], LC.yaw_to(lap[0], lap[1]))     # pre-rolled (he is in no shot before)
    efe = C.narrator("sq")
    C.put(efe, f0, NARRATOR_FAR, toward=SQUATS["steve"])     # the only one not moving: placed, nothing else
    for p in trio:
        p.look_at(f0, lens_at, ease=0)                   # their faces to the lens
        for f in range(f0 + 1, f1 - 6, 12):             # squats in unison (crouch spam): down 6 frames, up 6
            p.sneak(f, True)
            p.sneak(f + 6, False)
    kai.sprint_jump(f0 - KAI_PRE, lap, ramp=(False, False))      # hopping at speed, KAI_PRE frames into his lap
    st.use(s, *trio, kai, efe)
    C.cam(s, None, focus=trio[0].head, **SQ01_CAM)
    st.hero(s, "squatters", *trio)
    C.lights(s, "gold", near=(0.0, -3.0, 1.0), radius=14.0)


def sq02_reps(st, s, C, nar):
    """BEATS 2 AND 3, ONE TAKE  "Steve mines stone with his fists. It drops nothing, and he counts that as one rep."
    frames 50-142 (93 f, 3.88 s: one take, by the story's own "same take"; re-voiced, the old film's 73-204), sky
    gold. Words: Steve 52, mines 58, stone 64, with 70, his 72, fists 75 | It 91, drops 93, nothing 100, and 109,
    he 111, counts 113, that 118, as 122, one 125, rep 129. (The second sentence starts on 91: no picture cut
    there.)

    STORY, beat 2: About 2.2 s. Close shot, long lens, looking along a row of stone blocks that stands on the grass at
    the edge of the square. Steve stands beside the nearest block in profile, nothing in his hand, and punches it:
    arm swinging, the crack overlay creeping across the block, crumbs flying. Start with the cracks already half way.
    Cast: Steve. Effects: stone block with breaking cracks and crumbs, repeated punch-mining arm swing, row of stone
    blocks soft behind.
    STORY, beat 3: About 3.3 s. The same take carries on and drifts back. The block bursts into crumbs and nothing
    drops: bare grass, hold on the empty spot for half a second. Steve steps one block sideways and starts punching
    the next. The pull-back shows about eight stone blocks waiting in a line, his whole set, and an iron pickaxe
    turning slowly as a dropped item three blocks behind his back, in his plane of focus, never touched. Three blocks
    keeps it out of pick-up reach, or he would collect it.
    Cast: Steve. Effects: block break with crumbs and no item drop, row of about eight stone blocks, iron pickaxe as
    a turning dropped item three blocks from Steve, repeated punch-mining arm swing.

    MUST BE SEEN, ON WHICH WORD
      frame 50        Steve already punching (a twin pre-rolled: steve_sq2 clicks on frame "drops" - 180 = -87, the
                      game's 180 frames before the burst), the cracks past half way (stage 7 of 10)
      "fists" 75      his bare fist and the cracks, in profile, lit (he faces east: the sun)
      "drops" 93      the stone BURSTS (breaking.mine: the break frame); crumbs; NOTHING drops (stone by hand drops
                      nothing: breaking.drops('stone', 'hand') is None)
      "nothing" 100 .. 107    the empty, bare grass where it stood, held (the story's half second: 93-107)
      "and he counts" 109-113   Steve steps one block north (mine_2) and starts punching stone 2 (no step under 7
                      frames): it is only BEGUN (cracked by 142: the game's clock); it never breaks (_begin_mining: its
                      cracks clear on 143, off-screen, where he lets go). The first stub broke it inside pn04
      "one rep" 125-129   the pull-back has revealed the row (about eight stones: seven left) and the iron pickaxe
                      turning on the grass three blocks behind his back, in focus with him, never touched
    SHARED: none. Anchors mine_1, mine_2 (facing east), pickaxe_target (1.25, -14.5).
    NEIGHBOURS: before, sq01_squats (the same Steve squatting at the well); after, pn04_farms (the pens: a new place).
    RISKS (story): "It drops nothing: an absence is hard to show. The half-second hold on bare grass and the untouched
      pickaxe in the pull-back carry it. Fallback: let Steve look down at the empty spot for a beat before he steps
      to the next block." "A small thing is seen only if it is what is in focus" (the Hello's lesson): the pickaxe
      at the end must be in the focus plane (the story says so), and big enough (the set builder's b03 still: it is
      a few pixels on the path at the left: come closer or longer).
    MEASURED (the set builder, out/test/legday_set_b02_punch / _b03_row[_zones].png): b02 Steve in profile, lit face,
      the cracked stone, the row receding to its right, the column and the wall's south end behind; b03 stone 1 gone
      (bare grass), Steve at stone 2, the pickaxe 3 blocks behind him on the path, the row a low line ("not 8
      separate blocks").
    NOW: SQ02_CAM 22 mm f/2.8, timed by SQ02_KEYS (_ease, on the words): close from the south-east (6.45, -19.0,
      1.25) aimed at (4.85, -15.45, 0.5), drifting slowly through "fists" (5 % by 80), 9 % on "drops" 93, HELD on
      the empty spot through "nothing" (12 % on 100, 17 % on "nothing" + 4 = 104), then the pull-back to "rep" + 2
      = 131 (90 %; peak 2.6 blocks a second at 118; 76 % on "one" 125) and settling to the cut at (3.45, -20.5, 1.8)
      looking north: Steve at stone 2, the row receding north, the pickaxe on the path at the left. RE-VOICED: the
      old keys were absolute frames (73..205): on the new frames the camera never pulled back. FIX PASS (the
      review's major): the re-time's keys (13 % on "drops", "one" 86 %) started the pull on the burst, a third of
      it during "nothing" (26 % on 100, 41 % on 106): the story's half-second hold on the empty spot was gone (the
      old cut held it: 9 % on "drops", 20 % at "nothing" + 5). The keys are the review's; the start aim is also
      0.35 lower (z 0.85 -> 0.5): stone 1's bare grass sat at y 65 %, in the caption band, on "nothing"; now at y
      60 %, Steve's eyes at y 33 % (was 38). Stone 2 stands one block behind stone 1 and 3 degrees off it from
      this side (it fills half of stone 1's place on screen after the burst; from further east 37-47 %, for a
      pull-back 1.3-2 blocks longer): the absence reads by the cracked block vanishing into crumbs over the bare
      strip in front of the clean stone 2, no item, and Steve looking down at it. steve_sq2 mines
      stone 1 from frame -87 (the game's 180 frames: stage 7 on 50, the burst on "drops" 93, no drop), looks down at
      the spot (96-101, held), walks one block north at 2.6 blocks/s from "and" - 2 = 107 (14 frames), turns square
      to stone 2 (5 frames) with his head, and begins it 6 frames later, 127 (between "one" and "rep"; the fx swing
      run writes the head ABSOLUTE from the pose at its first request: the look must be finished before), to 142
      (never broken). The iron pickaxe turns at pickaxe_target all shot (2.97 from mine_2), its spin's phase chosen
      (pick.face: random in the game) so it is broadside to the lens on "one rep" (with the old phase it was
      edge-on there, 8 px). Heroes: Steve, the pickaxe (in the frame from about 121, inside x 8 % from 127).
    MEASURED (RE-VOICED; legday_square_probe, out/test/legday_sqrv_sq02_reps_93 / _101 / _127_zones.png): 93
      ("drops") Steve's three-quarter face lit (64 degrees off the lens), eyes x 38 %, y 38 %, face 116 px, his fist
      in the crumbs of the burst; 100-101 he looks down, the crumbs falling on the bare grass, stone 2 behind the
      spot; 125-129 ("one rep") Steve's eyes x 67-68 %, y 41 %, face 71-83 px, turning square to stone 2 (his back
      three-quarters to the lens), the pickaxe x 11-15 %, y 52-56 %; 142 Steve in profile (97 degrees), eyes x 70 %,
      y 41 %. 115: the pickaxe enters at the left edge (x 4-10 %); 127: the pickaxe broadside, x 11-18 %, y 52-56 %,
      40 px at Steve's depth. palette (tools.legday_square_palette, the 127 still): all ok, hero steve x 65-76 %,
      pickaxe x 12-17 %, both 100 % inside. legday_state: stone 1 stage 7 on 50, broken ON "drops" 93; stone 2 begun
      (stage 0 on 142), cleared on 143. Motion (render.py preview, step 2): the burst 94, the crumbs 94-100, the step
      108-120, punching stone 2 from about 128 to the cut.
    MEASURED (FIX PASS; legday_square_probe, out/test/legday_sqfx_sq02_reps_75 / _93 / _101 / _127_zones.png):
      "fists" 75: Steve's eyes x 35 %, y 33 %, face 120 px, 59 degrees off the lens, the cracked stone x 49-85 %, y
      43-62 %; "drops" 93: eyes x 37 %, y 33 %, 119 px; "nothing" 100: eyes x 38 %, y 34 %, the bare spot's centre
      x 71 %, y 60 % (its near corner y 61 %), the camera 0.12 of its move (0.26 before the fix); "one" 125: eyes x
      64 %, y 40 %, 80 px, the pickaxe broadside 41 px at x 7-14 %, y 51-56 %; "rep" 129: the pickaxe x 10-17 %,
      Steve x 63-76 %. palette (tools.legday_square_palette): 127 all ok (steve x 62-73 %, pickaxe x 9-15 %, both 100
      % inside); 101 all ok but "hero pickaxe visible" (it is not in the frame before about 121: by design).
      Motion (render.py preview, step 2): the camera still 93-104 over the burst, the crumbs and the bare strip in
      front of stone 2, the pull 106-131, punching stone 2 from about 128; nothing new in 140-142.
    FINAL QC (the viewer's note: the stone row sits under the Reels like/comment column on 127-142): kept as
      delivered. What is under the icons (x 84-93 %, y 45 %+) is the flat south face of stone 2, the nearest stone
      (x 84-106 %, past the frame edge; the rest of the row recedes behind Steve's own body, its far end at x 70 %):
      about 40 % of the stone's pixels from about 115 to the cut. Steve (x 65-74 %), his fist on the row's west face
      (x 77-81 %), the pickaxe (x 13-20 %) and the caption stay clear, and at phone size the block still reads as a
      stone block beside him. The notes' fixes do not fit this 22 mm end pose: panning 6-8 degrees right puts the
      pickaxe at x 1-5 % (out of the safe area) and leaves the face at x 70-94 %; moving the end point 0.7 west
      changes nothing (or, re-aimed, puts Steve at x 83 %); pickaxe to stone 2's far edge is 4.75 blocks at about 6
      deep, 86 % of the frame width against a 74 % safe width. Any end-pose change re-renders 51-142 (the lerp).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve", "sq2")
    burst = C.at(s, MINE_BREAK)
    start = burst - MINE_FRAMES
    a = C.P("mine_1")
    steve.place(start, a, C.yaw("mine_1"))
    steve.look_at(start, _stone(C, 0).center, ease=0)
    r = breaking.mine(steve, _stone(C, 0), start, duration=MINE_FRAMES, camera=s)
    C.memo["sq_mine1"] = r
    # nothing dropped: he looks down at the empty spot for a beat, then steps one block north to stone 2
    spot = (5.5, -15.5, 0.0)
    steve.look_at(burst + 3, spot, ease=5)                # (down by 98, held to the step)
    b = C.P("mine_2")
    step = C.at(s, "and") - 2                            # just before "and he counts": the grass held 14 frames
    arrive = steve.walk(step, [a, b], speed=2.6)       # one block north at an easy pace (14 frames)
    steve.look_at(step + 2, _stone(C, 1).center, ease=8)
    steve.turn(arrive, C.yaw("mine_2"), ease=5)           # square to stone 2 again (the walk turned him north)
    steve.look_at(arrive + 1, _stone(C, 1).center, ease=4)   # (and his head with it, BEFORE the swings: fx keys
    _begin_mining(steve, _stone(C, 1), arrive + 6, f1)       # the head absolute from the pose at the first one)
    pick = C.item("iron_pickaxe", "sq")
    pick.place(f0, C.P("pickaxe_target"))
    pick.face(C.at(s, "one") + 2, SQ02_CAM["pos1"])     # its spin's phase (random in the game): broadside to the
    pick.animate(f0, f1 + 1)                             # lens on "one rep" (edge-on there by chance otherwise)
    st.use(s, steve, pick)
    C.cam(s, None, focus=steve.head, ease=_ease(s, C, SQ02_KEYS), **SQ02_CAM)
    st.hero(s, "steve", steve)
    st.hero(s, "pickaxe", *pick.copies)                  # in the frame from about 115 (the pull-back's end)
    C.lights(s, "gold", near=(4.0, -14.0, 1.0), radius=10.0)


def sq07_bench(st, s, C, nar):
    """BEAT 7  "But I'm a redstoner."   frames 278-308 (31 f, 1.29 s: SHORT, one action; re-voiced, the old film's
    390-430), sky gold. Words: But 280, I'm 282, a 285, redstoner 286. The pause before it is the story's turn.

    STORY: About 2.0 s. A corner of the square with a small open-air redstone bench. Close and warm: the narrator
    plants his redstone torch at the head of a short line of redstone dust. The dust lights up red, runs through a
    repeater, a redstone lamp switches on and lights his face, and a piston beside the lamp pushes out once. The
    planted torch is the power source, so the circuit is honest.
    Cast: Narrator (Efe, slim-arm model). Effects: redstone torch placed as a block and glowing, redstone dust
    lighting up, repeater switching on, redstone lamp switching on, piston extending, block placing.

    MUST BE SEEN, ON WHICH WORD
      frame 278       the narrator already in the frame and moving (head, arm), the bench dark
      "I'm" 282 .. "a" 285     his arm swing plants the torch at the head of the dust (C.bench["torch"].plant(f,
                      player=efe): the swing ON f, the torch there on f + 1)
      "redstoner" 286 the dust lit red, the repeater on (2 ticks), the lamp ON lighting his face, the piston out once
      the whole shot  NOTHING in the last 3 frames that a cut would lose (the lamp is on from 286, his head still
                      from 300)
    SHARED: none (the bench, bench_narrator); the lamp lit here stays lit for sq08 (do not key it again there).
    NEIGHBOURS: before, pn06_told (he walked away from the cow pen); after, sq08_arms (in front of the same lamp,
      lit, with Steve).
    MEASURED (the set builder, out/test/legday_set_b07_bench[_zones].png): from the east, 18 mm: the lit lamp on the
      left, repeater and dust on the bench floor, the narrator facing the lens in front of house_c's door, the
      planted torch on the right; front-lit (the sun behind the lens); palette passes. THE LEAD: he is small (the
      story says "close and warm"): come closer.
    NOW: SQ07_CAM 18 mm f/2.4 from the north-east (-3.12, 8.29, 1.68), looking down south-west, a slow push (0.3
      block; RE-VOICED: it starts 0.1 nearer, so the 31 frames keep the old 41's speed). The narrator at
      BENCH_NARRATOR facing east; on the cut he looks down along the dust and up it to the torch spot (279-283);
      the plant swing on "redstoner" - 4 = 282 ("I'm"; the torch stands on 283, the dust lit on 283, the repeater 2
      ticks (2.4 frames) later, the lamp and the piston on 285.4, drawn from 286: ON "redstoner" 286; the code
      asserts it). RE-VOICED: the lead's "a" - 2 = 283 would light the lamp on 287, a frame after the word. His head
      turns to the lamp from 285 (its light on his face, by 291), then to the lens from 293 (ease 6, by 299; was
      ease 8 from t + 16, which now ended ON the cut). Still from 300 to the cut 308. Hero: the narrator. WHY THIS
      SIDE: the circuit is 5 blocks long and he stands beside its middle, so no camera close
      enough for "close and warm" holds the torch spot, the lamp and his face at once; from the north-east the lamp
      glows beside his face (both at face height), the lit repeater and the red line lead to him, and his swing goes
      off the frame's right edge where the line comes from. The piston pushes east, off the frame's left edge.
    MEASURED (RE-VOICED; legday_square_probe, out/test/legday_sqrv_sq07_bench_286_zones.png / _301_zones.png): on
      "redstoner" 286 the lamp lit (its glowing face x 0-34 %, y 30-44 %), the repeater's torches lit (y 51-55 %),
      the red line lit from the right edge across the caption band (y 58-72 %); his eyes x 72 %, y 37 %, face 86 px.
      301: his eyes x 73 %, y 36 %, face 65 px, head on the lens (0 degrees). palette (the 301 still): all ok, hero
      narrator x 67-78 %, y 33-39 %, 100 % inside. Motion (every frame): the dust lit from 283, the lamp from 286, the
      head still 300-308. (The old film's: legday_sq_sq07_bench_400 / _405_zones.png.)
    """
    f0, f1 = s.frame_start, s.frame_end
    efe = C.narrator("sq")
    C.put(efe, f0, BENCH_NARRATOR, yaw=C.yaw("bench_narrator"))      # facing east
    B = C.bench
    spot = (-5.5, 8.45, 0.15)                            # the torch's spot at the head of the dust
    efe.look_at(f0, (-5.6, 7.6, 0.3), ease=0)            # on the cut he looks down along the dust ...
    efe.look_at(f0 + 1, spot, ease=4)                    # ... and up it to the spot (moving on frame 1)
    plant = C.at(s, "redstoner") - 4                     # the swing on "I'm"; the torch stands on the next frame, the
    t = B["torch"].plant(plant, player=efe)              # repeater's 2 ticks (2.4 frames) later the lamp and the
    lit = redstone.signal(t, B["wire"], B["repeater"], (B["lamp"], B["piston"]))     # piston: ON "redstoner"
    assert redstone.frame_of(lit) <= C.at(s, "redstoner"), "sq07: the lamp lights after 'redstoner'"
    efe.look_at(int(t) + 2, B["lamp"].center, ease=6)    # to the lamp as it lights: its light on his face
    efe.look_at(int(t) + 10, SQ07_CAM["pos1"], ease=6)   # then to us: "I'm a redstoner" (still from f1 - 8)
    st.use(s, efe)
    C.cam(s, None, focus=efe.head, **SQ07_CAM)
    st.hero(s, "narrator", efe)
    C.lights(s, "gold", near=(-6.0, 5.0, 1.0), radius=8.0)


def sq08_arms(st, s, C, nar):
    """BEAT 8  "My arms are three pixels wide, and theirs are four."   frames 309-368 (60 f, 2.50 s; re-voiced, the
    old film's 431-519), sky gold. Words: My 311, arms 314, are 319, three 321, pixels 325, wide 332, and 345,
    theirs 347, are 351, four 353.

    STORY: About 3.3 s. Frontal two-shot against the plain glow of the lit redstone lamp, both players facing the
    lens. The narrator stands still with his arms hanging, the redstone torch in his far hand. Steve steps in
    shoulder to shoulder, so the narrator's near arm and Steve's near arm hang side by side in the middle of the
    frame, same height, each at least an eighth of the frame wide: three pixels next to four. Steve's head tilts
    down to the thin arm, the narrator's head turns to Steve's arm. Never side-on: from the side both arms are four
    pixels deep and look the same.
    Cast: Narrator (Efe, slim-arm model), Steve. Effects: redstone torch held and glowing, redstone lamp lit behind as
    a plain backdrop, slim and wide arms hanging side by side, seen from the front.

    MUST BE SEEN, ON WHICH WORD
      frame 309       Steve already stepping in (a pre-roll of steve_sq3, the empty-handed twin, is allowed: he is
                      not in sq07; steve_sq holds sq01's anvil), the lamp lit
      by "arms" 314   BOTH BODIES SQUARE TO THE LENS (yaw within 20 degrees: tools.legday_state checks it): a player's
                      body turns along his walk, so a sideways step-in ends side-on unless he turns to the front
      "arms" 314 .. "four" 353   the two NEAR arms side by side in the middle of the frame, frontal, same height, each
                      at least an eighth of the frame wide (68 px at 540): THREE pixels next to FOUR; check the still
                      at 360x640 (the story's risk)
      "three" 321     Steve's head tilts down to the thin arm; "four" 353 the narrator's head turns to Steve's arm
      the torch       in the narrator's FAR hand (his right: he stands west of Steve facing south)
    SHARED: none (arms_narrator, arms_steve, the lamp lit in sq07).
    NEIGHBOURS: before, sq07_bench; after, sq09_lifts (the column).
    RISKS (story): "a one-pixel difference can vanish at phone size, and it does not exist at all from the side ...
      Fallback: crop tighter to just the two arms and half of each torso and let the heads go; the line carries it."
    MEASURED (the set builder, out/test/legday_set_b08_arms[_zones].png): frontal 50 mm from 3.85 blocks: the slim
      (3 px) and wide (4 px) near arms side by side, each about 14-18 % of the frame wide (computed, not measured on
      pixels); the lit lamp between the heads behind; heads at x 20 / 82 % (Steve's at the safe area's edge).
      THE REVIEW (story, measured on pixels): in the FIRST stub Steve's body ended side-on (65 degrees off the lens:
      the walk turned it west and nothing turned it back), so his near arm showed about 30 px against the
      narrator's 66-75: the viewer saw the narrator with the WIDER arm, the opposite of the line. The set's b08
      (both square to the lens) reads right: about 67 px against 88. Fixed in the stub (the step-in ends with a
      turn to the front, done by 436); THE GATE before you hand in, on a 360x640 still between "arms" and "four":
      Steve's near arm at least 4/3 the width of the narrator's, each at least 1/8 of the frame.
      THE TORCH (technical review): the narrator's far (right) hand and its torch run off the left edge (x 0). The
      two cannot both be had at the arms' depth: the arm rule wants a frame at most 1.5 blocks wide there, the
      torch hand (x -6.33) to Steve's far arm (x -4.65) is 1.7. Priority: the arms (the line); the torch's red glow
      at the left edge must read, or turn him a little so the torch comes forward.
      Measure the arm widths on pixels (tools.legday_geo --pts at the arms' edges, or the still) before you hand in.
      THE LEAD'S SCOUT of the stub (out/test/legday_scout_sq08_arms_470[_zones].png; tools.legday_geo sq08_arms:470
      --pts="-5.62,3.15,1.1;-5.40,3.15,1.1"): the narrator's eyes x 19 %, Steve's x 84 % (OUTSIDE the safe area
      82 %), faces 183 px; the slim near arm at x 43.5 %, the wide one at x 58.3 %, both at y 51 % (the hands reach
      into the caption band): come in so both heads are inside, or crop to the arms (the story's fallback).
    NOW: SQ08_CAM 50 mm f/2.8, a push timed by SQ08_KEYS (_ease, on the words): from 4.8 blocks (both faces, frame
      2 blocks wide at their depth) to 3.9 (about 1.6 wide), 45 % of it on "arms" + 1 = 315, 85 % on "three" + 1 =
      322, 97 % by "pixels" + 5 = 330, then a creep to the end (peak 1.4 blocks a second); the tight frame centred on
      the gap between the near arms, low enough that the hands end above the caption band. RE-VOICED: (1) the old
      keys were absolute frames (431..520): on the new frames the camera was dead still; (2) the push now ENDS 0.9
      block in (it was 1.35: eyes x 17 / 85 %, Steve's beyond the safe area's 82 %) and 0.015 east, 0.03 lower: the
      arm rule holds with a margin (the slim arm 73-77 px at 540, the eighth is 68) and both faces are inside the
      safe area (eyes x 19-20 / 78-80 %). efe_sq at arms_narrator with his torch (right hand); steve_sq3 pre-rolled
      24 frames, from 285 (not in sq07; RE-VOICED: 21 squared him ON "arms", his own assert): 0.8 east, a step in at
      1.4 blocks/s, arriving 305, turned square to the lens by 310 (5.9 degrees off on 312). Heads: both on the lens;
      Steve's tilts to the thin arm on "three" - 2 = 319 (45 degrees round, 25 down, by 327), back to the lens from
      "and" - 6 = 339; the narrator's turns to the wide arm on "four" - 4 = 349 (by 357). Hero: the two near arms
      (efe arm_l, steve arm_r). THE TORCH: in the narrator's far hand at the left edge; its glow at the frame's left
      edge on the cut, the hand off frame in the tight part (priority: the arms). FIX PASS (the review's minor: no
      idle, statue arms, the last 11 frames a frozen picture): efe.idle(f0, f1 + 1, seed=3) and, from his arrival
      305, steve.idle(arrive, f1 + 1, seed=7): the game's idle arm bob (AnimationUtils.bobArms) on both near arms
      and a weight shift; the heads stay as keyed (efe held on the lens from 310 by a look_at: no idle glance).
    MEASURED (RE-VOICED; legday_square_probe --sweep 309-368 and single frames, mesh boxes of the arms with their
      outer layer): bodies 6-8 degrees off the lens from 312 to the end (legday_state: within 20 from "arms" to
      "four"); 321 ("three"): slim 73 px, wide 93 px at 540 (at 360: 48.7 / 62.2; the eighth is 45), ratio 1.28,
      the arms x 33-65 %, y 37-62 %, eyes x 20 / 78 %, y 31 %; 350: slim 76 px, wide 98 px (51 / 65 at 360), eyes
      x 19 / 80 %, y 29 %, the hands' bottom y 61.7 %. Stills out/test/legday_sqrv_sq08_arms_323 / _355_zones.png: on
      323 Steve's head tilted to the thin arm, on 355 the narrator's to the wide one; the slim and wide forearms side
      by side over the lamp, both faces whole and inside (Steve's face x 57-95 % at 355: its right edge over x 82 %
      but above the icon column). palette (the 323 still): all ok, hero arms x 34-65 %, y 37-61 %, 94 % inside. Motion
      (every frame): the push 309-330, Steve's tilt 319-327 and back 339-347, the narrator's turn 349-357, still
      358-368. The gate at 360x640 is from the projected mesh widths (48.7-51 px against 45), not re-measured on a
      360x640 crop. (The old film's: pixels of
      legday_sq_sq08_arms_470.png, slim 69-71 against wide 92-100 px, ratio 1.33-1.41 on pixels, eyes x 17 / 84 %.)
    MEASURED (FIX PASS, with the idles; legday_square_probe, out/test/legday_sqfx_sq08_arms_323 / _362_zones.png):
      the arms gate on mesh boxes: 321 slim 71.8 / wide 89.7 px (at 360: 47.8 / 59.8; ratio 1.25), 335 75.0 / 94.1,
      350 75.5 / 102.6 (1.36), 362 76.8 / 100.7: each over the eighth at 540 and 360; bodies 6.5-7.2 degrees off the
      lens (legday_state check 11: within 7). ON PIXELS (skin of the forearms, rows 500-560 of the 540 stills, the
      same count on the re-voice's stills): 323 slim 61-62 px, wide 80 (ratio 1.31); 362 slim 62, wide 83 (1.34):
      the skin alone is under the eighth (68 at 540, 41 against 45 at 360) as it was before the fix pass; with the
      sleeve and the outer layer (the mesh box) it is over. Motion (every frame): the end is no longer frozen: the
      arms bob and settle over 359-368 (frame-to-frame change in the arms 0.6-1.6 against 0.45 at 358).
    THE LEAD'S FINAL PASS (Dec 3; the square reviewer's last minor, confirmed: the idle bobs pressed the two near
      arms together on "and theirs are four", overlapping 1.8 % of the width at 342-363): the narrator stands
      SQ08_APART (0.06) west of arms_narrator. MEASURED (tools.legday_square_probe --sweep sq08_arms:321-368:3): the
      slim arm ends at x 42.2-44.1 %, the wide one starts at 46.0-48.6 %: a gap of 1.9-6.1 % (10-33 px at 540) on
      every frame (the smallest on 357, the bob's peak); the arms gate unchanged (slim 73-78 px, wide 90-104 px at
      540, ratio 1.23-1.34, 1/8 ok), bodies 6.5-8.1 degrees off the lens, eyes x 15.2 % (the narrator, was 17) and
      79.6 % (Steve, unchanged). Still out/test/legday_lead_sq08_arms_353[_zones].png (the two arms apart on
      "four"); the preview 309-368 re-rendered at 5 spp. (Moving Steve 0.03 east as well put his eyes at 81.5 %.)
    """
    f0, f1 = s.frame_start, s.frame_end
    efe = C.narrator("sq")
    pn = C.P("arms_narrator")                            # THE LEAD'S FINAL PASS: the two stand SQ08_APART further
    C.put(efe, f0, (pn[0] - SQ08_APART, pn[1], pn[2]), yaw=C.yaw("arms_narrator"))   # from Steve (SQ08_APART)
    steve = C.actor("steve", "sq3")
    b = C.P("arms_steve")
    a = (b[0] + 0.8, b[1] + 0.2, b[2])
    front = C.yaw("arms_steve")                          # south: the lens
    lens_at = SQ08_CAM["pos1"]
    steve.place(f0 - 24, a, LC.yaw_to(a, b))
    steve.look_at(f0 - 24, (b[0] - 1.0, b[1] - 1.5, 1.5), ease=0)
    arrive = steve.walk(f0 - 24, [a, b], speed=1.4)
    square = steve.turn(arrive, front, ease=5)           # square to the lens before "arms"
    assert square < C.at(s, "arms"), "sq08: Steve must be square to the lens before 'arms' (%d)" % square
    efe.look_at(f0, lens_at, ease=0)
    efe.idle(f0, f1 + 1, seed=3)                         # fix pass: the game's idle arm bob and a weight shift (the
    efe.look_at(f0 + 1, lens_at, ease=1)                 # near arms are the hero: no statue arms); his head held on
    steve.idle(arrive, f1 + 1, seed=7)                   # the lens (this segment drops the idle's head glances)
    steve.look_at(arrive, lens_at, ease=5)
    steve.look_at(C.at(s, "three") - 2, (-5.75, 2.2, 1.0), ease=8)      # down at the thin arm (a tilt: 45
    steve.look_at(C.at(s, "and") - 6, lens_at, ease=8)                  # degrees round, 25 down, not more)
    efe.look_at(C.at(s, "four") - 4, (-5.25, 2.2, 1.0), ease=8)        # at the wide arm
    st.use(s, efe, steve)
    C.cam(s, None, focus=(-5.5, 3.15, 1.1), ease=_ease(s, C, SQ08_KEYS), **SQ08_CAM)
    st.hero(s, "arms", efe.parts["arm_l"], steve.parts["arm_r"])     # the two near arms: three pixels and four
    C.lights(s, "gold", near=(-3.5, 4.0, 1.0), radius=8.0)


def sq09_lifts(st, s, C, nar):
    """BEAT 9  "Steve asked how much my piston lifts, and I said twelve blocks."   frames 369-438 (70 f, 2.92 s;
    re-voiced, the old film's 520-626), sky gold. Words: Steve 371, asked 377, how 382, much 385, my 389, piston 393,
    lifts 399, and 410, I 412, said 414, twelve 418, blocks 424.

    STORY: About 3.9 s. Tall composition made for the phone frame, low wide lens: one piston facing upward under a
    column of twelve iron blocks that stands higher than the houses. Steve stands at its foot looking down at the
    piston. The narrator flips a lever beside it, the whole column rises one block, and Steve tips his head back to
    follow it up as the camera tilts with it.
    Cast: Steve, Narrator (Efe, slim-arm model). Effects: upward piston extending, column of twelve iron blocks moving
    up one block, lever switching.

    MUST BE SEEN, ON WHICH WORD
      frame 369       Steve at the column's foot looking down at the piston, the camera already moving
      "piston" 393 .. "lifts" 399    the piston and the column's foot clear (what "my piston" is)
      "said" 414 / "twelve" 418     the narrator flips the lever (redstone.flip_by(efe, C.column["lever"], f)): the
                      whole column rises one block (C.column["piston"].power(t): 2 ticks); Steve's head tips back
                      to follow it up; the camera tilts up the column ("twelve blocks" 418-438: the top against the
                      sky)
    SHARED: none (column_steve, column_narrator; the column stays up for sq10).
    NEIGHBOURS: before, sq08_arms; after, sq10_cheating (the column up behind them).
    MEASURED (the set builder, out/test/legday_set_b09_column_a / _b[_zones].png): 18 mm from the low south-east,
      tilting (target -> target1): _a Steve at the foot (face 48 %), piston, the narrator at the pier; _b the
      column's top against the sky. The lever's own Lever.stand() is INSIDE its pier: stand at column_narrator.
    NOW: SQ09_CAM 18 mm f/4 low from the east-south-east (0.6, 7.2, 0.5), timed by SQ09_KEYS (_ease, on the
      words): a slow drift to "said" + 1 = 415 (6 %: the flip in the low frame), the tilt up the column from the
      lever's change, through "twelve" (30 % by 423) and "blocks" (52 % by 427), 95 % by "blocks" + 11 = 435,
      settled on the top against the sky by the cut (peak 92 degrees a second at 421; the old film's 79) [SINCE THE
      PREVIEW REVIEW the drift runs to "twelve" 418 and the tilt leaves there: see below]. RE-VOICED:
      the old keys were absolute frames (520..627): on the new frames the camera was dead still and the column's top
      never came in; the tilt has 20 frames now, not 27. Steve at COLUMN_STEVE (the south-west foot) facing the
      piston; the narrator at LEVER_NARRATOR behind the lever's pier facing south onto it (his face to the lens).
      Steve looks at the piston on the cut, turns to the narrator from 371 (by 380, "asked" 377), back to the piston
      on "my" - 2 = 387 (by "piston" 393); the narrator watches Steve, flips the lever on "said" 414 (flip_by: his
      head to the handle over 6 frames, the swing on 414, the lever on the next frame); the column rises one block in
      2 ticks; Steve's head tips back after it (from 416, ease 8: was 12, so the tip shows before the tilt leaves
      him), the narrator looks back at Steve. Heroes: Steve, the narrator. WHY THIS SIDE:
      from the stub's south-east camera the lever is behind the column; from here it stands beside it, and Steve
      had to move round to the column's south-west foot to stay in view. FIX PASS (the review's minor): both idle
      from f0 (arm bob, weight shift; steve seed 5, efe seed 9); efe's head is held on Steve from 370 (no idle
      glance while Steve asks), Steve's is keyed from 371 as before; flip_by's swing takes over efe's right arm.
    MEASURED (RE-VOICED; legday_square_probe, out/test/legday_sqrv_sq09_lifts_393 / _414 / _424_zones.png):
      "piston" 393: the piston's top at y 52 % (above the caption band), Steve's eyes x 24 %, y 48 %, face 70 px, 45
      degrees off the lens; the narrator's eyes x 76 %, y 48 %, 53 px; the lever's handle x 62 %, y 49 % (clear).
      414 ("said", the flip): the narrator's eyes x 76 %, y 52 %, the lever's handle x 62 %, y 55 %, Steve x 24 %, y
      52 % (e 0.06: the low frame still). 424 ("blocks"): the column's top against the sky at about y 19 %
      (out/test/legday_sqrv_sq09_lifts_424_zones.png; strong motion blur of the tilt), the people at y 79 % (leaving
      the bottom). 435-438: the top against the sky, settled. palette (the 393 still): all ok, heroes steve x 19-31 %,
      narrator x 72-80 %, both 100 % inside. Motion (step 2): the drift 369-413, the flip 414-415, the tilt 417-433.
      (The old film's: legday_sq_sq09_lifts_557 / _610_zones.png.)
      FIX PASS: out/test/legday_sqfx_sq09_lifts_402_zones.png (the idle stretch): Steve x 20-31 %, the narrator x
      72-80 %, both y 46-51 %; palette all ok. Motion (step 2): as before, with the arm bob in 369-413.
    THE PREVIEW REVIEW (Dec 3, motion lens, minor, CONFIRMED on the preview: out/test/check_legday_review_motion/
      sq09_push.png, frames 413-419): the tilt left on "said" + 1 = 415, the frame the piston began its 2-tick push
      (415-417), so the one block it lifts was seen only through the tilt's blur (frame difference 6.9 -> 11-16.5 on
      416-422). FIXED (SQ09_KEYS): the low frame holds (6 % drift) through the push, the tilt leaves on "twelve" 418
      and reaches the same 95 % by "blocks" + 11 = 435 in 17 frames (was 20; the old fractions scaled 17/20: 421
      0.14, 425 0.30, 428 0.52, 432 0.78; the peak tilt speed about 1.25 x the old 92 degrees a second). NOW: the
      flip 414-415, the column rising with the piston's shaft under it 416-417 in the still frame, the tilt 418-435,
      the top against the sky 432-438. MEASURED: stills (540x960, 16 samples, looked at) out/test/legday_review_fix_
      sq09_lifts_417 / _435[_zones].png (the shaft under the risen column, both heroes in frame; the top against the
      sky); palette_check @417: stone G/R 0.93, planks s 0.50, Steve x 19-31 % and the narrator x 70-80 %, y 49-54 %,
      both 100 % inside: all pass. Previews: render.py 360x640_8spp 369-438 re-rendered (all 70: the curve moves
      every frame slightly); in the new preview mp4 (looked at, 413-439) the push is sharp on 416-417.
    """
    f0, f1 = s.frame_start, s.frame_end
    piston = (-3.5, 9.5, 0.7)
    steve = C.actor("steve", "sq3")
    C.put(steve, f0, COLUMN_STEVE, toward=piston)
    efe = C.narrator("sq")
    C.put(efe, f0, LEVER_NARRATOR, toward=(-3.5, 10.5, 1.3))
    steve.look_at(f0, piston, ease=0)
    efe.look_at(f0, steve, ease=0)
    steve.idle(f0, f1 + 1, seed=5)                                      # fix pass: arm bob, weight shift (the
    efe.idle(f0, f1 + 1, seed=9)                                        # heads keyed over them below)
    efe.look_at(f0 + 1, steve, ease=1)                                  # his head held on Steve: no idle glances
    steve.look_at(f0 + 2, efe, ease=9)                                  # he asks the narrator (by "asked") ...
    steve.look_at(C.at(s, "my") - 2, piston, ease=6)                    # ... and looks at "my piston"
    t = redstone.flip_by(efe, C.column["lever"], C.at(s, "said"))
    C.column["piston"].power(t)
    steve.look_at(int(t) + 1, (-3.5, 9.5, 9.0), ease=8)                 # his head tips back with the column
    efe.look_at(int(t) + 3, steve, ease=8)
    st.use(s, steve, efe)
    C.cam(s, None, focus=steve.head, ease=_ease(s, C, SQ09_KEYS), **SQ09_CAM)
    st.hero(s, "steve", steve)
    st.hero(s, "narrator", efe)
    C.lights(s, "gold", near=(-4.0, 9.0, 1.0), radius=10.0)


def sq10_cheating(st, s, C, nar):
    """BEAT 10  "He said that's cheating."   frames 439-473 (35 f, 1.46 s; re-voiced, the old film's 627-668), sky
    gold. Words: He 441, said 443, that's 447, cheating 452. The pause after it leads to the wall.

    STORY: About 2.0 s. Steve turns his back on the column and walks away toward the well, his head held in profile
    toward the lens to the last frame. The narrator stays at the lever, small, his head turning to watch him go. The
    column of twelve stays up against the sky behind them.
    Cast: Steve, Narrator (Efe, slim-arm model). Effects: column of twelve iron blocks on the extended piston, lever.

    MUST BE SEEN, ON WHICH WORD
      frame 439       Steve already turning / walking (place on f0 and walk at speed from it, or a twin pre-rolled)
      "cheating" 452  Steve's head in profile toward the lens (the attitude), the column up against the sky behind
      to frame 473    his head held in profile to the last frame; the narrator small at the lever, his head turning
                      to follow him
    SHARED: none (column_walk_end; the column up since sq09).
    NEIGHBOURS: before, sq09_lifts; after, cl11_climb (the wall: a new place). The same head turn comes back in
      rd21 ("Steve still says redstone is cheating": the story's rhyme).
    MEASURED (the set builder, out/test/legday_set_b10_cheating[_zones].png): 16 mm low from the well side: Steve
      walking at the lens (frontal: the head-in-profile turn is the director's), the whole column against the sky,
      the narrator small at the lever; the wall's south end behind.
    NOW: SQ10_CAM 16 mm f/4 low beside the well's north side (-0.8, 3.4, 0.6), looking north-north-west up at the
      column, a drift (0.33 block over 35 frames: about the old speed). Steve walks at speed from frame 439 from
      (-4.6, 8.0) to column_walk_end, at the lens (3.2 blocks: he stops about 458); his head a little to his left and
      down on the cut; on "cheating" - 3 (449) it turns 60 degrees to his left (into the sun) and 16 up, over 6
      frames, held to the cut 473 (18 frames; the CONTRACT: a strict profile shows a blank side: at 70 degrees the
      first try showed hair only). RE-VOICED: nothing in the code was absolute; it fits the 35 frames as it is. The
      narrator at LEVER_NARRATOR (as in sq09) tracking Steve with his head. FIX PASS (the review's minor: a statue
      from 458): both idle from f0 (Steve seed 2, efe seed 4); Steve's walk takes his body roll and arm swing, so
      after he stops the idle's sideways arm bob and the hips' shift go on to the cut; his head is held by a look_at
      on 440 (no idle glance) and turns away on "cheating" as before; efe's track drops his idle head keys.
      Hero: Steve. (The b10 camera had a block of the well a block from the lens, a third of the frame.)
    MEASURED (RE-VOICED; legday_square_probe, out/test/legday_sqrv_sq10_cheating_455_zones.png): on "cheating" 452
      Steve's eyes x 37 %, y 52 %, face 78 px, his head turning (28 degrees off the lens there); the column whole
      against the sky (top y 4 %); the narrator's eyes x 72 %, y 59 %, 34 px. 460: Steve's eyes x 34 %, y 48 %, face
      116 px, his head 49 degrees off the lens (the face at an angle, nose up), stopped. palette (the 455 still): all
      ok, hero steve x 26-42 %, y 45-54 %, 100 % inside. Motion (every frame): walking 439-458, the head turn 449-455,
      held to 473. (The old film's:
      legday_sq_sq10_cheating_654_zones.png.)
      FIX PASS: out/test/legday_sqfx_sq10_cheating_465_zones.png: Steve's eyes x 33 %, y 48 %, face 118 px, 48 degrees
      off the lens, x 22-41 %; the narrator x 73 %, y 59 %, 33 px; palette all ok. Motion (every frame): walking to
      459, then a small arm bob and the camera's drift to 473 (no frozen frame).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve", "sq3")
    a, e = C.stand((-4.6, 8.0)), C.P("column_walk_end")
    steve.place(f0, a, LC.yaw_to(a, e))
    efe = C.narrator("sq")
    C.put(efe, f0, LEVER_NARRATOR, toward=(-3.5, 10.5, 1.3))   # still at the lever (as in sq09)
    steve.look_at(f0, _head_dir(steve, f0, 12.0, -6.0), ease=0)
    steve.idle(f0, f1 + 1, seed=2)                       # fix pass: the arm bob and the hips' shift go on after he
    steve.look_at(f0 + 1, _head_dir(steve, f0 + 1, 12.0, -6.0), ease=1)    # stops (the walk takes the rest); his
    steve.walk(f0, [a, e], ramp=(False, True))           # head held (this drops the idle's head glances)
    away = C.at(s, "cheating") - 3                       # his head turns away, nose up, to his left (into the sun):
    steve.look_at(away, _head_dir(steve, away + 6, 60.0, 16.0), ease=6)    # the face at an angle, not a blank side
    efe.look_at(f0, steve, ease=0)
    efe.idle(f0, f1 + 1, seed=4)                         # fix pass: arm bob, weight shift (the track drops its head
    efe.track(f0 + 1, f1, steve, step=3, ease=4)          # keys)
    st.use(s, steve, efe)
    C.cam(s, None, focus=steve.head, **SQ10_CAM)
    st.hero(s, "steve", steve)
    C.lights(s, "gold", near=(-4.0, 6.0, 1.0), radius=10.0)
