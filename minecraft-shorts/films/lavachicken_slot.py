"""Lava Chicken, sequence SLOT: INSIDE the glowing slot, the chicks' own view: the ceiling, the farmer feeding through
the sign row, the farmer at the chest with Gary "back", the "hug", the narrator fed, the gap over its back. Beats 7,
8, 12, 14, 18, 19 (shots sl07_ceiling, sl08_seeds, sl12_back, sl14_hug, sl18_eating, sl19_tall), sky "under". One
function per shot; the contract is in films/lavachicken_common.py (tags "sl...", C.actor, C.cam, C.lights, st.use /
st.hero, C.slot, C.home, C.eat).

STATUS: SHOT (Dec 3, the slot director, after the lead's stubs). Every shot is staged, timed on its words, rendered
and looked at: 540x960 / 16-sample stills with zones out/test/lavachicken_sl_final_<shot>_<frame>(_zones).png, the
palette check on one frame per shot (all pass), and the whole sequence in motion at 270x480 / 9 samples
(out/test/lavachicken_slot_motion.mp4, every frame). Each shot's NOW says what it does, its MEASURED what was measured.
What the lead's plan asked and could not be had is written in the shot (sl12: chicks at the frame's edges on "amazing";
sl14: the narrator in the lower middle; sl18: a long lens). tools/lavachicken_slot_probe.py prints where everybody stands
and lands in the picture per frame.
THE REVIEW PASS (Dec 3, same director): sl12 a use swing on "Smaller" and on "Tan" (the hanging drumstick showed only its
dark underside), his eyes on the drumstick and his face to the lens through "He smelled amazing", the turn into rm13's
pose after the word; sl14 at 45 mm (his face 124 -> 157 px); sl18 from the end column's back half (his arm and seeds in
the frame, his face no longer sliced by the edge), the seeds leave his hand when the narrator turns away; sl19 aimed
lower with a linear push and a small turn on "now" (no still frame, the chick above the caption band); the game's idle
arm bob on the farmer's still stretches in sl08, sl12 and sl18 (_bob_between). Stills, palette, probe and the motion
mp4 re-made for every shot that changed.
THE LEAD'S FINAL PASS (Dec 3): sl12's sniff look and its end look are the drumstick's REAL item points (SL12_LOOK_SNIFF at
the chest stand's yaw; SL12_LOOK_END = lavachicken_common EAT_HOLD_LOOK, shared with rm13's first look): the cut sl12 |
rm13 keeps his head, and he looks at the drumstick on both sides; sl14's covered face kept (decided on stills: sl14).
THE LEAD'S CHECKS PASS (Dec 3, after the two integration checks): sl12's aim sits just above the drumstick from its first
frame (it sat on his face until "back": on "Then he was back" the drumstick hung behind the caption word and the opening
lid under the Reels text) and the rack lands on "back" (SL12_RACK_ON); sl18 at 15 mm aimed 4 degrees further toward the
farmer (his arm and the seeds inside the safe area, x 11-35 %; they sat at x 0-15 %). Stills, palette and the 9-sample
previews re-made for sl12 (all 90 frames: the aim's drift after "Smaller" eases from rest now) and sl18 (all 36).
THE FINAL PASS (Dec 3, same director, after the second review): sl12 "He smelled amazing" looks at the drumstick
hanging at his right side (SL12_LOOK_SNIFF; the point straight ahead in the EAT yaw had turned his head the other way,
onto the empty floor), landing on "smelled"; head and body turn into rm13's pose together after the word (11 frames,
done 868); the rack lands on the hanging drumstick's point, a fixed point (it followed the swinging item: the focus
pumped on "Smaller" and "Tan"); "amazing" is spoken to about 862. sl14's MEASURED corrected frame by frame (the eat
pose's arm, then the last bite's crumbs, leave his whole bearded face clear only on 966-968 and 978-979). Stale sl12
stills (790, 852) re-made; the stills, probe, palette and the motion mp4 re-made for sl12.
THE LAST PASS (Dec 3, the lead, after the second preview review): sl18's push starts 0.025 further west (the end
column's black gap left the lower-left corner on 1141-1146) and the seeds leave his hand inside the feed swing (they
popped out on "seeds"); sign 3's post on his far eye accepted (moving him east breaks the game's reach). sl18's
stills, palette and previews 1141-1176 re-made; see sl18's THE LAST PASS.
THE FINAL QC (Dec 4, the lead, on the delivered mp4): sl12's hanging drumstick lit by its own light-linked fill
(SL12_DRUM_FILL: a dark-brown disc on "Smaller. Tan." -> tan, luminance 40 -> 73); sl19 ends sl18's feed sparkles at
the cut (C.time_jump: a flat green block under the lava, 1177-1199). Final frames re-rendered 790-867 and 1177-1223
only, encoded, narration_sync passed on both mp4s; see sl12's and sl19's THE FINAL QC. Kept with reasons: sl12's
chest lock on "back" and sl18's narrator turned to the farmer (see those shots).

THE PLACE (engine/chickenfarm.py THE MACHINE, CAMERAS THAT WORK): the slot is one block wide (y -18..-17, the glass on
  its south side at y -19, the stone-brick back wall at y -17), four slabs x -21..-18 (tops z -3.5), the lava's
  underside at z -3.0, half a block over the slabs. Two kinds of camera work in here:
  * from inside the slot's FRONT half at slab height (about 0.45 behind the glass, 0.06 above the slab), looking up
    and OUT through the glass between two sign posts at the farmer in the room: his whole head shows under the lava's
    front edge, the glass's slot-side top bar runs above his head (sl08, sl12, sl14); from the BACK half the lava's
    edge cuts him at the chest (no face). Keep the lens 0.2-0.3 off a window's centre (a seam of two glass blocks:
    a double border bar). Looking out, EAST (the chest end) is on the LEFT: the chicks' own view (story risk 17).
  * from INSIDE THE END WALL's column (C.cam with see=("cooker_end",): the set's b07 / b18 / b19 have it), 18-50 mm
    at z F + 0.66 .. F + 0.74, looking back along the slot: the ceiling straight over the chicks (sl07, sl18); at
    F + 0.95, between a chick's top (F + 0.875) and the lava (F + 1.0), the gap over its back shows (sl19).
  * from inside the slot's BACK half at slab height, west of his face line, at the farmer eating at the chest (sl14:
    the drumstick at his mouth then hides less of his face than from the east end).
  No shot from BEHIND the slot (the back cutaway; story risk 17).
THE SKY "under": the lava's four lights (C.slot(s)) and the room's lantern (C.lights(s, "under")). From inside, the
  lava's underside is the only light over the chicks (level 14: near-white with a touch of warmth; never the module's
  bounce=True: a salmon slab).
THE FARMER (C.actor("farmer", "sl")): the bearded Steve. Seeds: animals.hand_item(p, "wheat_seeds", f0, f1). Feeding:
  C.ck.feed(farmer, chick, frame, camera=s) (raises if the game would not let him reach: from a window anchor every
  chick on the two slabs beside the gap is in reach). The chest: C.ck.take(farmer, frame) (the arm swing ON frame,
  the lid opens 12 frames, the drumstick in his hanging right hand from frame + 14, the lid shut from + 20).
THE EATING (sl14, between the room's rm13 and rm15): lavachicken_common EAT and C.eat: one pose (C.eat_pose), one clock
  (it starts ON "face", 930, in rm13; the last bite 968, the hand empty from 969), the crumbs emitted ONCE.
TAGS: farmer_sl, me_sl, gary_sl, y1_sl, y2_sl. A new twin: sl2, sl3 ... (sl12 and sl14 are not consecutive: rm13 is
  between them, so farmer_sl may be placed again on sl14's first frame without a twin.)
"""
import math

from engine import animals
from engine import characters as CH
from engine import fx
from engine import shots as SH
from films import lavachicken_common as LC

F = LC.F
SL07_CAM = dict(pos=(-16.88, -17.70, F + 0.72), pos1=(-16.72, -17.70, F + 0.68), lens=22.0, fstop=4.0,
                see=("cooker_end",))   # sl07: 22 mm from inside the end wall's column (the set's b07, 0.2 south),
#                                        drifting BACK 0.16 into the column as it tilts up: the ceiling grows over the
#                                        narrator, whose body then ends at y 64 % (pushing in, it reached y 73 %; from
#                                        0.2 deeper the column's dark floor shows in the frame's bottom corner)
SL07_AIM = ((-21.0, -17.0, F + 0.80), (-21.0, -17.0, F + 1.38))   # sl07: the aim before / after the tilt up
SL08_CAM = dict(pos=(-18.75, -17.55, F + 0.56), pos1=(-18.78, -17.60, F + 0.58), target=(-19.0, -19.4, F + 1.30),
                lens=24.0, fstop=5.6)   # sl08: the set's b08 lens aimed 0.25 lower (his face y 40 %, the seeds in his
#                                         hand above the caption band) with a slow push toward the glass, a little
#                                         WEST (drifting east brought y2's soft body in at the left edge)
SL14_CAM = dict(pos=(-18.60, -17.30, F + 0.58), pos1=(-18.60, -17.36, F + 0.58), target=(-17.55, -20.8, F + 1.5),
                lens=45.0, fstop=2.8)   # sl14: inside slab 3's back half, WEST of his face line (the set's b14 was at
#                                         the east end: the drumstick at his mouth then covered his face); 45 mm (the
#                                         review: at 35 mm his face was 124 px, rm13's on either side 179-203 px)
SL14_ME = (-18.20, -17.82, F + 0.5)   # sl14: the narrator at the glass, east of the lens: a soft yellow block at the left
SL18_CAM = dict(pos=(-16.885, -17.22, F + 0.68), pos1=(-16.93, -17.22, F + 0.68), target=(-18.87, -18.04, F + 0.78),
                lens=15.0, fstop=2.8, see=("cooker_end",))   # sl18 (the last pass: the push starts 0.025 further
