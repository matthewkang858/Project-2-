"""Twenty Minutes, sequence GOLEM: the golem platform beside the pod, the kill slot with its lava, the hopper and the
chest at the foot of the tower, and the last golem. Beats 9, 10, 11, 12 and the end of 24 (shots gm09_golem,
gm10_again, gm11_lava, gm12_iron, gm24_counts), sky "gold". One function per shot; the contract is in
films/twentyminutes_common.py (tags "gm...", C.actor, C.golem, C.item, C.cam, C.lights, st.use / st.hero).

THE PLACE (engine/towers.py LAYOUT): the platform west of the pod, stone floor z 9, x -28..-25, y 17..23, the still
  water sheet on it (z 10, drawn flowing west), glass rims on stone lips along y 16 and y 24; the kill slot x -30..-29
  west of it, 4 deep, the lava blade's surface 1.1 under the rim (full-bright, its light P_.lava: level / flicker, not
  Stage.lights); the collection column under the slot's north-east corner, the chute down to the hopper (-29, 23, 1) on
  the chest (-29, 23, 0), open to the north (the hopper top is seen from the north). Anchors (C.A / C.P):
  golem_spawn (-26.5, 19.5, 10) (a cell centre: the game spawns at one), golem_24 (-25.5, 19.5, 10), slot_target,
  pod_target (the golem's look), hopper_target, poppies (-29.55, 25.4) (the baby), chest_steve (-27.75, 25.35).
THE GOLEM: C.golem() is THE golem, one for every spawn (engine/towers.py keeps the spawn / slide history on the farm);
  only this sequence uses it. Every spawn that opens a shot passes empty_from=s (C.fm.golem_spawn(..., empty_from=s));
  C.fm.golem_step, golem_slide (1.4 blocks/s west, then 4 down; gone from r["gone"]), golem_death(g, r, camera=s,
  until=s.frame_end + 1) (the white puff, glow 0.5, and the lava flicker; they end at the cut). It appears ON its frame
  with no effect (the game spawns it in one tick).
STATUS: SHOT by the golem director (Dec 11) from the lead's stubs (the golem director's first run was stopped before
  it began); FIX PASS after the independent review (score 7, Dec 11): gm11 re-shot from the reverse angle (the major:
  the burning golem fell through the lava in plain view), gm12's chest lid / Steve / poppies and gm24's slide (the
  minors). Every docstring below keeps the story's picture, the words and their frames (the re-voiced film, 1180
  frames), what must be seen on which word, the shared things and the neighbours, and says what the shot NOW does and
  what was MEASURED on the built film (tools/twentyminutes_probe / _geo / _palette, stills at 540x960 16 spp).

THE SEQUENCE NOW
  gm09  CAMS "platform" redefined here (PLATFORM: the set's b09 0.15 higher, panned 6 degrees off the sun's core) with
        a slow linear push along its axis (PUSH, 0.5 block over the shot, at speed on frame 1); THREE trembling, the
        zombie in its cell; the golem pops in ON 417 (the music's turnaround hit, 2 frames before "golem") facing south,
        its face 53 degrees off the lens and lit by the film-local fill "gm_golem" (GOLEM_FILL), and turns its head to
        the pod 427-433 ("comes" .. "save").
  gm10  THE JUMP CUT: the same push carries on through the cut (gm09's last frame and gm10's first are one PUSH step
        apart, 0.008 block; the same handheld seed on the film's clock), the platform EMPTY 450-460 while "It comes"
        is spoken, the new golem in the same pose ON "every" (461), its head to the pod 465-471, its one step east
        toward the pod (the body turns 468-476, arrives 484), still 4 frames before the cut.
  gm11  THE REVERSE ANGLE (GM11, the fix pass): from the pod's side of the platform, low over the water sheet, 18 mm,
        looking west along the current with a linear push; the golem faces the pod (the lens), its face lit by the
        sun behind the lens, and is carried back from frame 1 to the platform's west edge (511); the edge hides the
        slot, the lava and everything below the rim: it drops behind the edge, bursting into the game's lava fire with
        the red hurt tint on the frame its feet go under the lava (517: undead.hurt + chickenfarm.burn), the flames
        sinking behind the edge to 520, gone 521; the white death puff rises from behind the edge to the cut. Fill
        "gm_slide" (GM11_FILL) from above and behind the lens.
  gm12  GM12: a linear crane DOWN from the north at the niche, at speed on frame 1: it opens on the hopper with the
        ingots falling into it (released 540, landed ON "iron" 555, gone 558), Steve at the chest with his ingot at the
        left, the baby watching the hopper; Steve turns and walks out on "and" (561); the baby's head follows him; the
        crane lands at the baby's eye level among the four lying poppies (GM12_POPPIES), its face above the caption
        band on "poppies" (571; the poppy lands in the hopper 569, gone 575). The focus racks from the hopper to the
        baby after "iron". The fix pass: the chest's lid open while he stands at it (open 531-543), dropping shut as he
        turns away (559-571: revealed open as he leaves); Steve 0.6 west of the anchor (his head in the frame); the
        lying poppies each with its own spin phase, broadside around "poppies".
  gm24  PLATFORM again, opening on gm09's own first framing at gm09's push speed, easing out to rest (the fix pass:
        the camera all but still while the water carries the golem): FOUR trembling behind the glass, the platform
        empty 1115-1124, the golem pops in ON 1125 as "counts" ends, turns its head to the pod 1131-1137, steps toward
        it 1135-1151, and the water carries it back from 1154 (x -26.94 on 1174, -27.29 on 1180: the rim's 0.7-over
        point is -28.7, reached on 1205; the last 6 frames are the film's black).
  OWNED AND CHANGED: CAMS "platform" (PLATFORM / PUSH / PLATFORM_SEED, one definition for gm09, gm10, gm24: the
        framing is PLATFORM; each shot's push is the same line, gm09 ending on PLATFORM, gm10 leaving from it, gm24
        opening where gm09 opened); film-local fills "gm_golem" (gm09, gm10, gm24) and "gm_slide" (gm11); the farm's
        chest lid (C.P_.chest.open / close: keyed 531-571 only, no hide_render; nobody else shows the chest).
  Evidence: out/test/twentyminutes_gm_<shot>_<frame>.png (+ _zones.png), 540x960 / 16 spp: gm09 391 417 419 434 449,
        gm10 450 461 466 472 488 (first shoot); the fix pass: gm11 489 499 511 514 518 521 530 542, gm12 543 555 559
        565 571 587, gm24 1125 1137 1152 1162 1174 (gm24 1115 and gm12 547 / 564 and gm24 1150 are of the first
        shoot); palette out/test/twentyminutes_pal_gm09_golem_420 / gm10_again_470 / gm12_iron_571 (first shoot),
        gm11_lava_505 / gm12_iron_559 / gm24_counts_1160 (the fix pass); motion out/test/twentyminutes_golem_motion.mp4
        (every frame 391-587 and 1115-1180, 270x480 / 7 spp through render.py, out/preview/twentyminutes/270x480_7spp;
        gm11, gm12 and gm24 re-rendered in the fix pass, gm09 / gm10 current).
  THE LEAD'S FINAL PASS (Dec 11, after the second review, 8.5: its two minors): the golem WALKS ON THE SPOT while the
        water carries it, in gm11 (489-516) and gm24 (1154-1180) (_carried_gait: the game's walk animation from the
        push, legs, arms and roll; engine/fixtures.py slide() keys none); gm12's two front lying poppies moved out of
        the caption band (GM12_POPPIES [0] and [2]). Stills out/test/twentyminutes_lead_gm11_lava_499 / _507 / _513,
        gm12_iron_543 / _571 / _587, gm24_counts_1165 / _1174 (+ _zones); the 7-spp previews of gm11 (489-520), gm12
        (all) and gm24 (1154-1180) re-rendered; gm09 / gm10 unchanged and current.
  KNOWN: palette_check's "stone not magenta" fails at G/R 0.90-0.91 on the platform shots and in gm11 (warm sunlit
        stone, B under G: in gm11 the slot's far wall in the sun, rgb(221, 202, 173); the set builder's accepted b09
        case, tools/twentyminutes_palette KNOWN); every hero 100 % inside the safe area in all checks.

THE SCOUTING STILLS (the set builder's and the lead's, before this shoot): out/test/twentyminutes_set_b09_golem.png,
  _b10_again_empty.png, _b10_again.png, _b11_slide.png, _b11_slide_strip.png, _b12_iron.png, _b24p_platform.png (+
  _zones.png each); the lead's twentyminutes_scout_*.png. They showed the golem PALE against the low sun (its lit side
  away from every lens of this sequence: the sun is north-north-east): answered by the fills and the 6-degree pan.
THIS SEQUENCE OWNS (the contract, amended): CAMS "platform" (gm09 = gm10 = gm24): redefined ONCE here (PLATFORM), the
  same handheld seed in all three. THREE and FOUR are NOT ours (ce08 and ce23 see the same people from the window).
THE ZOMBIE is in its cell in gm09, gm10 and gm24 (C.zombie(s, "gm")): from the platform its eyes project at about
  x 72 / y 52 %, behind Mom's arms (gm09 / gm10) or the librarian (gm24).
LIGHT: C.lights(s, "tower") + the fills above.
THE PEOPLE BEHIND THE GLASS: gm09 / gm10 THREE (as in ce08: they tremble); gm24 FOUR (as in ce23), trembling, Mom's and
  the narrator's tremble matched (PANIC_SEED). Their heads stay on the zombie (C.pod does it; the probe: within 2.9
  degrees in all three shots).
TAGS TAKEN (twins): cleric_gm, librarian_gm, mom_gm, zombie_gm (gm09, gm10, gm24), narrator_gm (gm24), steve_gm,
  baby_gm (gm12), iron_ingot_gm, poppy_gm, poppy_gml0..3 (gm12). New: gm2, gm3 ...
PREVIEWS through render.py: --samples 7 (PREVIEW_SAMPLES["golem"]).
"""
import math

