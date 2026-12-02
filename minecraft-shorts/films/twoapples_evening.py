"""Two Apples, sequence EVENING: dad's bedroom at dusk and the stairwell down to the hall. Beats 4, 5 and 6 (shots
ev04_bed, ev05_stop, ev06_stairs), sky "dusk". One function per shot; the contract is in films/twoapples_common.py
(tags "ev...", C.actor, C.cam, C.lights, st.use / st.hero).

THE PLACES (films/twoapples_set.py "DAD'S HOUSE" and "THE STAIRWELL"):
  DAD'S HOUSE = house_a (the roomiest vanilla house). Its bed wing x 15..19, y -13..-9 (floor z 1): dad's bed
  house_a_bed_2 dyed RED at (18..19, -10), pillow east; the white bed_1 south of it at y -12; the wall torch between
  the pillows (19, -11, 2) is the key; the window in the north wall right behind the red bed (17..18, -8, 2) and the
  gable pane over the bed wall (20, -11, 4) show the indigo dusk; the oak door (10, -8) at the far west end of the
  house (the lens side in ev05; never opened in this film). Anchors: ta_kid_bed_foot (18.5, -9.5, 1.56) facing west
  (on the red bed's foot, the mattress top), ta_kid_bed_door (the same spot, facing the door), house_a_center.
  THE STAIRWELL: ten stone stairs x 4..5 from y 0 down to y -9, stone walls turning to deepslate, wall torches at
  y -2, -3, -6, -9, the landing y -10 (deepslate bricks, floor F = -10). Path ug_down (with the steps' heights).
THE SKY: "dusk" (the window and the gable pane show the indigo; nothing else of the sky is seen).
LIGHT: ev04, ev05 C.lights(s, "room") + C.glow(s, "room_cool") (house_a's torches x 1.5, its own fill OFF: with it the
  room was a flat evenly lit box; the weak cool fill keeps the child's skin under the palette's 0.52); ev06
  C.lights(s, "stairs") (no village light, every underground torch at 1).
TAGS: child_ev (ev04, ev05: placed on each shot's first frame; ev04 may pre-roll it: in no shot before), child_ev6
  (ev06: pre-rolled, a twin: child_ev is in ev05). A new twin: any further "ev..." tag.
SHARED: none of the cameras (each is its shot's own; the stubs use the set's b04, b05, b06).
RE-VOICED (Dec 2: the client's narrator, am_adam x1.35; films/twoapples.py): ev04 0.72 x as long, ev05 0.76, ev06
  0.71. The frames / words line of each docstring is the new one; every frame number in a MEASURED section that does
  not say "on the new frames" is am_michael's (1568-frame film; tools/twoapples_revoice_retime prints old -> new).
  ev04 and ev06 were restaged in the re-voice (the plan review's findings; their docstrings).
"""
import math

from engine import underground as U
from films import twoapples_common as TC


