"""THE SETS OF "LAVA CHICKEN" (stories/lavachicken.json): a film-local set module. (Docstring: see the end of
this pass; the first lines are the API.)

    from films import lavachicken_set as LS
    v, ck = LS.build_set(scene)          # village.build_village(scene, seed=1, edit=LS.lavachicken_set) + CF.finish
    D = LS.set_data(v, ck)               # anchors, yaws, paths, parts, cutaways, cameras, skies, lights
"""
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from engine import chickenfarm as CF      # noqa: E402
from engine import village                # noqa: E402

FPS = 24

# ------------------------------------------------------------------------------------------------------------------
# the skies the set was scouted under (copy into films/lavachicken.py; Blender azimuth: degrees ccw from east)
# ------------------------------------------------------------------------------------------------------------------
SKIES = {
    "dawn": dict(preset="golden", az=62.0, el=27.0, bloom=1.0, grade="warm"),
    "under": dict(preset="dusk", az=187.0, el=5.0, key=0.0, ambient=0.0, bloom=1.3, grade="neutral", haze=0.0),
}

# ------------------------------------------------------------------------------------------------------------------
# where everything is (Blender blocks: +X east, +Y north, +Z up; the grass top is z 0)
# ------------------------------------------------------------------------------------------------------------------
DISPENSER = (-22, -18, -4)        # the machine's dispenser cell; the slot runs east (x -21..-18), the room is south
F = DISPENSER[2]                  # -4: the slab cells / the room's floor TOP (the room's floor blocks are at F - 1)
LENGTH, TUBE, COOP = 4, 3, 1
BARN = (-23, -24, -17, -16)       # x0, y0, x1, y1 of the barn's walls (inclusive): 7 x 9, interior x -22..-18, y -23..-17
BARN_FLOOR = -1                   # the barn's floor blocks (top z 0, flush with the grass and Mom's hopper)
WALL_TOP = 3                      # walls z 0..3; the roof's stairs z 3 (eaves) .. 6 (ridge planks at x -20)
DOOR = (-20, -16)                 # the barn's door cell (north wall), z 0..1, open
ROOM = (-22, -23, -18, -20)       # x0, y0, x1, y1 of the room's air (z F .. F + 2); walls stone bricks around it
LADDER = (-18, -23)               # the ladder (z F .. F + 2, on the room's east wall) and the open trapdoor above it
ROOM_LANTERN = (-20, -21, F + 2)  # hanging from the barn floor
BARN_LANTERN = (-21, -17, 1)      # on the coop's north fence post: seen through the open door from the wheat
COOP_FENCES = [(-21, -19), (-21, -18), (-21, -17), (-22, -20), (-21, -20)]
HAY = [(-22, -23, 0), (-21, -23, 0), (-22, -22, 0), (-22, -23, 1)]
FILL = (-23, -24, -13, -13, -10)  # x0, y0, x1, y1, z_bottom of the earth put under the one-block terrain: its WEST
#                                   face (x -23) and SOUTH face (y -24) are the clean sections the cutaway cameras see
OAK = (-14, -17)                  # the village oak whose canopy would grow into the barn's east eave: taken out

# the cutaways of this set (CF.cut, before the cooker): lc_crane = the grass between the crane's column and the
# room's south wall + that wall's middle (the window into the room); lc_west = the barn floor's edge over the tube
CRANE_CUT = ([(x, y, -1) for x in range(-22, -17) for y in range(-30, -24)]
             + [(x, -24, z) for x in range(-22, -17) for z in range(F, F + 3)])
WEST_CUT = ([(-23, -18, BARN_FLOOR)]
            + [(x, y, -1) for x in range(-29, -23) for y in range(-20, -15)])
RIPE_ROWS = (-11, -10, -9)        # the farm's three southern rows of wheat all ripe (age 7): the hook and beat 2


def _barn(b):
    """The player's barn (after the vanilla plains_stable_2: oak log frame, stair roof with a plank ridge; walls of
    oak planks), its door open toward the wheat, the coop fences, the lantern on the corner post, hay, the
    trapdoor."""
    w = b.w
    x0, y0, x1, y1 = BARN
    log = ("oak_log", {"axis": "y"})
    for x in range(x0, x1 + 1):                                  # the floor (the module's hoppers replace 3 of it)
        for y in range(y0, y1 + 1):
            b.clear_plants(x, y)
            w.set(x, y, BARN_FLOOR, "oak_planks")
    posts = {(x0, y0), (x1, y0), (x0, y1), (x1, y1), (x0, -20), (x1, -20), (-21, y1), (-19, y1), (-20, y0)}
    for z in range(0, WALL_TOP + 1):
        for x in range(x0, x1 + 1):
            for y in (y0, y1):
                if (x, y) in posts:
                    w.set(x, y, z, *log)
                else:
                    w.set(x, y, z, "oak_planks")
        for y in range(y0 + 1, y1):
            for x in (x0, x1):
                if (x, y) in posts:
                    w.set(x, y, z, *log)
                else:
                    w.set(x, y, z, "oak_planks")
    # the door, open (a static block: the film never shuts it)
    dx, dy = DOOR
    w.set(dx, dy, 0, "oak_door", {"facing": "south", "half": "lower", "hinge": "right", "open": "true",
                                  "powered": "false"})
    w.set(dx, dy, 1, "oak_door", {"facing": "south", "half": "upper", "hinge": "right", "open": "true",
                                  "powered": "false"})
    # windows: two panes in the east wall, one each side of the south wall's post
    for c in ((x1, -18, 1), (x1, -22, 1), (-22, y0, 1), (-18, y0, 1)):
        w.set(c[0], c[1], c[2], "glass_pane")
    # the gables (north and south)
    for y in (y0, y1):
        for x in range(x0 + 1, x1):
            w.set(x, y, 4, "oak_planks")
        for x in range(x0 + 2, x1 - 1):
            w.set(x, y, 5, "oak_planks")
    # the roof: eaves at z 3 one block out, stepping in to the ridge at z 6; one block of overhang at both gables
    mid = (x0 + x1) // 2
    for y in range(y0 - 1, y1 + 2):
        for k, z in enumerate(range(WALL_TOP, WALL_TOP + 4)):
            xw, xe = x0 - 1 + k, x1 + 1 - k
            if xw < mid:
                w.set(xw, y, z, "oak_stairs", {"facing": "east", "half": "bottom", "shape": "straight",
                                               "waterlogged": "false"})
                w.set(xe, y, z, "oak_stairs", {"facing": "west", "half": "bottom", "shape": "straight",
                                               "waterlogged": "false"})
        w.set(mid, y, WALL_TOP + 3, "oak_planks")
    # inside: the coop's fences (the module puts the three hoppers in the floor at x -22, y -19..-17), the lantern on
    # the corner post, hay in the south-west corner, the open trapdoor over the ladder in the south-east
    for x, y in COOP_FENCES:
        w.set(x, y, 0, "oak_fence")
    b.torch(BARN_LANTERN, "lantern", {"hanging": "false"}, group="lc_barn")
    for c in HAY:
        w.set(c[0], c[1], c[2], "hay_block", {"axis": "y"})
    lx, ly = LADDER
    w.set(lx, ly, BARN_FLOOR, "oak_trapdoor", {"facing": "west", "half": "top", "open": "true", "powered": "false",
                                               "waterlogged": "false"})
    for x in range(x0 - 1, x1 + 2):                               # nothing grows against the walls
        for y in range(y0 - 1, y1 + 2):
            b.clear_plants(x, y)
            b.reserved.add((x, y))