from engine import towers, undead
from films import twentyminutes_common as TC

# ---- CAMS "platform", this sequence's (the contract: redefined ONCE here, used by gm09, gm10 and gm24 alike)
# The set's b09 lens 0.15 higher and aimed 6 degrees further right (heading 27 degrees north of east, was 33): the
# sun's core sits on the left edge (its gold halo stays behind the golem: "huge against the gold sky"), the three /
# four behind the west glass come in from the icon column (Mom's head x 80-93 % -> 70-83 %), and the water sheet shows
# as a band at the golem's feet (scouted against b09 and two other pans: 270x480 stills, then 540x960). PLATFORM is
# the framing of the JUMP CUT (gm09's last frame = gm10's first); the camera is never dead still: it drifts in along
# its own axis at PUSH blocks a frame (linear), arriving on PLATFORM exactly on gm10's first frame (gm09 ends on it,
# gm10 leaves from it: one continuous push through the cut, so the cut changes nothing but the golem), and gm24 opens
# on gm09's own first framing ("the low-angle platform framing of line 9", the story's fallback) at the same push
# speed, easing out to rest (_platform_cam(settle=True): the water, not the camera, moves the golem at the end).
PLATFORM_HEADING = math.radians(27.0)          # the aim's heading, counter-clockwise from east
PLATFORM_POS = (-29.3, 17.3, 10.5)             # over the kill slot, 0.5 above the rim, 1.3 west of the platform
PLATFORM_AIM = 5.96                            # blocks to the aim point (b09's)
PLATFORM_AIM_Z = 11.4
PLATFORM = dict(pos=PLATFORM_POS,
                target=(PLATFORM_POS[0] + PLATFORM_AIM * math.cos(PLATFORM_HEADING),
                        PLATFORM_POS[1] + PLATFORM_AIM * math.sin(PLATFORM_HEADING), PLATFORM_AIM_Z),
                lens=16.0, fstop=4.0)
PUSH = 0.5 / 59.0                              # blocks a frame along the heading (0.5 over gm09's 59 frames)
PLATFORM_SEED = sum(ord(ch) for ch in "gm09_golem") % 89      # ONE handheld seed for the three (the jump cut)
PLATFORM_HANDHELD = 0.006
GOLEM_YAW = 0.0              # the spawn's facing (the game gives a random one): south, its face 52 degrees off the
#                              lens; the head turns 75 degrees (the mob limit) toward the pod
# the golem's face side is in shadow (the sun is north-north-east, behind it from every lens of this sequence): a
# film-local shadowless fill on the lens side (C.fill, this sequence's name), off camera
GOLEM_FILL = dict(pos=(-27.7, 18.5, 12.7), watts=450.0, color=(1.0, 0.97, 0.92))


def _platform_cam(C, s, frames_before, focus, settle=False):
    """CAMS "platform" (PLATFORM) on shot s, pushed in along its heading at PUSH blocks a frame (linear: at speed on
    frame 1): the camera stands on PLATFORM `frames_before` frames after the shot's first frame (negative: before it;
    gm10: 0, its first frame; gm09: its own length, i.e. gm10's first frame). settle=True (gm24): the same push at
    the same speed on frame 1, easing out to rest on the shot's last frame (ease_out over half the distance: its
    speed on frame 1 is PUSH), so the camera is all but still while the water carries the golem back."""
    d = (math.cos(PLATFORM_HEADING) * PUSH, math.sin(PLATFORM_HEADING) * PUSH, 0.0)

    def at(n):                                   # the camera's position / aim n frames after the shot's first frame
        k = n - frames_before
        return (tuple(p + k * v for p, v in zip(PLATFORM["pos"], d)),
                tuple(p + k * v for p, v in zip(PLATFORM["target"], d)))

    n = s.frame_end + 1 - s.frame_start
    (p0, t0), (p1, t1) = at(0), at(n / 2.0 if settle else n)     # the move's end is keyed one frame past the last
    return C.cam(s, None, pos=p0, target=t0, pos1=p1, target1=t1, lens=PLATFORM["lens"], fstop=PLATFORM["fstop"],
                 focus=focus, ease="ease_out" if settle else "linear", seed=PLATFORM_SEED,
                 handheld=PLATFORM_HANDHELD)


