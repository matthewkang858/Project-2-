"""Twenty Minutes, sequence GROW: Mom and the baby in the pod: never looked at, twenty minutes, the bounce on her bed,
growing up in one frame, and the player counting them and bringing one more bed. Beats 16, 17, 18, 19, 21 (shots
gr16_mom, gr17_twenty, gr18_bounce, gr19_ended, gr21_count), sky "gold". One function per shot; the contract is in
films/twentyminutes_common.py (tags "gr...", C.actor, C.cam, C.lights, st.use / st.hero).

STATUS (Dec 11): SHOT by the grow director from the lead's stubs, on the re-voiced frames (1180-frame film). Both
findings of the film's first check that were this sequence's are fixed: MAJOR gr18 (one jump, not two: the bounce
ends 836, the baby steps down beside Mom 836-847 and turns its head by 853, 10 frames held before the cut) and
MINOR gr21 (two passes of Steve's head before "then": the librarian -> Mom 955-967, Mom -> the librarian 968-979;
his head box under the caption band, y 72-85 %). Also fixed from the lead's note: gr16's baby head box (y 66 % ->
41-59 %), the zombie's arms at the frame edge of gr17 / gr19 (CAMS "grow" REDEFINED below as GROW: the arm tips at
x 1-8 %). Every docstring's frames are the re-voiced film's.
FIX PASS (Dec 11, after the sequence's review): MAJOR gr16 (the baby's head was clamped 64 degrees off Mom and 72 off
the lens, "me" changed nothing, and the line ended on the blank back of its head): restaged, the baby off Mom's south
shoulder, its body 3/4 to the lens, its look on her cheated 48 degrees from the lens (both eyes and the nose, head up
35) all shot, one step in against her on "me", no turn to the zombie; MINOR gr16 -> gr17 (the zombie's arms raised in
gr16, forward from gr17 on): aggro=False as in every other shot; MINOR gr17 -> gr18 -> gr19 (GR18_CAM stood south of
the Mom-to-zombie line, GROW north of it: her look flipped screen sides twice): GR18_CAM moved to the pod's north-east
corner, on GROW's side (Mom looks screen-left in all three).
THE LEAD'S FINAL PASS (Dec 11; the second review, 8.5, its one minor): gr16's push is LINEAR (it settled early and the
shot's last 1.5 s were still): out/test/twentyminutes_lead_gr16_mom_745 / _760 / _779 (+ _zones), the 10-spp previews
of gr16 re-rendered; gr17-gr21 unchanged and current.
EVIDENCE: out/test/twentyminutes_grow_<shot>_<frame>.png (+ _zones.png; 540x960, 16 samples): gr16 722 735 739 740 741
  745 756 779, gr17 780 805, gr18 822 826 834 840 841 844 848 856, gr19 887 888 905, gr21 956 967 979 984 989 995;
  the palette check of one frame per shot (out/test/twentyminutes_pal_gr16_mom_745.png, _gr17_twenty_805,
  _gr18_bounce_850, _gr19_ended_900, _gr21_count_990: every rule passes); the motion of the five shots
  out/test/twentyminutes_grow_motion.mp4 (render.py previews 270x480 / 10 samples, every frame,
  out/preview/twentyminutes/270x480_10spp, with the narration cut in).

THE PLACE: the pod (films/twentyminutes_cell.py's docstring has the whole layout). Places by towers' short names:
  mom_glass (-20.5, 18.45) at the front glass facing the zombie, baby_glass (-21.4, 18.45) 0.9 west of her, bed_side
  (-20.5, 20.45) at the red bed's foot, row_1..4 (-22.5 .. -19.5, 20.4) facing north (librarian, cleric, the narrator,
  Mom), top_step (-18.5, 24.5, 10) (Steve in gr21, outside the gap). Mom's red bed: C.fm.beds["mom"] (x -21..-20, y
  21..23, the pillow north, the mattress top 9/16 over the floor); C.fm.bounce(baby, f, "mom", jumps=1) bounces a baby
  on it (the glass roof stops the jump 0.46 over the mattress; it rebounds 0.21 and 0.08: 13 ticks = 15.6 frames to
  the last landing, then the behaviour's 5-tick cooldown).
THE SECOND RED BED: the film shows P_.bed2 from gr21 on (films/twentyminutes.py BED2_FROM): gr21 makes it appear ON
  Steve's swing + 1 with C.bed2_at(989).
GROWING UP: towers.grow_up(baby, narrator, frame, look=C.zombie_eye): the baby replaced by the grown narrator (the
  unemployed adult, the plain brown robe) ON frame, same spot, same facing, no effect (undead.vanish / appear: the
  baby_gr instance is not rendered from that frame on in ANY shot; narrator_gr not before it). Mom does not turn.
MOM'S HEAD IS ON THE ZOMBIE IN EVERY FRAME (C.on_zombie; the probe's looks: 0.0 degrees in all five shots). The baby
  looks up at HER all of gr16, then where she looks (gr17-gr19). A head turns at most 70 degrees from its body and the
  clamp is SILENT: in gr21 the row faces the player and the zombie is 117 degrees from that, so Mom's BODY is turned
  (C.reach_yaw); gr16's baby stands 3/4 to the lens so that its head reaches her (the look cheated 48 degrees from the
  lens, C.cheat); gr18's turns its body (reach_yaw, 40 degrees left to the head) and its look lands on the zombie
  itself, 59 degrees from the lens. (The probe's "looks" measured every villager in a pod shot against the zombie: the
  gr16 baby looking at Mom, the gr18 baby walking, the gr21 narrator, librarian and cleric were listed, not misses.
  Since the lead's final pass it measures only Mom and the looks a shot checked against the zombie: C.zombie_looks.)
SCREEN DIRECTION (gr17 -> gr18 -> gr19): every camera of the three stands NORTH of the line from Mom to the zombie, so
  she looks screen-LEFT in all three and the baby is on her right (GROW from the north-west corner, GR18_CAM from the
  north-east one).
THIS SEQUENCE OWNS (the contract, amended): CAMS "grow" (gr17 = gr19, GROW_SEED): REDEFINED ONCE below as GROW, used
  unchanged by both (the same lens, aim and handheld seed: the same frame). Every other camera of this sequence is a
  constant of this file too (GR16_CAM, GR18_CAM, GR21_CAM; the set's b16 / b18 / b21 re-aimed or replaced).
THE OTHER TWO VILLAGERS (the cleric, the librarian) are not placed in gr16-gr19 (the story's cast of beats 16-19 is
  Mom and the baby): gr16 looks across a narrow cone past Mom to the zombie's window; in gr17 / gr19 back_1 / back_2
  are just off the RIGHT edge, x 87-96 % at eye height (a body there would be a cut sliver in the icon column); gr18
  (the north-east corner, since the fix pass) looks south-west across the pod: back_1 / back_2 on the west glass are
  in its frame (x 56 %), empty, behind the baby. THE LEAD (final pass): kept empty: beat 18's cast is Mom and the
  baby, and two more faces behind the baby's head would take the end of "I spent mine with her". In gr21 they are
  in the row. The probe's "missing" lists empty visible PLACES
  (e.g. 'mom' (-20.5, 19.5) in gr17 x 40 %): nobody stands there in these beats.
LIGHT: C.lights(s, "tower") (the lantern stands in gr18's frame between Mom and the baby, "warm lantern light on
  both").
TAGS TAKEN (twins): mom_gr, zombie_gr, baby_gr (gr16, gr17, gr19), baby_gr2 (gr18: keyed from 2 frames before its cut,
  so a twin: baby_gr is in gr17 just before), narrator_gr (gr19, gr21), steve_gr, cleric_gr, librarian_gr (gr21).
  New: gr3 ...
PREVIEWS through render.py: --samples 10 (PREVIEW_SAMPLES["grow"]).
"""
import math

