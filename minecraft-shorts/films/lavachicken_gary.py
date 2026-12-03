"""Lava Chicken, sequence GARY: the glass-fronted slot seen from the basement ROOM, its west end: the push along the
slot to Gary, Gary "the tallest", Gary grown, burning and gone. Beats 9, 10, 11 (shots ga09_touch, ga10_gary,
ga11_poof), sky "under". One function per shot; the contract is in films/lavachicken_common.py (tags "ga...",
C.actor, C.cam, C.lights, st.use / st.hero, C.slot, C.home).

STATUS: STUBS by the lead (Dec 3). Every function builds and renders: a scouted camera (films/lavachicken_set.py
CAMERAS b09, b10, b11 and the set builder's stills out/test/lavachicken_set_<beat>_*.png), the cast roughly in place,
the growth and the burn on their frames, the light. The docstrings carry the story's picture, the words and their
frames, what must be seen on which word, the shared things, the neighbours, the risks with their fallbacks and what
was MEASURED.

THE PLACE: as films/lavachicken_nursery.py THE PLACE (the slot from the room). Gary's slab is slab 1 (x -21..-20, the
  dispenser end: from the room the LEFT end). The dispenser's face is at x -21 (its block x -22..-21).
GARY (story risk 5): the warm-variant chick (entity/chicken/chicken_warm_baby.png: peach with brown stripes),
  C.actor("gary", "ga"); grown, the warm adult (a brown hen), C.actor("gary_big", "ga"), for one second in ga11. Keep
  Gary the nearer to a light (the lava's front between the sign posts) in every two-chick shot; check a still at
  360 x 640 with both chicks in it (tan against yellow). Before he grows he must be turned to face the room with
  C.ck.tip_yaw("end") (= 0.0): a dying chicken tips to its LEFT, and facing the room his left is the east, along the
  slot (never into the back wall).
THE SIGN: blank in every shot of this sequence (films/lavachicken.py SIGN_FROM: written on rm16's first frame).
TAGS: gary_ga, gary_big_ga, me_ga, y1_ga, y2_ga. A new twin: ga2, ga3 ...
"""
from engine import chickenfarm as CF
from films import lavachicken_common as LC

# ga09: the lens at chick height in the room, trucking 1.45 west along the glass while it pans 26 degrees from the
# narrator (slab 4's front, 2.7 away) to Gary (slab 1's middle, 3.5 away): the set's b09 panned 56 degrees from one
# spot 0.3 off the glass, which cannot land on Gary in the 1.46 s before "ceiling" (it smears, and the stub's pan
# was centred on the yellow chick of slab 2 there: the checks measured Gary at x -1 %)
GA09 = dict(pos=(-17.45, -20.5, LC.F + 0.62), target=(-17.5, -17.78, LC.F + 0.68),
            pos1=(-18.9, -20.6, LC.F + 0.62), target1=(-20.5, -17.5, LC.F + 0.68), lens=50.0, fstop=2.0)
GA09_SETTLE = 10            # the move ends this many frames after "ceiling" (Gary is in frame and sharp ON it)
GROW_BEFORE_POOF = 26       # engine/chickenfarm.py: grow_up on f, the lava tick on next_tick(f) = f + 2, poof f + 26
# the chicks of this sequence stand where the cut sl08 | ga09 put them (lavachicken_common BORDER), in all three shots
SPOTS = LC.BORDER["sl08_seeds|ga09_touch"]