def gm09_golem(st, s, C, nar):
    """BEAT 9  "When we get scared, an iron golem comes to save us."   frames 391-449 (59 f, 2.46 s), sky gold.
    Words: When 393, we 395, get 396, scared 399, an 410, iron 412, golem 419, comes 427, to 432, save 434, us 440.
    The voice ends on 444 (the pause after the line is 0.35 s).
    (RE-VOICED Dec 2, the client's narrator: was 504-591, 88 f. Every frame below is the new film's.)
    Before: ce08_scared; after: gm10_again.

    STORY: Low angle on the stone platform beside the pod, still shallow water at foot level. An iron golem appears out
    of nothing in one frame, huge against the gold sky. It turns its head toward the pod, where the three villagers are
    small shapes behind the glass.
    Cast: iron golem, Mom, cleric and librarian as background shapes. Effects: golem pop-in (appears in a single frame),
    still water sheet on the platform.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the empty platform, the water sheet, the three trembling behind the glass (something moving)
      "golem"           it APPEARS in one frame (on the word or just before it), huge against the gold sky: the spawn
                        on 417 is ON the music's turnaround hit (films/twentyminutes.py MUSIC: 17.31 s = frame
                        416.4, the loop's loudest sub hit, ducked under the voice): keep the pop-in on 417
      "save"            its head turned to the pod, the three small behind the glass
    OWNED: CAMS "platform" (= gm10's and gm24's, exactly). SHARED ACROSS SEQUENCES (frozen): THREE (as ce08).
    NEIGHBOURS: before, ce08_scared (the fear, from the window); after, gm10_again (THE JUMP CUT: the same framing).
    BEFORE (the set builder's still _golem, the lead's probe of the stub): the golem big at x 43 / y 35 % against the
      sun's halo, PALE (its lit side away from the lens), the three behind the west glass at x 61-86 % (Mom in the
      icon column), a static CAMS "platform" with a handheld only.
    NOW (the golem director): PLATFORM (this file's CAMS "platform": b09 0.15 higher, panned 6 degrees right) on a
      linear push along its axis, 0.5 block over the shot, arriving on PLATFORM exactly on gm10's first frame (the
      jump cut); focus on the golem's head on golem_spawn; THREE trembling, the zombie in its cell.
      391  frame 1: the empty platform and the water sheet, the pod with the three trembling small behind the glass,
           the push under way, the sun's core on the left edge.
      417  the golem APPEARS in one frame ON the music's hit (2 frames before "golem" 419), facing south (GOLEM_YAW):
           its face 53 degrees off the lens, lit by the fill "gm_golem" (GOLEM_FILL, 450 W, off camera on its lens
           side: without it its face side was in the sun's shadow).
      427  ("comes") its head turns to the pod over 6 frames: on "save" (434) its face is to the pod (127 degrees off
           the lens: we see it look at them), to the cut.
    MEASURED (tools/twentyminutes_probe and _geo on the built film): the golem hidden 391-416, visible from 417 at
      golem_spawn; head box x 32-49 / y 29-41 % on 419 ("golem"), 32-50 / 30-42 on 434, 32-50 / 29-41 on 449; the three
      behind the glass at y 47-52 %: the librarian x 49-58, the cleric 59-67, Mom 70-83 (172 degrees off the lens:
      shapes); the zombie's eyes x 72 / y 52 behind Mom's arms; THREE's heads on the zombie within 2.8 degrees.
      palette_check 420: hero golem x 33-47 / y 30-39 %, 100 % inside; "stone not magenta" FAILS at G/R 0.91 (the
      platform's warm sunlit lip, the known b09 case). Stills out/test/twentyminutes_gm_gm09_golem_391 / _417 / _419 /
      _434 / _449 (+ _zones); motion 391-449 in out/test/twentyminutes_golem_motion.mp4.
    THE LAST PASS (Dec 12; the truth review's minor): the green band of grass between the lava and the platform's
      stone in the lower-left corner (x 0-20 / y 85-95 %, 391-449: through the 0.11-block slit between the lava
      blade's surface and the platform, the slot open to the ground under the platform's west edge) is gone: the set's
      SLOT_WALL closes the slot's inner side, the lava meets the platform's stone face (ray probe: stone at every pixel
      that hit grass on 400; still out/test/twentyminutes_review_fix_gm09_golem_400 (+ _zones); the preview re-rendered,
      the rest of the frame unchanged).
    """
    g = C.golem()
    C.pod(s, "gm", TC.THREE, panic=True)
    C.zombie(s, "gm", look=None)
    # ON the music's turnaround hit (416.4): 2 frames before "golem"
    C.fm.golem_spawn(g, C.at(s, "golem") - 2, yaw=GOLEM_YAW, look=C.A["pod_target"], look_after=10, empty_from=s)
    st.use(s, g)
    _platform_cam(C, s, s.frame_end + 1 - s.frame_start, focus=_golem_head(C))
    C.fill("gm_golem", GOLEM_FILL["pos"], GOLEM_FILL["watts"], [s], color=GOLEM_FILL["color"])
    st.hero(s, "golem", g)
    C.lights(s, "tower")


def _golem_head(C, spawn="golem_spawn"):
    """The golem's head on its spawn cell (towers.HEAD: 2.38 over its feet): the platform shots' focus."""
    p = C.A[spawn]
    return (p[0], p[1], p[2] + towers.HEAD["golem"])


def gm10_again(st, s, C, nar):
    """BEAT 10  "It comes every time."   frames 450-488 (39 f, 1.62 s), sky gold.
    Words: It 452, comes 454, every 461, time 466. The voice ends on 475 (the pause after the line is 0.65 s).
    (RE-VOICED Dec 2: was 592-639, 48 f. Every frame below is the new film's.)
    Before: gm09_golem; after: gm11_lava.

    STORY: Same framing, jump cut. The platform is empty. A new golem appears on the same block in the same pose and
    takes one step toward the pod.
    Cast: iron golem. Effects: golem pop-in, repeated; jump cut on an identical framing.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "comes"   THE SAME FRAMING, the platform EMPTY (golem_spawn(..., empty_from=s)) for 11 frames
                        (450-460) while "It comes" is spoken: the empty platform must REGISTER (both reviews: spawned
                        on "comes" - 2 it was empty 3 frames, 125 ms on an identical framing: the same golem blinking;
                        with the faster voice 11 frames, 0.46 s, are what the words give: do not spawn earlier)
      "every"           the new golem appears on the same block, in the same pose (461)
      "time"            its one heavy step toward the pod (C.fm.golem_step from "time" + 2 = 468: the body turns east
                        468-476, the step arrives 484, 4 frames of stillness before the cut)
    OWNED: CAMS "platform" (= gm09's: the jump cut needs the identical framing; keep the same handheld seed too).
      SHARED ACROSS SEQUENCES (frozen): THREE behind the glass.
    NEIGHBOURS: before, gm09_golem; after, gm11_lava (the slide, from the slot's end).
    BEFORE (the set builder's stills _again_empty / _again, the lead's probe of the stub): the same static framing as
      gm09 (it moved 0.0008 block across the cut), the new golem stepping east with its back to the lens.
    NOW (the golem director): PLATFORM's push carries on through the cut: gm10's camera leaves PLATFORM on its first
      frame at the same speed (gm09's last frame and gm10's first are one PUSH step apart, 0.008 block; the handheld
      is PLATFORM_SEED on the film's clock in both), so the cut changes nothing but the golem; THREE trembling, the
      zombie in its cell.
      450  frame 1: the platform EMPTY (golem_spawn(..., empty_from=s)), the camera moving, the three trembling, while
           "It comes" is spoken (11 frames).
      461  ("every") the new golem in the same place and pose (GOLEM_YAW, the fill on its face); its head to the pod
           465-471.
      468  ("time" + 2) its one heavy step toward the pod (towers golem_step, 0.45 east): the body turns east 468-476
           (motion-blurred on 472, the turn of a walk), arrives 484 at x -26.05, its back to the lens; still to the
           cut (488).
    MEASURED (probe, geo): hidden 450-460, visible from 461 at (-26.50, 19.50); head box x 31-49 / y 26-39 % on 461
      (52 degrees off the lens), 32-51 / 27-40 on 469, 30-47 / 31-42 on 488; Mom's head x 71-84 / y 47-52 (a shape at
      the safe area's edge); THREE within 2.6 degrees of the zombie. Camera 449 (-29.3035, 17.2932, 10.5019) -> 450
      (-29.2964, 17.2977, 10.5017). palette_check 470: hero x 34-48 / y 29-38 %, 100 % inside; stone G/R 0.91 (known).
      Stills out/test/twentyminutes_gm_gm10_again_450 / _461 / _466 / _472 / _488 (+ _zones).
    THE LAST PASS (Dec 12): the same grass slit as gm09's in the lower-left corner (450-465, before the handheld
      takes the corner out) is closed by the set's SLOT_WALL (the preview re-rendered and compared with the Dec 11
      mp4: only that corner changed).
    """
    g = C.golem()
    C.pod(s, "gm", TC.THREE, panic=True)
    C.zombie(s, "gm", look=None)
    C.fm.golem_spawn(g, C.at(s, "every"), yaw=GOLEM_YAW, look=C.A["pod_target"], look_after=4, empty_from=s)
    e = C.fm.golem_step(g, C.at(s, "time") + 2)
    C.memo["gm_golem_at"] = tuple(g.pos_at(min(e, s.frame_end)))
    st.use(s, g)
    _platform_cam(C, s, 0, focus=_golem_head(C))
    C.fill("gm_golem", GOLEM_FILL["pos"], GOLEM_FILL["watts"], [s], color=GOLEM_FILL["color"])
    st.hero(s, "golem", g)
    C.lights(s, "tower")