def _earth_and_room(b):
    """The earth under the one-block terrain (dirt two blocks, then stone) in the box FILL, and the basement room
    dug into it: stone bricks, the barn floor its ceiling, the ladder up to the trapdoor, one hanging lantern."""
    w = b.w
    x0, y0, x1, y1, zb = FILL
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(zb, -1):
                if w.get(x, y, z) is None:
                    w.set(x, y, z, "dirt" if z >= -3 else "stone")
    rx0, ry0, rx1, ry1 = ROOM
    for x in range(rx0 - 1, rx1 + 2):                             # walls and floor, then the air
        for y in range(ry0 - 1, ry1 + 2):
            for z in range(F - 1, F + 3):
                if y == ry1 + 1:                                  # the front (y -19) is the machine's
                    continue
                w.set(x, y, z, "stone_bricks")
    for x in range(rx0, rx1 + 1):
        for y in range(ry0, ry1 + 1):
            for z in range(F, F + 3):
                w.set(x, y, z, None)
    lx, ly = LADDER
    for z in range(F, F + 3):
        w.set(lx, ly, z, "ladder", {"facing": "west", "waterlogged": "false"})
    b.torch(ROOM_LANTERN, "lantern", {"hanging": "true"}, group="lc_room")


def _anchors(b, out):
    """This film's own standing spots and look targets (lc_*), beside the module's cooker_* ones."""
    def put(name, pos, yaw=None):
        out[name] = b.anchor(name, pos, yaw)

    put("lc_strip_east", STRIP[0], village.yaw_to(STRIP[0], STRIP[-1]))
    put("lc_strip_stop", STRIP[-1], village.yaw_to(STRIP[-1], STRIP[0]))
    put("lc_door_out", (DOOR[0] + 0.5, DOOR[1] + 0.75), math.pi)            # facing south, into the barn
    put("lc_door_in", (DOOR[0] + 0.5, DOOR[1] - 1.0, 0.0), math.pi)
    put("lc_barn_mid", (-19.5, -19.5, 0.0), village.yaw_to((-19.5, -19.5), (-21.5, -18.0)))
    put("lc_ladder_foot", (LADDER[0] + 0.5, LADDER[1] + 0.5, float(F)), -math.pi / 2)   # facing east, the ladder
    put("lc_room_mid", (-20.0, -21.5, float(F)), 0.0)
    put("lc_room_west", (-21.5, -21.6, float(F)), 0.0)
    put("lc_ladder_top_target", (LADDER[0] + 0.5, LADDER[1] + 0.5, 0.0))
    put("lc_barn_door_target", (DOOR[0] + 0.5, DOOR[1] + 0.5, 1.0))
    put("lc_barn_lantern_target", (BARN_LANTERN[0] + 0.5, BARN_LANTERN[1] + 0.5, 1.35))
    put("lc_room_lantern_target", (ROOM_LANTERN[0] + 0.5, ROOM_LANTERN[1] + 0.5, ROOM_LANTERN[2] + 0.5))


STRIP = [(-10.6, -14.0), (-15.0, -14.1), (-20.9, -14.2)]      # Steve's walk along the strip from the village (east)


def lavachicken_set(b):
    """THE HOOK (village.build_village(edit=...)): the barn, the earth under it, the basement room, the cutaways,
    then engine.chickenfarm's machine (cooker LAST). Returns Village.sets["lavachicken"]."""
    from engine import sets
    tree = b.tree_at(*OAK)
    if tree is not None:
        sets.remove_tree(b, tree)
    _earth_and_room(b)
    _barn(b)
    b.allow("farm")                                # the southern rows of the village's wheat, ripe
    w = b.w
    for (x, y, z), sid in list(w.blocks.items()):
        if y in RIPE_ROWS and w._states[sid][0] == "wheat":
            w.set(x, y, z, "wheat", {"age": "7"})
    for x in range(-26, -9):                       # the strip and the crane's ground: no plants at the lenses
        for y in range(-15, -12):
            b.clear_plants(x, y)
    for x in range(-25, -14):
        for y in range(-31, -24):
            b.clear_plants(x, y)
            b.reserved.add((x, y))
    for c in CRANE_CUT + WEST_CUT:                 # nothing may float over a cut cell
        if c[2] == -1:
            b.clear_plants(c[0], c[1])
            b.reserved.add((c[0], c[1]))
    b.show_undersides(FILL[0] - 8, FILL[1] - 10, FILL[2] + 3, FILL[3] + 2)
    CF.cut(b, "lc_crane", CRANE_CUT)
    CF.cut(b, "lc_west", WEST_CUT)
    paths = {}
    paths["lc_strip"] = b.path("lc_strip", STRIP)
    paths["lc_ladder_to_window"] = b.path("lc_ladder_to_window", [
        (LADDER[0] + 0.5, LADDER[1] + 0.5, float(F)), (-18.6, -20.6, float(F)), (-19.0, -19.45, float(F))])
    res = CF.cooker(b, dispenser=DISPENSER, facing="east", front="south", length=LENGTH, tube=TUBE, coop=COOP)
    anchors = {}
    _anchors(b, anchors)
    out = dict(cooker=res, anchors=anchors, paths=paths, oak_removed=tree is not None)
    b.v.sets["lavachicken"] = out
    return out


def build_set(scene):
    """The village of "Lava Chicken": seed 1 with lavachicken_set in its hook, then chickenfarm.finish(v).
    Returns (Village, Cooker)."""
    v = village.build_village(scene, seed=1, edit=lavachicken_set)
    ck = CF.finish(v)
    return v, ck


