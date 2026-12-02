"""The Crammys, sequence GOLD: the bandstand on the village square in golden light, before the party. Beats 1-6
(shots gd01_everyone, gd02_zuri, gd03_kai, gd04_sunny, gd05_trophy, gd06_line), sky "gold". One function per shot;
the contract is in films/crammys_common.py (tags "gd...", C.actor, C.cam, C.lights, C.hold, C.present, st.use /
st.hero). STUB by the lead director (gd06's totem and C.hold's end corrected after the two checks of the plan):
every shot below builds and renders; its staging is engine/music's worked
example (tools/music_proof.py shot_b1 .. shot_b6) through the C helpers, filmed by the set builder's cameras
(films/crammys_set.py CAMERAS b01-b06). Make it a film: the words, the timing, the faces, the cuts.

THE PLACE (engine/music.py bandstand, films/crammys_common.py "Coordinates"): the stage faces WEST; the cameras stand
in the corridor west of it looking east; the front row of note blocks at x -8 (Sunny's on a PUMPKIN at y -2, Kai's
on GOLD at y 1, Zuri's on WHITE WOOL at y 2), the jukebox (-7, 0, 1) behind the gap at y 0, the pedestal with the
totem at (-9, -1) before the stage, the lantern posts (-8, +-3). The cast's spots are the band's anchors: C.P("zuri"),
"kai", "sunny", "noor", "alex_post", "steve_front", "steve_kai", "steve_foot", "line_1".."line_5"; look targets
C.P("note_kai_target"), "jukebox_top_target", "last_lantern_target".
THE SKY "gold": the sun low in the SOUTH-WEST (az 240, el 27), in front of the stage, 120 degrees off a camera looking
east at it: the stage front sunlit, the posts' shadows on the wool. C.lights(s, "gold") (every lamp x 1.0).
THE LAST LANTERN: the north post (-8, 3) has NO lantern in gd01-gd04; Alex places it in gd05 (bd.last_lantern.place:
this sequence's, exactly once). Notes: C.bd.notes[who].tap / song(player, frame, ..., camera=s) (the note one tick
after the swing; each right-click one semitone up, a new colour); a goat horn makes no note (players toot).
TAGS TAKEN: steve_gd, zuri_gd, kai_gd, sunny_gd, noor_gd, alex_gd (each placed on its shots' first frames, never
pre-rolled). A twin: C.actor("steve", "gd2") ...
NEIGHBOURS: gd06_line is followed by rd07_chased: THE HARD CUT TO NIGHT (the road sequence, from Kai's doorstep).
"""

import math

from films import crammys_common as CC

# ---------------------------------------------------------------------------------------------------------------- gd01
# the set builder's b01 (music b1 aimed 0.25 lower): 35 mm f/2 at z 1.85 from the corridor, a slow push in of 0.6
GD01_CAM = dict(pos=(-18.6, -0.6, 0.72), target=(-6.8, 0.18, 1.55), pos1=(-18.2, -0.55, 0.72),
                target1=(-6.8, 0.18, 1.55), lens=33.0, fstop=2.0)
GD01_STEVE = (5.35, 0.03)          # on the line from the lens to the totem, 5.35 blocks out and 0.03 to its left
#                                    (north): his head hides the totem, his body the gold block (see gd01)
GD01_YAW_OFF = 30.0                # degrees his body is turned from the lens (three-quarter front, to screen right)
GD01_LOOK = (-6.6, 1.0, 2.62)      # "back to them": the middle of the four acts at eye height
GD01_NOOR = (-5.55, 0.9, 1.0)      # Noor 0.4 north of the set's "noor" (-5.55, 0.5): clear of Steve's head
GD_SUNNY = (-6.6, -1.7, 1.0)       # Sunny behind his note block on the pumpkin (cell y -2..-1; the set's "sunny": y -1.3)


def _on_line(C, cam, aim, dist, left=0.0):
    """The standing point `dist` blocks from the camera along the ground line toward `aim`, `left` blocks to the
    left of that line (seen from the camera): a figure there hides `aim` from the lens."""
    dx, dy = aim[0] - cam[0], aim[1] - cam[1]
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    return C.stand((cam[0] + ux * dist - uy * left, cam[1] + uy * dist + ux * left))