def gm11_lava(st, s, C, nar):
    """BEAT 11  "The water pushes it into the lava."   frames 489-542 (54 f, 2.25 s), sky gold.
    Words: The 491, water 492, pushes 499, it 507, into 509, the 512, lava 514. The voice ends on 522 (the pause
    after the line is 0.95 s).
    (RE-VOICED Dec 2: was 640-707, 68 f. Frames in MEASURED and NOW are the new film's unless marked "before".)
    Before: gm10_again; after: gm12_iron.

    STORY: From the side and a little below, so the water is a still blue sheet and the lava only an orange glow in a
    slot at the platform's edge. The golem, still facing the pod, slides sideways and drops out of sight into the slot.
    A white puff rises and the glow flickers.
    Cast: iron golem. Effects: golem sideways slide and drop, white death puff, lava glow flicker (light only, no
    visible flowing lava), still water sheet.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the golem already sliding (the slide starts ON f0), facing the pod (yaw +90 degrees: facing
                        the slot it reads as walking in)
      "pushes"          the sideways slide
      "lava"            over the rim and down out of sight (gone about 9 frames after the rim), the white puff rising,
                        the glow's flicker; the puff and the flicker end at the cut (until=)
      "lava"            (the game) its first tick in the lava: on fire and hurt (the red tint), no knock-back
    SHARED: none (the set's camera b11 = towers' slide, from the slot's open south end at the platform's level: no
      longer used).
    NEIGHBOURS: before, gm10_again (the golem stepped toward the pod, its back to that lens: this is its reverse);
      after, gm12_iron (its iron in the hopper).
    FALLBACK APPLIED (story risk "WATER AND LAVA"): no visible flow, the still sheet, the slide, the puff after it
      drops; the lava itself is NOT seen (the edge hides the slot), as the story's picture asks.
    BEFORE THE FIX PASS (the first shoot: b11 moved 0.9 nearer at 23 mm, from the slot's south end looking north INTO
      the slot): the sun's core over the golem's head 489-510 (backlit, pink-washed, in profile); from 517 the burning
      golem fell through the lava at free-fall speed (z 8.68 on 517 -> 6.81 on 521: the engine hides it when its head
      passes the RIM, 1.1 above the lava) in plain view, a motion-smeared fire column around a flat salmon slab (the
      red twin), then gone with its head a block over the lava (the review's major; the still
      out/test/twentyminutes_gm_gm11_lava_518.png of that shoot was overwritten by this pass's).
    NOW (the fix pass): GM11, the review's reverse angle, re-placed with tools/twentyminutes_geo and 270x480 scouts
      (out/test/gmfix_s2_* .. gmfix_s5_*): the lens on the platform 0.15 west of the pod's west glass, 0.8 over the
      platform (0.6 over the water), level, 18 mm f/4, looking west along the current, pushing 0.5 west with the
      current (linear, at speed on frame 1); focus on the platform's west edge (GM11_FOCUS). The golem faces the pod,
      so the lens: its face (red eyes, vines) lit by the sun (az 62, behind the lens's right shoulder; no sun in the
      frame). The platform's west edge (the water's edge, y 58-59 % of the frame) hides the slot, the lava and
      everything of the golem under the rim. The fill "gm_slide" (GM11_FILL, 250 W) from above and just behind the
      lens (the first shoot's fill south of the slot showed as a large white disc mirrored in the water sheet in the
      lower left). The golem as the lead staged it: placed ON f0 (golem_spawn with empty_from: the same golem, carried
      on by the current between the shots) at the x on golem_spawn's line (_slide_start) that puts its head under the
      rim 6-7 frames after "lava", facing the pod, carried from rest on f0.
      489  frame 1: the golem big in the middle of the frame facing us, its face lit; the water sheet below, the slot's
           glass rim and the sky behind; the camera pushing, the golem starting to slide back.
      499  ("pushes") carried back toward the edge, accelerating (1.4 blocks a second at full speed): its legs do not
           walk; the water sheet flows under it.
      511  at the edge (its middle 0.7 over the rim: it tips in); 514 ("lava") dropping behind the edge, its head still
           above it.
      517  its feet under the lava's surface (_in_lava: lava_z 8.89, hidden behind the edge): the game's lava hurt, the
           red tint for 12 frames (undead.hurt, no attacker: no knock-back) and the fire on its 1.4 x 2.7 box
           (chickenfarm.burn: fire_0 / fire_1); what shows is its head and shoulders bursting into flame above the
           edge, the flames sinking behind it 517-520 (and mirrored in the water sheet).
      521  its head under the rim: gone with its flames; the white death puff (golem_death, glow 0.5) rises from behind
           the edge and the lava light flickers, both ended at the cut (until=543); 532-542 the empty edge, the
           water flowing, the push going on.
    MEASURED (probe, geo, tools/twentyminutes_shots stills): slide from 489 at x -27.75, edge 511, in the lava 517,
      gone 521 (C.memo["gm_slide"]); the probe's heroes: head box x 41-55 / y 19-34 % on 489, 40-53 / 36-45 on 515
      (no OUT); geo: the face 2-10 degrees off the lens 489-519, the platform's edge at y 58-59 %, the eyes above it
      until 519 (y 57.8). THE PROBE'S EVENTS SAID "h" FOR 517-520 (it read the golem's own meshes, which undead.hurt
      hides while their red twins show; since the lead's final pass it counts the twins: V) (the still 518: the red-tinted head in its flames, x 28-60 / y 31-60 %, above
      the caption band). The puff x 25-65 %, just above the edge (y 50-58 %) on 521-530, out of the caption band.
      palette_check 505: hero golem x 41-53 / y 25-35 %, 100 % inside; "stone not magenta" FAILS at G/R 0.91 (the
      slot's far wall in the sun, rgb(221, 202, 173), warm, B under G: the known case). Stills (540x960 / 16 spp, +
      _zones) out/test/twentyminutes_gm_gm11_lava_489 / _499 / _511 / _514 / _518 / _521 / _530 / _542; palette
      out/test/twentyminutes_pal_gm11_lava_505.png.
    THE LEAD'S FINAL PASS (Dec 11; the last review's minor "the golem's legs stay dead still while the water carries
      it"): _carried_gait keys the game's walk animation from the slide's own track (LivingEntity.calculateEntity-
      Animation counts the water's push: speed eased toward min(4 x blocks a tick, 1) by 0.4 a tick; legs -/+ 1.5 x
      triangleWave(pos, 13) x speed, arms (-0.2 +/- 1.5 x wave) x speed, the body roll 6.5 degrees x wave(pos + 6)
      scaled by speed / its slide maximum), from 489 until its feet go under the lava (517), where undead.hurt's
      flailing legs take over. MEASURED (C.memo["gm_carried"]): speed 0.02 on 490, 0.27 at the slide's full speed
      (legs +/- 23 degrees), 0.17 on 517 (falling, the air drag). Stills out/test/twentyminutes_lead_gm11_lava_499 /
      _507 / _513 (+ _zones; 540x960 / 16 spp): one arm forward, the legs apart, the body rocking as it is carried; the
      7-spp previews re-rendered (489-520). The probe's events now count the red hurt twins (V on 517-520).
    """
    f0 = s.frame_start
    g = C.golem()
    at = _slide_start(C, C.at(s, "lava") + 6 - f0)
    C.fm.golem_spawn(g, f0, pos=at, yaw=math.radians(90.0), look=C.A["pod_target"], look_after=0, empty_from=s)
    r = C.fm.golem_slide(g, f0)
    burn = _in_lava(C, r)
    # carried, it walks on the spot (the game's walk animation from the water's push): until its feet go under the
    # lava, where undead.hurt's flailing legs take over
    C.memo["gm_carried"] = _carried_gait(g, r, burn if burn is not None else r["gone"])
    if burn is not None and burn < r["gone"]:
        # the game: the first tick in lava sets it on fire and hurts it (Entity.lavaHurt, 4.0, no knock-back): the
        # red tint (undead.hurt: 12 frames, the legs kick) and the flames over its box (chickenfarm.burn, the
        # game's fire_0 / fire_1 sprites) while it sinks, until its head is under the rim
        from engine import chickenfarm
        undead.hurt(g, burn)
        chickenfarm.burn(g, burn, r["gone"], camera=s, size=towers.GOLEM_SIZE)
    C.fm.golem_death(g, r, camera=s, until=s.frame_end + 1)
    C.memo["gm_slide"] = dict(r, burn=burn)
    st.use(s, g)
    C.cam(s, None, focus=GM11_FOCUS, ease="linear", **GM11)
    C.fill("gm_slide", GM11_FILL["pos"], GM11_FILL["watts"], [s], color=GM11_FILL["color"])
    st.hero(s, "golem", g)
    C.lights(s, "tower")