from engine import towers
from films import twentyminutes_common as TC

F = TC.F                               # the pod's floor top (z 10)
MATTRESS = F + towers.BED_TOP          # a bed's top: 9/16 over the floor


def _toward(a, b, k):
    """The point a fraction k of the way from a to b (2D or 3D)."""
    return tuple(p + (q - p) * k for p, q in zip(a, b))


def _yaw_between(p, a, b, k):
    """The yaw of a character at p facing a fraction k of the way (the short way round) from facing a to facing b."""
    ya = TC.yaw_to(p, a)
    return ya + k * ((TC.yaw_to(p, b) - ya + math.pi) % (2.0 * math.pi) - math.pi)


# ----------------------------------------------------------------------------------------------------------------
# gr16_mom: from outside the west glass (the set's b16 = towers' red_bed, 35 mm f/2.8), a slow push in (LINEAR since the
# lead's final pass: moving from frame 1 to the cut; it was ease_out) with the aim LOWERED so the baby's chin clears the caption band (the stub's head box reached
# y 66 %) and panned 0.36 south (the baby's new spot), drifting back 0.16 north over the push (Mom's hat brim clear of
# the left edge at the end); the panes on the lines from both lens positions to both faces, the step's end and the
# glass block (-24, 19) whose edge stood as a bar at x 90 % are hidden.
# ----------------------------------------------------------------------------------------------------------------
GR16_CAM = dict(pos=(-25.3, 21.0, 11.0), target=(-20.2, 19.89, 10.64),
                pos1=(-24.8, 20.93, 10.98), target1=(-20.2, 20.05, 10.67), lens=35.0, fstop=2.8)
GR16_BABY = (-0.62, -0.62)             # the baby's spot from bed_side: off Mom's south shoulder, 0.88 from her
GR16_IN = (-0.48, -0.40)               # ... and one step in against her on "me" (0.62 from her)
GR16_STEP_LEAD = 3                     # the step starts 3 frames before "me"
GR16_TURN = 0.55                       # its body: this fraction of the way from facing the lens to facing Mom
GR16_CHEAT = 48.0                      # its look on her face, cheated: the nose at most 48 degrees from the lens
GR16_PANE_PTS = ((-23.5, 19.5, 10.5), (-23.5, 19.5, 11.5))   # hides the west glass block (-24, 19): its edge, a bar
#                                                               at x 90 % once the aim moved south