def ev04_bed(st, s, C, nar):
    """BEAT 4  "That evening, I jumped on dad's bed."
    frames 162-207 (46 f, 1.92 s), sky dusk, the wall shut. Words: That 164, evening 167, I 174, jumped 177, on 184,
    dad's 187, bed 194. The last word is spoken until 200; after it 7 frames to the cut.

    STORY: Inside the house, one wall torch, indigo dusk in the window. The baby villager bounces up and down on the
    red bed, seen lengthwise from beside its foot. The pillow end is empty. Low camera, the bed fills the bottom third.
    Cast: Baby villager (narrator). Effects: red hero bed (the existing house bed), bounce animation, wall torch,
    window with dusk sky.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the child already in the air (the bounce pre-rolled: child_ev is in no shot before), the red
                      bed lengthwise with its EMPTY pillow, the indigo window
      "jumped"        a jump at its top, his head in the safe area (y 14-60 %)
      "dad's bed"     the empty pillow end readable (dad's)
    SHARED: none (the set's b04: low beyond the red bed's foot looking along it to the pillow, 22 mm f/2.6).
      Place: ta_kid_bed_foot. Cast: C.actor("child", "ev").
    NEIGHBOURS: before, sq03_push (the square at dusk, dad going down); after, ev05_stop (the same room, wider, he
      has stopped).
    NOTES (engine/underground.py bed_bounce): the game's JumpOnBed: jumps=6 = two jumps 36 frames apart with the bed's
      little bounces between; jumps=(6, 6) runs it twice (a film choice). He looks at the lens in the set's still:
      the director chooses (a jump that looks at the lens is a child playing to us; at the pillow it is dad's empty
      place).
    MEASURED (the set's still out/test/twoapples_set_b04_bed.png: the top of the first jump): head x 49 / y 24, the bed
      (red blanket, the empty pillow at its far end) fills the bottom third, the wall torch right of him, the gable
      pane with the indigo dusk top right (x 74 / y 24). Skin s 0.50 (it needed ROOM_COOL: 0.53 without it), stone
      G/R 0.93.
    THE STORY CHECK (plan review, am_michael frames): the bounce's tops were on 229 and 265, the child at the BOTTOM on
      "jumped" (251). FIXED IN THE STUB (re-voice, Dec 2): the bounce starts SECOND_TOP (43) frames before "jumped",
      so its second 1.25-block jump tops out on the word.
    MEASURED ON THE NEW FRAMES (tools/twoapples_probe, Dec 2): his eyes y 48 % on frame 1 (162: the bed's small bounce
      after the first jump), y 53 at rest, y 24 ON "jumped" (177, the top; head y 12-30 %), at rest again by "bed"
      (194); x 49 throughout, 0 degrees off the lens (he looks into it: the director's choice above), 56-59 px.
    STUB NOW: the set's staging, the bounce begun SECOND_TOP frames before "jumped". Hero: the child.
    """
    f0 = s.frame_start
    kid = C.actor("child", "ev")
    spot = C.A["ta_kid_bed_foot"]
    fb = C.at(s, "jumped") - SECOND_TOP            # the second jump's top ON "jumped" (the story check: the stub's
    #                                                tops missed the word, he was at the bottom on it)
    C.put(kid, fb, "ta_kid_bed_foot")
    U.bed_bounce(kid, fb, spot, jumps=6)
    cam = C.camera_spec("set:b04")
    kid.look_at(fb, cam["pos"], ease=0)
    st.use(s, kid)
    C.cam(s, "set:b04", focus=kid.head, handheld=0.006)
    st.hero(s, "child", kid)
    C.lights(s, "room")
    C.glow(s, "room_cool")


SECOND_TOP = 43        # ev04: U.bed_bounce(jumps=6) puts its two 1.25-block tops 7.2 and 43.2 frames after its start
#                        (its first ticks: _bed_ticks): started 43 frames before "jumped" (28 before the shot: child_ev
#                        is in no shot before) he is in the bed's small bounce on frame 1 and at the top on the word