def gd01_everyone(st, s, C, nar):
    """BEAT 1  "In this town, everyone is musical except me."   frames 1-85 (85 f, 3.54 s), sky gold.
    Words: In 8, this 10, town 16, everyone 33, is 45, musical 48, except 61, me 71. The voice ends on 77; the shot runs
    on 8 frames after it (0.33 s).

    STORY (beat 1): Golden hour, sun from the side. Low camera, long lens, slow push in. Steve (the narrator) sharp in
    the foreground, three-quarter front, both hands empty. Behind him, soft, on the wool bandstand: Zuri, Kai and Sunny
    each tap a note block and a coloured note pops above each block. Noor raises a goat horn to her face (no note: a
    horn makes none). Nothing rises anywhere near Steve. He turns his head back to look at them, then to the front.
    Cast: Steve, Zuri, Kai, Sunny, Noor. Effects: wool bandstand, three note blocks (on white wool, gold block,
    pumpkin), goat horn raised to the face, note particles above the three note blocks only, arm swing on a note block,
    slow push in.

    MUST BE SEEN, ON WHICH WORD
      frame 1          the film's first picture: something already moving (the push in, a tap, a note in the air)
      "everyone" .. "musical"   the three notes popping above the three note blocks (Zuri, Kai, Sunny: three colours),
                       Noor with the goat horn at her face (NO note: a horn makes none)
      "except me"      Steve sharp in the foreground, NOTHING rising near him; he has turned his head back to them
                       and comes round to the front
    SHARED: none of the camera. Places: steve_front, zuri, kai, sunny, noor. The totem on the pedestal (C.totem).
    NEIGHBOURS: none before (the film opens here); after, gd02_zuri (close on Zuri's note block on wool).
    MEASURED (the set builder, out/test/crammys_set_b01_everyone_zones.png, music b1 aimed 0.25 lower): Steve at x 61 %,
      y 54.5 % (face y 50-59 %); the four acts above him at y 42 % (Zuri 15, Kai 32, Noor with the horn 50, Sunny 74 %);
      their notes at 16 / 31 / 78 %. With music's own aim his chin was at 61 %, on the caption band: keep the lower aim.
      The north post carries no lantern yet (this stub: the lantern is placed in gd05).
      THE LEAD'S SCOUT OF THIS STUB (tools.crammys_geo gd01_everyone:40, render.py --still 0.1): the PEDESTAL STANDS
      RIGHT BEHIND STEVE'S HEAD: its gold block's top at x 54-71 %, y 47 % sits on his hair (head y 49-60 %), and the
      totem on it (C.totem) at x 62 %, y 43 % floats in the row of the four acts' faces (all at y 42 %). A tangent to
      solve here (Steve's spot or the camera; the pedestal and the totem are shared and stay). Steve's eyes x 62 %,
      y 55 %, face 107-111 px; Zuri 14, Kai 31, Noor 50, Sunny 75 % (faces 37-42 px, 3-14 degrees off the lens).
      Rendered (out/test/crammys_scout_gd01_everyone_60_zones.png): on frame 60 his head, turned "back to them" by
      look_at alone, shows the lens only his hair and the side of his face, tipped up (the head stops at 70 degrees of
      yaw and the four are BEHIND him): a glance over the shoulder needs the body (C.turn_to) or a smaller turn; the
      golden totem between Noor's and Sunny's faces and the gold block on his hair are plain at phone size.
    RISKS (story): "Wool is guitar and gold is bells cannot be seen": the block under each note block is big enough in
      gd02 / gd03; here it is the joke's set-up (nothing near Steve).
    NOOR'S HORN: C.hold(noor, "goat_horn", s) then no.toot(...): C.hold keys the hand's end when this function returns,
      after the toot (the probe: the carried horn on 1-7, the tooting model 8-85, nothing from 86). In the first
      skeleton the end was keyed before the toot, and the toot's model switch re-showed the carried horn from 86 to the
      film's end (in gd06 it sat on her gd06 horn: the technical check).
    """
    f0, f1 = s.frame_start, s.frame_end
    bd = C.bd
    steve = C.actor("steve", "gd")
    z, k, su, no = (C.actor(n, "gd") for n in ("zuri", "kai", "sunny", "noor"))
    lens = (GD01_CAM["pos"][0], GD01_CAM["pos"][1], 1.75)
    sp = _on_line(C, GD01_CAM["pos"], C.bd.pedestal_top, *GD01_STEVE)
    C.put(steve, f0, sp, yaw=CC.yaw_to(sp, lens) + math.radians(GD01_YAW_OFF))
    for p, spot in ((z, "zuri"), (k, "kai")):
        C.put(p, f0, spot)
    C.put(su, f0, GD_SUNNY, yaw=C.yaw("sunny"))
    C.put(no, f0, GD01_NOOR, yaw=C.yaw("noor"))
    # the acts: a note in the air from the first frames, then a note above each of the three blocks during
    # "everyone is musical" (33-60), Noor's horn up to her face on "everyone" (a horn makes no note)
    every = C.at(s, "everyone")
    C.hold(no, "goat_horn", s)
    no.toot(every - 4, f1 - 6)
    for who, p, frames in (("zuri", z, (f0 + 1, every - 3, every + 13)),
                           ("kai", k, (f0 + 11, every + 3, every + 19)),
                           ("sunny", su, (f0 + 21, every + 8, every + 24))):
        for f in frames:
            bd.tap(who, p, f, camera=s)
    # Steve: the narrator to the lens; on "everyone" he turns round to look at them (body and head: the head alone
    # stops at 70 degrees and showed only his hair), on "except" back to the lens, there by "me"
    steve.look_at(f0, lens, ease=0)
    turn = every - 2
    steve.idle(f0, turn - 1)
    C.turn_to(steve, turn, GD01_LOOK, ease=10)
    back = C.at(s, "except") - 3
    yaw34 = CC.yaw_to(sp, lens) + math.radians(GD01_YAW_OFF)
    steve.face(back, (sp[0] + 3.0 * math.sin(yaw34), sp[1] - 3.0 * math.cos(yaw34), sp[2]), ease=10)
    steve.look_at(back, lens, ease=10)
    C.totem(s)
    st.use(s, steve, z, k, su, no)
    st.hero(s, "steve", steve)
    C.cam(s, None, focus=steve.head, **GD01_CAM)
    C.lights(s, "gold")