#                                         west, 0.045 long: from x -16.86 the near slab's edge left the cut-away end
#                                         column's black gap in the lower-left corner on 1141-1146; the preview review:
#                                         aimed 4 degrees back toward
#                                         the narrator, now 0.1 further back (SL18_ME), with the farmer crouched and
#                                         flush to the glass: his eyes x 20 %, the narrator x 64-81 %; until then:
#                                         the lead's checks pass: 15 mm, aimed 4 degrees
#                                         further toward the farmer; it was 18 mm at (-18.87, -18.04): his arm and
#                                         the seeds sat at x 0-15 %, in the side crop; now x 11-35 % on the swing,
#                                         the narrator x 65-81 %, inside x 82 %); from the end column's BACK half (the review:
#                                         from 0.33 further toward the back wall his arm and the seeds come inside the
#                                         frame, x 10-28 %, and his head goes above the lava's edge: the story's "Steve's
#                                         hand with seeds"; from the set's b18 position his face was sliced by the left
#                                         edge), with a slow push; aimed 1.2 degrees north of the review's test (the
#                                         narrator's body reached x 83.4 %)
SL18_ME = (-18.55, -17.38, F + 0.5)   # sl18 AND sl19: the narrator on slab 3, 0.1 behind its middle (the preview
#                                       review: the farmer feeds it CROUCHED, and his pick ray from the crouched eye
#                                       to the chick's box clears the glass top only with the chick this far back:
#                                       1.2 cm from the engine's crouched eye (F + 1.24), 2.3 cm from the game's 1.27;
#                                       on the middle (-17.48) the ray stops at the glass. sl18's aim and sl19's lens
#                                       moved with it: the narrator sits in both frames where it sat)
SL18_WIN_IN = 0.1           # sl18: the farmer stops this much nearer the glass than window_2 (-19.4): flush against it
#                             (his box's edge on the glass face, -19.0, as the game's collision leaves a player who
#                             walks into it); crouched there his pick ray to the narrator clears the glass top
SL18_ARRIVE_BEFORE = 4      # sl18: the farmer (pre-rolled, from the ladder) reaches window_2 this many frames before
#                             "eating"; the narrator turns to him from the shot's first frame (TemptGoal: seeds)
SL18_TURN_AFTER = 3         # sl18: frames after "seeds" when the narrator turns back to sl19's yaw (the cut matches)
SL18_SEEDS_UNTIL = 2        # sl18: the seeds are in his hand until "eating" + this (exclusive): gone inside the feed swing
SL19_YAW = LC.TO_ROOM + math.radians(25.0)   # sl19: turned 25 degrees from the room toward the end column's lens
SL19_CAM = dict(pos=(-16.65, -17.37, F + 0.95), pos1=(-16.85, -17.37, F + 0.95), target=(-18.5, -17.35, F + 0.70),
                lens=50.0, fstop=2.8, see=("cooker_end",))   # sl19 (0.1 north since the preview review, with the narrator:
#                                         SL18_ME; the same picture of it): the set's b19 (its proof: from the end column at
#                                         50 mm), raised from F + 0.74 to F + 0.95, INTO the gap between the chick's top
#                                         (F + 0.875) and the lava's underside (F + 1.0): from below the chick's top
#                                         the gap is hidden (its head seems to touch the far ceiling line); from inside
#                                         it the far end shows as a dark sliver between its head and the lava. Aimed at
#                                         F + 0.70 (the review: at F + 0.82 its belly sat in the caption band), a 0.2
#                                         push, linear: it creeps to the cut (0.08 eased out was a still frame from 1200)
SL19_TURN = math.radians(12.0)   # sl19: on "now" the chick turns this much more toward the lens (life; into nu20's close-up)
TILT_FRAMES = 22            # sl07: the tilt up from "glows" (the story: "a slow tilt up")
SL07_ME_SQUARE = 2          # sl07: the narrator turns square to the lens from this frame of the shot ("Our ...")
SL07_Y1_WALK, SL07_Y1_SPEED = 436, 1.2    # sl07: y1 toddles from slab 2's back to its glass (sl08: at the glass)
SL07_Y2_TURN = 486          # sl07: y2 turns from the lens to the room (the farmer is coming: sl08)
SL08_WALK_BEFORE = 27       # sl08: his walk from the ladder foot starts this many frames before "farmer" (pre-rolled:
#                             he reaches window_2 ON "farmer")
SL08_LOOK_US = 9            # sl08: frames after each swing when he looks down at the chick beside the lens
SL08_GARY_SPEED = 2.4       # sl08: Gary's walk back to slab 1 after the second feed (behind the lens, unseen)
SL12_TAKE_AT = 0            # sl12: the take's arm swing on this frame of the shot (the dip's black: the lid rises
#                             781-793 as the picture comes back, the drumstick in his hand ON "back")
SL12_CLOSE_AFTER = 2        # sl12: the lid starts to shut this many frames after "back" (shut 12 frames later)
SL12_CAM_POS = dict(pos=(-17.70, -17.62, F + 0.58), pos1=(-17.66, -17.62, F + 0.60))   # sl12: inside slab 4's front
#                             half, 0.3 west of the set's b12 (whose left 40 % was the room's east wall, a blur)
SL12_HAND_ABOVE = 0.20      # sl12: the aim is this far above the drumstick from the shot's first frame (the drumstick
#                             in the middle at y 50-60 %, above the caption band; his face above it; 0.30 put its
#                             lower edge on the caption band, y 62 %). The lead's checks pass: the aim used to sit
#                             on his face until "back" and tilt down to here by "Smaller", so on "Then he was back"
#                             the drumstick hung behind the caption word and the opening lid under the Reels text
SL12_RACK_ON = "back"       # sl12: the rack from his head to the drumstick lands on this word (the lead's checks
#                             pass: it landed on "Smaller"; on "back" the drumstick is the subject: 30 % more
#                             edge contrast on it at 790, his face the same; the pull itself is in the dip, 781-790)
SL12_AIM_X = -0.12          # sl12: ... and this far west of it (his face, east of it, in the frame)
SL12_DRIFT_DOWN = 0.08      # sl12: the aim drifts down this much from "Smaller" to the cut (life; onto the drumstick)
SL12_DRIFT_WEST = 0.12      # sl12: ... and this much west (to the frame's right): his face, which turns to his left
#                             (the frame's right) on the turn after "amazing", stays inside x 82 %
SL12_LOOK_US = (-17.62, -18.2, F + 0.55)          # sl12: where he looks from "back": up at the slot, at the lens
SL12_SNIFF_BEFORE = 8       # sl12: he lowers his eyes onto the drumstick this many frames before "He" (they land
#                             on "smelled" 845 and hold 12 frames before the turn)
SL12_TURN_AFTER, SL12_TURN_FRAMES = 6, 11        # sl12: he turns to rm13's EAT yaw from "amazing" + 6 (857, the
#                                                   word's tail: it is spoken to about 862), done by 868 (the last
#                                                   3 frames hold rm13's first pose)
SL12_LOOK_SNIFF = (-17.09, -20.36, F + 0.89)      # sl12: "He smelled amazing": down at the drumstick hanging at his
#                                                   right side, its REAL point while he stands at the chest stand's
#                                                   yaw (Player.item_point on 845; the lead's final pass: the final
#                                                   pass's (-17.36, -20.24) was its point in the EAT pose, 29 degrees
#                                                   of head yaw beside it here; the second review: the point straight
#                                                   ahead in the EAT yaw turned his head 26 degrees to his LEFT, 51
#                                                   degrees off the drumstick, onto the empty floor)
SL12_LOOK_END = LC.EAT["hold_look"]               # sl12: rm13's first look_at (films/lavachicken_room.py DRUMSTICK =
#                                                   lavachicken_common EAT_HOLD_LOOK, the drumstick's real point in the
#                                                   EAT pose), reached after the turn and held to the cut (continuity)
SL12_SWINGS = ("Smaller", "Tan")   # sl12: a use swing on each word: the only gesture that turns the held drumstick's
#                                    LIT tan face (and its pale bone) to the front; hanging, the lens sees only its
#                                    shaded underside, a dark-brown disc (the review: median RGB 61/38/21; since the
#                                    final QC lit by SL12_DRUM_FILL: about 115/67/38, tan)
BOB_MIN = 12                # the arm bob: a still stretch shorter than this many frames between swings gets none
SL12_LENS = 35.0            # sl12: not the set's 24 mm: at 3.2 blocks the drumstick is about 16 % of the width (24 mm:
#                             a dark lump of about 10 %, which the checks found does not carry "Smaller. Tan.")
SL12_DRUM_FILL = dict(pos=(-17.28, -19.56, F + 0.29), watts=150.0, color=(1.0, 0.98, 0.95))
#                             sl12 (the final QC): the drumstick's own fill, C.fill "sl_drum": shadowless, on from
#                             "back" (the item in his hand) to the end of his turn only, LINKED to the held cooked
#                             chicken only (Blender light linking, _light_only: nothing else catches it, so his arm,
#                             shirt and the stone keep the low-key look). Hanging, the lens sees the item's UNDERSIDE
#                             (its seen faces' normal 66 degrees down, 60 degrees off the lens): median luminance 40,
#                             a dark-brown disc on "Smaller. Tan.", 3x darker than the texture's 123. The fill sits
#                             1.0 block off it along the bisector of that normal and the lens direction (below the
#                             lens line: a floor bounce's direction); from the lens's side 0.5 ABOVE the item it
#                             grazed the underside and 200 W lifted it only to 64. 150 W: about 74, his lit forearm's
#                             level: tan with the pale bone beside his skin, not a glowing sticker (110 would
#                             out-shine his face); the use swings' lit face gains only about 10 (103 -> 114, under
#                             the texture's 123: the swing face is 1.4 blocks off and turned from it). Eased to 0
#                             over his turn (SL12_TURN_FRAMES from "amazing" + SL12_TURN_AFTER) and hidden from its
#                             end: rm13 opens on the same item edge-on and unlit, so the cut 870 | 871 does not jump


def _pchip(xs, ys, x):
    """Monotone cubic (Fritsch-Carlson) through (xs, ys) at x: no overshoot between keys; a key between two equal
    neighbours is a rest (slope 0), so a stretch of equal keys holds and a move between two holds eases from rest
    to rest."""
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


def _bob(p, f0, f1, seed=0, clock=None):
    """The game's idle arm bob (AnimationUtils.bobModelPart: zRot +-(cos(age * 0.09) * 0.05 + 0.05)) on both arms'
    sideways channel (rot 1) from f0 to f1, back exactly to the channel's value on f1 (an envelope over 8 frames at
    each end): films/lavachicken_room.py's _bob, with its clock at `clock` (default f0) so the sway runs on across
    several stretches of one shot. fx.arm_swings (the feed, the take, the use swing) keys arm_r's rot 1 too
    (rightArm.zRot), so call this only on still stretches between swings (_bob_between)."""
    clock = f0 if clock is None else clock
    phase = (seed * 7.31) % 40.0
    for arm, sgn in ((p.arm_r, 1.0), (p.arm_l, -1.0)):
        base = CH._val(arm, CH._ROT, 1, f0)
        keys = [(f0, None)]
        for f in range(f0 + 4, f1 - 3, 4):
            ticks = (f - clock) * 20.0 / LC.FPS + phase
            env = min(1.0, (f - f0) / 8.0, (f1 - f) / 8.0)
            keys.append((f, base + sgn * 0.05 * (math.cos(ticks * 0.09) + 1.0) * env))
        keys.append((f1, base))
        CH._segment(arm, CH._ROT, 1, keys, "BEZIER")


