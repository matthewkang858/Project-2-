"""The Hello, sequence DOOR NIGHT: the front of the child's house at night. Beats 2, 18, 19 (shots dn02_fight,
dn18_knock, dn19_beside), sky "night". One function per shot; the contract is in films/hello_common.py (tags
"dn...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACE (house_a's west front, seen from the plaza; hello_common's docstring has it block by block)
  door cell (10, -8), one oak step at (9, -8) (high half x 9.5..10 at z 1.0), wall torches at (9, -7, 2) and
  (9, -9, 2): flames at (9.71, -6.5, 2.89) and (9.71, -8.5, 2.89), level with a zombie's head, one block either
  side of it (tangents). North of the door one block of wall and the corner log (the corner is at (10, -5));
  south of it the wall runs on for six blocks, with the one-pane window at (10, -11, 2).
  C.door = the door prop; C.door_torches = its two lights (already one light per torch).
  C.P("step") = where the zombie stands; C.P("watch_door") = (8.9, -5.4): the watcher, two blocks along the wall
  from the zombie, at the corner of the house, facing HC.WATCH_YAW (toward the door). C.watcher(s, "dn") puts him
  there. He stands on exactly this spot, facing exactly this way, in dg15_c and dg20 to dg22.
THE CAMERA of beats 2 and 18 is CAMS["door_front"], exactly, in both (since the lead's pass: 40 mm from (4.0,
  -11.2, 0.75) aimed at (10.0, -7.2, 1.9), on the side of the door's free edge: the cracks and the shudder show past
  the zombie; straight on, the zombie hides them: engine/breaking.py, "THE ZOMBIE HIDES THE CRACKS"; a band of the
  starry sky over the roof). Frame left = north. Beat 19 cuts to CAMS["beside"] (from the north-west, raised to z 1.9
  looking down at z 1.5 since the lead's pass: both backs): see dn19_beside.
THE LIGHT (the lead's pass): the sky "night" has the moon in the NORTH-EAST, behind the house (azimuth 35): the
  front is in its shadow and the two door torches light the door; C.lights(s, "night_door") = every torch at the
  look-dev night level 1.3, the door torches at it too (they were x 2 as the key while the moon in the west lit the
  front head-on: the door read as a warm sunlit porch, luma 100-114; now 76-85, as the night interior). Do not raise
  the torches without tools/palette_check (lit cobblestone beside them is at the palette limit).
THE KNOCKING: engine.breaking.bang_on_door(zombie, C.door, f0, f1, **KNOCK, world=C.v, camera=s, glow=0.2),
  called in film order; dn19 continues dn18's with place=False and phase=r["phase"] (breaking notes). Particles
  need camera=s; at night crumbs need glow=0.2 to read. A swing must already be under way on the first frame of
  dn02 and dn18: _zombie_preroll places the zombie a few frames before the shot (it is in neither shot before:
  sq01, in17) and starts one swing there; bang_on_door then goes on with place=False and first= the next swing.
  Only the zombie (hidden outside its shots) is keyed before a shot; the door is keyed from the shot's first
  frame on. Blows: the door jolts 0.25 rad for a frame (shudder 8) and drops 3 crumbs. Swings every 16 frames
  (KNOCK) in dn02; since the lead's integration every 21 in dn18 (DN18_EVERY: blows on "knocked" and "sunrise", 21
  frames apart; it was 10.5 after the re-voice, three times the game's pace) and every 14 in dn19 (DN19_EVERY), the
  swing of 886 carried over the dn18 | dn19 cut (keep_pose).
THE FIGHT (dn02): Steve sprints in, turns to the zombie, one swing on "zombie"; undead.hurt gives the red flash
  and the legs' flail, _shove the travel (the game's knock-back under the eaves: no hop into them, off the step).
THE RE-VOICE (Dec 2: the client's narrator, am_adam x 1.35; films/hello.py THE VOICE IS COMMITTED): the film is
  1220 frames (was 1544) and the three shots are 51-100, 827-888, 889-940 (were 72-144, 1101-1192, 1193-1257). Every
  frame number in this file is the new film's unless it says "before the re-voice". Re-timed: Steve's run tied to
  his blow (STEVE_RUN), dn02's pre-roll and cracks (DN02_LEAD / DN02_PHASE), his look-after / face-out / head turn
  on the new words, dn18's cadence and crack reset (DN18_EVERY / DN18_LEAD / DN18_RESET), dn19's cadence (DN19_EVERY)
  and its cut keeping the zombie's swing. Unchanged: the cameras, the light, the places, the knock-back, the look.

    $BPY -m tools.hello_door_night_probe dn02_fight 51-100:2      per-frame heads in the frame, crack stage, door
    $BPY -m tools.hello_door_night_revoice dn19_beside 889-940:2 --arms [--set NAME=VALUE]    the same, plus the
                                       zombie's arms against his head, with this file's constants changed in memory
"""
import math

