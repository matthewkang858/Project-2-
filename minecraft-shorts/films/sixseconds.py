"""Six Seconds: 51.38 narrated seconds (1233 frames), 23 sentences, 26 shots, two skies. Told by a piglin brute.

    "In this bastion, I'm the only one who doesn't like gold. ... So today I'm staring at an ingot. Six seconds.
     Nothing."     (stories/piglin.json: the story, the picture of every beat, the risks and their fallbacks)

This file is the lead director's: the narration (the clock of the film), the music, the skies, the shot plan and
build(). The pictures are made by five sequence files, one location (or one device) each, one function per shot
(the contract, the set, the places, the shared cameras, the cast and the helpers: films/sixseconds_common.py):

    films/sixseconds_gate.py    gt01 gt03 gt04 gt17 gt18 gt19     the guard landing, THE GATE FRAME, the corridor
    films/sixseconds_row.py     rw02 rw05 rw21 rw22 rw23          the gold wall: the ingot row, the brothers' look at
                                                                  the boots (beat 5's 2nd shot), the six-second stare
    films/sixseconds_pit.py     pt05 pt06 pt07 pt08 pt09 pt10 pt20    the boots, the pit, the barter, the axe, smoke
    films/sixseconds_bridge.py  br11 br12 br13 br14 br15          the second bastion: the bridge and the pillar
    films/sixseconds_flash.py   fl16_bridge fl16_treasure fl16_home   "a full stack of worlds": three flash cuts

    $TTS tools/narrate.py sixseconds --check             # the voice is spoken and committed: narration/sixseconds.*
    $BPY -m tools.sixseconds_timeline [--check|--json]   # the shot plan with frames and words; caption proof
    $BPY -m tools.sixseconds_revoice_retime              # every shot's frames and words: am_michael film -> now
    $BPY -m tools.music_mix film sixseconds              # the voice and its MUSIC mixed and measured (no frames)
    $BPY -m tools.sixseconds_shots render --shots pt09_axe --frame 434 --zones    # stills of single shots (one
                                                         #   build per sky; 540x960, 16 samples by default)
    $BPY -m tools.sixseconds_shots tiles --sky wastes; ... --sky soul; ... sheet   # one tile per shot
    $BPY -m tools.sixseconds_geo --sky wastes rw22_six:1067 [--pts ...] [--boots runner_pt] [--track NAME:A-B]
                                                         # heads, faces, angles, what hides them (no render)
    $BPY -m tools.sixseconds_palette --sky wastes 1067   # engine.nether.check_still on a 540x960 16-sample frame
    $BPY -m render sixseconds --still 12.0 --zones       # one frame through render.py
    $BPY -m render sixseconds --frames pt09_axe --res 270x480 --samples 7 --threads 2    # one shot as a preview
                                                         #   (each sequence its own sample count: _common)
    $BPY -m render sixseconds --frames all --max-seconds 240    # FINAL frames: this film's final quality is
                                                         #   540x960 at 16 samples (set in build(); never --res)

THE VOICE IS COMMITTED. Changing a word, a pause, the voice or a speed below makes narration/sixseconds.json stale
(build stops) and, once spoken again, moves every cut after it: do not, unless the orchestrator says so. Spoken five
times by the leads: four with am_michael at 1.0 (the last three lines at 0.9, as The Hello's ending), from 66.79 s
to the 65.75 s = 1578 frames that every sequence was shot and reviewed on (the pauses shortened with the story's
holds kept; the pause after "Six seconds." tuned for the 144-frame stare; the pause after "ended" opened from 0.2 to
0.5 s on the story check); then (Dec 2, the client's changes) in THE CLIENT'S NARRATOR below: 51.38 s = 1233 frames.

THE CLIENT'S NARRATOR (Dec 2): am_adam with "tape_speed": 1.35 (Kokoro's am_adam played 1.35 x faster with the
pitch rising: the reels' ElevenLabs "Adam" sped up in CapCut with pitch on; tools/narrate.py, TAPE SPEED). Every
word as before (stories/piglin.json word for word, 164); the last three lines still at Kokoro speed 0.9. Speech
32.5 s at 5.05 words a second (49.2 s at 3.35 before); with the pauses 51.38 s. The client was told the films now
run about 50 s: narrate.py's "LENGTH: 51.4 s is 8.6 s SHORT of one minute" is expected. No line is a question: no
"lift". Listened first as a copy with the old pauses (out/test/narrate_sixseconds_am_adam_t1.35.wav: 49.29 s, a
stare of 124 frames). EVERY CUT MOVED: the directors re-time from the lead's re-voice notes (scratchpad
sixseconds_revoice_plan.json; tools/sixseconds_revoice_retime.py prints every shot old -> new with its words).
  THE PAUSES: as before but five, each for a picture (their comments in NARRATION; chosen on the listening copy with
tools/sixseconds_revoice_retime.py --pause / --fit before speaking): b04 0.35 -> 0.64 s (+7 frames: the boot shot
starts in it, the run in through the gateway keeps its 33 frames), b08 0.9 -> 1.15 s (+6 frames: the brute's charge
starts in it, the beat on the gravel keeps its 19 frames), b12 0.4 -> 0.391 s (9 ms, not heard: the phase of
"on a pillar" against the frame grid, so every caption keeps two frames), b19 0.5 -> 1.21 s (+17 frames: the
empty gateway held after the runner has gone), b22 2.645 -> 3.506 s (THE SIX-SECOND STARE stays 144 frames: the
faster voice says its two lines 0.9 s sooner). The pauses that open time are whole frames, so every later sentence
keeps its phase against the frame grid.
  HEARD (tools/narrate.py --hear narration/sixseconds.wav; the recogniser, nothing of the json used): 164 words
located, 161 exact. Three heard otherwise, each checked: "ender" as "into" (the phonemes are the game word's,
/ˈɛndɚ pˈɜːlz/; the narrator's self-test found this recogniser misses "ender" in either voice), "hid" as "hit" ("hid
on": the American flap; /hˈɪd/, 148 ms against "hit"'s 111 ms in "I hit him": the voiced d's longer vowel is
there), "bastion" as "bastions" (the s of "same" after the comma). Respellings tried as scratch films
(tools/sixseconds_revoice_words.py: Ender, ehnder, end-er, hidd, hih-d): only "end-er" is heard as "ender", and it
is said /ˈɛndˈɜː/, twice as long, END-ER: not the game word. None kept. Heard starts against the json: median 0.4
frames, 155 of 164 within two frames, worst -4.5 ("and" inside speech: the recogniser's early start). Delivered-
audio onsets: 27 words after a silence, all within one frame (median 1.6 ms). 48 kHz, -19.0 LUFS mono, -2.4 dBTP.
  CAPTIONS: at 5 words a second, short words follow each other ("has a bastion", "on a pillar", "at the gate"):
engine.narration's captions() left three captions on screen for one frame. caption_plan() below (The Twenty
Minutes' and The Crammys', where the same narrator needed it) keeps the narrator's rules (never late, at most one
frame early, never across a cut) and carries the early start one caption further back: none is left under two
frames (6 captions start one frame earlier, 6 end one frame sooner); tools/sixseconds_timeline --check proves the
count is the minimum by trying every placement.
  THE MUSIC: MUSIC below (its comment): the client's track from 3.898 s, the loop's turnaround in the hold after
"he didn't come" and the loop starting over on "older"; it drains in the stare and "Nothing." plays dry.

GUARDED BUILD: each sequence file is imported, and each shot function called, inside a guard (see STRICT below):
a broken file or shot prints "[sixseconds] !!! ..." and gets a stand-in; SIXSECONDS_STRICT=1 makes errors fatal.

THE SHOT LENGTHS (the faster voice): every shot is 1.33 to 4.17 s (pt05_boots 1.33 s, the shortest; rw22_six 4.17
s, the longest: the stare's silence; gt19_older 3.71 s), with am_michael 1.54 to 4.58 s, except the three flash
cuts of beat 16, bound to the words of one sentence ("I ended a full stack of worlds."; no pause can lengthen the
middle one): 0.75 / 0.54 / 1.17 s (18 / 13 / 28 frames; the snaps leave 11 and 26 frames of picture; they were
0.92 / 0.79 / 1.38 s). Under about 1.3 s a shot carries ONE action, not two (the flash cuts: one look; pt05 the run
and skid that stops, gt04 the run past the lens, pt09 the charge into the one blow, br15 the crouch spam with the
head snaps). Two cuts moved for it (SHOTS): with every cut at its sentence's start pt05_boots was 1.04 s (a sprint,
a skid and a hold under "He wore golden boots,") and pt09_axe 1.17 s (the charge and the blow): pt05 now starts 7
frames before its sentence's cut and pt09 6 frames before, each in a silence opened by as much (b04, b08 above).

THE EDIT (the story's devices, designed into the plan below; frames of the re-voiced film, 1233)
  * THE RESET: on "ended" (pt10, 485) the picture SNAPS to black and stays black to the cut into br11, 10 frames
    (485-494, 0.42 s; 13 before), with the caption "ended" held on the black (RESETS). Then the voice rests (0.5 s
    after "ended") and br11's empty bridge comes up out of black on 495, IN THE SILENCE, 9 frames before "New"
    (504): br11 starts 7 frames before its sentence's own cut, so the new world is seen before it is named. The
    flash cuts of beat 16 are snaps too (SNAPS: 2 black frames at the start of fl16_treasure and fl16_home): each
    world that ends goes to black.
  * BEAT 5 IS TWO SHOTS, cut on "so" (237): pt05_boots (the boot framing: the legs sprint in from 205, in the
    silence after "ran in", 9 frames before "He wore golden boots,") and rw05_family (the brothers turn from the
    gold to the boots, from the boots' height: "so my brothers thought he was family"). The story's rack focus
    inside the boot framing has no picture: from that lens the runner's torso and arms cover the piglins' heads
    wherever they stand (the technical check; measured).
  * THE STRIKE: pt09_axe starts on 412, 8 frames before "I hit him with my axe." (420; "axe" 434): the brute is
    already charging in the silence after "Mostly gravel."; the cut into pt10 (446) lands while the runner is in
    the air.
  * THE FLASH CUTS: fl16_bridge starts 10 frames BEFORE "I" (746; 8 before the sentence's own cut, in the silence
    after "can't": the first world is seen before it is named), fl16_treasure on "full" (754), fl16_home on "worlds"
    (767), the last one longer because it is home and it settles into "I started waiting at the gate". These three
    are the only shots under 1.2 s: the story's device ("three flash cuts of about a second each"; at this voice a
    sentence's worth). No shot is longer than 5 s.
  * THE MATCH CUT AND THE OLDER WORLD: gt18 holds 23 frames after "come" (848) to the match cut (879); the music's
    turnaround lands on 876. gt19 (89 frames) holds the empty gateway after the runner has gone, in the 1.21 s after
    "me" (937).
  * THE SIX-SECOND STARE: rw21 (44 frames) + rw22 (100) = 144 frames exactly (1019-1162); "Six seconds." is spoken
    in the first 19 frames of rw22, then 3.4 s of silence (the music draining from 1101); the cut into rw23 (1163)
    lands 2 frames before "Nothing".
  * THE END: "Nothing." is held 2.0 s, then a PLAIN cut to black for the last 8 frames (1226-1233, END_BLACK; no
    caption on it: not the snap that meant a reset, this world does not end); the Reel then loops to frame 1.
  * RE-USED FRAMES (films/sixseconds_common.py CAMS): the gate frame gt03 / gt18 / gt19 (the 18 -> 19 cut is the
    pixel match cut: only the brute is gone, and the runner is a small figure in the corridor on its first frame:
    gt19's docstring; the story's fourth use, beat 23, is replaced by the story's own fallback, the reverse angle:
    the gate frame cannot give a face turning to the gateway behind him); the boot framing pt05 / br11
    (BOOT_FRAME); the ingot row rw02 / rw21; the pit camera pt06 / pt20.

THE FRAME NUMBERS BELOW, in the sections of the earlier passes, are the am_michael film's (1578 frames);
tools/sixseconds_revoice_retime.py maps them.

THE LEAD'S PASS AFTER THE MACHINE RESTART (Nov 26; the earlier lead was cut off mid-job, its work checked here):
  kept: the narration (--check: current; --phonemes: nothing to respell), the plan, the two skies, the five sequences
  and their stubs, the common module, tools/sixseconds_shots.py and _timeline.py (both strict builds clean, the
  caption check passes, the encoder's black checked against Stage.dip's own ramps). Added: tools/sixseconds_geo.py
  and tools/sixseconds_palette.py (named in the docstrings but missing). Fixed in the stubs on renders: gt19's runner
  started inside the brute's silhouette on the match cut (then RUN_PAST_START on the corridor's east side; in the
  review pass RUN_PAST); br15's brute had his face cut in half by the pillar (then BR15_BRUTE, 0.5 east; in the review
  pass the place of all three pillar shots, six_pillar_brute). Measured and written into the stubs for
  their directors: gt01's push takes the brute's ear out of the frame; pt05's piglins hidden behind the runner's
  arms; pt09 / pt10's pit piglins in the caption band; br13's runner under the top icons; rw22's ingot on the top
  edge of the caption band. Verified on renders: the boot framing (pt05 = br11), the match cut (gt18 -> gt19), the
  flash lock (fl16 x 3). The scouting stills: out/test/sixseconds_scout_*.png (each named in its shot's docstring).

THE LEAD'S REVIEW PASS (two independent checks of the plan: story 6.5, technical 7; every finding confirmed or
  refuted on the stub film by geo, probes or stills before it was fixed; the details are in the sequence files):
  the pause after "ended" 0.5 s and br11 out of black in the silence; beat 5 split (pt05_boots + rw05_family);
  the flash cuts' golden boots out from under the puff and phased broad side to the lens; the pillar shots' brute
  on one place with his ingots on his visible side and br15's camera aimed lower; rw23's camera no longer shared,
  moved onto the brute's line to the gateway (face 69 -> 122 px); br11's run re-timed (legs in on "bastion", the
  boots still before "same boots") with the focus far on the empty bridge, racked to the boots; gt04's run made
  to fit (sprint-jump, nearer start, passing the lens's side); gt19's path off home_run_past (it ran through
  piglin_gt2) and its exit by "before"; gt18 / gt19's piglins placed once over the match cut (their ears jumped);
  pt06's mine with drop=None (an unregistered blackstone drop lay in the pit to the film's end) and a build()
  check for unregistered dropped items; rw22's camera (the ingot no longer across his snout); the pearl one entity
  over pt07 / pt08; pt08's gravel as the game throws it; pt09's blow on "axe" with the cut in the air; the runner's
  hand set on every shot's first frame. Not fixed (the directors' measured problems, in their docstrings): gt01's
  ear, pt09 / pt10's pit piglins in the caption band, br12 x 1.52, br13's runner under the top icons, br14's
  ingots on the caption band's edge, br15's runner at the top right instead of the lower foreground, rw23's
  brother-2 sword across the brute's chest.

THE SKIES (two; each costs one more build, about 2 s, per render command that has work in it)
  "wastes"  nether_wastes: the dark red haze of the home bastion, of "the older version of the world" (gt19, pt20:
            it MUST be this one, gt19 is a match cut on gt18) and of the treasure corner (fl16_treasure: an
            enclosed corner, no fog in the frame: under any biome it renders the same; a third sky would cost a
            build for nothing). Every scouting still of the set was made under it.
  "soul"    soul_sand_valley (a bastion stands in the four nether biomes: the game's tag bastion_remnant): the
            fog and the void of the second bastion's world are TEAL. "New world, different bastion, same boots"
            reads on the first frame out of black; the brute under his lantern stands out against it; the flash
            cut fl16_bridge (teal) -> fl16_treasure (enclosed gold) -> fl16_home (red) shows three worlds, which is
            the story's risk for beat 16. Lighting of the subjects is unchanged (the fog starts at 10 blocks; the
            lanterns and the lava glow are the same). Compared side by side with nether_wastes on four bridge beats:
            out/test/sixseconds_scout_sky_*_soul_sand_valley.png against sixseconds_set_<beat>.png (the lead after
            the restart looked at the four pairs side by side: the same lanterns, the same lava, the void teal
            instead of red; the runner's teal shirt against the teal void in br13 reads by brightness only).
            A third biome for the treasure corner was tried (warped_forest: out/test/
            sixseconds_scout_sky_b16b_treasure_flash_warped_forest.png against sixseconds_set_b16b_treasure_flash.png):
            the same picture, nothing of the fog reaches that enclosed frame, so no third sky.
            Its cost, measured (tools.sixseconds_palette --sky soul): the teal fill lifts the blackstone, so the
            brute's separation drops: br12 x 1.52 (1.74 under nether_wastes), fl16_bridge x 1.56, br15 x 3.25 (its
            new camera): all pass the 1.5 rule, br12 and fl16_bridge at the limit (their docstrings say what to do).
            Sky segments of the film: 1-494 wastes, 495-753 soul, 754-1233 wastes (the am_michael film: 1-667,
            668-1020, 1021-1578).
"""
import importlib
import os
import sys
import traceback
import types