def _bob_between(p, f0, f1, swings, seed=0):
    """_bob on every still stretch of f0..f1 of BOB_MIN frames or more between the use swings requested on `swings`
    (each is done 7.2 frames after its request: fx.arm_swings), one clock for the whole shot. Call it after every
    other key of p (the swings included): it writes only the arms' rot 1 inside those stretches."""
    busy = sorted((int(math.floor(f)), int(math.ceil(f + 7.2)) + 1) for f in swings)
    a = f0
    for b0, b1 in busy + [(f1 + 1, f1 + 1)]:
        b = min(b0 - 1, f1)
        if b - a >= BOB_MIN:
            _bob(p, a, b, seed=seed, clock=f0)
        a = max(a, b1)


def _light_only(lamp, objects, name):
    """Blender light linking: `lamp` lights `objects` only (its receiver collection holds them, link state INCLUDE;
    nothing else in the scene catches it). The collection is in no scene: no object's render or stamp changes, only
    the lamp's (engine/underground.py shade_face links the other way round). Returns the collection."""
    import bpy
    coll = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    for ob in objects:
        if ob.name not in coll.objects:
            coll.objects.link(ob)
    for co in coll.collection_objects:
        co.light_linking.link_state = "INCLUDE"
    lamp.light_linking.receiver_collection = coll
    return coll


def _keyed_empty(s, what, keys):
    """An empty "sl_<what>_<shot>" keyed on every frame of shot s (and one past its end) along keys = [(frame,
    point)] (each coordinate a monotone cubic through them): an aim or focus target that moves on its own clock
    (engine.shots follows an object target; its move has one ease for position and aim together). Never
    rendered (an empty has no geometry)."""
    import bpy
    ob = bpy.data.objects.new("sl_%s_%s" % (what, s.name), None)
    s.film.collection.objects.link(ob)
    fr = [k[0] for k in keys]
    for f in range(s.frame_start, s.frame_end + 2):
        ob.location = [_pchip(fr, [k[1][i] for k in keys], f) for i in range(3)]
        ob.keyframe_insert("location", frame=f)
    SH._linearize(ob)
    return ob


def sl07_ceiling(st, s, C, nar):
    """BEAT 7  "Our ceiling is orange. It glows. It's always warm."   frames 418-500 (83 f, 3.46 s), sky under.
    Words: Our 420, ceiling 422, is 429, orange 432, It 451, glows 453, It's 472, always 475, warm 482 (to about 488).
    The pause after it is 0.5 s.

    STORY: About 2.7 s. Inside the gap with the chicks: the lens just above the slab in the end wall's column
    (cooker_end cutaway, 20 mm, as out/test/chickenfarm_below.png), looking back along the slot: the underside of the
    lava fills the top half of the frame and glows; it is the only light in the slot (the game's block light at level
    14: near-white with a touch of warmth; the chicks' yellow tops bright, the smooth stone neutral grey). On 'glows' a
    slow tilt up until the ceiling fills 55-60 % of the frame, no more. 'It's always warm': hold on the narrator
    under it, within 1 block of the lens, its eyes at y 50-58 % (above the caption band at 62-72 %).
    Cast: the narrator, two more yellow chicks. Effects: the lava's bottom face, the down light, the slow tilt up.

    MUST BE SEEN, ON WHICH WORD
      "ceiling" 422 .. "orange" 432   the underside filling the top half, glowing
      "glows" 453     the tilt up starts (to 55-60 % of the frame, no more)
      "warm" 482      the narrator within a block of the lens, its eyes at y 50-58 %, never in the caption band
    SHARED: BORDER["nu06_kids|sl07_ceiling"] (C.border places the four chicks on 418 where nu06 left them: the
      narrator right in front of the lens at (-17.65, -17.55) turned toward it, y1 at slab 2's back, y2 at slab 3's
      front, Gary far at slab 1's back; inside the shot they may move). NEIGHBOURS: before, nu06_kids (the room);
      after, sl08_seeds (inside the slot's front half: the farmer).
    MEASURED (the set builder: out/test/lavachicken_set_b07_ceiling_start.png, _end.png): 20 mm from the end wall's
      column (lens 0.1 into it, so the frame's bottom sees the slab, not the column's dark floor), the narrator within a
      block, the underside over half the frame at the start, more after the tilt.
    NOW: 22 mm f/4 from inside the end wall's column (SL07_CAM: the set's b07, 0.2 south), drifting back 0.16 into the
      column over the whole shot (linear: moving on frame 1) while the aim (a keyed empty) holds low and tilts up from
      "glows" 453 over TILT_FRAMES (22, rest to rest) to F + 1.38: the ceiling grows from the top 40 % to about half
      the frame in the middle and two thirds at the sides. The four chicks on BORDER on 418; the narrator squares up
      to the lens from 420 ("Our ...") and holds on it; y1 toddles to slab 2's glass from 436 (sl08 has it there), y2
      turns to the room on 486 (the farmer is coming: sl08). Gary stands far at slab 1's back, behind the narrator.
    MEASURED (out/test/lavachicken_sl_final_sl07_ceiling_425.png, _482, _500 (+_zones); geo; palette): the narrator 0.72
      from the lens on 418 (face 204 px, eyes y 48 %), 0.85 on "warm" 482 (173 px, eyes x 50 / y 56 %, its body y
      44-65 %); palette 482 / 488 / 500: stone 0.97, hero 76 / 75 / 79 % inside the safe area (its feet under the
      caption band: a foreground chick; pushing in, as the stub did, its body reached y 73 %: 58 %, FAIL). Gary is
      hidden by the narrator (geo: blocked by me_sl), y2 at x 26 %, y1 behind y2. The frame's bottom stays on the
      slab (from x -16.65 the column's dark floor showed in its bottom corner).
    """
    f0, f1 = s.frame_start, s.frame_end
    glows, warm = C.at(s, "glows"), C.at(s, "warm")
    kids = C.border(s, "sl")       # BORDER nu06 | sl07: the narrator right in front of the lens, Gary far at slab 1
    me = kids["me"]
    lens = SL07_CAM["pos"]
    me.face(f0 + SL07_ME_SQUARE, (lens[0], lens[1], F + 0.5), ease=10)   # "Our ...": it squares up to us
    y1 = kids["y1"]                                                 # to the glass of slab 2 (sl08 finds it there)
    y1.walk(SL07_Y1_WALK, [tuple(y1.pos_at(SL07_Y1_WALK)), C.P("cooker_chick_2_front")], speed=SL07_Y1_SPEED)
    kids["y2"].turn(SL07_Y2_TURN, LC.TO_ROOM + 0.3, ease=12)       # y2 turns to the room: the farmer is coming
    C.slot(s)
    aim = _keyed_empty(s, "aim", [(f0, SL07_AIM[0]), (glows, SL07_AIM[0]),
                                  (min(f1, glows + TILT_FRAMES), SL07_AIM[1]), (f1 + 1, SL07_AIM[1])])
    C.cam(s, None, **dict(SL07_CAM, target=aim, focus=me.head), ease="linear")
    st.hero(s, "me", me)
    C.lights(s, "under")


