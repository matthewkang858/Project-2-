"""Leg Day, sequence PENS: the chicken pen and the cow pen at the village edge, golden light. Beats 4, 5, 6, 17
(shots pn04_farms, pn05_milk, pn06_told, pn17_cows), sky "gold". One function per shot; the contract is in
films/legday_common.py (tags "pn...", C.actor / C.narrator / C.cow / C.hen, C.cam, C.lights, st.use / st.hero).

STATUS: RE-TIMED for the client's narrator (Dec 2: am_adam x1.35, 1170 frames; the shoot of Nov 26 was on
am_michael's 1572) and the first review's findings fixed (viewer 6.5: three majors, three minors; motion 8: three
minors), then the second review's (7.5, Dec 2: pn17's second arrow on top of the first, major; pn17's frozen
opening, minor; pn05's empty bucket, minor: closed by acceptance, the docstrings corrected). EVERY FRAME NUMBER
IN THIS FILE IS THE RE-VOICED FILM'S (tools.legday_revoice --map gives old -> new). Each shot's docstring has its
NOW (what it does) and MEASURED (tools.legday_geo / tools.legday_pens_probe, the 540x960 / 16-sample stills with
--zones, tools.legday_palette, the 270x480 / 6-sample motion preview) lines. The sequence:
  pn04  143-206  from a block above eye height over the south fences: Kai among four hens, the cooked chicken at his
                 mouth on "chicken" 149 and the hens' heads up to him; from "farm" (153-173) the camera trucks east,
                 cranes up and pans to the cow pen; Zuri beside her cow tips the milk bucket up from 177, at her
                 mouth through "for protein shakes" (drinking over the cut), the camera pushing in
  pn05  207-244  the two-shot from the south, from above: the bucket at her face on the cut, lowered EMPTY on
                 "doesn't" 215, one swing at the cow on "fill" 224, FULL and straight back up by "up" 232; the cow's
                 head down to the bucket, then round to the lens
  pn06  245-277  low behind the narrator's right shoulder (his head and slim arm at the left, the redstone torch red
                 beside his fist): the loop goes on (empty 264, the tap 269, up again 271); on "them" 261 his head
                 turns to the village and he walks off past the lens (out of the frame by 273)
  pn17  717-789  low through the east fence from the road side, tilted down: the arrow in the post sharp (the pull
                 to the heads on "so" 747), four heads over the backs of two cows rump to rump, the nearest cow at
                 the lens; the heads turn up the road one after another from frame 1; on "hid" 759 the second arrow
                 thuds into the rail BESIDE the first and all four duck (the sneak), on "cows" 770 they peek up
                 again one after another (771-777) and re-aim once more to the cut

THE PLACE (films/legday_set.py, "THE PENS"; engine.animals pen_set): west of the exit road, south of the anvil wall.
  chicken_pen  ring x -23..-17, y 20..26, gate (-20, 20) on its south side; inside x -22..-18, y 21..25
  cow_pen      ring x -14..-7, y 20..26, gate (-11, 20); inside x -13..-8, y 21..25
  Anchors used: zuri_cow (-11.3, 22.5) (Zuri in pn04-pn06); the facing of hide_1 (east) for the four in pn17. Places
  of this file's own (the set's anchors kai_chickens, cow_milk_target, narrator_fence, hide_1..4, hide_cow_*_target
  are not SHARED; each move is explained at its constant): KAI_04, COW_MILK, EFE_06, COWS_17, HIDERS_17, ARROW_1/2.
  house_e stands at x -9..-4, y 12..18 (south-east of the cow pen): no camera east of x -9.2 south of y 18.5.
  (tools/legday_pens_map.py prints the blocks round the pens from above.)
  A fence is 1.0 high as drawn: a cow looks over it, hens need the lens above the top rail (animals' notes).
THE ANVIL WALL (x -4..-2, y 27..60, 18 high) stands north-east of the cow pen: every view of the cow pen from the
  south-west has it behind the cows (pn04 ends 3.0 high, looking down: it is a strip in the top ~10 %, under the
  Reels top bar; from eye height it filled 30-85 %); from due south it is out of frame.
THE MILK LOOP IS ONE CLOCK (the review): a drink takes the game's 32 ticks = 38 frames (players.drink's default),
  the empty bucket is used on the cow at once after, and the full one goes straight up again (_drink_ends): pn04
  drink 177-215 (at her mouth from 181; the bucket empties on "doesn't" 215, inside pn05), the tap on "fill" 224,
  226-264 the next drink (at her face by 230, "up" 232; still drinking over the cut into pn06), the tap on 269, from
  271 the next drink. Each twin of Zuri pre-rolls its drink 6 frames (zuri_pn2 / _pn3 are in no shot before), so the
  bucket is at her face on 207 and on 245, as on the frame before the cut.
  A DRINK FOLLOWS THE HEAD: players.drink poses the arm from the head's keys as they are when drink() is called; a
  look_at keyed after it leaves the bucket beside the ear (seen on a still in the shoot). Key the head first.
  A HELD BUCKET IS A FLAT SPRITE THAT LIES FLAT ON THE HAND (engine.players, the game's item-in-hand pose): with the
  arm down it is a level plate poking forward from the fist, so from any lens that also shows faces it is
  foreshortened: from 1.75 high the lowered EMPTY bucket was an edge-on dark stick (the first review), from 2.75
  (PN05_CAM) a dark grey slab, from 3.4 and 3.8 (the second review's tests) a slightly thicker slab. IT NEVER READS
  AS A BUCKET AT HER HIP, and no camera that keeps the faces cures it. "Empty" is carried in motion (accepted by the
  second review): the white milk bucket leaves her face (211-214), the cow's head dips to the dark thing at her hip
  (214-220), the white milk flashes back at the cow's face on the swing (223-224). At her mouth (the drink) the arm
  is up, the sprite stands up facing forward and reads within about 60 degrees of her facing. Hence ZURI_FACE
  (east-south-east: the cow's head in front of her for the tap, her right side and face toward the lenses in the
  south) and ZURI_FACE_04 (south-east, for pn04's camera).
THE SKY: "gold" (sun due east, 27 degrees). pn04-pn06 look north to north-east (the sun 60-90 degrees off the axis,
  from the right); pn17 looks west from the road (the sun behind the lens: front light on the faces turned to the
  road, the set builder's choice, kept).
CAMERAS: pn05 / pn06 are C.cam moves (pos -> pos1, ease_out: at speed on frame 1, the shot's own handheld); pn17's
  push is linear (it creeps on to the cut: the review found its end still). RE-VOICE: the shots are 0.67-0.80 of
  their old length, so each push is shortened to keep its approved speed (pn05 0.28 -> 0.21 block, pn06 0.2 ->
  0.16); pn17 keeps 0.2 block, now linear (0.066 block/s, under the old ease_out's 0.10 on its first frame).
  pn04 is _keyed_cam: Film.finalize bakes a camera's own location again from pos / pos1 and one ease, so a move with
  its own speed profile is a camera at the local origin (its keys = the handheld drift) parented to a keyed rig, and
  the aim an object target (engine.shots follows one). Both empties are named pn_rig_pn04_farms / pn_aim_pn04_farms.
TAGS (twins): one tag per shot (pn04: kai_pn, zuri_pn, hen_pn4h0..3, cow_pn4c0..1; pn05: zuri_pn2, cow_pn5; pn06:
  efe_pn, zuri_pn3, cow_pn6; pn17: steve/kai/zuri/ari_pn17, cow_pn17c0..2): held items never leak between shots.
LIGHT: C.lights(s, "gold", near=<point>, radius=8..10). No fill lights.
TOOLS (this sequence's own): tools/legday_pens_map.py (the blocks round the pens from above), tools/legday_pens_sheet.py
  (stills side by side), tools/legday_pens_probe.py (one gold build: per frame the heads, whole bodies, held items,
  the arrows' vertices and the torch in % of the frame; --pan: pn04's camera per frame). PREVIEW samples for
  render.py previews: 6 (legday_common.PREVIEW_SAMPLES).
"""

