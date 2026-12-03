"""Lava Chicken: everything the film (films/lavachicken.py) and its five sequence files share.

    films/lavachicken.py          the narration, the music, the skies, the shot plan, build()       (lead director)
    films/lavachicken_common.py   THIS FILE: the set, the places, the cameras, the cast, the light, the helpers, the
                                  sequence contract
    films/lavachicken_set.py      the set (the barn, the earth, the basement room, engine/chickenfarm.py's machine;
                                  its CAMERAS per beat are the scouted starting points of the stubs)
    films/lavachicken_farm.py     fa01 fa02_barn fa02_farmer fa03 fa04 fa05   the farm at dawn, the barn, the crane
                                  down through the ground (dawn -> under), the coop, the tube      (one director each)
    films/lavachicken_nursery.py  nu05_pop nu05_me nu06 nu20    the slot from the ROOM through the glass, east half:
                                  the egg, the newborn, the nursery whole, the last close-up
    films/lavachicken_gary.py     ga09 ga10 ga11                the slot from the ROOM, west half: the push to Gary,
                                  Gary, the growth and the poof
    films/lavachicken_slot.py     sl07 sl08 sl12 sl14 sl18 sl19   INSIDE the slot (the chicks' view): the ceiling,
                                  the feeding, the chest, the hug, the narrator fed, the gap over its back
    films/lavachicken_room.py     rm13 rm15 rm16 rm17           the basement room: the farmer eating, the stomach,
                                  the ladder and the sign, the sign insert

    $BPY -m tools.lavachicken_timeline [--check|--json]   the shot plan: frames, words, skies (no scene); caption proof
    $BPY -m tools.lavachicken_shots render --shots ga11_poof --frame 730 --zones    stills of single shots (one build
                                                          per sky; 540x960, 16 samples by default): THE scouting tool
    $BPY -m tools.lavachicken_geo --sky under ga11_poof:730   heads, face pixels, angle to the lens, what blocks them
    $BPY -m tools.lavachicken_palette --sky under 730     tools/palette_check on one frame at final quality
    $BPY -m render lavachicken --still 30.5 --zones       one frame through render.py (each sky is one build)

A sequence file exposes ONE FUNCTION PER SHOT, named like the shot:  def ga11_poof(st, s, C, nar)
    st   films.lookdev.Stage (st.use / st.hero / st.lights / st.see_through / st.key; st.v = the Village)
    s    the engine.shots.Shot (s.frame_start .. s.frame_end inclusive; s.lens / move / follow / focus / handheld)
    C    the LavaChicken object below: set, machine, places, cameras, cast, light, helpers; C.T[shot name] = the
         shot's row of the plan (frames, words with their frames, sky, neighbours)
    nar  the engine.narration.Narration (nar.at("poof") = the frame the word's caption appears on; C.at(s, "poof")
         = the same within shot s)
build() in films/lavachicken.py calls these functions IN TIMELINE ORDER, each exactly once, after every shot exists.
FIVE PEOPLE EDIT AT ONCE: build() imports each sequence file, and calls each shot function, inside a guard. A file
that does not import, or a shot that raises, is printed as "[lavachicken] !!! ..." with its traceback and gets a
plain stand-in (its location's camera, nobody in it); the other files still build. LAVACHICKEN_STRICT=1 in the
environment turns the guard off: hand in only when `LAVACHICKEN_STRICT=1 $BPY -m tools.lavachicken_shots build --sky
<each of your skies>` runs without a "!!!" line. Scout with tools/lavachicken_shots.py / _geo.py / _palette.py (they
write no meta.json). If you also preview through render.py, use YOUR OWN sample count (PREVIEW_SAMPLES below) so no
two directors share a preview directory (out/preview/lavachicken/270x480_<N>spp): farm 5, nursery 6, gary 7,
slot 9, room 10. --frames takes ONE shot name.

THE SEQUENCE CONTRACT (what a sequence director may and must do)
  MAY   edit his own file only: the bodies of its shot functions, its docstrings, private helpers and constants.
        Make further twins of the shared cast with his own tags (C.actor("me", "sl2")). Add a film-local light with
        C.fill("<prefix>_<name>", shots, pos=..., watts=... [, size=, normal=, color=]) (the name starts with his
        prefix; hidden outside the shots he names). Move a camera of his own shots freely, unless the shot's
        docstring names a SHARED camera or place for it (CAMS / PLACES / EAT below).
  MUST  keep every shot function's name and signature;
        give every shot a camera (C.cam: s.lens + s.move, s.focus, s.handheld: nothing is ever dead still;
        something already moving on its first frame: C.cam moves with ease "ease_out", at speed on frame 1), its
        cast (st.use: everybody else is hidden; C.slot(s) puts the machine's lava and chest in the shot: every shot
        that sees the slot, the lava's light or the chest), what it is about (st.hero, inside x 8-82 %, y 14-60 % of
        the frame, clear of the caption band y 62-72 %: a character, or C.part(name) for the barn door, the glass,
        the tube's hoppers, the sign's words) and its light levels (C.lights once per shot; fa03 a second time with
        at=, the sky change);
        time a rack focus by the frame it LANDS on: C.cam(..., focus1=..., focus_land=<frame>) (the rack starts
        rack_s earlier; engine/shots.py Shot.focus(at_s=) takes the START: "focus_at" is refused);
        take characters only through C.actor(role, tag) with a tag that starts with HIS prefix (fa, nu, ga, sl, rm):
        no other sequence can then disturb his keys;
        key each character in frame order; place() everybody on the first frame of a shot before any look_at() /
        face() / turn(); key nobody before a shot starts unless that instance is NOT in the shot before (pre-roll:
        use a twin);
        use the shared places, cameras and poses where the shot's docstring names them, unchanged;
        know that the east sign is BLANK until rm16's first frame (films/lavachicken.py SIGN_FROM: the lead writes
        "Lava / Chicken" on it there; no shot needs to dodge the board, and none before rm16 may show it written);
        keep the farmer's face out of every tangent with the sign boards (a board edge across his eyes reads as a
        mask: risk 13);
        at a cut between two sequences, stand every chick seen on either side of it on the spot BORDER names for
        that cut, on the last frame before it and the first frame after it (C.border(s, tag) places them on a
        shot's first frame; inside a shot they may walk and turn as the game lets them);
        change the lava's light only through C.lava_level(s, k) (one shot, back to 1.0 after it) or ck.lava.flicker
        with frames inside your own shot: Fluid.level is a step that holds for the REST OF THE FILM;
        render what he changed (tools/lavachicken_shots.py at 540x960, 16 samples) and LOOK at it; run
        tools/lavachicken_palette on one frame per shot.
  MUST NOT  touch films/lavachicken.py, this file, films/lavachicken_set.py, another sequence file or anything in
        engine/, render.py, tools/ (his own new tools/lavachicken_<seq>_*.py excepted); change the narration, the
        cuts, a sky or the film's length; make anything depend on which sky is being built (no `if sky ...`: every
        build keys the same things); call st.shot / st.sky_change / st.dip / st.finish (the film does); key
        hide_render on a character, a chicken, the farmer's held items or the machine's parts (st.use / C.slot do
        it); boost the lava lights, the lanterns or the fills beyond LIGHTS / FILLS without tools/palette_check
        (lit stone next to a lantern is on the palette limit); call C.ck.lava.level (see C.lava_level); build a
        character with st.actor /
        players.make_player / CF.add_chicken / CF.add_farmer directly (it would escape the twin rule); start a final
        render (render.py --frames without --res / --samples).
  If a shared place, camera or pose is wrong for his shot, he says so in his result; he does not move it.

SHARED (decided once, used by two shots or two sequences: ONE definition each)
  SKIES (films/lavachicken.py): "dawn" (the farm, the barn, the crane's start) and "under" (everything below the
        ground). The crane fa03 changes from dawn to under ON "Technically" (films/lavachicken.py SKY_CHANGE); the
        lead keys FILLS "section" from that frame to the end of fa03 (build(); the stand-in of the set's sky
        change, measured in films/lavachicken_set.py THE CRANE).
  LIGHTS "farm" / "barn" / "under" (the set's, as scouted); FILLS "tube" (fa05) and "section" (fa03: the lead's).
  HOME: where the four chicks of the slot stand when a shot asks nothing else (Gary at the dispenser end, the
        narrator at the far end where the eggs hit the wall, the chest and the sign are, two yellow chicks between;
        every spot OFF the egg's line, the middle of the slot). From the ROOM the dispenser and Gary are on the LEFT;
        from inside the slot looking out, east (the chest end) is on the LEFT.
  EAT: the farmer eating at the chest (rm13, sl14, rm15): his place, his yaw (the chest stand turned EAT_TURN west:
        a three-quarter face from the room's west and from inside the slot), where he looks while he eats, the FIRST
        EAT LOOK (EAT["hold_look"] = EAT_HOLD_LOOK: the drumstick's real item point hanging in his hand in the EAT
        pose, where sl12 ends and rm13 starts: the lead's final pass), and the
        frame the eating starts: ON "face" (EAT_FRAME = 930, set by films/lavachicken.py from the voice). C.eat(farmer, s)
        keys it on HIS instance (the hand rises on "face" in rm13; mid-bite in sl14; the hand empty in rm15) and
        emits the crumbs ONCE for the whole film (they are world particles: they cross the cuts). The last bite (16
        crumbs) falls 38 frames after "face" (968.4: drawn on 969), 6 frames after "hug" (962) begins (sl14); the hand
        is at his mouth to 969, EMPTY from 969 (the item used up there), and comes down empty over 969-973.
  CAMS["gary"]: ga10 (where its move ENDS: it ZOOMS OUT into it from 40 mm aimed 3 degrees east of north, from the
        same position: films/lavachicken_gary.py GA10_ZOOM) and ga11 (this camera LOCKED from its first frame, the
        same handheld seed and amplitude as ga10: the cut between them does not move the picture; the growth is the
        only change): the set's b10 / b11 camera 0.4 east, aimed 15.5 degrees east of north (the gary director's;
        the lead adopted it in the final pass).
  CAMS["eat_side"]: rm13 and rm15 (beat 15 is "back in the room on beat 13's axis, a little tighter"): the set's
        b13 camera; rm15 moves along its axis (C.on_axis).
  PLACES "sign" (the east board's middle, the reveal of rm16 / rm17), "chest_stand", "ladder_foot", the windows.
  BORDER: where the chicks stand at each cut between two sequences that shows them on both sides (nu06 | sl07,
        sl08 | ga09); C.border(s, tag) places them so on a shot's first frame. sl19 | nu20 is not in it: the narrator
        moves from slab 3 (sl19, from the end column) to slab 4 (nu20, a close-up through its glass), which the two
        views cannot show (no landmark in common at that scale).
  THE LAVA'S LIGHT: 1.0 everywhere unless a shot asks C.lava_level(s, k) (it is back to 1.0 on the next shot).
  THE SIGN: blank until rm16's first frame, then "Lava / Chicken" (films/lavachicken.py SIGN_FROM, C.write_sign: the
        lead's). Measured why: nu05_pop must hold the whole slot and the newborn right under the board, which was
        readable there (126 px wide, 0.6 blocks off the focus at f/2.8).

THE LEAD'S FINAL PASS (Dec 3, after the shoot): CAMS["gary"] holds the gary director's GARY_CAM (GARY_PUSH deleted:
  ga10 zooms out into it); EAT_HOLD_LOOK / EAT["hold_look"] (the first eat look, shared by sl12 and rm13); ShotInfo.at
  / C.at documented as case-insensitive; C.climb keeps the limbs still on the ladder (it was rm16's _still_limbs; the
  game swings a player's limbs from horizontal movement only). EAT_LOOK kept (sl14's covered face: decided on
  stills, films/lavachicken_slot.py sl14_hug). engine/chickenfarm.py (this film's only): cooker_west cuts only
  beside the hoppers above the dispenser (fa05's cover blocks gone).
  A NOTE FOR EVERY DIRECTOR (the farm director's request): a sequence file must not import an engine module the film
  does not already load: render.py's engine stamp covers the loaded modules, so such an import makes every frame of
  the film "rendered with other engine sources" (render.py --frames then stops with exit 3).
THE LEAD'S CHECKS PASS (Dec 3): nothing in this file changed (the fixes are rm13's RM13_LOOK_UP, sl12's aim and rack,
  sl18's lens: films/lavachicken.py THE LEAD'S CHECKS PASS).

Coordinates: Blender blocks, +X east, +Y north, +Z up; the grass top is z 0; the barn floor top z 0 (planks at z -1);
the room's floor top and the slab cells' bottom F = -4 (slab tops -3.5 = the chicks' feet, the lava's underside -3.0).
THE MACHINE (engine/chickenfarm.py, read its docstring; films/lavachicken_set.py THE MACHINE): dispenser (-22, -18, -4)
facing east; slabs x -21..-18 at y -18 (slab u = 1..4 from the dispenser: cells x -21 + (u - 1)); lava over them;
glass at y -19, z -4; standing oak signs on the glass (y -19, z -3), the east one (-18, -19, -3) reads "Lava / Chicken";
stone cap z -2; the feed hopper under the east glass into the chest (-18, -20, -5) sunk in the room's floor (top
-4.125); the tube (-22, -18, -3..-1) up to Mom's hopper in the barn floor. The room x -22..-18, y -23..-20, z -4..-2
(air), the ladder (-18, -23) on its east wall up through the open trapdoor; one hanging lantern (-20, -21, -2).
"""
import math