from engine import narration, nether, shots
from films import sixseconds_common as SC

FPS = 24

# FIVE DIRECTORS EDIT FIVE FILES AT THE SAME TIME: a half-written sequence file must not stop the other four from
# building and scouting. So each sequence module is imported, and each shot function called, inside a guard: an
# error is printed loudly (module, shot, traceback) and that shot gets a plain stand-in (its location's camera, its
# lantern levels, nobody in it); the rest of the film builds. SIXSECONDS_STRICT=1 in the environment turns the guard
# off (the orchestrator's merge, the final render and the contact sheets of record run strict).
STRICT = os.environ.get("SIXSECONDS_STRICT", "") not in ("", "0")
SEQUENCE_FILES = {"gate": "films.sixseconds_gate", "row": "films.sixseconds_row", "pit": "films.sixseconds_pit",
                  "bridge": "films.sixseconds_bridge", "flash": "films.sixseconds_flash"}
BROKEN = {}        # sequence or shot name -> the error text (filled by build(); empty when everything built)


def _import(seq):
    """The module of one sequence (None, and the error in BROKEN, when it does not import and STRICT is off)."""
    try:
        return importlib.import_module(SEQUENCE_FILES[seq])
    except Exception:                                         # SyntaxError, ImportError, anything at import time
        if STRICT:
            raise
        BROKEN[seq] = traceback.format_exc()
        # render.py lists a film's sources from sys.modules: keep the broken file in that list under a stand-in
        # module, so that the edit which repairs it is seen as a change of the film
        stand = types.ModuleType(SEQUENCE_FILES[seq] + "_broken")
        stand.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                      SEQUENCE_FILES[seq].split(".")[-1] + ".py")
        sys.modules[stand.__name__] = stand
        print("[sixseconds] !!! SEQUENCE %s DOES NOT IMPORT: its shots get stand-ins\n%s" % (seq, BROKEN[seq]),
              file=sys.stderr)
        return None