def ga09_touch(st, s, C, nar):
    """BEAT 9  "And when you grow up, you get to touch the ceiling."   frames 589-644 (56 f, 2.33 s), sky under.
    Words: And 591, when 593, you 596, grow 598, up 603, you 610, get 612, to 615, touch 616, the 621, ceiling 624
    (to about 633). The pause after it is 0.6 s (the turn: "Gary went first.").

    STORY: About 3.0 s. From the room, at chick height through the front glass (50 mm f/2): the narrator in profile
    in the foreground at the right (east), the orange ceiling a tenth of a block above its back; a slow push drifts
    along the slot to Gary at the far (west) end, sharp on 'ceiling', standing right under the glow. Above the glass
    the glowing lava between the sign posts runs across the top third of the frame; its top edge stays under the
    sign boards (the east board's 'Lava / Chicken' must not show before beat 16: it is blank here, SIGN_FROM), or the
    boards stay soft at f/2.
    Cast: the narrator, Gary. Effects: slow push along the slot with a rack focus to Gary; the sign row and the lava's
    front face above the glass.

    MUST BE SEEN, ON WHICH WORD (the lead's re-plan after the checks)
      frame 589       the narrator at slab 4's front, sharp, about 65 degrees off the lens (its eye shows: NOT a strict
                      profile, NOT turned away), the ceiling over its back; the move under way
      "ceiling" 624   Gary IN FRAME and SHARP (the rack lands ON the word: focus_land), in the safe area, under the glow
      ~634            the move settled on Gary (GA09_SETTLE frames after "ceiling"), held to the cut
      never           a yellow chick centred or sharp on "ceiling" (the eye must land on Gary: "Gary went first" follows)
    SHARED: BORDER["sl08_seeds|ga09_touch"] (lavachicken_common: C.border places the four chicks on 589: Gary on slab
      1's middle facing the room, yaw 0.0 = tip_yaw("end"), as ga10 and ga11 need him; y1 / y2 at the glass of slabs 2
      and 3; the narrator at slab 4's front, yaw TO_WEST + 0.45). NEIGHBOURS: before, sl08_seeds (inside the slot, the
      farmer); after, ga10_gary (close on Gary from the dispenser end: a different axis and lens, a clean cut).
    MEASURED (the set builder, out/test/lavachicken_set_b09_push_start.png, _end.png): its b09 was a 56-degree pan from
      one spot 0.3 off the glass, the narrator in strict profile. THE CHECKS (Dec 3) on the old stub: on "ceiling"
      Gary's eyes were at x -1 % (out of frame) and the yellow chick of slab 2 sat centred and sharp at x 47 %; the
      narrator faced north-west, 118.9 degrees off the lens (TO_WEST - 0.45: a blank yellow back); the rack (old
      focus_at, which was the rack's START) landed 6 frames after "ceiling". All confirmed, all changed:
    NOW (stub, re-planned; tools/lavachicken_geo and out/test/lavachicken_scout_ga09_touch_589/624/634.png): GA09, a
      50 mm f/2 TRUCK of 1.45 blocks west along the glass at chick height with a 26-degree pan, 'smooth' from frame
      589 to "ceiling" + 10; the rack lands on Gary ON "ceiling" (0.4 s). 589: the narrator at x 45 / y 46, face 124
      px, 66.5 degrees off the lens (its eye shows). 624 ("ceiling"): Gary x 25 / y 47, face 96 px, 31 degrees off the
      lens (facing the room), sharp; y1 at x 100 (out). 634: Gary x 48 / y 47; a glass seam bar runs vertically just
      left of him (x about 20 %): move the end position a little if it reads as a tangent. Something moves on frame 1:
      the 'smooth' truck starts from rest, the handheld (0.004) carries the first frames (the director may prefer to
      start the truck already moving).
    """
    ceiling = C.at(s, "ceiling")
    kids = C.border(s, "ga")                         # BORDER sl08 | ga09: Gary on slab 1, the narrator on slab 4's front
    C.slot(s)
    C.cam(s, None, **dict(GA09, focus=kids["me"].head, focus1=kids["gary"].head, focus_land=ceiling,
                          rack_s=0.4), ease=C.window(s, s.frame_start, ceiling + GA09_SETTLE, "smooth"), handheld=0.004)
    st.hero(s, "gary", kids["gary"])                # the landing (the narrator is the first half's: palette_check on
    #                                                 a late frame would call it "not in the picture")
    C.lights(s, "under")