from mathutils import Vector

from engine import chickenfarm as CF
from engine import fx
from films import lavachicken_set as LS
from films import lookdev as L

FPS = 24
FINAL_RES, FINAL_SAMPLES = (540, 960), 16      # this film's final quality (set on the scene by films/lavachicken.py)
F = LS.F                                        # -4: the room's floor top, the slab cells' bottom

SEQUENCES = {"fa": "farm", "nu": "nursery", "ga": "gary", "sl": "slot", "rm": "room"}
# each sequence's OWN preview sample count (render.py --frames <shot> --res 270x480 --samples N): two processes
# writing the same preview directory lose each other's stamps
PREVIEW_SAMPLES = {"farm": 5, "nursery": 6, "gary": 7, "slot": 9, "room": 10}


def build_set(scene):
    """The village of "Lava Chicken" (films/lavachicken_set.py): seed 1 with the barn, the earth, the basement room
    and engine/chickenfarm.py's machine. Returns (Village, Cooker)."""
    return LS.build_set(scene)


# ----------------------------------------------------------------------------------------------------------------
# places: a name -> an anchor of the set (films/lavachicken_set.py ANCHORS, engine/chickenfarm.py's cooker_*) or a
# point (x, y[, z]); C.P(name) gives the 3D point, C.yaw(name) the anchor's yaw. Every anchor of the set is also
# reachable by its own name (C.P("cooker_chick_3_back")).
# ----------------------------------------------------------------------------------------------------------------
PLACES = {
    # ---- the farm (dawn)
    "strip_east": "lc_strip_east",             # the farmer's start on the grass strip, between the farm and house_g
    "strip_stop": "lc_strip_stop",             # where the strip ends at the barn's north-west corner
    "door_out": "lc_door_out", "door_in": "lc_door_in", "barn_mid": "lc_barn_mid",
    "barn_door": "lc_barn_door_target",        # the open door's middle (focus)
    "barn_lantern": "lc_barn_lantern_target",  # the lantern on the coop's north post
    # ---- the coop (beat 4): the three hens in the floor hoppers (Mom in the middle one, over the tube)
    "hen_mom": "cooker_hen_center",            # Mom, a white hen (temperate)
    "hen_brown": "cooker_hen_front_1_center",  # the brown hen (warm): Gary's mother, nearest the room's door side
    "hen_white": "cooker_hen_back_1_center",   # the third hen (temperate)
    # ---- the room
    "ladder_foot": "lc_ladder_foot",           # facing the ladder (east); the trapdoor right above it
    "ladder_top": "lc_ladder_top_target",
    "room_mid": "lc_room_mid", "room_west": "lc_room_west",
    "room_lantern": "lc_room_lantern_target",
    "chest_stand": "cooker_chest_stand",       # in front of the chest in the floor, facing it (and the slot): north
    "window_1": "cooker_window_1", "window_2": "cooker_window_2", "window_3": "cooker_window_3",
    #                                            the farmer 0.4 in front of the glass in the gap between two sign
    #                                            posts, facing it: where he reaches over the glass (feeding)
    "sign": "cooker_sign_target",              # THE EAST BOARD's middle: "Lava / Chicken" (the reveal, rm16 / rm17)
    "chest": (-17.5, -20.5, F - 0.125),        # the chest's lid (top 1/8 under the floor)
    "dispenser": "cooker_dispenser_target", "wall": "cooker_wall_target", "ceiling": "cooker_ceiling_target",
    "crane_edge": LS.GRASS_EDGE,               # the top edge of the crane's section: the sky changes once it is gone
}