# the stand-in of a shot whose function is missing or raised: its location's camera and lantern levels, nobody in it
STAND_IN = {"gate": ("gate", "home"), "row": ("ingot_row", "home"), "pit": ("pit", "pit"),
            "bridge": ("bridge_shoulder", "bridge"), "flash": None}
FLASH_STAND_IN = {"fl16_bridge": ("flash_bridge", "bridge"), "fl16_treasure": ("flash_treasure", "treasure"),
                  "fl16_home": ("flash_home", "home")}

# The narration: stories/piglin.json word for word, one entry per sentence (164 words). Pauses are after the
# sentence, voice to voice, in FILM seconds (the tape speed never shortens them; default 0.35 s).
# THE CLIENT'S NARRATOR (Dec 2): am_adam played 1.35 x faster with the pitch rising (tape_speed: the reels' ElevenLabs
# "Adam" sped up in CapCut with pitch on; tools/narrate.py, TAPE SPEED). Speech 32.5 s at 5.05 words/s; with these
# pauses the film is 51.42 s = 1234 frames (it was 65.75 s = 1578 with am_michael at 1.0). No line is a question:
# no "lift". Every word and every pause as before but five, each for a picture (THE CLIENT'S NARRATOR above); the
# changed ones are whole frames (x / 24 s) where they open time, so every later sentence keeps its phase against the
# frame grid, on which the one-frame captions depend (tools/sixseconds_revoice_retime.py --fit).
NARRATION = {
    "voice": "am_adam", "speed": 1.0, "tape_speed": 1.35,
    "tail": 2.35,                                   # "Nothing." held 2.0 s, then the last 8 frames black (END_BLACK)
    "lines": [
        {"text": "In this bastion, I'm the only one who doesn't like gold.", "id": "b01", "pause": 0.45},
        {"text": "My brothers will stare at one ingot for six seconds.", "id": "b02", "pause": 0.4},
        {"text": "Somebody has to guard the place.", "id": "b03", "pause": 0.65},      # the gate frame is learned
        # 0.35 + 7 frames: the run in through the gateway keeps its 33 frames and the boot shot starts in this
        # silence (pt05_boots 7 frames before its sentence's cut): the legs sprint in and skid before "He wore"
        {"text": "One day, a player ran in.", "id": "b04", "pause": 0.641667},
        {"text": "He wore golden boots, so my brothers thought he was family.", "id": "b05", "pause": 0.6},
        {"text": "He dug a hole, and they fell in.", "id": "b06", "pause": 0.65},      # the third piglin lands
        {"text": "He threw gold, and they threw back ender pearls.", "id": "b07", "pause": 0.35},
        # 0.9 + 6 frames: the full beat on the pile is kept (19 frames after "gravel") and the brute's charge starts
        # in this silence (pt09_axe 6 frames before its sentence's cut: the shot is 1.42 s, not 1.17)
        {"text": "Mostly gravel.", "id": "b08", "pause": 1.15},
        {"text": "I hit him with my axe.", "id": "b09", "pause": 0.25},                # cut on the knock-back
        # "ended": the snap to black ON the word, the caption held on the black; the empty bridge comes up out of
        # black in the silence, 9 frames before "New" (br11 starts 7 frames before its sentence's cut): the 0.5 s
        # is the storyteller's beat after the end of a world (the story check: 0.2 s ran "ended. New world" together)
        {"text": "He turned into smoke, and the whole world ended.", "id": "b10", "pause": 0.5},
        {"text": "New world, different bastion, same boots.", "id": "b11", "pause": 0.45},
        # 0.4 - 9 ms (not heard): "on a pillar" puts two short words in 2.7 frames; at this sentence's phase against
        # the frame grid every caption keeps two frames, with 11 ms or more either side to spare (--fit)
        {"text": "Every world has a bastion, and every bastion has me.", "id": "b12", "pause": 0.391},
        {"text": "He hid on a pillar and threw gold at me.", "id": "b13", "pause": 0.35},
        {"text": "I looked at it for zero seconds.", "id": "b14", "pause": 0.45},
        {"text": "I can wait, and he can't.", "id": "b15", "pause": 0.8},              # the first flash before "I"
        {"text": "I ended a full stack of worlds.", "id": "b16", "pause": 0.9},        # the home flash settles
        {"text": "I started waiting at the gate.", "id": "b17", "pause": 0.45},
        {"text": "One day, he didn't come.", "id": "b18", "pause": 1.1},               # hold a full second: the turn
        # 0.5 + 17 frames: the runner's way from far down the corridor through the brute's spot and out of the frame
        # takes about 70 frames at sprint-jump speed; the story then holds on the EMPTY gateway and landing (18
        # frames of it after he is gone, as gt19 runs now; with 0.5 the cut came 2 frames after his exit)
        {"text": "He found an older version of the world, from before they added me.", "id": "b19", "pause": 1.208333},
        {"text": "In that bastion, everyone likes gold.", "id": "b20", "pause": 0.6},
        # the ending a tenth slower (The Hello's last lines too); the pause after "Six seconds." makes rw21 + rw22
        # exactly 144 frames (THE SIX-SECOND STARE: 3.485-3.526 s give 144 on the spoken voice; 3.506 is the middle.
        # With am_michael it was 2.645: the faster voice says "So today ... Six seconds." in 0.9 s less, and the
        # silence of the stare grows by as much)
        {"text": "So today I'm staring at an ingot.", "id": "b21", "pause": 0.4, "speed": 0.9},
        {"text": "Six seconds.", "id": "b22", "pause": 3.506, "speed": 0.9},
        {"text": "Nothing.", "id": "b23", "speed": 0.9},
    ],
}