# gm11 (the fix pass: the review's reverse angle): from the pod's side of the platform, low over the water sheet,
# looking west along the current at the golem's face (it faces the pod: the lens), the slot behind the platform's
# west edge. The edge hides the slot and the lava (only the far wall's strip under the outer glass rim, lit by the
# lava) and everything of the golem below the rim: it goes down behind the edge, its flames rising over it on
# "lava", the puff rising from behind it. The sun (az 62, NNE) is behind the lens's right shoulder: the golem's face
# and north side lit, no sun in the frame. A linear push west along the current (0.5 over the shot, at speed on
# frame 1). (Was the set's b11 moved nearer, from the slot's south end looking north into the slot: the sun over the
# golem's head, and the burning golem falling through the lava in plain view: the review's major.)
GM11 = dict(pos=(-24.15, 19.25, 10.8), target=(-28.9, 19.75, 10.85), pos1=(-24.65, 19.3, 10.8),
            target1=(-29.4, 19.8, 10.85), lens=18.0, fstop=4.0)
GM11_FOCUS = (-28.3, 19.5, 11.0)          # the platform's west edge, where it goes down (the golem from x -27.75)
# a soft front fill on its face from above and just behind the lens (the earlier fill, south of the slot, showed as
# a large out-of-focus disc mirrored in the water sheet in the frame's lower left: this one's mirror image is behind
# the lens)
GM11_FILL = dict(pos=(-24.45, 19.35, 12.45), watts=250.0, color=(1.0, 0.97, 0.92))


def _carried_gait(g, r, until):
    """The golem carried by the water walks on the spot, as in the game (the lead's final pass, the golem review's
    minor): LivingEntity.calculateEntityAnimation runs on every tick with the distance moved since the tick began,
    the water's push included, and updateWalkAnimation eases walkAnimation.speed toward min(4 x distance, 1) by 0.4 a
    tick while its position advances by the speed. IronGolemModel.setupAnim then swings the legs (-/+ 1.5 x
    triangleWave(position, 13) x speed) and the arms ((-0.2 +/- 1.5 x wave) x speed), and IronGolemRenderer rolls the
    body 6.5 degrees x triangleWave(position + 6, 13) (scaled here by speed / the slide's full speed, as engine.mobs'
    own walk scales it by its ramp: no snap on the first tick). At the slide's full 0.07 block a tick: speed 0.28,
    legs +/- 24 degrees on a 2.3 s cycle, a slow moonwalk instead of a statue on ice. Keyed per game tick from the
    slide's own track (r["track"], fixtures.slide) up to frame `until` (exclusive; undead.hurt's flailing legs take
    over from there in gm11), with engine.mobs' sampler and constants; the channels ease back to rest after it.
    engine/fixtures.py slide() keys no leg motion (frozen engine: done here, for this film's golem). Returns
    [(frame, speed)] of the keys."""
    from engine import mobs
    track = [(t, p) for t, p in r["track"] if t < until]
    if len(track) < 2:
        return []
    f0 = track[0][0]
    speed, pos, out = 0.0, 0.0, [(0.0, 0.0, 0.0)]
    for (_t0, p0), (t1, p1) in zip(track, track[1:]):
        d = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        speed += (min(mobs.ANIM_PER_BLOCK * d, 1.0) - speed) * 0.4
        pos += speed
        out.append((t1 - f0, speed, pos))
    full = max(o[1] for o in out) or 1.0
    at = {round(t, 4): (sp, ps) for t, sp, ps in out}
    times = [o[0] for o in out]

    def val(fn):
        return lambda t: fn(*at[round(t, 4)])

    roll = math.radians(mobs.ROLL_DEGREES)
    mobs._sample(g.leg_r, mobs._ROT, 0, f0, times, val(lambda sp, ps: -mobs.LIMB_SWING * sp * mobs._wave(ps)))
    mobs._sample(g.leg_l, mobs._ROT, 0, f0, times, val(lambda sp, ps: mobs.LIMB_SWING * sp * mobs._wave(ps)))
    mobs._sample(g.arm_r, mobs._ROT, 0, f0, times,
                 val(lambda sp, ps: (mobs.ARM_OFFSET + mobs.LIMB_SWING * mobs._wave(ps)) * sp))
    mobs._sample(g.arm_l, mobs._ROT, 0, f0, times,
                 val(lambda sp, ps: (mobs.ARM_OFFSET - mobs.LIMB_SWING * mobs._wave(ps)) * sp))
    mobs._sample(g.root, mobs._ROT, 1, f0, times,
                 val(lambda sp, ps: roll * (sp / full) * mobs._wave(ps + mobs.ROLL_SHIFT)))
    return [(f0 + t, round(sp, 3)) for t, sp, _ps in out]


def _in_lava(C, r):
    """The first frame the sliding golem's feet are under the lava's surface in the slot (None: never)."""
    lava = float(C.fm.L["lava_z"])
    for t, p in r["track"]:
        if p[2] < lava:
            return int(math.ceil(t - 1e-6))
    return None


def _slide_start(C, frames):
    """Where the golem must stand (on golem_spawn's line, x between it and the rim) for its head to be gone under the
    rim `frames` frames after the slide starts (fixtures.slide_track: from rest, 1.4 blocks/s at full speed, 0.7
    past the rim it falls; gone when its head is below the rim). From golem_spawn itself the drop came 56 frames
    after the start, 11 frames before the cut: no time for the puff (the lead's geo probe, gm11_lava:690)."""
    from engine import fixtures
    sp = C.A["golem_spawn"]
    rim = float(C.fm.L["platform"][0])
    drop = float(C.fm.L["rim"] - C.fm.L["slot_floor"])
    best = None
    for k in range(0, 31):
        x = sp[0] - 0.05 * k
        track = fixtures.slide_track(x - rim + towers.GOLEM_SIZE[0] / 2.0, drop=drop)
        gone = next((t for t, _a, d in track if d >= towers.GOLEM_SIZE[1]), track[-1][0]) * towers.TICK
        if best is None or abs(gone - frames) < best[0]:
            best = (abs(gone - frames), x)
    return (best[1], sp[1], sp[2])