def ev05_stop(st, s, C, nar):
    """BEAT 5  "Nobody told me to stop."
    frames 208-251 (44 f, 1.83 s), sky dusk, the wall shut. Words: Nobody 210, told 219, me 223, to 225, stop 227.
    The last word is spoken until 235; after it 16 frames to the cut.

    STORY: Same room, wider and locked off, the closed door on the lens side so his face is three-quarter to us. He has
    stopped. He stands on the bed, very small, facing the door. Nothing moves. Hold.
    Cast: Baby villager (narrator). Effects: closed oak door, locked-off camera, stillness.

    MUST BE SEEN, ON WHICH WORD
      the whole shot  the child small on the red bed's foot, three-quarter to the lens, facing the closed door (behind
                      the lens's left); NOTHING MOVES (the story's hold; the only life is the handheld's slow float:
                      the rule "something moving on frame 1" is met by the camera alone here, on purpose)
      "stop" .. end   the hold (the pause after the line is 0.8 s: the story turns, he goes down)
    SHARED: none (the set's b05: locked off from the west wing's south-west corner, 26 mm f/3.2). Place:
      ta_kid_bed_door (the same spot as ev04, facing the door). Cast: C.actor("child", "ev") (in ev04 before: placed
      on frame 1, the cut ends the bounce).
    NEIGHBOURS: before, ev04_bed; after, ev06_stairs (he runs down).
    MEASURED (the set's still out/test/twoapples_set_b05_still.png): wide and torch-lit; the child small and
      three-quarter, facing the door (head x 48 / y 48, 38 degrees off the lens), the bed-wall torch beside him, the
      north window and the gable pane indigo. Stone G/R 0.94.
    STUB NOW: the set's staging, locked, handheld 0.004. Hero: the child.
    """
    f0 = s.frame_start
    kid = C.actor("child", "ev")
    C.put(kid, f0, "ta_kid_bed_door")
    kid.look_at(f0, C.P("door_in"), ease=0)
    st.use(s, kid)
    C.cam(s, "set:b05", focus=kid.head, handheld=0.004)
    st.hero(s, "child", kid)
    C.lights(s, "room")
    C.glow(s, "room_cool")


