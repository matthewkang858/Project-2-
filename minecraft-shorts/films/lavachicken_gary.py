"""Lava Chicken, sequence GARY: the glass-fronted slot seen from the basement ROOM, its west end: the push along the
slot to Gary, Gary "the tallest", Gary grown, burning and gone. Beats 9, 10, 11 (shots ga09_touch, ga10_gary,
ga11_poof), sky "under". One function per shot; the contract is in films/lavachicken_common.py (tags "ga...",
C.actor, C.cam, C.lights, st.use / st.hero, C.slot, C.home).

STATUS: SHOT by the gary director (Dec 3) from the lead's stubs. Each docstring keeps the story's picture, the words
and their frames, what must be seen on which word, the shared things and the neighbours, and adds what the shot NOW
does and what was MEASURED.

THE SEQUENCE NOW
  ga09  the 50 mm truck and pan from the narrator (it turns toward the lens on frame 1) to Gary, its end moved 0.3
        east and 0.3 nearer the glass so slab 2's glass streak and seam clear his head; the rack lands on "ceiling";
        Gary turns to the lens as the move settles. y1 walks back to slab 2's back out of the frame.
  ga10  the lead's push into CAMS["gary"] (shared); Gary turns back from ga09's lens to the room on "Gary"; y1 turns.
  ga11  CAMS["gary"] locked; growth 725, burn 727, poof ON "poof" 751; Gary 0.1 back from the slab's middle so the
        hen's beak never lies in the lava's and the slab's front faces; y1 turns on frame 1 and after the puff.
  OPEN (the shared camera, reported): from CAMS["gary"] the vanilla glass texture's top-left streak stands on Gary's
        head through ga10 and on the hen through ga11 (see ga10's docstring, THE GLASS). A camera 0.4 east,
        (-20.6, -19.6, F + 0.58) aimed at (-19.95, -15.89, F + 0.62), 24 mm, clears every glass texel off him (stills
        out/test/lavachicken_ga_req_ga10_gary_709_v0 / _ga11_poof_726_v0 / _730_v0(_zones).png); this file reads the
        camera through C.camera_spec("gary") and needs no change if the lead adopts it.
  Evidence: out/test/lavachicken_ga_*_zones.png (540x960, 16 spp), out/test/lavachicken_gary_motion.mp4 (every frame
        589-780, 270x480, 7 spp), tools/lavachicken_gary_probe.py (the glass texels against the hero, no render).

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
            pos1=(-18.6, -20.3, LC.F + 0.62), target1=(-20.5, -17.5, LC.F + 0.68), lens=50.0, fstop=2.0)
GA09_SETTLE = 10            # the move ends this many frames after "ceiling" (Gary is in frame and sharp ON it)
GA09_ME_TURN = 0.3          # the narrator turns this much toward the lens from frame 1 ("you": it talks to us)
GROW_BEFORE_POOF = 26       # engine/chickenfarm.py: grow_up on f, the lava tick on next_tick(f) = f + 2, poof f + 26
# the chicks of this sequence stand where the cut sl08 | ga09 put them (lavachicken_common BORDER) on ga09's first
# frame; in ga10 / ga11 (one picture across their cut: the same spots and yaws in both) y1 stands at slab 2's BACK,
# where it walked after ga09's lens left it: from CAMS["gary"] at slab 2's front it was at x 89 % (in the icon column)
SPOTS = LC.BORDER["sl08_seeds|ga09_touch"]
# Gary 0.1 back from slab 1's middle in ga10 / ga11 (unseen across ga09 | ga10, another axis): on the middle the
# grown hen's beak front lies exactly in the plane y -18 of the lava's and the slab's south faces, and drew a brown
# sliver in the lava's front face on the growth (725-726) and a dark block hanging under the slab's edge while she
# lay (742-750: the game's death tip sinks her left side 0.25 into the slab); 0.1 back both are inside the blocks.
# y1 at slab 2's back, west part, RIGHT BEHIND where the hen comes to lie: lying on her side she is as tall as a
# chick (0.375) and nearer the lens, which is lower than both tops, so from 743 to the puff y1 is hidden by her body
# and is there again, unbothered, as the puff clears. At (-19.45, -17.2) (the first take) her lying head landed in
# front of y1's lower half: a yellow head poking out of the red hen at x 60-80 % on "and went" (stills 738 / 746).
# Clear of her mesh (head x -19.9..-19.56 at y -17.9..-17.6; y1's mesh y -17.255..-17.005, the back wall y -17.0)
GARY_SPOT = (-20.5, -17.4, LC.F + 0.5)
GARY_SPOTS = dict(SPOTS, gary=(GARY_SPOT, 0.0), y1=((-19.7, -17.13, LC.F + 0.5), 0.25))
GA09_Y1_WALK = 630          # y1 walks back from the glass once ga09's lens has left it
GARY_TO_GA09 = 0.45         # ga09's end: Gary turns this much from the room toward its lens (to the south-east)
# THE CAMERA OF ga10 / ga11 (a work-around inside this file, reported in the result): the shared CAMS["gary"] (the
# set's b10, at x -21.0: the west edge of slab 1's glass, 0.6 off it, aimed 22 degrees east of north) looks at Gary's
# head through the vanilla glass texture's top-left streak (block/glass.png texels (2, 4) (3, 3) (4, 2), 60 px each
# from 0.6 off the glass): three pale squares stood on his head through all of ga10 and on the hen through ga11, and
# no spot on slab 1 clears them (the line to his head crosses that glass at columns 1-4.5 from any of them). This is
# the same camera 0.4 east, 0.02 lower, aimed 13 degrees east of north: the line to his head crosses glass 1 at
# column 6-7, clear of the streak and of both side bars (tools/lavachicken_gary_probe: at 709 the nearest glass
# element 15 % from him, at the push start 645 the streak 0.6-7 % beside his upper left, leaving the frame as the
# lens pushes in). ONE definition for both shots: ga10 pushes into it (GARY_PUSH back along its axis, LC's), ga11
# holds it locked, both with LC.GARY_HANDHELD: the cut ga10 | ga11 moves nothing, as the lead planned. CAMS["gary"]
# is used by no other sequence (only by the gary stand-in): the request is to set it to these values.
GARY_CAM = dict({k: v for k, v in LC.CAMS["gary"].items() if k != "focus"},
                pos=(-20.6, -19.6, LC.F + 0.58), target=(-19.585, -15.94, LC.F + 0.62))
GA10_TURN = 10              # ga10: frames of his turn back to the room (tip_yaw('end')), from frame 1
GA10_Y1_FROM, GA10_Y1_TURN = 0.5, 662    # ga10: y1 opens turned 0.5 further east and turns back on this frame
GA11_Y1_TURN, GA11_Y1_BACK = 0.6, 762    # ga11: y1 turns from frame 1, and back a little after the puff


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
    THE LEAD'S STUB (re-planned after the checks): a 1.45-block truck to (-18.9, -20.6) with a 26-degree pan; on its
      end (634) the line from the lens to Gary's head crossed slab 2's glass at texel column 4.4, row 4.6: the
      glass's top-left white streak (block/glass.png texels (2, 4) (3, 3) (4, 2), one texel 60 px wide from 1.6 off
      the glass) sat ON his head (tools/lavachicken_gary_probe: overlap 4-12 % of the frame) and the seam bar between
      glass 1 and 2 ran 10 % left of him (out/test/lavachicken_scout_ga09_touch_634.png: soft white squares by his
      head, a pale vertical bar).
    NOW (the gary director): GA09 ends 0.3 east and 0.3 nearer the glass, at (-18.6, -20.3) (a truck of 1.17 with a
      33-degree pan): the line to his head crosses slab 2's glass at column 6.7, clear of the streak and of both seams.
      The move 'smooth' 589 -> "ceiling" + 10 = 634 (C.window), the rack (0.4 s) LANDS on Gary ON "ceiling" 624.
      589  frame 1: the narrator (BORDER: slab 4's front, TO_WEST + 0.45) turns GA09_ME_TURN = 0.3 toward the lens
           over 12 frames ("And when you ...": it talks to us), while the truck starts from rest under the handheld
           (0.004); it leaves the frame at the right about 603. y2 and then y1 slide through the frame (the truck's
           parallax, soft), and two glass seam bars sweep through it, soft, 598-622 (trucking past the glass's joints).
      624  "ceiling": Gary sharp at the left, under the glow; y1 soft at the right edge.
      632  as the move settles Gary turns GARY_TO_GA09 = 0.45 toward the lens (10 frames: he faces it from 642): ga10
           opens on him turning back to the room. y1 (out of the frame, x 107 %) turns and walks back to slab 2's back
           (GARY_SPOTS: where ga10 / ga11 need it) from 630; at most a soft sliver of it shows at the right edge (x 95
           % and more, cropped on a phone).
    MEASURED (tools/lavachicken_geo; tools/lavachicken_gary_probe; 540x960 / 16 spp stills
      out/test/lavachicken_ga_ga09_touch_590 / _616 / _624 / _644(_zones).png; the 270x480 preview 589-644 in
      out/test/lavachicken_gary_motion.mp4): 589 the narrator x 45 / y 46, face 124 px, 66.5 degrees off the lens; 600
      x 87, 45.6 degrees (its turn shows the eye and beak). 624 "ceiling": Gary x 26 / y 47, face 98 px, 37 degrees
      off the lens, sharp (head x 13-42 %, y 42-52 %: in the safe area), y1 x 85 (head 69-105 %, soft: 0.74 nearer
      than the focus at f/2), y2 and the narrator out; the nearest glass element the top bar, 12 % above him. 634 Gary
      x 48 / y 47, face 100 px, 32 degrees; 644 the same place, 8.5 degrees (facing the lens): the nearest glass texel
      (slab 2's streak) 9 % to his upper left, no bar in the frame but the top one; the dispenser's grey face (the
      slot's west end) behind him at the left. Palette: see the module docstring (THE SEQUENCE NOW).
    """
    f0, ceiling = s.frame_start, C.at(s, "ceiling")
    kids = C.border(s, "ga")                         # BORDER sl08 | ga09: Gary on slab 1, the narrator on slab 4's front
    kids["me"].turn(f0, SPOTS["me"][1] + GA09_ME_TURN, ease=12)    # frame 1: it turns to us on "And when you ..."
    y1 = kids["y1"]                                  # out of the frame from about 630: back to slab 2's back, where
    back = C.P(GARY_SPOTS["y1"][0])                  # ga10 / ga11 find it (it turns on the spot first)
    y1.walk(GA09_Y1_WALK, [tuple(y1.pos_at(GA09_Y1_WALK)), back])
    kids["gary"].turn(ceiling + GA09_SETTLE - 2, SPOTS["gary"][1] + GARY_TO_GA09, ease=10)  # the move settles: he
    #                                                 turns to the lens (ga10 opens on him turning back to the room)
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
    THE LEAD'S STUB: the push from 0.45 back into CAMS["gary"]; 645 Gary x 36 / y 46, face 64 px; 709 x 33 / y 46, 78
      px, identical to ga11's 710 (out/test/lavachicken_scout_ga10_gary_709.png).
    NOW (the gary director): the camera exactly as the lead planned it (shared: CAMS["gary"], GARY_PUSH, ease_out,
      GARY_HANDHELD). The cast (GARY_SPOTS, the same in ga11: one picture across the cut):
      645  frame 1: Gary (GARY_SPOT: slab 1, 0.1 back from its middle, see GARY_SPOT) opens as ga09 left him, turned
           GARY_TO_GA09 toward ga09's lens, and turns back to the room (tip_yaw('end'), 10 frames): on "Gary" 647 he
           turns to us; from 655 he stands still, facing the room, to the cut. y1 (slab 2's back, where it walked in
           ga09) opens turned 0.5 further east and turns back from 662 (12 frames).
      691  "tallest": Gary the biggest thing in the frame, the yellow chick smaller behind him to the right.
      The narrator and y2 are on their BORDER spots, out of the frame (x 127-151 %).
    THE GLASS (shared camera: NOT fixable in this file): CAMS["gary"] stands at x -21.0, the west edge of slab 1's
      glass, 0.6 off it; the line from its lens to Gary's head crosses that glass at texel column 2.3, row 5, right
      under the vanilla glass texture's top-left white streak (block/glass.png texels (2, 4) (3, 3) (4, 2); one texel
      is 60 px wide at 0.6). For every spot on slab 1 that line crosses columns 1-4.5, so moving Gary cannot clear
      it; only the camera can. Reported in the result (common_requests) with a measured alternative.
    MEASURED (tools/lavachicken_geo, tools/lavachicken_gary_probe; stills out/test/lavachicken_ga_ga10_gary_647 /
      _691 / _709(_zones).png; the preview in out/test/lavachicken_gary_motion.mp4): 645 Gary x 36 / y 47, face 61
      px, 41 degrees off the lens (turned to ga09's side), y1 x 72 (50 px); 691 Gary x 33 / y 46, 76 px, 14 degrees
      (facing the room), y1 x 74 (head 65-82 %), 58 px; 709 Gary x 31.5 / y 46, 75 px. palette_check ga10@691:
      stone G/R 0.96, hero Gary x 24-38 %, y 42-49 %, 100 % in the safe area. THE GLASS on Gary (probe): at 645 the
      glass's west bar touches his left side (overlap 3.9 %) and the streak texel (2, 4) overlaps his head's top
      right; from 691 on texel (2, 4) sits ON his head (x 29-41 %, y 34-41 %, his head from y 41 %): on a phone a
      column of three pale squares stands on his head the whole shot (and on the hen's back in ga11).
    """
    f0 = s.frame_start
    gary = C.actor("gary", "ga")
    y1_spot, y1_yaw = GARY_SPOTS["y1"]
    kids = C.home(s, "ga", who=("y1", "y2", "me"), **dict(GARY_SPOTS, y1=(y1_spot, y1_yaw + GA10_Y1_FROM)))
    gary.place(f0, C.P(GARY_SPOT), C.ck.tip_yaw("end") + GARY_TO_GA09)    # as ga09 left him: turned to its lens
    st.use(s, gary)
    gary.turn(f0, C.ck.tip_yaw("end"), ease=GA10_TURN)       # frame 1: he turns back to the room, to us, on "Gary"
    kids["y1"].turn(GA10_Y1_TURN, y1_yaw, ease=12)          # the chick behind him settles where ga11 finds it
    C.slot(s)
    spec = dict(GARY_CAM)                            # this file's stand-in for CAMS["gary"] (see GARY_CAM)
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
    THE LEAD'S STUB: CAMS["gary"] locked; Gary on slab 1's middle; CF.grow_up 26 frames before "poof"; ck.cook on
      the next tick (feathers 0); y1 turning from 711. On the middle the hen's beak front lay in the plane y -18 of the
      lava's and the slab's south faces: a brown sliver in the lava's front face on 725-726 and a dark block hanging
      under the slab's edge 742-750 (the game's death tip sinks her left side 0.25 into the slab), both seen in the
      preview.
    NOW (the gary director): CAMS["gary"] locked with GARY_HANDHELD, as ga10 ended (shared). GARY_SPOTS as ga10's
      last frame: Gary on GARY_SPOT (0.1 back: her front at y -17.9, both artifacts inside the blocks), y1 at slab 2's
      back clear of where she lies.
      710  frame 1: the same picture as 709; y1 turns GA11_Y1_TURN (10 frames) from it: life before the growth.
      725  grown (CF.grow_up, "poof" - 26: the end of "straight"), the brown hen upright, her head in the lava.
      727  the lava tick (ck.cook on CF.next_tick, feathers 0): red, the fire overlay, the tip-over to her left: to the
           right of the frame, along the slot (tip_yaw('end')); flat from about 743, burning.
      751  "poof": gone; the 20 white puff particles (engine/animals.py die()), dissolving to about 775; the slab
           empty (the hopper takes the cooked chicken unseen); y1 turns back a little from GA11_Y1_BACK (762).
    MEASURED (geo, the probe, tools/lavachicken_gary_probe's hen box, a vertex probe of gary_big_ga; stills
      out/test/lavachicken_ga_ga11_poof_710 / _726 / _730 / _740 / _752 / _770(_zones).png; the preview in
      out/test/lavachicken_gary_motion.mp4): the hen's mesh y -17.9..-17.15 on every frame 725-750 (nothing at y -18
      or beyond), z down to -3.75 while she lies (inside the slab); at 750 her head x 62-89 %, y 50-58 %; y1 x 75
      (head 66-81 %). palette_check ga11@730: stone G/R 0.96, hero (the hen with her red twin) x 51-60 %, y 38-39 %,
      100 % in the safe area. THE GLASS (as ga10, shared camera): the streak texels (2, 4) and (3, 3) overlap the
      hen's box (x 19-46 %, y 36-54 %) through the whole growth and burn.
    """
    f0 = s.frame_start
    gary = C.actor("gary", "ga")
    big = C.actor("gary_big", "ga")
    kids = C.home(s, "ga", who=("y1", "y2", "me"), **GARY_SPOTS)     # as ga10's last frame left them
    gary.place(f0, C.P(GARY_SPOT), C.ck.tip_yaw("end"))
    st.use(s, gary, big)
    C.slot(s)
    y1 = kids["y1"]
    y1.turn(f0, GARY_SPOTS["y1"][1] + GA11_Y1_TURN, ease=10)   # life on frame 1: the chick behind him turns a little
    y1.turn(GA11_Y1_BACK, GARY_SPOTS["y1"][1] + 0.2, ease=12)   # and once more after the puff (it does not react)
    g = CF.grow_up(gary, big, C.at(s, "poof") - GROW_BEFORE_POOF, since=f0)
    C.ck.cook(big, CF.next_tick(g), camera=s, feathers=0, village=C.v, stage=st, shot=s)
    amount, seed = LC.GARY_HANDHELD                  # ga10's pair: ga10 ended exactly here
    C.cam(s, None, move=False, focus=gary.head, handheld=amount, seed=seed, **GARY_CAM)    # ga10's end, locked
    st.hero(s, "gary", big)
    C.lights(s, "under")