# ---------------------------------------------------------------------------------------------------------------- gd02
# the set builder's b02 (music b2): 40 mm f/2.2, close on Zuri's note block on its white wool, tilt AND rise to her face
GD02_CAM = dict(pos=(-10.9, 3.4, 0.9), target=(-7.5, 2.5, 0.6), pos1=(-10.9, 3.4, 1.9), target1=(-6.6, 2.85, 2.55),
                lens=45.0, fstop=2.2)
GD02_FOCUS_BLOCK = (-7.5, 2.5, 1.0)           # the note block's front face (on the wool)
GD02_STEVE_FROM = (-5.4, -0.2, 1.0)          # Steve's walk behind her on the stage (bandstand_steve_cross, x -5.4,
GD02_STEVE_TO = 0.85                          # y 0.6 -> 5.2, begun 0.8 further south: out of the first frames)
GD02_PASS = 6                                 # frames after "guitar" that he is right behind her head


def _along(pts, u):
    """The point at fraction u of a polyline's length."""
    segs = [(pts[i], pts[i + 1], math.dist(pts[i][:2], pts[i + 1][:2])) for i in range(len(pts) - 1)]
    want = u * sum(d for _a, _b, d in segs)
    for p, q, d in segs:
        if want <= d or (p, q, d) == segs[-1]:
            t = min(1.0, want / d) if d else 0.0
            return tuple(p[k] + (q[k] - p[k]) * t for k in range(len(p)))
        want -= d
    return tuple(pts[-1])