from engine import breaking, undead
from films import hello_common as HC

KNOCK = dict(attempt=44, every=16, half="both", along=-0.3, shudder=8, crumbs=3)   # the staging that reads (breaking
#                                                       notes), plus a few wood crumbs per blow (story: "wood crumbs")
DN02_LEAD = 3          # beat 2: the zombie's pre-rolled swing starts 3 frames before the shot (48: under way on 51,
#                        its blow on 53 "He"); the next swing would be due on 64, Steve's blow: none before it, so
#                        the zombie is between two swings, arms raised, when it is hit (re-voice: with 4 its next
#                        swing started on 63, one frame before the hit)
DN02_PHASE = 0.45      # beat 2: cracks at stage 4 on the first frame (51), 5 / 6 / 7 from 54 / 58 / 62: stage 7 when
#                        Steve's blow ends the attempt on 64 (as before the re-voice, in 13 frames instead of 22)
DN02_HANDHELD = 0.02   # the sway on door_front, beats 2 AND 18 (C.cam's default 0.008 is sub-pixel 7 blocks from the
#                        door: before the re-voice, once dn02's zombie was gone, two holds changed by 0.1-0.25 grey
#                        levels a frame, a paused picture; review of the whole-film preview. dn18 kept the default
#                        until the last review: between its blows the zombie holds its raised arms and its six 7-8
#                        frame pauses changed by 0.15-0.3 a frame, the same stillness. Re-voiced: dn02's holds 71-77,
#                        85-90, 96-100 change by 0.23-0.93 a frame, dn18's last frames 0.38-1.2, preview 270x480_6spp)
DN18_EVERY = 21        # THE LEAD (integration, Dec 2): 21, blows 828 / 849 "knocked" / 870 "sunrise" / 891 (10.5 = three times the game's pace, ~31 frames). Was 10.5: "knocked" and "sunrise"
#                        are 21 frames apart in the new voice: blows every 16 cannot land on both, every 10.5 lands
#                        on both and keeps the shot's six blows over the line (it had six in 3.83 s, at 16)
DN18_LEAD = 4          # beat 18: the pre-rolled swing starts 4 frames before the shot (823): its blow lands on 828,
#                        then (every 21) 849 ("knocked" 849) and 870 ("sunrise" 870); the swing of 886 straddles the
#                        cut and lands in beat 19 on 891 ("He"; dn19 keeps the pose on its cut). (At 10.5, before the
#                        lead's integration: 828, 839, 849, 859, 870, 881.)
DN18_RESET = 1         # beat 18: the cracks reset this many frames after "until" (866-867: stage 9 from 862 on
#                        "until" 865, stage 0 from 868, and the blow on "sunrise" 870 starts the new attempt: reset,
#                        two frames, blow, as before the re-voice; a reset ON a blow reads as the blow mending the
#                        door). The phase is computed from it (bang_on_door's attempt of KNOCK): stage 1 on the first
#                        frame (827), the whole climb to 9 in view
DN19_EVERY = 14        # beat 19: after the swing carried over the cut (blow 891), a swing every 14 frames: blows on
#                        905 ("it"), 919 (the end of "watched") and 933 in the silent hold, seven frames before the
#                        cut; the cracks' reset (912-913, from beat 18's phase) falls between two blows. With 10.5 a
#                        blow fell ON the reset (912), with 16 one fell on 939, a frame before the cut
STEVE_FROM = (8.3, -11.7)      # beat 2: Steve's run starts beyond the right edge of door_front
STEVE_TO = (8.75, -8.4)        # ... and ends here, 1.5 blocks south-west of the zombie: turned to it (north-east)
#                                his sword arm is on the lens's side (from fight_to, facing north, it was behind him)
STEVE_RUN = 21         # ... starting this many frames before his blow (pre-roll from 43: steve_iron_dn is in no shot
#                        before), at sprint speed, sliding to a halt. It was the absolute frame 68 (STEVE_GO), which
#                        after the re-voice put the blow (64) before his arrival: tied to the blow now
KNOCKBACK = 1.75       # the knock-back of Steve's blow: a sprint hit's (the game's hurt knock-back 0.4, then the
#                        sprint's extra level 0.5 on half of it: 0.2 + 0.5 = 0.7 = 1.75 x 0.4). With the lead's
#                        door_front its head is at the left edge 5 frames after the blow (69) and its whole body out
#                        of the frame 9 frames after it (73); at rest 18 after it (82)
DN19_ALONG = 0.5       # dn19: on the cut the zombie moves this far along the door toward its free edge (to y -7.7,
#                        still on the step and in front of the door, 0.2 from PLACES "step") ...
DN19_TURN = 0.45       # ... and turns its body this far (26 deg) away from him: from CAMS "beside" its forearm no
#                        longer comes down on his crown, and the cracked door shows between their two backs
BESIDE_RAISED_Z = 1.5  # dn19: once CAMS "beside" stands this high (asked of the lead: z 1.9, target z 1.5) the fist
#                        clears his head and the focus racks to the zombie on "watched"; below it, focus stays on him
OUT = (5.5, -7.6)      # beat 2: where Steve looks out over the plaza once the zombie is gone (29 deg off the lens)
LOOK_LEFT = (6.0, -5.0, 1.6)   # ... and the small head turn to the left (north, where the zombie went)


