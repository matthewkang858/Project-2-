"""Leg Day, sequence CLIMB: the anvil wall seen from the road and from its stair: the daily climb with the anvils
(beats 11, 12, golden) and its exact repeat before dark (beats 22, 23, dusk). Shots cl11_anvil, cl11_climb,
cl12_legday, cl22_anvil, cl22_dusk, cl23_legday. One function per shot; the contract is in films/legday_common.py
(tags "cl...", C.actor, C.cam, C.lights, st.use / st.hero).

STATUS: SHOT by the climb director (after the lead's stubs), RE-TIMED for the client's narrator (Dec 2; see THE
RE-VOICE below), FIXED after the re-voice review (Dec 2; see THE FIX PASS below), then THE FINAL PASS after the
second review (Dec 3, 7: one major, one minor; see below). THE LEAD'S DECISION on the one open major (the held
anvils did not read on "carry ... twelve ... anvils"): AN INSERT, cl11_anvil / cl22_anvil, cut into the first two
thirds of the climb on the narrator's cut before "up" (see THE LEAD'S INSERT below). The six shots are three
set-ups, each made once and repeated at dusk frame for frame:
  cl11_anvil / cl22_anvil   INSERT_CAM, tracking up the stair with Kai from ahead of him on the open side and above
               his anvil, looking back down at his front: the whole held anvil big in his right hand against his dark
               clothes, his face; ends on the climb take's frame before the wide's first (_wide_in: one stretch of
               time with the wide).
  cl11 / cl22  (cl11_climb / cl22_dusk: since the insert the take's frames from _wide_in = 32 on, from "up")
               CLIMB_CAM, a crane rising behind the four from the road south-east of the stair's foot, with a KEYED
               LENS (CLIMB_LENS): 38 mm on the four and the anvils in their hands through "anvils", then a 13-frame
               zoom out to 26 mm while the crane rises, landing on "wall" / "dark" (the stair's top and the shelf
               with its planks and anvils at the right, against the sky). The four staggered 1.6 steps apart in a
               diagonal across the frame, Kai lowest, then Steve, Zuri, Ari (CLIMBERS: the order cl12 continues),
               each looking up the stair (LOOK_AHEAD; Kai glancing out over the road, LOOK_SIDE), each at his own
               point of the leg cycle (the stride leads: no lockstep), an anvil in every right hand.
  cl12 / cl23  LEGS_CAM, low on their right side 28 degrees behind square, tracking up the stair at 92 % of their
               pace (25 mm f/2.4): Kai's legs big in their stride at the left, Steve's legs a step above and ahead,
               the anvils in their right hands on the camera's side, the treads sliding down past them; both in full
               stride on "leg" and "day" (0.89-0.95 of full swing), Kai with his other leg forward (LEGGERS).
Every shot of the sequence moves on frame 1 (the walks are at speed from the first frame, the cameras linear) and
has no handheld (the repeats; see below). tools/legday_climb_check.py (this sequence's own: the repeats with every
climber and the camera, the keyed lens included, legs, feet on the treads, nobody in a block or topping out) passes;
tools/legday_climb_probe.py measures the heroes per frame without rendering; tools/legday_climb_still.py renders
staging / camera variants; tools/legday_climb_lens.py dumps cl11's geometry once and tries camera plans (crane, aim,
keyed lens) on it without Blender.

WHY ONE SEQUENCE FOR BOTH SKIES: cl22 / cl23 must be recognised as cl11 / cl12 again ("Keep lens, height and step
count identical and change only the light": the story's risk). One director makes both, from ONE camera each
(CLIMB_CAM and LEGS_CAM below: they start as the lead's CAMS "climb" / "legs"; yours to change, as long as each
stays ONE constant used by both of its shots) and ONE staging function each (_climb, _legs below): the dusk shots
call the same function with the same constants. Change a constant and both change together.
MEASURED ON THE STUB (tools.legday_palette, the heroes; the first voice's frames): cl11 704 the climbers x 27-47 %,
y 23-29 % (inside; small and bunched, 1.3 steps apart); cl12 755 the legs x 1-55 %, y 12-98 % (Kai, the nearer,
fills the lower frame).
BOTH FIXED: see each shot's NOW and MEASURED.

THE PLACE (films/legday_set.py, "THE ANVIL WALL"): the wall's road face (x = -1) looks EAST into the morning sun; the
stair: 18 stone-brick stairs on the road face at its south end, ascending north, step k at (-1, 27 + k, k), the top
step (-1, 44, 17) level with the walkway (z 18); one wide, no rail, open air on its east side. stair_z(y) (LS) = the
game's half-step heights (front half k + 0.5, back half k + 1). WALKING UP: Player.walk on a 3D polyline measures its
speed along the 3D line, so half-step nodes either float the feet between treads (the set's paths "stair_climb" /
"stair_ramp": up to a quarter or half block) or stall at every riser. The stubs walk the straight ramp (slope 1,
within a quarter block of every tread) and key the root's delta_location z per frame to put the feet exactly ON the
treads (_on_treads: the game's half-block step-up at each riser, DRAWN as the game draws an observed player: a
2-frame ramp, STEP_LERP; until the preview review a pop in one frame). Keep it or do better.
Anchors stair_foot (-0.5, 26.3), stair_top (-0.5, 44.75, 18), wall_top_south.
The shelf: planks at (0, 46..57, 17) two blocks out from the face, anvils on them at (0, y, 18): the lead's SHELF
puts eight of the day set (planks 3..10) on it in cl11 / cl12 and eight of the DUSK set in cl22 / cl23 (do not st.use
anvils). The face lanterns hang at (-1, 31, 9) (-1, 37, 14) (-1, 49, 11) (-1, 55, 11) (group legday_wall).
THE SKIES: cl11 / cl12 "gold" (the face lit by the sun in the east); cl22 / cl23 "dusk" (the sun down in the west,
  behind the wall: the face lit by its lanterns at 1.4, an indigo sky with the first stars). The cut INTO cl22 dips
  to black (films/legday.py DIPS: fading out over rd21's 1008-1010, black on 1011 and 1012, back by 1016); the lead
  re-arms the row inside the black (the pistons push from 1010.5, the planks OUT again from 1013: C.rearm). Nothing
  important on 1008-1015.
THE PACE (after review): the story bounds the climb: "a step shorter than seven frames hops: use a slow climb". The
  first stub read "slow" as a quarter of a walk (0.84 blocks/s, a step every 29 frames, legs +-19 degrees: the legs
  of "leg day" barely moved). Now CLIMB_PACE = 3.0 blocks/s HORIZONTAL = a step every 8 frames (the story's
  minimum is 7; a vanilla walk is 5.6), walked along the straight ramp at 3.0 x 1.414 = 4.24 blocks/s. The legs then
  swing about +-68 degrees, a full walk (engine.players measures the limb speed along the 3D ramp; the game uses the
  horizontal speed, which would give about +-50: the engine's is the bigger, more readable "pumping"). Keep every
  step at 7 frames or more, and keep the legs moving like a walk.
THE REPEATS (after review): each walk is planned over a FIXED length (CLIMB_FRAMES / LEGS_FRAMES, not the shot's)
  and at speed at both ends (ramp (False, False): nobody slows down for the cut), so cl22's first 49 frames are
  cl11's frame for frame and cl23 is cl12 (tools/legday_climb_check and tools.legday_state compare the shorter shot
  of each pair). The narration was re-spoken so that the words of cl23 fall on the same shot frames as cl12's (since
  the re-voice: They +2, call +5, it +10, leg +11, day +16 in BOTH, 37 frames each): key a word-synced action from
  cl12's offsets (C.T["cl12_legday"].at("leg") - C.T["cl12_legday"].frame_start) and apply the same offset in cl23.
THE RE-VOICE (Dec 2: the client's narrator, am_adam at x1.35): every shot is shorter (cl11 70 -> 49 frames, cl12 45
  -> 37, cl22 73 -> 51, cl23 45 -> 37) and its words closer together. THE TAKES ARE KEPT, NOT SPED UP: each pair's
  camera move and walks are still planned over its approved take (CLIMB_FRAMES 76; LEGS_CAM_FRAMES 45, LEGS_FRAMES
  48) at the approved rates (the crane 2.3 blocks a second up and 1.9 east, the climb a step every 8 frames: the
  game's pace does not speed up with the voice), and each shot now ENTERS its take some frames in (CLIMB_TRIM 17,
  LEGS_TRIM 4; _repeat_cam and _climbers). cl11 / cl22 are the take's frames +17 .. +65 / +67: "wall" and "dark"
  (both +37) are the take's +54, the approved "wall" frame (the shelf with its anvils against the sky at the upper
  right, the four in a diagonal at the left); "carry" .. "anvils" (+13 .. +25) are its +30 .. +42. The take's first
  17 frames (the crane at its lowest, the stair's foot) are not in the film any more, and its first aim is 0.8 block
  lower than approved (CLIMB_CAM: Steve's feet above the caption band on the first words). The lead's alternative,
  the whole crane at 1.46 x its speed (CLIMB_FRAMES 52), puts the camera of the approved "wall" frame on "wall" but
  the climbers 2.1 steps lower than in it: Steve out of the frame at the left (x -13 .. -4 %) on "wall", the four 58
  % inside the safe area (tools/legday_climb_probe, Dec 2); with the four started 2.1 steps higher it is this
  framing at 1.46 x the crane's speed, with the four at the frame's right on the first frame (x 41-80 %). cl12 /
  cl23 are the take's +4 .. +40 (its first frames, with Kai's back foot lowest in the frame, y 66-67 %, are out)
  with NEW STRIDE LEADS: "leg" (+11) and "day" (+16) are 5 frames apart, less than half a stride cycle (6.67), so no
  lead puts both exactly at full swing; Steve's walk starts 10 frames and Kai's 30 frames before the shot (LEGGERS'
  lead + LEGS_TRIM): full swing on +10 ("it") and +16.7, so on "leg" 0.89 / 0.94 and on "day" 0.95 / 0.91 of full
  swing (Steve / Kai; the old leads gave 0.71 on "leg"); Kai exactly three half cycles (20 frames) off Steve, his
  other leg forward on the same frames.
  (The crane of this paragraph, the approved take entered 17 frames in, is replaced by THE FIX PASS; the climbers'
  walks still use CLIMB_FRAMES / CLIMB_TRIM exactly as here.)
THE FIX PASS (Dec 2, after the re-voice review, 6.5: two majors and a minor, all confirmed with the probe):
  1. STEVE AND KAI SWAPPED PLACES ACROSS THE CUT into the legs shot (cl11 had Steve last, Kai 1.6 steps above him;
     cl12 has Steve ahead, Kai behind; at 522 | 523 the teal shirt jumped from the lower left to the upper right; the
     same at 1061 | 1062). CLIMBERS now puts Kai first (lowest) and Steve second, every position and stride lead
     unchanged; CLIMB_FOCUS follows the second climber (now Steve). At 522 Kai is the lower-left figure and Steve
     above-right of him, as on 523 (the motion out/test/legday_climb_fix_motion.mp4, both cuts).
  2. NO READABLE ANVIL ON "carry ... twelve ... anvils" (held anvils 13-26 px, faces 18-35 px, the bottom 45 % of the
     frame blank wall). A new crane, lower and further south, and a keyed lens (CLIMB_CAM, CLIMB_LENS): on "carry"
     487 .. "anvils" 499 the held anvils are 29-52 px on their long side (were 13-26), faces 29-48 px (were 21-31),
     the four filling the safe area (x 9-61 %, y 16-57 %) (those are the probe's PROJECTED BOXES of the item, its
     hands looked through: the VISIBLE silhouettes are smaller, see THE FINAL PASS 1). Searched on the dumped
     geometry (tools/legday_climb_lens:
     crane, aim and lens together, all four inside, feet out of the caption band), checked with the probe on every
     frame. What it does NOT fix: seen from behind, the held anvils are still DARK SHAPES against the shaded risers
     (the anvil's sides away from the sun, a held block at the game's 0.375 scale): bigger and clearly in their right
     hands, but not crisp anvil silhouettes. Tried and rejected (out/test/legday_climbfxV_*, _climbfxM_*): a camera
     more square to the wall (the anvils lit and against the lit face, but 24 px: the four's diagonal is long from
     the side, and the shelf then never comes into the frame, which "wall" must show); a crane above them looking
     down on the treads (anvils 25 px); the line tightened to 1.2 steps (only 10 % bigger). cl12, 1.5 s later, shows
     them in profile.
  3. THE SHELF AT THE FRAME EDGE ON "wall" (x 78-93 %, one anvil inside the 82 % line): now x 74-84 % on "wall" 511
     (five of eight inside), all eight inside from 515. Seen from lower down, 2-4 of 9 points of each shelf anvil show
     over its plank (were 4-6): the dark notched row is a little thinner; no road-level camera makes anvil shapes of
     them (the reviewer agrees); tp13 shows them from above.
THE FINAL PASS (Dec 3, after the second review, 7: one major, one minor; both confirmed):
  1. THE HELD ANVILS STILL DO NOT READ AS ANVILS ON "carry ... twelve ... anvils" (major). CONFIRMED, NOT FIXED: A
     DECISION FOR THE LEAD. Measured as the viewer sees them (tools/legday_climb_anvil, the reviewer's method made a
     tool: each frame rendered as it is and with the held anvils a flat magenta emission; the magenta left after the
     hands, legs, other climbers and treads in front, eroded 1 px for the glow, 540x960): VISIBLE area (Kai / Steve /
     Zuri / Ari) 907 / 442 / 423 / 393 px2 on "carry" 487, 837 / 625 / 363 / 311 on "twelve" 493, 541 / 421 / 399 /
     246 on "anvils" 499 (about 16-30 px across), against 2694 / 3131 on "leg" 534 and 2634 / 1499 on "day" 539 in
     cl12 (Kai / Steve), where they do read. Their tone is the risers' (luminance 0.31-0.36 against 0.37-0.49 just
     around them: contrast 0.05-0.16, cl12's is no better, 0.01-0.10: SIZE is what makes cl12's read). The FIX PASS's
     "29-52 px" were the probe's projected bound boxes (the hands looked through): not what is seen. Tried this pass,
     none kept (scratch planners on tools/legday_climb_lens's dumped geometry, then this tool): (a) the reviewer's
     stride leads +4 frames: Kai 1.18x on "anvils" but 0.37x on "twelve"; summed over the three anvil words 7179 ->
     6820 px2 (glow not eroded; out/test/legday_climbfin0_* / _climbfin4_*): "carry" .. "anvils" is 13 frames, one
     stride cycle (13.3),
     so every lead shows the same anvil on average and only moves which word gets the best frame: the leads stay; (b)
     the four 0.1-0.3 block nearer the stair's open edge: the risers stay behind the anvils (60-74 %); (c) a crane
     starting 2-6 blocks higher: risers 93-96 % behind them, Kai's feet into the caption band; (d) a start closer to
     Kai (the crane's first point 15-45 % of the way to his anvil, aim on him, 32-44 mm): nothing bigger with all four
     inside the safe area at the image speeds of now (<= 16 px a frame); (e) hill-climbs of crane, aim and lens: the
     only bigger anvils (x 1.5-2 on the box) come from a camera straight behind the four on the stair's axis, which
     stacks them, shows the wall face edge-on (no "whole height of the wall" on "wall") and leaves the shelf at x 82-90
     %. The held item is the game's (C.carry_anvil: the third-person block display at 0.375 scale, rotated); seen from
     behind it is a dark-grey block at the hand. THE LEAD'S CHOICE: (A) accept: in cl11 / cl22 the four carry small
     dark-grey items; the anvils read in hand in cl12 / cl23 (1.5 s later, 2600-3100 px2) and on the shelf in tp13;
     or (B) re-stage cl11's anvil half from in front (a camera ahead of the four on the open side looking back down
     the stair: faces and anvils toward the lens) and give up the shelf on "wall" (a MUST of the story's beat 11:
     tp13 shows the shelf).
  2. KAI'S BACK OF HEAD READ AS A FACE (minor): the lowest, biggest climber on the first words (head 43-55 px) was
     seen from 138 degrees off his face: the back of his skin (blond, a dark-red bow) read as a smiley looking at the
     lens above a body walking away. FIXED: LOOK_SIDE: Kai glances out over the road (his head 45 degrees to his
     right, 16 up, keyed once where his walk starts and held, as every look of the climb), 93 degrees off the lens on
     every frame (tools/legday_climb_probe): the crane sees the right side of his head (blond hair, an ear), the bow
     a sliver at its edge. 4.0 blocks (34 degrees, 104 off the lens) still showed the bow as two dots (looked at on
     474 and 1024). cl22 the same (the repeat: tools/legday_climb_check 0.00001, the heads included). LEGGERS (cl12 /
     cl23) unchanged.
THE LEAD'S INSERT (Dec 3, the lead's final pass; the open major of THE FINAL PASS 1, decided on stills):
  WHAT WAS TRIED. (1) The climb director's searches (THE FINAL PASS 1: stride leads, the four nearer the open edge, a
  higher crane, a closer start, crane / aim / lens hill-climbs): no camera of the crane set-up shows a held anvil
  bigger than about 30 px. (2) Insert cameras on cl11's own frames (tools/legday_climb_still --cam, the build's real
  climbers; out/test/legday_leadins_* / _leadind_* / _leadinf_* / _leading_* / _leadini_* / _leadinh_*, scratchpad
  lead_final/ins_*.png): from BEHIND or BESIDE-AND-BEHIND Kai (2.0 east, 0.9-2.0 south, at the anvil's height) the
  anvil is NOT IN THE PICTURE AT ALL (out/test/legday_leadine_cl11_climb_487_v0.png: his right hand empty to the
  eye): the game holds a block in front of the hand (thirdperson_righthand), and from behind his arm and body hide
  it; from AHEAD at the anvil's height it shows (ins_f) but the stair's treads ahead of him (rising with the
  stair) cut its foot and fill the lower frame with blurred blocks; from ahead and 0.8-1.4 ABOVE it, looking back
  down at his front (ins_g, ins_i), the anvil stands whole against his dark purple shirt and trousers. Framed at 2.6
  blocks, 35 mm, aimed 0.2 above it, the anvil sat in the caption band on 476 (out/test/legday_lead_cl11_anvil_476_
  zones.png); a second step, 3.0 blocks at 30 mm aimed 0.05 below it, kept it above the band on every word but put
  the top of his hair at y 3.6 % (palette_check: 'kai' 60 % inside on 499); ADOPTED (INSERT_CAM): 3.0 blocks, 27 mm.
  ADOPTED: cl11_anvil 474-505 ("Every day they carry twelve anvils") and cl22_anvil 1011-1039 ("But they carried all
  twelve back"), each cut to its wide on the narrator's cut before "up" (506 / 1040: no word moved, no cut moved:
  two cuts added). Kai alone in the insert, on his own walk (the same take as the wide, _wide_in); the wides enter
  the take 32 frames in, so cl11_climb is the old cl11's frames 506-522 exactly (render.py kept 16 of its 17 preview
  frames as current) and cl22_dusk repeats it frame for frame; cl22_anvil is cl11_anvil's take entered 3 frames in
  (it is 3 frames shorter), so its last frame is also the take's frame before the wide's. The dip, the re-arm and
  the "dusk_eight" shelf moved to cl22_anvil (films/legday.py DIPS, REARM, SHELF).
  MEASURED (INSERT_CAM at 27 mm, Kai's stride lead 0 (see THE INTEGRATION CHECK for lead 2); 540x960, 16
  samples: out/test/legday_lead_cl11_anvil_477 / _487 / _493 / _499
  [_zones].png and legday_lead_cl22_anvil_1017 / _1024 / _1028 / _1036.png; 360x640 strips scratchpad lead_final/
  ins27_gold_360.png, ins27_gold_zones_360.png, ins27_dusk_360.png; the 30 mm first framing: legday_lead_cl11_anvil_476
  / _505, ins_gold_360.png): tools/legday_climb_anvil (the visible silhouette, hands and treads in front of it
  counted): Kai's anvil 9644 / 8468 / 9660 px2 on "carry" 487 / "twelve" 493 / "anvils" 499 (box 108x114, 94x124,
  120x124 px; the crane's best was 907, cl12's 1499-3131; at 30 mm 11852 / 10444 / 12036), about 60-80 px across
  at 360x640; at dusk 8604 / 8816 / 10496 on "carried" 1017 / "all" 1024 / "twelve" 1028. Its contrast with what
  surrounds it is low (0.01-0.12: it is grey on his dark shirt AND on the lit wall), its SHAPE (top, waist, foot)
  carries it; it reads best on 477-489 (in front of his legs), least on "twelve" 493 (its top behind his hand, its
  foot on the tread's edge: out/test/legday_leadanv_cl11_anvil_493_crop.png) and on 499 (beside his hip against the
  wall, motion-blurred). His stride lead does not change its AREA (INSERT_LEAD 0 / 4 / 8: 8.0-10.3k px2 alike); it
  changes what is BEHIND it on each word, which decides whether it reads (THE INTEGRATION CHECK: lead 2 adopted).
  tools/legday_climb_probe on every frame: the anvil's foot over the caption band's top on 4 frames (at worst
  65.7 %, on no word), the top of his hair under the Reels top icons on 4 frames (at worst 9.4 %): the step-ups
  (the game's half-block pops) bob him 20 % of the frame; his face 120-130 px, 18-20 degrees off the lens (his
  LOOK_SIDE glance out over the road comes to the lens). tools.legday_palette 499 (30 mm, before the 27 mm move):
  stone G/R 0.94, the anvil 100 % inside, 'kai' 60 % inside (his hair): the reason for 27 mm (at 27 mm it passes:
  487 / 499 gold, 1028 / 1048 dusk, 'kai' 95-100 % inside: the integration check's run and mine). Previews: render.py
  270x480_7spp, cl11_anvil 474-505 and cl22_anvil 1011-1039 every frame, cl22_dusk 1040-1061 re-rendered (its
  frames moved 3 take frames), cl11_climb current (scratchpad lead_final/strip_cl11.png, the 30 mm version: the
  insert and the cut into the wide). tools/legday_climb_check: 0 failures (cl22_anvil repeats cl11_anvil over 29
  frames, 3 frames later in its take, 0.00001; cl22_dusk repeats cl11_climb over 17 frames, 0.00001).
  NOT DONE: the wide is now 17 / 22 frames (0.71 / 0.92 s): it carries "up the wall" (the reveal) only; nobody has
  watched the pair at full speed with the voice.
THE INTEGRATION CHECK (Dec 3, the independent check of the lead's pass, score 8.3, three minors; all confirmed):
  (1) THE ANVIL ON THE WORDS: at stride lead 0 the anvil read on "carry" 487 and 502-505 but was a grey smear on
  "twelve" 493 (half behind a tread edge) and "anvils" 499 (beside his hip against the wall): the same AREA, a
  different BACKGROUND. CONFIRMED on the 270x480 previews of every insert frame (scratchpad chk_fix/gold_lead0.png):
  the anvil reads on about 5 frames of each 13.3-frame stride, when it hangs in front of his dark legs. FIXED:
  INSERT_LEAD = 2, chosen by looking at every frame 483-505 for leads 2 and 3 (chk_fix/gold_d2.png, gold_d3.png)
  and the dusk insert for 2 (dusk_d2.png against dusk_d0.png). At 540x960 / 16 (out/test/legday_chkfix_cl11_anvil_
  487 / _493 / _499[_zones].png; lead 0 against 2: chk_fix/anv_lead0_vs_2.png): "carry" 487 in front of his legs,
  "anvils" 499-503 in front of his trousers (was a smear), "twelve" 493 beside his hand against the wall with its
  top plate showing (was behind the tread edge). Dusk (legday_chkfix_cl22_anvil_1024 / _1028 / _1036[_zones].png):
  "all" 1024 and "back" 1034-1037 in front of his legs, "twelve" 1028 beside his arm (weak, as before). No lead
  gives all three gold words ("twelve" is half a stride off "carry" and "anvils"). tools/legday_climb_anvil at lead
  2: 8567 / 6870 / 9408 px2 on 487 / 493 / 499 (its 'con' column, a ring MEAN, says nothing here: the anvil sits
  against dark trousers AND light treads at once). palette_check at 27 mm (the check's and now lead 2): 487 / 499
  pass, 'kai' 100 % inside, the anvil 100 %; the check also passed dusk 1028 / 1048. Previews: render.py 270x480_7spp
  474-505 and 1011-1039 re-rendered. The wide's Kai keeps lead 0: on the cut 505|506 his limbs are one frame of
  stride behind (a 40-px figure; his place is continuous: feet y 35.94 -> 36.06).
  (2) tp13 (films/legday_top.py). (3) these docstrings: the 30 mm framing is now named a step that was tried, the
  insert's docstrings say 27 mm and the measured box.
THE PREVIEW REVIEW (Dec 3, after the whole-film preview at 360x640 / 8 samples was watched at speed with the music;
  motion lens major, viewer lens minor; CONFIRMED on the code and the build): _on_treads keyed the root's
  delta_location z CONSTANT, so each half-block step-up happened between two frames while INSERT_CAM / LEGS_CAM move
  linearly: in the frame the climber slid down for 3 frames and snapped up in 1, a 6 Hz sawtooth (the reviewer's
  track of Kai's hair on the preview: -63 to -69 px of 640 in one frame on 478, 482 ... 502; the build: 9.6 % of the
  frame's height for Kai in cl11_anvil, 6.5 % Kai / 5.9 % Steve in cl12), the most visible motion of the inserts,
  right on "carry twelve anvils" and both "They call it leg day". THE GAME never draws a step-up as a jump: an
  observed player is interpolated (LivingEntity's SteppedInterpolationHandler, EntityType.updateInterval = 2 ticks
  for players). FIXED (every climber of the six shots: one function, so the repeats stay exact): the feet are keyed
  per frame at tread_height(p, f), the trailing mean of the stepped height over STEP_LERP = 3 frames (a 2-frame ramp
  per half step: 1/3, 2/3, all), LINEAR between the keys (the motion blur sees the ramp). The drawn feet lag up to
  1/3 block (then 1/6) under the new tread on the 2 frames after each step, as the game shows; tools/legday_climb_check
  now checks the feet at that drawn height (largest gap 0.0000, at most 0.333 under the real tread, never above it)
  and both checks measure "inside a block" from the game position (the tread). MEASURED (the reviewer's probe
  tools/check_legday_review_motion_steps on the new build, worst frame-to-frame jump of the head in the frame):
  cl11_anvil Kai 9.6 -> 2.7 %, cl12 Kai 6.5 -> 1.9 %, Steve 5.9 -> 1.8 %, cl11_climb 0.9-1.4 % (was 1.4-2.0).
  tools/legday_climb_check and tools.legday_state: 0 failures on both skies; the repeats 0.00001. Previews of all
  six shots re-rendered at 360x640 / 8 (render.py: 474-559, 1011-1098); stills (540x960, 16 samples, looked at)
  out/test/legday_review_fix_cl11_anvil_487 / _499, cl12_legday_536, cl22_anvil_1024, cl23_legday_1075[_zones].png.
  palette_check: cl11_anvil @487 the anvil 97 %, 'kai' 100 % inside; cl22_anvil @1024 (dusk, G/R 0.96) the anvil
  94 %, 'kai' 100 %; cl12 @534 / @539 ("leg" / "day") 'legs' 100 %, @536 84 % (Kai's back foot at y 64 %, as before
  the change: 62-65 % on 536); cl23 @1075 'legs' 84 %: all pass. On the new preview mp4 (Kai's hair tracked on every
  frame, scratchpad rvfix/bob.py): the largest frame-to-frame jump is 2.8 % of the height in cl11_anvil (was 5.2-7.7
  % up in one frame every 4) and 2.1 % in cl22_anvil (was 9.8-10.9 %), apart from the fade in from the dip (1015).
  THE DUSK LOOK (viewer lens minor: the dusk inserts read as the gold ones underexposed, no lantern light): ACCEPTED
  AS IT IS. The fix asked for a wall lantern at tread height just outside the frame; in the game a lantern only
  stands on a block or hangs under one (no wall mount: the face lanterns hang under corbels, FACE_LANTERNS), the stair
  is one block wide with open air on its east side and a lantern on a tread would block the climb, so a game-true
  one would need a new corbel in the frame of the wides and of the road shots; the two face lanterns over the
  insert's stretch, (-1, 31, 9) and (-1, 37, 14), already burn at the dusk level DUSK_LIGHTS 1.4, which is not
  raised (lit stone beside a lantern sits on palette_check's limit). The wides on both sides (cl22_dusk, tp24) carry
  the indigo / pink dusk; the close shots are readable (luma about 80 on the preview).
THE ANVILS IN HAND: whole in the morning (C.carry_anvil(p)), CHIPPED at dusk (C.carry_anvil(p, dusk=True)): the
  dusk anvils are the same ones that fell (legday_common THE CHIPPED ANVILS); the shelf's dusk set is chipped too.
TAGS (twins): steve / kai / zuri / ari _cl (cl11), _cl2 (cl12), _cl3 (cl22), _cl4 (cl23); kai_cl5 (cl11_anvil),
  kai_cl6 (cl22_anvil): each holds an anvil
  (C.carry_anvil), placed where its walk starts: trim + lead frames before its shot's first frame (17-26 frames in
  cl11 / cl22, 10 and 30 in cl12 / cl23: a pre-roll, allowed, since no twin of this sequence is in any other shot).
LIGHT: C.lights(s, "gold" | "dusk", near=(-1.0, 40.0, 8.0), radius=26.0) (the stair's lanterns and the face's).
PREVIEW samples for render.py previews: 7 (legday_common.PREVIEW_SAMPLES).
"""
from engine import shots
from films import legday_common as LC
from films import legday_set as LS