def gd02_zuri(st, s, C, nar):
    """BEAT 2  "Zuri keeps her note block on wool, so she plays guitar."   frames 86-178 (93 f, 3.88 s), sky gold.
    Words: Zuri 88, keeps 98, her 105, note 108, block 114, on 123, wool 127, so 143, she 147, plays 150, guitar 158.
    The voice ends on 172; the shot runs on 6 frames after it (0.25 s).

    STORY (beat 2): Close on a note block sitting on a white wool block, both large in frame. Zuri's arm taps it and a
    note pops with each tap, changing colour as the pitch goes up. Tilt up from the wool to Zuri's face, looking screen
    right. Steve crosses behind her, out of focus, watching.
    Cast: Zuri, Steve. Effects: note block on white wool, note particles changing colour with pitch, arm swing, tilt up.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "wool"     the note block on its WHITE WOOL block, both big (the wool's face fills the lower third),
                            a note popping with each tap, one colour per tap (each right-click a semitone up)
      "plays guitar"        the tilt has reached Zuri's face (looking screen right); Steve soft, crossing behind her
    SHARED: none. Places: zuri; Steve's path C.v.paths["bandstand_steve_cross"] (behind her on the stage).
    NEIGHBOURS: before, gd01_everyone (the four acts from the corridor); after, gd03_kai (the mirror: Kai on gold).
    MEASURED (the set builder, crammys_set_b02_zuri*.png): first frame the note block on wool big, its note at
      x 52 %, y 19 %; ZURI'S HEAD IS CUT BY THE TOP EDGE on the first frames (palette_check's safe-area test fails
      there: the tilt has not reached her yet; accepted while the block is the hero); last frame her face x 37-65 %,
      y 40-54 %. The north post's two fences (no lantern yet) stand in front of her shoulder at x 10-30 %: her face is
      clear. The story asks for "tilt up": music b2 tilts AND rises (z 1.05 -> 1.9).
    """
    f0, f1 = s.frame_start, s.frame_end
    z = C.actor("zuri", "gd")
    steve = C.actor("steve", "gd")
    C.put(z, f0, "zuri")
    pts = [tuple(p) for p in C.v.paths["bandstand_steve_cross"]]
    enter, stop = GD02_STEVE_FROM, _along(pts, GD02_STEVE_TO)
    C.put(steve, f0, enter, toward=stop)
    # Zuri's riff: a tap every 9 frames from the second frame, each one semitone up (a new colour); her head on the
    # note block while she plays, then (after the tilt has found her face) toward the lens's right: "screen right"
    every = 9
    C.bd.notes["zuri"].song(z, f0 + 1, count=(f1 - 8 - f0) // every, every=every, camera=s)
    # the camera: close on the note block on its white wool, a slow creep up, the tilt AND rise to her face on
    # "so she plays" (a written exception to ease_out: C.timing_hold_move, as fn24), held on her face to the cut
    a, b = C.at(s, "wool") + 8, C.at(s, "plays") + 4
    C.cam(s, None, focus=GD02_FOCUS_BLOCK, timing=C.timing_hold_move(a, b, f0=f0, creep=0.05), **GD02_CAM)
    s.focus(z.head, at_s=s.film.seconds(b - 8))
    # Steve crosses behind her on the stage (soft), at the game's walk, looking at her; he stops beyond her
    behind = C.P("zuri")[1] - enter[1]            # he passes behind her head just after "guitar" (the tilt has settled)
    go = C.at(s, "guitar") + GD02_PASS - C.walk_frames(behind, 0, ramp=(True, False))
    steve.look_at(f0, z, ease=0)
    steve.walk(go, [enter, stop])
    steve.track(go, f1, z, step=3, ease=4)
    st.use(s, z, steve)
    st.hero(s, "zuri", z)
    C.lights(s, "gold")


def gd03_kai(st, s, C, nar):
    """BEAT 3  "Kai keeps his on gold, so he plays bells."   frames 127-175 (49 f, 2.04 s), sky gold.
    Words: Kai 129, keeps 133, his 137, on 139, gold 143, so 151, he 153, plays 155, bells 161. The voice ends on 169;
    the shot runs on 6 frames after it (0.25 s). RE-VOICED (Dec 2, the client's narrator): planned with am_michael as
    179-246 (68 f, 2.83 s); every frame below is the re-voiced film's unless it says "planned".

    STORY (beat 3): The mirror of the last shot, from the other side: past Steve's soft shoulder in the foreground, a
    note block on a gold block with the low sun rimming the gold. Kai taps it, notes pop. Focus pulls from the gold
    block up to Kai's face, looking screen left, and holds on it so he is known later. He does not look at Steve.
    Cast: Kai, Steve. Effects: note block on gold block, note particles, arm swing, focus pull, sun rim on the gold.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "gold"     the note block on its GOLD block in focus (the gold's sunlit front face), a note popping
      "plays bells"         the focus has pulled up to Kai's face (looking screen left) and HOLDS on it: he must be
                            known later (beats 7, 23). He does not look at Steve.
      the whole shot        Steve's soft shoulder in the foreground (right fifth), never his face
    SHARED: none. Places: kai, steve_kai.
    NEIGHBOURS: before, gd02_zuri; after, gd04_sunny (the static wide).
    FALLBACK CHOSEN (story risk, the set builder and engine/music measured it): the "low sun rimming the gold" is
      impossible on this set (the gold block is buried on every side but its front): the sunlit front face is the
      brightest gold in the frame. An optional warm kicker behind Kai (C.kicker("gd_rim", s, (-5.9, 2.6, 3.4), 60)) is
      offered by music, never rendered.
    MEASURED (crammys_set_b03_kai_zones.png): Kai's face x 54 %, y 30 %, looking screen left; the gold face 38, 59 %;
      Steve's shoulder soft at the right edge.
    """
    f0, f1 = s.frame_start, s.frame_end
    steve = C.actor("steve", "gd")
    k = C.actor("kai", "gd")
    C.put(steve, f0, "steve_kai")
    steve.look_at(f0, C.P("note_kai_target"), ease=0)
    C.put(k, f0, "kai")
    C.bd.notes["kai"].song(k, f0 + 4, count=max(1, (f1 - f0 - 8) // 12), every=12, camera=s)
    st.use(s, k, steve)
    st.hero(s, "kai", k)
    C.cam(s, "set:b03", focus=(-8.0, 1.5, 0.75))
    s.focus(k.head, at_s=s.film.seconds(C.at(s, "so") - 4))
    C.lights(s, "gold")


def gd04_sunny(st, s, C, nar):
    """BEAT 4  "Sunny keeps his on a pumpkin, and we don't talk about it."   frames 176-238 (63 f, 2.62 s), sky gold.
    Words: Sunny 178, keeps 184, his 189, on 192, a 194, pumpkin 195, and 208, we 210, don't 212, talk 215, about 220,
    it 226. The voice ends on 228; the shot runs on 10 frames after it (0.42 s). RE-VOICED (Dec 2, the client's
    narrator): planned with am_michael as 247-335 (89 f, 3.71 s); every frame below is the re-voiced film's unless it
    says "planned".

    STORY (beat 4): Static wide of the stage. Sunny, alone at the far end, taps a note block that sits on a pumpkin: one
    single note rises. Zuri and Kai stop tapping, turn their heads to him together, hold a beat, then turn away again.
    Below the stage Steve looks at the ground.
    Cast: Sunny, Zuri, Kai, Steve. Effects: note block on pumpkin (plain, not carved), single note particle, two
    synchronised head turns.

    MUST BE SEEN, ON WHICH WORD
      frame 1          Zuri and Kai still tapping (a note in the air), Sunny alone at the far (south) end
      "pumpkin"        Sunny taps ONE note on the note block that sits on the PUMPKIN (the didgeridoo)
      "and we"         Zuri and Kai stop and turn their heads to him TOGETHER, hold a beat ...
      "talk about it"  ... and turn away again; below the stage Steve looks at the ground
    SHARED: none. Places: zuri, kai, sunny, steve_foot. The totem on the pedestal (C.totem): Steve stands beside it.
    NEIGHBOURS: before, gd03_kai; after, gd05_trophy (close on the totem, then the whole bandstand).
    MEASURED (crammys_set_b04_sunny_zones.png, music b4, 28 mm static wide): Zuri 14 %, Kai 31 %, Sunny 72 % (y 45 %);
      Sunny's note 77, 48 %; Steve below the stage looking at the ground at about 75 %, beside the pedestal. A wide:
      the faces are small; the synchronised turn is what must read.
      SHARED: THE TOTEM on the pedestal (C.totem: the stub calls it) is in this frame: geo at planned 300 puts it at
      x 62 %,
      y 46 %, the pedestal's gold block top at x 62 %, y 49 %, beside Steve's head (eyes x 77 %, y 53 %, 57 px):
      the same golden-totem-beside-Steve's-head tangent as gd01 (the technical check: "totem at about 61 %, 45 %
      beside his head"). Solve it with Steve's spot or the camera; the pedestal and the totem stay.
    RISK (story): non-players may not know a pumpkin makes a didgeridoo: the line carries it; a sound is the fallback.
    """
    f0, f1 = s.frame_start, s.frame_end
    z, k, su = (C.actor(n, "gd") for n in ("zuri", "kai", "sunny"))
    for p, spot in ((z, "zuri"), (k, "kai"), (su, "sunny")):
        C.put(p, f0, spot)
    C.bd.tap("zuri", z, f0 + 1, camera=s)
    C.bd.tap("kai", k, f0 + 5, camera=s)
    one = C.at(s, "pumpkin")
    C.bd.tap("sunny", su, one, camera=s)
    sp = C.eyes("sunny")
    for p in (z, k):
        p.look_at(C.at(s, "and") - 2, sp, ease=6)
        p.look_at(C.at(s, "talk") + 4, C.P("note_%s_target" % p.name.split("_")[0]), ease=6)
    steve = C.actor("steve", "gd")
    C.put(steve, f0, "steve_foot")
    fp = C.P("steve_foot")
    steve.look_at(f0, (fp[0] - 0.6, fp[1] + 0.3, fp[2]), ease=0)
    C.totem(s)
    st.use(s, z, k, su, steve)
    st.hero(s, "sunny", su)
    C.cam(s, "set:b04", handheld=0.003)
    C.lights(s, "gold")


GD05_SETTLE = 2                   # gd05: the pull back comes to rest this many frames before the last lantern is placed


def gd05_trophy(st, s, C, nar):
    """BEAT 5  "Tonight was the Crammys, our biggest party of the year."   frames 239-299 (61 f, 2.54 s), sky gold.
    Words: Tonight 241, was 247, the 251, Crammys 252, our 266, biggest 268, party 275, of 283, the 285, year 286. The
    voice ends on 292; the shot runs on 7 frames after it (0.29 s). RE-VOICED (Dec 2, the client's narrator): planned
    with am_michael as 336-424 (89 f, 3.71 s); every frame below is the re-voiced film's unless it says "planned".

    STORY (beat 5): Start close on the trophy: a totem of undying turning slowly as a dropped item above a gold block on
    a fence-post pedestal at the front of the stage. The camera rises and pulls back to the whole bandstand: coloured
    wool, the row of note blocks, a jukebox centre stage, lanterns on fence posts. Alex places the last lantern.
    Cast: Alex. Effects: totem of undying as a spinning dropped item, gold block on a fence-post pedestal, jukebox,
    lanterns on fence posts, lantern block being placed, rise and pull back.

    MUST BE SEEN, ON WHICH WORD (re-cued in the re-voice fix pass: "Crammys" 252 and "biggest" 268 are 16 frames
    apart now, 26 planned, too few for set:b05's 12.4-block rise and pull back; "Crammys" keeps the totem, the reveal
    lands on "party of the year")
      frame 1 .. "Crammys"   the totem of undying turning above the gold block of the pedestal, filling the frame:
                             the camera HELD on it (C.timing_hold_move) until "Crammys"
      "Crammys" .. "party"   the rise and pull back from rest (smooth): the jukebox in from 255, the south lantern
                             post from 275 ("party")
      "party of the year"    the whole bandstand (wool, the row of note blocks, the jukebox centre stage, lanterns on
                             fence posts): the north post in from 278, the camera at rest on 291 (GD05_SETTLE)
      about 0.9 of the shot  Alex PLACES THE LAST LANTERN on the north post (bd.last_lantern.place(f, player=alex):
                             THIS SEQUENCE ALONE, exactly once) on 293, on a still frame, 6 frames before the cut
    SHARED: THE TOTEM (C.totem), THE LAST LANTERN. Places: alex_post, last_lantern_target.
    NEIGHBOURS: before, gd04_sunny; after, gd06_line (the dolly along the line of players).
    MEASURED (crammys_set_b05_trophy*.png, music b5): the totem 50, 43 % (x 22-80 %) on the first frame; at the end the
      whole bandstand, the placed lantern at 18 %, Alex at 27 %, the totem at 65, 50 %. The lead's scout of this stub
      (out/test/crammys_scout_gd05_trophy_340_zones.png): the totem face-on and sharp, x 44-72 %, y 44-61 % (its feet
      touch the caption band's top), the gold block below it filling the lower third; in the middle of the move (tile
      380, planned) it is small: hold the first second on it. With the client's narrator the shot is 61 frames
      ("Crammys" 252 = f0 + 13, the lantern placed on 293 = 0.9 of the shot, 6 frames before the cut). set:b05's
      ease_out left the camera at 9.6 b/s from frame 1: the totem 37 % of the frame high on 239, 13 % on 245 and 9 %
      on "Crammys" (the re-voice check, confirmed). NOW (the re-voice fix pass; tools.check_crammys_revoice_probe
      gold): held still 239-252, the totem 37-40 % high (x 22-73 %); from rest on 252: 28 % on 257, 14 % on 263, 8 %
      on "biggest"; the camera's top speed 11.4 b/s on 272; the north post's top in at x 4 % on 278, 10 % on 281,
      18 % at rest from 291; the lantern placed on 293 with the camera still. Still at final quality
      (out/test/crammys_revoicefix_gd05_trophy_252_zones.png): the totem face-on and sharp, eyes at y 50 %, its head
      and arms in the upper safe area, its LEGS AND FEET OVER THE CAPTION BAND (y 62-72 %) where "Tonight was the
      Crammys" is captioned: open (the plan's check); lowering the first aim about 0.12 block (target z 2.38 -> about
      2.26) should lift it about 10 % of the frame; measure with the probe, then a still.
    RISK (story): the totem is a flat item: here it is the dropped item, turning (seen face-on part of each turn):
      hold the first frames on it so it is known before Steve holds it in fn24.
    """
    f0, f1 = s.frame_start, s.frame_end
    cam = CC.CS.CAMERAS["b05"]
    t = C.totem(s)
    t.face(f0, cam["pos"])
    a = C.actor("alex", "gd")
    C.put(a, f0, "alex_post")
    fp = f0 + int(round(cam["place_at"] * (f1 - f0)))
    C.hold(a, "lantern", s, until=fp + 1)
    C.bd.last_lantern.place(fp, player=a)
    st.use(s, a)
    st.hero(s, "totem", t.sprite)
    # THE CLOCK (the re-voice fix pass): held on the totem from frame 1 to "Crammys" (the turning dropped item
    # moves), then the rise and pull back from rest ('smooth') to rest GD05_SETTLE frames before the last lantern
    # is placed: the reveal lands on "party of the year" and the lantern goes in on a still frame. set:b05's own
    # ease_out left the totem at 37 % of the frame on frame 1 and 9 % on "Crammys" (9.6 b/s from the first frame)
    hold, settle = C.at(s, "Crammys"), fp - GD05_SETTLE
    C.cam(s, "set:b05", focus=t.sprite, handheld=0.004, timing=C.timing_hold_move(hold, settle, f0=f0))
    C.memo["gd05_frames"] = dict(hold_to=hold, settle=settle, lantern=fp)
    C.lights(s, "gold")


GD06_RACK_GAP = 6                 # gd06: an act's focus rack starts at least this many frames before Steve's


def gd06_line(st, s, C, nar):
    """BEAT 6  "Everyone performs, and I never have anything."   frames 300-358 (59 f, 2.46 s), sky gold.
    Words: Everyone 302, performs 308, and 321, I 324, never 326, have 331, anything 335. The voice ends on 344; the
    shot runs on 14 frames after it (0.58 s). RE-VOICED (Dec 2, the client's narrator): planned with am_michael as
    425-508 (84 f, 3.50 s); every frame below is the re-voiced film's unless it says "planned".

    STORY (beat 6): The camera travels along a line of players beside the stage, a little above hand height. Each holds
    their act straight out toward the lens so flat items show their faces: Zuri a note block, Noor a goat horn, Alex a
    green music disc, Sunny his pumpkin. It stops on Steve at the end of the line, who looks down at his empty hand.
    Cast: Zuri, Noor, Alex, Sunny, Steve. Effects: held note block, held goat horn, held music disc (green, Cat), held
    pumpkin, arms raised to about horizontal so flat items face the lens, Steve's empty hand, sideways tracking move.

    MUST BE SEEN, ON WHICH WORD
      frame 1 .. "performs"  the dolly passes each act held out at the lens, faces of the items to the lens (C.present):
                             Zuri a note block, Noor the goat horn, Alex the green music disc (cat), Sunny his pumpkin
      "never have anything"  the dolly stops on Steve at the end of the line, his EMPTY hand held out low, his head
                             down at it (the head alone pitches at most 35 degrees: the hand is held out to be seen)
    SHARED: THE CAT DISC (Alex holds music_disc_cat). THE TOTEM on the pedestal (C.totem: the pedestal is in this
      frame early in the dolly: geo, the totem at x 75 %, y 27 % on planned 438 and 35 %, 25 % on 451, out of the
      frame by 470 (the dolly is 59 frames now, 84 planned: about 308, 317, 330); the first stub left it out and the
      big soft gold block stood empty behind Alex's cat disc, one shot after
      gd05 opened on the totem turning there: the technical check). Places: line_1 .. line_5 (line_5 = Steve).
    NEIGHBOURS: before, gd05_trophy; after, rd07_chased: THE HARD CUT TO NIGHT. The last frames here are the last gold
      frames of the film (the lead compared them side by side with rd07's first: films/crammys.py SKIES).
    MEASURED (crammys_set_b06_line*.png, music b6): the acts held at x 28-34 %, each item 33-41 % of the frame wide;
      Zuri's held note block faces the lens (29, 39 %); the last frame ends on Steve holding out his empty hand and
      looking down at it. The lead's scout (crammys_scout_gd06_line_508_zones.png, the first stub with a LINEAR dolly):
      on the last frame Steve's face x 38-68 %, y 30-50 % (geo: eyes 63, 40 %, 154 px) but soft: the dolly was still
      at full speed (motion blur); the stub now eases out to a stop on him (ease_out) and pulls focus to him by
      "never": re-rendered, his face sharp at x 35-66 %, y 29-51 %, his empty hand held out, his eyes down on it
      (crammys_scout_gd06_line_508_zones.png; the side-by-side file keeps the first, soft version). Compared side by side with rd07's first frame (out/test/crammys_scout_cut_gd06_rd07.png): see SKIES.
      THE FOCUS RACKS (the re-voice fix pass): the re-voiced film keyed Steve's rack (clamped to "never" - 8 = 318)
      BEFORE Sunny's (321, from the dolly) and the last key wins: the shot ended focused on Sunny's pumpkin (2.38 m;
      Steve's eyes 2.98 m; the re-voice check). Now every act's rack starts GD06_RACK_GAP frames or more before
      Steve's: Noor 301, Alex 309, Sunny 312, Steve 318 (C.memo gd06_racks). Measured (tools.check_crammys_revoice_probe
      gold): the focus distance rises without a step back, 2.50 m on 318, 2.77 on 321, 3.40 on "never" (Steve's eyes
      3.80: about 0.4 px of blur at 540x960), ON his eyes from 330 to the cut (2.98 m on 358); Sunny's pumpkin passes
      soft in front.
    """
    f0, f1 = s.frame_start, s.frame_end
    cam = CC.CS.CAMERAS["b06"]
    acts = (("zuri", "note_block"), ("noor", "goat_horn"), ("alex", "music_disc_cat"), ("sunny", "pumpkin"))
    cast = []
    for i, (who, item) in enumerate(acts, 1):
        p = C.actor(who, "gd")
        C.put(p, f0, "line_%d" % i)
        C.hold(p, item, s)
        y = C.P("line_%d" % i)[1]
        C.present(p, s, (cam["pos"][0], y + 1.0, cam["pos"][2]))
        cast.append(p)
    steve = C.actor("steve", "gd")
    C.put(steve, f0, "line_5")
    sp = C.P("line_5")
    hand = (sp[0] - 0.75, sp[1] + 0.25, sp[2] + 1.05)        # his empty right hand, held out low before him
    C.present(steve, s, hand, f0=f0 + 6, ease=8)
    steve.look_at(f0, (cam["pos"][0], sp[1], 1.6), ease=0)
    steve.look_at(C.at(s, "never") - 4, hand, ease=8)          # ... and he looks down at it
    C.totem(s)                  # the pedestal is in frame behind the line (the technical review: x 75 %, y 27 % on
    #                             438; it stood empty here, one shot after gd05 opened on the totem turning on it)
    st.use(s, steve, *cast)
    st.hero(s, "steve", steve)
    # the dolly at speed on frame 1 and STOPPING on Steve (ease_out): at "linear" it was still moving at full speed
    # on the last frame and the motion blur softened his face (lead's scout, crammys_scout_gd06_line_508.png)
    C.cam(s, "set:b06", focus=cast[0].item(frame=f0), ease="ease_out", handheld=0.004)
    # rack the focus along the line, act by act, as the dolly passes each (8 frames before it is level with it),
    # and LAST to Steve: his face sharp by "never" (he looks at his hand). The keys stack in frame order and the
    # last one wins: in the re-voiced film Sunny's level frame (329) came after Steve's clamped rack (318) and the
    # shot ended focused on Sunny's pumpkin (2.38 m, Steve's eyes 2.98 m: the re-voice check). An act's rack now
    # starts at least GD06_RACK_GAP frames before Steve's; one that would come later blends into his
    y0, y1 = cam["pos"][1], cam["pos1"][1]

    def level(i):
        yi = C.P("line_%d" % (i + 1))[1] + 1.0
        e = min(1.0, max(0.0, (yi - y0) / (y1 - y0)))            # the eased fraction where the dolly is level ...
        u = 1.0 - (1.0 - e) ** 0.5                                # ... and the time fraction (inverse of ease_out)
        return f0 + int(round(u * (f1 - f0)))
    f_steve = max(f0 + 1, min(level(len(cast)), C.at(s, "never")) - 8)
    for i, p in enumerate(cast):
        if i == 0:
            continue
        f = min(max(f0 + 1, level(i) - 8), f_steve - GD06_RACK_GAP)
        s.focus(p.item(frame=f0), at_s=s.film.seconds(f))
    s.focus(steve.head, at_s=s.film.seconds(f_steve))
    C.memo["gd06_racks"] = [k[0] for k in s._focus_keys]
    C.lights(s, "gold")