def gr16_mom(st, s, C, nar):
    """BEAT 16  "Mom never looks at me, only at the zombie."   frames 722-779 (58 f, 2.42 s), sky gold.
    Words: Mom 724, never 730, looks 734, at 739, me 740, only 748, at 754, the 755, zombie 756. The voice ends on 765
    (the pause after the line is 0.70 s).
    Before: gp15_fit (the baby ran in under the plug toward bed_side); after: gr17_twenty.

    STORY: Two-shot at the red bed. The baby stands on the lens side of Mom, pressed against her, big head tilted up at
    her and cheated toward the lens, its face clear of her sleeve. Her head stays turned away, on the zombie, whose
    arms reach from the window, soft in the background.
    Cast: baby villager (narrator), Mom (farmer villager), zombie (background). Effects: red bed, zombie cell window,
    lantern light.

    MUST BE SEEN, ON WHICH WORD
      frame 1           Mom from behind on the zombie; the baby off her south shoulder (the lens side) looking up at
                        her, its face 3/4 to the lens (both eyes and the nose); the camera already pushing in
                        (linear: moving on frame 1 and to the cut); the zombie's arms forward in the window behind her
                        shoulder
      "never looks"     her head on the zombie, turned away (never toward the baby or the lens)
      "me"              the baby steps in against her (737-741, the body back to its 3/4 by 744), its head held on her
                        every frame of the step (its face never leaves the lens: 54-62 degrees)
      "only at the zombie"   it keeps looking up at her; she keeps looking at the zombie in the window between them
                        (the story's picture: no turn; the baby's look at the zombie is gr17's)
    SHARED: none. Camera GR16_CAM (this file): the set's b16 (towers' red_bed, 35 mm f/2.8, from OUTSIDE the west
      glass) with a 0.5-block push in, its aim lowered (the stub's baby head box reached y 66 %, the caption band) and
      panned south onto the baby's spot; the panes on the lines from both lens positions to both faces, the step's end
      and the glass block (-24, 19) are hidden (C.panes).
    NEIGHBOURS: before, gp15_fit; after, gr17_twenty (the baby on Mom's right in both; there both look at the zombie).
    RISKS (story "MOM NEVER LOOKS AT ME"): her head on the zombie in every pod shot (here from behind: off 168 degrees).
    THE REVIEW'S MAJOR FINDING (fixed): the baby stood 0.62 west of Mom on the line from the lens to her, its body
      half to the lens: look_at(Mom) asked the head for ~165 degrees and the silent 70 / 35-degree clamp left it 64
      degrees off her eyes and 72 off the lens (one eye on the edge of the head), the "me" key (her hat brim) was past
      both clamps and changed nothing, and its body turn to the zombie left the blank back of its head for the last 23
      frames. Now (the reviewer's tested variant, kept): GR16_BABY off her south shoulder (0.88 from her), the body
      GR16_TURN 0.55 of the way from the lens to her, the look C.cheat(her eyes, 48 degrees), the step in on "me"
      (track, every frame: an eased look_at let the face go to profile on "me" itself), no turn.
    NOW: Mom on bed_side, C.on_zombie f0 -> f1; the zombie (arms forward, aggro=False as in every other shot: the
      review's minor finding, the arms raised here and forward from gr17 on) looking at her; the baby on GR16_BABY,
      its body by _yaw_between(lens, Mom, 0.55), its head C.cheat(Mom's eyes, lens, 48) from f0; on "me" - 3 (737) a
      walk to GR16_IN (0.62 from her, 4 frames), the body turned back to its 3/4 741-744, the head tracked on the
      cheated look 737-744; focus on the baby. Hero: the baby.
    MEASURED (geo / probe / the look measure on the strict build, Dec 11 fix pass): the baby's head box x 47-80 /
      y 42-58 % (722), 40-75 / 41-58 (745), 42-78 / 41-59 (779): inside the safe area every frame; its face 54-59 px
      at 540 wide, 48 degrees off the lens (both eyes and the nose), 54-62 through the step (737-744), its head pitched
      up 35 (the clamp: looking up at her), 53-56 degrees from her eyes (the cheat), no clamp miss toward her; Mom's
      head x 10-57 / y 17-37 %, off 168 degrees (from behind), 0.0 degrees off the zombie all shot; the zombie's eyes
      x 47-52 / y 33-34 %, behind her right shoulder. Palette (745): every rule passes (stone G/R 0.97, robe hue 12,
      skin s 0.44, the baby 100 % inside the safe area). Stills 722 / 735 / 739 / 740 / 741 / 745 / 756 / 779 (zones)
      looked at; the motion preview 722-779 looked at (the step reads on 738-742, the face never leaves the lens).
      (BEFORE THE LEAD'S FINAL PASS: the numbers above are of the ease_out push.)
    THE LEAD'S FINAL PASS (Dec 11; the last review's one minor, applied as the reviewer measured it): the push is
      LINEAR (C.cam ease="linear"; it was the default ease_out, 66 % done by 745, so 757-779 and gr17's locked frame
      after it ran about 65 frames of near-stillness). Same first and last frame. NOW MEASURED (geo on the strict
      build): the camera at (-25.10, 20.97) on 745 and (-24.97, 20.96) on 760; the baby's head box x 47-80 / y 42-58 %
      (722), 39-73 / 42-58 (745), 40-75 / 42-58 (760), 42-78 / 41-59 (779), face 54-59 px, 48 degrees off the lens,
      clear; Mom x 10-57 / y 17-37, 168 degrees off (from behind), clear; the zombie's eyes x 47-52 / y 33-34 behind her
      shoulder. The 10-spp previews re-rendered (all 58 frames, render.py): frame-to-frame mean difference 1.5-1.9 with
      2.8-4.7 % of the pixels changing on 722-779 (the review measured 0.5 on 776-778 before). Stills
      out/test/twentyminutes_lead_gr16_mom_745 / _760 / _779 (+ _zones; 540x960 / 16 spp) looked at.
    FINAL QC (Dec 12, the final render's QC, finding 2): the cell's slab roof above Mom's shoulder showed a black joint
      and a black lower band (the roof panes coplanar with its sides: films/twentyminutes_set.py roof_twins). The five
      panes are their nudged twins in this shot (films/twentyminutes.py ROOF_TWIN_SHOTS); 722-779 re-rendered at final
      quality. MEASURED (final frames, old -> new): x 59-64 / y 23-25 % luma 50 -> 183 on 740, 27 -> 181 on 779 (the
      glass's light frame lines); no 10-px block darker by more than 20.
    """
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "gr")
    C.put(mom, f0, "bed_side")
    baby = C.actor("baby", "gr")
    bs = C.A["bed_side"]
    bp = (bs[0] + GR16_BABY[0], bs[1] + GR16_BABY[1], bs[2])
    cam_mid = _toward(GR16_CAM["pos"], GR16_CAM["pos1"], 0.5)
    # its body 3/4 to the lens (GR16_TURN of the way from the lens toward Mom), so that its head reaches her face
    # inside the 70-degree clamp and the look, cheated GR16_CHEAT degrees from the lens, shows both eyes and the nose
    baby.place(f0, bp, _yaw_between(bp, cam_mid, bs, GR16_TURN))
    C.on_zombie(mom, f0, until=f1)
    baby.look_at(f0, C.cheat(baby, f0, mom.eye_point(f0), cam_mid, GR16_CHEAT), ease=0)
    C.zombie(s, "gr", look=mom)        # arms forward with the slow sway, as in gr17-gr19 and the whole film
    # "me": one step in against her (the body turned back to its 3/4 as it stops), still looking up at her face;
    # "only at the zombie": it keeps looking up at her while she looks at the zombie (its turn to the zombie is gr17's)
    t_me = C.at(s, "me")
    t_step = t_me - GR16_STEP_LEAD
    pin = (bs[0] + GR16_IN[0], bs[1] + GR16_IN[1], bs[2])
    got = baby.walk(t_step, [pin], speed=1.6, from_current=True)
    baby.turn(got, _yaw_between(pin, cam_mid, bs, GR16_TURN), ease=3)
    # the head re-aimed EVERY frame of the step (track, step 1): the body swings to the step's heading and back, the
    # head holds the cheated look on her (an eased look_at let the face go to profile on "me" itself)
    baby.track(t_step, got + 3, C.cheat(baby, got + 3, mom.eye_point(got), cam_mid, GR16_CHEAT), step=1, ease=1)
    st.use(s, mom, baby)
    # the push LINEAR (the lead's final pass, the last review's minor: with ease_out it was 66 % done by 745 and the last
    # 1.5 s, "only at the zombie" and the pause, were as still as gr17's locked framing after it); same first and last
    # frame, still moving on frame 1 (at half the speed) and on to the cut
    c = C.cam(s, None, focus=baby.head, handheld=0.004, ease="linear", **GR16_CAM)
    for p in (GR16_CAM["pos"], GR16_CAM["pos1"]):
        C.panes(s, p, [mom, baby, (pin[0], pin[1], F + 0.8)] + list(GR16_PANE_PTS), n=2)
    st.hero(s, "baby", baby)
    C.lights(s, "tower")
    return c