# ---------------------------------------------------------------------------------------------------------------
# the staging, ONE constant each for the gold shot and its dusk repeat
# ---------------------------------------------------------------------------------------------------------------
# THE TWO CAMERAS OF THE REPEATS: ONE constant each, used by the gold shot AND its dusk repeat. They start as the
# lead's CAMS "climb" / "legs" (legday_common); they are THIS sequence's to change (both shots change together:
# tools.legday_state checks that cl22 = cl11 and cl23 = cl12, cameras included, frame for frame).
# CLIMB_CAM (cl11 = cl22; THE FIX PASS): a CRANE behind the four from the road south-east of the stair's foot: it
#   starts 2.5 blocks up, 5.5 east of the stair and level with its foot (the four's diagonal shorter in the frame
#   than from the side, so the lens can be longer), and rises 5.2 blocks while it drifts 4 east and 1.9 north (6.8
#   blocks in the 49 frames, linear: moving on frame 1), its aim panning up the stair from the four to the stair's
#   top and the shelf. Planned over cl11's own length (CLIMB_CAM_FRAMES; no trim: pos / target on the shot's first
#   frame, pos1 / target1 on the frame after its last); cl22 runs the same move two frames further. f/4, focus on
#   the second climber's head (CLIMB_FOCUS). Looking north-north-west (the sun from the east: the face lit, the
#   risers in shade). Kai's feet, the lowest thing of the four, at most y 58 % (out of the caption band).
#   THE KEYED LENS (CLIMB_LENS, keyed per frame by _repeat_cam on the camera C.cam made): 38 mm through "anvils"
#   (the four big, their anvils 29-52 px), a smoothstep zoom out over 13 frames (+24 .. +37) to 26 mm on "wall" /
#   "dark", held to the cut: the pull back and the crane's rise reveal the wall, the stair's top and the shelf
#   together, on "up the wall". The old crane (the approved take, 24 mm, entered CLIMB_TRIM frames in) is kept in
#   the docstring's history (THE RE-VOICE); the climbers' walks still use CLIMB_FRAMES / CLIMB_TRIM.
CLIMB_CAM = dict(pos=(5.0, 25.9, 2.5), target=(-0.5, 34.0, 6.8), pos1=(9.0, 27.8, 7.7), target1=(0.5, 42.7, 11.1),
                 lens=26.0, fstop=4.0)