EAVES_Z = 3.0          # the underside of house_a's eaves (oak stairs at x 9, z 3, y -11..-5) above the step
STEP_EDGE = -7.0       # the step's north edge (cell (9, -8)): the zombie is on it while any of its 0.6 is south of it
HOLD = 1               # _shove: the hit zombie stays put for one frame before it flies (the client interpolates a
#                        mob's position over 3 ticks, so it lingers about a tick in the hurt colour): the blow's frame
#                        is a sharp red zombie on the step, not a smear (motion blur opens at the frame for half a frame)
SWING_LEAD = 2         # dn02: Steve's swing starts 2 frames before the blow, so his arm is up (highest 2.4 frames in)
#                        on the flash frame: the client starts the swing on the click, the hurt arrives a tick later


def _shove(C, z, frame, k):
    """The knock-back of Steve's blow as the game plays it HERE: straight north along the wall (his blow comes
    from the south; the wall stops any push into it), with a ceiling. undead.hurt's hop (0.96 up) would put the
    zombie's head 0.9 block into the eaves above the step (their underside is 1.05 above its head), so this
    replaces its travel keys with the same LivingEntity physics (knockback speed 0.4 x k, vertical min(0.4, ...),
    then per tick: move, gravity 0.08, drag 0.98 / 0.91 in the air, 0.546 on the ground) with two collisions:
    the eaves (the head stops under them) and the step (it drops to the grass once it is off it). The red flash
    and the legs' flail stay undead.hurt's. Returns the frame it is at rest."""
    from engine import characters as ch
    p0 = z.pos_at(frame)
    height = undead.ZOMBIE_SIZE[1]
    vh = undead.KNOCKBACK * float(k)
    vy = min(0.4, undead.REST_VY / 2.0 + vh)
    d, h, ground = 0.0, p0.z, True
    track = []
    for _ in range(60):
        d += vh
        y = p0.y + d
        floor = p0.z if y - 0.3 < STEP_EDGE else C.stand((p0.x, y))[2]
        h_new = h + vy
        if y - 0.3 < -4.0 and h_new + height > EAVES_Z:        # under the eaves: the head stops there
            h_new, vy = EAVES_Z - height, 0.0
        ground = h_new <= floor + 1e-6
        if ground:
            h_new, vy = floor, 0.0
        h = h_new
        track.append((y, h))
        vy = (vy - undead.GRAVITY) * undead.AIR_DRAG_Y
        vh *= undead.GROUND_DRAG if ground else undead.AIR_DRAG
        if ground and vh < 0.003:
            break
    for i, values in ((1, [y for y, _h in track]), (2, [h for _y, h in track])):
        keys = ([(frame, None, "LINEAR"), (frame + HOLD, (p0.y, p0.z)[i - 1], "LINEAR")]
                + [(frame + HOLD + (n + 1) * undead.TICK, v, "LINEAR") for n, v in enumerate(values)])
        ch._segment(z.root, "location", i, keys, "LINEAR")
    return int(math.ceil(frame + HOLD + len(track) * undead.TICK))


def _zombie_preroll(C, z, f0, lead):
    """The zombie already on the step and in mid-swing on frame f0 (pre-roll: it must be in no shot before):
    placed on bang_on_door's own stand point a little before f0, arms raised, one swing started `lead` frames
    before f0; its blow lands just after f0 and shudders the door (breaking.shudder; the wood crumbs of this one
    blow are not drawn). Only the zombie is keyed before f0 (hidden there by st.use); the door is keyed from f0
    on. The knocking of the shot then goes on with first = (its swing interval) - lead. Returns the stand point."""
    k = f0 - lead
    stand, yaw = breaking.stand_point(C.door, along=KNOCK["along"], world=C.v, frame=k - 2)
    z.place(k - 2, stand, yaw)
    z.aggro(k - 2, True, ease=0)
    z.attack(k)
    breaking.shudder(C.door, int(round(k + breaking.HIT_DELAY)), KNOCK["shudder"])
    return stand