# ------------------------------------------------------------------------------------------------------------------
# A SUGGESTED CAMERA FOR EVERY BEAT: dict(pos, target, lens, fstop[, pos1 / target1: where a move ends], focus,
# sky, what, see = cutaways it sees through). Each one rendered at 540x960 / 16 samples with --zones:
# out/test/lavachicken_set_<beat>_<what>[_<tag>].png (+ _zones.png)
# ------------------------------------------------------------------------------------------------------------------
CAMERAS = {
    "b01": dict(pos=(-12.45, -9.6, 2.05), target=(-21.0, -13.1, 1.35), pos1=(-13.45, -9.75, 2.05),
                target1=(-21.0, -14.6, 1.2), lens=28.0, fstop=2.8, focus=(-19.5, -15.8, 1.0), sky="dawn",
                what="hook"),
    "b02a": dict(pos=(-22.55, -9.35, 2.0), target=(-19.6, -15.5, 1.5), lens=35.0, fstop=2.0,
                 focus=(-21.5, -10.5, 1.7), focus1=(-19.5, -15.6, 1.1), sky="dawn", what="wheat"),
    "b02b": dict(pos=(-23.6, -13.9, 1.45), target=(-15.0, -14.1, 1.55), lens=50.0, fstop=2.8, sky="dawn",
                 what="farmer"),
    "b03": dict(pos=(-20.0, -29.0, 14.0), target=(-18.5, -6.0, 0.5), pos1=(-20.0, -29.0, F + 0.7),
                target1=(-20.0, -19.0, F + 0.6), lens=28.0, fstop=8.0, sky="dawn", what="crane",
                see=("lc_crane",)),
    "b04": dict(pos=(-20.25, -19.0, 2.15), target=(-21.45, -17.55, 0.05), lens=32.0, fstop=2.4, sky="dawn",
                what="coop"),
    "b05a": dict(pos=(-27.5, -17.5, -1.4), target=(-22.0, -17.5, -0.55), pos1=(-27.5, -17.5, -1.4),
                 target1=(-22.0, -17.5, -1.4), lens=65.0, fstop=4.0, sky="dawn", what="tube",
                 see=("lc_west", "cooker_west")),
    "b05b": dict(pos=(-19.0, -22.8, F + 0.62), target=(-19.0, -17.5, F + 0.66), lens=24.0, fstop=2.8,
                 focus=(-18.5, -17.5, F + 0.7), sky="under", what="egg"),
    "b05c": dict(pos=(-18.6, -20.25, F + 0.62), target=(-17.15, -17.5, F + 0.5), lens=50.0, fstop=2.0,
                 focus=(-17.15, -17.5, F + 0.7), sky="under", what="me"),
    "b06": dict(pos=(-18.3, -22.8, F + 0.65), target=(-19.6, -17.6, F + 0.6), lens=28.0, fstop=4.0, sky="under",
                what="nursery"),
    "b07": dict(pos=(-16.9, -17.5, F + 0.72), target=(-21.0, -17.5, F + 0.8), pos1=(-16.9, -17.5, F + 0.72),
                target1=(-21.0, -17.5, F + 1.45), lens=20.0, fstop=4.0, focus=(-17.7, -17.55, F + 0.7), sky="under",
                what="ceiling", see=("cooker_end",)),
    "b08": dict(pos=(-18.75, -17.55, F + 0.56), target=(-19.0, -19.4, F + 1.55), lens=24.0, fstop=5.6,
                sky="under", what="feed"),
    "b09": dict(pos=(-17.45, -19.7, F + 0.62), target=(-17.5, -17.8, F + 0.68), pos1=(-17.6, -19.75, F + 0.62),
                target1=(-20.5, -17.75, F + 0.68), lens=50.0, fstop=2.0, focus=(-17.5, -17.78, F + 0.7),
                focus1=(-20.5, -17.6, F + 0.7), sky="under", what="push"),
    "b10": dict(pos=(-21.3, -20.4, F + 0.6), target=(-19.74, -16.72, F + 0.62), lens=28.0, fstop=2.8,
                focus=(-20.5, -17.5, F + 0.7), sky="under", what="gary"),
    "b12": dict(pos=(-17.22, -17.58, F + 0.58), target=(-17.38, -20.6, F + 1.15), lens=24.0, fstop=4.0,
                focus=(-17.15, -20.75, F + 0.85), sky="under", what="take"),
    "b13": dict(pos=(-20.6, -19.45, F + 1.85), target=(-17.5, -20.75, F + 1.05), lens=45.0, fstop=4.0,
                focus=(-17.55, -20.6, F + 1.55), sky="under", what="hug"),
    "b14": dict(pos=(-17.42, -17.12, F + 0.6), target=(-17.5, -20.8, F + 1.45), lens=35.0, fstop=2.8,
                focus=(-17.5, -20.6, F + 1.6), sky="under", what="eat"),
    "b15": dict(pos=(-19.6, -19.5, F + 1.75), target=(-17.5, -20.8, F + 1.45), pos1=(-19.6, -19.5, F + 1.7),
                target1=(-17.5, -20.8, F + 0.95), lens=50.0, fstop=4.0, sky="under", what="inside"),
    "b16": dict(pos=(-21.7, -22.85, F + 0.75), target=(-17.6, -22.6, F + 1.3), target1=(-17.5, -19.4, F + 0.75),
                lens=40.0, fstop=2.8, focus=(-17.5, -22.5, F + 1.3), focus1=(-17.5, -18.6, F + 1.85), sky="under",
                what="ladder"),
    "b17": dict(pos=(-17.5, -22.2, F + 1.83), target=(-17.5, -18.6, F + 1.75), lens=50.0, fstop=4.0, sky="under",
                what="sign"),
    "b18": dict(pos=(-16.85, -17.55, F + 0.68), target=(-19.8, -18.12, F + 0.8), lens=20.0, fstop=2.8,
                focus=(-18.5, -17.4, F + 0.7), sky="under", what="seeds", see=("cooker_end",)),
    "b19": dict(pos=(-16.65, -17.5, F + 0.74), target=(-18.5, -17.5, F + 0.78), lens=50.0, fstop=2.8,
                focus=(-18.5, -17.5, F + 0.75), sky="under", what="profile", see=("cooker_end",)),
    "b20": dict(pos=(-17.5, -21.2, F + 0.72), target=(-17.5, -17.85, F + 0.7), lens=100.0, fstop=2.0,
                sky="under", what="closeup"),
}
CAMERAS["b11"] = dict(CAMERAS["b10"], what="poof")
CAMERAS["b03e"] = dict(CAMERAS["b03"], sky="under", what="crane_under")
CAMERAS["b03s"] = dict(CAMERAS["b03"], what="switch_dawn")            # the sky change, both sides of it
CAMERAS["b03su"] = dict(CAMERAS["b03"], sky="under", what="switch_under")
GRASS_EDGE = (-20.0, -24.0, 0.0)  # the top of the section the crane descends past (the sky change: when it leaves)