CLIMB_CAM_FRAMES = 49         # the crane's plan: cl11's length (cl22, 51 frames, runs two frames on at the same rate)
CLIMB_LENS = ((24, 38.0), (37, 26.0))   # (shot frame, mm): held before the first key and after the last,
#                               smoothstep between: 38 mm on "carry" (+13) .. "anvils" (+25), the zoom out from +24
#                               (after "anvils" 499) to "wall" (+37, 511); keyed per frame (_repeat_cam), cl22 the same
CLIMB_FOCUS = "steve"         # the focus rides on this climber's head (the second of the four: the group's middle;
#                               it was Kai while Kai was second)
# LEGS_CAM (cl12 = cl23): low on their right side, 28 degrees behind square (looking west-north-west, 5 degrees
#   down), 4.6 blocks off, 25 mm f/2.4, TRACKING up the stair at 92 % of their pace (they gain 0.4 block on it):
#   Kai's legs big in their stride at the left, Steve's legs a step above and ahead, the anvils in their right hands
#   on the camera side, the lit treads and shaded tread fronts sliding down past them. From the front-above the
#   stair's own steps hid their feet (out/test/legday_climbD_cl12_legday_761_v*); 45 degrees behind (az 135) hid the
#   anvils behind their arms (legday_climbG_cl12_legday_758_v0); beside the lens (the lead's b12) Kai filled the
#   lower frame (legs hero 23 % inside).
LEGS_CAM = dict(pos=(3.55, 30.10, 5.75), target=(-0.5, 32.25, 5.35), pos1=(3.55, 35.27, 10.93),
                target1=(-0.5, 37.42, 10.52), lens=25.0, fstop=2.4)