# the four chicks of the slot when a shot asks nothing else: (anchor, yaw). Off the egg's line (_front / _back).
TO_ROOM = 0.0                                   # yaw: facing the room (south, -Y): characters face -Y at yaw 0
TO_EAST, TO_WEST, TO_BACK = math.pi / 2.0, -math.pi / 2.0, math.pi
HOME = {
    "gary": ("cooker_chick_1_back", TO_ROOM + 0.3),     # the warm-variant chick at the dispenser end (from the room:
    #                                                     the LEFT); keep him the nearer to a light in two-chick shots
    "y1": ("cooker_chick_2_front", TO_ROOM - 0.3),
    "y2": ("cooker_chick_3_back", TO_ROOM + 0.4),
    "me": ("cooker_chick_4_front", TO_ROOM - 0.25),     # the narrator at the far end (the wall, the chest, the sign)
}

# ----------------------------------------------------------------------------------------------------------------
# THE EATING (beats 13-15): one pose, one clock, three shots in two sequences
# ----------------------------------------------------------------------------------------------------------------
EAT_TURN = 0.45            # radians west of the chest stand's yaw (facing the slot): his face three-quarter to the
#                            room's west (rm13, rm15: the set's b13 still) and to a lens inside the slot's east end
#                            (sl14); the set's stills at this turn: lavachicken_set_b13_hug(_lift).png
EAT_LOOK = (-18.3, -19.0, F + 1.35)   # where he looks while he eats (the drumstick's height, toward the slot): the
#                                       crumbs come from his eyes along this look (CF.eat_crumbs), so every shot of
#                                       the eating holds his head on it from EAT_FRAME to EAT_FRAME + 39
EAT_HOLD_LOOK = (-17.36, -20.24, F + 0.88)   # THE FIRST EAT LOOK (the lead's final pass): the drumstick's real item
#                                       point hanging in his right hand in the EAT pose (Player.item_point("right") on
#                                       870 and 871, both instances: (-17.36, -20.24, -3.12)). sl12 ends on it
#                                       (SL12_LOOK_END) and rm13 opens on it (DRUMSTICK): one point, so the cut
#                                       sl12 | rm13 has no head jump and he looks AT the drumstick on both sides (until
#                                       Dec 3 rm13 looked 0.5 west of it, and sl12 swung his head 68 degrees to match)
EAT = dict(place="chest_stand", turn=EAT_TURN, look=EAT_LOOK, hold_look=EAT_HOLD_LOOK)