# ----------------------------------------------------------------------------------------------------------------
# CAMS "grow" (gr17 and gr19, the locked framing: ONE definition, GROW_SEED): REDEFINED here (the contract lets the
# grow director). The set's b17 (inside, 20 mm, (-21.0, 21.3) looking south) had the zombie's arms 56 degrees off its
# axis (both reviews: "Nothing moves but the zombie's arms at the frame edge" was not in the frame). This one stands
# in the pod's north-west corner over the white bed's pillow, looking south-east past the two at the front glass:
# Mom in profile (her nose 98 degrees from the lens), the baby 0.9 west of her, the zombie's arm tips at the LEFT
# edge (x 3-10 %), the village through the front / east glass.
# ----------------------------------------------------------------------------------------------------------------
GROW = dict(pos=(-22.9, 22.9, 11.5), target=(-20.4, 18.5, 11.0), lens=21.0, fstop=4.0)
GROW_SEED = 17                         # the handheld of CAMS "grow" in gr17 AND gr19 (the same drift: the same frame)
GROW_HANDHELD = 0.004


def _grow_pair(st, s, C):
    """Mom on mom_glass and the baby on baby_glass, both heads on the zombie (whose arms sway at the frame edge)."""
    f0, f1 = s.frame_start, s.frame_end
    mom = C.actor("mom", "gr")
    C.put(mom, f0, "mom_glass")
    baby = C.actor("baby", "gr")
    C.put(baby, f0, "baby_glass")
    C.on_zombie(mom, f0, until=f1)
    C.on_zombie(baby, f0, until=f1)
    C.zombie(s, "gr", look=mom)
    return mom, baby