# torch levels and film-local lights as the stills were rendered (Stage.lights keywords)
LIGHTS = {
    "farm": dict(scale=1.0, near=(-19.5, -16.0, 1.0), radius=24.0),
    "barn": dict(scale=1.0, near=(-19.5, -19.0, 1.0), radius=16.0),
    "under": dict(scale=0.0, groups={"lc_room": 1.0}),
}

# film-local shadowless fills (props.make_light("fill")), each keyed visible in the shots that name it only (a
# hidden light is in no frame's stamp): name -> dict(pos, watts, color)
FILLS = {
    # beat 5a: the tube is in a one-block slot of the section, in the shade of the barn and the soil: a soft light
    # in front of the section lifts it (the game draws a cut-away nothing: this is the cutaway's own light)
    "tube": dict(pos=(-24.6, -17.5, -1.3), watts=80.0, color=(1.0, 0.97, 0.92)),
}


def fill(st, v, name, shots, spec=None):
    """A film-local shadowless fill light FILLS[name] (or spec) on in the given shots / (first, last) spans only.
    One light per name and Stage (built on first use, kept in st.cast-like st._lc_fills). Returns it."""
    from engine import props
    reg = st.__dict__.setdefault("_lc_fills", {})
    spec = dict(FILLS[name] if spec is None else spec)
    lamp = reg.get(name)
    if lamp is None:
        lamp = reg[name] = props.make_light("fill", v.collection)
        lamp.name = "lc_fill_" + name
        lamp.location = spec["pos"]
        lamp.data.color = spec.get("color", (1.0, 1.0, 1.0))
        lamp.data.energy = spec["watts"]
        lamp.visible_camera = False
        st.key(lamp, "hide_render", 1, True)
    for s in shots:
        a, b = (s.frame_start, s.frame_end) if hasattr(s, "frame_start") else (int(s[0]), int(s[1]))
        st.key(lamp, "hide_render", a, False)
        st.key(lamp, "hide_render", b + 1, True)
    return lamp


def sign_written(st, ck, frame):
    """OPTION (not the story's default): the east sign's words 'Lava / Chicken' appear on `frame` (the farmer edits
    the sign, as a player can at any time); before it the board is blank. Keys the text object's hide_render (it is
    no cast member: nothing else keys it). The story's default keeps the words in the set from the start and soft
    or out of frame until beat 16."""
    st.key(ck.sign, "hide_render", 1, True)
    st.key(ck.sign, "hide_render", int(frame), False)
    return ck.sign


# ------------------------------------------------------------------------------------------------------------------
# scouting: one build per sky, one shot per beat, stand-ins as the beat's picture says
# ------------------------------------------------------------------------------------------------------------------
TEST_DIR = os.path.join(ROOT, "out", "test")


class Scout:
    """One scene: the set, a Stage with SKIES (sky = the active one), a Film with a one-frame lead-in (Stage
    .see_through keys a cutaway visible on the film's first frame), the cooker registered. For stills only."""

    def __init__(self, sky="dawn", res=(540, 960), samples=16, threads=2):
        import bpy

        from engine import look, shots
        from films import lookdev as L
        self.bpy = bpy
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scene = bpy.context.scene
        look.setup_render(self.scene, res=res, samples=samples, threads=threads)
        t = time.time()
        self.v, self.ck = build_set(self.scene)
        self.A = self.v.anchors
        self.film = shots.Film(self.scene, fps=FPS)
        self.st = L.Stage(self.scene, self.film, self.v, skies=SKIES, sky=sky)
        self.ck.register(self.st)
        self.st.shot("_lead", 1.0 / FPS, sky=sky)
        self.sky = sky
        print("[lavachicken_set] built in %.1f s (sky %s)" % (time.time() - t, sky), flush=True)

    def render(self, frame, name, zones=True):
        """Render `frame` to out/test/<name>.png (+ _zones.png). Returns the path."""
        from PIL import Image

        from engine import post
        os.makedirs(TEST_DIR, exist_ok=True)
        path = os.path.join(TEST_DIR, name + ".png")
        self.film.goto(frame)
        self.scene.render.filepath = path[:-4] + "_part"
        self.scene.render.use_file_extension = True
        t = time.time()
        self.bpy.ops.render.render(write_still=True)
        os.replace(path[:-4] + "_part.png", path)
        if zones:
            with Image.open(path) as im:
                post.draw_zones(im.convert("RGB")).save(path[:-4] + "_zones.png")
        print("[lavachicken_set] %s (frame %d, sky %s) %.1f s" % (path, frame, self.sky, time.time() - t), flush=True)
        return path