def dn02_fight(st, s, C, nar):
    """BEAT 2  "He fought every zombie that knocked on our door."   frames 51-100 (50 f, 2.08 s), sky night.
    Words: He 53, fought 55, every 59, zombie 64, that 73, knocked 77, on 83, our 85, door 87 (sounding to 94).
    (Before the re-voice: 72-144, 3.04 s; He 74, fought 76, every 85, zombie 94, that 108, knocked 113, door 128.)

    STORY: Night. Low from the plaza, a tight vertical frame on the child's oak door with about one block of wall
    either side, the two wall torches beside the door as the key light. A zombie on the step hits the door with
    both arms out. Steve steps in from the right and swings once: the zombie flashes red and is knocked back out
    of frame to the left. Steve ends planted in front of the door, sword up. No kill is shown. This exact framing
    returns in beat 18. About 3 seconds (2.08 s since the re-voice).
    Cast: Steve (iron chestplate, leggings, boots, no helmet, iron sword), zombie. Effects: one sword swing, red
    hurt flash and one knock-back, oak door, two wall torches as key light.

    MUST BE SEEN, ON WHICH WORD
      from frame 51   the zombie is already knocking (a swing under way on the first frame, the door shuddering)
      "fought" 55 .. "every" 59    Steve comes into frame from the right (the south), already at speed on frame 51
                      (pre-roll: C.actor("steve_iron", "dn") is in no shot before)
      "zombie" 64     the swing lands: steve.attack(frame), undead.hurt(zombie, frame, attacker=steve): red flash
                      (12 frames) and the knock-back away from Steve, i.e. NORTH along the wall = out of frame
                      LEFT. End the knocking (bang_on_door's frame_end) on the blow.
      "knocked" 77 .. 100    Steve planted square in front of the door, sword in hand, the zombie gone; a small
                      head turn after it to the left keeps him alive; the last 3 frames before the cut hold
    SHARED: CAMS["door_front"] unchanged (beat 18 must match it frame for frame in framing); PLACES "step".
      Cast: C.actor("zombie", "dn"), C.actor("steve_iron", "dn").
    NEIGHBOURS: before, sq01_guard (golden square, Steve and the child at the bell); after, in03_bed (Steve asleep
      in the red bed). Hard cuts both sides; nothing of this shot continues.
    RISKS (story): with no kill shown the fight must read from ONE swing: the red flash, a knock-back that carries
      the zombie fully out of frame, and Steve ending square in front of the door. Watch the two wall torches at
      head height for tangents with the zombie's and Steve's heads. A zombie has 20 health: it must not die. The
      zombie leaving frame left rhymes with the watcher being found on the left in beat 19.

    WHAT IT DOES NOW (re-timed for the new voice: the same action, 13 frames from the cut to the blow instead of 22)
      46-51   pre-roll (_zombie_preroll, DN02_LEAD 3): the zombie on the step, arms raised, a swing started on 48:
              under way on 51, its blow lands on 53 ("He": the door jolts). bang_on_door from 51 to the blow: no
              further swing (the next would be due on 64, the blow itself), so the zombie stands between two swings,
              arms raised, when it is hit; cracks (DN02_PHASE 0.45) stage 4 on 51, 5 on 54, 6 on 58, 7 on 62 (as
              before: climbing to 7 when the blow ends the attempt); cleared on 64 when the zombie is knocked off.
      43-66   Steve (pre-roll, STEVE_RUN 21: the run starts 21 frames before his blow, on 43; it was the absolute
              frame 68, which after the re-voice had the zombie flash and fly before he arrived) sprints from
              STEVE_FROM (8.3, -11.7) to STEVE_TO (8.75, -8.4) and slides to a halt: his front arm at the right edge
              on the cut (51), his head coming in on 51-54, fully in on "fought" 55, practically still from 60.
      58-63   he turns his body to the zombie (north-east): his sword arm on the lens's side. His swing starts on
              62 (SWING_LEAD 2: the game starts the swing on the click, the hurt comes a tick later): on 64 the arm
              is up and the sword stands above his right shoulder.
      64      "zombie": undead.hurt (red flash 64-75, legs flail). The travel is _shove: the zombie holds on the
              step for one frame (HOLD: 64 is a sharp, red zombie with its arms up, on the word), then goes north
              along the wall at a sprint hit's knock-back (KNOCKBACK 1.75, the game's value), stopped under the
              eaves, dropping off the step: a smear on 65-67, its head at the left edge on 69, its whole body out
              of the frame from 73, at rest on the grass past the house's corner from 82, never seen again. No death.
      71-76   his swing over (71), his head follows it to the left (track, to the frame before "knocked"); 77
              ("knocked") .. 85 he turns to face out over the plaza (OUT, ease 8, was 10): planted before the door,
              the iron sword in his right hand at the frame's left; his face (the player's blue eyes: the end of the
              film asks about them) held 85-89; 89 ("door" + 2, as before) .. 96 a small head turn to the left (ease
              7, was 10: with 10 it ended on 99, one frame before the cut); held 97-100.
      camera  door_front exactly, handheld DN02_HANDHELD 0.02; focus on the door, racked to Steve's head from
              "that" - 1 (72, 0.5 s). dn18 has door_front with the same handheld.
      light   the lead's pass: the moon behind the house (SKIES "night", azimuth 35), the door torches at the night
              level (LIGHTS "night_door"), the 40 mm door_front with the starry sky over the roof.
    MEASURED (re-voice; tools/hello_door_night_revoice and _probe on the new frames; stills
      out/test/hello_dnrv_dn02_fight_<51|55|60|64|77|87|95|98>[_zones].png at 540x960 / 16; preview 270x480_6spp
      51-100 looked at frame by frame): the zombie's head x 35-55 %, y 31-42 % until the blow; Steve's head x
      97-126 % on 51 (his arm at the right edge), 66-91 % on "fought" 55, 50-75 % from 59, x 50-72 %, y 45-56 % from
      the blow to the end (156 deg off the lens on the blow: his back; 44 deg faced out 85-89, 81 after the head
      turn). The zombie's head x -5..13 % on 69, its body out of the frame from 73. palette_check dn02@60: stone G/R
      0.96, planks s 0.30, zombie x 35-53 %, Steve x 51-73 %, both 100 % in the safe area. Mean luma 81-85. The
      sword he holds once he faces out lies in the caption band (y 64-70 %), as before (the lead accepted it).
      Frame-to-frame change in the holds 71-77 / 85-90 / 96-100: 0.65-0.93 / 0.23-0.44 / 0.35-0.40 grey levels.
    """
    f0, f1 = s.frame_start, s.frame_end
    z = C.actor("zombie", "dn")
    steve = C.actor("steve_iron", "dn")
    blow = C.at(s, "zombie")                                   # 64: the sword lands on the word
    stand = _zombie_preroll(C, z, f0, DN02_LEAD)               # (pre-roll: zombie_dn is in no shot before)
    r = breaking.bang_on_door(z, C.door, f0, blow, place=False, first=KNOCK["every"] - DN02_LEAD, phase=DN02_PHASE,
                              world=C.v, camera=s, glow=0.2, **KNOCK)
    # Steve: pre-rolled (steve_iron_dn is in no shot before), sprinting in from beyond the right edge
    start, end = C.stand(STEVE_FROM), C.stand(STEVE_TO)
    go = blow - STEVE_RUN                                      # 43: tied to the blow (re-voice)
    steve.place(go - 2, start, HC.yaw_to(start, end))
    e = steve.walk(go, [start, end], sprint=True, ramp=(False, True))
    steve.face(blow - 6, z, ease=5)                            # squares up to it: his sword side to the lens
    done = steve.attack(blow - SWING_LEAD)                     # arm up on the flash frame (64), not 2 frames later
    undead.hurt(z, blow, attacker=(stand[0], stand[1] - 1.3, stand[2]), knockback=KNOCKBACK)
    rest = _shove(C, z, blow, KNOCKBACK)
    knocked = C.at(s, "knocked")
    steve.track(done, knocked - 1, z, step=3, ease=3)          # looks after it once his swing is over (the swing
    #                                                            keys his head too, fx.arm_swings): 71-76
    out = steve.face(knocked, OUT, ease=8)                     # planted before the door, facing out, sword in hand
    #                                                            (77-85: his face, the player's blue eyes, held
    turn = C.at(s, "door") + 2                                 # 85-89, as 123-130 before the re-voice), then
    look = steve.look_at(turn, LOOK_LEFT, ease=7)             # a small turn of the head after it, to the left,
    #                                                            over by 96: the last 3 frames before the cut hold
    C.memo.setdefault("dn_log", []).append(           # (printed by tools/hello_door_night_probe)
        "dn02 steve walk %d-%d, swing %d-%d, blow %d, zombie at rest %d, track %d-%d, faced out %d-%d, head turn "
        "%d-%d; knocks %s hits %s stages %s" % (
            go, e, blow - SWING_LEAD, done, blow, rest, done, knocked - 1, knocked, out, turn, look,
            r["knocks"], r["hits"], r["stages"]))
    st.use(s, z, steve)
    C.cam(s, "door_front", focus=C.P("door"), handheld=DN02_HANDHELD)
    s.focus(steve.head, at_s=(C.at(s, "that") - 1) / 24.0, rack_s=0.5)
    st.hero(s, "zombie", z)
    st.hero(s, "steve", steve)
    C.lights(s, "night_door", near="door", radius=24.0)