LEGS_CAM_FRAMES = 45          # the legs take's length: the track runs at its approved rate; cl12 / cl23 enter it
#                               LEGS_TRIM frames in and cut at 41 / 45 (91 %)
LOOK_AHEAD = (6.0, 2.5)       # every climber looks up the stair: at a point 6 blocks ahead, 2.5 above his eyes
#                               (about 23 degrees up), keyed once where his walk starts (no ease) and held
LOOK_SIDE = {"kai": 6.0}      # cl11 / cl22 only (THE FINAL PASS): blocks EAST (the stair's open side, the crane's
#                               side) added to that look point: Kai glances out over the road as he climbs (head 45
#                               degrees to his right of the stair, 16 up), so the crane sees the right side of his
#                               head (93 degrees off the lens, was 138), not the back with its dark-red bow (which read
#                               as a face; see THE FINAL PASS; 4.0 = 34 degrees still showed the bow as two dots); the
#                               legs shot (LEGGERS) keeps every look up the stair
# NO HANDHELD IN THE REPEATS: engine.shots draws the handheld drift from FILM time (frame / fps), so the same seed
# gives another drift 700 frames later (measured: 5.6 mm and 8.7 mm apart). The moves carry the life (linear: at
# speed on frame 1), planned per frame so a 49- and a 51-frame shot share their first 49 frames.
CLIMB_SEED = 31               # (kept for a director who adds a drift of his own that repeats; unused by the stub)
LEGS_SEED = 47
CLIMB_PACE = 3.0              # blocks / s HORIZONTAL up the stair: one step every 8 frames (the story: never under
#                               7); walked along the slope-1 ramp at CLIMB_PACE * sqrt(2) (legs about +-68 degrees)
CLIMBERS = (("kai", 3.0, 0), ("steve", 4.6, 9), ("zuri", 6.2, 3), ("ari", 7.8, 6))   # (role, step: y = 27 + step
#                                                       on the TAKE's first frame, stride lead in frames before it):
#                                                       KAI FIRST (the lowest), then Steve: the order of the legs shot
#                                                       (LEGGERS: Steve ahead, Kai behind), so nobody swaps places at
#                                                       the cut (THE FIX PASS; Steve was first before, the positions
#                                                       and leads are unchanged, only the roles traded).
#                                                       1.6 steps apart (2.3 blocks along the stair: four figures,
#                                                       never a clump); on the shots' first frame (CLIMB_TRIM in) they
#                                                       are on steps 5.1 / 6.7 / 8.3 / 9.9; Ari reaches step 17.3 (of
#                                                       17.7) on CLIMB_FRAMES, 16.1 at cl22's end: nobody tops out.
#                                                       THE STRIDE LEAD: every walk started on the same frame starts at
#                                                       the same point of the leg cycle (engine.players: legs at full
#                                                       swing), so the four climbed IN LOCKSTEP, a drill team; each walk
#                                                       starts `lead` frames before the take (a pre-roll: these twins
#                                                       are in no shot before), 0 / 9 / 3 / 6 of the 13.3-frame cycle
CLIMB_FRAMES = 76             # the climb take: every climb walk is planned over it (the approved take, made for the
#                               73-frame cl22 of the first voice; the crane is CLIMB_CAM_FRAMES' since THE FIX PASS)
CLIMB_TRIM = 17               # THE RE-VOICE: cl11 / cl22 enter the walks' take 17 frames in (the four on steps
#                               5.1 .. 9.9 on the first frame, at the approved pace)
LEGGERS = (("steve", 5.6, 6), ("kai", 4.4, 26))     # cl12 / cl23: (role, step on the take's first frame, lead
#                                                before the take): Steve, Kai 1.2 steps behind him (6.1 and 4.9 on
#                                                the shots' first frame). The stride leads (+ LEGS_TRIM: 10 and 30
#                                                frames before the shot): the cycle is 13.34 frames, full swing at
#                                                every half cycle (6.67), so full swing on +10 ("it") and +16.7;
#                                                "leg" (+11) 0.89 / 0.94, "day" (+16) 0.95 / 0.91 of it (Steve / Kai:
#                                                tools/legday_climb_check); with the first voice's leads 4 / 11 "leg"
#                                                was 0.71. Kai 20 frames (three half cycles) off Steve: his other leg
#                                                forward on the same frames (not in step)
LEGS_FRAMES = 48              # the length of the legs walk (>= LEGS_TRIM + 37 = 41)
LEGS_TRIM = 4                 # THE RE-VOICE: cl12 / cl23 are the legs take's frames +4 .. +40 (its first frames had
#                               Kai's back foot lowest, y 66-67 %)
# THE INSERT (the lead, Dec 3: see the module docstring, THE LEAD'S INSERT): cl11_anvil / cl22_anvil, the held anvil
# big. ONE camera for both, planned over the gold insert's frames (its take: cl11_anvil 474-505, 32 frames = _wide_in):
# it tracks Kai's held anvil up the stair from AHEAD of him on the stair's open (east) side, 1.15 above the anvil (above
# the treads ahead of him, which hid the anvil's foot from a level camera), looking back down at his front: the anvil
# in his right hand against his dark shirt and trousers, his face (he glances out over the road, LOOK_SIDE: toward
# this lens), the lit treads and the wall face behind him. Its path is a straight line along the anvil's mean path
# (a fit over 474-505: from (-0.12, 32.45, 6.25), 0.1185 north and 0.111 up a frame) at a fixed offset (2.55 east,
# 1.15 north, 1.15 up: 3.0 blocks; aim 0.1 west, 0.05 south, 0.05 above the anvil), 27 mm: the stair's half-block
# step-ups (the game's; drawn as a 2-frame ramp since the preview review, STEP_LERP, not a one-frame pop: the head
# jumps 2.7 % of the frame at worst, was 9.6) bob him 20 % of the frame's height, so head and anvil cannot both stay clear of the top
# icons and the caption band on every frame at a bigger scale: at 30 mm (aim 0.05 below) the top of his hair reached
# y 3.6 % and palette_check found 'kai' 60 % inside on 499; at 27 mm the hair's top is at 9.4 % at worst (4 frames
# under 13 %), the anvil's foot at 65.7 % at worst (4 frames over 62 %, none on a word), the anvil 19-27 % of the
# frame's width. f/2.8: the wall and the treads soft, the anvil and his face sharp (focus on the anvil). (Scouted
# first at 2.6 blocks, 35 mm, aimed 0.2 above the anvil: the anvil in the caption band on 476,
# out/test/legday_lead_cl11_anvil_476_zones.png.)
INSERT_CAM = dict(pos=(2.43, 33.60, 7.40), target=(-0.22, 32.40, 6.30), pos1=(2.43, 37.392, 10.952),
                  target1=(-0.22, 36.192, 9.852), lens=27.0, fstop=2.8)