def _cam(sc, s, beat, moving=True, **over):
    """CAMERAS[beat] on shot s: its move (pos -> pos1) when it has one, its focus (default the target), the
    cutaways it sees through. Returns the spec used."""
    c = dict(CAMERAS[beat], **over)
    s.lens(c["lens"], c.get("fstop", 2.8))
    if moving and ("pos1" in c or "target1" in c):
        s.move(c["pos"], c["target"], c.get("pos1", c["pos"]), c.get("target1", c["target"]), ease="linear")
    else:
        s.move(c["pos"], c["target"])
    s.focus(c.get("focus", c["target"]))
    if moving and "focus1" in c:                   # a rack focus over the shot
        s.focus(c["focus1"], at_s=s.film.seconds(s.frame_start + (s.frame_end - s.frame_start) // 3), rack_s=0.5)
    for cut in c.get("see", ()):
        sc.st.see_through(s, cut)
    return c


def _chick(sc, name, variant="temperate"):
    return CF.add_chicken(sc.st, name, baby=True, variant=variant)


def _hen(sc, name, variant="temperate"):
    return CF.add_chicken(sc.st, name, baby=False, variant=variant)


def _farmer(sc):
    return CF.add_farmer(sc.st, "farmer")


def _under(sc, s, extra=()):
    """Below the ground: no village light but the room's lantern; the machine's lava lights at their own level."""
    sc.st.lights(s, extra=extra, **LIGHTS["under"])
    sc.st.use(s, sc.ck.chest, sc.ck.lava)


def _up(p, dz):
    return (p[0], p[1], p[2] + dz)


def _eyes(c, f):
    return tuple(c.eye_point(f))


def _chicks_in_slot(sc, s, spots, look=None):
    """The four chicks of the slot on their spots: {name: (variant, anchor or point, yaw)}."""
    f0 = s.frame_start
    out = {}
    for name, (variant, spot, yaw) in spots.items():
        c = _chick(sc, name, variant)
        p = sc.A[spot] if isinstance(spot, str) else spot
        c.place(f0, p, sc.v.yaws.get(spot, 0.0) if yaw is None else yaw)
        sc.st.use(s, c)
        out[name] = c
    return out


TO_ROOM = 0.0                      # a chick's yaw facing the room (south, -Y): characters face -Y at yaw 0
TO_EAST = math.pi / 2.0            # facing +X (yaw: rotation about Z; -Y rotated +90 degrees is +X)
TO_WEST = -math.pi / 2.0


def stage_b01(sc, s):
    """Beat 1, the hook: nobody in shot; low in the wheat's southern row at its east end, a slow push west."""
    _cam(sc, s, "b01")
    sc.st.lights(s, **LIGHTS["farm"])
    return [(s.frame_end - 2, "")], {"door": CAMERAS["b01"]["focus"], "lantern": sc.A["lc_barn_lantern_target"]}


def stage_b02a(sc, s):
    """Beat 2a, 'Wheat. A barn.': ears close at frame-left (sharp), the barn's open door at frame-right."""
    _cam(sc, s, "b02a")
    sc.st.lights(s, **LIGHTS["farm"])
    return [(s.frame_start + 2, ""), (s.frame_end - 1, "door")], {"ear": CAMERAS["b02a"]["focus"],
                                                                "door": sc.A["lc_barn_door_target"]}


def stage_b02b(sc, s):
    """Beat 2b: the bearded farmer walks along the strip toward the lens, seeds in his right hand."""
    from engine import animals
    f0 = s.frame_start
    me = _farmer(sc)
    path = sc.v.paths["lc_strip"]
    start = (path[-1][0] + 4.0, path[-1][1], path[-1][2])
    me.place(f0, start, village.yaw_to(start, path[-1]))
    me.walk(f0, [start, path[-1]])
    animals.hand_item(me, "wheat_seeds", f0, s.frame_end + 1)
    sc.st.use(s, me)
    _cam(sc, s, "b02b", focus=me.head)
    sc.st.lights(s, **LIGHTS["farm"])
    f = f0 + 12
    return [(f, "")], {"farmer": _eyes(me, f)}


def stage_b03(sc, s):
    """Beat 3, the crane: start (over the barn to the wheat) and end (the room through the section's window)."""
    _cam(sc, s, "b03")
    sc.st.lights(s, **LIGHTS["farm"])
    sc.st.use(s, sc.ck.chest, sc.ck.lava)
    chicks = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_front", TO_ROOM),
                                     "gary": ("warm", "cooker_chick_1_front", TO_ROOM),
                                     "y1": ("temperate", "cooker_chick_2_back", TO_ROOM + 0.4),
                                     "y2": ("temperate", "cooker_chick_3_front", TO_ROOM - 0.3)})
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {"slot": sc.A["cooker_ceiling_target"]}


def stage_b03e(sc, s):
    """Beat 3's crane under the 'under' sky: the end of the descent (the room through the section's window)."""
    fr, heroes = stage_b03(sc, s)
    return [fr[1]], heroes


def crane_switch_frame(scene, s, edge=GRASS_EDGE):
    """The first frame of the crane shot s on which the grass edge of the section (GRASS_EDGE) has left the top of
    the frame (the story's frame for st.sky_change(frame, 'under')). Evaluates the shot's camera frame by frame."""
    for f in range(s.frame_start, s.frame_end + 1):
        scene.frame_set(f)
        x, y, front = project(scene, scene.camera, edge)
        if front and y < 0.0:
            return f
    return None


def _switch(s, k):
    """A frame evaluated after the build: the crane's switch frame + k."""
    def at(sc):
        sw = crane_switch_frame(sc.scene, s)
        print("[lavachicken_set] crane: the grass edge leaves the top of the frame on frame %d (shot %d-%d)"
              % (sw, s.frame_start, s.frame_end))
        return sw + k
    return at


def stage_b03s(sc, s):
    """Beat 3's sky change: frames switch - 1 and switch (dawn build); see stage_b03su for the under side."""
    stage_b03(sc, s)
    return [(_switch(s, -1), "a"), (_switch(s, 0), "b")], {"edge": GRASS_EDGE}


def stage_b03su(sc, s):
    """Beat 3's sky change, the under side: frames switch and switch + 1."""
    stage_b03(sc, s)
    return [(_switch(s, 0), "b"), (_switch(s, 1), "c")], {"edge": GRASS_EDGE}


def stage_b04(sc, s):
    """Beat 4: the coop inside the barn, three hens in the floor hoppers behind the fences, Mom in profile; seen from
    the south-east over the fence's top rail (at hen height the rails cross their heads)."""
    f0 = s.frame_start
    mom = _hen(sc, "mom")
    brown = _hen(sc, "brown", "warm")
    hen3 = _hen(sc, "hen3")
    mom.place(f0, sc.A["cooker_hen_center"], 2.356)              # facing north-east: profile to the lens
    brown.place(f0, sc.A["cooker_hen_front_1_center"], 0.785)    # facing south-east, nearest the lens
    hen3.place(f0, sc.A["cooker_hen_back_1_center"], TO_WEST)
    sc.st.use(s, mom, brown, hen3)
    _cam(sc, s, "b04", focus=mom.head)
    sc.st.lights(s, **LIGHTS["barn"])
    f = f0 + 2
    return [(f, "")], {"mom": _eyes(mom, f), "brown": _eyes(brown, f)}


def stage_b05a(sc, s):
    """Beat 5a: the tube, from the west through the soil's section: the tilt down ends above the dispenser."""
    f0 = s.frame_start
    mom = _hen(sc, "mom")
    mom.place(f0, sc.A["cooker_hen_center"], TO_EAST + math.pi / 2.0)
    sc.st.use(s, mom)
    _cam(sc, s, "b05a")
    sc.st.lights(s, **LIGHTS["barn"])
    fill(sc.st, sc.v, "tube", [s])
    sc.st.use(s, sc.ck.chest, sc.ck.lava)
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {"tube": sc.A["cooker_hen_center"]}


def stage_b05b(sc, s):
    """Beat 5b: the egg crosses the slot left to right, the burst at the end wall, the newborn on the slab (the
    camera at its start: the push in to the newborn is b05c)."""
    f0 = s.frame_start
    others = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1_back", TO_ROOM),
                                     "y1": ("temperate", "cooker_chick_2_front", TO_ROOM + 0.3),
                                     "y2": ("temperate", "cooker_chick_3_back", TO_ROOM - 0.4)})
    me = _chick(sc, "me")
    sc.st.use(s, me)
    _cam(sc, s, "b05b", moving=False)
    _under(sc, s)
    r = sc.ck.fire(f0 + 6, chick=me, others=list(others.values()), camera=s, stage=sc.st, shot=s)
    fl, fh = r["frame_launch"], r["frame_hit"]
    return [(fl + 3, "egg"), (fh + 2, "hatch")], {"newborn": sc.A["cooker_wall_target"],
                                                  "mouth": sc.A["cooker_dispenser_target"],
                                                  "gary": _up(sc.A["cooker_chick_1_back"], 0.3)}