def ga10_gary(st, s, C, nar):
    """BEAT 10  "Gary went first. Gary was always the tallest."   frames 645-709 (65 f, 2.71 s), sky under.
    Words: Gary 647, went 653, first 657, Gary 674, was 679, always 683, the 690, tallest 691 (to about 700). The pause
    after it is 0.45 s.

    STORY: About 2.3 s. Close on Gary at the west end, from the ROOM through the front glass, the lens at slab height
    close to the glass of slab 1 and turned along the slot toward the east (35 mm), so that he is the biggest thing in
    the picture and the yellow chicks shrink away behind him to the right: 'the tallest' is perspective and nothing
    more (every chick in the game is 0.4 tall). Gary faces the room, i.e. the lens side (chickenfarm tip_yaw('end'):
    needed for beat 11); the ceiling just above his head; Gary at 40-55 % of the height, x 30-60 %.
    Cast: Gary, the narrator, two yellow chicks. Effects: forced perspective along the slot; Gary turned to the room.

    MUST BE SEEN, ON WHICH WORD
      "Gary" 647      Gary, sharp, the biggest thing in the frame, tan stripes readable, the ceiling just over him
      "tallest" 691   the yellow chicks smaller behind him to the right (perspective)
      709 (last)      EXACTLY CAMS["gary"] (the push ends there): ga11 continues from this very picture, locked
    SHARED: CAMS["gary"] is where this push ENDS (it eases in from C.on_axis(CAMS["gary"], -GARY_PUSH), 0.45 back
      along the axis, 'ease_out': at speed on frame 1); the handheld is LC.GARY_HANDHELD (amount, seed), the same pair
      as ga11 (engine/shots.py's drift is a function of the absolute frame and the seed: the same pair is continuous
      across the cut). Gary on slab 1 facing the room with C.ck.tip_yaw("end"), the same spot and yaw as ga11
      (C.P("cooker_chick_1")); the others on BORDER's sl08 | ga09 spots (SPOTS) as in ga09 and ga11.
    NEIGHBOURS: before, ga09_touch; after, ga11_poof (the same camera, locked: the cut moves nothing, the growth is the
      only change). Until Dec 3 this push STARTED at CAMS["gary"] and ga11 cut back to it: an axial jump (the checks:
      Gary's face 100 -> 78 px, x 27.8 -> 32.9 %, the glass bars jumping, 15 frames before the growth). Reversed.
    RISKS: story 6 ('the tallest' is not true in the game: the picture never shows two chicks side by side at the same
      distance), 5 (tan against yellow).
    MEASURED (the set builder: out/test/lavachicken_set_b10_gary.png, _zones): CAMS["gary"] (24 mm f/2.8 at slab
      height 0.6 off slab 1's glass, aimed 22 degrees east of north): Gary (tip_yaw('end')) at x 32 / y 44, about 14 %
      of the width, one yellow chick behind him to the right; the dispenser's frame a thin dark band at the left edge.
    NOW (stub; tools/lavachicken_geo, out/test/lavachicken_scout_ga10_gary_709.png): the push from 0.45 back into
      CAMS["gary"]. 645: Gary x 36 / y 46, face 64 px (the biggest; y1 at x 70 behind him to the right, 51 px). 709:
      Gary x 33 / y 46, face 78 px, y1 x 73: identical to ga11's 710 (geo and the two stills). The glass's corner bars
      run across the top left from 0.6 off the glass (the checks: prominent): the director may check the tangents.
    """
    gary = C.actor("gary", "ga")
    kids = C.home(s, "ga", who=("y1", "y2", "me"), **SPOTS)
    gary.place(s.frame_start, C.P("cooker_chick_1"), C.ck.tip_yaw("end"))
    st.use(s, gary)
    C.slot(s)
    spec = C.camera_spec("gary")
    amount, seed = LC.GARY_HANDHELD                  # the same pair as ga11: the cut moves nothing
    cam = dict(spec, pos=C.on_axis(spec, -LC.GARY_PUSH)["pos"], pos1=spec["pos"], focus=gary.head)
    C.cam(s, None, ease="ease_out", handheld=amount, seed=seed, **cam)
    st.hero(s, "gary", gary)
    C.lights(s, "under")