# The music under the voice (the client's track; git-ignored, CONTRACT.md "Music under the narration"). Start 3.898 s
# into the track (beat 6 of its grid, less the 0.03 s fade-in; tools/music_track.py suggest sixseconds): the loop's
# turnaround (the riser and the loudest sub hit) lands at 36.5 s, frame 876, in the 1.1 s hold after "One day, he
# didn't come." (the story's turn: the brute alone in the gateway, the music up 3.8 dB there), two frames before the
# match cut into the older world, and the loop starts over on "older" (37.1 s): the older version of the world
# begins on the music's own start. The first turnaround falls on "gravel" (16.0 s, dipped under the voice). It
# drains in the stare: up 1.3 dB after "Six seconds." and gone over 2.5 s by the cut into "Nothing." (48.4 s), so
# the second half of the six seconds goes quiet and "Nothing." and the last image play dry. The Reel's loop brings
# it back on frame 1. Measured (tools/music_mix.py film sixseconds, exact stems): voice over music in speech 15.5 LU
# median (12.7 the worst tenth), 1-4 kHz >= 13.5 dB; the music -31.2 LUFS under speech, up 3.4 dB in the pauses on
# average; the programme -16.00 LUFS, -2.02 dBTP.
MUSIC = {"file": "assets/music/numbers_instrumental.mp3", "start": 3.898, "end": "b23", "fade_out": 2.5}