from engine import animals, shots
from films import legday_common as LC

# ---------------------------------------------------------------------------------------------------------------
# this sequence's own cameras, places and clocks
# ---------------------------------------------------------------------------------------------------------------
# beat 5: the two-shot from the south, 40 mm (the set's b05 at 50 mm had her at x 26 % and the cow's head at 82-90 %),
# 2.75 high looking down on her hands (the first review's keys, for the lowered empty bucket: from 1.75 it was an
# edge-on dark stick; from here it is a dark slab, still not a bucket, and 3.4 / 3.8 are no better (the second
# review): kept for the two faces and the cut from pn04, "empty" reads in motion), a slow push (at speed on 207;
# 0.21 block over the 38 frames: the approved 0.28 over 50 at the same speed)
PN05_CAM = dict(pos=(-10.6, 17.5, 2.75), pos1=(-10.615, 17.71, 2.735), target=(-10.85, 22.45, 0.85), lens=40.0,
                fstop=2.4)
# beat 6: behind the narrator's right shoulder from further back than the set's b06 (there his head was off the
# frame's left edge, x -67..14 %): his head and shoulder at the left, Zuri in the middle, the cow at the right. LOW
# (1.2, the review): at 1.45 the torch sat behind his fist in the caption band (y 66-72 %); from 1.2 with his body
# turned north-east (EFE_06_FACE) it stands beside his fist above the band. A slow push (0.16 block over the 33
# frames: the approved 0.2 over 41 at the same speed)
PN06_CAM = dict(pos=(-10.15, 17.2, 1.2), pos1=(-10.19, 17.36, 1.2), target=(-11.3, 22.3, 1.05), lens=30.0,
                fstop=2.4)
EFE_06 = (-11.05, 19.25)                  # the narrator at the cow pen's gate (narrator_fence is 0.5 east: from any
#                                           lens behind his right shoulder Zuri stood right behind his head there)
WALK_06 = 2                               # pn06: he sets off this many frames after "them" (out before 275)
EFE_06_FACE = (-9.6, 22.0)                # his body toward the cow (north-east), his right side and the torch hand
#                                           open to the lens; his head on Zuri (look_at)
# beat 17: from the road side through the east fence, low (1.1: the cows' backs cover the four to the chin), a slow
# LINEAR push (0.2 block, creeping to the cut); the post with its arrows in the foreground, the row of four heads
# beyond, between two cows' heads. Tilted down and 27 mm (the review: 43 % sky and faces of 52-61 px with the
# shoot's 26 mm aimed at z 1.4; the reviewer's 28 mm aimed at y 22.28 put Ari's head out to x 87 %)
PN17_CAM = dict(pos=(-4.1, 22.7, 1.1), pos1=(-4.3, 22.7, 1.1), target=(-10.4, 22.48, 0.6), lens=27.0, fstop=2.8)
# THE COWS: a cow's head is as high as a face, and three cows end to end facing one way put a head every 1.65 blocks:
# there is room for two players between two heads, never four (hide_1..4 put Zuri behind cow 2's head). So the two
# in front of the four stand RUMP TO RUMP along the fence (cow B facing south, cow C north): 3.1 blocks of backs with
# no head, a head at each end (B's looks at the lens). Cow A stands north of C, facing north, its rump at the frame's
# right edge. (x, y, facing toward x, y)
COWS_17 = ((-8.7, 25.1, -8.7, 27.0), (-8.7, 22.0, -8.7, 20.0), (-8.7, 23.3, -8.7, 25.0))      # A, B, C
HIDERS_17 = (("steve", -10.05, 21.85), ("kai", -10.75, 22.45), ("zuri", -10.05, 23.05), ("ari", -10.75, 23.65))
ARROW_1 = (-6.55, 22.4, 0.88)             # the first arrow in the east fence post (the x -7, y 22 post:
#                                           arrow_post_target, x -6.625..-6.375, y 22.375..22.625)
ARROW_2 = (-6.44, 22.14, 0.84)            # the second BESIDE it: in the upper rail just south of the post, ON the
#                                           rail's road face (the game's model: the arm x -6.5625..-6.4375, z 0.75..
#                                           0.94; hostiles.stick backs the entity 0.05 off the hit point, as the game
#                                           does). The second review: at (-6.55, 22.47, 0.74), 0.07 beside, 0.14 under
#                                           the first, both fletchings merged into one white tuft that twitched on "hid";
#                                           here they stand apart (the reviewer's (-6.5, 22.1, 0.86) moved onto the
#                                           rail's face along the flight line and 0.04 lower, off the chins)
ARROW_DIR = (-0.732, -0.659, -0.174)      # the way the arrows flew: from up the road to the NORTH-EAST (where the
ARROW_DIR_2 = (-0.782, -0.568, -0.259)    # patrol is; bearing 42 / 36 degrees south of west, 10 / 15 degrees down):
#                                           the shafts stand 35-41 degrees off the lens axis and lie along the near top
#                                           rail, the fletching under the cows' back line (the second's shaft passes
#                                           0.25 east of the post's road face). Before (bearing 55, 17.5 down, a little
#                                           higher) the fletching sat under Zuri's and Ari's chins and the second's at
#                                           x 90-97 % in the tilted-down camera (the first review); flown from due east,
#                                           straight at the lens, the first stub's showed two white X shapes
COW_MILK = (-10.3, 23.25)                 # the milked cow (pn04-pn06): cow_milk_target (-10.0, 23.3) moved 0.3 west,
COW_MILK_FACE = (-11.0, 20.5)             # its head beside her right shoulder, facing south-south-west
ZURI_HIP = (-11.35, 22.15, 0.75)          # her right hand lowered (the bucket at her hip) in pn05: the cow looks at it
DRINK = 38                                # frames of one drink: the game's 32 ticks (players.drink's default)


def _drink_ends(C):
    """THE MILK LOOP'S CLOCK: the frame the drink begun in pn04 empties the bucket = "doesn't" in pn05 (215): the
    bucket comes down empty on the word. The drink is the game's 38 frames, so it begins in pn04 on 177 (at her
    mouth from 181, through "for protein shakes" 183-200); pn05: the tap on "fill" 224, the next drink 226-264 (at
    her mouth on "up" 232, over the cut); pn06: the bucket empty on 264, the tap 269, up again from 271."""
    return int(C.T["pn05_milk"].at("doesn't"))