def stage_b05c(sc, s):
    """Beat 5b's end ('That's how you get a me'): pushed in on the newborn at the end wall, turned to the lens."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-17.15, -17.5, F + 0.5), -0.45),
                                 "y2": ("temperate", "cooker_chick_3_back", TO_ROOM - 0.4),
                                 "y1": ("temperate", "cooker_chick_2_front", TO_ROOM + 0.3)})
    _cam(sc, s, "b05c")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.3)}


def stage_b06(sc, s):
    """Beat 6: the nursery whole from the room: Gary at the west end, two yellow chicks, the narrator east."""
    _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1", TO_ROOM + 0.3),
                            "y1": ("temperate", "cooker_chick_2_back", TO_ROOM - 0.5),
                            "y2": ("temperate", "cooker_chick_3", TO_ROOM + 0.6),
                            "me": ("temperate", "cooker_chick_4_front", TO_ROOM - 0.25)})
    _cam(sc, s, "b06")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"slot": sc.A["cooker_ceiling_target"]}


def stage_b07(sc, s):
    """Beat 7: inside the gap from the end wall's column, the ceiling over the narrator, a tilt up."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-17.65, -17.55, F + 0.5), TO_EAST - 0.4),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM),
                                 "y2": ("temperate", "cooker_chick_3_front", TO_EAST)})
    _cam(sc, s, "b07")
    _under(sc, s)
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.3)}


def stage_b08(sc, s):
    """Beat 8: from inside the slot's front half: the farmer at the window, seeds, his face lit by the lava."""
    from engine import animals
    f0 = s.frame_start
    ch = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_2_back", TO_ROOM),
                                 "y1": ("temperate", "cooker_chick_2_front", TO_ROOM)})
    me = _farmer(sc)
    w = sc.A["cooker_window_2"]
    me.place(f0, w, sc.v.yaws["cooker_window_2"])
    me.look_at(f0, _up(sc.A["cooker_chick_2_back"], 0.2), ease=0)
    animals.hand_item(me, "wheat_seeds", f0, s.frame_end + 1)
    sc.st.use(s, me)
    _cam(sc, s, "b08", focus=me.head)
    _under(sc, s)
    sc.ck.feed(me, ch["gary"], f0 + 6, camera=s)
    f = f0 + 9
    return [(f, "")], {"farmer": _eyes(me, f)}


def stage_b09(sc, s):
    """Beat 9: the narrator in profile at the east end, a push along the slot to Gary at the west end."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_front", TO_WEST),
                                 "gary": ("warm", "cooker_chick_1_front", TO_ROOM + 0.3),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM)})
    _cam(sc, s, "b09")
    _under(sc, s)
    return [(s.frame_start + 1, "start"), (s.frame_end - 1, "end")], {
        "me": _up(ch["me"].pos_at(s.frame_start), 0.3), "gary": _up(ch["gary"].pos_at(s.frame_start), 0.3)}


def stage_b10(sc, s):
    """Beat 10: close on Gary at the west end through the glass, the yellow chicks shrinking away to the right."""
    ch = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1", sc.ck.tip_yaw("end")),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM + 0.3),
                                 "y2": ("temperate", "cooker_chick_3_front", TO_ROOM - 0.3),
                                 "me": ("temperate", "cooker_chick_4", TO_ROOM)})
    _cam(sc, s, "b10")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"gary": _up(ch["gary"].pos_at(s.frame_start), 0.3)}


def stage_b11(sc, s):
    """Beat 11: the same camera locked: Gary grows (one frame), burns one tick later, tips along the slot."""
    f0 = s.frame_start
    ch = _chicks_in_slot(sc, s, {"gary": ("warm", "cooker_chick_1", sc.ck.tip_yaw("end")),
                                 "y1": ("temperate", "cooker_chick_2_back", TO_ROOM + 0.3),
                                 "y2": ("temperate", "cooker_chick_3_front", TO_ROOM - 0.3),
                                 "me": ("temperate", "cooker_chick_4", TO_ROOM)})
    big = _hen(sc, "gary_big", "warm")
    sc.st.use(s, big)
    _cam(sc, s, "b11")
    _under(sc, s)
    g = CF.grow_up(ch["gary"], big, f0 + 4, since=f0)
    c = sc.ck.cook(big, CF.next_tick(g), camera=s, village=sc.v, stage=sc.st, shot=s)
    return [(g, "grown"), (CF.next_tick(g) + 6, "burn")], {"gary": _up(sc.A["cooker_chick_1"], 0.3)}


def stage_b12(sc, s):
    """Beat 12: from inside the slot at the east end, the farmer takes the cooked chicken out of the chest."""
    f0 = s.frame_start
    _chicks_in_slot(sc, s, {"y1": ("temperate", "cooker_chick_3_front", TO_ROOM + 0.3),
                            "me": ("temperate", "cooker_chick_4_back", TO_ROOM - 0.2)})
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"])
    me.look_at(f0, (-17.5, -20.0, F - 0.2), ease=0)
    t = sc.ck.take(me, f0 + 2)
    me.look_at(t["hold"] + 2, (-17.4, -19.0, F + 0.9), ease=6)
    sc.st.use(s, me)
    _cam(sc, s, "b12")
    _under(sc, s)
    f = t["hold"] + 6
    return [(f, "")], {"farmer": _eyes(me, f), "drumstick": CAMERAS["b12"]["focus"]}


def stage_b13(sc, s):
    """Beat 13: the farmer three-quarter front from his left, the drumstick lifted to his mouth."""
    f0 = s.frame_start
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"] + 0.45)   # turned a little west
    me.look_at(f0, (-18.3, -19.0, F + 1.35), ease=0)            # at the drumstick's height, toward the slot
    me.hold("cooked_chicken", frame=f0)
    sc.st.use(s, me)
    _cam(sc, s, "b13")
    _under(sc, s)
    e = CF.consume(me, f0 + 8, camera=s, village=sc.v)
    return [(f0 + 4, ""), (f0 + 14, "lift")], {"farmer": _eyes(me, f0 + 4)}


def stage_b14(sc, s):
    """Beat 14: back inside the slot, over the soft narrator up at his face, eating, the crumbs falling."""
    f0 = s.frame_start
    from engine import fx
    fx.stop_particles(f0)
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-17.25, -17.82, F + 0.5), TO_ROOM + 0.3)})
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"])
    me.look_at(f0, (-17.45, -20.1, F + 0.9), ease=0)
    me.hold("cooked_chicken", frame=f0)
    e = CF.consume(me, f0, camera=s, village=sc.v)
    sc.st.use(s, me)
    _cam(sc, s, "b14", focus=me.head)
    _under(sc, s)
    f = f0 + 22
    return [(f, "")], {"farmer": _eyes(me, f), "me": _up(ch["me"].pos_at(f0), 0.3)}


def stage_b15(sc, s):
    """Beat 15: the room on beat 13's axis, tighter: the hand empty, the tilt down to his stomach."""
    f0 = s.frame_start
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_chest_stand"], sc.v.yaws["cooker_chest_stand"])
    me.hold(None, frame=f0)
    me.look_at(f0, (-17.45, -19.0, F + 1.4), ease=0)
    sc.st.use(s, me)
    _cam(sc, s, "b15", focus=me.head)
    _under(sc, s)
    return [(f0 + 1, "start"), (s.frame_end - 1, "end")], {"farmer": _eyes(me, f0 + 1)}