# ----------------------------------------------------------------------------------------------------------------
# cameras: name -> dict(pos, target, lens, fstop[, pos1, target1, focus, see]); C.cam(s, name) puts one on a shot.
# Only the SHARED ones are here; every other camera is a constant of its sequence file, given whole to
# C.cam(s, None, **CAM) (the stubs start from the set's scouted LS.CAMERAS["bNN"], "set:bNN" here).
# ----------------------------------------------------------------------------------------------------------------
CAMS = {
    # ga10 ENDS here: it ZOOMS OUT into it from the same position (films/lavachicken_gary.py GA10_ZOOM: 40 mm aimed 3
    # degrees east of north, held while Gary turns to us on "Gary", then 'smooth' to this 24 mm / 15.5 degrees on
    # "tallest" 691); ga11 is THIS camera locked, with ga10's handheld seed and amplitude (GARY_HANDHELD), so the cut
    # between them moves nothing (the story: "the same camera, locked off": the growth must be the only change).
    # THE LEAD'S FINAL PASS adopted the gary director's values (his GARY_CAM): the set's b10 position (-21.0, -19.6,
    # F + 0.6), aimed 22 degrees east of north, looked at Gary's head through the vanilla glass texture's top-left
    # streak (block/glass.png texels (2, 4) (3, 3) (4, 2)): three pale squares on his head, and no spot on slab 1
    # clears them; 0.4 east, 0.02 lower, aimed 15.5 degrees east of north the line to his head crosses glass 1 at
    # column 6-7, clear of the streak and both bars (tools/lavachicken_gary_probe). Gary x 12-34 % at the end of
    # ga10, the lying hen 56-84 % in ga11 (palette ga11@746 100 % inside). Also replaced: the dolly push in from
    # GARY_PUSH 0.45 back along the axis (the first review: it opened on Gary 64 px wide behind glass 1's outline;
    # until Dec 3 an earlier version pushed in FROM here and cut back: an axial jump). The focus is each shot's
    # (Gary's head); "focus" here is only the stand-in's (STAND_IN "gary")
    "gary": dict(pos=(-20.6, -19.6, F + 0.58), target=(-19.585, -15.94, F + 0.62), lens=24.0, fstop=2.8,
                 focus=LS.CAMERAS["b10"]["focus"]),
    # rm13 is this camera; rm15 is on its axis, a little tighter (C.on_axis(CAMS["eat_side"], k)). The set's b13:
    # 45 mm f/4 from the room's front row, his face x 53 / y 29, the beard sharp, stone wall behind, no sign, no
    # ladder (out/test/lavachicken_set_b13_hug.png, _b13_hug_lift.png)
    "eat_side": dict(pos=LS.CAMERAS["b13"]["pos"], target=LS.CAMERAS["b13"]["target"], lens=45.0, fstop=4.0,
                     focus=LS.CAMERAS["b13"]["focus"]),
}
GARY_HANDHELD = (0.0015, 41)  # (amount, seed) of the handheld on ga10 AND ga11: engine/shots.py's drift is a function
#                               of the absolute frame and the seed, so the same pair is continuous across the cut

# ----------------------------------------------------------------------------------------------------------------
# BORDER: the chicks at a cut between two sequences that shows them on both sides. On the last frame before the
# cut and the first frame after it, every chick seen there stands on this spot ((anchor or point, yaw)); inside its
# own shot a chick may walk and turn. C.border(s, tag) places them on s's first frame. The spots are the stubs'
# scouted ones: sl07's narrator right in front of the end column's lens (its eyes at y 50-58 % from there), the
# narrator of ga09 at slab 4's front turned 26 degrees from west toward the room (about 65 degrees off ga09's lens:
# the eye shows; strict profile is a blank cheek), Gary back on slab 1's middle facing the room (yaw 0.0 = the
# Cooker's tip_yaw("end"): where ga10 and ga11 need him; sl08 feeds him at slab 2's back: he walks back after the
# second feed, behind sl08's lens, unseen: the rule is for the chicks SEEN on either side of the cut), the two yellow
# chicks at the glass where sl08's feeding drew them (slabs 2 and 3, front).
# ----------------------------------------------------------------------------------------------------------------
BORDER = {
    "nu06_kids|sl07_ceiling": dict(gary=("cooker_chick_1_back", 0.3), y1=("cooker_chick_2_back", 0.0),
                                   y2=("cooker_chick_3_front", math.pi / 2.0),
                                   me=((-17.65, -17.55, F + 0.5), math.pi / 2.0 - 0.4)),
    "sl08_seeds|ga09_touch": dict(gary=("cooker_chick_1", 0.0), y1=("cooker_chick_2_front", 0.0),
                                  y2=("cooker_chick_3_front", 0.3), me=("cooker_chick_4_front", -math.pi / 2.0 + 0.45)),
}

# the stand-in of a shot whose function is missing or raised (films/lavachicken.py): its location's camera ("set:bNN"
# = films/lavachicken_set.py CAMERAS["bNN"], with its cutaways), its light, the machine in it or not
STAND_IN = {"farm": ("set:b01", "farm", False), "nursery": ("set:b06", "under", True), "gary": ("gary", "under", True),
            "slot": ("set:b08", "under", True), "room": ("eat_side", "under", True)}

# ----------------------------------------------------------------------------------------------------------------
# light: torch / lantern levels per shot (Stage.lights keywords) and the film-local fills. As scouted (the set's
# stills, palette_check passing on them). Lit stone next to a lantern sits on the palette limit: do not raise these
# without tools/lavachicken_palette.
# ----------------------------------------------------------------------------------------------------------------
LIGHTS = {
    "farm": dict(LS.LIGHTS["farm"]),          # daylight: the barn's lantern at its own level, near the barn door
    "barn": dict(LS.LIGHTS["barn"]),          # inside the barn (beat 4) and the tube (beat 5a)
    "under": dict(LS.LIGHTS["under"]),        # below the ground: no village light but the room's lantern; the lava's
    #                                           four lights (engine/chickenfarm.py) at their own level, in C.slot(s)
}
FILLS = dict(LS.FILLS)                        # "tube" (fa05: 80 W shadowless point in front of the section's slot),
#                                               "section" (fa03, the lead's: the area light that keeps the crane's
#                                               section lit after the sky change; build() keys it)
# THE LEAD'S "section" (replaces the set's 8 x 4 at z -4.6): lower and flatter, 8 x 3 centred at z -7, the stone
# band under the window. MEASURED across fa03's switch (167 dawn | 168 under, 270x480, 8 samples, mean grey of the
# whole frame / its top dirt band / the window tunnel's west face at the left edge / the room / the stone section
# below): dawn 72.5 / 21.9 / 4.5 / 108.7 / 118.6; the set's fill 86.4 / 51.7 / 40.1 / 113.2 / 122.4 (the dirt band
# x2.4 and the black tunnel face lit: a pop in a held frame); this one 72.7 / 30.2 / 29.2 / 111.7 / 106.3. The tunnel
# face (x -22, seen at the left edge by the 24 mm end framing) still goes from black to dim: a lens of 28 mm or more,
# or the end position 0.3-0.5 east, takes it out of the frame (the farm director's call)
# RE-TUNED (Dec 3, review): fa03 now ends at 28 mm (FA03_LENS) still easing down through the switch; this fill
# then measured at 540x960 / 16 spp, mean grey 167 (dawn) | 168 (under) of the whole frame / top fifth (dirt) /
# left eighth / the middle (the room) / bottom fifth (stone): 71.9 / 22.8 / 43.7 / 94.4 / 116.4 | 73.4 / 25.4 /
# 50.9 / 96.9 / 115.1 with 150 W at (-20, -27.8, -6); the previous fill (250 W at -29, z -7) gave 72.9 / 32.7 /
# 50.0 / 98.1 / 105.6 there (the stone 9 % darker, the dirt band +10); lower positions darken the stone more
# (z -8: 92, z -9: 86). out/test/lavachicken_scout_crane_switch.png
FILLS["section"] = dict(FILLS["section"], pos=(-20.0, -27.8, -6.0), size=(8.0, 3.0), watts=150.0)
LEAD_FILLS = ("tube", "section")              # the set's / the lead's fills: any sequence may name "tube"; the
#                                               "section" fill is keyed by films/lavachicken.py only