def sl08_seeds(st, s, C, nar):
    """BEAT 8  "The farmer throws us seeds every morning. He says they help us grow up faster."   frames 501-588
    (88 f, 3.67 s), sky under. Words: The 503, farmer 504, throws 511, us 518, seeds 520, every 528, morning 534, He
    549, says 551, they 556, help 558, us 562, grow 565, up 569, faster 572 (to about 581). The pause after it is 0.4 s.

    STORY: About 3.8 s. Morning in the basement (there is no sky down here: morning is when the farmer comes down the
    ladder). The chicks' view from INSIDE the slot: the lens in the slot's FRONT half at slab height (about 0.45 behind
    the glass, 0.06 above the slab), 24 mm f/5.6, a quarter block off the window's centre, looking up and out through
    the glass between two sign posts (proved: out/test/chickenfarm_feed.png). Steve steps off the ladder with wheat
    seeds in his right hand and comes to the window; the chicks hurry past the lens to the glass toward him (TemptGoal:
    chickens follow a player holding seeds), out of the tall frame at its sides. His bearded face, lit orange by the
    lava's front face, looks down at them through the glass (face at y 38-55 %; the glass's top bar runs above his
    head, under the lava's front edge, which fills the top third). He leans over the glass and his right arm swings
    down past the sign posts, twice ('throws' is the chick's word for it): he feeds Gary, at the back of the slot
    behind the lens. On 'faster' the second swing. Gary's sparkles rise behind the lens, into the ceiling.
    Cast: the farmer, the narrator, Gary, two yellow chicks. Effects: wheat seeds held, two use swings (ck.feed with
    its reach check), chicks drawn to the glass, the lava's front face as his key light.

    MUST BE SEEN, ON WHICH WORD
      frame 501       already moving: he walks in from the ladder (pre-rolled: he is in no shot before)
      "farmer" 504    his bearded face whole under the lava's edge, y 38-55 %
      "throws" 511    the first swing down past the sign posts (feed)
      "faster" 572    the second swing
    SHARED: PLACES "window_2" (the gap between signs 2 and 3: chicks on slabs 2 and 3 are in reach), path
      C.v.paths["lc_ladder_to_window"]; BORDER["sl08_seeds|ga09_touch"] for the chicks SEEN on the last frame (588):
      y1 / y2 at the glass of slabs 2 and 3, the narrator at slab 4's front (it turns to BORDER's yaw from "faster"
      + 4). Gary (fed at slab 2's back, behind the lens, unseen) walks back toward slab 1 after the second feed (the
      stub's walk is slow: he is at (-19.75, -17.29) on 588, still behind the lens; ga09 places him on slab 1).
      NEIGHBOURS: before, sl07_ceiling; after, ga09_touch (the room, chick height).
    RISKS: story 1 (sparkles: most are inside the lava, about 3 in 10 show their lower tips: keep them), 13 (his face
      behind the sign boards: stage it in the gap between two posts, under the boards; check the tangents).
    MEASURED (the set builder: out/test/lavachicken_set_b08_feed.png, _zones): the bearded face under the lava's edge
      at x 50 / y 48, seeds, the arm swing; a sign post at the left. Shirt hue 175, trousers min 67, stone 0.94: ok.
    NOW: the set's b08 lens (SL08_CAM) aimed 0.25 lower than the set's (his face y 28-46 %, the seeds in his hand
      y 55-62 %, above the caption band), a slow push toward the glass and a little WEST, focus on his head, f/5.6. The
      farmer (pre-rolled: farmer_sl is in no shot before) walks lc_ladder_to_window from 477 and reaches window_2 ON
      "farmer" 504, turning to the glass, his eyes on Gary; the feed swing on "throws" 511 (the arm and the green seeds
      cross his face 513-517); from 520 he looks down at us (y2, beside the lens), nods on "says", looks back at Gary
      for the second swing on "faster" 572 (575-578) and down at us again to the cut. The chicks stand where ga09
      finds them (BORDER) from the first frame: y1 / y2 at the glass of slabs 2 and 3 (out of the frame at its
      sides), the narrator at slab 4's front, turning to BORDER's yaw from 576; Gary (fed at slab 2's back, behind the
      lens) walks back toward slab 1 from 574, unseen. No chick is in the frame: the farmer IS the shot, seen by them.
      The game's idle arm bob (_bob_between) sways his arms between the swings (520-571; probe: arm_r's sideways
      channel 2.9 -> 6.9 -> 2.9 degrees), the swings' own keys untouched.
    MEASURED (out/test/lavachicken_sl_final_sl08_seeds_504.png, _515, _576 (+_zones); palette 511): on "farmer" his
      eyes x 50 / y 41 %, 2.14 from the lens, the beard and both eyes under the lava's edge and the glass's top bar;
      palette 511: hero farmer x 35-67 / y 28-46 % (100 % inside), shirt hue 175, trousers min 68, planks 0.60, stone
      0.97. The stub's drift EAST brought y2's soft yellow body in at the top left by 572; drifting west keeps it out.
    """
    f0, f1 = s.frame_start, s.frame_end
    throws, faster = C.at(s, "throws"), C.at(s, "faster")
    me = C.actor("farmer", "sl")
    end = LC.BORDER["sl08_seeds|ga09_touch"]        # y1, y2 and the narrator already where ga09 finds them
    kids = C.home(s, "sl", gary=("cooker_chick_2_back", LC.TO_ROOM), y1=end["y1"], y2=end["y2"],
                  me=(end["me"][0], LC.TO_ROOM - 0.3))
    gary, lens_kid = kids["gary"], kids["y2"]       # y2 stands at the glass right beside the lens (out of frame)
    kids["me"].turn(faster + 4, end["me"][1])                     # ... and turned as ga09 needs it by the cut
    path = list(C.v.paths["lc_ladder_to_window"])
    win = C.P("window_2")
    fs = C.at(s, "farmer") - SL08_WALK_BEFORE                       # pre-rolled: walking on frame 1
    me.place(fs, path[0], LC.yaw_to(path[0], path[1]))
    animals.hand_item(me, "wheat_seeds", fs, f1 + 1)
    arrive = me.walk(fs, path + [win])                             # from the ladder's foot (path[0])
    C.memo["sl_walk_frames"] = arrive - fs                         # sl18 walks the same path
    me.turn(arrive, C.yaw("window_2"), ease=6)

    def at_kid(c, f):
        p = c.pos_at(f)
        return (p[0], p[1], F + 0.7)

    me.look_at(arrive - 4, at_kid(gary, throws), ease=6)          # his eyes on Gary before the first swing
    me.look_at(throws + SL08_LOOK_US, at_kid(lens_kid, throws + 20), ease=8)   # "throws US seeds": down at us
    me.nod(C.at(s, "says") + 1)                                    # "He SAYS ..."
    me.look_at(faster - 9, at_kid(gary, faster), ease=6)          # back to Gary for the second swing
    me.look_at(faster + SL08_LOOK_US, at_kid(lens_kid, f1), ease=8)   # and down at us again to the cut
    st.use(s, me)
    C.slot(s)
    C.ck.feed(me, gary, throws, camera=s)
    C.ck.feed(me, gary, faster, camera=s, seed=1)
    # Gary goes back to slab 1 after the second feed (behind the lens, unseen): where BORDER puts him for ga09
    home, yaw = C.border_spots(s, side="last")["gary"]
    g0 = gary.pos_at(faster + 2)
    back = gary.walk(faster + 2, [tuple(g0), home], speed=SL08_GARY_SPEED)
    gary.turn(back, yaw)
    _bob_between(me, f0, f1, [throws, faster], seed=1)            # his arms sway between the swings, as in the game
    C.cam(s, None, **dict(SL08_CAM, focus=me.head))
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def sl12_back(st, s, C, nar):
    """BEAT 12  "Then he was back. Smaller. Tan. He smelled amazing."   frames 781-870 (90 f, 3.75 s, the film's
    longest shot), sky under; the encoder dips to black ON 781 (out 4, hold 1, back 4: fading 777-780, black 781-782,
    up again by 786: the night between the poof and this morning). The music's next loop starts here (32.81 s).
    Words: Then 783, he 786, was 788, back 790, Smaller 807, Tan 825, He 843, smelled 845, amazing 851 (to about 862).
    The pause after it is 0.45 s.

    STORY: About 2.8 s. The next morning, the chicks' view from INSIDE the slot at its east end, low, in the slot's
    front half (beat 8's lens position: the glass's slot-side top bar then runs above his head), looking out and up
    through the glass and between the sign posts: Steve, at the chest set into the floor in front of the slot, opens
    its lid (12 frames) and takes out a cooked chicken (Cooker.take()); on 'Smaller. Tan.' it hangs in his right hand
    (a third-person player does not hold an item up), the tan drumstick sharp, lit orange, his face soft above it (rack
    focus from the glass to the drumstick). 'He smelled amazing': the chicks crowd the glass, soft at the frame's
    edges. The sign above the chest shows only its blank back from here. From inside the slot looking out, east (the
    chest end) is on the LEFT. Proved: out/test/chickenfarm_v_take.png.
    Cast: the farmer, the narrator, two yellow chicks. Effects: the chest's lid (take), cooked_chicken in the hanging
    right hand, rack focus from the glass to the drumstick.

    MUST BE SEEN, ON WHICH WORD (sharpened by the lead after the checks: the beat works only if the drumstick
    carries "Smaller. Tan."; over a fade from black "Then he was back" can otherwise read as the FARMER coming back)
      781-786         black (the dip), the picture back by 786: he is at the chest already
      "back" 790      the returned "Gary": the drumstick in his hanging hand in the middle of the frame, ABOVE the
                      caption band, sharp (the rack lands ON "back"), the lid rising low in the frame (the take's
                      swing in the black, 781; the lid 781-793) (the lead's checks pass: the frame used to sit on his
                      face to "back", the drumstick behind the caption word, the lid under the Reels text)
      by "Smaller" 807  the lid SHUT again (an open lid seen from the slot is a flat white slab at his feet, in the
                      caption band: the checks ray-cast it to cooker_chest_lid; keep it shut or out of the frame)
      "Smaller" 807 .. ~834   the drumstick in his hanging right hand is the SUBJECT: in the middle of the frame, sharp
                      (the rack landed ON "back"), lit orange, as big as the lens allows (about 16 % of the width at 35
                      mm); his face may stay in the frame above it (it is the same distance from the lens: no focus
                      separates them; frame or move to favour the drumstick)
      "amazing" 851   the chicks at the glass, soft at the frame's edges
    SHARED: PLACES "chest_stand" (facing the chest and the slot), the chest (C.ck.chest via C.slot). NEIGHBOURS:
      before, ga11_poof (the poof, then the dip); after, rm13_face (the room: he looks at the drumstick, lifts it on
      "face"; his yaw there is the chest stand's turned EAT_TURN west).
    RISKS: story 2 (the cooked chicken never lies at the chicks' feet: 'back' is the chest; fallback if this reads
      weakly: open on the drumstick in the open chest from above before he lifts it).
    MEASURED (the set builder: out/test/lavachicken_set_b12_take.png, _zones): the v_take camera, 24 mm f/4 from
      (-17.22, -17.58, F + 0.58) aimed at (-17.38, -20.6, F + 1.15): the drumstick in his hanging hand, his face x 54 /
      y 42, the ladder and the room's back wall behind him. Stone 0.96, shirt 175: ok.
    THE CHECKS (Dec 3, old stub at 24 mm): on "Smaller" the face was sharp and the drumstick a dark-brown lump 2.83
      blocks off at x 38 %, the lid still open (a white block at x 66 / y 68 %). Confirmed (the old 792 still).
    NOW: the take in the dip's black (C.ck.take ON 781, hold_at "back", close_at "back" + 2: the lid rises 781-793,
      the drumstick is in his hanging right hand ON "back", the lid is shut from 803, asserted before "Smaller"); 35 mm
      f/2 inside slab 4's front half (SL12_CAM_POS, 0.3 west of the set's b12, a slight drift); the aim is a keyed
      empty (its first stretch and the rack's landing are superseded: THE LEAD'S CHECKS PASS below): on his face
      to "back", tilting down to SL12_HAND_ABOVE over the drumstick, landing ON "Smaller" 807 with
      the rack (his head -> the hanging drumstick's point on 807, focus_land 807: a fixed point, so the focus holds
      still through the swings), then drifting down SL12_DRIFT_DOWN and west SL12_DRIFT_WEST to the cut. He looks up
      at the slot (at us) from 792; a use swing (fx.arm_swings) ON "Smaller" 807 and ON "Tan" 825: the hanging
      drumstick shows the lens only its shaded underside (a dark-brown disc), the swing turns its lit tan face and its
      pale bone past his face (SL12_SWINGS). From 835 (SL12_SNIFF_BEFORE before the second "He", 843) he lowers his
      eyes onto the drumstick hanging at his right side (SL12_LOOK_SNIFF), landing on "smelled" 845: his face to the
      lens, turned a little to his right (the frame's left) and down, through "He smelled amazing"; from "amazing" + 6
      (857, the word's tail; it is spoken to about 862) his body turns into rm13's EAT yaw and his head onto rm13's
      first look (SL12_LOOK_END = the room's DRUMSTICK) together, over 11 frames, done by 868: 868-870 hold his pose
      on 871 in rm13. The game's idle arm bob (_bob_between: the arms' sideways channel) sways his arms on the still
      stretches 790-806 and 834-870 and is back to the base on 870, as rm13's own bob starts from it. heroes: the
      drumstick (t["item"]) and the farmer. FALLBACK (story risk 2, kept): an insert of the drumstick in the open
      chest from above before he lifts it. A split at b12b ("Smaller", the checks' offer) is not possible: "Then he
      was back." alone is 781-804, 24 frames = 1.0 s, under MIN_SHOT.
    MEASURED (the final pass, Dec 3: out/test/lavachicken_sl_final_sl12_back_790.png, _807, _810, _828, _830, _850,
      _852, _866 (+_zones); probe; palette 810, 850): on "back" 790 the drumstick hangs in the caption band (a dark disc,
      y 62-70 %, under the zones' yellow tint) with the open lid's white edge under the frame's safe area (y 83-87 %),
      shut (0) from 803; on "Smaller" 807 it still hangs (x 20-40 / y 51-60 %, median RGB 60/37/18); the swing lifts it
      809-812 and 827-830: its lit face median RGB 140/92/61 (tan, the bone pale), beside and then in front of his
      face, motion-blurred at the top of the swing; palette 810 / 850: hero drumstick (x 34-52 / y 27-38 %; hanging on
      850, x 28-48 / y 51-58 %) and farmer (x 42-80 / y 25-43 %) 100 % inside, stone 0.94, shirt 175. The focus:
      2.80-2.81 from the lens on every frame from 807 to the cut (it followed the swinging item
      before: 2.68-3.05 within 3 frames, on "Smaller" and on "Tan"); his eyes 3.34 (soft, as the story asks), the
      drumstick sharp. His face 142 px, 4 degrees off the lens to 835; "He smelled amazing" (845-857): head 14 degrees
      to his right and 35 down (the pitch clamp), his gaze 26 degrees from the drumstick (it was 51, onto the empty
      floor at the frame's right), his face 23 degrees off the lens, eyes x 62 / y 35 %; the turn 857-868 (head and
      body together: at most 10 degrees a frame, 862-864; 12 when the head started 2 frames late), 49 degrees off the
      lens on 868-870 (three-quarter, both eyes and the beard show). Probe 870 | 871 (farmer_sl | farmer_rm): body yaw
      -154.2, head yaw -125.5 / pitch 35.0, arm_r (-18.0, 2.9, 0.0), arm_l (0.0, -2.9, 0.0) degrees on both: nothing
      moves at the cut. The arm bob: arm_r's sideways channel 2.9 -> 8.6 -> 2.9 degrees over 834-870. EARLIER (the
      review pass): his eyes on a point straight ahead in the EAT yaw turned his head to his LEFT, onto the floor at
      the frame's right, while the drumstick hung at the frame's left. NOT HAD: "the chicks crowd the glass, soft at
      the frame's edges" on "amazing": at 35 mm the frame is 32 degrees wide and a chick at the glass is 0.2 from the
      lens: it covers the whole frame or nothing (geo: the narrator at (-17.5, -17.22) projects behind the lens); no
      chick is in this shot's frame. NOT HAD: his face to the lens on the last 13 frames: rm13 opens on the room's
      DRUMSTICK, 0.5 west of the held item, and the cut must match (common_requests: one shared point (-17.75,
      -20.29, F + 0.88) for rm13 and SL12_LOOK_END; tested in memory: the head's swing then shrinks from 68 to 40
      degrees and his face ends 27 degrees off the lens, not 49).
    THE LEAD'S FINAL PASS (Dec 3; the motion review's last major, never re-reviewed: "Steve still looks away from the
      drumstick"): CONFIRMED by probe (Player.item_point / head matrix, scratch lc_eatprobe): on 845-857 his nose was
      29 degrees of yaw beside the drumstick: SL12_LOOK_SNIFF was the drumstick's point in the EAT pose, but here he
      still stands in the chest stand's yaw, where it hangs at (-17.09, -20.36, F + 0.89); and the request's shared
      point (-17.75, -20.29) is not the item's point either (it is (-17.36, -20.24, F + 0.88) on 870 / 871). NOW:
      SL12_LOOK_SNIFF = the real point at the chest stand's yaw, SL12_LOOK_END = lavachicken_common EAT_HOLD_LOOK
      (the real point in the EAT pose; rm13 opens on the same point: DRUMSTICK).
    MEASURED (the final pass; probe, stills out/test/lavachicken_lead_sl12_back_850 / _866 / _870 (+ _zones), 540x960
      / 16 spp): 845-857 his nose 0.0-0.4 degrees of yaw from the drumstick (15 degrees overall: the head's 35-degree
      pitch clamp, engine/characters HEAD_PITCH_MAX, leaves the eyes above it), his face 44 degrees off the lens (one
      eye, the beard and the hair, looking down at the drumstick at his right hip: it reads as sniffing it); the
      turn 857-868 is now 29 degrees of head yaw (it was 68), ending 23 degrees off the lens (both eyes and the beard,
      looking down at the drumstick in his hand) on 868-870; 870 | 871 the same head yaw (166.0) and pitch on both
      instances (no head jump at the cut).
    THE LEAD'S CHECKS PASS (Dec 3; the story check's major, confirmed on its strips and the old 790): on "Then he was
      back" (783-806) the aim sat on his face, so the drumstick hung at y 62-70 %, behind the caption word, and the
      opening lid lay under the Reels name / description (y 85-100 %): "he" read as the FARMER. NOW: the aim is a1 (the
      drumstick + SL12_HAND_ABOVE, SL12_AIM_X west) from the first frame, held to "Smaller", then the same drift to
      a2 (it now eases from rest on 807: frames 807-869 move a little; 870 is unchanged, so is the cut); the rack from
      his head to the drumstick lands on "back" 790 (SL12_RACK_ON; it starts in the dip, 781).
    MEASURED (the checks pass; stills out/test/lavachicken_lead_rackback_sl12_back_790 (+ _zones, the code's state)
      and lavachicken_lead2_sl12_back_806 (+ _zones), 540x960 / 16 spp; palette 790; previews 781-870 at 9 spp): on
      "back" 790 the drumstick x 33-55 / y 54-61 % (99 % inside the safe area, above the caption band), his bearded face
      x 52-78 / y 27-45 % (100 % inside), the lid with its pale latch at y 72-80 %, shut from 803; the drumstick's edges
      30 % sharper than with the rack landing on "Smaller" (his face the same); stone 0.93, planks s 0.61, shirt 175.
    THE FINAL QC (Dec 4, the lead; the viewer QC's minor, confirmed on the delivered mp4 and the final PNGs with the
      item's projected silhouette as the mask): hanging (790-808, 814-826, 832-857) the cooked chicken showed the
      lens its shaded underside, median RGB 53-60/32-36/19-20, luminance 36-40 on every frame (the texture averages
      123; his lit forearm about 80, his face 73): a dark-brown disc, read as a steak, under the captions "Smaller"
      and "Tan"; only the use swings' tops (810-812, 828-830, motion-blurred) showed it tan. Rejected: rolling the
      hand (arm_r -18 degrees is the game's held-item pose and the probe's match across 870 | 871) and holding the
      swing's top (the game has no such hold; at 812 / 830 the item covers his beard).
    NOW: SL12_DRUM_FILL, C.fill "sl_drum": a shadowless point light LINKED to the held item only (_light_only: Blender
      light linking, receiver collection sl12_drum_lit = farmer_sl_cooked_chicken_r), 1.0 block off the hanging
      item along the bisector of its seen faces' normal (66 degrees down) and the lens direction, 150 W, on from
      "back" (790, the item in his hand) and eased to 0 over his turn (857-867, smoothstep), hidden from 868. The
      chest lock on "back" (the viewer QC's other minor, 786-797, 0.5 % of the frame) is KEPT: it is the lid rising
      that this shot must show on "back" (where Gary came back from); the cheap lever (SL12_CLOSE_AFTER -4) only
      makes the lid flap shut 786-791, and with the drumstick now tan it, not the lock, is the subject on "back".
    MEASURED (the final frames, 540x960 / 16 spp, re-rendered 790-867 only: 781-789 and 868-870 kept their
      fingerprints): the item's median 109-116/65-67/37-40, luminance 72.6-73.9 on every hanging frame 790-857 (tan
      with the pale bone, beside his forearm, not brighter than his face); the swings' lit face 115 / 106 (810 /
      812; was 104 / 89), under the texture's 123; the ease 860 70.8, 864 55.4, 866 47.3, 867 44.5, 868-870 43.5
      as before, so rm13's edge-on item on 871 does not jump; light-linking test (821, 0 vs 160 W): mean abs
      difference outside the item 0.02 / 255 (his arm, shirt, face and the stone untouched). The new mp4 at
      360x640: frame-to-frame difference 851-870 1.1-2.1 (no pop), the cut 871 23.7.
    """
    f0, f1 = s.frame_start, s.frame_end
    back, smaller, amazing = C.at(s, "back"), C.at(s, "Smaller"), C.at(s, "amazing")
    me = C.actor("farmer", "sl")
    kids = C.home(s, "sl", who=("y1", "me"), y1=("cooker_chick_3_front", LC.TO_ROOM + 0.3),
                  me=("cooker_chick_4_back", LC.TO_ROOM - 0.2))
    C.put(me, f0, "chest_stand")
    me.look_at(f0, (-17.5, -20.0, F - 0.2), ease=0)                 # down at the chest he opens
    # the swing in the dip's black (the shot's first frame): the lid rises over 12 frames, the drumstick is in his
    # hanging right hand ON "back" and the lid is SHUT again by "Smaller" (an open lid seen from the slot is a white
    # slab: the checks measured it on the old stub, whose lid was still open on "Smaller")
    t = C.ck.take(me, f0 + SL12_TAKE_AT, hold_at=back, close_at=back + SL12_CLOSE_AFTER)
    assert t["shut"] <= smaller, (t, smaller)
    me.look_at(back + 2, SL12_LOOK_US, ease=8)                     # he looks up at the slot: at us
    # "Smaller." "Tan.": a use swing on each word turns the drumstick's lit tan face and its bone to the lens
    swings = [C.at(s, w) for w in SL12_SWINGS]
    fx.arm_swings(me, swings)
    # "HE smelled amazing" (843; the first "he" is 786): he lowers his eyes to the drumstick in his hands, his face
    # to the lens; after the word he turns his body into rm13's EAT yaw and his head onto rm13's first look
    # (SL12_LOOK_END): the cut to rm13 then changes nothing in his pose
    he = C.at(s, "He", 1)
    me.look_at(he - SL12_SNIFF_BEFORE, SL12_LOOK_SNIFF, ease=10)
    eat_yaw = C.yaw(LC.EAT["place"]) + LC.EAT["turn"]
    turn = amazing + SL12_TURN_AFTER
    me.turn(turn, eat_yaw, ease=SL12_TURN_FRAMES)
    # keyed after the turn (look_at keys the head relative to the body yaw at its end frame): on the cut his head is
    # on SL12_LOOK_END in the EAT yaw, exactly as rm13's look_at(f0, ..., ease=0) puts it on 871. Head and body start
    # together and end together (the second review: the head starting 2 frames late swung about 12 degrees a frame)
    me.look_at(turn, SL12_LOOK_END, ease=SL12_TURN_FRAMES)
    _bob_between(me, f0, f1, [f0 + SL12_TAKE_AT] + swings, seed=1)   # back to the base on 870 = rm13's 871
    st.use(s, me)
    C.slot(s)
    hand = tuple(me.item_point("right", smaller))
    # the aim: just above the drumstick in his hanging hand from the first frame ("Then he was back": the returned
    # Gary in the middle of the frame, above the caption band, his face above it, the opening lid low in the frame),
    # held to "Smaller"; then a slow drift down onto the drumstick to the cut
    a1 = (hand[0] + SL12_AIM_X, hand[1], hand[2] + SL12_HAND_ABOVE)
    a2 = (a1[0] - SL12_DRIFT_WEST, a1[1], a1[2] - SL12_DRIFT_DOWN)
    aim = _keyed_empty(s, "aim", [(f0, a1), (smaller, a1), (f1 + 1, a2)])
    C.cam(s, None, **dict(SL12_CAM_POS, target=aim, focus=me.head, focus1=hand, focus_land=C.at(s, SL12_RACK_ON),
                          rack_s=0.4, lens=SL12_LENS, fstop=2.0), ease="linear")
    st.hero(s, "drumstick", t["item"])
    st.hero(s, "farmer", me)
    # the drumstick's own fill (the final QC; SL12_DRUM_FILL): lighting the held item only, on from "back" (the item
    # in his hand; before it the light would light nothing) and eased off over the turn into rm13's pose, hidden from
    # the turn's end 868 (rm13 opens on the same item edge-on and unlit: no jump at the cut)
    done = turn + SL12_TURN_FRAMES
    fill = C.fill("sl_drum", [(t["hold"], done - 1)], **SL12_DRUM_FILL)
    _light_only(fill, [t["item"]], "sl12_drum_lit")
    st.key(fill.data, "energy", t["hold"], SL12_DRUM_FILL["watts"])
    for f in range(turn, done):
        k = (f - turn + 1) / float(SL12_TURN_FRAMES + 1)
        st.key(fill.data, "energy", f, SL12_DRUM_FILL["watts"] * (1.0 - k * k * (3.0 - 2.0 * k)))
    C.lights(s, "under")