# beat 4: Kai at the EAST side of the chicken pen; Zuri and her cow on their pn05 places (zuri_cow, cow_milk_target)
KAI_04 = (-18.35, 22.7)
KAI_04_FACE = (-16.9, 21.0)               # toward the track's start: the cooked chicken face-on at his mouth (in
#                                           profile it is edge-on, a brown stick: scouted, legday_pens_pn04_farms_214)
ZURI_FACE = (-9.6, 21.7)                  # Zuri at zuri_cow faces east-south-east in pn05-pn06: the sun, the cow's head
#                                           in front of her (the tap), her right side (the bucket hand) and her face
#                                           (cheated) toward the lenses in the south. The lowered bucket lies flat on
#                                           her hand: a foreshortened slab from every lens that shows her face (THE
#                                           MILK LOOP above); up at her mouth it reads
# the four hens round Kai: (x, y, body facing toward x, y): beside and behind him, their faces or profiles to the
# lens as they look up at him (a hen between him and the lens shows it its back)
HENS_04 = ((-19.45, 22.45, -18.35, 22.7), (-19.35, 23.6, -18.35, 22.7), (-17.4, 23.85, -18.35, 22.7),
           (-17.25, 22.85, -18.35, 22.7))
ZURI_FACE_04 = (-9.4, 20.6)               # in pn04 she faces south-east: the high camera is south-WEST of her, and the
#                                           bucket at her mouth is a flat sprite facing forward: from 80 degrees off her
#                                           facing (ZURI_FACE) it was an edge-on sliver (the shoot's preview)
ZURI_CHEAT_04 = 50                        # degrees her head is cheated from ZURI_FACE_04 toward pn04's lens: the
#                                           drink holds the bucket along the head's yaw (plus 30 degrees inward), so
#                                           with 35 (the shoot's) the bucket at her mouth was 67 degrees off the lens
#                                           from the push's end (bearing -117 from her) and read as a thin sliver
#                                           against the cow's head (legday_pens_rv_pn04_farms_190, first version)
COW_B = (-8.6, 24.6, -11.0, 24.2)         # the second cow (pn04), at the back of the pen facing west
# THE TRACK: from a block above eye height (2.5) over the south fences, west -> east, the camera and its aim on keyed
# paths (_keyed_cam). RE-TIMED (64 frames, was 94): 143-153 slow on Kai and his hens (0.3 block east, "chicken" 149);
# 153-173 the truck (3.4 blocks east) craning up 0.6 with a pan of about 45 degrees to the cow pen (peak 3.6 degrees
# a frame on 163, monotone: no overshoot; Kai leaves the frame on 159, Zuri enters on 167, centred on 173, "cow" 170);
# 173-207 a slow PUSH in toward Zuri (0.6 block, the pan within 0.1 degree a frame: no bounce after the whip, the
# motion review) from 3.1 high looking down (the wall a strip at the very top, the viewer review: before it was a
# flat grey band over the top third). The push ends 35 degrees round from pn05's camera (bearing -117 against -82
# from Zuri). The shoot's keys (205 / 228 / 254 / 299) were the old film's frames: on the new ones the rig held its
# first key all shot and the pan never happened (the lead's note). WHY HIGH: from
# eye height or lower the top rail hides the hens and the anvil wall (x -4, y 27-60, 18 high) fills every view of the
# cow pen from the south-west (legday_pens_pn04_farms_250 / _281: grey stone over 60-85 % of the frame); from 2.5
# looking down on them the hens stand on the grass, the pen's grass is behind the faces and the wall is a strip at
# the top right (legday_pensvar_pn04_farms_214_v0 / _281_v0). WHY KEYED: a linear track was still between the pens on
# "cow" (the lead's note); with the camera on one ease the pan alone was 67 degrees in 28 frames.
PN04_PATH = (
    (143, (-17.1, 18.25, 2.5)),
    (153, (-16.8, 18.25, 2.5)),
    (173, (-13.4, 18.35, 3.1)),
    (207, (-13.1, 18.95, 3.0)),
)
PN04_AIM = (
    (143, (-18.4, 22.7, 0.9)),
    (153, (-18.22, 22.7, 0.9)),
    (173, (-11.2, 22.7, 0.65)),
    (207, (-10.95, 22.8, 0.6)),
)
PN04_LENS = (32.0, 2.6)