def gr17_twenty(st, s, C, nar):
    """BEAT 17  "Childhood here lasts twenty minutes."   frames 780-821 (42 f, 1.75 s), sky gold.
    Words: Childhood 782, here 790, lasts 794, twenty 800, minutes 805. The voice ends on 812 (the pause after the line
    is 0.50 s).
    Before: gr16_mom; after: gr18_bounce.

    STORY: Locked-off side view against the front glass, the village and the well small and golden far below. Mom in
    profile. The baby stands 0.9 block from her along the glass, and the top of its head is level with her folded arms.
    Nothing moves but the zombie's arms at the frame edge. This exact framing returns two lines later.
    Cast: baby villager (narrator), Mom (farmer villager), zombie (frame edge). Effects: locked camera, reused for the
    growing-up shot; village seen far below through the front glass.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the locked framing (handheld 0.004, GROW_SEED), the zombie's arms swaying at the LEFT edge, Mom
                        in profile, the baby 0.9 west of her
      "twenty minutes"  the top of the baby's head level with her folded arms: Mom is the height ruler
    OWNED: CAMS "grow" = GROW (this file; = gr19's EXACTLY: the same lens, aim and handheld seed), towers' mom_glass and
      baby_glass.
    NEIGHBOURS: before, gr16_mom (Mom on the zombie from behind, the baby on her right looking up at her: here it
      looks where she looks); after, gr18_bounce (from the north-east corner, the same side of the Mom-to-zombie
      line: Mom looks screen-left and the baby is on her right in gr17, gr18 and gr19).
    THE CAMERA (the open finding "the zombie's arms at the frame edge dropped"): the set's b17 stood inside the pod at
      (-21.0, 21.3) looking south, 20 mm: Mom large in profile, but the zombie's arm tips 56 degrees off its axis (half
      width 27). GROW stands in the pod's north-west corner over the white bed's pillow (-22.9, 22.9, 11.5), 21 mm,
      looking south-east past the two at the front glass: the arm tips at x 1-8 % (the left edge), the cell's
      cobblestone beside them, Mom in profile (off 98 degrees), the baby west of her, the lantern at the right edge,
      the village's roofs and trees through the glass. The price: the two are smaller (Mom's face 56 px at 540 wide,
      b17's 100) and the white bed's pillow fills the bottom 35 % soft (the caption band and the Reels' bottom).
      Tried and rejected on the way: the same corner at 20 / 22 mm (22: the arm tips leave the frame), outside the
      north-west glass at 26-28 mm (the beds then sit in the caption band, the two no bigger).
    NOW: _grow_pair: Mom on mom_glass and the baby on baby_glass, both C.on_zombie f0 -> f1 (nothing else keyed: they
      stand still); the zombie (arms forward, the slow sway) looking at Mom; GROW with GROW_SEED, focus on Mom. Heroes:
      Mom, the baby.
    MEASURED (probe): Mom's head box x 40-63 / y 37-46 %, the baby's x 63-78 / y 50-58 % (780, 800, 821); both 0.0
      degrees off the zombie; the zombie's eyes x -4 % (its head cut by the left edge), the arm tips x 1-8 % (geo).
      Palette (805): every rule passes (Mom and the baby 100 % inside the safe area). Stills 780 / 805 (zones) looked
      at; the motion preview 780-821 (GROW at 21 mm) looked at: the arms' sway at the left edge is slow and small.
    FINAL QC (Dec 12, finding 2): the slab roof at the left edge showed a dark joint (luma 30 against 105, the roof
      panes coplanar with its sides); the five panes are their nudged twins here (ROOF_TWIN_SHOTS, films/twentyminutes.py),
      780-821 re-rendered at final quality: x 20 / y 37 % 137 -> 209 on 800, no block darker by more than 20.
    """
    mom, baby = _grow_pair(st, s, C)
    st.use(s, mom, baby)
    C.cam(s, None, focus=mom.head, handheld=GROW_HANDHELD, seed=GROW_SEED, **GROW)
    st.hero(s, "mom", mom)
    st.hero(s, "baby", baby)
    C.lights(s, "tower")


# ----------------------------------------------------------------------------------------------------------------
# gr18_bounce: from the pod's NORTH-EAST corner (the free column by the gap, 0.25 under the glass roof), 20 mm, a slow
# push (ease_out) looking south-west along Mom's red bed: the bed in the foreground, Mom at its foot in profile looking
# screen-LEFT at the zombie (as in GROW: both cameras stand north of the line from Mom to the zombie), the baby
# bouncing on the bed's far end facing the lens, then going down beside her, on her right, the lantern between them.
# ----------------------------------------------------------------------------------------------------------------
GR18_CAM = dict(pos=(-19.0, 22.85, 11.75), target=(-21.05, 20.6, 10.8),
                pos1=(-19.1, 22.72, 11.72), target1=(-21.08, 20.57, 10.8), lens=20.0, fstop=4.0)
GR18_ON_BED = (-20.7, 21.35)           # where it bounces: the foot end of Mom's mattress, west half
GR18_BESIDE = (-21.4, 20.5)            # beside Mom (bed_side), on her right (west), 0.9 from her: as in gr17 / gr19
GR18_PREROLL = 2                       # the jump starts 2 frames before the cut: in the air on frame 1
GR18_TURN_LEAD = 4                     # the body turns to the way off the bed in the last 4 frames before the last
#                                        landing (during the 0.08 rebound): hop's own 4-frame turn would come after it