INSERT_WHO = "kai"            # the climber whose anvil the insert shows: the lowest of the four, the first the wide
#                               shows at its lower left (the same walk as in the wide: CLIMBERS, LOOK_SIDE)
INSERT_LEAD = 2               # his stride lead in the insert (frames before the take; None: his CLIMBERS lead, 0). A
#                               lead changes only WHERE IN THE LEG CYCLE he is on a frame, never where he is on the
#                               stair (the walk is planned from the take's first frame): his twin in the wide keeps
#                               CLIMBERS' (0; 2 there would put him one frame off Zuri's 3, in step). CHOSEN BY WHAT
#                               IS BEHIND THE ANVIL, not by its area (the integration check, Dec 3): the anvil reads
#                               as an anvil on about 5 frames of each 13.3-frame stride, when it hangs in front of
#                               his dark trousers and legs; on the rest it is beside his arm against the grey wall or
#                               half behind a tread edge (same area, no outline). "carry" 487 and "anvils" 499 are 12
#                               frames apart (0.9 of a stride), "twelve" 493 half a stride off both, so no lead gives
#                               all three. 0 (the first version): good on 487-491 and 502-505, a smear on 493-500
#                               (behind the tread edge on "twelve", beside his hip on "anvils"). 2 (adopted): good on
#                               "carry" 487-489 and on "anvils" 499-503, "twelve" 493 beside his hand against the
#                               wall with its top plate showing; dusk: good 1020-1023 and on "back" 1034-1037, fair on
#                               "carried" / "twelve", weak on "all" 1024. 3: "anvils" good from 499 but the insert's
#                               last frames 502-505 a smear going into the cut. Sheets: scratchpad chk_fix/gold_d2.png,
#                               gold_d3.png, gold_lead0b.png, dusk_d2.png, dusk_d0.png (270x480, 7 samples); 540x960 /
#                               16: out/test/legday_lead2_anv2_cl11_anvil_487 / _493 / _499.png (and _crop.png). At the
#                               cut 505|506 his limbs in the wide are 1 frame behind (phase 33 -> 32) on a 40-px figure


def _ramp_z(y):
    """The straight ramp up the stair (slope 1): never more than a quarter block off the game's half steps."""
    return (y - LS.STAIR_Y0) + 0.25


STEP_LERP = 3                 # THE PREVIEW REVIEW (Dec 3): the game DRAWS an observed player's half-block step-up
#                               interpolated, never as a jump: LivingEntity's SteppedInterpolationHandler over
#                               EntityType.updateInterval = 2 ticks for players (2.4 frames at 24 fps). Modelled as
#                               the trailing mean of the stepped height over STEP_LERP frames (f, f - 1, f - 2): each
#                               half-block step is a 2-frame ramp (1/3, 2/3, all of it), the feet up to 1/3 block
#                               (then 1/6) below the new tread on the two frames after it, as the game shows. 1 = the
#                               old one-frame pop (a 6 Hz sawtooth of the head under a smooth tracking camera).


def tread_height(p, f, lerp=None):
    """The height the game DRAWS a stair climber's feet at on frame f: the trailing mean over `lerp` (STEP_LERP)
    frames of the stepped height (LS.stair_z on the stair's treads; the walk's own z off it)."""
    n = STEP_LERP if lerp is None else int(lerp)
    hs = []
    for k in range(max(1, n)):
        pos = p.pos_at(f - k)
        hs.append(LS.stair_z(pos.y) if LS.STAIR_Y0 <= pos.y <= LS.STAIR_Y0 + LS.STEPS else pos.z)
    return sum(hs) / len(hs)


def _on_treads(p, f0, f1):
    """Put the feet of a player walking the straight ramp ON the treads as the game draws him: the root's
    delta_location z (unused by the engine) keyed on every frame to tread_height(p, f) - the ramp's z, LINEAR
    between the per-frame keys (the motion blur sees the ramp too). The game's step-up (the player's position, not
    his legs) is a half-block jump of the server position, drawn over 2 ticks (STEP_LERP; until the preview review a
    pop in one frame, keyed CONSTANT). Back to 0 after f1."""
    root = p.root
    for f in range(int(f0), int(f1) + 1):
        root.delta_location[2] = tread_height(p, f) - p.pos_at(f).z
        root.keyframe_insert("delta_location", index=2, frame=f)
    root.delta_location[2] = 0.0
    root.keyframe_insert("delta_location", index=2, frame=int(f1) + 1)
    for fc in shots.fcurves_of(root):
        if fc.data_path == "delta_location":
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def _climbers(C, s, tag, cast, frames, trim, dusk, side=None):
    """Players of `cast` [(role, step, lead)] climbing the stair with an anvil in hand (chipped at dusk:
    C.carry_anvil) at CLIMB_PACE (horizontal), looking up the stair (LOOK_AHEAD; `side` {role: blocks east added to
    the look point}: LOOK_SIDE in cl11 / cl22), their feet on the treads
    (_on_treads), at speed on both ends. THE TAKE: each walk is planned over `frames` frames from the take's first
    frame, where he stands on `step` (a constant: the gold shot and its dusk repeat get the same walk), and starts
    `lead` frames BEFORE it, that much lower on the stair, so that each is at his own point of the leg cycle (see
    CLIMBERS / LEGGERS). The shot enters its take `trim` frames in (the re-voice: CLIMB_TRIM / LEGS_TRIM): on s's
    first frame he is `trim` frames up the take, and his walk started trim + lead frames before it (a pre-roll:
    these twins are in no other shot). Returns them."""
    f0, f1 = s.frame_start, s.frame_end
    top = LS.STAIR_Y0 + LS.STEPS - 0.3
    if trim + (f1 - f0 + 1) > frames:
        raise ValueError("%s: a %d-frame take entered %d frames in ends before the shot (%d frames)"
                         % (s.name, frames, trim, f1 - f0 + 1))
    out = []
    for role, step, lead in cast:
        p = C.actor(role, tag)
        y0 = LS.STAIR_Y0 + step                                 # where he is on the TAKE's first frame
        ys = y0 - CLIMB_PACE * lead / 24.0                      # where his walk starts, `lead` frames before it
        y1 = y0 + CLIMB_PACE * frames / 24.0
        if y1 > top:
            raise ValueError("%s_%s would top out (step %.1f): lower his start" % (role, tag, y1 - LS.STAIR_Y0))
        a, b = (-0.5, ys, _ramp_z(ys)), (-0.5, y1, _ramp_z(y1))
        fs = f0 - int(trim) - int(lead)
        p.place(fs, a, LC.yaw_to(a, b))
        p._legday_anvil = C.carry_anvil(p, dusk=dusk)          # the held item (the insert focuses on it)
        eye = LS.stair_z(ys) + p.eye_height
        dx = (side or {}).get(role, 0.0)
        p.look_at(fs, (-0.5 + dx, ys + LOOK_AHEAD[0], eye + LOOK_AHEAD[1]), ease=0)    # up the stair, held
        p.walk(fs, [a, b], speed=CLIMB_PACE * 2 ** 0.5, ramp=(False, False))
        _on_treads(p, fs, f1)
        out.append(p)
    return out


def _lens_at(keys, k):
    """The keyed lens on frame k of the plan: held before the first key and after the last, smoothstep between."""
    keys = sorted(keys)
    if k <= keys[0][0]:
        return float(keys[0][1])
    for (k0, a), (k1, b) in zip(keys, keys[1:]):
        if k <= k1:
            u = (k - k0) / float(k1 - k0)
            return a + (b - a) * u * u * (3.0 - 2.0 * u)
    return float(keys[-1][1])


def _repeat_cam(C, s, spec, frames, trim=0, focus=None, lens=None):
    """A camera whose move runs at the same rate in a shot and its repeat: spec's move (pos -> pos1, target ->
    target1) is the TAKE's, planned over `frames` frames; the shot enters it `trim` frames in and is cut to its own
    length (linear: frame k of two shots of different lengths is the same camera, at the take's rate). No handheld
    (see above). lens: ((plan frame, mm), ...) keys the focal length on the camera C.cam made (every frame from the
    shot's first to the one after its last, linear between them; plan frame = trim + shot frame), so a repeat zooms
    on the same frames as its gold shot."""
    c = dict(spec)
    n = s.frame_end - s.frame_start + 1
    k0, k1 = trim / float(frames), (trim + n) / float(frames)
    for a, b in (("pos", "pos1"), ("target", "target1")):
        if b in c:
            p0, p1 = c[a], c[b]
            c[a] = tuple(p + (q - p) * k0 for p, q in zip(p0, p1))
            c[b] = tuple(p + (q - p) * k1 for p, q in zip(p0, p1))
    out = C.cam(s, None, focus=focus, handheld=0, ease="linear", **c)
    if lens:
        cam = s.camera.data
        for f in range(s.frame_start, s.frame_end + 2):
            cam.lens = _lens_at(lens, trim + f - s.frame_start)
            cam.keyframe_insert("lens", frame=f)
        for fc in shots.fcurves_of(cam):
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    return out