def _pchip(xs, ys, x):
    """Monotone cubic (Fritsch-Carlson) through (xs, ys) at x: no overshoot between keys, and the end slopes are
    the end segments' own (a path keyed this way is at speed on its first frame)."""
    n = len(xs)
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0.0] * (n - 2) + [d[-1]]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = max(j for j in range(n - 1) if xs[j] <= x)
    t = (x - xs[i]) / h[i]
    t2, t3 = t * t, t * t * t
    return ((2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h[i] * m[i] + (-2 * t3 + 3 * t2) * ys[i + 1]
            + (t3 - t2) * h[i] * m[i + 1])


def _keyed_empty(s, what, keys):
    """An empty "pn_<what>_<shot>" keyed on every frame of shot s (and one past its end) along keys = [(frame,
    point)], each coordinate a monotone cubic through them. Never rendered."""
    import bpy
    ob = bpy.data.objects.new("pn_%s_%s" % (what, s.name), None)
    s.film.collection.objects.link(ob)
    fr = [k[0] for k in keys]
    for f in range(s.frame_start, s.frame_end + 2):
        ob.location = [_pchip(fr, [k[1][i] for k in keys], f) for i in range(3)]
        ob.keyframe_insert("location", frame=f)
    shots._linearize(ob)
    ob.hide_render = True
    return ob


def _keyed_cam(C, s, path, aim, lens, focus=None, handheld=0.006):
    """A camera whose position AND aim follow keyed paths [(frame, point)] (monotone cubics: _keyed_empty), for a
    move that no single ease gives (pn04: slow on the hens, the truck and pan between the pens, slow on the cows).
    engine.shots bakes a camera's own location again in Film.finalize (pos -> pos1 with one ease), so the camera is
    C.cam'd at the local origin (its own keys = the handheld drift only, seeded by the shot name as always) and
    parented to a keyed rig; the aim is an object target, which engine.shots follows. Returns the spec C.cam used."""
    rig = _keyed_empty(s, "rig", path)
    spec = C.cam(s, None, focus=focus, handheld=handheld, pos=(0.0, 0.0, 0.0), target=_keyed_empty(s, "aim", aim),
                 lens=lens[0], fstop=lens[1])
    s.camera.parent = rig
    return spec


def _path_at(keys, f):
    """A keyed path's point at frame f (as _keyed_empty keys it; no handheld)."""
    fr = [k[0] for k in keys]
    return tuple(_pchip(fr, [k[1][i] for k in keys], f) for i in range(3))


def pn04_farms(st, s, C, nar):
    """BEAT 4  "There's a chicken farm, and a cow farm for protein shakes."   frames 143-206 (64 f, 2.67 s), sky gold.
    Words: There's 145, a 148, chicken 149, farm 156, and 168, a 169, cow 170, farm 176, for 183, protein 185,
    shakes 193. (The shoot's film: 205-298, 94 f; every frame below is the re-voiced film's.)

    STORY: About 3.6 s. One slow low sideways track along the fences. First the chicken pen: Kai stands among four
    chickens and lifts a cooked chicken to his face while the live chickens turn their heads up to watch him. The move
    carries on to the cow pen: Zuri stands beside a cow and tips a milk bucket up to her face. Both players in profile
    cheated toward the lens.
    Cast: Kai, Zuri, four chickens, two cows. Effects: cooked chicken held, milk bucket held, eat and drink arm pose,
    oak fences and fence gates, chicken head turns.

    MUST BE SEEN, ON WHICH WORD
      frame 143       the track already moving (at speed on frame 1), Kai among the hens
      "chicken" 149 .. "farm" 156   Kai with the cooked chicken at his mouth, the hens' heads turned up to him
      "cow" 170 .. "farm" 176       the move reaching the cow pen (the STORY'S ORDER: the cow farm on its words)
      "protein shakes" 185-200      Zuri with the milk bucket tipped up at her mouth beside the cow
      both players cheated toward the lens (C.to_lens: a face in strict profile shows a blank cheek)
    SHARED: none. Zuri on zuri_cow and her cow on COW_MILK, as in pn05 / pn06 (the three shots cut together).
    NEIGHBOURS: before, sq02_reps (the stone row); after, pn05_milk (Zuri and the cow, close, from above).
    BEFORE (the stub): the set's b04 linear track at eye height (1.45) was between the pens on "cow" (Kai at x -88 %,
      Zuri at 203 %); from eye height the top rail hid the hens and the anvil wall filled the cow pen's frames
      (60-85 % grey stone); Kai frontal had the cooked chicken over his face, in profile an edge-on brown stick.
    RE-VOICE (the lead's note, verified): PN04_PATH / PN04_AIM were keyed on the old frames 205-299, so on 143-206 the
      rig held its first key all shot (the camera stayed on Kai, Zuri at x 458 % on "cow farm"); DRINK_ENDS was the
      old absolute 303 (pn05's milk() raised: a stand-in in every build). Both re-keyed on the words. Also found here:
      the head turn to the lens (lift - 2) fell ON the first frame (143), over the first look; Zuri's look was aimed
      at the camera's place on "cow" while the drink is seen from the push's end (see ZURI_CHEAT_04).
    NOW: PN04_PATH / PN04_AIM through _keyed_cam, 32 mm f/2.6, from 2.5 high over the south fences (THE TRACK above):
      143-153   a slow truck east (0.3 block) on Kai at KAI_04 (the chicken pen's east side), looking at the east hen
                cheated 30 degrees to the lens (his face, not the top of his head: the viewer review); 144-149 his head
                to the lens and the cooked chicken up (players.eat from 145, the game's bob), at his mouth on "chicken"
                149 and through "farm"; lowered 164-168 (he lets go: the game allows it), out of the frame by then; the
                hens' heads come up to him 144-155, one after another, and stay on him (track)
      153-173   the truck and crane (3.4 blocks east, 2.5 -> 3.1 high) with the pan to the cow pen (Kai out on 159,
                the blur of the pens' gap 160-166, Zuri in on 167, centred 173); the focus pulls from Kai to Zuri
                160-172 ("and" - 8, 0.5 s)
      173-206   the push in on Zuri at zuri_cow facing south-east (ZURI_FACE_04), her head round to the lens from 158
                (cheated ZURI_CHEAT_04 = 50 degrees), the milk bucket at her hip on "cow farm"; from 177 it goes up
                (the game's 38-frame drink, ending on "doesn't" in pn05: _drink_ends), at her mouth from 181 through
                "for protein shakes", drinking over the cut; her cow beside her (COW_MILK, idle), a second cow behind
                (COW_B)
      hero "farmers" = Kai and Zuri (one hero: never both in the frame).
    KNOWN: the pan is a whip (45 degrees in 20 frames, peak 3.6 degrees a frame) where the shoot's was 50 in 26
      (peak 3.0): the shot is 64 frames and the chicken and the cow farm each need their words; it falls on "farm ...
      and a" (156-169). Kai's face is covered by the chicken from 147 to 160 (the eating carries "chicken").
    MEASURED: tools.legday_pens_probe (pan): camera 143-153 +0.1..+0.2 degrees a frame, 154-172 the pan (peak -3.57
      on 163), 174-206 -0.02..-0.08; Kai eyes x 51.8 % y 37 % on 143 (52 degrees off the lens: the hen look; his face
      reads on 143-147 in the preview, the top of his head before the shallower look), 48.9 % on 149, face 91 px,
      the chicken over his face (x 37-53 %, y 33-43 %); Zuri on 176: eyes x 49 % y 36 %, 89 px, the bucket at her hip
      y 50-55 %; her cow's eyes x 69 % y 39 %; on 190 Zuri 21 degrees off the lens, the bucket at her mouth x 47-61 %
      y 32-44 %; on 206 Zuri x 44 % y 35 %, 102 px. Motion (270x480, 6 samples, every second frame): Kai's face on
      143-147, the chicken up on 147-149, the hens' heads up, the pan's blur 159-166, Zuri in on 167, sharp by 171,
      the bucket up 177-181 and at her mouth to the cut; the anvil wall's shaded face over the top ~22 % of the cow
      half (two thirds of it under the Reels top bar). Stills
      (540x960, 16 samples, zones): out/test/legday_pens_rv_pn04_farms_149_zones.png (the chicken at his mouth among
      the hens, their heads up), legday_pens_rv3_pn04_farms_176_zones (Zuri beside her cow, her face to the lens, the
      bucket at her hip; the lit wall in the top ~20 %, mostly under the top bar), legday_pens_rv2_pn04_farms_190_zones (the white milk bucket at her mouth on
      "protein shakes", in front of the cow's head; the first version at 35 degrees showed it as a thin sliver:
      legday_pens_rv_pn04_farms_190). tools.legday_palette @190: every check ok, hero 'farmers' x 35-56 %, y 29-41 %,
      100 % inside; stone G/R 0.96.
    """
    f0, f1 = s.frame_start, s.frame_end
    kai = C.actor("kai", "pn")
    C.put(kai, f0, KAI_04, toward=KAI_04_FACE)
    zuri = C.actor("zuri", "pn")
    C.put(zuri, f0, "zuri_cow", toward=ZURI_FACE_04)
    hens = []
    for i, (x, y, tx, ty) in enumerate(HENS_04):
        h = C.hen("pn4h%d" % i)
        h.place(f0, (x, y, 0.0), LC.yaw_to((x, y), (tx, ty)))
        hens.append(h)
    cow = C.cow("pn4c0")
    cow.place(f0, C.stand(COW_MILK), LC.yaw_to(COW_MILK, COW_MILK_FACE))
    cow_b = C.cow("pn4c1")
    cow_b.place(f0, (COW_B[0], COW_B[1], 0.0), LC.yaw_to(COW_B[:2], COW_B[2:]))
    lift = C.at(s, "chicken") - 4                 # 145: the cooked chicken at his mouth on "chicken" 149
    down = C.at(s, "farm") + 8                    # 164: lowered (he stops eating: the game lets go), mid-pan
    # Kai: looking at a hen on the cut (cheated to the lens), then the chicken up to his mouth through "chicken farm",
    # then back down to the hens as the camera pans away
    kai.hold("cooked_chicken")
    hen = HENS_04[3]                              # his first look: toward the east hen, shallow (z 1.3: at its head,
    #                                               0.6 showed the top of his head to this high lens) and cheated to
    kai.look_at(f0, C.to_lens(kai, f0, (hen[0], hen[1], 1.3), _path_at(PN04_PATH, f0), degrees=30), ease=0)
    kai.look_at(lift - 1, C.to_lens(kai, lift, (KAI_04_FACE[0], KAI_04_FACE[1], 1.7), _path_at(PN04_PATH, lift),
                                     degrees=30), ease=5)       # the lens: his face before the chicken goes up
    kai.eat(lift, down)
    kai.look_at(down + 4, (KAI_04[0] - 0.9, KAI_04[1] + 0.6, 0.6), ease=8)
    # the hens peck-look at the ground, then their heads come up to him as the chicken goes up (one after another)
    for i, h in enumerate(hens):
        x, y = HENS_04[i][:2]
        h.look_at(f0, ((x + KAI_04[0]) / 2.0, (y + KAI_04[1]) / 2.0, 0.0), ease=0)
        h.look_at(lift - 1 + 2 * i, kai, ease=5)
        h.track(lift + 5 + 2 * i, f1, kai, step=4, ease=4)
    # Zuri with her milk bucket beside the cow, the drink on "protein shakes" on the game's clock (177-215)
    drink = _drink_ends(C) - DRINK                # 177: at her mouth from 181, through "for protein shakes"
    zuri.hold("milk_bucket")
    zuri.look_at(f0, cow, ease=0)                 # (out of the frame until the pan)
    turn = C.at(s, "and") - 10                    # 158: her head off the cow and round toward the lens before the pan
    zuri.look_at(turn, C.to_lens(zuri, turn, (ZURI_FACE_04[0], ZURI_FACE_04[1], 1.55),
                                 _path_at(PN04_PATH, C.at(s, "for")), degrees=ZURI_CHEAT_04), ease=8)
    zuri.drink(drink)                             # at her mouth from 181 (before "for" 183), lowered 211-215 (pn05)
    cow.look_at(f0, zuri, ease=0)
    cow.idle(f0, f1, seed=2)
    cow_b.idle(f0, f1, seed=5)
    st.use(s, kai, zuri, *hens, cow, cow_b)
    _keyed_cam(C, s, PN04_PATH, PN04_AIM, PN04_LENS, focus=kai.head)
    s.focus(zuri.head, at_s=s.film.seconds(C.at(s, "and") - 8), rack_s=0.5)     # 160-172: the pull with the pan
    st.hero(s, "farmers", kai, zuri)              # one hero: Kai until the pan, Zuri after it (never both in frame)
    C.lights(s, "gold", near=(-15.0, 22.0, 1.0), radius=10.0)


def pn05_milk(st, s, C, nar):
    """BEAT 5  "Milk doesn't even fill you up."   frames 207-244 (38 f, 1.58 s), sky gold.
    Words: Milk 209, doesn't 215, even 220, fill 224, you 229, up 232. (The shoot's film: 299-348, 50 f.)

    STORY: About 2.4 s. Portrait of Zuri and one cow, both cheated toward the lens. She lowers the bucket from her face
    and it is empty. She taps the cow with it once, one arm swing, and the bucket is full of milk again and goes
    straight back up to her face. One bucket, one cow, no end. The cow turns its head and looks into the lens.
    Nothing lies on the ground.
    Cast: Zuri, one cow. Effects: held bucket swapping between milk bucket and empty bucket, drink arm pose, one arm
    swing at the cow, cow head turn to the lens.

    MUST BE SEEN, ON WHICH WORD
      frame 207       the milk bucket at her face (drinking, moving)
      "doesn't" 215   the bucket lowered: EMPTY (the swap from milk_bucket to bucket as she finishes drinking)
      "fill" 224      one arm swing at the cow: the bucket is FULL again (animals.milk: the swing ON its frame)
      "up" 232        the full bucket straight back up at her face
      the cow         turns its head and looks into the lens (by "up"); nothing lies on the ground
    SHARED: none (zuri_cow, COW_MILK: the same places as pn04 and pn06).
    NEIGHBOURS: before, pn04_farms; after, pn06_told (the same loop over the narrator's shoulder).
    RISKS (story): "the empty and full bucket are two small held sprites. Stage the bucket toward the lens in the
      portrait and make the swap on the tap." A flat item lies along the hand: edge-on from the side, readable from
      behind or above (CONTRACT).
    RE-VOICE: 8 frames from the cut to "doesn't", 9 from "doesn't" to "fill", 8 from "fill" to "up" (the shoot had
      10 / 14 / 11). The drink still ends on the game's clock, now ON "doesn't" (_drink_ends: the lead's note had the
      old absolute 303, which made milk() raise). Her look at the cow could no longer start AFTER the bucket was down
      (215 + 4, ease 8, would have reached the cow on 227, after the tap on 224): it now starts on 213 and is on the
      cow by 219. The cow's idle (f0 .. fill - 4 = 13 frames) is under engine.animals' 14-frame minimum and did
      nothing: the cow now looks down at the empty bucket instead (214-220). The push is 0.21 block (0.28 over 50
      frames before: the same speed).
    THE FIRST VIEWER REVIEW (major): on "doesn't" the empty bucket was a dark edge-on stick from 1.75 high. PN05_CAM
      went to 2.75 high looking down (the reviewer's keys). THE SECOND REVIEW (minor, confirmed on
      legday_pens_rv_pn05_milk_215 and its 3x crop): from 2.75 the lowered bucket is a flat dark-grey slab with stepped
      edges, NOT a bucket (the shoot's report said it read as a bucket: it does not); the reviewer's renders from 3.4
      and 3.8 high are the same slab, a little thicker, with both faces more top-down. The game draws a flat item
      lying level on the hand, so no camera closes it. CLOSED BY ACCEPTANCE: "empty" reads in motion (the white milk
      leaves her face on 211-214, the cow's head dips to the dark thing at her hip 214-220, the white milk is back on
      the swing 223-224). No code change: PN05_CAM stays 2.75 (the faces, the cut from pn04).
    NOW: PN05_CAM, 40 mm f/2.4 from the south, 2.75 high, a slow push (0.21 block, ease_out); Zuri (zuri_pn2) on
      zuri_cow facing east-south-east (ZURI_FACE), her head cheated 35 degrees to the lens; the cow (cow_pn5) on
      COW_MILK facing south-south-west, its head beside her right shoulder.
      207-211   the milk bucket at her mouth on the cut (the drink pre-rolled from 201), "Milk" 209
      211-215   lowered: EMPTY from 215 ("doesn't"; animals.milk's bucket: at her hip a dark slab, the white gone
                from her face), the cow's head down to it 214-220
      213-219   her head round to the cow
      222-224   one arm swing at the cow's head: on "fill" 224 the milk bucket again (animals.milk)
      225-264   her head back to the lens (225-231), the drink from 226 (the head first: the drink follows the head's
                keys), at her mouth by 230, "up" 232, drinking over the cut (pn06 ends it on 264); the cow's head round
                to the lens 225-233
      heroes zuri, cow.
    MEASURED: tools.legday_pens_probe: 207 Zuri eyes x 33 % y 34 %, face 105 px, the bucket at her mouth x 31-47 %
      y 28-40 %; 215 the empty bucket at her hip x 28-52 % y 51-56 %; the cow's eyes x 65 % y 41 %, 103 px; 224 the
      swing (bucket x 38-48 % y 32-47 %); 232 the cow 2.3 degrees off the lens, 244 0.2. Stills (540x960, 16 samples,
      zones): out/test/legday_pens_rv_pn05_milk_215_zones.png (the empty bucket at her hip: a flat dark-grey slab,
      not legible as a bucket; the cow's head down to it), _224_zones (the swing: her arm and the white milk bucket
      at the cow's face), _232_zones (the full bucket at her mouth, the cow's face square to the lens).
      tools.legday_palette @232:
      every check ok (zuri x 20-44 %, y 26-39 %; cow x 55-78 %, y 33-46 %; both 100 % inside; stone G/R 0.95).
      Motion (270x480, 6 samples, every frame): the bucket at her mouth 207-211, lowered 211-215, the dark slab (the
      empty bucket) at her hip and her head to the cow 215-221 (the cow's head down to it), the swing 222-224 (the
      white milk bucket at the cow's face on 223-224), up 226-230, the cow's face to the lens from 230, the drink's
      bob to the cut.
    """
    f0, f1 = s.frame_start, s.frame_end
    zuri = C.actor("zuri", "pn2")
    C.put(zuri, f0, "zuri_cow", toward=ZURI_FACE)
    cow = C.cow("pn5")
    cow.place(f0, C.stand(COW_MILK), LC.yaw_to(COW_MILK, COW_MILK_FACE))
    cam = PN05_CAM["pos"]
    fill = C.at(s, "fill")                        # 224
    ahead = C.to_lens(zuri, f0, (ZURI_FACE[0], ZURI_FACE[1], 1.55), cam, degrees=35)
    zuri.look_at(f0, ahead, ease=0)
    empty = _drink_ends(C)                        # 215 "doesn't": pn04's drink ends (the game's clock): EMPTY
    animals.hand_item(zuri, "milk_bucket", f0, empty)
    zuri.drink(f0 - 6, empty - 4)                 # (pre-rolled: the bucket already AT her face on 207, as on 206;
    #                                               lowered 211-215: down and empty on "doesn't")
    zuri.look_at(empty - 2, cow, ease=6)          # she looks at the cow with the empty bucket (213-219) ...
    animals.milk(zuri, fill, empty, f1 + 1)       # ... one swing at it on "fill" 224: a milk bucket again
    zuri.look_at(fill + 1, ahead, ease=6)         # (the head BEFORE the drink: the drink pose follows the head's keys)
    zuri.drink(fill + 2)                          # 226-264: straight back up, at her face by 230, "up" 232
    # the cow: on Zuri, its head down to the empty bucket as she lowers it, then round to the lens after the tap
    cow.look_at(f0, zuri, ease=0)
    cow.look_at(empty - 1, ZURI_HIP, ease=6)      # 214-220: down at the empty bucket at her hip
    cow.look_at(fill + 1, cam, ease=8)            # looking into the lens from 233, on "up" 232
    st.use(s, zuri, cow)
    C.cam(s, None, focus=zuri.head, **PN05_CAM)
    st.hero(s, "zuri", zuri)
    st.hero(s, "cow", cow)
    C.lights(s, "gold", near=(-11.0, 22.0, 1.0), radius=8.0)


def pn06_told(st, s, C, nar):
    """BEAT 6  "I haven't told them."   frames 245-277 (33 f, 1.38 s), sky gold.
    Words: I 247, haven't 249, told 254, them 261. The pause after it is the story's turn ("But I'm a redstoner").
    (The shoot's film: 349-389, 41 f.)

    STORY: About 2.0 s. Over the narrator's shoulder at the fence, his thin arm and the glow of the redstone torch in
    the foreground. In the middle distance Zuri milks the cow and drinks again, the same loop. The narrator watches
    for a beat, then turns his head away toward the village and walks out of frame. The cow keeps looking at the
    lens.
    Cast: Narrator (Efe, slim-arm model), Zuri, one cow. Effects: redstone torch held and glowing, milk bucket and
    empty bucket held, drink arm pose, oak fence.

    MUST BE SEEN, ON WHICH WORD
      frame 245       the narrator's shoulder, thin arm and torch in the foreground, Zuri's loop going on
      "told" 254      he watches (head on Zuri); "them" 261 he turns his head away toward the village
      263-274         he walks out of frame (nothing important in the last 3 frames, 275-277: he is gone by 273)
      the cow         keeps looking at the lens
    SHARED: none (EFE_06, zuri_cow, COW_MILK).
    NEIGHBOURS: before, pn05_milk; after, sq07_bench (he plants his torch at the bench: "But I'm a redstoner").
    BEFORE (the stub): from the set's b06 his head was off the frame's left edge (x -67..14 %) and the cow's head at
      the right edge (x 82 %); at narrator_fence, any lens behind his right shoulder had Zuri right behind his head.
    RE-VOICE: 1.38 s, one action and its hold (the lead's rule): the turn on "them" and the walk out. The loop's clock
      comes from pn05 (264 empty, 269 tap, 271 up again). The walk starts on "them" + 2 = 263 (WALK_06; the shoot's
      + 3 would leave him in the frame until 275, the first of the last three frames).
    THE VIEWER REVIEW (major; the motion review's minor the same): the redstone torch was a ~20 px red speck behind his
      fist in the caption band (y 66-72 %), no glow in daylight. Now the reviewer's keys: the camera low (1.2,
      PN06_CAM) and his body turned north-east toward the cow (EFE_06_FACE): the torch stands red beside his fist
      above the band.
    NOW: PN06_CAM, 30 mm f/2.4 behind his right shoulder at 1.2, a slow push (0.16 block, ease_out); the narrator
      (efe_pn, the glowing redstone torch in his right hand) at EFE_06, the cow pen's gate, facing the cow; his head
      and shoulder big and soft at the left, his slim right arm with the torch beside his fist (head x 59-62 %, y
      58-59 %); Zuri (zuri_pn3) in the middle, the cow (cow_pn6) at the right looking into the lens all shot. The
      focus on Zuri.
      245-260   Zuri drinking (pre-rolled from 239: at her mouth on the cut), lowered 260-264 (pn05's drink)
      262-269   her head to the cow, the empty bucket on 264, the tap on 269 (animals.milk), up again from 271 (the
                head first)
      245-258   he watches her; on "them" 261 (259-265) his head turns over his right shoulder toward the village:
                his face to the lens; from 263 he walks off south-south-west at the game's walk (4.3 blocks/s), past
                the lens on its left: his head is out of the frame on 270, all of him by 273
      heroes zuri, narrator.
    MEASURED: tools.legday_pens_probe: 254 his head x -4..40 % (eyes 20 %), 2.2 blocks; the torch's head x 60 % y 59 %
      (the sprite y 57-65 %), nothing in front of it; Zuri eyes x 51 % y 41 %, 75 px; the cow's eyes x 75 % y 47 %,
      0.5 degrees off the lens (head x 67-86 %); 264 his face 39 degrees off the lens (the turn); 270 his body
      x ..11 %, 272 ..3 %, 274 out. Stills (540x960, 16 samples, zones): out/test/legday_pens_rv_pn06_told_254_zones.png
      (watching: the red torch beside his fist above the band, Zuri drinking, the cow at the lens),
      legday_pens_rv_pn06_told_265_zones.png (the turn: his face to the lens in the blur of the walk, Zuri with the
      empty bucket at her hip, edge-on from this low lens for the 5 frames before the tap). tools.legday_palette
      @254: every check ok, zuri x 45-59 % 100 % inside; narrator x 1-38 % 78 % inside (an over-the-shoulder head:
      the frame's edge cuts it, as it should).
      Motion (270x480, 6 samples, every frame): he watches 245-260 (Zuri drinking); his head turns 259-265 (his face
      to the lens 262-264); he walks out past the lens 264-272 (a sliver on 272, gone on 273); the tap on 267-269 and
      up again from 271; 273-277 Zuri drinking in the wide frame (sky the top 40 %): the hold before "But I'm a
      redstoner", nothing new in the last three frames.
    """
    f0, f1 = s.frame_start, s.frame_end
    efe = C.narrator("pn")
    a = C.put(efe, f0, EFE_06, toward=EFE_06_FACE)
    zuri = C.actor("zuri", "pn3")
    C.put(zuri, f0, "zuri_cow", toward=ZURI_FACE)
    cow = C.cow("pn6")
    cow.place(f0, C.stand(COW_MILK), LC.yaw_to(COW_MILK, COW_MILK_FACE))
    cam = PN06_CAM["pos"]
    cow.look_at(f0, cam, ease=0)                  # it keeps looking at the lens (as at the end of pn05)
    ahead = C.to_lens(zuri, f0, (ZURI_FACE[0], ZURI_FACE[1], 1.55), cam, degrees=35)
    zuri.look_at(f0, ahead, ease=0)
    ends = C.T["pn05_milk"].at("fill") + 2 + DRINK            # 264: pn05's drink ends (the game's clock)
    animals.hand_item(zuri, "milk_bucket", f0, ends)
    zuri.drink(f0 - 6, ends - 4)                              # (pre-rolled: at her face on 245, as on 244)
    zuri.look_at(ends - 2, cow, ease=6)
    animals.milk(zuri, ends + 5, ends, f1 + 1)                # 269: the tap
    zuri.look_at(ends + 6, ahead, ease=6)                     # (the head first: the drink pose follows it)
    zuri.drink(ends + 7)                                      # 271: and up again
    # the narrator: watching her over the fence, then on "them" his head round to the village (south-east, over his
    # right shoulder: his face to the lens) and he walks off toward it, out past the lens on the left
    efe.look_at(f0, zuri, ease=0)
    turn = C.at(s, "them")                                    # 261
    efe.look_at(turn - 2, (a[0] + 2.5, a[1] - 3.0, 1.5), ease=6)
    away = [a, (a[0] - 0.1, a[1] - 0.9, a[2]), (a[0] - 0.3, a[1] - 3.4, a[2])]   # 1.0 clear of the lens
    efe.walk(turn + WALK_06, away, speed=4.3)                 # the game's walk: out of the frame before 275
    st.use(s, efe, zuri, cow)
    C.cam(s, None, focus=zuri.head, **PN06_CAM)
    st.hero(s, "zuri", zuri)
    st.hero(s, "narrator", efe)
    C.lights(s, "gold", near=(-11.0, 21.0, 1.0), radius=8.0)


def pn17_cows(st, s, C, nar):
    """BEAT 17  "Pillagers have crossbows, so everyone hid behind the cows."   frames 717-789 (73 f, 3.04 s), sky
    gold. Words: Pillagers 719, have 727, crossbows 731, so 747, everyone 750, hid 759, behind 763, the 769, cows 770.
    (The shoot's film: 997-1102, 106 f.)

    STORY: About 3.0 s. Low shot through the cow pen fence: Steve, Kai, Zuri and Ari packed behind three cows in the
    sneak pose, only their heads showing over the cows' backs and all turned toward the road. One arrow is stuck in
    the fence post and a second thuds in beside it. The nearest cow looks at the lens, unbothered.
    Cast: Steve, Kai, Zuri, Ari, three cows. Effects: player sneak pose, two arrows stuck in a fence post, one
    arriving in shot, oak fence.

    MUST BE SEEN, ON WHICH WORD
      frame 717       already alive: the camera moving, the first arrow stuck in the post
      "crossbows" 731   the arrow in the post (the link to rd16's arrows: the story's risk)
      "hid" 759 .. "cows" 770   the second arrow THUDS in beside the first (it shakes 7 ticks), the four duck behind
                      the cows' backs and peek up again on "cows"; the nearest cow looking at the lens
    SHARED: none (HIDERS_17, COWS_17, ARROW_1/2 on arrow_post_target's post).
    NEIGHBOURS: before, rd16_punch (the runners stopped by three arrows in the road: a jump of place); after,
      tp18_lever (the wall top).
    FALLBACK CHOSEN (the set builder, measured): STANDING behind the cows, filmed from low so the cows cover them to
      the neck (the story's own fallback); the sneak is the duck on "hid".
    RE-VOICE (the lead's note, verified): the re-aims f0 + 14 + 9i / f0 + 40 + 7i were spaced for 106 frames: on 73
      they fell after the duck (757-778), out of frame order with it, and over the peeks. Now f0 + 8 + 5i (ease 8) and
      f0 + 22 + 5i (ease 6): all done by 760, before the heads go down on 762. The peek moved from "cows" - 1 to
      "cows" + 1 (771-777): ducked 11 frames (760-771) instead of 9. (The first set is now f0 + 3i: the second
      review, below.)
    THE REVIEWS: viewer (major) the gag was a thin strip (43 % sky, faces 52-61 px at y 47 %): the camera tilts down
      (aim z 0.6) at 27 mm, the heads now at y 33-40 %, the sky the top third (the reviewer's 28 mm aimed at y 22.28
      put Ari's head out to x 87 %: aim y 22.48 and 27 mm keep all four inside). The arrows (viewer: fletching under
      Zuri's and Ari's chins, the second's at x 90 %): ARROW_1/2 lower and flatter, along the near top rail. Motion
      (minor): the shot ended still after the last peek: one more staggered re-aim (778-790) and a LINEAR push (it
      creeps on to the cut).
    THE SECOND REVIEW (7.5): (major, confirmed on legday_pens_rv2_pn17_cows_778 / rv_765 and the preview 757-767) the
      second arrow landed 0.07 beside and 0.14 under the first: both fletchings merged into ONE white tuft that
      twitched on "hid", no second arrow "beside it". ARROW_2 is now in the upper rail just south of the post, on the
      rail's face (the reviewer's point moved onto the face along the flight line, 0.04 lower): two arrows apart.
      (minor, confirmed: the objects fingerprint was the same on 717-723, 0.01-0.06 % of pixels changing) the shot
      opened on a frozen tableau for half a second: the first re-aims now start ON frame 1, staggered 3 frames
      (f0 + 3i, 717 / 720 / 723 / 726; the reviewer's f0 + 1 + 3i keyed the first a frame later), from a look nearer
      the lens on the cut (y + 2.5: faces 5-21 degrees off the lens on 717, were 13-28) so the turn up the road is
      about 18 degrees, not the shoot's 11 (on the soft heads 11 hardly showed: 0.13-0.19 % changing in a first try).
    NOW: PN17_CAM, 27 mm f/2.8 from the road side at 1.1, a slow linear push (0.2 block).
      the cows   COWS_17: B (cow_pn17c1) and C (c2) RUMP TO RUMP along the east fence in front of the four: 3.1 blocks
                 of backs with no head; B's head at the left looks into the lens all shot (the nearest cow,
                 unbothered); C's head at the right edge and A (c0, north of C) idle
      the four   HIDERS_17 in two staggered rows, heads side by side over the backs, each turned up the road to the
                 north-east (where the volleys come from): on the cut toward the road, faces near the lens, and
                 from frame 1 turning up the road one after another (717-734, about 18 degrees), back 739-760
      717-740    the focus on the arrow in the post (ARROW_1: a shaft along the top rail, its fletching at the right),
                 the link to rd16's arrows; on "so" (740-752) the focus pulls to the heads
      759        "hid": the second arrow thuds into the rail BESIDE the first, left of the post (hostiles.stick, shaking
                 7 ticks, soft in the foreground) and all four duck behind the cows 760-762 (the sneak), heads down
                 762-766
      771-777    "cows": they peek up again one after another (sneak off, 2 frames apart), heads up the road; 778-790
                 one more re-aim each (the last eases past the cut)
      hero "hiding" = the four.
    MEASURED: tools.legday_pens_probe 717 / 778: eyes Steve x 35 %, Kai 50 %, Zuri 63 %, Ari 74-75 % at y 37-38 %,
      faces 55-63 px (the shoot's 52-61; heads x 28-81 %), none blocked; off the lens on 717 Steve 5, Kai 10, Zuri 17,
      Ari 21 degrees, Steve 7.9 on 719 and 14.3 on 721 (moving from frame 1), all 23-38 after the turn (730-738);
      cow B's eyes x 13-15 %, 32 degrees off the lens; ducked on 765 all four blocked by the cows' bodies. The arrows
      (vertices, 778): the first x 31-73 %, y 44-53 %; the second x 16-49 %, y 44-55 % (its shaft runs down-left into
      the rail). The fletchings in the 540 still: two X shapes apart, the second at x 31-48 %, the first at x 54-73 %,
      both y 43-52 % (over the cows' backs, under the chins, above the caption band).
      Stills (540x960, 16 samples, zones): out/test/legday_pens_fx_pn17_cows_765_zones.png (ducked: the two arrows
      side by side, the second's shaft into the rail left of the post), legday_pens_fx_pn17_cows_778_zones.png (the
      four peeking again, all inside the safe area; the two arrows soft in the foreground; cow B at the lens),
      legday_pens_rv3_pn17_cows_731_zones.png (the arrow sharp along the top rail on "crossbows", the heads soft
      beyond; the first arrow and the camera are unchanged since). tools.legday_palette @778: every check ok, hero
      'hiding' x 30-81 %, y 33-39 %, 100 % inside; planks ok; @717 every check ok (x 31-80 %, the faces near the
      lens, the arrow sharp). Front light (the sun behind the lens), kept.
      Motion (270x480, 6 samples, EVERY frame): the four heads turning 718-734 one after another (pixels changing
      0.14-0.29 % a frame on 718-730, were 0.01-0.06 %; the objects fingerprint differs from 718), the arrow sharp to
      743, the heads sharp from 751, the second arrow appears on 759 beside the first and shakes to 767, Steve down on
      760, Kai and Zuri on 761, Ari on 762, the peeks 771-777, the re-aims to the cut.
    """
    f0, f1 = s.frame_start, s.frame_end
    cam = PN17_CAM["pos"]
    hid = C.at(s, "hid")                                                # 759: the second arrow thuds in
    cows_word = C.at(s, "cows")                                         # 770
    four = []
    for i, (role, x, y) in enumerate(HIDERS_17):
        p = C.actor(role, "pn17")
        C.put(p, f0, (x, y), yaw=C.yaw("hide_1"))                      # facing east (the road)
        four.append(p)
    cows = []
    for i, (x, y, tx, ty) in enumerate(COWS_17):
        c = C.cow("pn17c%d" % i)
        c.place(f0, (x, y, 0.0), LC.yaw_to((x, y), (tx, ty)))
        cows.append(c)
    # the four: heads turned up the road to the north-east, where the volleys come from, each re-aiming now and then
    # (alive); on "hid" all four duck behind the cows (the sneak, a frame apart), and on "cows" they peek up again
    for i, p in enumerate(four):
        y = HIDERS_17[i][2]
        p.look_at(f0, (0.5, y + 2.5, 1.5), ease=0)                   # on the cut: the road, faces near the lens
        p.look_at(f0 + 3 * i, (0.5, y + 6.5, 1.9), ease=8)           # 717-734: a turn of about 18 degrees up the
        #                                                               road, staggered, the first FROM frame 1 (the
        #                                                               second review: 717-724 froze; the shoot's 11
        #                                                               degrees from y + 4 hardly showed on soft heads)
        p.look_at(f0 + 22 + 5 * i, (0.0, y + 3.0, 1.4), ease=6)      # 739-760: and back (all done before the duck)
        p.sneak(hid + 1 + (i % 2) + i // 2)                           # 760-762: the duck on "hid" 759
        p.look_at(hid + 3, (0.0, y + 1.5, 0.9), ease=4)               # heads down
        up = cows_word + 1 + 2 * i                                    # 771-777: the peek on "cows" 770
        p.sneak(up, False)
        p.look_at(up, (0.5, y + 4.5, 1.7), ease=5)                    # peeking up the road again
        p.look_at(up + 7, (0.0, y + 2.5, 1.5), ease=6)                # 778-790: one more re-aim (alive to the cut)
    # cow B (the nearest, the south end) looks into the lens, unbothered; C and A idle
    cows[1].look_at(f0, cam, ease=0)
    cows[2].idle(f0, f1, seed=3)
    cows[0].idle(f0, f1, seed=4)
    C.stuck_arrow(s, ARROW_1, ARROW_DIR)
    C.stuck_arrow(s, ARROW_2, ARROW_DIR_2, frame=hid)
    st.use(s, *four, *cows)
    C.cam(s, None, focus=ARROW_1, ease="linear", **PN17_CAM)      # the push creeps on to the cut
    s.focus(four[1].head, at_s=s.film.seconds(C.at(s, "so") - 7), rack_s=0.5)    # 740-752: the arrow, then the heads
    st.hero(s, "hiding", *four)
    C.lights(s, "gold", near=(-9.5, 22.5, 1.0), radius=10.0)