def stage_b16(sc, s):
    """Beat 16: knee height in the room: the farmer turns to the ladder beside the chest and goes up; the camera
    settles on the chest in the floor and the east sign above it (start: the ladder; end: the sign)."""
    f0 = s.frame_start
    me = _farmer(sc)
    me.place(f0, sc.A["lc_ladder_foot"], sc.v.yaws["lc_ladder_foot"])
    me.hold(None, frame=f0)
    sc.st.use(s, me)
    _cam(sc, s, "b16")
    _under(sc, s)
    return [(f0 + 1, "start"), (s.frame_end - 1, "end")], {"sign": sc.A["cooker_sign_target"],
                                                            "ladder": sc.A["lc_ladder_foot"]}


def stage_b17(sc, s):
    """Beat 17: the sign insert, straight on: 'Lava' / 'Chicken', the lava's glow behind and below the board."""
    _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_back", TO_ROOM)})
    _cam(sc, s, "b17")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"sign": sc.A["cooker_sign_target"]}


def stage_b18(sc, s):
    """Beat 18: from the end wall's column, the narrator at the back of slab 3, the farmer's seed swing beyond it."""
    from engine import animals
    f0 = s.frame_start
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", (-18.5, -17.4, F + 0.5), 0.6)})
    me = _farmer(sc)
    me.place(f0, sc.A["cooker_window_2"], sc.v.yaws["cooker_window_2"])
    me.look_at(f0, _up(ch["me"].pos_at(f0), 0.2), ease=0)
    animals.hand_item(me, "wheat_seeds", f0, s.frame_end + 1)
    sc.st.use(s, me)
    _cam(sc, s, "b18")
    _under(sc, s)
    sc.ck.feed(me, ch["me"], f0 + 4, camera=s)
    f = f0 + 7
    return [(f, "")], {"me": _up(ch["me"].pos_at(f), 0.3), "hand": tuple(me.item_point("right", f))}


def stage_b19(sc, s):
    """Beat 19: the narrator in near-profile on slab 3 (turned 25 degrees to the lens), the sliver over its back."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_3", TO_ROOM + math.radians(25.0)),
                                 "gary2": ("temperate", "cooker_chick_1_back", TO_ROOM)})
    _cam(sc, s, "b19")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.3)}


def stage_b20(sc, s):
    """Beat 20: the close-up through the glass at the narrator's eye level, 100 mm."""
    ch = _chicks_in_slot(sc, s, {"me": ("temperate", "cooker_chick_4_front", TO_ROOM)})
    _cam(sc, s, "b20")
    _under(sc, s)
    return [(s.frame_start + 2, "")], {"me": _up(ch["me"].pos_at(s.frame_start), 0.25)}


SECONDS = {"b02a": 1.3, "b16": 1.5, "b01": 2.0, "b03": 2.4, "b03e": 2.4, "b03s": 2.4, "b03su": 2.4, "b05a": 1.3, "b05b": 1.5, "b07": 1.5, "b09": 1.5, "b11": 2.0, "b12": 1.6,
           "b14": 1.4, "b15": 1.0}
STAGES = {b: globals()["stage_" + b] for b in CAMERAS}


def project(scene, cam, point):
    """(x %, y % from the top) of a world point in the camera's frame, and whether it is in front of the lens."""
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    co = world_to_camera_view(scene, cam, Vector(point))
    return 100.0 * co.x, 100.0 * (1.0 - co.y), co.z > 0.0


def _report(sc, beat, frame, heroes):
    cam = sc.scene.camera
    for label, p in heroes.items():
        x, y, front = project(sc.scene, cam, p)
        flag = "" if (8 <= x <= 82 and 14 <= y <= 60 and front) else "   (outside the safe area)"
        print("[lavachicken_set]   %-10s x %5.1f %%  y %5.1f %%%s" % (label, x, y, flag), flush=True)


def stills(beats, res=(540, 960), samples=16, threads=2, suffix="", dry=False, frames=None, zones=True):
    """Stage and render the proof stills of these beats: one build per sky, one shot per beat.
    out/test/lavachicken_set_<beat>_<what>[_<tag>]<suffix>.png (+ _zones.png). frames: {beat: [tags]}."""
    from engine import fx
    by_sky = {}
    for b in beats:
        by_sky.setdefault(CAMERAS[b]["sky"], []).append(b)
    paths = []
    for sky, bs in by_sky.items():
        sc = Scout(sky, res=res, samples=samples, threads=threads)
        staged = []
        for b in bs:
            s = sc.st.shot(b, SECONDS.get(b, 1.0), sky=sky)
            fx.stop_particles(s.frame_start)
            fr, heroes = STAGES[b](sc, s)
            staged.append((b, fr, heroes))
        sc.st.finish()
        for b, fr, heroes in staged:
            for f, tag in fr:
                if frames and b in frames and tag not in frames[b]:
                    continue
                if callable(f):
                    f = f(sc)
                name = "lavachicken_set_%s_%s%s%s" % (b, CAMERAS[b]["what"], ("_" + tag) if tag else "", suffix)
                sc.film.goto(f)
                cp = tuple(sc.scene.camera.matrix_world.translation)
                print("[lavachicken_set] %s frame %d camera (%.2f, %.2f, %.2f)" % (b, f, cp[0], cp[1], cp[2]))
                _report(sc, b, f, heroes)
                if dry:
                    continue
                paths.append(sc.render(f, name, zones=zones))
        sc.bpy.ops.wm.read_factory_settings(use_empty=True)
    return paths


# ------------------------------------------------------------------------------------------------------------------
# the self-test (numbers, no render): $BPY -m films.lavachicken_set
# ------------------------------------------------------------------------------------------------------------------
THIN = ("_fence", "_fence_gate", "lantern", "iron_bars", "torch", "_pane", "_sign", "ladder", "_trapdoor",
        "pressure_plate", "short_grass", "tall_grass", "poppy", "dandelion", "oxeye_daisy", "cornflower", "wheat")