def gm12_iron(st, s, C, nar):
    """BEAT 12  "He takes the iron and leaves the poppies."   frames 543-587 (45 f, 1.88 s), sky gold.
    Words: He 545, takes 547, the 552, iron 555, and 561, leaves 564, the 569, poppies 571. The voice ends on 581
    (the pause after the line is 0.40 s).
    (RE-VOICED Dec 2: was 708-771, 64 f. "iron" to "poppies" is now 16 frames (was 25): the ingots and the poppy are
    two deliveries 14 frames apart; frames in MEASURED and NOW are the new film's unless marked "before".)
    Before: gm11_lava; after: gp13_stairs.

    STORY: Close and shallow at the foot of the tower, the hopper in the middle of the frame. Three iron ingots and a
    poppy land on the hopper and vanish into it. Steve turns from the chest with an iron ingot in his hand and walks
    out of frame. Poppies lie spinning on the grass all around the chest. The baby stands among them, its face above
    the caption band.
    Cast: Steve (the player), baby villager (narrator). Effects: hopper and chest, iron ingots as dropped items, iron
    ingot held in Steve's hand, poppies as spinning dropped items, items vanishing into the hopper.

    MUST BE SEEN, ON WHICH WORD
      frame 1           the hopper mid-frame, the poppies spinning on the grass (already moving), Steve at the chest
      "iron"            the ingots (a stack of three, drawn as two copies as the game draws it) land on the hopper and
                        vanish into it (C.fm.deliver: one item entity per 8 ticks)
      "poppies"         a poppy lands and vanishes too; Steve with his ingot turns and walks out; the baby among the
                        lying poppies, its face above the caption band
    SHARED: none (the set's camera b12 = towers' hopper_wide re-aimed lower).
    NEIGHBOURS: before, gm11_lava (the puff out of the slot); after, gp13_stairs (the back of the tower).
    RISKS (story "IRON AND POPPIES"): ingots and a poppy are tiny in a medium shot. Fallback: a macro on the hopper with
      Steve only as a hand and boots, three poppies large on the grass in the foreground (towers' 'hopper' camera,
      30 mm f/2.8 from (-28.75, 26.0, 3.1): "set:" has no such key, its values are in engine/towers.py cameras()).
    BEFORE (the set builder's still _iron, the lead's stub on "set:b12"): a static medium from the north-west, the
      ingots small on the hopper, the baby's head box x 57-80 / y 48-61 % (its chin on the caption band), Steve at
      x 18 %.
    BEFORE THE FIX PASS (the first shoot, the review's minors): Steve took the iron from a SHUT chest (the lid never
      moved), his head x -3..23 % (cut by the frame's left edge, cropped further by the pan); the four lying poppies
      faced the lens on f0 and spun in step (1 radian a second), so they were 39 % wide on "poppies" and thin red
      slivers 575-587.
    NOW (the golem director; the fix pass marked): neither the static medium nor the bare macro: GM12, a linear crane
      DOWN from the north at the niche (28 mm f/2.8, from 2.6 up aimed into the niche to 1.35 up at the baby's eye
      level, panning 6 degrees west (was 7: Steve's head stays in the frame), pitch -24 -> -13), at speed on frame
      1; the focus on the hopper's bowl, racked to the baby from "iron" + 4 over 12 frames.
      The deliveries as the lead staged them: three ingots (one entity) released 15 frames before "iron" (540: in the
      air on f0), the hopper held busy to "poppies" + 3, one poppy released 17 frames before "poppies" (two item
      entities, as the game's loot: golem_loot gives 3-5 ingots and 0-2 poppies). Four poppies lie spinning on the
      grass at GM12_POPPIES (around the baby; the fourth in the niche in front of the chest); the fix pass: each faces
      the crane's end 6 frames before "poppies" (GM12_POPPY_BROAD) and is then turned its own offset
      (GM12_POPPY_PHASE: the game gives every item entity its own random phase), so they turn out of step and are
      broadside around the word. Steve 0.6 west of chest_steve (GM12_STEVE, the fix pass: his whole head in the frame;
      he now stands in front of the niche, the chest behind him) holding an ingot, walking out 3 east / 2 north from
      "and" (561). THE CHEST (the fix pass): the game opens a chest's lid while a player has it open
      (ChestLidController, 10 ticks) and drops it when he closes it: C.P_.chest.open(f0 - 12) (fully open on f0, its
      keys from 531 fall in gm11, which never sees the foot of the tower) and close("and" - 2 = 559: shut on 571).
      The baby on 'poppies' moved 0.2 east (GM12_BABY: at the anchor its head reached x 86 %, the icon column),
      watching the hopper, its head following Steve from "and" (Character.track).
      543  frame 1: the hopper in the niche, the ingots falling out of the dark chute, Steve at the open chest with his
           ingot (from behind, at the left), the baby at the right watching the hopper, poppies spinning on the grass
           below; the crane moving.
      555  ("iron") the stack lands in the bowl (x 27-40 / y 21-24 % on the 540 still), gone into the hopper on 558.
      561  ("and") Steve turns and walks out at the left (out of frame by 567); the chest he leaves shows its lid up and
           dropping shut (565: half open; 571: shut); the baby's head follows him round.
      571  ("poppies") the crane low among the poppies: the baby's face (three-quarter, eyes and nose) above the
           caption band, the poppies lying around it broadside; the poppy lands in the bowl on 569, gone 575 (small at
           the top left now).
    MEASURED (probe, geo, stills, the fix pass): the ingots visible 543-557, landed 555, gone 558; the poppy visible
      554-574, landed 569, gone 575 (C.memo["gm_deliver"]); the four lying poppies the whole shot, on 587 at four
      different turns (one edge-on, three 50-100 % wide). The lid's openness (Chest.openness_at): 0 on 531, 1 on
      543-559, 0.83 on 561, 0.5 on 565, 0 on 571. The baby's head box x 49-77 / y 46-60 % on 543, 46-76 / 42-57 on
      565, 42-71 / 39-53 on 587 (the probe: no OUT); Steve's head (geo) x 12-37 / y 31-43 on 543, 8-34 / 27-40 on
      559 (147 degrees off the lens: his back; was x -3..23), gone from the frame by 567. The probe's "looks" section
      lists baby_gm 54 degrees off the zombie on 587: it lists every villager of every shot from sq04_hat on; at the
      foot of the tower the baby has nothing to do with the zombie (flagged only for Mom). Two of the lying poppies
      lay in the caption band on 571 (x 28 and 78 %), either side of the caption (the last review's minor: they
      cluttered the caption's first and last letters); the niche's and the right-hand one were above it.
    THE LEAD'S FINAL PASS (Dec 11): GM12_POPPIES[0] (-28.6, 25.95) -> (-28.9, 25.55) (left of the baby, in front of
      it, 0.55 west of Steve's centre: the reviewer's (-28.6, 25.45) stood inside his feet on 543-561) and [2]
      (-29.7, 26.55) -> (-29.85, 25.1) (behind the baby's right shoulder). MEASURED (geo, the item's foot z 0.15 to its
      flower z 0.6): [0] x 42 / y 53-61 % on 571, x 39 / y 50-59 on 587 (x 46 / y 56-64 on 543, beside Steve's legs,
      not touching them); [2] x 72-73 / y 50-57 on 571, 48-56 on 587; the band (y 62-72) is clear of poppies on "poppies"
      (571) and after it (the stems' feet reach y 62-65 on the crane's higher first frames: [0] 64 and [1] 65 on 543,
      [0] 62.4 on 559). Stills
      out/test/twentyminutes_lead_gm12_iron_543 / _571 / _587 (+ _zones) looked at: the band empty under "poppies",
      four poppies round the baby; the 7-spp previews of gm12 re-rendered (all 45 frames). palette_check 559: every rule passes (stone G/R 0.94, planks s 0.48, robe hue 15, skin s 0.46,
      Steve's shirt hue 176, plants 1.11), hero baby x 49-76 / y 44-57 %, 100 % inside. Stills (540x960 / 16 spp, +
      _zones) out/test/twentyminutes_gm_gm12_iron_543 / _555 / _559 / _565 / _571 / _587; palette
      out/test/twentyminutes_pal_gm12_iron_559.png.
    FINAL QC (Dec 12, the final render's QC, finding 1, major): in the delivered final frames the chest came out BLACK
      while its lid stood open and dropped (543-569: a black niche beside Steve's ingot, then on "leaves" / "the" an
      empty black hole where the chest stands, luma 3-4 with 91-93 % of it under 15 on 565-569, and the chest popping
      in half shut on 570). The scene was right (the skeptic's build: the base and the lid never hidden, rays from the
      lens hit both, the lid keyed as above, every fingerprint equal to its stamp; the 8-spp preview and the Dec 11
      still show the open chest): a fault of that one render process (495-569, begun with the lid shut; 570 was the
      first frame of the next one). NO CODE CHANGE: the 27 frames were rendered again at final quality in fresh
      processes, 559-569 (the lid moving from its first frame) and then 543-558. MEASURED (the new mp4 at 360x640): the
      niche box x 22-44 / y 40-53 % luma 28.1 / 28.7 / 33.2 on 565 / 567 / 569 (the open chest: its dark inside, the
      orange base, the lid up), 47.5 on 570, 61.4 on 571: the lid drops shut with no pop; against the 360x640 / 8-spp
      preview the largest 40x40 block difference is 2.9-4.3 on 543-572 (was 10-45 on 562-569), at most 7.4 on 480-600.
    """
    f0, f1 = s.frame_start, s.frame_end
    ingots = C.item("iron_ingot", "gm", count=3, seed=1)
    poppy = C.item("poppy", "gm", count=1, seed=2)
    # the ingots fall out of the chute (15 frames to the bowl) and land ON "iron"; the poppy lands just before
    # "poppies" and lies in the bowl until 3 frames after the word (the hopper's pause, Hopper.busy), then vanishes
    # (the technical review: released 6 frames after the ingots it was gone by 740, before "poppies" 749; released
    # later into an idle hopper it was taken in the air on 748). The plans' (landed, gone) are in C.memo["gm_deliver"].
    plans = C.fm.deliver([ingots], C.at(s, "iron") - 15, seed=2)
    C.fm.hopper.busy(C.at(s, "poppies") + 3, ticks=0)
    plans += C.fm.deliver([poppy], C.at(s, "poppies") - 17, seed=3, land=False)
    C.memo["gm_deliver"] = [(p.get("landed"), p.get("frame")) for p in plans]
    lying = [C.item("poppy", "gml%d" % i, seed=10 + i) for i in range(len(GM12_POPPIES))]
    C.fm.strew(lying, f0, f1 + 1, seed=3, spots=GM12_POPPIES, face=GM12["pos1"])
    # the review: faced to the lens on f0 they all turned edge-on together on and after "poppies" (1 radian a second,
    # in step). Each faces the crane's end GM12_POPPY_BROAD frames before "poppies" (broadside around the word, still
    # 60 % wide on f0 and f1), then its own offset (the game gives every item entity its own random bobOffs)
    for it, off in zip(lying, GM12_POPPY_PHASE):
        it.face(C.at(s, "poppies") - GM12_POPPY_BROAD, GM12["pos1"])
        it.animate(f0, f1 + 1, phase=it.phase + off)
    steve = C.actor("steve", "gm")
    C.put(steve, f0, GM12_STEVE, yaw=C.yaw("chest_steve"))   # chest_steve 0.2 west: more of him in frame
    steve.hold("iron_ingot")
    p = steve.pos_at(f0)
    steve.walk(C.at(s, "and"), [tuple(p), (p.x + 3.0, p.y + 2.0, p.z)])     # (f0 + 30 before the re-voice: "and")
    # he takes the iron FROM THE CHEST: the game opens its lid while a player has it open (ChestLidController: 10
    # ticks up) and drops it when he closes it. Open 12 frames before the cut (fully open on f0: the keys before f0
    # fall in gm11, which never sees the foot of the tower), shut as he turns away on "and" (559 -> 571)
    C.P_.chest.open(f0 - GM12_LID)
    C.P_.chest.close(C.at(s, "and") - 2)
    baby = C.actor("baby", "gm")
    C.put(baby, f0, GM12_BABY, yaw=C.yaw("poppies"))      # the anchor 0.2 east: its head off the icon column
    baby.look_at(f0, C.A["hopper_target"], ease=0)            # it watches the iron fall in ...
    baby.track(C.at(s, "and"), f1 + 1, steve, step=3, ease=6)  # ... then him, as he walks off with it
    st.use(s, steve, baby, ingots, poppy, *lying)
    C.cam(s, None, focus=GM12_FOCUS, ease="linear", **GM12)
    C.rack(s, baby, C.at(s, "iron") + 4, frames=12)          # the hopper sharp for "iron", the baby for "poppies"
    st.hero(s, "baby", baby)
    C.lights(s, "tower")