def ga11_poof(st, s, C, nar):
    """BEAT 11  "He stood up straight, said "ooh, warm," and went poof."   frames 710-780 (71 f, 2.96 s), sky under.
    Words: He 712, stood 713, up 717, straight 719, said 726, ooh 730, warm 734, and 745, went 747, poof 751 (to about
    758). The pause after it is 1.0 s (THE TURN: the music's turnaround falls in it, at 32.24 s = frame 774); the cut
    to sl12_back dips to black (the night).

    STORY: About 3.2 s. The same camera, locked off. On 'straight' Gary is grown in one frame (AgeableMob.setAge
    crosses 0: the 0.4 box becomes the hen's 0.7): a brown hen of the warm variant, upright, her head and comb going
    straight up into the ceiling and out of sight inside the lava. She stands so, unburnt, for one tick (2 frames); on
    the next tick the game's flames wrap her and she flashes red: 'ooh, warm'. Facing the lens she tips over to her
    left, along the slot toward the right of the frame (never into the back wall), burning, her red head coming back
    out of the ceiling as she falls, lies there for the rest of the second, and 24 frames after the lava tick bursts
    into the white death puff. SYNC: growth to poof is fixed at 26 frames: pin the poof to 'poof' and place the growth
    26 frames earlier. The other chicks do not react. Nothing is left on the slab: the cooked chicken is pulled down
    into the hopper under it the tick it drops.
    Cast: Gary (chick, then the warm adult for one second), the narrator, two yellow chicks. Effects: grow_up, the
    lava tick one tick later (next_tick), the adult's head inside the lava, the fire overlay, the red death tint and
    tip-over along the slot, 20 white poof particles, no dropped item in shot (feathers=0).

    MUST BE SEEN, ON WHICH WORD
      frame 710       the same picture as ga10's last frame (CAMS["gary"], LOCKED, with ga10's handheld pair
                      LC.GARY_HANDHELD: the cut does not move the picture); the chick behind him (y1) turns a little
                      from 711 (life on frame 1); the snap of the growth must be the only change
      725             GROWN (6 frames after "straight", 1 before "said"): the brown hen upright, her head in the lava
      727             the lava tick: red, flames (3 frames before "ooh")
      "poof" 751      the white death puff ON the word (grow 725 + 26)
      to 780          the puff dissolving; the slab empty
    SHARED: CAMS["gary"] exactly, locked, handheld LC.GARY_HANDHELD; Gary's spot and yaw as ga10 (slab 1,
      C.ck.tip_yaw("end")); the others on SPOTS (BORDER sl08 | ga09).
    NEIGHBOURS: before, ga10_gary (the push in, ending on this camera); after, sl12_back (after a dip to black: the
      next morning).
    RISKS: story 8 (the growth is one frame and could read as a glitch: the camera locked so the snap is the only
      change; fallback: a camera a little below the slab, the lava's underside edge-on), 2 (nothing at his feet: the
      hopper takes the cooked chicken; feathers=0).
    MEASURED (the set builder: out/test/lavachicken_set_b11_poof_grown.png, _b11_poof_burn.png): grown: the warm hen's
      head and back inside the lava, legs and belly showing; burn: red, flames, tipping right along the slot. Matches
      the story.
    NOW (stub): CAMS["gary"] locked (handheld GARY_HANDHELD); Gary placed on slab 1 facing the room; CF.grow_up 26
      frames before "poof"; ck.cook on the next tick (feathers 0); the others on SPOTS, y1 turning from 711.
      MEASURED: 709 (ga10) and 710 (this) give the same geo to the pixel (Gary x 32.8 / y 45.5, 78 px) and the same
      still (out/test/lavachicken_scout_ga10_gary_709.png, _ga11_poof_710.png).
    """
    f0 = s.frame_start
    gary = C.actor("gary", "ga")
    big = C.actor("gary_big", "ga")
    kids = C.home(s, "ga", who=("y1", "y2", "me"), **SPOTS)
    gary.place(f0, C.P("cooker_chick_1"), C.ck.tip_yaw("end"))
    st.use(s, gary, big)
    C.slot(s)
    kids["y1"].turn(f0 + 1, SPOTS["y1"][1] + 0.6, ease=10)     # life on frame 1: the chick behind him turns a little
    g = CF.grow_up(gary, big, C.at(s, "poof") - GROW_BEFORE_POOF, since=f0)
    C.ck.cook(big, CF.next_tick(g), camera=s, feathers=0, village=C.v, stage=st, shot=s)
    amount, seed = LC.GARY_HANDHELD                  # ga10's pair: ga10 ended exactly here
    C.cam(s, "gary", move=False, focus=gary.head, handheld=amount, seed=seed)
    st.hero(s, "gary", big)
    C.lights(s, "under")