def _wide_in(C):
    """Frames from the insert's first frame to the wide's in the gold pair (cl11_anvil 474 -> cl11_climb 506, the
    cut before "up": 32). THE TAKE of the climb is cut there in BOTH pairs: each wide enters its take (crane, lens,
    walks) this many frames in, and each insert ends on the take's frame before it (cl11_anvil enters 0 frames in,
    cl22_anvil, 29 frames long, 3 frames in): time runs straight through both cuts, and the two wides are one take
    frame for frame (the same for the two inserts, 3 frames apart)."""
    return C.T["cl11_climb"].frame_start - C.T["cl11_anvil"].frame_start


def _climb(st, s, C, tag, sky):
    """cl11 and cl22 (the wides, since the lead's insert): CLIMB_CAM, the four climbers, the lights of the sky; the
    take entered _wide_in frames in (the frames before it are the insert's)."""
    k = _wide_in(C)
    cl = _climbers(C, s, tag, CLIMBERS, CLIMB_FRAMES, CLIMB_TRIM + k, dusk=(sky == "dusk"), side=LOOK_SIDE)
    st.use(s, *cl)
    focus = [p for p, (role, _step, _lead) in zip(cl, CLIMBERS) if role == CLIMB_FOCUS][0]
    _repeat_cam(C, s, CLIMB_CAM, CLIMB_CAM_FRAMES, k, focus=focus.head, lens=CLIMB_LENS)
    st.hero(s, "climbers", *cl)
    C.lights(s, sky, near=(-1.0, 40.0, 8.0), radius=26.0)
    return cl


def _insert(st, s, C, tag, sky):
    """cl11_anvil and cl22_anvil: INSERT_CAM on Kai's held anvil (whole in the morning, chipped at dusk), the same
    walk as in the wide (CLIMBERS, CLIMB_TRIM, LOOK_SIDE); the shot ends on the take's frame before the wide's first
    (_wide_in), so the insert and the wide are one stretch of time."""
    k = _wide_in(C)
    t = k - (s.frame_end - s.frame_start + 1)          # where this insert enters the take: cl11 0, cl22 3
    if t < 0:
        raise ValueError("%s is longer than the gold insert (%d frames)" % (s.name, k))
    cast = [(r, st_, lead if INSERT_LEAD is None else INSERT_LEAD) for r, st_, lead in CLIMBERS if r == INSERT_WHO]
    (p,) = _climbers(C, s, tag, cast, CLIMB_FRAMES, CLIMB_TRIM + t, dusk=(sky == "dusk"), side=LOOK_SIDE)
    st.use(s, p)
    _repeat_cam(C, s, INSERT_CAM, k, t, focus=p._legday_anvil)
    st.hero(s, "the anvil", p._legday_anvil)
    st.hero(s, INSERT_WHO, p)
    C.lights(s, sky, near=(-1.0, 34.0, 7.0), radius=16.0)
    return p


def _legs(st, s, C, tag, sky):
    """cl12 and cl23: LEGS_CAM, Steve and Kai climbing past the lens."""
    cl = _climbers(C, s, tag, LEGGERS, LEGS_FRAMES, LEGS_TRIM, dusk=(sky == "dusk"))
    st.use(s, *cl)
    _repeat_cam(C, s, LEGS_CAM, LEGS_CAM_FRAMES, LEGS_TRIM, focus=cl[0].parts["leg_r"])
    st.hero(s, "legs", *[p.parts[k] for p in cl for k in ("leg_r", "leg_l")])    # the LEGS (a Character = its head)
    C.lights(s, sky, near=(-1.0, 33.0, 6.0), radius=16.0)
    return cl


def cl11_anvil(st, s, C, nar):
    """BEAT 11 (first half, THE LEAD'S INSERT)  "Every day they carry twelve anvils"   frames 474-505 (32 f, 1.33 s),
    sky gold. Words: Every 476, day 481, they 485, carry 487, twelve 493, anvils 499 (spoken to 505); the cut to
    cl11_climb is the narrator's cut before "up" (506).
    WHY (the open major of the climb's last review, decided by the lead): from the crane behind the four the held
    anvils were 16-30 px dark blobs hidden by the hands and legs (tools/legday_climb_anvil: 246-907 px2 visible);
    no camera of that set-up shows one. The game's held block is 0.375 of a block in the hand, IN FRONT of the hand:
    from behind, the arm hides it; from the front and a little above it stands against the player's dark clothes.
    NOW: INSERT_CAM, 27 mm f/2.8, tracking up the stair with Kai from ahead of him on the open side, 1.15 above his
    anvil, looking back down at his front: the whole anvil in his right hand (its box 90-120 px at 540, visible
    8.1-9.2k px2 on the anvil words), his face (he glances out over the road: toward the lens), the lit treads and
    the wall behind him, soft. Kai is the climber the wide then shows lowest at its lower left, on the same walk (the
    same take: _wide_in), his stride lead INSERT_LEAD = 2 (chosen so that the anvil hangs in front of his trousers on
    "carry" and "anvils": see INSERT_LEAD).
    MEASURED: see the module docstring, THE LEAD'S INSERT and THE INTEGRATION CHECK."""
    _insert(st, s, C, "cl5", "gold")


def cl11_climb(st, s, C, nar):
    """BEAT 11  "Every day they carry twelve anvils up the wall."   frames 474-522 (49 f, 2.04 s), sky gold.
    Words: Every 476, day 481, they 485, carry 487, twelve 493, anvils 499, up 506, the 509, wall 511.
    SINCE THE LEAD'S INSERT (Dec 3): THIS SHOT IS 506-522 (17 f, 0.71 s): "up 506, the 509, wall 511"; 474-505 are
    cl11_anvil's (the held anvil big). Its take is entered _wide_in = 32 frames in (the crane, the keyed lens and the
    four walks), so its 17 frames are EXACTLY the frames 506-522 of the shot described below (render.py kept 16 of the
    17 preview frames current): on 506 the zoom is at 30 mm and closing, on "wall" 511 26 mm with the shelf and its
    anvils at the right against the sky. Everything below about 474-505 now describes cl11_anvil's stretch of the
    take, which the film no longer shows from this camera.
    (With the first voice: 669-738, 70 frames, "wall" on 723 = +54.)

    STORY: About 3.0 s. Low angle from the road: a tall stone wall beside the road into the village with a long stair
    up its end. Steve, Kai, Zuri and Ari climb the stairs in a staggered line, each holding an anvil. Along the top,
    eight anvils already stand on a shelf of oak planks that hangs out over the road, receding against the gold sky.
    Cast: Steve, Kai, Zuri, Ari. Effects: four anvils as held items, eight anvils as blocks on the plank shelf, tall
    stone wall with a long stair, walking up stairs.

    MUST BE SEEN, ON WHICH WORD
      frame 474       the four already climbing (walking at speed on it: their walks start 17-26 frames before), the
                      camera moving
      "carry" 487 .. "anvils" 499   the anvils in their hands (held items: they read from the side and below)
      "wall" 511      the whole height of the wall, the stair, the shelf hanging out over the road against the sky
      the shelf       EIGHT anvils on it (the lead's SHELF "eight": planks 3..10; the 12th piston at the north end is
                      not there yet: the narrator sets it in tp13); 8 up + 4 carried = 12
    SHARED: CLIMB_CAM / CLIMB_CAM_FRAMES / CLIMB_LENS (= cl22_dusk exactly, the zoom included; no handheld:
      _repeat_cam), CLIMBERS / CLIMB_PACE / CLIMB_FRAMES / CLIMB_TRIM (= cl22).
    NEIGHBOURS: before, sq10_cheating (the square); after, cl12_legday (on the stair, their legs).
    RISKS (story): "A wall 18 blocks high throws a long shadow at golden hour and is hard to hold in one frame with the
      road. Build it so its road face looks at the sun and shoot the wall shots tall and low." (done: the face looks
      east into the sun). "Walking up stairs with a held anvil is a new move, and a step shorter than seven frames
      hops. Use a slow climb ... Fallback: a ground-level side view in which the climbers cross the frame behind the
      stair's edge, seen from the waist up."
    MEASURED (the set builder, out/test/legday_set_b11_climb[_zones].png and the alternative _b11e_climb_east): from
      the road south-east (b11, 28 mm): the face, the stair, four climbers, the face lanterns all read; THE SHELF'S
      ANVILS SHOW ONLY AS A SLIVER over the planks from below. From across the road (b11e, 18 mm): the anvils read,
      the climbers small at the left edge. The lead's scouting of the choice: see films/legday_common.py CAMS
      "climb". THE LEAD'S SCOUT (the stubs, 540x960, 16 samples; the first voice's frame numbers):
      out/test/legday_scout_cl11_climb_704.png and legday_scout_cl22_dusk_1408.png (the same frame + 35 under both
      skies: they read as two times of day; re-rendered after review: _1408); a middle camera from (11.0, 28.0,
      0.9), 24 mm (legday_scout_climbvar_cl11_climb_704_v0.png) made the climbers smaller, still hid the anvils
      behind their planks and put meadow tufts in the lens: not adopted. In the first stub Steve (step 3.75, walking
      at a quarter pace) was cut by the left edge on 704. If you need another camera for this shot, it changes cl22
      too: say so in your result (a shared camera).
    THE PACE (the review): a step every 8 frames (CLIMB_PACE 3.0), not 29: see the module docstring.
    NOW (THE FIX PASS, Dec 2; THE FINAL PASS, Dec 3: Kai's glance): CLIMB_CAM, a crane behind the four from the road
      south-east of the stair's foot,
      rising from (5.0, 25.9, 2.5) to (8.9, 27.8, 7.6) on 522 (6.8 blocks in the shot, linear: moving on frame 1),
      its aim panning up the stair from the four to the stair's top; THE KEYED LENS (CLIMB_LENS): 38 mm from 474
      through "anvils" (499), a smoothstep zoom out to 26 mm from +24 to "wall" (+37, 511), held to the cut (30 mm
      on "up", 26.8 on "the"); f/4, focus on Steve's head. KAI, STEVE, Zuri, Ari (in that order: Kai lowest, as in
      cl12) on steps 5.1 / 6.7 / 8.3 / 9.9 on 474 (1.6 apart: a diagonal across the frame from lower left to upper
      right), a step every 8 frames, each looking up the stair (LOOK_AHEAD) but Kai, who glances out over the road
      (LOOK_SIDE: his head 45 degrees to his right, the side of his head to the crane), each at his own point of the
      leg cycle (stride leads 0 / 9 / 3 / 6 before the take: no lockstep), a whole anvil in every right hand.
      474 .. 499: the four fill the safe area, big, seen from behind-right, the anvils at their right hips. 499 ..
      511: the crane rises and the lens pulls back on "up the wall": the wall opens below them, the stair's top and
      the shelf come in at the right (its planks from about 487 at the frame's edge, its anvils from "up" 506), the
      road and the meadow at the lower right; on "wall" the four at the left-centre, the shelf with its eight anvils
      against the sky at the right. Hero: the climbers.
      MEASURED (the climb director, Dec 2; tools/legday_climb_probe on EVERY frame; stills out/test/
      legday_climbfx_cl11_climb_474 / _487 / _499 / _511[_zones].png, 540x960, 16 samples; tools/legday_climb_palette
      487 / 499 / 511; the motion out/test/legday_climb_fix_motion.mp4): the climbers 100 % inside the safe area on
      every frame (heads x 20-75 % y 23-43 % on 474, x 14-65 % y 17-40 % on "carry", x 10-57 % y 17-37 % on
      "anvils", x 20-51 % y 26-39 % on "wall"); faces (Kai / Steve / Zuri / Ari) 55 / 45 / 39 / 34 px on 474,
      48 / 41 / 35 / 32 on "carry", 43 / 37 / 33 / 29 on "anvils", 27 / 23 / 21 / 19 on "wall" (before: 21-35 on the
      first words, 18-26 on "wall"); the anvils in hand: the probe's PROJECTED boxes 29-52 px on 487-499 (before:
      13-26), their centres in clear view on every frame but three (476 Steve, 485 Kai, 519 Ari: behind a tread
      edge), but their VISIBLE silhouettes (THE FINAL PASS 1) 246-907 px2, about 16-30 px across; the lowest foot
      (Kai's) at most y 58 % on any
      frame (was 60-62 % on "Every" .. "they"), the anvils in hand at most y 55 %; the shelf's anvils x 95-108 % on
      "anvils", x 74-84 % on "wall" (five of eight inside the 82 % line, all eight from 515; 2-3 of 9 points of each
      seen over its plank from this height), x 68-79 % at the end. palette_check: 487 stone G/R 0.94, planks s
      0.47, Steve's shirt hue 177, hero x 15-63 % y 17-39 %; 499 hero x 10-56 % y 18-36 %; 511 G/R 0.94, plants
      1.15, hero x 22-49 % y 27-39 %: all pass, 100 % inside. On the motion (every frame): the four climb from the
      first frame under a slowly rising crane; the pull back on "up the wall" (13 frames, eased) reads as a reveal,
      not a whip (the shelf travels about 10 px a frame at 540 wide at its fastest); the cut 522 | 523 keeps Kai
      lower left and Steve above right of him.
      MEASURED (THE FINAL PASS, Dec 3; stills out/test/legday_climbfin_cl11_climb_474 / _487 / _499 / _511[_zones].png,
      540x960, 16 samples; tools/legday_climb_anvil 487 / 493 / 499 (out/test/legday_climbfinA_cl11_climb_*); the
      previews re-rendered at step 1 (out/preview/legday/270x480_7spp) and the motion out/test/
      legday_climb_final_motion.mp4): Kai 93 degrees off the lens on every frame (was 138; tools/legday_climb_probe),
      his head x 11-34 % y 30-43 % on the first words (inside), face 55 / 48 / 43 / 27 px on 474 / "carry" /
      "anvils" / "wall" as before; on the stills and every preview frame the blond head reads turned to his right
      (hair, an ear), the bow a sliver at its back edge: no face on the back of his head. Held anvils, visible (Kai /
      Steve / Zuri / Ari): 907 / 442 / 423 / 393 px2 on "carry", 837 / 625 / 363 / 311 on "twelve", 541 / 421 / 399
      / 246 on "anvils"; contrast with what surrounds them 0.05-0.16.
      NOT DONE (THE LEAD'S DECISION, THE FINAL PASS 1): the anvils in hand read as small dark-grey items at the right
      hands, not as anvils; they read in cl12 (2600-3100 px2); the shelf's anvils are never seen from above (tp13).
    """
    _climb(st, s, C, "cl", "gold")