# gm12: from the north at the niche, a linear crane DOWN and tilt (moving on frame 1): it opens on the hopper in the
# middle (the ingots falling into it, Steve at the chest with his ingot at the left, the baby's head at the bottom
# right) and comes down to the baby's eye level among the lying poppies, its face above the caption band, the hopper
# small at the top (the poppy falling into it on "poppies"), Steve gone at the left
GM12 = dict(pos=(-29.1, 29.2, 2.6), target=(-29.0, 23.6, 0.1), pos1=(-28.9, 29.0, 1.35),
            target1=(-29.35, 23.6, 0.15), lens=28.0, fstop=2.8)
GM12_FOCUS = (-28.5, 23.5, 1.7)           # the hopper's bowl (towers hopper_target), then the rack to the baby
GM12_BABY = (-29.35, 25.4, 0.0)          # the baby (towers "poppies" is (-29.55, 25.4)), facing as the anchor does
GM12_STEVE = (-28.35, 25.45, 0.0)        # Steve (towers "chest_steve" is (-27.75, 25.35)), facing the chest as it does:
#                                          0.6 west (screen right) so his whole head is in the frame (at -27.95 it was
#                                          x -3..23 %, cut by the frame's left edge: the review); he stands in front of
#                                          the niche, the chest behind him, revealed as he walks off
GM12_LID = 12                            # gm12: the chest lid starts to open this many frames before the cut (open on f0)
GM12_POPPY_BROAD = 6                     # gm12: the lying poppies are broadside to the lens this long before "poppies"
GM12_POPPY_PHASE = (-0.45, 0.3, -0.15, 0.5)     # and each turned this much (radians) off it: out of step
GM12_POPPIES = ((-28.9, 25.55), (-30.0, 25.65), (-29.85, 25.1), (-28.45, 24.5))   # around the baby (the last in the
#                                           niche in front of the chest: the niche is x -29..-28, y 23..25)
#                                           (the lead's final pass, the last review's minor: [0] was (-28.6, 25.95) and
#                                           [2] (-29.7, 26.55), the two nearest the lens, their stems and flowers in the
#                                           caption band under "poppies" (y 56-65 / 61-72 % on 571). Now [0] left of the
#                                           baby in front of it, 0.55 west of Steve's centre (clear of his feet while he
#                                           stands there), and [2] behind its right shoulder: geo, from the item's foot
#                                           (z 0.15) to its flower (z 0.6), [0] x 42 / y 53-61 % and [2] x 72 / y 50-57
#                                           on 571, y 50-59 / 48-56 on 587: clear of the band. The reviewer's (-28.6,
#                                           25.45) stood 0.25 from Steve's centre: inside his feet on 543-561)