def sl14_hug(st, s, C, nar):
    """BEAT 14  "I think that's a hug."   frames 948-979 (32 f, 1.33 s), sky under. In the middle of THE EATING: it
    started ON "face" (930, rm13); crumbs every 4 ticks (about 4.8 frames) fall through this shot (from 946); the last
    bite (16 crumbs) at 968, 6 frames after "hug" begins (962); the hand empty from 969. The crumbs are world particles
    emitted ONCE (C.eat, by rm13): they cross the cuts rm13 | sl14 | rm15 (films/lavachicken.py NO_TIME_JUMP).
    Words: I 950, think 952, that's 956, a 961, hug 962 (to about 968). The pause after it is 0.5 s.

    STORY: About 1.8 s. Tighter, from the narrator's side: back inside the slot at its east end (beat 12's position,
    35-40 mm), over the soft yellow narrator in the lower middle of the frame (y 45-60 %, its back to the lens, looking
    up; not at the bottom edge, which the Reels name and description cover), up through the glass at his bearded face
    with the drumstick at his mouth in the upper half, eating: the crumbs fall every 4 ticks from the cut on, and the
    last bite (16 crumbs) lands about 1.2 s into this shot, on or just after 'hug'. Hold.
    Cast: the farmer, the narrator. Effects: eating continues, crumbs, the foreground narrator out of focus.

    MUST BE SEEN, ON WHICH WORD
      frame 948       he is eating (the hand at his mouth, the bob in phase with rm13: C.eat does it), crumbs falling
      "hug" 962 .. 968   the last bite: 16 crumbs, then his hand empty (969)
    SHARED: EAT (C.eat_pose(farmer, f0): the chest stand turned EAT_TURN west, his head on EAT_LOOK until the last bite;
      C.eat(farmer, s) keys the gesture in phase; the drumstick in his hand from f0: farmer.hold("cooked_chicken",
      frame=f0)). NEIGHBOURS: before, rm13_face (the room: the eating starts on "face"); after, rm15_inside (the room,
      on rm13's axis: his hand empty, the tilt to his stomach).
    FIXED BY THE LEAD (Dec 3, the checks): C.eat's mid-bite keying (_eat_from) used to drop the arm from the mouth to
      the side in ONE frame, 3 frames after "hug" and 3 before the last bite. Now its rise is pre-rolled in the 4
      hidden frames before the cut (farmer_sl is not in rm13) and its return eases over 4 frames like rm13's: probed,
      farmer_sl's arm equals farmer_rm's on every frame from 948 to the end (0.0000 rad difference); the hand came
      down 965-968 and was empty from 969 (since the preview review: at the mouth to 969, down empty 969-973).
    THE LEAD'S STUB STILL (out/test/lavachicken_scout_sl14_hug_955.png, EAT pose): the narrator a big soft yellow
      block over the left third (0.78 from the lens), the farmer at x 60-75 %, his face 25 degrees off the lens (geo),
      the drumstick at his mouth, crumbs falling; his head is small and near the top under the lava's edge: the
      director's framing.
    MEASURED / FALLBACK CHOSEN (the set builder: out/test/lavachicken_set_b14_eat.png, _zones): the story's picture
      (the narrator in the lower middle, his face above) cannot be had: from inside the slot the lava's front edge
      (z -3.0 at y -18) and the chick's head (top z -3.125, 0.4-0.8 from the lens) leave a window of about 4 degrees
      between them for his face; with the chick between lens and face it covers the face. The set's b14: 35 mm f/2.8
      inside the slot's BACK half at the east end, lens 0.1 above the slab: he eats at x 50 / y 46 under the lava edge
      (his face 24 % of the width), the narrator a soft yellow block in the LEFT third. (The set's still had him at
      the chest stand's yaw; the film's EAT pose turns him EAT_TURN west: re-check his face from here.)
    NOW: 45 mm f/2.8 inside slab 3's BACK half, WEST of his face line (SL14_CAM; a slow push 0.06 toward the glass);
      the farmer in the EAT pose (C.eat_pose), the drumstick in his hand from 948, C.eat (in phase with rm13: the bob,
      the crumbs, the last bite 968, the hand empty from 969); the narrator a soft yellow block at the glass on the
      LEFT (SL14_ME, 0.5-0.7 from the lens), its back to the lens, turned to him.
    MEASURED (45 mm: out/test/lavachicken_sl_final_sl14_hug_958.png, _972 (+_zones); geo; palette 962; every preview
      frame 948-979 cropped to his face): his face 157-160 px (geo) at x 32-64 / y 36-54 %, 6 degrees off the lens;
      palette 962: hero farmer x 33-63 / y 36-46 % (100 % inside), stone 0.94, shirt 175, trousers 50, planks 0.57;
      the lava's warm edge and the glass's bar at the top; the narrator a soft yellow block at the left, x 0-18 % (it
      reads as the chick in front of the lens, out of focus). HIS FACE, frame by frame (game-true, and less than the
      client's list asks): 948-965 the eat pose's raised right arm and the drumstick cover the frame-left half of his
      face (his hair, his left eye, the beard's edge and the tan drumstick read); 966-968 the hand comes down: both
      eyes and the beard, the last bite at his mouth; 969-977 the last bite's 16 crumbs, spawned 0.6 in front of his
      eyes along a look 6 degrees off this lens, rise and fall between the lens and his face: they hide the beard and
      the mouth on 969-977 and both eyes on 973-975 (the eyes show on 969-972 and 976-977); 978-979 his whole bearded
      face is clear. Only a shared change gives more face here (EAT_LOOK turned about 20 degrees off the slot lens:
      the drumstick and the crumbs then pass beside his face; rm13 and rm15 would need re-checking); no camera of this
      file does (the second review: 0.35 further west a sign post crosses his head and the narrator leaves the frame;
      f/1.6 leaves the crumbs opaque). EARLIER at 35 mm: his face 124 px at x 36-61 / y 39-53 %, 6 degrees off the
      lens (from the set's east-end lens it was 25 degrees, with the drumstick across the middle of his face and the
      narrator over half the frame); the narrator x 0-22 %, soft. The cuts rm13 | sl14 | rm15: body yaw -154.2, head
      yaw -156.0 / pitch 7.6 degrees on 947 | 948 and 979 | 980 (both instances; probed again in the final pass).
    THE LEAD'S DECISION (final pass, Dec 3; the open issue "EAT_LOOK turned off the slot lens?"): decided on stills,
      KEPT. The drumstick at his mouth is 0.43 in front of his eyes within 14 degrees of his look (probe), so from any
      lens near his look it lies across his face. Tested: EAT_LOOK turned 20 degrees west (toward the room lenses),
      out/test/lavachicken_lead_eatW_sl14_hug_958 / _972 / _rm13_face_940 against lavachicken_sl_final_sl14_hug_958 /
      _972 and lavachicken_rm_rm13_face_942: on 958 the drumstick moves to the middle of his face (no more face), on
      972 the last bite's crumbs drift a little more to the frame's right (a little more beard), and rm13's eating
      frames lose his eye behind the drumstick. Turning east would put rm13 / rm15 in profile. The "hug" is the
      drumstick pressed to his face; he is read as Steve by rm13's frontal face right before (881-924: 25 degrees off
      its lens since the final pass) and rm15's right after.
    THE PREVIEW REVIEW (Dec 3, truth minor, confirmed on the preview's 960-973): the arm swung down 965-968 still
      holding the WHOLE drumstick (players' default ends the eat pose at f0 + 38 - 4 = 964), it sat at his hip on
      967-968 and vanished on 969 while the last bite's 16 crumbs burst at his empty mouth. The game uses the item
      up at the mouth: the last-bite particles and the stack shrink on the same tick, and only the empty hand comes
      down. NOW (lavachicken_common C.eat / _eat_arm): the hand stays at the mouth to `empty` (969: the drumstick
      gone and the 16 crumbs there on the same frame) and the EMPTY hand comes down 969-973; the bob is the same
      function of the frame as players' (span 38), so rm13 (to 947) is unchanged. MEASURED (stills
      out/test/lavachicken_review_fix_sl14_hug_966 / _969 / _972, 540x960 / 16 spp): 966 the drumstick at his mouth;
      969 the hand at his mouth, empty, the crumbs bursting; 972 the empty hand coming down, the crumbs falling;
      palette 969: hero farmer x 34-63 / y 36-50 %, 100 % inside, stone 0.93, shirt 174, trousers 45. The cost: the
      3 frames 966-968 that showed both eyes and the beard while the full hand came down now keep the raised arm
      and the drumstick across the frame-left half of his face (one eye, the hair, the beard's edge); 969-977 as
      measured above (the crumbs), 978-979 his whole face; the arm is at rest from 974, as rm15's on 980.
    """
    f0 = s.frame_start
    me = C.actor("farmer", "sl")
    C.eat_pose(me, f0)
    me.hold("cooked_chicken", frame=f0)
    C.eat(me, s)
    kid = C.home(s, "sl", who=("me",), me=(SL14_ME, LC.yaw_to(SL14_ME, C.P(LC.EAT["place"]))))["me"]
    st.use(s, me)
    C.slot(s)
    C.cam(s, None, **dict(SL14_CAM, focus=me.head))
    st.hero(s, "farmer", me)
    C.lights(s, "under")