def dn18_knock(st, s, C, nar):
    """BEAT 18  "Last night a zombie knocked on our door until sunrise."   frames 827-888 (62 f, 2.58 s), sky night.
    Words: Last 829, night 833, a 839, zombie 841, knocked 849, on 856, our 857, door 860, until 865, sunrise 870
    (sounding to 883). (Before the re-voice: 1101-1192, 3.83 s; knocked 1138, door 1153, until 1162, sunrise 1170.)

    STORY: The exact framing of beat 2. A zombie stands on the step hitting the oak door, the door shudders with
    each blow, and the break cracks climb and reset without ever finishing. The right side of the frame, where
    Steve stepped in, stays empty for the whole line. About 3.2 seconds (2.58 s since the re-voice).
    Cast: zombie. Effects: zombie arm swings on the door, door shudder, crack overlay on the door that never
    completes, two wall torches as key light.

    MUST BE SEEN, ON WHICH WORD
      frame 827       a swing already under way; cracks already part of the way up (start with phase > 0)
      "knocked" 849   a blow lands on or within two frames of the word (hits = swing frame + about 5)
      "until" 865 .. "sunrise" 870    the cracks reach their last stage and RESET to a clean door: it holds
      the whole shot  the right third of the frame EMPTY (nobody comes): the same frame as beat 2, where Steve
                      came in there. The camera is CAMS["door_front"], unchanged: only the handheld lives.
    SHARED: CAMS["door_front"]; the knocking continues into dn19_beside: leave the bang_on_door result in
      C.memo["dn_bang"] (the stub does). The same zombie instance as beat 2 is fine (not a consecutive shot).
    NEIGHBOURS: before, in17_window (inside, the child at the west window, him out on the plaza); after,
      dn19_beside: the zombie, the cracks and the rhythm carry over the cut.
    RISKS (story): knocking has to read with the sound off, and a pedant knows a Hard-mode zombie breaks the door.
      Fallback: exaggerated arm swings (every=16), wood crumbs on each hit (crumbs=, glow=0.2), cracks that climb
      and visibly reset so it is clear this door holds. Keep the empty right side wide enough that Steve's absence
      is felt against beat 2. The watcher is NOT in this shot (not in st.use): dn19 reveals him.

    WHAT IT DOES NOW (re-timed for the new voice)
      821-826  pre-roll (_zombie_preroll, DN18_LEAD 4; zombie_dn is not in in17): the zombie placed on the step,
              arms raised, a swing started on 823: it is under way on 827 and lands on 828 (the door jolts).
      827-888  bang_on_door(place=False, every DN18_EVERY 21, first 17): swings 844, 865, 886; blows (jolt 0.25
              rad + 3 crumbs) 849 ("knocked") and 870 ("sunrise"): with the pre-roll's 828 three blows in the
              shot, one every 0.875 s, the arms held up between them (the lead's integration: the re-voice's 10.5,
              six blows, was three times the game's pace and read as frantic punching; "knocked" and "sunrise" are
              21 frames apart, so 21 lands on both). The swing of 886 is under way on the cut and lands in dn19
              (891). (Probe tools.hello_door_night_revoice, Dec 2 final pass: knocks [844, 865, 886], hits [849,
              870], reset 866.) Cracks (the phase computed from
              DN18_RESET: the reset on "until" + 1): stage 1 on 827, climbing 2 / 3 / ... from 831 / 835 / ..., 9
              from 862 (on "until" 865), reset 866-867 (between the blows of 859 and 870), stage 0 from 868: the
              blow on "sunrise" (870) starts the next attempt on a clean door; stage 4 from 886 (at the cut). The
              rhythm and the cracks go on in dn19 (C.memo["dn_bang"]).
      camera  door_front exactly as dn02, with dn02's handheld DN02_HANDHELD 0.02 (since the last review of the
              whole-film preview: with C.cam's default 0.008 the zombie's pauses between blows were a paused
              picture), focus on the door. Nobody else: the right third (the cobblestone wall and the south torch,
              where Steve came in) stays empty. The lead's pass: the 40 mm door_front with the starry sky over the
              roof, the moon behind the house, door torches x 1.
    MEASURED (re-voice: tools/hello_door_night_revoice on the new frames; stills out/test/hello_dnrv_dn18_knock_
      <849|864|868|870>[_zones].png at 540x960 / 16: the blow on "knocked" with cracks at 6, stage 9 on 864, the
      fresh stage 0 on 868, the "sunrise" blow on it; preview 270x480_6spp 827-888 looked at frame by frame): the
      framing as before the re-voice (the zombie well inside, the right third empty); palette_check dn18@850:
      stone G/R 0.97, planks s 0.29, zombie x 37-55 %, y 32-40 %, 100 % inside the safe area; mean luma 82. With
      blows every 10.5 frames the zombie held its raised arms 3 frames between swings (it held 8-9 at 16); the
      last frames 882-888 changed by 0.38-1.2 grey levels a frame (preview); the cut 888|889 to dn19 by 22.8 (was
      23.3). At 21 (the lead's integration, preview 270x480_6spp re-rendered): the holds between blows change by
      0.27 grey levels a frame or more (handheld and the arms), not a paused picture. The wood crumbs are as small
      and faint as before (glow 0.2): the jolt and the arms carry each blow.
    """
    f0, f1 = s.frame_start, s.frame_end
    z = C.actor("zombie", "dn")
    _zombie_preroll(C, z, f0, DN18_LEAD)                       # (pre-roll: zombie_dn is not in in17_window)
    # the cracks: the attempt's 2-frame reset on "until" + DN18_RESET (866), whatever the cut: the phase on f0
    knock = dict(KNOCK, every=DN18_EVERY)
    reset = C.at(s, "until") + DN18_RESET
    attempt, cycle = float(KNOCK["attempt"]), float(KNOCK["attempt"]) + 2      # (bang_on_door's pause=2)
    c0 = (attempt + 0.4 - (reset - f0)) % cycle                # 0.4: clear of a stage boundary
    assert c0 < attempt, "dn18: the shot would open inside a reset"
    r = breaking.bang_on_door(z, C.door, f0, f1 + 1, place=False, first=DN18_EVERY - DN18_LEAD,
                              phase=c0 / attempt, world=C.v, camera=s, glow=0.2, **knock)
    C.memo["dn_bang"] = r
    C.memo.setdefault("dn_log", []).append("dn18 knocks %s hits %s stages %s resets %s phase out %.3f next %.1f" % (
        r["knocks"], r["hits"], r["stages"], r["resets"], r["phase"], r["next_knock"]))
    st.use(s, z)
    C.cam(s, "door_front", focus=C.P("door"), handheld=DN02_HANDHELD)    # as dn02: never a paused picture
    st.hero(s, "zombie", z)
    C.lights(s, "night_door", near="door", radius=24.0)