def gm24_counts(st, s, C, nar):
    """BEAT 24  "counts." (of: Apparently that counts.)   frames 1115-1180 (66 f, 2.75 s), sky gold.
    Words: counts 1115. The last word ends on 1125; the film holds to 1180; the last 6 frames (1175-1180) are black
    (END_BLACK). THE MUSIC IS GONE here (films/twentyminutes.py MUSIC "end": "b24": it fades out under "I'm afraid of
    the zombie" and stops on b24's cut, 1099): this shot plays dry.
    (RE-VOICED Dec 2: was 1473-1542, 70 f. Every frame below is the new film's unless marked "before".)
    Before: ce23_afraid; after: the end.

    STORY (beat 24 from "counts", the story's own fallback: "cut on that word to the low-angle platform framing of line 9
    with the grown narrator now among the shapes behind the glass"): Behind the four villagers, through the glass, an
    iron golem appears out of nothing on the platform, its head above theirs, turns its head to the pod, takes one step
    and begins to slide toward the orange glow. Rack focus to it on the last word. Hold two seconds, then cut to black
    before it reaches the edge.
    Cast: grown narrator, Mom, cleric, librarian (behind the glass), iron golem. Effects: golem pop-in, golem slide
    toward the lava glow, rack focus, cut to black.

    MUST BE SEEN, ON WHICH WORD
      frame 1 ("counts" is spoken in the first frames)   CAMS "platform": the empty platform, the four trembling behind
                        the glass (where they stood in ce23: FOUR), the narrator among them
      1125 (f0 + 10)    the golem APPEARS out of nothing on golem_spawn, huge against the sun, after 10 EMPTY frames
                        (the story review: a pop-in 4 frames after a cut to a framing last seen 37 s before reads as
                        "it was there"; the viewer needs 5-8 frames to take the framing in); it turns its head to the
                        pod, takes one step, begins to slide toward the slot; keep the step off the readable frames
                        (mid-step it is a pale motion-blurred shape: the 1500 still)
      the end           the last 6 frames are black (films/twentyminutes.py END_BLACK, the encoder's): the golem must
                        not reach the rim before that (it slides 1.4 blocks/s; from golem_spawn the rim is 1.5 + 0.7
                        blocks away)
    OWNED: CAMS "platform" (gm09's framing: the story's fallback asks for exactly it). SHARED ACROSS SEQUENCES (frozen):
      FOUR (as in ce23), PANIC_SEED.
    NEIGHBOURS: before, ce23_afraid (the window shot held through "Apparently that"); after: the end (black, the Reel
      loops to frame 1).
    BEFORE (the set builder's b24p still, the lead's scout stills _1490 / _1500 before the re-voice): the golem sharp
      against the sun but pale, the four seen from behind with Mom at x 85 % (the icon column, behind the librarian's
      head), mid-step a pale motion-blurred shape.
    BEFORE THE FIX PASS (the first shoot, the review's minor): the step 1143-1159 and the slide from 1162 left 12
      readable frames of drift (0.45 block straight at the lens) before the black while PLATFORM kept pushing at the
      golem: it only grew a little, which read as the camera moving, not the water.
    NOW (the golem director; the fix pass marked): PLATFORM with gm09's seed, opening exactly on gm09's own first
      framing (gm09's camera on its frame 1: "the low-angle platform framing of line 9") AT gm09's PUSH speed on frame
      1, then (the fix pass, _platform_cam(settle=True)) easing out to rest on the last frame over half the distance:
      0.22 block of push 1115-1150, 0.05 after it (the handheld goes on), so the camera is all but still while the water
      carries the golem; focus on the golem's head on golem_spawn; the fill "gm_golem" as in gm09 / gm10; FOUR
      trembling, the zombie in its cell.
      1115 ("counts" on its own first frame) the empty platform, the four trembling small behind the glass: from left
           the cleric, the narrator (the plain brown robe), the librarian and Mom behind him; the camera moving.
      1125 (GM24_EMPTY = 10 frames after the cut, as "counts" ends) the golem APPEARS out of nothing on golem_spawn,
           in gm09's pose, its face lit; its head to the pod 1131-1137.
      1135 (GM24_STEP = spawn + 10, the fix pass: was 18) its step toward the pod: the body turns east, the step
           arrives 1151 at x -26.05 (its back to the lens), and from 1154 the water carries it back west (x -26.21 on
           1160, -26.50 on 1166, -26.94 on 1174, -27.29 on 1180: the rim's 0.7-over point -28.7 only on 1205): 20
           readable frames of drift, the golem growing and moving left in a still frame, walking on the spot as the
           water carries it (the lead's final pass; its legs were still). The film's
           last 6 frames are black (1175-1180, the encoder's END_BLACK): the hold on it is 1125-1174, two seconds. The
           music is gone: the shot plays dry.
    MEASURED (probe, geo, the fix pass): hidden 1115-1124, visible from 1125 at (-26.50, 19.50); head box x 33-49 / y
      30-41 % on 1125 (53 degrees off the lens: its face), 33-48 / 34-44 on 1147 (mid-step), 21-38 / 29-41 on 1174
      (147 degrees: its back), 15-33 / 26-40 on 1180 (no OUT); the four's heads at y 48-53 %: the cleric x 50-58, the
      narrator 63-69, the librarian 68-75, Mom 70-80 (behind the librarian: 174-176 degrees off the lens, a straw-hat
      shape); the zombie's eyes x 72 behind the librarian; FOUR within 3.0 degrees of the zombie. The camera (built):
      (-29.742, 17.069) on 1115 (gm09's 391: (-29.746, 17.076), the handheld's difference), (-29.547, 17.168) on 1150, (-29.494, 17.201) on 1180.
      C.memo["gm24_slide"]: slide from 1154, edge 1205, gone 1214 (after the film). palette_check 1160: hero golem
      x 33-44 / y 34-39 %, 100 % inside; stone G/R 0.91 (known). Stills (540x960 / 16 spp, + _zones)
      out/test/twentyminutes_gm_gm24_counts_1125 / _1137 / _1152 / _1162 / _1174 (the fix pass), _1115 (the first
      shoot: the same framing); palette out/test/twentyminutes_pal_gm24_counts_1160.png.
    THE LEAD'S FINAL PASS (Dec 11; the last review's minor): carried back toward the lens it walks on the spot
      (_carried_gait, as in gm11: the game's walk animation from the water's push) from the slide's start (1154) to
      the end; C.memo["gm24_carried"]: speed 0.02 on 1155, 0.28 from about 1172 (legs +/- 24 degrees, arms swinging,
      the body rocking). Stills out/test/twentyminutes_lead_gm24_counts_1165 / _1174 (+ _zones): its legs apart and
      arms swinging from behind; the 7-spp previews re-rendered (1154-1180). Head box x 14-32 / y 26-40 % on 1180 (no
      OUT).
    THE LAST PASS (Dec 12; the truth review's minor): the green slit of grass between the lava and the platform's
      stone in the lower-left corner (x 0-20 / y 85-93 %, 1115-1174, 2.4 s of the punchline shot) is closed by the
      set's SLOT_WALL: the lava meets the platform's stone face. Still
      out/test/twentyminutes_review_fix_gm24_counts_1125 (+ _zones); tools/twentyminutes_palette 1125: hero golem
      x 34-47 / y 31-39 %, 100 % inside; stone G/R 0.90 (the known warm sunlit stone). The preview re-rendered;
      against the Dec 11 mp4 only that corner changed.
    """
    f0 = s.frame_start
    g = C.golem()
    C.pod(s, "gm", TC.FOUR, panic=True)
    C.zombie(s, "gm", look=None)
    fs = f0 + GM24_EMPTY
    C.fm.golem_spawn(g, fs, yaw=GOLEM_YAW, look=C.A["pod_target"], look_after=6, empty_from=s)
    e = C.fm.golem_step(g, fs + GM24_STEP)
    C.memo["gm24_slide"] = C.fm.golem_slide(g, e + 3)
    C.memo["gm24_carried"] = _carried_gait(g, C.memo["gm24_slide"], s.frame_end + 1)   # walking on the spot, carried
    st.use(s, g)
    _platform_cam(C, s, C.T["gm09_golem"].frames, focus=_golem_head(C), settle=True)   # gm09's own first framing
    C.fill("gm_golem", GOLEM_FILL["pos"], GOLEM_FILL["watts"], [s], color=GOLEM_FILL["color"])
    st.hero(s, "golem", g)
    C.lights(s, "tower")


GM24_EMPTY = 10              # gm24: the platform empty this many frames after the cut on "counts", then the golem
GM24_STEP = 10               # gm24: its step this many frames after the spawn (was 18: the review: the slide
#                              then had only 12 readable frames before the black and read as the camera's push)