# The skies (engine.nether.Stage: preset "nether" + the biome whose fog the game shows; keys nether.SKY_KEYS).
# render.py builds the film once per sky that has work. Two entries, each for a reason (module docstring):
SKIES = {
    "wastes": dict(preset="nether", biome="nether_wastes"),       # home, the older world, the treasure corner
    "soul": dict(preset="nether", biome="soul_sand_valley"),      # the second bastion's world: the bridge
}

# The shot plan: (shot = the function's name, beat, sequence file, sky, where it starts). A start is a sentence id
# (the cut is Sentence.cut: two frames before its first word), (sentence id, word): a cut inside the sentence before
# that word (nar.cut_before: never inside the word before it), or (sentence id, frames): that many frames after
# (negative: before) the sentence's own cut.
SHOTS = [
    ("gt01_landing", 1, "gate", "wastes", "b01"),
    ("rw02_ingots", 2, "row", "wastes", "b02"),
    ("gt03_guard", 3, "gate", "wastes", "b03"),           # THE GATE FRAME (1st)
    ("gt04_runin", 4, "gate", "wastes", "b04"),
    ("pt05_boots", 5, "pit", "wastes", ("b05", -7)),      # THE BOOT FRAMING (1st): the legs sprint in, in the silence
    #                                                       after "ran in", 9 f before "He wore golden boots,"
    ("rw05_family", 5, "row", "wastes", ("b05", "so")),   # the brothers turn from the gold to the boots: "so my ..."
    ("pt06_dig", 6, "pit", "wastes", "b06"),              # THE PIT CAMERA (1st); the pit is dug from here ...
    ("pt07_pearl", 7, "pit", "wastes", "b07"),
    ("pt08_gravel", 8, "pit", "wastes", "b08"),
    ("pt09_axe", 9, "pit", "wastes", ("b09", -6)),        # the brute's charge starts in the silence after "gravel"
    ("pt10_smoke", 10, "pit", "wastes", "b10"),           # ... to here; RESET: black from "ended" to the cut
    ("br11_boots", 11, "bridge", "soul", ("b11", -7)),    # THE BOOT FRAMING (2nd), out of black, 9 f before "New"
    ("br12_blocks", 12, "bridge", "soul", "b12"),
    ("br13_pillar", 13, "bridge", "soul", "b13"),
    ("br14_zero", 14, "bridge", "soul", "b14"),
    ("br15_wait", 15, "bridge", "soul", "b15"),
    ("fl16_bridge", 16, "flash", "soul", ("b16", -8)),     # three flash cuts: 8 frames before "I" ...
    ("fl16_treasure", 16, "flash", "wastes", ("b16", "full")),    # ... snap, on "full" ...
    ("fl16_home", 16, "flash", "wastes", ("b16", "worlds")),      # ... snap, on "worlds"
    ("gt17_waits", 17, "gate", "wastes", "b17"),
    ("gt18_nocome", 18, "gate", "wastes", "b18"),         # THE GATE FRAME (2nd): he waits in the gateway
    ("gt19_older", 19, "gate", "wastes", "b19"),          # THE GATE FRAME (3rd): the match cut, he is gone
    ("pt20_likes", 20, "pit", "wastes", "b20"),           # THE PIT CAMERA (2nd); the older world, no brute
    ("rw21_stare", 21, "row", "wastes", "b21"),           # THE INGOT ROW (2nd); the stare starts here ...
    ("rw22_six", 22, "row", "wastes", "b22"),             # ... 144 frames ...
    ("rw23_nothing", 23, "row", "wastes", "b23"),         # ... to this cut; the reverse angle (beat 23's fallback)
]
RESETS = {"pt10_smoke": "ended"}       # the picture snaps to black ON this word and stays black to the end of the
#                                        shot, the caption held on it (the encoder's dip; nothing is rendered less)
SNAPS = {"fl16_treasure": 2, "fl16_home": 2}     # black on the first N frames of these shots (between flash cuts)
END_BLACK = 8      # the plain cut to black: the last 8 frames (0.33 s), after the 2.0 s hold on "Nothing."