NOT_STANDING = ("_target", "_center", "_cam")
FLAMMABLE = ("_planks", "_log", "_wood", "_wool", "_fence", "_fence_gate", "_sign", "_stairs", "chest", "hay_block",
             "_door", "_trapdoor", "ladder", "_slab")


def block_at(v, c):
    """The block id at a cell, cutaway cells included (they are out of the World, in meshes of their own)."""
    bid = v.world.block_id(*c)
    if bid is not None:
        return bid
    for got in v.sets.get(CF._CUTS, {}).values():
        if c in got:
            return v.world._states[got[c]][0]
    return None


def cut_cells(v):
    """{cell: cutaway name} of every cutaway cell of the set (their blocks live in meshes of their own)."""
    out = {}
    for name, got in v.sets.get(CF._CUTS, {}).items():
        for c in got:
            out[c] = name
    return out


def _solid(w, cuts, x, y, z, seen=()):
    """Is the point inside something solid: a World block (thin ones excepted; bottom slabs by their lower half,
    hoppers by their bowl floor) or a cutaway cell the camera does not see through."""
    c = (int(math.floor(x)), int(math.floor(y)), int(math.floor(z)))
    if c in cuts:
        return cuts[c] not in seen
    if not w.is_solid(*c):
        return False
    bid, props = w.get(*c)
    if bid.endswith(THIN):
        return False
    props = props or {}
    if bid.endswith("_slab") and props.get("type", "bottom") == "bottom":
        return z - c[2] < 0.5 - 1e-6
    if bid == "hopper":
        return z - c[2] < CF.HOPPER_BOWL - 1e-6
    return True


def check(verbose=True):
    """Build the set and test it: the village's own checks, every standing anchor of the set (lc_*, cooker_*) on
    solid ground with the body free (a chick 0.4, a hen 0.7, a player 1.8; cutaway cells count as solid), every
    camera position (pos, pos1) outside every block and every cutaway it does not see through, the cutaways and
    the lights the beats need, no flammable block next to the lava (the barn's floor and the sign row included).
    Returns the list of failures."""
    import bpy

    from engine import quick
    bad = []
    say = print if verbose else (lambda *a: None)
    t = time.time()
    scene = quick.reset()
    v, ck = build_set(scene)
    w = v.world
    faces = sum(len(o.data.polygons) for o in scene.objects if o.type == "MESH")
    say("[lavachicken_set] built in %.1f s: %d faces" % (time.time() - t, faces))
    for p in v.validate() + list(v.edit_problems):
        bad.append("village: " + p)
    cuts = cut_cells(v)
    # 1. anchors
    n_ok = 0
    for name, (x, y, z) in sorted(v.anchors.items()):
        if not name.startswith(("lc_", "cooker_")) or name.endswith(NOT_STANDING):
            continue
        tall = 0.4 if "_chick_" in name else 1.8
        under = _solid(w, cuts, x, y, z - 0.05)
        body = [round(zz - z, 2) for zz in (z + 0.05, z + tall / 2.0, z + tall - 0.05) if _solid(w, cuts, x, y, zz)]
        if not under or body:
            bad.append("anchor %s at %s: %s" % (name, tuple(round(c, 2) for c in (x, y, z)),
                                               "nothing solid under it" if not under else "body in a block at %s" % body))
        else:
            n_ok += 1
    say("[lavachicken_set] standing anchors on solid ground, body free: %d" % n_ok)
    # 2. cameras
    n = 0
    for beat, c in sorted(CAMERAS.items()):
        see = c.get("see", ())
        for key in ("pos", "pos1"):
            if key not in c:
                continue
            n += 1
            x, y, z = c[key]
            cell = (int(math.floor(x)), int(math.floor(y)), int(math.floor(z)))
            if cell in cuts and cuts[cell] not in see:
                bad.append("camera %s %s %s is inside the cutaway %s, which it does not see through" % (
                    beat, key, c[key], cuts[cell]))
            elif cell not in cuts and _solid(w, cuts, x, y, z):
                bad.append("camera %s %s %s is inside %s" % (beat, key, c[key], w.block_id(*cell)))
        for cut in see:
            if cut not in v.cutaways:
                bad.append("camera %s sees through %s, which does not exist" % (beat, cut))
    say("[lavachicken_set] camera positions checked: %d (%d beats)" % (n, len(CAMERAS)))
    # 3. the lava's neighbours: nothing flammable beside it or above it within 3 (LavaFluid.randomTick), the sign
    #    row excepted where stone caps it (the module's own check covers the machine; this one sees the barn)
    for (x, y, z) in ck.cells["lava"]:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (0, 1):
                    bid = block_at(v, (x + dx, y + dy, z + dz)) or ""
                    if bid.endswith(FLAMMABLE) and not (bid == "oak_sign" and dz == 0):
                        bad.append("flammable %s next to the lava at %s" % (bid, (x + dx, y + dy, z + dz)))
                above = [block_at(v, (x + dx, y + dy, z + k)) for k in (1, 2, 3)]
                if above[0] is None:
                    bad.append("air over the lava's neighbour column %s: the lava's random tick could reach the barn"
                               % ((x + dx, y + dy, z + 1),))
    # 4. what the beats need
    for name in ("lc_crane", "lc_west", "cooker_end", "cooker_west", "cooker_back", "cooker_glass"):
        if not v.cutaways.get(name):
            bad.append("cutaway %s missing or empty" % name)
    for g in ("lc_room", "lc_barn"):
        if not v.lights.get(g):
            bad.append("light group %s missing" % g)
    if ck.sign is None:
        bad.append("the sign's text is missing")
    if v.sets["lavachicken"]["oak_removed"] is not True:
        bad.append("the oak at %s was not taken out" % (OAK,))
    say("[lavachicken_set] cutaways %s" % sorted(k for k in v.cutaways if k.startswith(("lc_", "cooker_"))))
    for b_ in bad:
        print("[lavachicken_set] FAIL " + b_)
    print("[lavachicken_set] check %s (%d failures)" % ("ok" if not bad else "FAILED", len(bad)))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bad


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args == ["check"]:
        sys.exit(1 if check() else 0)
    res, samples, suffix, dry, beats, only, zones = (540, 960), 16, "", False, [], {}, True
    it = iter(args)
    for a in it:
        if a == "--res":
            res = tuple(int(c) for c in next(it).split("x"))
        elif a == "--samples":
            samples = int(next(it))
        elif a == "--suffix":
            suffix = next(it)
        elif a == "--dry":
            dry = True
        elif a == "--no-zones":
            zones = False
        elif ":" in a:
            b, tags = a.split(":", 1)
            beats.append(b)
            only[b] = ["" if t == "main" else t for t in tags.split(",")]
        else:
            beats.append(a)
    stills(beats, res=res, samples=samples, suffix=suffix, dry=dry, frames=only or None, zones=zones)