def sl18_eating(st, s, C, nar):
    """BEAT 18  "I've been eating all my seeds."   frames 1141-1176 (36 f, 1.50 s), sky under.
    Words: I've 1143, been 1144, eating 1147, all 1153, my 1157, seeds 1160 (to about 1169). The pause after it is
    0.4 s.

    STORY: About 1.8 s. Back in the slot, from the end wall's column at chick height (cooker_end cutaway, 50-60 mm): the
    narrator in the foreground at the back of slab 3, its back half to the lens, now the chick at the back where the
    farmer's hand reaches; beyond it, through the glass on the left of the frame, Steve's hand with seeds swings down
    past the sign posts, out of focus. It is the narrator's turn to be fed: most of its green sparkles vanish into the
    ceiling, and the lower tip of a glint may show under it for a few frames (about 3 in 10 do; the game shows that
    too: keep it). (No sunrise between beats 17 and 18: risk 7.)
    Cast: the narrator, the farmer (his hand, the seeds). Effects: wheat seeds held, arm swing, the narrator fed.

    MUST BE SEEN, ON WHICH WORD
      frame 1141      the narrator at the back of slab 3, already moving (a slow push; the chick turning a little)
      "eating" 1147   the swing with the seeds past the sign posts (soft), the narrator fed (feed)
      "seeds" 1160    sparkle tips may show under the ceiling over it
    SHARED: PLACES "window_2" (the farmer; slab 3 is in reach). NEIGHBOURS: before, rm17_sign (the insert, the room);
      after, sl19_tall (the same column: the gap over its back).
    RISKS: story 1 (sparkles), 7 (no sunrise).
    MEASURED (the set builder: out/test/lavachicken_set_b18_seeds.png, _zones): PARTLY: 20 mm from the end column, the
      narrator on slab 3 at x 78 / y 48 with its back half to the lens; the farmer's arm and seeds soft at the left edge
      (his hand at x 6 %, outside the safe area). A 50-60 mm lens cannot hold the window from the end column (the
      window is 30-40 degrees off the slot's axis there). The director decides: the story's 50-60 mm with only the
      narrator and the sparkle (the hand off frame), or this 20 mm with the hand at the edge.
    NOW: 18 mm f/2.8 from inside the end wall's column's BACK half (SL18_CAM: 0.33 north of the set's b18, a slow push
      0.07; the review's test position, aimed 1.2 degrees further north): the
      narrator on slab 3 (SL18_ME, on its middle) placed turned toward the lens, turning to the farmer from 1142
      (TemptGoal: seeds), fed ON "eating" 1147 (C.ck.feed from window_2: the swing; the sparkles from 1148, most of
      them inside the lava), turning back to sl19's yaw from "seeds" + 3 (done by 1173: the cut to sl19 matches); the
      farmer pre-rolled down sl08's path (farmer_sl is not in rm17), at window_2 by "eating" - 4, at the left edge,
      his eyes on the narrator: from here his head is above the lava's edge and his body, arm and the seeds in his
      hand show (the story's "Steve's hand with seeds"). The seeds leave his hand IN THE FEED SWING since the last
      pass (on "eating" + 2, 1149: see THE LAST PASS; until then ON "seeds" + 3, 1163, a pop on the word). The arm
      bob on the still stretch after the swing.
    MEASURED (the review pass: out/test/lavachicken_sl_final_sl18_eating_1151.png, _1162 (+_zones); geo; palette
      1153): the narrator 75 px, sharp; palette 1153: hero me x 62-80 / y 46-54 % (100 % inside), stone 0.97, shirt
      174, trousers 57; the farmer's head behind the lava's edge (geo: blocked by the lava), his arm and hand x 0-25 %
      on the swing (1151), the green seeds in his hand at x 5-20 / y 46-50 % on 1162; a sparkle's tip under the
      ceiling at x 83 %. EARLIER (the set's b18 position): the farmer's head x -15..17 % (his eyes on the left edge,
      a face sliced by the frame), the seeds of the swing x 3-16 %. At 20 mm the narrator and his hand are 41 degrees
      apart from this column: the narrator at x 78 % with its body past 82 % (the stub); the story's 50-60 mm cannot
      hold the hand at all.
    THE LEAD'S CHECKS PASS (Dec 3; the story check's minor, confirmed on the 360x640 strip of 1143-1163): his arm and
      the green seeds sat at x 0-15 %, partly in the side crop, the only feeding cue a sparkle tip. NOW: SL18_CAM at 15
      mm (was 18) aimed 4 degrees further toward the farmer (a pan alone pushes the narrator past x 82 %).
    MEASURED (the checks pass; stills out/test/lavachicken_lead2_sl18_eating_1151 / _1162 (+ _zones), 540x960 / 16 spp,
      against the old camera's _sl18cur_ 1151; palette 1141, 1147, 1153, 1160, 1176; previews 1141-1176 at 9 spp): his
      arm on the swing x 11-35 % (1151), the green seeds in his hand x 20-30 / y 46-50 % (1162), the narrator x 65-81 /
      y 46-54 %, 100 % inside the safe area on every checked frame, a little smaller (about 11 %); stone 0.97, trousers
      61.
    THE PREVIEW REVIEW (Dec 3; viewer major + truth minor, confirmed on the preview's 1141-1176): standing at the
      glass, his head was behind the lava's front edge on EVERY frame (geo 1158: his eyes blocked by
      cooker_lava_still_12, 1.09 from the lens): a headless Steve for 1.5 s just before the punchline, read as his
      head in the lava (ga11's death image). From this column at chick height no standing place both shows his eyes
      and lets him feed (0.35 further back still only a sliver; 0.9 back puts his face at the frame's left edge).
    NOW: HE CROUCHES (Player.sneak) from the shot's first frame to its end (the last 2 frames of his walk: shift
      pressed as he arrives) and feeds crouched: Animal.mobInteract has no sneak test, but the pick ray from the
      crouched eye must clear the glass top (the glass is a full block, z -4..-3; fluids do not stop a pick, so the
      ray passes through the lava's front cell). Crouched at window_2 (y -19.4) with the narrator on slab 3's
      middle the ray stopped at the glass (strict build: "the pick ray stops at the block (-19, -19, -4)"): the
      crouched eye is only 0.24 above the glass top. So the farmer stops FLUSH against the glass (SL18_WIN_IN 0.1:
      his box's edge on the glass face, where the game's collision leaves a player who walks into it) and the
      narrator sits 0.1 behind slab 3's middle (SL18_ME y -17.38, sl19 too); SL18_CAM aimed 4 degrees back toward the
      narrator (target (-18.87, -18.04)) and SL19_CAM moved 0.1 north with it.
    MEASURED (probe of the built scene: the reach on 1147 ok, 1.83 from his eye, the ray to the chick's far top
      corner clears the glass top by 1.2 cm from the engine's crouched eye (F + 1.24) and 2.3 cm from the game's
      1.27; on the middle it was blocked; geo 1141-1176: his eyes x 20 / y 43.5 %, face 77-79 px, 32-36 degrees off
      the lens, blocked None on every checked frame; the narrator x 62-81.5 / y 46-54 %; stills
      out/test/lavachicken_review_fix_sl18_eating_1147 / _1151 / _1162 (+ _zones), 540x960 / 16 spp: his bearded face
      peers into the slot at the narrator under the lava's edge, the seeds in his hand (1147, 1162), the swing reaches
      toward the glass (1151); palette 1151 / 1162: hero me x 65-80 / y 46-54 %, 100 % inside, stone 0.97, shirt 174,
      trousers 47-49): Steve reads, beard and all, on every frame. Both strict builds pass the reach check.
    THE LAST PASS (Dec 3; the second preview review's three minors, each confirmed on the preview's frames):
      (1) the cut-away end column's black gap in the lower-left corner on 1141-1146 (pixels of luma < 25 in x < 120 /
      y > 540 of 360x640: 2196 / 1436 / 843 / 427 / 159 / 23); (2) the seeds popped out of his hand and his arm
      dropped the item pose in one frame on 1162 | 1163, right on "seeds"; (3) sign 3's post (-18.5, -18.5) stands on
      his far eye for the whole shot (geo: the post x 25.4-32.3 % against his head x 10.7-31.4 %, 2.0 from the lens,
      his head 3.0).
    NOW: (1) SL18_CAM's push starts 0.025 further west (pos x -16.885; pos1, target, 15 mm f/2.8 unchanged: a 0.045
      push); (2) the seeds are in his hand until "eating" + SL18_SEEDS_UNTIL (2): the last seed is used on the feed,
      the empty hand and the arm's drop fall inside the swing's blur (1148-1155), and with nothing held TemptGoal
      ends, so the narrator's turn back after "seeds" is the game's too; (3) NOT FIXED, accepted: the review's "stand
      him 0.25 further east" breaks the game's reach (the strict build: the pick ray from the crouched eye stops at
      the glass block / sign 3's outline, which a sign has for picking although it has no collision) and only moves
      his head 4 % left (0.4 east: the head at the frame's left edge, x 0-24 %, and still no reach); moving the lens
      0.45 toward the glass leaves the post on his head's edge (gap -1 to -2.5 %) with his head at x 0-26 %, half in
      the side crop. His near eye, nose and beard read on every frame; the post covers the far quarter of his head.
    MEASURED (the last pass; previews 1141-1176 re-rendered at 360x640 / 8 spp; stills out/test/lavachicken_review_
      fix_sl18_eating_1141 / _1147 / _1149 / _1151 / _1162 (+ _zones for 1141, 1147, 1151, 1162), 540x960 / 16 spp;
      probe of the built scene): the corner's dark pixels 0 on every frame 1141-1149 (the preview); the seeds in his
      hand on 1141-1148 (green, smeared by the swing on 1148), gone from 1149 inside the swing, his arm hanging from
      1155; reach on 1147 ok, 1.83 from his eye, clear; geo 1141-1176: his eyes x 20 / y 43.5 %, head x 10.3-31.5 %,
      blocked None; the narrator x 61.9-81.7 %; palette 1141 / 1162: hero me x 65-81 / y 46-53 %, 100 % inside the
      safe area, stone 0.97, trousers min channel 22 / 49.
    THE FINAL QC (Dec 4, the lead): (1) the viewer QC's "the narrator shows its back on 'all my seeds'" (severity none)
      KEPT: its eye is hidden on about 1149-1168, but its beak stub shows at its left edge toward the farmer on every
      frame, it is the story's "back half to the lens" and the game's TemptGoal (it looks at the seeds), and a turn
      toward the farmer can only take it further from the lens (it starts about 50 degrees off it, the farmer is
      about 109). (2) The feed's sparkles still show their tips under the ceiling here (1172-1176, about x 62 / y 45 %,
      as the story asks) and now END at the cut: sl19 calls C.time_jump (see sl19's THE FINAL QC). This shot's frames
      are unchanged.
    """
    f0, f1 = s.frame_start, s.frame_end
    eating, seeds = C.at(s, "eating"), C.at(s, "seeds")
    # the narrator: on slab 3, at first turned toward the end column, turning to the farmer from the first frame
    # (TemptGoal: a chicken looks at a player holding seeds), fed on "eating", back to sl19's yaw after "seeds"
    kid = C.home(s, "sl", who=("me",), me=(SL18_ME, SL19_YAW + 0.35))["me"]
    win = C.P("window_2")
    win = (win[0], win[1] + SL18_WIN_IN, win[2])     # flush against the glass (window_2 faces north: +y is the glass)
    kid.face(f0 + 1, (win[0], win[1], F + 0.5), ease=12)
    kid.turn(seeds + SL18_TURN_AFTER, SL19_YAW, ease=10)
    # the farmer: pre-rolled (farmer_sl is not in rm17) down sl08's path from the ladder to window_2, arriving just
    # before "eating", the seeds in his right hand, his eyes on the narrator; the feed swing ON "eating"
    me = C.actor("farmer", "sl")
    path = list(C.v.paths["lc_ladder_to_window"])
    fs = eating - SL18_ARRIVE_BEFORE - C.memo.get("sl_walk_frames", 27)
    me.place(fs, path[0], LC.yaw_to(path[0], path[1]))
    # the seeds leave his hand in the feed swing (the last seed is used on the chick, as the game's stack runs out:
    # the empty hand and the arm's drop from the item pose fall inside the swing's blur); a chicken's TemptGoal ends
    # with them, so the narrator may turn away after "seeds" (it had held them to "seeds" + 3: a pop on the word)
    animals.hand_item(me, "wheat_seeds", fs, eating + SL18_SEEDS_UNTIL)
    arrive = me.walk(fs, path + [win])
    me.turn(arrive, C.yaw("window_2"), ease=6)
    # he CROUCHES at the glass (Player.sneak) from the shot's first frame, the last two frames of his walk (shift
    # pressed as he arrives: the game's walk speed decays over a few ticks), to its end: standing, his head is behind
    # the lava's front edge from this column (the preview review: a headless Steve for the whole shot); crouched his
    # eyes and beard are under it and he peers into the slot at the chick. Feeding works crouched (Animal.mobInteract
    # has no sneak test; the reach is checked from the crouched eye).
    me.sneak(f0)
    me.sneak(f1 + 1, False)
    me.look_at(arrive - 6, (SL18_ME[0], SL18_ME[1], F + 0.7), ease=6)
    st.use(s, me)
    C.slot(s)
    C.ck.feed(me, kid, eating, camera=s)
    _bob_between(me, f0, f1, [eating], seed=2)
    C.cam(s, None, **dict(SL18_CAM, focus=kid.head))
    st.hero(s, "me", kid)
    C.lights(s, "under")