def _start(nar, start):
    """(Sentence, cut frame) of a SHOTS start."""
    if isinstance(start, str):
        sent = nar.sentence(start)
        return sent, sent.cut
    sid, what = start
    sent = nar.sentence(sid)
    if isinstance(what, str):
        return sent, nar.cut_before(nar.word(what, sentence=sent))
    return sent, sent.cut + int(what)


def timeline(nar):
    """The shot plan with its frames, from the spoken narration: [sixseconds_common.ShotInfo] in film order."""
    cuts = [_start(nar, start) for _n, _b, _q, _s, start in SHOTS]
    assert cuts[0][1] == 1, "the first shot starts the film"
    ends = [c - 1 for _s, c in cuts[1:]] + [nar.frames]
    rows = []
    for (name, beat, seq, sky, _start_), (sent, a), b in zip(SHOTS, cuts, ends):
        assert b >= a, "shot %s is empty" % name
        assert seq in SC.PREFIX and name.startswith(SC.PREFIX[seq]), "shot %s: prefix of %s" % (name, seq)
        assert sky in SKIES, "shot %s: no sky %s" % (name, sky)
        mine = [w for w in nar.words if a <= w.frame <= b]
        words = [(w.caption, w.frame) for w in mine]
        if mine:
            # no word across a cut: a word ends inside its shot, or (running speech, the flash cuts) in the very
            # frame the next word starts in, which is then the first frame of the next shot and shows that word
            last = mine[-1]
            assert last.frame_end <= b or (last.frame_end == b + 1 and nar.words[last.index + 1].frame == b + 1), \
                "a word straddles the end of %s" % name
        row = SC.ShotInfo(name=name, beat=beat, sequence=seq, sky=sky, sentence=sent, frame_start=a, frame_end=b,
                          frames=b - a + 1, seconds=(b - a + 1) / float(nar.fps), words=words)
        if name in RESETS:
            row.black = (nar.at(RESETS[name], sentence=sent), b)
        elif name in SNAPS:
            row.black = (a, a + SNAPS[name] - 1)
        rows.append(row)
    rows[-1].black = (nar.frames - END_BLACK + 1, nar.frames)
    for prev, nxt in zip(rows, rows[1:]):
        prev.next, nxt.prev = nxt.name, prev.name
    by = {r.name: r for r in rows}
    stare = by["rw21_stare"].frames + by["rw22_six"].frames
    assert stare == SC.STARE_FRAMES, "the six-second stare is %d frames, not %d" % (stare, SC.STARE_FRAMES)
    return rows