# role -> how LavaChicken.actor builds it
ROLES = ("farmer", "me", "gary", "gary_big", "y1", "y2", "mom", "brown_hen", "white_hen")


def yaw_to(src, dst):
    """Yaw that makes a character at src (facing -Y at yaw 0) face dst."""
    return L.yaw_to(src, dst)


class ShotInfo:
    """One row of the film's shot plan with its frames: C.T[shot name].

    name, beat, sequence, sky, sentence (the engine.narration Sentence the shot starts in), frame_start, frame_end
    (inclusive), frames, seconds, words = [(caption, frame it appears on)], change = the frame on which the sky
    changes inside the shot (fa03) or None, sky_after = the sky from that frame on, dip = True when the encoder dips
    to black on the shot's first frame, prev / next = the neighbouring shots' names (or None)."""

    def __init__(self, **kw):
        self.change, self.sky_after, self.dip, self.prev, self.next = None, None, False, None, None
        self.__dict__.update(kw)

    def at(self, word, n=0):
        """Frame on which the n-th `word` spoken in this shot appears (case-insensitive caption text: "He" and "he"
        are the same word, so in sl12 C.at(s, "He") is the "he" of "Then he was back" (786) and "He smelled" is
        C.at(s, "He", 1) (843); count every spelling)."""
        hits = [f for w, f in self.words if w.lower().strip(".,\"") == word.lower()]
        return hits[n]

    def __repr__(self):
        return "<%s beat %d %s %s %d-%d>" % (self.name, self.beat, self.sequence, self.sky, self.frame_start,
                                            self.frame_end)