def sl19_tall(st, s, C, nar):
    """BEAT 19  "I'm almost tall enough now."   frames 1177-1223 (47 f, 1.96 s), sky under.
    Words: I'm 1179, almost 1182, tall 1188, enough 1194, now 1198 (to about 1205). The pause after it is 0.9 s (before
    the last line; the music drains through it and is gone at the cut).

    STORY: About 1.7 s. Inside the slot, from the end wall's column at chick height along the slot (cooker_end, 50 mm
    f/2.8): the narrator on slab 3 in near-profile, turned 20-30 degrees toward the lens (in a strict profile its
    zero-depth leg planes are edge-on and it floats, and its eye is a blank cheek), the lava's orange underside
    directly over its back, a sliver (two of the game's pixels) above it, no glass in between. The gap is the subject:
    chick and ceiling fill the middle band (y 40-55 %). Proved: out/test/chickenfarm_v_profile.png.
    Cast: the narrator. Effects: the end column cutaway, 50 mm, the chick turned 20-30 degrees to the lens, the gap.

    MUST BE SEEN, ON WHICH WORD
      "tall" 1188 .. "now" 1198   the sliver between its back and the lava's underside, sharp, in the middle band
    SHARED: none. NEIGHBOURS: before, sl18_eating (the same column); after, nu20_tomorrow (the close-up from the room
      through slab 4's glass: the last shot).
    MEASURED (the set builder: out/test/lavachicken_set_b19_profile.png, _zones): the narrator turned 25 degrees to the
      lens at x 50 / y 49, the underside right over its back. Stone 0.97: ok.
    NOW: 50 mm f/2.8 from inside the end wall's column at F + 0.95, BETWEEN the chick's top (F + 0.875) and the lava
      (F + 1.0) (SL19_CAM; the set's b19 is at F + 0.74, under the chick's top, where its head seems to touch the far
      ceiling line and the gap does not show), aimed at F + 0.70 (the chick at y 35-58 %, the gap at about y 28-35 %),
      a slow LINEAR push (0.2: it creeps to the cut) and a 0.002 handheld; the narrator where sl18 left it (SL18_ME,
      SL19_YAW: turned 25 degrees from the room toward the lens), turning SL19_TURN (12 degrees) more toward the lens
      ON "now" 1198 (life in the last second; into nu20's frontal close-up). sl18's feed sparkles end at the cut
      (C.time_jump on the first frame: THE FINAL QC below; until then their tips showed under the lava to 1199).
    MEASURED (the review pass: out/test/lavachicken_sl_final_sl19_tall_1192.png, _1215 (+_zones); geo; palette 1192):
      the chick 177 px on 1177 growing to 199 px on 1223 (geo; it was 116 -> 120 px, still from 1200), x 17-68 % ->
      12-71 %, y 36-57 % -> 34-59 %, 67 degrees off the lens, 55 after the turn on "now"; the gap between its head and
      the lava at about y 28-35 %, the far end dark grey in it; palette 1192: hero me x 20-69 / y 36-57 % (100 %
      inside, was 75 %), stone 0.97; its legs in the caption band, its body above it. EARLIER (aimed at F + 0.82,
      _1179): the narrator x
      17-69 / y 45-67 %, its eye x 38 / y 55 %, 67 degrees off the lens (its eye and beak to it); between its head (y
      44 %) and the lava's underside (y 37 %) the far end of the slot shows as a dark grey band: the gap, sharp at 1.84
      (the focus); palette 1192: stone 0.97, hero 75 % inside (its feet under the caption band).
    THE PREVIEW REVIEW (Dec 3; sl18's crouched feed): the narrator sits 0.1 further back on slab 3 (SL18_ME y -17.38)
      and SL19_CAM moved 0.1 north with it (pos y -17.37, target -17.35): the same picture of the chick. MEASURED
      (geo 1177 / 1192 / 1223: the chick 177 / 184 / 199 px, x 17-68 / 16-69 / 12-71 %, 67 / 67 / 55 degrees off the
      lens, as before; still out/test/lavachicken_review_fix_sl19_tall_1192.png (+ _zones); palette 1192: hero me x
      20-69 / y 36-57 %, 100 % inside, stone 0.97).
    THE FINAL QC (Dec 4, the lead; the viewer QC's minor, confirmed on the delivered frames): the last sparkle of
      sl18's feed (sl18 -> sl19 is no change of sequence, so the film's own time jump did not end it) showed at this
      50 mm as a flat, opaque two-tone green block at the lava's lower edge, left of the chick: x 6-19 / y 27-33 % on
      1177 (a T top: a sliver of the glint's 3-texel row over its 1-texel stem), drifting to x 6-10 / y 27-29 % by
      1199, 23 frames (green pixels G > R + 40, G > B + 20 at 540x960: 1669 on 1177 .. 530 on 1199, 0 from 1200).
    NOW: C.time_jump(s.frame_start) first (fx.stop_particles: every particle still in the air ends ON 1177); this
      shot makes no particles of its own; sl18's small tips (1172-1176) are untouched.
    MEASURED (the final frames: render.py re-rendered 1177-1223 only, the sparkles hidden inside the lava after 1199
      changed those fingerprints too): green pixels 0 on every frame 1177-1223 (PNGs and the new mp4 at 360x640);
      sl18's 1170-1176 unchanged (146-372).
    """
    # sl18's feed sparkles end at the cut (the final QC: at 50 mm the last one's stub under the lava read as a flat
    # green block at x 6-19 / y 27-33 %, 1177-1199); sl19 makes no particles of its own
    C.time_jump(s.frame_start)
    kid = C.home(s, "sl", who=("me",), me=(SL18_ME, SL19_YAW))["me"]   # where and how sl18 left it
    kid.turn(C.at(s, "now"), SL19_YAW + SL19_TURN, ease=10)           # "now": a little more toward us
    C.slot(s)
    C.cam(s, None, **dict(SL19_CAM, focus=kid.head), handheld=0.002, ease="linear")
    st.hero(s, "me", kid)
    C.lights(s, "under")