def ev06_stairs(st, s, C, nar):
    """BEAT 6  "So I went down to find him."
    frames 252-287 (36 f, 1.50 s), sky dusk, the wall shut. Words: So 254, I 257, went 259, down 262, to 267, find
    269, him 274. The last word is spoken until 279; after it 8 frames to the cut.

    STORY: Inside the stairwell: one long straight flight, stone turning to deepslate, wall torches. The baby villager
    runs down away from the camera, big head bobbing, tiny in the frame, seen from high behind, his head cheated toward
    a wall torch so the nose reads. This is the last time we see him as a villager until the flashback in beat
    twenty-two.
    Cast: Baby villager (narrator). Effects: stairwell with wall torches, stone to deepslate transition, baby run cycle.

    MUST BE SEEN, ON WHICH WORD
      frame 1         the child already running down (a twin, pre-rolled: child_ev is in ev05 before)
      "went down"     the head turned to the west wall's torch as he passes it (the nose reads: side of the face)
      "find him"      tiny near the deepslate landing; the flight with its torches
    SHARED: none (the set's b06: high behind at the top of the flight, 26 mm f/4). Path ug_down from its 2nd point.
      Cast: C.actor("child", "ev6").
    NEIGHBOURS: before, ev05_stop (the bedroom); after, tu07_hall (the hall from above, under the ground: the light
      changes to "under").
    NOTES: the sky is "dusk" here (the set's still): the flight's top has sky light from the mouth.
    MEASURED (the set's still out/test/twoapples_set_b06_stairwell.png, passing the torch): tiny (head x 50 / y 48),
      his head turned to the torch; stone walls, four torches, the deepslate landing at the bottom; skin s 0.48. The
      nose is a few pixels at 540x960 (engine note).
    MEASURED BY THE LEAD (tools/twoapples_geo on the stub; the sheet tile out/test/twoapples_shots_sheet.png): ug_down
      starts at y 1.0, BEHIND the lens (y -0.7): with a 4-frame pre-roll his head was a blurred block under the camera
      on frame 1 (y 54-71 %, in the caption band; out/test/twoapples_scout_ev06_stairs_358_zones.png). With RUN_PRE 28:
      head y 49-60 % on frame 351 (4.4 blocks away, from behind: 161 degrees off the lens), eyes y 49 % on "down" (368,
      23 px), 44 % at the end (401, 13 px, 13 blocks: on the landing). His head turned to the torch is 110-115
      degrees off the lens: at the edge of the blank-box limit (116): cheat the torch look further toward the lens.
    THE STORY CHECK (plan review, am_michael frames): the head was 161 degrees off the lens on frame 1 and 133 on "went
      down" (a blank box), not the 110-115 reported. CAUSE: a head turns at most 70 degrees from the body
      (engine.characters HEAD_YAW_MAX), and running straight away from the lens leaves it 110 or more off whatever it
      looks at. FIXED IN THE STUB (re-voice, Dec 2): he runs down the flight VEERING toward the west wall (VEER: x 5.6
      at y -1.5 to 4.6 by y -5, then straight), his body KEEPS that angle (Character.turn after the veer), and his
      head is held at its stop toward the west wall and its torches, looking up (LOOK_SIDE / _BACK / _UP: the torches
      are over him, the lens high behind him). He passes the torch at y -6 about frame 277, just after "him" (274) (the
      re-voice check's --track: y -5.02 on "find", 269; this line said "on 'find'": corrected).
    MEASURED ON THE NEW FRAMES (tools/twoapples_geo, Dec 2): 89 degrees off the lens on frame 1 (252: profile; eyes x
      44 / y 57, 39 px), 97 on "down" (262), 106 on 270, 103 on 278, 101 on 286 (16 px, on the landing): under the
      116 limit everywhere, 100 or less to "down". (Straight down the middle: 151-155 to "down", 119 at the end.)
    STUB NOW: as above, pre-rolled RUN_PRE frames (run 4.4 blocks/s). Hero: the child.
    """
    f0, f1 = s.frame_start, s.frame_end
    kid = C.actor("child", "ev6")
    # he runs down the flight VEERING toward its west wall (x 5.6 at y -1.5, 4.6 by y -5, before the torch at y -6):
    # his body turned about 16 degrees off the line toward the torch, so that his head, at its 70-degree stop toward the
    # torch, shows the lens his side and nose (the story check: straight down the middle the head was 133-161
    # degrees off the lens, a blank box; a head cannot turn more than 70 degrees from the body)
    path = [(_veer_x(p[1]), p[1], p[2]) for p in C.paths["ug_down"][1:]]
    fr = f0 - RUN_PRE
    kid.place(fr, path[0], math.pi)
    kid.walk(fr, path, speed=4.4, run=True)
    # from the end of the veer (y -5) his line runs straight to the landing: the body KEEPS the veer's angle (a
    # child running down with his shoulders turned to the wall), or the head at its stop goes back to 110-119
    # degrees off the lens (Character.turn drops the rest of the walk's yaw segment)
    f_str = next((f for f in range(fr, f1 + 1) if kid.pos_at(f).y <= VEER[2][0]), f1)
    kid.turn(f_str, kid.yaw_at(f_str - 2), ease=2)
    # his head turned to the west wall and its torches the whole way (a point beside him, a little back toward the
    # lens: at the head's stop), so the side of his face and the nose read; he passes the torch at y -6 about 277,
    # just after "him"
    for f in range(fr, f1 + 2, 2):
        p = kid.pos_at(f)
        kid.look_at(f, (p.x - LOOK_SIDE, p.y + LOOK_BACK, p.z + LOOK_UP), ease=0 if f == fr else 2)
    st.use(s, kid)
    C.cam(s, "set:b06", focus=kid.head, handheld=0.006)
    st.hero(s, "child", kid)
    C.lights(s, "stairs")


RUN_PRE = 28           # ev06: the run begins this many frames before the shot (he starts at ug_down[1], y 1.0, BEHIND
#                        the lens at y -0.7: with 4 frames his head was a blurred block under the camera on frame 1)
LOOK_SIDE, LOOK_BACK, LOOK_UP = 2.0, 0.6, 2.0   # ev06: his look, from his feet: west, north (to the lens), up (to
#                                                 the torches over him on the wall; the lens is high behind him too)
VEER = ((1.0, 5.55), (-1.5, 5.6), (-5.0, 4.6), (-9.6, 4.75))   # ev06: (y, x) of his line down the flight


def _veer_x(y):
    """ev06: the x of his running line at y (VEER, linear between its points)."""
    for (y0, x0), (y1, x1) in zip(VEER, VEER[1:]):
        if y1 <= y <= y0:
            return x0 + (x1 - x0) * (y0 - y) / (y0 - y1)
    return VEER[0][1] if y > VEER[0][0] else VEER[-1][1]