def caption_cuts(rows):
    """The frames on which a spoken word's caption clears: every cut of the plan (a word never stays on past a cut;
    "ended" stays on the reset's black, which is inside pt10)."""
    return [r.frame_start for r in rows[1:]]


def caption_plan(nar, cuts):
    """[(caption, first index, end index)] (0-based frame indices, the end exclusive) of the film's captions: the
    narrator's own rules (engine.narration RULES: a caption is never late, at most ONE frame early, never across a
    cut), with its min_frames rule carried one caption further back (films/twentyminutes.py's, where the same fast
    narrator first needed it; The Crammys took it too). With the client's narrator two short words often follow
    each other ("on a pillar", "has a bastion", "and he can't", "at the gate"): engine.narration captions() starts a
    one-frame caption a frame early only by taking a frame from the caption before it when that one keeps two, so
    "a" after a two-frame "on" stayed one frame. Here the caption before may ALSO start one frame early (each caption
    at most one frame, as the engine allows any moved-up caption), chosen by dynamic programming: the fewest
    one-frame captions possible under those rules (tools.sixseconds_timeline --check proves the count is the minimum
    by trying every placement), then the fewest captions moved up. Where the engine's own captions are already the
    best, they are the same."""
    fps = float(nar.fps)
    natural = []
    for c, t0, t1 in nar.captions(cuts=cuts, min_frames=1):          # the strict rule: every word on its own frame
        natural.append((c, int(round(t0 * fps + 0.25)), int(round(t1 * fps + 0.25))))
    cut0 = sorted(int(c) - 1 for c in cuts)                           # 0-based, as captions() has them
    n = len(natural)
    inf = (10 ** 9, 10 ** 9)

    def allowed(i, d):
        k0 = natural[i][1]
        floor = max([0] + [c for c in cut0 if c <= k0])
        return d == 0 or k0 - 1 >= floor

    # best[i][d] = (one-frame captions, captions moved) among 0..i-1, caption i starting d frames early
    best = [[inf, inf] for _ in range(n + 1)]
    back = [[0, 0] for _ in range(n + 1)]
    best[0] = [(0, 0), (0, 1) if allowed(0, 1) else inf]
    for i in range(n):
        for d in (0, 1):
            if best[i][d] == inf:
                continue
            k0 = natural[i][1] - d
            for d2 in ((0, 1) if i + 1 < n else (0,)):
                if i + 1 < n and not allowed(i + 1, d2):
                    continue
                k1 = natural[i][2] if i + 1 == n else min(natural[i][2], natural[i + 1][1] - d2)
                if k1 <= k0:
                    continue
                v = (best[i][d][0] + (k1 - k0 < 2), best[i][d][1] + d2)
                if v < best[i + 1][d2]:
                    best[i + 1][d2], back[i + 1][d2] = v, d
    shift = [0] * n
    d = 0 if best[n][0] <= best[n][1] else 1                          # (the virtual caption after the last: 0)
    for i in range(n, 0, -1):
        d = back[i][d]
        shift[i - 1] = d
    out = []
    for i, (c, k0, k1) in enumerate(natural):
        a = k0 - shift[i]
        b = k1 if i + 1 == n else min(k1, natural[i + 1][1] - shift[i + 1])
        out.append((c, a, b))
    return out