class LavaChicken:
    """The film's shared context, handed to every shot function as C.

    C.st / C.v / C.A      the Stage, the Village, its anchors
    C.ck                  the machine (engine/chickenfarm.py Cooker: chest, lava, sign, glass, hoppers, fire, lay,
                          cook, feed, take, tip_yaw ...)
    C.nar, C.T            the Narration; the shot plan: C.T["ga11_poof"] -> ShotInfo
    C.P(name), C.yaw(n)   a place of PLACES (or any anchor) as a 3D point; an anchor's yaw
    C.cam(s, name, ...)   one of CAMS, "set:bNN" (films/lavachicken_set.py CAMERAS) or None (the shot's own camera)
    C.actor(role, tag)    a cast member, built once per tag: roles in ROLES, the tag starts with the sequence prefix
    C.slot(s)             the machine's lava and chest in shot s
    C.lava_level(s, k)    the lava's light k x for shot s only (never ck.lava.level: a step for the rest of the film)
    C.border(s, tag)      the chicks on BORDER's spots for the cut at the start of s (nu06 | sl07, sl08 | ga09)
    C.part(name)          set objects for st.hero: "barn_door", "glass", "tube", "sign", "lava"
    C.home(s, tag, ...)   the four chicks of the slot on their HOME spots (or others) in shot s
    C.eat(farmer, s)      the eating (EAT) on this farmer, in this shot; the crumbs once for the film
    C.climb(p, f0, ...)   a player up (or down) the room's ladder (engine/players.py has no climb)
    C.lights(s, key)      the light levels of LIGHTS[key]; C.fill(name, shots, ...) a film-local fill
    C.sign_check(s, f)    where the east board is in shot s on frame f, how big and how far off the focus (it is
                          blank before rm16: films/lavachicken.py SIGN_FROM)
    C.shots, C.memo       every Shot of the film by name; a dict for handing things from one shot function to a
                          later one of the SAME sequence (key prefixed with it: C.memo["nu_hatch"])
    """

    def __init__(self, st, ck, nar=None, timeline=None, eat_frame=None):
        self.st, self.v, self.A, self.ck = st, st.v, st.v.anchors, ck
        self.nar = nar
        self.T = dict(timeline or {})
        self.shots = {}            # shot name -> engine.shots.Shot (filled by films/lavachicken.py first)
        self.memo = {}             # what one shot function leaves for a later one of ITS OWN sequence
        self.eat_frame = eat_frame  # EAT: the eating starts on this frame ("face"; films/lavachicken.py)
        self._crumbs = None

    # ------------------------------------------------------------------ places and cameras
    def P(self, name):
        """A named place (PLACES, or any anchor of the set) as a 3D point; a point is returned as it is."""
        if not isinstance(name, str):
            p = tuple(float(c) for c in name)
            return p if len(p) == 3 else (p[0], p[1], 0.0)
        ref = PLACES.get(name, name)
        if isinstance(ref, str):
            if ref not in self.A:
                raise KeyError("no place or anchor %r" % name)
            return tuple(float(c) for c in self.A[ref])
        p = tuple(float(c) for c in ref)
        return p if len(p) == 3 else (p[0], p[1], 0.0)

    def yaw(self, name):
        """The yaw of an anchor (by its PLACES name or its own name)."""
        ref = PLACES.get(name, name)
        return float(self.v.yaws[ref])

    def camera_spec(self, name):
        """CAMS[name], the set's camera "set:bNN" (films/lavachicken_set.py CAMERAS: its sky / what keys dropped,
        its `see` kept), or {} for None (a shot's own camera, given whole to C.cam as keywords)."""
        if name is None:
            return {}
        if name.startswith("set:"):
            c = dict(LS.CAMERAS[name[4:]])
            for k in ("sky", "what", "ease"):
                c.pop(k, None)
            return c
        return dict(CAMS[name])

    @staticmethod
    def on_axis(spec, along, lens=None):
        """A copy of a camera spec moved `along` blocks along its own axis (pos toward target): the same line of
        sight, nearer (rm15 on rm13's axis). lens= replaces the lens."""
        c = dict(spec)
        p, t = Vector(c["pos"]), Vector(c["target"])
        d = (t - p).normalized()
        c["pos"] = tuple(p + d * float(along))
        if lens is not None:
            c["lens"] = float(lens)
        return c

    @staticmethod
    def window(s, f_a, f_b, kind="smooth"):
        """An ease for C.cam(..., ease=) / s.move that HOLDS the start until frame f_a, moves to the end between f_a
        and f_b (with `kind`: 'smooth' from rest to rest, 'ease_out' at speed on f_a, 'linear') and holds the end
        after f_b: a move inside a shot (a tilt that starts on a word, a crane that arrives before the sky change).
        engine/shots.py Shot.move has one ease over the whole shot and no such window: this registers one in
        engine.shots.EASES under a name of its own (process-local, the same in every build; no engine file is
        edited). Returns the name. The handheld drift keeps a held stretch alive."""
        from engine import shots
        span = float(max(1, s.frame_end + 1 - s.frame_start))
        a, b = (int(f_a) - s.frame_start) / span, (int(f_b) - s.frame_start) / span
        if not 0.0 <= a < b <= 1.0 + 1e-9:
            raise ValueError("window %d-%d is not inside shot %s (%d-%d)" % (f_a, f_b, s.name, s.frame_start,
                                                                           s.frame_end))
        base = shots.EASES[kind]
        name = "lc_%s_%.6f_%.6f" % (kind, a, b)
        if name not in shots.EASES:
            shots.EASES[name] = lambda u, a=a, b=b, base=base: base(min(1.0, max(0.0, (u - a) / (b - a))))
        return name

    def cam(self, s, name, focus=None, handheld=0.006, seed=None, move=True, ease="ease_out", **over):
        """Put a camera on shot s: lens, position / aim (with its move when it has one and move=True), focus
        (default: the spec's "focus", else its target; "focus1" in the spec = a rack to it that LANDS on the frame
        "focus_land" (default: a third into the shot plus the rack), starting "rack_s" (0.5 s = 12 frames) earlier:
        engine/shots.py Shot.focus(at_s=) takes the START of the pull, and "focus_at" (which passed the start and
        was read as the landing: three racks landed 6-8 frames late) is refused),
        the cutaways the spec sees through ("see") and a gentle handheld. name = one of CAMS (a shared camera),
        "set:bNN" (a scouted camera of films/lavachicken_set.py), or None: the shot's OWN camera, a constant of its
        sequence file given whole as keywords (pos, target, lens[, fstop, pos1, target1, focus, focus1, see]).
        over = entries to replace or give. ease: of the move; default 'ease_out' = AT SPEED ON THE FIRST FRAME,
        slowing to the last ('linear' for a constant drift or the crane). Returns the spec used."""
        c = dict(self.camera_spec(name), **over)
        if "pos" not in c or "target" not in c or "lens" not in c:
            raise KeyError("camera %r for %s needs pos, target and lens" % (name, s.name))
        s.lens(c["lens"], c.get("fstop", 2.8))
        if move and ("pos1" in c or "target1" in c):
            s.move(c["pos"], c["target"], c.get("pos1", c["pos"]), c.get("target1", c["target"]), ease=ease)
        else:
            s.move(c["pos"], c["target"])
        s.focus(focus if focus is not None else c.get("focus", c["target"]))
        if "focus_at" in c:
            raise KeyError("camera of %s: 'focus_at' is gone (it was the START of the rack and read as its landing): "
                           "give focus_land = the frame the rack LANDS on" % s.name)
        if move and "focus1" in c:
            rack = max(1, int(round(float(c.get("rack_s", 0.5)) * FPS)))
            land = int(c.get("focus_land", s.frame_start + (s.frame_end - s.frame_start) // 3 + rack))
            start = land - rack
            if start < s.frame_start:                 # no room for the whole pull: a quicker one, landing on time
                start, rack = s.frame_start, max(1, land - s.frame_start)
            s.focus(c["focus1"], at_s=s.film.seconds(start), rack_s=rack / float(FPS))
        for cut in c.get("see", ()):
            self.st.see_through(s, cut)
        if handheld:
            s.handheld(handheld, seed=sum(ord(ch) for ch in s.name) % 89 if seed is None else seed)
        return c

    # ------------------------------------------------------------------ the cast
    def actor(self, role, tag):
        """The cast member "<role>_<tag>", built on first use and registered with the Stage (st.cast).

        role   farmer      the game's Steve with a short pixel beard (engine/chickenfarm.py make_farmer): he must
                           read as Steve at once
               me          THE NARRATOR: a yellow chick (temperate variant)
               gary        Gary: the warm-variant chick (peach with brown stripes; hatched from a brown egg)
               gary_big    Gary grown: the warm adult (a brown hen) for one second (ga11 only)
               y1 / y2     the two other yellow chicks of the slot
               mom         Mom: a white hen (temperate)      brown_hen: Gary's mother (warm)      white_hen: the third
        tag    starts with your sequence prefix (fa, nu, ga, sl, rm); a further twin is just another tag:
               C.actor("me", "sl"), C.actor("me", "sl2").
        Twins exist because a character that is in two consecutive shots cannot be keyed before the second one
        starts: whoever must already be moving on the first frame of a shot is a twin that is not in the shot
        before."""
        if role not in ROLES:
            raise KeyError("no role %r (roles: %s)" % (role, ", ".join(ROLES)))
        if tag[:2] not in SEQUENCES:
            raise KeyError("tag %r must start with a sequence prefix: %s" % (tag, ", ".join(SEQUENCES)))
        st, name = self.st, "%s_%s" % (role, tag)
        c = st.cast.get(name)
        if c is not None:
            return c
        if role == "farmer":
            c = CF.add_farmer(st, name)
        elif role in ("me", "y1", "y2"):
            c = CF.add_chicken(st, name, baby=True, variant="temperate")
        elif role == "gary":
            c = CF.add_chicken(st, name, baby=True, variant="warm")
        elif role == "gary_big":
            c = CF.add_chicken(st, name, baby=False, variant="warm")
        elif role in ("mom", "white_hen"):
            c = CF.add_chicken(st, name, baby=False, variant="temperate")
        elif role == "brown_hen":
            c = CF.add_chicken(st, name, baby=False, variant="warm")
        return c

    def put(self, c, frame, place, toward=None, yaw=None):
        """place() a character on a named place (or a point), facing `toward` (a place name or a point), `yaw`, or
        the anchor's own yaw. Returns the 3D point."""
        pos = self.P(place)
        if yaw is None and toward is not None:
            aim = self.P(toward) if isinstance(toward, str) else toward
            yaw = L.yaw_to(pos, aim)
        if yaw is None:
            ref = PLACES.get(place, place) if isinstance(place, str) else None
            yaw = float(self.v.yaws.get(ref, 0.0)) if ref is not None else 0.0
        c.place(frame, pos, yaw)
        return pos

    def home(self, s, tag, frame=None, who=("gary", "y1", "y2", "me"), **spots):
        """The chicks of the slot placed on `frame` (default the shot's first) on their HOME spots, or on the spots
        given by name (me=("cooker_chick_3", 0.4) or me=((x, y, z), yaw)); in shot s (st.use). Returns {role: c}."""
        f = s.frame_start if frame is None else int(frame)
        out = {}
        for role in who:
            spot, yaw = spots.get(role, HOME[role])
            c = self.actor(role, tag)
            c.place(f, self.P(spot), yaw)
            self.st.use(s, c)
            out[role] = c
        return out

    def border(self, s, tag, side="first", frame=None):
        """The chicks of BORDER's entry for the cut at the start (side="first") or the end ("last") of shot s, placed
        on `frame` (default: s's first frame; for "last" the director walks them there instead and passes frame=
        only to teleport): {role: chick}, in shot s (st.use). Raises KeyError when no BORDER entry touches s."""
        key = next((k for k in BORDER if k.split("|")[1 if side == "first" else 0] == s.name), None)
        if key is None:
            raise KeyError("BORDER has no cut at the %s of %s" % ("start" if side == "first" else "end", s.name))
        return self.home(s, tag, frame=frame, who=tuple(BORDER[key]), **BORDER[key])

    def border_spots(self, s, side="first"):
        """{role: (3D point, yaw)} of BORDER's entry at the start / end of shot s (what C.border places)."""
        key = next(k for k in BORDER if k.split("|")[1 if side == "first" else 0] == s.name)
        return {role: (self.P(spot), yaw) for role, (spot, yaw) in BORDER[key].items()}

    def slot(self, s):
        """The machine's lava (and its four lights) and the chest in shot s: every shot that sees the slot, the lava's
        light or the chest (a registered fixture is hidden in every other shot)."""
        self.st.use(s, self.ck.chest, self.ck.lava)

    def lava_level(self, s, k, frame=None):
        """The lava's four lights at k x their level from `frame` (default s's first frame) to the end of shot s, and
        back to 1.0 on the next frame (engine/fixtures.py Fluid.level is a STEP that holds for the rest of the film:
        never call it directly). The next shot's own C.lava_level replaces that 1.0 (shots are built in order)."""
        f = s.frame_start if frame is None else int(frame)
        self.ck.lava.level(f, float(k))
        self.ck.lava.level(s.frame_end + 1, 1.0)

    def part(self, name):
        """Objects of the set for st.hero (tools/palette_check finds a hero by its OBJECT, so a point will not do):
        "barn_door" (the open door's two blocks: the only oak door block objects of this village), "glass" (the
        slot's four glass blocks), "tube" (the machine's hopper meshes: from fa05's section, the tube), "sign" (the east
        board's words: hidden before rm16), "lava" (the lava's meshes)."""
        import bpy
        if name == "barn_door":
            return [bpy.data.objects[n] for n in ("village_block_oak_door_bottom", "village_block_oak_door_top")]
        if name == "glass":
            return list(self.ck.glass.values())
        if name == "tube":                            # the hoppers are merged into the village's block meshes (a
            #                                           Hopper's .object is None): these hold ONLY the machine's
            #                                           hoppers (x -22..-17, y -19..-16); from fa05's west section the
            #                                           visible ones are the tube's column and Mom's bowl
            return [bpy.data.objects[n] for n in ("village_block_hopper_outside", "village_block_hopper_top")]
        if name == "sign":
            return [self.ck.sign]
        if name == "lava":
            return list(self.ck.lava.objects)
        raise KeyError("no part %r (barn_door, glass, tube, sign, lava)" % name)

    # ------------------------------------------------------------------ the acting the story needs more than once
    def eat_pose(self, farmer, frame, look=True):
        """The farmer on EAT's place and yaw on `frame` (a place(): call it on the shot's first frame), his head on
        EAT_LOOK at once (look=False: no head key; give your own look_at on that frame: two ease-0 keys on one frame
        leave a stale key, CONTRACT's known Character._cut issue). Returns him."""
        yaw = self.yaw(EAT["place"]) + EAT["turn"]
        farmer.place(frame, self.P(EAT["place"]), yaw)
        if look:
            farmer.look_at(frame, EAT["look"], ease=0)
        return farmer

    def eat(self, farmer, s, crumbs=True):
        """THE EATING on this farmer instance, as it falls in shot s: from EAT_FRAME ("face") the cooked chicken goes
        to his mouth and bobs (players' eat gesture; a shot that starts later finds it there, in the same phase),
        his hand is empty from EAT_FRAME + 39 (the item used up: engine/chickenfarm.py consume), and, once for the
        whole film, the crumbs of engine/chickenfarm.py eat_crumbs (5 at use ticks 8-28, 16 on the last bite at
        EAT_FRAME + 38; world particles facing whichever camera is on: they cross the cuts). Call it after
        C.eat_pose(farmer, s.frame_start) and farmer.hold("cooked_chicken", frame=s.frame_start) (the drumstick in
        his hand before the eating ends). His head must stay on EAT_LOOK until the last bite (the crumbs come from
        his eyes along that look). Returns dict(start, last_bite, empty).
        THE HAND STAYS AT THE MOUTH UNTIL THE ITEM IS USED UP (the preview review, truth lens, Dec 3): the arm holds
        the gesture to `empty` (969: the last bite's 16 crumbs and the empty hand on the same frame, as the game
        consumes the item at the mouth on that tick) and only the EMPTY hand comes down, over 969-973. Until then
        players' default ended the pose at f0 + round(38.4) - 4 = 964 and the arm swung down 965-968 still holding the
        whole drumstick, which vanished from his hip on 969 while the crumbs burst at his empty mouth (sl14). The bob
        keeps players' phase and start (the same function of the frame: rm13's frames are unchanged)."""
        f0 = int(self.eat_frame)
        empty = int(math.ceil(f0 + CF.EAT_TICKS * CF.TICK - 1e-6))
        if s.frame_start <= f0:
            self._eat_arm(farmer, f0, f0, empty)
        elif s.frame_start < empty:
            self._eat_from(farmer, f0, s.frame_start, empty)
        farmer.hold(None, frame=empty)
        last = f0 + CF.EAT_TICKS * CF.TICK
        if crumbs and self._crumbs is None:
            self._crumbs = CF.eat_crumbs(farmer, f0, camera=self.st.film, village=self.v)
            last = self._crumbs[-1].frame
        return dict(start=f0, last_bite=int(math.floor(last)), empty=empty)

    @staticmethod
    def _eat_arm(farmer, f0, rise, f1, ease=4):
        """players.Player.eat(f0)'s gesture (right hand to the mouth, the bob every 4 ticks from a fifth of the
        default 38-frame span: the SAME function of the frame as players', so a frame keyed here equals players'),
        its rise keyed from `rise` over `ease` frames, held to f1 (C.eat: `empty`, the frame the item is used up),
        then the return over f1 .. f1 + ease (players' _pose_arm). Returns f1 + ease."""
        from engine import players as PL
        side = "r"
        sgn = -1.0
        span = max(1.0, float(int(round(f0 + PL.EAT_TICKS * PL.TICK)) - f0))    # players' default span (38)

        def fn(pitch, yaw, f):
            done = (f - f0) / span
            bob = abs(math.cos((f - f0) / PL.TICK / 4.0 * math.pi)) * 0.16 if done > 0.2 else 0.0
            return (-1.75 + 0.5 * pitch - bob, yaw + sgn * 0.52)

        return farmer._pose_arm(side, int(rise), int(f1), fn, ease, crouch=False)

    @classmethod
    def _eat_from(cls, farmer, f0, f_cut, f1, ease=4):
        """The eating gesture (_eat_arm) as it is from f_cut on (the hand already at the mouth, the bob in the same
        phase, the empty hand coming down over `ease` frames from f1): keyed with its rise in the `ease` HIDDEN
        frames before the cut (f_cut - ease .. f_cut), so that on f_cut the arm is exactly where the other
        instance's is. The instance must therefore not be in the shot before (sl14's farmer_sl is not in rm13).
        (Until Dec 3 the rise was a hard cut with ease 0, and players' _pose_arm then also dropped the arm back in
        ONE frame at the end: in sl14 the hand fell 88 degrees between 962 and 963 of the old timing, three frames
        before the last bite. Then the return eased 964 .. 968 with the drumstick still in the hand; since the
        preview review it holds to f1 = `empty` (969) and the empty hand comes down 969 .. 973.)"""
        return cls._eat_arm(farmer, f0, int(f_cut) - ease, f1, ease)

    @staticmethod
    def climb(player, frame, z_to, speed=2.35, ladder=None):
        """The player climbs the room's ladder from where he stands on `frame` to height z_to (feet), at the game's
        climbing speed (2.35 blocks a second: LivingEntity.handleOnClimbable / ladder climbing), facing the ladder
        (his yaw is kept: face it first), his limbs STILL (the game swings a player's limbs from horizontal movement
        only: LivingEntity.calculateEntityAnimation(includeHeight) is false for players, so a straight climb hangs
        them still; the lead's final pass, the room director's request: until then the walk cycle ran on the ladder,
        and rm16 stilled the limbs itself). ladder = (x, y) of the ladder's cell to climb in (default: where he
        stands). Returns the frame he arrives. A film-local stand-in for the climb engine/players.py does not have."""
        from engine import characters as CH
        a = int(frame)
        here = player.pos_at(a)
        x, y = (here.x, here.y) if ladder is None else (ladder[0] + 0.5, ladder[1] + 0.5)
        end = player.walk(a, [(here.x, here.y, here.z), (x, y, here.z), (x, y, float(z_to))],
                          speed=speed, ramp=(True, False))
        last = max(int(end), a + 4)
        for part in (player.leg_l, player.leg_r):            # the swing channel (rot 0) back to rest over 3 frames
            CH._segment(part, CH._ROT, 0, [(a, None), (a + 3, 0.0), (last, 0.0)])
        for side, arm in (("l", player.arm_l), ("r", player.arm_r)):
            rest = player._arm_base(side, a)
            CH._segment(arm, CH._ROT, 0, [(a, None), (a + 3, rest), (last, rest)])
        return end

    # ------------------------------------------------------------------ light
    def lights(self, s, key="under", at=None, **over):
        """The light levels of LIGHTS[key] for shot s (Stage.lights once per shot; at= a frame inside the shot from
        which they hold: fa03's sky change). over = Stage.lights arguments to replace."""
        spec = dict(LIGHTS[key], **over)
        if at is not None:
            spec["at"] = at
        self.st.lights(s, **spec)

    def fill(self, name, shots, **spec):
        """A film-local shadowless fill light, on in the given shots / (first, last) spans only and hidden everywhere
        else (a hidden object is in no frame's stamp). name: "tube" (FILLS, the set's), or YOUR prefix + a name
        ("ga_glow", "rm_face") with spec = pos, watts[, color, size + normal = a shadowless area light facing
        `normal`]. One name = one light: calling it again adds shots, and raises ValueError if the spec differs."""
        if name == "section":
            raise KeyError("the 'section' fill is the lead's (films/lavachicken.py keys it with the sky change)")
        if name not in LEAD_FILLS and name[:2] not in SEQUENCES:
            raise KeyError("fill name %r must start with your sequence prefix: %s" % (name, ", ".join(SEQUENCES)))
        known = self.memo.setdefault("_fill_specs", {})
        want = dict(FILLS[name]) if name in LEAD_FILLS else dict(spec)
        if name in known and known[name] != want:
            raise ValueError("fill %r exists with another spec: one name = one light" % name)
        known[name] = want
        return LS.fill(self.st, self.v, name, list(shots), spec=want)

    def section_fill(self, s, frame):
        """The lead's: FILLS["section"] from `frame` (the sky change) to the end of the crane shot s."""
        return LS.fill(self.st, self.v, "section", [(int(frame), s.frame_end)], spec=FILLS["section"])

    def write_sign(self, frame):
        """The lead's: the east board's words "Lava / Chicken" appear on `frame` (films/lavachicken_set.py
        sign_written: before it the board is blank). films/lavachicken.py SIGN_FROM: the first frame of rm16."""
        return LS.sign_written(self.st, self.ck, int(frame))

    # ------------------------------------------------------------------ the sign (the reveal is rm16 / rm17)
    def sign_check(self, s, frame, say=True):
        """How readable the east board's words are in shot s on `frame`, evaluated on the built camera (call it after
        st.finish(), from a tool): dict(in_frame, x, y, width_px (the board at 540 wide), focus_off (blocks between
        the focus plane and the board), fstop). A board in frame, wider than about 60 px and within 1.5 blocks of
        the focus is readable."""
        from bpy_extras.object_utils import world_to_camera_view
        scene = self.st.scene
        scene.frame_set(int(frame))
        cam = s.camera
        p = Vector(self.P("sign"))
        co = world_to_camera_view(scene, cam, p)
        left = world_to_camera_view(scene, cam, p + Vector((-0.5, 0.0, 0.0)))
        right = world_to_camera_view(scene, cam, p + Vector((0.5, 0.0, 0.0)))
        width = abs(right.x - left.x) * FINAL_RES[0]
        dof = cam.data.dof
        foc = dof.focus_object.matrix_world.translation if dof.focus_object else None
        cp = cam.matrix_world.translation
        off = abs((p - cp).length - (foc - cp).length) if foc is not None else float("nan")
        res = dict(in_frame=0.0 <= co.x <= 1.0 and 0.0 <= co.y <= 1.0 and co.z > 0, x=100 * co.x, y=100 * (1 - co.y),
                   width_px=width, focus_off=off, fstop=getattr(s, "_fstop", None))
        if say:
            print("[sign] %s@%d: in frame %s, x %.0f %% y %.0f %%, board %.0f px wide, %.2f blocks off the focus, f/%s"
                  % (s.name, frame, res["in_frame"], res["x"], res["y"], width, off, res["fstop"]))
        return res

    # ------------------------------------------------------------------ time jumps
    @staticmethod
    def time_jump(frame):
        """End every particle still in the air on `frame` (engine.fx.stop_particles): the film calls it at every
        change of sequence; call it yourself on the first frame of a shot of yours that jumps in time from a shot
        with particles BEFORE emitting that shot's own (not between rm13 and sl14: the crumbs cross that cut)."""
        return fx.stop_particles(int(frame))

    # ------------------------------------------------------------------ words
    def words(self, s):
        """[(caption, frame)] of the words spoken in shot s (also C.T[s.name].words)."""
        return list(self.T[s.name].words)

    def at(self, s, word, n=0):
        """Frame on which the n-th `word` of shot s appears. CASE-INSENSITIVE (ShotInfo.at): n counts "He" and "he"
        alike (sl12: C.at(s, "He", 1) is "He smelled", 843; C.at(s, "He") is "he was back", 786)."""
        return self.T[s.name].at(word, n)