def dn19_beside(st, s, C, nar):
    """BEAT 19  "He stood beside it and watched."   frames 889-940 (52 f, 2.17 s), sky night.
    Words: He 891, stood 893, beside 897, it 905, and 907, watched 909 (sounding to 919). The pause after it is 1.0
    s: from about frame 920 the picture holds in silence. (Before the re-voice: 1193-1257, 2.71 s; stood 1198,
    beside 1205, it 1216, watched 1222.)

    STORY: The camera drifts about a block and a half to the left, off the zombie. He was standing just outside
    the frame the whole time, two blocks along the wall from the zombie, seen from behind, facing the door. The
    zombie keeps hitting the door and never turns toward him. Torch light on the wall in front of them, their two
    backs to us. About 2.5 seconds (2.17 s since the re-voice).
    Cast: the watcher (from behind), zombie. Effects: slow drift left to reveal him, zombie arm swings continue,
    zombie never targets him.

    THE STAGING (decided on stills): he faces the door (HC.WATCH_YAW; he must, for the two-shot of beats 4 and 22),
      so from the plaza camera of beat 18 (south-west) he would be seen from the front. This shot therefore takes
      the story's own fallback ("cut to a wider shot ... with both of them from behind"): there is a cut anyway
      (dn18 -> dn19 on the sentence), and CAMS["beside"] looks at the door from the north-west, the zombie centred
      and him just outside the left edge; the camera drifts a block and a half to the left and he comes in.
    MUST BE SEEN, ON WHICH WORD
      frame 889       the zombie at the door, knocking (the rhythm and cracks of dn18 continue), the drift begun
      "stood" 893 .. "beside" 897     his shoulder and back come into frame from the left
      "watched" 909   both backs in frame: he, dead still, facing the door; the zombie still swinging
      920 .. 940      hold: the only things that move are the zombie's arms and the door
    HIS FACE IS NEVER SEEN: from behind only (the plain "watcher" skin, about 15 to 40 degrees off his back). He
      does not move at all: placed once, no idle (C.actor("watcher", ...) is built dead still).
    SHARED: PLACES "watch_door" + HC.WATCH_YAW (C.watcher(s, "dn")), CAMS "beside". The knocking:
      bang_on_door(..., place=False, phase=C.memo["dn_bang"]["phase"]).
    NEIGHBOURS: before, dn18_knock; after, dg20_walkup: the same door in golden morning, a piece of rotten flesh
      where the zombie stood, he on the same spot, facing the same way.
    RISKS (story): the reveal needs him just outside the frame; the north torch flame (9.71, -6.5, 2.89) is above
      and right of his head from this side: check for a tangent. The mirror image is not available (south of the
      door he would stand at the child's window).
    SCOUTED (before the re-voice: out/test/hello_scout_night_dn19_beside_1196.png, _1250.png): the reveal works,
      but at the end he was too large and the zombie's head sat right above his: the lead raised CAMS "beside".

    WHAT IT DOES NOW (re-timed for the new voice)
      him     C.watcher(s, "dn"): on watch_door facing WATCH_YAW, placed once on 889, nothing keyed: dead still.
      zombie  on the cut (889) it is re-placed DN19_ALONG 0.5 along the door toward its free edge, (9.7, -7.2) ->
              (9.7, -7.7): still on the step and in front of the door, 0.2 from PLACES "step"; and its body turned
              DN19_TURN 0.45 rad (26 deg) away from him, so its arms point away from the lens. A cheat across a
              70-degree change of camera: dn18's transform holds through its last frame, the jump is after it.
              Since the re-voice the place keeps the pose (keep_pose): dn18's swing of 886 goes on over the cut
              (the arms mid-chop on 889) and lands on 891 ("He"). bang_on_door(place=False, phase from dn18, every
              DN19_EVERY 14 after that swing): swings 900, 914, 928; blows 891, 905 ("it"), 919 (the end of
              "watched"), 933 (in the silent hold, seven frames before the cut). Cracks stage 4 on 889 (as on 888),
              9 from 908, reset 912-913 (between the blows of 905 and 919), climbing from 914 to stage 6 on 940. It
              never turns to him. (Every 10.5 as in dn18 put a blow ON the reset, 912; every 16 one on 939.)
      camera  CAMS "beside", RAISED by the lead (z 1.9 looking down at z 1.5, start (4.8, -4.05)), unchanged: its
              drift of 2.24 blocks with ease_out (at speed on 889) now takes 52 frames (65 before the re-voice),
              about a quarter faster: his head moves about 2.5 % of the frame width a frame at the start (2 % before);
              focus on his back, racked to the zombie on "watched" - 1 (908, 0.6 s, to 922: CAMS "beside" z >=
              BESIDE_RAISED_Z): the thing he watches is sharp, and the fist ends clear above his head on every blow.
    MEASURED (re-voice: tools/hello_door_night_revoice --arms on the new frames; stills out/test/hello_dnrv_
      dn19_beside_<889|897|905|909|919|933>[_zones].png at 540x960 / 16; preview 270x480_6spp 889-940 looked at frame
      by frame): his body is out of the frame on the cut (889: head x -54..-13 %), his shoulder comes in at the left
      edge from 891-892; head x -44..-3 % on "stood" 893, -34..7 % on "beside" 897 (hair and shoulder in), -17..22 %
      on "it" 905, -10..28 % on "watched" 909 (still cut by the left edge: the drift is arriving, as on 1222 before),
      fully in from about 916 (4..41 % on 920), 15..49 % (y 42-59 %) on 940. The zombie's head x 34-57 % on the
      cut, 50-79 %, y 15-28 % from "watched". On the blows 891 / 905 / 919 / 933 the lowest point of the zombie's
      arms is 4.6-5.6 % of the frame height above the top of his head (his head nearer the lens). palette_check
      dn19@909: stone G/R 0.96, planks s 0.34, his shirt hue 181, trousers min channel 31, zombie 100 % / him 68 %
      inside the safe area (his head at the left edge on "watched"; 75 % on 1222 before the re-voice: the ease_out
      is less far along on the word). Mean luma 76-77. The hold's last frames 934-940 change by 0.33-1.54 grey
      levels a frame (preview).
    """
    f0, f1 = s.frame_start, s.frame_end
    z = C.actor("zombie", "dn")
    him = C.watcher(s, "dn")                   # on watch_door, facing HC.WATCH_YAW, dead still (st.use done)
    p, yaw = z.pos_at(f0), z.yaw_at(f0)        # on the cut: along the door to its free edge, its body turned away
    z.place(f0, (p[0], p[1] - DN19_ALONG, p[2]), yaw - DN19_TURN, keep_pose=True)   # from him; keep_pose: the swing
    z.aggro(f0, True, ease=0)                  #   dn18 started on 886 goes on over the cut and lands here (891)
    r = C.memo.get("dn_bang", {})
    knocks = r.get("knocks") or [f0 - DN19_EVERY]
    r2 = breaking.bang_on_door(z, C.door, f0, f1 + 1, phase=r.get("phase", 0.0), place=False, world=C.v, camera=s,
                               glow=0.2, **dict(KNOCK, every=DN19_EVERY, first=knocks[-1] + DN19_EVERY - f0))
    C.memo.setdefault("dn_log", []).append("dn19 knocks %s hits %s stages %s resets %s" % (
        r2["knocks"], r2["hits"], r2["stages"], r2["resets"]))
    st.use(s, z)
    w = C.P("watch_door")
    C.cam(s, "beside", focus=(w[0], w[1], 1.5))     # on his back (without the raised camera no rack to the zombie:
    #   its fist met the top-right corner of his head on two blows; kept soft behind his sharp head it reads as
    #   behind him, sharp it would read as a blow on him; the raised camera is the lead's)
    if HC.CAMS["beside"]["pos"][2] >= BESIDE_RAISED_Z:     # the raised camera asked of the lead: the fist ends
        s.focus(z.head, at_s=(C.at(s, "watched") - 1) / 24.0, rack_s=0.6)    # clear of his head: the thing he
    #                                                          watches is sharp on "watched" (the motion review)
    st.hero(s, "zombie", z)
    st.hero(s, "watcher", him)
    C.lights(s, "night_door", near="door", radius=24.0)