def captions(nar, cuts):
    """build()'s "captions" [(word, t0, t1)] in seconds (engine.narration's format: t0 a quarter frame before its
    frame) from caption_plan()."""
    fps = float(nar.fps)
    return [(c, round((a - 0.25) / fps, 5), round((b - 0.25) / fps, 5)) for c, a, b in caption_plan(nar, cuts)]


def build(scene, sky=None):
    """Build the film with `sky` active (None: the first of SKIES):
    {"film", "captions", "narration", "stage", "context"}."""
    # 1. the voice: stops here (NarrationError) if narration/sixseconds.json was not spoken from NARRATION
    nar = narration.load(__name__, NARRATION, fps=FPS)
    print(nar.summary())
    rows = timeline(nar)

    # 2. the set, the stage (it builds the active sky), the shared context
    bas = SC.build_set(scene)
    film = shots.Film(scene, fps=FPS)
    st = nether.Stage(scene, film, bas, skies=SKIES, sky=sky)
    C = SC.Six(st, nar, {r.name: r for r in rows})

    # 3. every shot of the plan, in order, tagged with its sky
    for r in rows:
        s = st.shot(r.name, nar.seconds(r.frames), sky=r.sky)
        assert (s.frame_start, s.frame_end) == (r.frame_start, r.frame_end), (r, s.frame_start, s.frame_end)
        C.shots[r.name] = s
    assert film.shots[-1].frame_end == nar.frames

    # 4. the pictures: each shot's function from its sequence file, IN TIMELINE ORDER (characters are keyed in
    #    frame order); particles never live across a change of sequence. A sequence that does not import, or a shot
    #    function that raises, gets the stand-in (see STRICT above) and is named in BROKEN.
    BROKEN.clear()
    modules = {seq: _import(seq) for seq in SEQUENCE_FILES}
    before = None
    for r in rows:
        if before is not None and r.sequence != before:
            C.time_jump(r.frame_start)
        s = C.shots[r.name]
        fn = getattr(modules[r.sequence], r.name, None) if modules[r.sequence] is not None else None
        try:
            if fn is None:
                raise AttributeError("films/sixseconds_%s.py has no function %s" % (r.sequence, r.name))
            fn(st, s, C, nar)
        except Exception:
            if STRICT:
                raise
            BROKEN[r.name] = traceback.format_exc()
            print("[sixseconds] !!! SHOT %s (%s) FAILED: it gets a stand-in\n%s" % (r.name, r.sequence,
                                                                                  BROKEN[r.name]), file=sys.stderr)
            cam, light = STAND_IN[r.sequence] or FLASH_STAND_IN[r.name]
            C.cam(s, cam, handheld=0.004)
            C.lights(s, light)
        before = r.sequence
    if BROKEN:
        print("[sixseconds] !!! %d part(s) built as stand-ins: %s" % (len(BROKEN), ", ".join(BROKEN)),
              file=sys.stderr)

    # 5. the encoder's black: the reset, the snaps between the flash cuts, the end; then hide everybody outside
    #    their shots
    for r in rows:
        if r.black is not None:
            a, b = r.black
            st.dip(a, out=0, hold=b - a + 1, back=0)
    st.finish()
    # every dropped item an engine call made by itself must be in the cast (else it lies in every later shot)
    stray = SC.unregistered_items(st)
    if stray:
        msg = "[sixseconds] !!! %d dropped item(s) not registered with the Stage (C.item / C.adopt): %s" % (
            len(stray), ", ".join(stray))
        if STRICT:
            raise RuntimeError(msg)
        BROKEN["items"] = msg
        print(msg, file=sys.stderr)

    # 6. this film's final quality (a measured study): 540x960 at 16 samples, upscaled to 1080x1920 at encode
    scene.render.resolution_x, scene.render.resolution_y = SC.FINAL_RES
    scene.cycles.samples = SC.FINAL_SAMPLES

    # 7. the captions: one word at a time; a word never stays on past ANY cut (the flash cuts included); "ended"
    #    stays on the black of the reset (it holds until the cut into br11); the narrator's rules with a short word's
    #    early start carried one caption further back (caption_plan: the client's fast narrator)
    caps = captions(nar, caption_cuts(rows))
    return {"film": film, "captions": caps, "narration": nar, "stage": st, "context": C}