def gr18_bounce(st, s, C, nar):
    """BEAT 18  "I spent mine with her."   frames 822-863 (42 f, 1.75 s), sky gold.
    Words: I 824, spent 826, mine 831, with 838, her 841. The voice ends on 845 (the pause after the line is 0.90 s).
    Before: gr17_twenty; after: gr19_ended.

    STORY: Closer. The baby bounces twice on Mom's red bed, as baby villagers do, then stands beside her and turns its
    head to look where she looks. Warm lantern light on both.
    Cast: baby villager (narrator), Mom (farmer villager). Effects: baby bouncing on the red bed, lantern as key light.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the baby already in the air over the bed's far end, facing the lens (the jump starts 2 frames
                        before the cut: a twin, baby_gr2, so the pre-roll keys nobody who is in gr17); Mom at the
                        bed's foot in profile, looking screen-left (gr17's direction)
      "spent"           the bounce: up against the glass roof (822), down on the mattress ON "spent" (826), the rebound
                        of 0.21 down on 832 ("mine" 831), the last one of 0.08 down on 836 (the body turning to the way
                        off during it, 832-836)
      "her"             it walks off the foot of the bed toward her (836-847: down the 9/16 at the end) and stands
                        beside her, on her right, then turns its body and head to where she looks (847-853): both
                        faces to screen-left, hers in profile, its 3/4 (59 degrees from the lens)
    THE MAJOR FINDING (first check): the stub's towers bounce with jumps=2 is 36 ticks = 43.2 frames in this 42-frame
      shot: no time for "then beside her". Now ONE jump (C.fm.bounce jumps=1: the jump stopped 0.46 over the mattress
      by the roof and its two rebounds read as the story's "bounces twice"), its last landing on 836 (the behaviour's
      5-tick cooldown is not waited: it stops jumping), then towers.hop down beside her at the baby's quick 2.4
      blocks/s (847), the turn by 853: 10 frames held to the cut.
    THE REVIEW'S MINOR FINDING (fixed): the earlier GR18_CAM stood in the south-west corner, SOUTH of the line from Mom
      to the zombie, while GROW (gr17 / gr19) stands north of it: Mom's look went screen-left, right, left in 2.2 s.
      The reviewer's north-west camera (-22.6, 22.9) was measured and rejected: from there the baby in the air covers
      Mom's head and the zombie (head boxes x 17-44 against hers 27-73), and it nearly repeats GROW's position. Now the
      north-east corner: north of the line, a different angle from GROW, Mom's face in profile (77 degrees: the old
      camera saw her from behind, 122) and the baby's last look on the zombie itself.
    SHARED: none. Camera GR18_CAM (this file; replaces the set's b18): (-19.0, 22.85, 11.75) -> (-21.05, 20.6, 10.8),
      20 mm f/4, a slow push (0.17 block, ease_out).
    NEIGHBOURS: before, gr17_twenty (CAMS "grow"); after, gr19_ended (CAMS "grow" again): Mom looks screen-left and
      the baby is on her right in all three.
    NOW: Mom on bed_side, C.on_zombie f0 -> f1; baby_gr2 placed on the mattress's foot end (GR18_ON_BED) on 820 facing
      the lens, its head on the lens, C.fm.bounce(jumps=1, place=False) from 820; the body turned to the way off the
      bed over the last GR18_TURN_LEAD 4 frames before the last landing (832-836, the head straight ahead), towers.hop
      from 836 to GR18_BESIDE (0.9 west of Mom, as baby_glass is in gr17 / gr19) landing 847, the body to
      C.reach_yaw(zombie, max_head 40) and the head on the zombie (C.cheat leaves it: 59 degrees from the lens) from
      847; the zombie in its cell (out of this frame) on Mom; focus on the baby. Hero: the baby.
    MEASURED (geo / probe / the look measure, Dec 11 fix pass): the baby's head box x 48-75 / y 24-40 % (822, in the
      air, its face 62 px, 0 degrees from the lens), 49-74 / 37-51 (826, on the mattress), 49-70 / 36-48 (841, walking
      away: the back of its head 836-848, 155-166 degrees from the lens), 45-69 / 44-55 (852-863, its face 40 px, 59
      degrees from the lens, 0.0 off the zombie); Mom's head x 9-56 / y 22-43 %, her face 100-107 px, 77 degrees from
      the lens (profile), 0.0 degrees off the zombie; the zombie off frame left. Palette (850): every rule passes (stone
      G/R 0.99, robe hue 17, skin s 0.48, the baby 100 % inside the safe area). Stills 822 / 826 / 834 / 840 / 841 /
      844 / 848 / 856 (zones) and the motion preview 820-864 looked at (821|822 and 863|864: Mom screen-left of the
      baby and looking left on both sides of both cuts).
    """
    f0, f1 = s.frame_start, s.frame_end
    # a twin: baby_gr is in gr17 just before (no key before a cut on it); this one is keyed from f0 - 2
    baby = C.actor("baby", "gr2")
    mom = C.actor("mom", "gr")
    C.put(mom, f0, "bed_side")
    on_bed = (GR18_ON_BED[0], GR18_ON_BED[1], MATTRESS)
    fb = f0 - GR18_PREROLL
    baby.place(fb, on_bed, TC.yaw_to(on_bed, GR18_CAM["pos"]))
    C.on_zombie(mom, f0, until=f1)
    baby.look_at(fb, GR18_CAM["pos"], ease=0)
    # ONE jump (the glass roof stops it 0.46 over the mattress) and its two rebounds of 0.21 and 0.08: towers'
    # JumpOnBed under the pod's roof; it lands for good about 16 frames later
    still = C.fm.bounce(baby, fb, "mom", jumps=1, place=False)
    landed = fb + int(math.ceil(13 * towers.TICK))           # the last landing (the 5-tick cooldown is not waited)
    # then off the foot of the bed, down beside her (towers.hop: it walks to the edge and drops the 9/16); the body
    # turns to the way off during the last little rebound (832-836: hop's own 4-frame turn would come after it)
    beside = (GR18_BESIDE[0], GR18_BESIDE[1], F)
    baby.turn(landed - GR18_TURN_LEAD, TC.yaw_to(on_bed, beside), ease=GR18_TURN_LEAD)
    baby.look_at(landed - GR18_TURN_LEAD, None, ease=GR18_TURN_LEAD)
    down = towers.hop(baby, landed, beside, speed=2.4)
    # ... and turns to look where she looks: the body as far as it must (a head turns 70 degrees at most), the look
    # on the zombie's eyes (C.cheat leaves it: from this lens the look is 59 degrees from it, inside MAX_OFF 65)
    yaw = C.reach_yaw(beside, C.zombie_eye, baby.yaw_at(down), max_head=40.0)
    baby.turn(down, yaw, ease=5)
    baby.look_at(down, C.cheat(baby, down + 6, C.zombie_eye, GR18_CAM["pos1"]), ease=6)
    C.zombie(s, "gr", look=mom)
    st.use(s, baby, mom)
    C.cam(s, None, focus=baby.head, handheld=0.004, **GR18_CAM)
    st.hero(s, "baby", baby)
    C.lights(s, "tower")
    C.memo["gr_bounce"] = dict(start=fb, landed=landed, down=down, still=still)


