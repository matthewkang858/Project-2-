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
        Gary turns to the lens as the move settles. y1 (soft at the right edge on "ceiling") turns a little so its
        face leaves the edge (GA09_Y1_TURN; the fix pass: it used to spin 162 degrees there, starting a walk).
  ga10  (the fix pass) a ZOOM-OUT from GARY_CAM's own position (GA10_ZOOM: 40 mm aimed 3 degrees east of north ->
        GARY_CAM, 24 mm, 15.5 degrees; 'smooth' from the end of his turn to "tallest"): a cut IN from ga09 on his
        name, Gary large near the middle with no glass bar in the frame, turning back from ga09's lens to us on
        "Gary"; the frame widens and the smaller yellow chick slides in beside him, landing on "tallest"; it
        turns in the hold. It replaces the lead's dolly push (GARY_PUSH), which opened on him small behind glass
        1's outline; it still ends exactly on GARY_CAM, this file's stand-in for CAMS["gary"] (see GARY_CAM: the
        shared camera put the glass's white streak on Gary's head).
  ga11  GARY_CAM locked with GARY_HANDHELD (the cut 709 | 710 moves nothing); growth 725, burn 727, poof ON "poof"
        751 (seed GA11_POOF_SEED: the fix pass; no puff over the lava's face); Gary 0.1 back from the slab's middle
        so the hen's beak never lies in the lava's and the slab's front faces; y1 turns on frame 1, is hidden
        behind the hen as she lies (its eye and beak peek over her back 742-750) and stands there unbothered as
        the puff clears; it turns once more at 762.
  THE LEAD'S FINAL PASS (Dec 3): both requests granted: CAMS["gary"] now holds GARY_CAM's values (GARY_CAM is
        CAMS["gary"] without its stand-in focus: the same numbers, no frame of ga10 / ga11 changed), and ga10's
        zoom-out is signed off in place of the dolly push (LC.GARY_PUSH deleted: no shot used it).
  Evidence: out/test/lavachicken_ga_ga09_touch_590 / _624 / _644, _ga10_gary_645 / _647 / _691 / _709,
        _ga11_poof_725 / _726 / _730 / _738 / _746 / _751 / _756 / _760 / _772 (+ _zones; 540x960, 16 spp),
        out/test/lavachicken_gary_motion.mp4 (every frame 589-780, 270x480, 7 spp, through render.py),
        tools/lavachicken_gary_probe.py (the glass texels against the hero, no render). The first take's stills with
        CAMS["gary"] are out/test/lavachicken_gastub_* and the scout stills lavachicken_scout_ga10_gary_709 etc.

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
# THE PREVIEW REVIEW (motion lens, major): that move was the fastest in the film, 20-30 px of 360 a frame on 598-620
# (two frame widths a second), a second of motion blur with nothing sharp, 'touch' on a smeared chick. The pan is
# most of it (the narrator and Gary are 3 blocks apart across the lens: the move crosses ~3.9 frame widths at 50
# mm): halving the truck alone (the review's proposal) makes it FASTER (30.4 px peak: the pan grows). Measured on
# the analytic camera (scratch lcfix/ga09move.py, its 26.6 px peak matches the review's phase correlation):
# 35 mm (a wider frame: the same pan is 0.7 of the frame), 0.4 further back at the start, the narrator held at x 69 %
# (not centred: 0.2 frame widths less to travel), the end 0.2 east of the old one: peak 16.0 px (-40 %), 24 frames
# over 10 px a frame against 35, and the move done 4 frames sooner (GA09_SETTLE 6).
GA09 = dict(pos=(-17.45, -20.9, LC.F + 0.62), target=(-17.85, -17.78, LC.F + 0.68),
            pos1=(-18.4, -20.3, LC.F + 0.62), target1=(-20.5, -17.5, LC.F + 0.68), lens=35.0, fstop=2.0)
GA09_SETTLE = 6             # the move ends this many frames after "ceiling" (Gary is in frame and sharp ON it)
GA09_RACK_ON = "touch"      # the rack to Gary LANDS on this word (he is in frame from about 614; was "ceiling")
GA09_GARY_TURN = 8          # Gary turns to the lens this many frames after "ceiling" (632, as before the review)
GA09_ME_TURN = 0.3          # the narrator turns this much toward the lens from frame 1 ("you": it talks to us)
GROW_BEFORE_POOF = 26       # engine/chickenfarm.py: grow_up on f, the lava tick on next_tick(f) = f + 2, poof f + 26
# the chicks of this sequence stand where the cut sl08 | ga09 put them (lavachicken_common BORDER) on ga09's first
# frame; in ga10 / ga11 (one picture across their cut: the same spots and yaws in both) y1 stands at slab 2's BACK,
# where it walked after ga09's lens left it (at slab 2's front it was in the icon column of the ga10 / ga11 camera)
SPOTS = LC.BORDER["sl08_seeds|ga09_touch"]
# Gary 0.1 back from slab 1's middle in ga10 / ga11 (unseen across ga09 | ga10, another axis): on the middle the
# grown hen's beak front lies exactly in the plane y -18 of the lava's and the slab's south faces, and drew a brown
# sliver in the lava's front face on the growth (725-726) and a dark block hanging under the slab's edge while she
# lay (742-750: the game's death tip sinks her left side 0.25 into the slab); 0.1 back both are inside the blocks.
# y1 at slab 2's back, west part, RIGHT BEHIND where the hen comes to lie: lying on her side she is as tall as a
# chick (0.375) and nearer the lens, which is lower than both tops, so from 743 to the puff y1 is hidden by her body
# and is there again, unbothered, as the puff clears. At (-19.45, -17.2) (the first take) her lying head landed in
# front of y1's lower half: a yellow head poking out of the red hen at x 60-80 % on "and went" (stills 738 / 746).
# y -17.16: its 0.3 box (the game's, never rotated) ends at -17.01, against the back wall y -17.0 (at -17.13 it was
# 0.02 inside). Her head (x -19.9..-19.56, y -17.9..-17.6) never reaches it; her tail corner comes within y1's box
# behind her body from 738 (a death tip turns the model only, never the box: game-true, and unseen from the lens)
GARY_SPOT = (-20.5, -17.4, LC.F + 0.5)
GARY_SPOTS = dict(SPOTS, gary=(GARY_SPOT, 0.0), y1=((-19.7, -17.16, LC.F + 0.5), 0.25))
# ga09: y1 (slab 2's front, soft at the right edge on "ceiling") turns this much on this frame, over 10 frames, so its
# beak and eye leave the right edge as the move settles on Gary. Until the fix pass it turned on the spot (162
# degrees, 631-640: walk() faces its heading) and walked to slab 2's back, never arriving before the cut: a yellow
# flicker in the edge's last 3-6 % while the eye should rest on Gary. ga10 / ga11 place it themselves (GARY_SPOTS).
GA09_Y1_TURN = (628, -0.9)  # the preview review: -0.9 (was +0.6, which at the 35 mm end turned its face INTO the
#                             lens at the right edge); now it ends in profile, looking west toward Gary
GARY_TO_GA09 = 0.45         # ga09's end: Gary turns this much from the room toward its lens (to the south-east)
# THE CAMERA OF ga10 / ga11 (a work-around inside this file, reported in the result): the shared CAMS["gary"] (the
# set's b10, at x -21.0: the west edge of slab 1's glass, 0.6 off it, aimed 22 degrees east of north) looks at Gary's
# head through the vanilla glass texture's top-left streak (block/glass.png texels (2, 4) (3, 3) (4, 2), 60 px each
# from 0.6 off the glass): three pale squares stood on his head through all of ga10 and on the hen through ga11, and
# no spot on slab 1 clears them (the line to his head crosses that glass at columns 1-4.5 from any of them). This is
# the same camera 0.4 east, 0.02 lower, aimed 15.5 degrees east of north: the line to his head crosses glass 1 at
# column 6-7, clear of the streak and of both side bars (tools/lavachicken_gary_probe: from 680 on no glass element
# within 15 % of him but the top bar across the top, at the push start 645 the streak 0.9 % beside his upper left and
# 7 % above, leaving the frame by 680 as the lens pushes in). The aim: 13 degrees put the lying hen's head at x 61-90 %
# and y1's at 68-87 % (under the icon column); 15.5 puts Gary at x 12-34 %, the lying hen 56-84 % (palette_check
# ga11@746: 65-80 %, 100 % in the safe area). ONE definition for both shots: ga10 zooms out into it (GA10_ZOOM; until
# the fix pass it pushed in along its axis, LC.GARY_PUSH), ga11 holds it locked, both with LC.GARY_HANDHELD: the cut
# ga10 | ga11 moves nothing, as the lead planned. CAMS["gary"] is used by no other sequence (only by the gary stand-in): the request is to set it to
# these values.
GARY_CAM = {k: v for k, v in LC.CAMS["gary"].items() if k != "focus"}   # = CAMS["gary"] since the lead's final pass
#                             (he set the shared camera to these values: pos (-20.6, -19.6, F + 0.58), target (-19.585,
#                             -15.94, F + 0.62), 24 mm f/2.8; the focus is Gary's head in both shots)
GA10_TURN = 10              # ga10: frames of his turn back to the room (tip_yaw('end')), from frame 1
# ga10's ZOOM-OUT (the fix pass; the review: the dolly push opened on Gary 64 px wide behind glass 1's pale outline,
# a step back from ga09's 100 px close-up on his name): from GARY_CAM's own position, 40 mm aimed 3 degrees east of
# north (Gary large in the middle, where ga09 left him, no glass bar in the frame: the line to his head is the same as
# at 24 mm, through glass 1's column 6-7), held while he turns to us on "Gary", then 'smooth' to GARY_CAM (24 mm, 15.5
# degrees) from the end of his turn to "tallest": the frame widens and the smaller yellow chick slides in beside him.
# The lens is keyed on every frame (C.cam keys position and aim only), with the move's own ease. The aim (the last
# review): at 5 degrees y1's face and eye sat at x 90-100 %, y 37-49 %, ABOVE the Reels icon column (x 84-93 % for
# y 45-95 % only), visible on a phone for 645-665, and Gary at x 44; at 3 only a soft 3 % yellow edge remains, inside
# the 5 % a tall phone crops, Gary at x 51 and the dispenser's face at the left edge, as in ga09's 644.
GA10_ZOOM = dict(lens=40.0, target=(-20.402, -15.814, LC.F + 0.62))
GA10_Y1_FROM, GA10_Y1_TURN = 0.5, 692    # ga10: y1 opens turned 0.5 further east and turns back on this frame (in
#                                          the hold after "tallest", when the zoom has brought it into the frame)
GA11_Y1_TURN, GA11_Y1_BACK = 0.6, 762    # ga11: y1 turns from frame 1, and back a little after the puff
# ga11: the seed of the death puff (ck.cook -> die(): it drives the 20 poof particles only; feathers=0 and the
# hopper takes the meat, so no drop is drawn). With seed 0 four of them drifted south out of the slot, hung in front
# of the lava's face as flat grey tiles clipped by its planes and stopped dead on the stone by the sign post
# (760-780, in the pause where the music turns); with 7 the puff on "poof" is as big and white, rises, is cut cleanly
# at the lava's underside and is nearly gone by 776 (the review simulated seeds 0-39 with the engine's own RNG
# against the village solids: 7 is one of those with no particle over the lava's face)
GA11_POOF_SEED = 7


def _key_lens(s, mm0, mm1, ease):
    """Key the focal length of shot s's camera on every frame from its first to the one after its last (as
    films/legday_climb.py _repeat_cam does), mm0 -> mm1 with the camera move's own ease (s._u, the rate the move is
    baked at), LINEAR between the keys: a zoom in step with the pan."""
    from engine import shots
    fn, cam = shots.EASES[ease], s.camera.data
    for f in range(s.frame_start, s.frame_end + 2):
        cam.lens = mm0 + (mm1 - mm0) * fn(s._u(f))
        cam.keyframe_insert("lens", frame=f)
    for fc in shots.fcurves_of(cam):
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"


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
      628  y1 (soft at the right edge, slab 2's front) turns GA09_Y1_TURN = 0.6 (10 frames), its beak and eye leaving
           the edge by 633; it stays at slab 2's front (ga10 / ga11 place it at slab 2's back themselves, GARY_SPOTS:
           ga09's last frame shows at most a pixel of its back). THE FIX PASS: it used to turn on the spot 162
           degrees over 631-640 (walk() faces its heading) and walk to slab 2's back, 0.39 short at the cut: its eye,
           beak and side flipped through the edge's last 3-6 % while the move came to rest on Gary.
      632  as the move settles Gary turns GARY_TO_GA09 = 0.45 toward the lens (10 frames: he faces it from 642): ga10
           opens on him turning back to the room.
    MEASURED (tools/lavachicken_geo; tools/lavachicken_gary_probe; 540x960 / 16 spp stills
      out/test/lavachicken_ga_ga09_touch_590 / _616 / _624 / _644(_zones).png (590 / 624 / 644 re-rendered on the
      final code); every frame of the 270x480 / 7 spp preview 589-644 in out/test/lavachicken_gary_motion.mp4, looked at
      frame by frame): 589 the narrator x 45 / y 46, face 124 px, 66.5 degrees off the lens; 600
      x 87, 45.6 degrees (its turn shows the eye and beak). 624 "ceiling": Gary x 26 / y 47, face 98 px, 37 degrees
      off the lens, sharp (head x 13-42 %, y 42-52 %: in the safe area), y1 x 85 (head 69-105 %, soft: 0.74 nearer
      than the focus at f/2), y2 and the narrator out; the nearest glass element the top bar, 12 % above him. 634 Gary
      x 48 / y 47, face 100 px, 32 degrees; 644 the same place, 8.5 degrees (facing the lens): the nearest glass texel
      (slab 2's streak) 9 % to his upper left, no bar in the frame but the top one; the dispenser's grey face (the
      slot's west end) behind him at the left. y1 (the fix pass, GA09_Y1_TURN): 626 eyes x 94, 22 degrees off the
      lens; 628 its eyes leave the frame (x 101); 633 head box x 95-133 %, its eyes at x 113 %; 638-644 x 95-134 %,
      turned 15 degrees: only a sliver of its back at the edge, no spin. In motion: the truck's
      parallax wipes the glass joints and y2 / y1 through the frame soft (598-622), the joint bar is 40 % right of Gary
      on "ceiling" and gone by 627, his turn to the lens reads 632-642. palette_check ga09@624: stone G/R 0.96, hero
      Gary x 16-33 %, y 42-52 %, 100 % in the safe area (at 589 Gary is out of the frame by design: the narrator
      carries the first half).
    THE PREVIEW REVIEW (Dec 3; motion major, confirmed: phase correlation of the preview, 20-30 px of 360 a frame on
      598-620, 23 frames in a row, the fastest move of the film; on "touch" 616 a soft yellow chick (y1) behind slab
      2's glass streak, Gary only in frame from 618). The pan does most of it (the narrator and Gary are 3 blocks apart
      across a 50 mm frame: about 3.9 frame widths to travel), so the review's "start 0.6 further west" makes it
      FASTER (30.4 px peak on the analytic camera: the pan grows). NOW (GA09): 35 mm (the same pan is 0.7 of the
      frame), the start 0.4 further back (-17.45, -20.9) aimed at (-17.85, -17.78) (the narrator held at x 69 %, not
      centred), the end (-18.4, -20.3), 0.2 east of the old one, same target1; the 'smooth' window 589 -> "ceiling" +
      GA09_SETTLE 6 = 630 (4 frames sooner); the rack to Gary LANDS ON "touch" 616 (GA09_RACK_ON, 0.4 s; he is in
      frame from about 612); Gary still turns to the lens on 632 (GA09_GARY_TURN 8). y1 (GA09_Y1_TURN) now turns -0.9
      from 628: with this lens it stays at the right edge (eyes x 87-89 %) and its +0.6 turn swung its face straight
      INTO the lens (1 degree off on 634); turned the other way it ends in profile looking toward Gary (76 degrees
      off the lens from 638), soft.
    MEASURED (the analytic camera: peak 16.0 px of 360 a frame against 26.6, 24 frames over 10 px against 35; geo
      589-644; tools/lavachicken_gary_probe 616 / 624 / 634 / 644: only slab 2's top bar near him, 7-8 % above his
      box, no streak or seam on him; stills out/test/lavachicken_review_fix_ga09_touch_589 / _605 / _616 / _624 /
      _640 (+ _zones), 540x960 / 16 spp): 589 the narrator sharp at the right, y2 soft at the left; 616 "touch" Gary
      SHARP at x 13-33 / y 44-52 % (face 64 px, 39 degrees off the lens), y1 soft at x 47-70 % behind a glass glint,
      a seam bar soft at x 45 %; 624 "ceiling" Gary at x 34-54 % (67 px), y1 soft at the right edge; 630-644 Gary at
      x 39-60 % (68 px), turning to 11 degrees off the lens by 644; y1 in profile at the right edge (head x 77-102 %).
      palette 616 / 624: hero Gary x 16-24 / 37-47 %, y 45-51 %, 100 % inside, stone G/R 0.96. The motion on the
      re-rendered 360x640 preview (tools/check_lavachicken_review_motion_diff.py 589 644, phase correlation): peak
      18 px of 360 a frame on 605-609 (was 30), 22 frames over 10 px (was 34), none at 20 px or more (was 23),
      median frame difference 10.3 (was 12.7). Still the film's fastest move (a pan between two subjects 3 blocks
      apart), but it no longer smears the middle of the shot and 'touch' lands on a sharp Gary.
    """
    f0, ceiling = s.frame_start, C.at(s, "ceiling")
    kids = C.border(s, "ga")                         # BORDER sl08 | ga09: Gary on slab 1, the narrator on slab 4's front
    kids["me"].turn(f0, SPOTS["me"][1] + GA09_ME_TURN, ease=12)    # frame 1: it turns to us on "And when you ..."
    kids["y1"].turn(GA09_Y1_TURN[0], SPOTS["y1"][1] + GA09_Y1_TURN[1], ease=10)   # its face leaves the right edge
    kids["gary"].turn(ceiling + GA09_GARY_TURN, SPOTS["gary"][1] + GARY_TO_GA09, ease=10)  # the move settles: he
    #                                                 turns to the lens (ga10 opens on him turning back to the room)
    C.slot(s)
    C.cam(s, None, **dict(GA09, focus=kids["me"].head, focus1=kids["gary"].head, focus_land=C.at(s, GA09_RACK_ON),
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
    SHARED: CAMS["gary"] is where this shot ENDS (the lead planned a push from C.on_axis(CAMS["gary"], -GARY_PUSH),
      0.45 back along the axis, 'ease_out'; NOW a zoom-out, see below); the handheld is LC.GARY_HANDHELD (amount,
      seed), the same pair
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
    THE GLASS (why this shot does not end on CAMS["gary"] itself): CAMS["gary"] stands at x -21.0, the west edge of
      slab 1's glass, 0.6 off it; the line from its lens to Gary's head crosses that glass at texel column 2.3, row 5,
      right under the vanilla glass texture's top-left white streak (block/glass.png texels (2, 4) (3, 3) (4, 2); one
      texel is 60 px wide at 0.6). For every spot on slab 1 that line crosses columns 1-4.5, so moving Gary cannot
      clear it; only the camera can. The first take measured it (probe, stills out/test/lavachicken_ga_req_* and the
      lead's lavachicken_scout_ga10_gary_709): from 691 on texel (2, 4) sat ON his head (x 29-41 %, y 34-41 %): on a
      phone a column of three pale squares stood on his head the whole shot and on the hen through ga11.
    THE FIRST TAKE (the lead's move, GARY_PUSH back along GARY_CAM's axis, 'ease_out', into GARY_CAM), and why it
      went (the review, viewer lens, major): 645 Gary eyes x 29 / y 46, face 64 px (ga09's 644: 100 px, centred),
      behind glass 1's pale outline (the top bar, the east bar at x 86-97 %, the streak 0.9 % beside his upper left)
      until about 675: on his name the cut went from a close-up to two tiny chicks behind a window.
    NOW (the fix pass, the review's tested proposal): a ZOOM-OUT from GARY_CAM's own position (C.cam: pos = pos1 =
      GARY_CAM's; the aim pans from GA10_ZOOM's target, 3 degrees east of north, to GARY_CAM's, 15.5; _key_lens keys
      the lens 40 -> 24 mm on every frame with the same ease), held to f0 + GA10_TURN = 655 and 'smooth' from there
      to "tallest" 691 (C.window), then GARY_CAM exactly to the cut: ga11 holds GARY_CAM locked, 709 and 710 are the
      same picture. From GARY_CAM's position the line to his head crosses glass 1 at column 6-7 at every focal
      length (clear of the streak); at 40 mm the frame holds no bar, only glass 1's streak texel (4, 2) soft in the
      top-left corner (the Reels top zone). Aim 3 (the last review; the first fix pass had 5) puts Gary in the
      middle, where ga09 left him (x 49 at 644), and y1 at the very right edge (x 97 % and beyond: inside the 5 % a
      tall phone crops). At 5 its face and eye sat at x 90-100 %, y 37-49 %, ABOVE the Reels icon column (x 84-93 %
      for y 45-95 % only): a cut-off yellow chick on screen while Gary is introduced.
      The cast (GARY_SPOTS, the same in ga11: one picture across the cut):
      645  frame 1: a cut IN (ga09's 644: 100 px; here 124, 36 degrees round). Gary (GARY_SPOT: slab 1, 0.1 back from
           its middle) opens as ga09 left him, turned GARY_TO_GA09 toward ga09's lens, and turns back to the room
           (tip_yaw('end'), 10 frames): on "Gary" 647 he turns to us; from 655 he stands still, facing the room, to
           the cut. y1 (slab 2's back, west part) opens turned 0.5 further east, a 3 % soft yellow edge at the right
           (x 97-100 %, inside a tall phone's side crop). The dispenser's face at the left edge, as in ga09's 644.
      655  the zoom-out starts ("went" 653, "first" 657): the frame widens, y1 slides in from the right (its head in
           the frame from about 663, its eye from 670, mid-frame by 683), Gary moves from the middle to the left third.
      691  "tallest": the zoom lands on GARY_CAM: Gary at the left third, the biggest thing in the frame; the yellow
           chick smaller, mid-frame, behind him to the right (one yellow chick: the slot's far slabs are at 45 degrees
           and more from a lens 0.6 off the glass, outside any 24 mm portrait frame that keeps Gary in it).
      692  y1 turns back toward the lens (GA10_Y1_TURN, 12 frames): life in the hold, in the middle of the frame
           (until the fix pass it turned at 662, when the zoom now has it outside the frame).
      The narrator and y2 are on their BORDER spots, out of the frame.
    MEASURED (the fix pass: tools/lavachicken_geo, tools/lavachicken_gary_probe; 540x960 / 16 spp stills
      out/test/lavachicken_ga_ga10_gary_645 / _647 / _691 / _709(_zones).png; every frame of the 270x480 / 7 spp
      preview 645-709 in out/test/lavachicken_gary_motion.mp4, looked at frame by frame; the last review's aim, 3
      degrees, measured again): 645 40 mm, Gary eyes x 51 / y 42, head x 31-67 %, y 35-49 %, face 124 px (ga09's
      644: 100 px at x 49), 29 degrees off the lens (turned to ga09's side); y1 head x 97-130 % (a 3 % soft yellow
      edge, inside the 5 % a tall phone crops); the dispenser's face at x 0-8 %. 647 the same place, 27 degrees. 655
      x 49, 124 px, 3 degrees (facing us). 663 38 mm, Gary x 44, 118 px; y1 head x 90-120 %. 665 37 mm, Gary x 42,
      115 px. 670 34 mm, Gary x 35, 107 px; y1 eyes x 91. 674 31 mm, Gary x 31, 99 px; y1 x 82 (head 68-92 %), 85
      px. 683 26 mm, Gary x 25, 84 px; y1 x 67, 69 px. 691 24 mm =
      GARY_CAM: Gary x 23 / y 45, head x 12-34 %, y 40-49 %, 79 px, 3 degrees; y1 x 63 (head 52-70 %), 63 px, 64
      degrees (its side and eye); 700 y1 50 degrees, 704-709 35 degrees; 709 and ga11's 710 identical (geo, the
      lens keyed to exactly 24 from 691). THE GLASS (probe): no streak texel or bar within reach of him on any frame
      645-691 (the nearest 21 % to his side); 645-671 glass 1's streak texel (4, 2), very soft (0.6 from the lens,
      focus 2.15), in the top-left corner (x 0-11 %, y 0-14 %: the Reels top zone), a faint pale tint on the lava,
      out of the frame from 672; glass 1's top bar enters across the top of the frame from about 671 (y < 13 % to
      680) and its bottom-right streak (texels (12, 13) (13, 12)) a soft pale square at the bottom right corner (x
      82-100 %, y 82-96 % at 691) from about 678, as in GARY_CAM.
      palette_check ga10@647: stone G/R 0.96, hero Gary x 34-63 %, y 36-49 %, 100 % in the safe area; ga10@691: G/R
      0.95, Gary x 16-30 %, y 41-49 %, 100 % in the safe area. In motion: the cut 644 | 645 reads as a cut in on his
      name; his turn to us 645-655; the zoom-out and pan 655-691 smooth, y1 sliding in from the right edge; y1's turn
      in the hold 692-704; 709 | 710 no change.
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
    ease = C.window(s, f0 + GA10_TURN, C.at(s, "tallest"), "smooth")     # held through his turn, lands on "tallest"
    C.cam(s, None, ease=ease, handheld=amount, seed=seed,
          **dict(spec, target=GA10_ZOOM["target"], target1=spec["target"], pos1=spec["pos"], focus=gary.head))
    _key_lens(s, GA10_ZOOM["lens"], spec["lens"], ease)    # 40 -> 24 mm with the pan: ends exactly on GARY_CAM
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
    SHARED: CAMS["gary"] locked, handheld LC.GARY_HANDHELD (here GARY_CAM, this file's stand-in for it: see GARY_CAM
      and ga10's THE GLASS); Gary's spot and yaw as ga10 (slab 1, C.ck.tip_yaw("end")); the others on GARY_SPOTS.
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
    NOW (the gary director): GARY_CAM locked with GARY_HANDHELD, exactly where ga10's push ended: 709 and 710 are the
      same picture. GARY_SPOTS as ga10's last frame: Gary on GARY_SPOT (0.1 back: her front at y -17.9, both artifacts
      inside the blocks), y1 at slab 2's back, west part, right behind where she comes to lie.
      710  frame 1: the same picture as 709; y1 turns GA11_Y1_TURN (10 frames) from it: life before the growth.
      725  grown (CF.grow_up, "poof" - 26: the end of "straight"), the brown hen upright, her head in the lava.
      727  the lava tick (ck.cook on CF.next_tick, feathers 0): red, the fire overlay (upright where she stood, as the
           game draws it), the tip-over to her left: to the right of the frame, along the slot (tip_yaw('end')); flat
           from about 743, burning. Her body hides y1 from about 732; from 741 its eye and beak peek over her back.
      751  "poof": gone; the 20 white puff particles (engine/animals.py die(), seed GA11_POOF_SEED = 7), rising and
           cut cleanly at the lava's underside, dissolving to about 780; the slab empty (the hopper takes the cooked
           chicken unseen); y1 there, unbothered, from 754; it turns a little at 762. THE FIX PASS: with cook's
           default seed 0, four particles drifted south out of the slot above z -3 (lava and signs have no
           collision) and hung in front of the lava's face 760-780 as flat stone-grey tiles clipped by its planes,
           some stopping dead on the stone by the sign post: a glitch on the brightest part of the frame, in the
           pause where the music turns (774). Seed 7 puts none over the lava's face (the review's simulation of the
           engine's own RNG and collisions, seeds 0-39).
    MEASURED (tools/lavachicken_geo, tools/lavachicken_gary_probe --hen, a vertex probe of gary_big_ga against y1;
      540x960 / 16 spp stills out/test/lavachicken_ga_ga11_poof_725 / _726 / _730 / _738 / _746 / _751 / _756 / _760
      / _772(_zones).png; every frame of the 270x480 / 7 spp preview 710-780 in out/test/lavachicken_gary_motion.mp4,
      looked at frame by frame): 726 the hen x 15-34 %, her head in the lava, y1 x 62 (head 52-69 %); 738 y1 hidden
      (its eye line blocked by her head); 745-750 her head x 56-84 %, y 49-58 %, y1's eye just clear of her back; her
      mesh y -17.9..-17.15 on every frame 725-750 (nothing at y -18 or beyond), z down to -3.75 while she lies (inside
      the slab); from 738 her tail corner comes within y1's box behind her body (models only, never seen). The glass
      (probe, the hen's box 0.4 x 0.5 to the lava's underside, x 11-36 %): no texel or bar near her at 726 or 740; the
      top bar across the top of the frame. palette_check ga11@730: stone G/R 0.96, hero (the hen) x 41-51 %, y 36-39
      %, 100 % in the safe area; ga11@746 (lying): x 65-80 %, y 50-54 %, 100 % in the safe area.
    MEASURED (the fix pass, seed 7: 540x960 / 16 spp stills out/test/lavachicken_ga_ga11_poof_751 / _760 / _772
      (_zones).png; preview frames 751-780 in the motion mp4, looked at frame by frame): 751 "poof": the white puff
      fills x 5-60 %, y 34-53 % over the slab, in the safe area, y1's face clear at its right; 760 it rises, its top
      cut level at the lava's underside, nothing below the sign post or in front of the lava's face; 772 a few white
      flakes left at x 15-55 %, y 35-52 %; 776-780 only specks at the lava's edge, y1 alone on the slab. ga11
      710-750 unchanged (the seed drives the puff only: those frames' fingerprints stayed current).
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
    C.ck.cook(big, CF.next_tick(g), camera=s, feathers=0, seed=GA11_POOF_SEED, village=C.v, stage=st, shot=s)
    amount, seed = LC.GARY_HANDHELD                  # ga10's pair: ga10 ended exactly here
    C.cam(s, None, move=False, focus=gary.head, handheld=amount, seed=seed, **GARY_CAM)    # ga10's end, locked
    st.hero(s, "gary", big)
    C.lights(s, "under")