def cl12_legday(st, s, C, nar):
    """BEAT 12  "They call it leg day."   frames 523-559 (37 f, 1.54 s), sky gold.
    Words: They 525, call 528, it 533, leg 534, day 539. The pause after it (0.34 s and b12's 0.7 s, the lead's
    re-voice) makes this shot exactly as long as cl23 (37 frames) with its words on the same shot frames (+2 +5 +10
    +11 +16): the repeat is frame for frame. (With the first voice: 739-783, 45 frames, +2 +7 +13 +16 +22.)

    STORY: About 2.0 s. Ground-level close shot on the stairs: Steve's legs pump up the steps past the lens with an
    anvil in his hand, Kai's legs right behind him. This exact set-up comes back at dusk for the second They call it
    leg day.
    Cast: Steve, Kai. Effects: two anvils as held items, stone stairs, walking up stairs, no step shorter than seven
    frames.

    MUST BE SEEN, ON WHICH WORD
      frame 523       Steve's legs already climbing into the frame
      "leg" 534 .. "day" 539   his legs pumping up the steps past the lens, the anvil in his hand; Kai's legs right
                      behind him
      the steps       the game's half steps (stair_z): the feet land on the treads, never in the air or in the stone
    SHARED: LEGS_CAM (= cl23 exactly; no handheld: _repeat_cam), LEGGERS / CLIMB_PACE / LEGS_FRAMES / LEGS_TRIM
      (= cl23). Key any word-synced action by its offset in THIS shot and apply the same offset in cl23 (identical:
      +2 +5 +10 +11 +16).
    NEIGHBOURS: before, cl11_climb; after, tp13_sticky (the wall top).
    MEASURED (the set builder, out/test/legday_set_b12_legs[_zones].png): beside the stair's open east edge at knee
      height, 24 mm: Steve's legs and anvil climbing past the lens; Kai below, out of frame at that instant (he must
      come in: start him nearer).
    NOW: LEGS_CAM, low on their right side 28 degrees behind square (25 mm f/2.4; the take from (3.55, 30.1, 5.75),
      4.6 blocks off, 5 degrees down), TRACKING up the stair at 92 % of their pace so they gain on it; focus on
      Steve's right leg. THE RE-VOICE: the shot is the take's frames +4 .. +40 (LEGS_TRIM; the track at its approved
      rate over LEGS_CAM_FRAMES 45), Steve on step 6.1, Kai 1.2 steps behind him (4.9) on 523, a step every 8
      frames, legs swinging 68 degrees, each looking up the stair, a whole anvil in each right hand on the camera's
      side; NEW STRIDE LEADS (their walks start 10 / 30 frames before the shot): full swing on "it" (533, +10) and
      +16.7, so on "leg" (534) Steve 0.89 / Kai 0.94 of full swing and on "day" (539) 0.95 / 0.91, Kai's other leg
      forward on the same frames. Kai's legs big in their stride at the left, Steve's legs a step above and ahead,
      the lit treads and shaded tread fronts sliding down past them. Hero: the legs (both pairs).
      THE FIX PASS: unchanged; cl11 now has the same order (Kai lowest, Steve above him), so nobody swaps places at
      522 | 523 (or 1061 | 1062).
      MEASURED (the climb director, Dec 2; tools/legday_climb_probe every frame; tools/legday_climb_check; stills
      out/test/legday_climbrv_cl12_legday_534 / _539[_zones].png (540x960, 16 samples); tools/legday_climb_palette
      534; the motion out/test/legday_climb_revoice_motion.mp4 and, re-joined in the fix pass with this shot's
      unchanged frames at step 1, out/test/legday_climb_fix_motion.mp4, every frame of this shot): the legs hero
      87-100 % inside the safe area (100 % on "leg" and "day"); Kai's back foot reaches the top of the caption band
      for a frame at a time once a step (y 62-65 % on 523, 531-532, 536, 544; with no trim 66-67 % on the first two
      frames), its toe in the frame's left third (x 15-35 %, looked at on the preview) touching the band's top edge
      (the caption word is centred; the reviewer agrees: no problem); Steve's head in the top UI zone (y 4-15 %: the
      back of his head, a legs shot). The anvils' centres in clear view on 70 of the 74 player-frames
      (behind a tread edge on 4); each pair of legs seen on every frame, a foot behind a tread or the other player's
      body at times (the probe's rays). palette_check 534: stone G/R 0.95, Steve's shirt hue 176, pants min 74,
      hero 'legs' x 12-76 %, y 32-56 %, 100 % inside: all pass.
      On the motion (every frame, 523-559): both pairs in full stride on "it" / "leg" (533-534) and again on "day"
      (539), Kai's other leg forward, the step-up pops at the risers, nothing stops. tools/legday_climb_check:
      swing 68 degrees, a step every 8.0 frames, feet on the treads on every frame. The first stub's numbers for
      comparison: legs x 1-55 %, y 12-98 %, 23 % inside.
    """
    _legs(st, s, C, "cl2", "gold")