def gr19_ended(st, s, C, nar):
    """BEAT 19  "I was still inside when it ended."   frames 864-916 (53 f, 2.21 s), sky gold.
    Words: I 866, was 868, still 870, inside 874, when 885, it 886, ended 888. The voice ends on 895 (the pause after
    the line is 1.00 s). The music's loop turnaround falls in the hold, 37.77 s = frame 907 (films/twentyminutes.py
    MUSIC), the music up in the silence: the turn of the story, not a picture cue.
    Before: gr18_bounce; after: gp20_nofit.

    STORY: The locked framing again. The baby stands at Mom's folded arms. On the last word it snaps in a single frame
    to a full-size villager in a plain brown robe, head level with hers, as in the game, with no puff. Mom does not
    turn. Hold one second.
    Cast: baby villager (narrator), grown narrator (unemployed adult villager, plain brown robe), Mom (farmer villager).
    Effects: single-frame swap from baby to adult on the same spot, identical framing to the twenty minutes shot.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. 887    the baby at Mom's arms, both on the zombie, nothing moving but the zombie's arms at the left
                        edge and the handheld (24 frames before the swap: the story's risk asks at least 12)
      "ended" (888)     THE SWAP, in one frame, on the word: the grown narrator, same spot, same facing, his head level
                        with hers; Mom does not move
      889 .. 916        held (28 frames after the swap)
    SHARED: CAMS "grow" = GROW (this file; gr17's EXACTLY, the same handheld seed GROW_SEED).
    NEIGHBOURS: before, gr18_bounce; after, gp20_nofit (he cannot get out).
    RISKS (story "GROWING UP"): a one-frame swap can look like a glitch or a jump cut. Fallback (applied): the camera
      locked on exactly the twenty-minutes framing with Mom as the height ruler, held before and after, the snap timed
      to the word "ended". If it still does not read: a small white puff (not vanilla) is the story's last resort: not
      added.
    NOW: _grow_pair as gr17 (Mom on mom_glass, the baby on baby_glass, both C.on_zombie f0 -> f1, the zombie's arms
      forward); towers.grow_up(baby_gr, narrator_gr, "ended" = 888, look = the zombie); GROW with GROW_SEED, focus on
      Mom. Heroes: Mom, the narrator.
    MEASURED (probe): baby_gr visible to 887, hidden from 888; narrator_gr hidden to 887, visible from 888 ("ended");
      Mom's head box x 40-63 / y 37-47 %, the narrator's x 61-76 / y 37-46 % (890, 916): his head level with hers; all
      three heads 0.0 degrees off the zombie. Palette (900): every rule passes. Stills 887 / 888 / 905 (zones) and the
      motion preview 864-916 looked at (887 -> 888: the same spot, the same facing, a head taller).
    FINAL QC (Dec 12, finding 2): as gr17 (the same locked framing): the slab's dark joint at the left edge gone, the
      five roof panes their nudged twins (ROOF_TWIN_SHOTS); 864-916 re-rendered at final quality: x 7 / y 37 % 73 -> 146
      on 900, no block darker by more than 20; 887 -> 888 unchanged (the same render process).
    """
    mom, baby = _grow_pair(st, s, C)
    him = C.actor("narrator", "gr")
    towers.grow_up(baby, him, C.at(s, "ended"), look=C.zombie_eye)
    st.use(s, mom, baby, him)
    C.cam(s, None, focus=mom.head, handheld=GROW_HANDHELD, seed=GROW_SEED, **GROW)
    st.hero(s, "mom", mom)
    st.hero(s, "narrator", him)
    C.lights(s, "tower")


# ----------------------------------------------------------------------------------------------------------------
# gr21_count: high over Steve's shoulder (the roof hidden), 26 mm, a slow push in that also tilts down 0.08 (ease_out:
# at speed on frame 1). Re-placed from the set's b21 (22 mm from (-18.0, 27.0, 15.5)): there Steve's head box was
# y 65-80 %, in the caption band; a grid search of lens positions (scratch, with the plug's occlusion of the bed) found
# none where his head clears the band from ABOVE with the bed above it too (the high lens puts the nearer head below
# the bed in the frame), so it clears it from BELOW: crouched (he sneaks at the edge of his staircase from frame 1), his
# head box is y 72-85 % the whole shot, between the caption band and the Reels' bottom 14 %; the four faces y 29-45 %,
# the second bed's middle y 51-57 % (above the band, clear of the plug).
# ----------------------------------------------------------------------------------------------------------------
GR21_CAM = dict(pos=(-17.9, 26.95, 15.75), target=(-20.8, 20.8, 10.06),
                pos1=(-18.0, 26.72, 15.63), target1=(-20.8, 20.8, 9.98), lens=26.0, fstop=4.0)
ROW = ("librarian", "cleric", "narrator", "mom")


def gr21_count(st, s, C, nar):
    """BEAT 21  "He counted us twice, then brought one more bed."   frames 955-1013 (59 f, 2.46 s), sky gold.
    Words: He 957, counted 958, us 965, twice 967, then 980, brought 983, one 988, more 991, bed 995. The voice ends on
    1002 (the pause after the line is 0.60 s).
    Before: gp20_nofit; after: gp22_step.

    STORY: High over Steve's shoulder, the glass roof hidden to the camera, wide lens tilted down. Four villagers in a
    row face him, their faces in the upper third: librarian, cleric, the narrator, Mom. The librarian and the cleric
    turn their heads away, Mom's is on the zombie, and only the narrator looks straight up at him. His head moves along
    the row, and back again. His arm swings and a second red bed appears beside Mom's in the middle of the frame, above
    the caption band.
    Cast: Steve (the player), grown narrator, Mom, cleric, librarian. Effects: Steve's head panning along the row and
    back, arm swing, second red bed placed beside Mom's (pops in, no particles), glass roof hidden to the camera.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the four in a row; Steve's head already turning (from the librarian toward Mom); the librarian
                        turning its head away from him (the cleric 4 frames later); the camera already pushing in
      "counted" .. "twice"   pass 1: his head the librarian -> Mom, 955-967 (ON "twice" it is on Mom)
      "twice" .. "then"      pass 2: back, Mom -> the librarian, 968-979 (the MINOR finding: two passes before "then")
      "then" .. "brought"    he looks down through the gap at the free space beside Mom's bed (980-985)
      "one" (988)       his arm swings and THE SECOND RED BED IS THERE on 989 (C.bed2_at; pillow south, as he places
                        it), beside Mom's, mid-frame above the caption band; on screen through "bed" (995) and every
                        shot after
      "more" .. 1013    he looks at the narrator, the one who looks back (997-1005), and holds
    SHARED: the second bed (C.bed2_at here, nowhere else).
    NEIGHBOURS: before, gp20_nofit; after, gp22_step (he breaks the top step).
    RISKS (story "HE COUNTED US TWICE"): two actions in one shot, the count shown as the back of Steve's head turning:
      kept in one shot, each pass 12 frames (the re-voiced line leaves no more), the bed on the swing.
    STEVE'S HEAD AND THE CAPTION BAND (the minor finding asked to bring it ABOVE the band): not possible with the
      story's high over-the-shoulder lens and the bed above the band: a nearer head lands BELOW a farther bed in a
      frame looking down (a grid search of lens positions, scratch, found none with his head above the band and the
      bed above it too). Done instead: he is crouched all shot (sneaking at the edge of his staircase, ten blocks up:
      the story's sneak for the bed is there from frame 1) and GR21_CAM keeps his head box between the band and the
      Reels' bottom zone, y 72-85 %, every frame. His hand is empty when the bed appears (engine limit, the lead's
      note: the game's red_bed item has no sprite the engine can draw).
    NOW: Steve on top_step, sneaking from f0, head: the librarian (snap) -> Mom (eased to "twice") -> the librarian
      (968-979) -> the bed spot (980-985) -> the narrator (997-1005), attack on "one" (988), C.bed2_at(989); the four on
      row_1..4: the librarian and the cleric look at Steve on f0 and turn away (9 frames, the cleric from f0 + 4), the
      narrator tracks Steve all shot, Mom's body turned (C.reach_yaw, a 55-degree head turn) and C.on_zombie f0 -> f1;
      st.see_through(s, "tower_pod_roof"); GR21_CAM (26 mm f/4, ease_out push and a 0.08 tilt), focus on the
      narrator. Heroes: the four.
    MEASURED (probe / geo): the faces x 16-78 / y 29-45 % (librarian 65-78 / 29-38, cleric 52-64 / 31-40, narrator
      38-47 / 33-42, Mom 16-37 / 33-45), the narrator 5 degrees from the lens (face to it), the librarian and the
      cleric turned away (off 98-114); Mom 0.0 degrees off the zombie all shot; Steve's head box y 72.3-85.4 % (955 /
      967 / 979 / 989 / 1013), x 26-45; bed2 hidden 955-988, visible from 989, its middle at x 38 / y 57 %, its south
      half y 51 % (not blocked by the plug). Palette (990): every rule passes. Stills 956 / 967 / 979 / 984 / 989 /
      995 (zones) and the motion preview 955-1013 looked at (988 one red bed, 989 two).
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve", "gr")
    C.put(steve, f0, "top_step")
    row = {}
    for i, role in enumerate(ROW):
        c = C.actor(role, "gr")
        place = "row_%d" % (i + 1)
        if role == "mom":
            # row_4 faces north (yaw 180, at Steve); the zombie's eyes are 117 degrees from that, past the head's 70:
            # her body is turned (reach_yaw) so that her head reaches the zombie with a 55-degree turn
            C.put(c, f0, place, yaw=C.reach_yaw(C.P(place), C.zombie_eye, C.yaw(place), max_head=55.0))
        else:
            C.put(c, f0, place)
        row[role] = c
    lib, cle, narr, mom = (row[r] for r in ROW)
    # frame 1: the librarian and the cleric have been looking at him and turn their heads away (the cleric a beat
    # later); the narrator looks straight up at him all shot; Mom on the zombie
    for c, delay in ((lib, 0), (cle, 4)):
        p = c.pos_at(f0)
        c.look_at(f0, steve, ease=0)
        c.look_at(f0 + delay, (p.x - 3.0, p.y - 1.0, F + 1.6), ease=9)
    narr.look_at(f0, steve, ease=0)
    narr.track(f0, f1, steve, step=3, ease=1)
    C.on_zombie(mom, f0, until=f1)
    # the count, TWICE: his head along the row (the librarian -> Mom) by "twice", then back (Mom -> the librarian)
    # before "then"; then he looks down at the free space beside Mom's bed ("then" .. "brought"), swings on "one", and
    # the second bed is there on the next frame (from his sneaking eye the ray to the bed's cell passes under the plug:
    # towers); he looks at the narrator, the one who looks back, for the rest of the line
    t_twice, t_then, t_one = C.at(s, "twice"), C.at(s, "then"), C.at(s, "one")
    steve.sneak(f0)                    # crouched at the edge of his staircase, ten blocks up (and so his head
    #                                    stays under the caption band: standing, its box reaches into it)
    steve.look_at(f0, lib, ease=0)
    steve.look_at(f0, mom, ease=t_twice - f0)
    steve.look_at(t_twice + 1, lib, ease=t_then - t_twice - 2)
    spot = (C.P_.bed2.pos[0], C.P_.bed2.pos[1] - 0.5, F + 0.3)
    steve.look_at(t_then, spot, ease=5)
    swing = t_one
    steve.attack(swing)
    C.bed2_at(swing + 1)
    steve.look_at(swing + 9, narr, ease=8)
    st.use(s, steve, *row.values())
    st.see_through(s, "tower_pod_roof")
    C.cam(s, None, focus=narr.head, handheld=0.004, **GR21_CAM)
    for c in row.values():
        st.hero(s, c.name, c)
    C.lights(s, "tower")