def cl22_anvil(st, s, C, nar):
    """BEAT 22 (first half, THE LEAD'S INSERT, the repeat of cl11_anvil at dusk)  "But they carried all twelve back"
    frames 1011-1039 (29 f, 1.21 s), sky DUSK. Words: But 1013, they 1014, carried 1017, all 1024, twelve 1028, back
    1036 (spoken to 1039); the cut to cl22_dusk is the narrator's cut before "up" (1040).
    THE DIP (films/legday.py DIPS, moved here from cl22_dusk): black on 1011 and 1012 (fading out over rd21's
    1008-1010), back by 1016; the lead's C.rearm (REARM, now this shot) pushes the twelve planks out inside the black.
    NOW: cl11_anvil's set-up exactly (INSERT_CAM, Kai's walk) under the dusk lights, the anvil in his hand CHIPPED
    (the same anvils that fell: C.carry_anvil(p, dusk=True)); the take entered 3 frames in, so that its last frame
    (1039) is the take's frame before cl22_dusk's first, as in gold (cl22_anvil frame k = cl11_anvil frame k + 3:
    tools.legday_state and tools.legday_climb_check compare them so).
    MEASURED: see the module docstring, THE LEAD'S INSERT."""
    _insert(st, s, C, "cl6", "dusk")


def cl22_dusk(st, s, C, nar):
    """BEAT 22  "But they carried all twelve back up before dark."   frames 1011-1061 (51 f, 2.12 s), sky DUSK.
    Words: But 1013, they 1014, carried 1017, all 1024, twelve 1028, back 1036, up 1040, before 1043, dark 1048.
    SINCE THE LEAD'S INSERT (Dec 3): THIS SHOT IS 1040-1061 (22 f, 0.92 s): "up 1040, before 1043, dark 1048"; 1011-
    1039 are cl22_anvil's (the chipped anvil big; THE DIP and the lead's re-arm moved there). It enters the take 32
    frames in like cl11_climb, so its first 17 frames are cl11_climb's frame for frame (tools/legday_climb_check,
    tools.legday_state) and its last 5 continue the crane at the same rate; "dark" 1048 is the take's +40 (26 mm, the
    shelf with the eight chipped dusk anvils against the indigo sky). The preview frames 1040-1061 were re-rendered
    (270x480_7spp). Everything below about 1011-1039 now describes cl22_anvil's stretch of the take.
    THE DIP: black on 1011 and 1012 (fading out over rd21's 1008-1010), back by 1016 (DIPS); the lead's C.rearm
    pushes the twelve planks out again inside the black (from 1010.5; out from 1013) and lights the dust.
    (With the first voice: 1373-1445, 73 frames, "dark" on 1429 = +56.)

    STORY: About 3.0 s. The low angle of the first wall shot, now at dusk, orange into purple, lanterns glowing along
    the wall: the four climb the stairs in a staggered line, an anvil in every hand. On top the narrator waits by the
    lever, the dust line lit again, the sticky pistons pushed out with their planks and eight anvils already back in
    place. Never show the anvils being picked up off the road.
    Cast: Steve, Kai, Zuri, Ari, Narrator (Efe, slim-arm model). Effects: four anvils as held items, eight anvils as
    blocks on the planks, sticky pistons extended with planks, lit redstone dust line, lanterns as light, dusk sky.

    MUST BE SEEN, ON WHICH WORD
      1016 on         (the picture is back) THE SAME FRAME AS cl11 under the dusk sky, the face lanterns glowing
      "carried" 1017 .. "twelve" 1028   the four climbing with anvils (CHIPPED: the same anvils that fell), as in cl11
      "dark" 1048     the planks out with eight anvils of the DUSK set on them (SHELF "dusk_eight"; chipped as they
                      landed: CHIPPED), the indigo sky
      the road        empty: the day set that fell is NOT shown (the lead's SHELF; never the anvils picked up)
    SHARED: CLIMB_CAM / CLIMB_LENS exactly as cl11, CLIMBERS / CLIMB_PACE / CLIMB_FRAMES / CLIMB_TRIM exactly as cl11
      (the first 49 frames are cl11's, frame for frame; the review found the first stub 0.01 block and a tread pop
      one frame apart, because the walk was planned over the shot's own length: fixed).
    NEIGHBOURS: before, rd21_still (gold, the road after the drop: a dip to black between); after, cl23_legday.
    RISKS (story): "The second They call it leg day must be recognised as the same shot as the first ... Fallback if
      the dusk module is dropped: keep the golden sky" (not needed: the dusk sky is in this film's SKIES).
    MEASURED (the set builder, out/test/legday_set_b22_climb[_zones].png): the dusk sky, face lanterns, climbers;
      palette passes (0.94). THE NARRATOR BY THE LEVER IS NOT VISIBLE from this camera (behind the shelf and the
      edge, the lever at the wall top's north end): the story's "on top the narrator waits by the lever" is carried by
      tp24 (the lever at dusk); the shared camera stays. (He could stand at the wall top's front edge to be seen, but
      that is not "by the lever".)
    NOW (THE FIX PASS; THE FINAL PASS: Kai's glance): _climb exactly as cl11 (CLIMB_CAM, CLIMB_LENS, CLIMBERS,
      LOOK_AHEAD, LOOK_SIDE, CLIMB_TRIM; the first 49 frames are cl11's, the camera, its lens and the climbers' head
      turns included: tools/legday_climb_check) under the dusk lights (1.4):
      the face lanterns over the stair glowing, the indigo sky with stars and pink clouds at the upper right, the
      anvils in hand CHIPPED. Kai lowest, then Steve, Zuri, Ari (as in cl23). 38 mm through "back" (1036, +25 =
      cl11's "anvils"; "carried" 1017 .. "twelve" 1028 the four big with their anvils), the zoom out to 26 mm on
      "dark" (1048, +37 = cl11's "wall"): the shelf with eight chipped dusk anvils at the right against the sky; the
      two frames after cl11's length (1060-1061) continue the crane at the same rate. Hero: the climbers.
      MEASURED (the climb director, Dec 2; stills out/test/legday_climbfx_cl22_dusk_1024 / _1048[_zones].png
      (540x960, 16 samples); tools/legday_climb_palette --sky dusk 1024 / 1048; tools/legday_climb_check --sky dusk;
      the motion out/test/legday_climb_fix_motion.mp4): palette_check 1024 ("all"): stone G/R 0.94, planks s 0.45,
      Steve's shirt hue 179, hero x 15-63 % y 17-39 %; 1048 ("dark"): G/R 0.94, planks s 0.42, plants 1.43, hero
      x 22-49 % y 27-39 %: all pass, 100 % inside. The lantern over the stair lights the four on "all"; on "dark"
      the planks are lit against the indigo sky, the chipped anvils a dark row on them. The lens per word: 38.0 on
      "But" .. "twelve", 37.8 on "back", 34.0 on "up", 30.0 on "before", 26.0 on "dark". Repeat of cl11 over 49
      frames: largest difference 0.00001 (climb_check, lens included) and 0.0000 (legday_state, both skies). The dip
      (1008-1015) is the encoder's: the four climb through it at speed, nothing begins there. On the motion (every
      frame, 1011-1061; the preview has no dip): cl11's move under the dusk sky, recognisably the same shot; the cut
      1061 | 1062 keeps Kai lower left and Steve above right of him.
      MEASURED (THE FINAL PASS, Dec 3; stills out/test/legday_climbfin_cl22_dusk_1017 / _1024 / _1048[_zones].png,
      540x960, 16 samples; previews re-rendered at step 1; the motion out/test/legday_climb_final_motion.mp4): Kai's
      head turned out over the road as in cl11, lit by the lantern on "all", no face on the back of it; repeat of cl11
      over 49 frames 0.00001 with the heads (climb_check), 0.0000 (legday_state, both skies). NOT DONE (the lead's
      decision, THE FINAL PASS 1): the chipped anvils in hand are small dark-grey items, as in cl11.
    """
    _climb(st, s, C, "cl3", "dusk")


def cl23_legday(st, s, C, nar):
    """BEAT 23  "They call it leg day."   frames 1062-1098 (37 f, 1.54 s), sky DUSK.
    Words: They 1064, call 1067, it 1072, leg 1073, day 1078. The pause after it (0.7 s) comes before the last line.
    (With the first voice: 1446-1490, 45 frames.)

    STORY: About 2.0 s. Exactly the set-up of the first They call it leg day, same lens, height and step count, now in
    lantern light: the same legs pump up the same steps past the lens, Steve's first and Kai's right behind, an anvil
    in each hand.
    Cast: Steve, Kai. Effects: two anvils as held items, stone stairs, lantern light.

    MUST BE SEEN, ON WHICH WORD: as cl12, frame for frame (the same 37 frames, the same word frames relative to the
      shot: They +2, call +5, it +10, leg +11, day +16, in both: the lead set b22's pause for it in the re-voice), in
      lantern light, the anvils chipped.
    SHARED: LEGS_CAM exactly as cl12, LEGGERS / CLIMB_PACE / LEGS_FRAMES / LEGS_TRIM exactly as cl12.
    NEIGHBOURS: before, cl22_dusk; after, tp24_reloading (the wall top at last light: the film's last shot).
    MEASURED (the set builder, out/test/legday_set_b23_legs[_zones].png): the same set-up in lantern light; palette
      passes.
    NOW: _legs exactly as cl12 (LEGS_CAM, LEGGERS, LEGS_TRIM; all 37 frames are cl12's, the camera included:
      tools/legday_climb_check) under the dusk lights (1.4), the anvils in hand CHIPPED: on "leg" (1073) Steve 0.89 /
      Kai 0.94 of full swing, on "day" (1078) 0.95 / 0.91. Hero: the legs.
      MEASURED (the climb director, Dec 2; stills out/test/legday_climbrv_cl23_legday_1073[_zones].png (540x960, 16
      samples, two bands joined); tools/legday_climb_palette --sky dusk 1073; the motion
      out/test/legday_climb_revoice_motion.mp4; every frame at step 1 in out/test/legday_climb_fix_motion.mp4):
      palette_check 1073 ("leg"): stone G/R 0.95, Steve's shirt hue 178,
      pants min 33, hero 'legs' x 12-76 %, y 32-56 %, 100 % inside: all pass; lit from above-left by the lantern, the
      stone grey-blue, the anvils chipped. The same poses as cl12 on the same frames
      (tools/legday_climb_check: largest difference 0.00000, camera included). On the motion (every other frame,
      1062-1098): cl12's strides in lantern light.
    """
    _legs(st, s, C, "cl4", "dusk")
