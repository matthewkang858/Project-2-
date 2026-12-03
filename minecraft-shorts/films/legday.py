"""Leg Day: 48.75 narrated seconds (1170 frames), 24 sentences, 25 shots, two skies. Told by the town's one redstoner.

    "In this town, everyone wants to get ripped. ... They call it leg day. I call it reloading."
                 (stories/redstoner.json: the story, the picture of every beat, the risks and their fallbacks;
                  SHOTLISTS.md has the same as a table)

This file is the lead director's: the narration (the clock of the film), the skies, the shot plan, the world state
of the anvil wall from shot to shot (SHELF, REARM) and build(). The pictures are made by five sequence files, one
place each, one function per shot (the contract, the set, the places, the shared cameras, the cast and the helpers:
films/legday_common.py; the set itself: films/legday_set.py):

    films/legday_square.py  sq01 sq02 sq07 sq08 sq09 sq10        the village square: the squats at the well, the
                                                                 stone row (beats 2 AND 3, one take), the bench,
                                                                 the arms, the piston column
    films/legday_pens.py    pn04 pn05 pn06 pn17                  the chicken and cow pens (milk loop, hiding)
    films/legday_climb.py   cl11_anvil cl11 cl12                 the anvil wall from the road and the stair: the
                            cl22_anvil cl22 cl23                 held anvil big (the lead's insert), the climb and
                                                                 the legs, in gold AND their exact repeats at dusk
                                                                 (one hand makes both)
    films/legday_top.py     tp13 tp14 tp18 tp24                  the wall top: the twelfth sticky piston, the
                                                                 dust, the lever, "reloading" (gold and dusk)
    films/legday_road.py    rd15 rd16 rd19 rd20 rd21             the road at the wall's foot and the meadow: the
                                                                 patrol, the charge, THE DROP, the banner and the
                                                                 bottle, Steve among the anvils

    $TTS tools/narrate.py legday --check                 # the voice is spoken and committed: narration/legday.*
    $BPY -m tools.legday_timeline [--check|--json]       # the shot plan with frames and words; caption proof
    $BPY -m tools.legday_revoice [--map F ...|--events]  # every shot old (am_michael, 1572) -> new, with its words;
                                                         #   an old frame's moment now; the clocks on the new frames
    $BPY -m tools.music_mix film legday                  # the narration with its MUSIC, mixed and measured (no frames)
    $BPY -m tools.legday_shots render --shots rd19_drop --frame 880 --zones      # stills of single shots (one
                                                         #   build per sky; 540x960, 16 samples by default)
    $BPY -m tools.legday_shots tiles --sky gold; ... --sky dusk; ... sheet       # one tile per shot
    $BPY -m tools.legday_geo --sky gold sq08_arms:470    # heads, face pixels, angle to the lens, what blocks them
    $BPY -m tools.legday_palette --sky gold 1215         # tools/palette_check on one frame at final quality
    $BPY -m tools.legday_state [--sky dusk]              # the anvil wall's world state checked on a build
    $BPY -m render legday --still 12.0 --zones           # one frame through render.py
    $BPY -m render legday --frames rd19_drop --res 270x480 --samples 10 --threads 2    # one shot as a preview
                                                         #   (each sequence its own sample count: _common)
    $BPY -m render legday --frames all --max-seconds 240 # FINAL frames: this film's final quality is 540x960 at
                                                         #   16 samples (set in build(); never pass --res/--samples)

THE VOICE IS COMMITTED (since Dec 2: the client's narrator, am_adam with "tape_speed": 1.35; "That left a banner and
a bottle." and the last line "I call it reloading." at Kokoro speed 0.9). Changing a word, a pause, the voice or a
speed below makes narration/legday.json stale (build stops) and, once spoken again, moves every cut after it: do
not, unless the orchestrator says so.
THE CLIENT'S NARRATOR (Dec 2, the re-voice): Kokoro's am_adam played 1.35 x faster with the pitch rising (the reels'
ElevenLabs "Adam" sped up in CapCut with pitch on; tools/narrate.py, TAPE SPEED). The client was told the films run
about 50 s: every word is kept (165), the speech runs 34.3 s at 4.81 words a second (51.7 s at 3.2 with am_michael),
and the film is 48.75 s = 1170 frames (65.50 s = 1572 before). Listened to first as a copy with the old pauses (out/
test/narrate_legday_am_adam_t1.35.*, 48.04 s); THREE PAUSES CHANGED, each for a picture: b19 0.8 -> 1.5 s (THE DROP:
an 18-block fall is 41 frames and a mob's death poof comes 24 frames after the kill, clocks the voice does not
shorten; released on "pulled" (legday_common RELEASE, was "back") the anvils land ON "road" (877) and rd19 holds the
poofs and the drops to 916; with 0.8 the shot would have ended 22 frames after the landing, before the poofs);
b11 0.35 -> 0.34 and b22 0.365 -> 0.385 (sub-frame phases: the two "They call it leg day." start 0.60 and 0.62 of a
frame into their frames, so cl12 and cl23 are 37 frames each with their words on the same shot frames, +2 +5 +10
+11 +16; at 0.35 b12's "leg" sat exactly on a frame boundary). No line is a question: no "lift". Heard back
(tools/narrate.py --hear narration/legday.wav, out/test/narrate_heard_legday.json): all 165 words as written,
"redstoner" as "red stoner" (the narrator's built-in respelling "red-stoner", as before) and "twelve" written "12" in
three places; heard starts against the json: median 0.5 frames, 156 of 165 within two frames, worst -4.2 ("ran",
the recogniser's early start inside speech, as in the narrator's self-test). Onset check on the delivered audio: 29
words after a silence, all within one frame. narrate.py's "LENGTH: 48.8 s is 11.2 s SHORT of one minute" is
expected for this voice. CAPTIONS: one caption is on for a single frame, "a" (169) of "and a cow" (168, 169, 170:
three words a frame apart); tools.legday_timeline proves no placement under the narrator's rules avoids it.
WITH am_michael (Nov 26, the film the five directors shot): spoken four times by the lead: 65.83 s with the first
pauses; then the pauses shaped (the two "They call it leg
day." shots made the same length, 45 frames each: the second is an exact repeat of the first; the story's turns
kept longer: before "But I'm a redstoner", after "He said that's cheating", "Nobody asked why", the drop, and before
dusk), 65.29 s; then, after the story review, (1) "That left a banner and a bottle." slowed to 0.9: measured in
SYLLABLES it was the fastest line of the film (5.4 a second against a median of 4.1), on the hardest picture (the
small bottle); the review's other candidates, the two "They call it leg day." (4.26 WORDS a second, the fastest by
words), are 4.2 syllables a second, the film's median (five monosyllables): kept at 1.0, (2) b22's pause 0.365 (from
0.35) so that b23 starts on b12's sub-frame phase (0.92 against 0.88 of a frame): the words of cl23 now fall on the
same shot frames as cl12's (+2 +7 +13 +16 +22; they were a frame early from "call" on). 65.50 s = 1572 frames, inside
the 58-66 s asked. Nobody has listened to it (no audio playback here): the pace was judged by measurement. No word of the script was cut (165 words: the story's trim
order, "even" and then "But", was not needed). Pronunciation checked with --phonemes: "redstoner" goes through the
narrator's built-in respelling "red-stoner"; everything else (Pillagers, crossbows, protein, anvils, reloading,
redstone, pixels) is said right as written: no "say" entry. The recogniser hears "cow" 105 ms later than the
voice model's timing (narrate.py CHECK); the model's timing is the one used (the recogniser is the less exact).

GUARDED BUILD: each sequence file is imported, and each shot function called, inside a guard (see STRICT below):
a broken file or shot prints "[legday] !!! ..." and gets a stand-in; LEGDAY_STRICT=1 makes every error fatal.

THE SHOT LENGTHS (the client's narrator): every shot is 1.29 to 3.96 s (sq07_bench 1.29 s and tp18_lever 1.33 s
the shortest, rd19_drop 3.96 s the longest; with am_michael 1.6 to 4.5 s), EXCEPT the two wides the lead's insert cut
(the final pass, below): cl11_climb 0.71 s ("up the wall") and cl22_dusk 0.92 s ("up before dark"), each the reveal
of a take already running (one action: the crane and the zoom out to the shelf), after its insert (1.33 / 1.21 s). sq02_reps (3.88 s) carries beats 2 AND 3
in ONE take, as the story asks ("The same take carries on and drifts back"): the stone bursts on "drops", nothing
drops, the empty grass is held, Steve steps to the next stone, the pull-back shows the row and the pickaxe; a cut at
"It drops nothing" (89) would sit four frames before the burst (93) and hide the one thing the line is about.
UNDER ABOUT 1.3 s A SHOT CARRIES ONE ACTION, NOT TWO: sq07 the planted torch and the circuit it lights (one cause, one chain: dust,
repeater, lamp, piston on "redstoner"), tp18 the flip and the dust going dark in the same tick; their head turns
are a beat after, not a second action. Shots of 1.4 to 1.6 s carry one action and its hold (pn06 the turn away and
the walk out, rd15 the captain's look, rd16 the charge stopped dead by the arrows, cl12 / cl23 the legs, sq10 the
head turned away). No cut moved to another word and no shot was merged in the re-voice: every action the story asks
of a shot still fits it (the sequence notes in the lead's re-voice report give each shot's new word frames and
every keyed frame that must move).
THE DIP: the cut from rd21 (gold, the road after the drop) to cl22_anvil (dusk, the climb again: the insert since the
lead's final pass) dips to black (DIPS):
the day passes ("before dark"), and the twelve pistons push their planks out again INSIDE the two black frames
(REARM: the trap is reloaded where nobody sees it, which is the story's point).
THE LEAD'S FINAL PASS (Dec 3, after the five sequence shoots, their reviews and fixes; the scratchpad reports
legday_shoot_pens_square.json / legday_shoot_road_climb_top.json):
  1. THE OPEN MAJOR, the held anvils on "carry ... twelve ... anvils" (cl11 / cl22: 246-907 px2 visible, 16-30 px
     dark blobs from the crane behind the four): AN INSERT. cl11_anvil (474-505, "Every day they carry twelve anvils")
     and cl22_anvil (1011-1039, "But they carried all twelve back"), each cut to its wide on the narrator's own cut
     before "up" (506 / 1040: no word and no existing cut moved). A tracking camera ahead of Kai on the stair's open
     side, 1 block above his anvil, looking back down at his front: the game's held block sits in FRONT of the hand,
     so from behind (the crane, and every insert tried from behind or beside) it is hidden; from the front and above
     it stands whole against his dark clothes: 8.5-9.7k px2 visible on the three anvil words (10-40 x the crane's),
     60-80 px at 360x640, his face to the lens. The wides keep the crane's take from its frame 32 (cl11_climb = the
     old cl11's 506-522 exactly), the dip and the re-arm moved to cl22_anvil (DIPS, REARM), the repeats hold
     (tools.legday_state, tools.legday_climb_check). films/legday_climb.py, THE LEAD'S INSERT.
  2. tp13's PISTON FACING (left to the lead): NOT defensible from the walkway (a piston faces opposite to its
     placer's nearest looking direction: placed from place_12th it would face UP). RE-STAGED: the narrator crouches on
     piston 11's head east of the gap and places it looking west (35.8 degrees down: west is the larger component):
     it faces east, its arm out beside him toward the lens; the plank went on between tp13 and tp14 (since THE
     INTEGRATION CHECK: in front of the gap from tp13's first frame and pushed onto the arm on "put", the story's
     fallback). films/legday_top.py, tp13 THE LEAD'S RE-STAGE; legday_state check 3 follows.
  3. rd19's two limits SIGNED OFF (the "road" caption over the falling bodies for 5 frames; the plank snap under the
     top icons); the red flash before the landing is gone (at="land", the road's fix pass); the game's knock-back
     stays off (measured: it would hop the five 2 blocks north behind their own anvils, hidden from the knee-height
     lens). rd21's small narrator ACCEPTED as the story's "small against the sky"; the set's narrator_edge anchor
     moved to his corner spot (one name, one point). films/legday_road.py RD19_CAM and rd21.
  4. Reviewers' last minors applied: rd16's arrows at 33 degrees and the game's size (were 56 degrees at 1.25: canes);
     sq08's narrator 0.06 further from Steve (the idle bobs had pressed the two arms together on "four": 1.9-6.1 %
     apart now). Comment fixes (RELEASE word frames, the poofs 901-906, the patrol clock's "short of the shelf"),
     tools.legday_state check 6 runnable alone.
  5. THE CUTS BETWEEN SEQUENCES (142|143, 277|278, 473|474, 559|560, 645|646, 716|717, 789|790, 821|822, 1010|1011,
     1098|1099, and the two new insert cuts 505|506, 1039|1040), last and first frames side by side from render.py's
     270x480 previews (scratchpad lead_final/cuts_a.png, cuts_b.png): changes of place with consistent screen direction
     and light; nothing to fix.
THE INTEGRATION CHECK (Dec 3, the independent check of the final pass: 8.3, no blocker, no major, three minors; each
confirmed on renders, each fixed):
  1. The insert's anvil read on "carry" but was a grey smear on "twelve" 493 and "anvils" 499 (same area, a different
     background: behind a tread edge, beside his hip against the wall). Kai's stride lead in the inserts is now 2
     (films/legday_climb.py INSERT_LEAD): the anvil hangs in front of his trousers on "carry" 487-489 and "anvils"
     499-503; "twelve" (half a stride off both) shows it beside his hand with its top plate. Chosen by looking at
     every frame of leads 0, 2 and 3; previews of both inserts re-rendered.
  2. tp13 ended on a bare arm and never showed the twelfth plank with it, so it was not the story's fallback. Now it
     is: the plank stands in front of the gap from tp13's first frame (set before the film; legday_common LegDay
     .__init__) and the twelfth piston, placed behind it on "put", pushes it out onto its spot on the arm (the
     engine's own push). TP13_CAM aimed 0.6 lower so the plank stays above most of the caption band (palette passes).
     tools.legday_state check 3 checks the plank's place on 560 / 581 / 584 / 606.
  3. The insert's docstrings named the 30 mm framing as INSERT_CAM and the wrong size: corrected (27 mm, box 90-120
     px at 540); the 27 mm palette passes.
THE PREVIEW REVIEW (Dec 3: the whole film rendered at 360x640 / 8 samples, watched with the voice and the music by
two reviewers, viewer and motion; 3 majors, 4 minors; each checked on the preview frames and the build first):
  1. tp13 (MAJOR): the integration check's plank in front of the gap (2. above) hid the slime-green face for the
     whole shot: "I put a sticky piston" showed a plank lurching at the lens. Back to the lead's re-stage: the green
     face bare at the arm's end from "put" to the cut, the plank on its arm from tp14's first frame (the story's
     fallback "cut the plank placing"; rd19 shows the planks on their arms). LegDay.__init__ no longer moves it.
  2. tp18 (MAJOR): from the north-west the twelve anvils stood armed in plain view for 24 frames after the lever
     went off (the game drops them within 2 ticks; the film drops them in rd19 on "pulled", the overlapping action
     of the cut): a dud lever. TP18_CAM is now from the west: his face, his thin arm, the lever, the dust leaving the
     pier going dark, and no part of the row (tools.legday_state check 13, every frame of tp18).
  3. The climb (MAJOR, both lenses): the half-block step-ups popped in one frame under the smooth tracking cameras,
     a 6 Hz judder of the hero and his anvil in the inserts and the legs shots (9.6 % of the frame per pop). Now
     drawn as the game draws an observed player, a 2-frame ramp (films/legday_climb.py STEP_LERP): 2.7 % at worst.
  4. sq09 (minor): the tilt now leaves 3 frames later ("twelve" 418), so the piston's 2-tick push plays in the
     still low frame; the same top by 435.
  5. Accepted as they are, with the measurements in the shots' docstrings: tp24's small face (60 px cannot be had
     with the last anvils inside the safe area; rd21's acceptance no longer cites tp24), the dusk close shots' light
     (a game-true lantern at tread height has no place to stand; lanterns are not boosted).
THE SECOND PREVIEW REVIEW (Dec 3: the whole film again, viewer and sync lenses; 3 minors, two of them the same tp13
finding; each checked on the preview frames and the build first; the last pass before the final render):
  1. tp13 (minor): the bare green face's lower rim sat on the caption band (green to y 62.8 %, "sticky" / "piston"
     from 62.7 %). TP13_CAM aimed 0.4 lower (TP13_CAM_R2, target z 16.55): the green y 46-59 %, the twelfth 100 %
     inside the safe area @590 (was 90 %), his head still under the top icons (y 19.7 % at its highest).
  2. tp18 (minor): after the flip the lens saw the crown of his head (his face 75-79 degrees off the lens, pitch
     included, 794-821). No glance down the handle now: his eyes come up to a point just below the lens over
     799-807 and hold: his face 29 degrees off on "lever" 805, 22 from 807 to the cut. The camera is unchanged.
THE END: the last image holds 1.75 s after "reloading" (its sound ends on 1122, black from 1165; the story: "hold
one second after the last word, then cut to black"; the brief: about two), then the last 6 frames are black
(END_BLACK); the Reel loops to frame 1.
"""
import importlib
import os
import sys
import traceback
import types

from engine import narration, shots
from films import legday_common as LC
from films import lookdev as L

FPS = 24

# FIVE DIRECTORS EDIT FIVE FILES AT THE SAME TIME: a half-written sequence file must not stop the other four from
# building and scouting. So each sequence module is imported, and each shot function called, inside a guard: an
# error is printed loudly (module, shot, traceback) and that shot gets a plain stand-in (its location's camera,
# its torch levels, nobody in it); the rest of the film builds. LEGDAY_STRICT=1 in the environment turns the guard
# off (the orchestrator's merge, the final render and the contact sheets of record run strict).
STRICT = os.environ.get("LEGDAY_STRICT", "") not in ("", "0")
SEQUENCE_FILES = {"square": "films.legday_square", "pens": "films.legday_pens", "climb": "films.legday_climb",
                  "top": "films.legday_top", "road": "films.legday_road"}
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
        print("[legday] !!! SEQUENCE %s DOES NOT IMPORT: its shots get stand-ins\n%s" % (seq, BROKEN[seq]),
              file=sys.stderr)
        return None


# the stand-in of a shot whose function is missing or raised: its location's camera, nobody in it (the torch
# level follows the shot's own sky: "gold" or "dusk", the same in every build)
STAND_IN = {"square": "square_wide", "pens": "pens_wide", "climb": "climb", "top": "top_row", "road": "road_shelf"}

# The narration: stories/redstoner.json word for word, one entry per sentence (165 words). Pauses are after the
# sentence, voice to voice, in FILM seconds (the tape speed never shortens them); default 0.35 s.
# THE CLIENT'S NARRATOR (Dec 2): am_adam played 1.35 x faster with the pitch rising (tape_speed: the reels' ElevenLabs
# "Adam" sped up in CapCut with pitch on; tools/narrate.py, TAPE SPEED). Speech 34.3 s at 4.81 words/s; with these
# pauses the film is 48.75 s = 1170 frames (it was 65.50 s = 1572 with am_michael at 1.0). Speeds as before (b20 and
# b24 at Kokoro 0.9, before the tape). No line is a question: no "lift".
NARRATION = {
    "voice": "am_adam", "speed": 1.0, "tape_speed": 1.35,
    "tail": 2.0,                                    # the last image holds about 1.75 s after the last word, then the
    #                                                 last 6 frames are black (END_BLACK: the story's cut to black)
    "lines": [
        {"text": "In this town, everyone wants to get ripped.", "id": "b01"},
        {"text": "Steve mines stone with his fists.", "id": "b02"},
        {"text": "It drops nothing, and he counts that as one rep.", "id": "b03", "pause": 0.45},
        {"text": "There's a chicken farm, and a cow farm for protein shakes.", "id": "b04"},
        {"text": "Milk doesn't even fill you up.", "id": "b05", "pause": 0.45},     # the bucket's loop needs it
        {"text": "I haven't told them.", "id": "b06", "pause": 0.6},                # he walks off; the turn:
        {"text": "But I'm a redstoner.", "id": "b07", "pause": 0.45},
        {"text": "My arms are three pixels wide, and theirs are four.", "id": "b08", "pause": 0.45},
        {"text": "Steve asked how much my piston lifts, and I said twelve blocks.", "id": "b09"},
        {"text": "He said that's cheating.", "id": "b10", "pause": 0.6},            # to the wall
        # 0.34 (the default 0.35 less 10 ms): b12 on the sub-frame phase 0.60 of a frame, where its five words fall
        # on the same shot frames as b23's (see b22); at 0.35 its "leg" sat exactly ON a frame boundary (phase 0.84)
        {"text": "Every day they carry twelve anvils up the wall.", "id": "b11", "pause": 0.34},
        {"text": "They call it leg day.", "id": "b12", "pause": 0.7},               # = b23: the same 37 frames
        {"text": "Under each anvil, I put a sticky piston.", "id": "b13"},
        {"text": "Nobody asked why.", "id": "b14", "pause": 0.8},                   # the story turns: the patrol
        {"text": "Then the pillagers came.", "id": "b15", "pause": 0.45},
        {"text": "Everyone ran out to punch them.", "id": "b16"},
        {"text": "Pillagers have crossbows, so everyone hid behind the cows.", "id": "b17", "pause": 0.5},
        {"text": "I flipped one lever.", "id": "b18", "pause": 0.45},
        # 1.5 s (was 0.8, the re-voice): THE DROP keeps the game's clocks, which the faster voice does not shorten:
        # an 18-block fall takes 41 frames (legday_common LAND_AFTER) and a mob's death poof comes 24 frames after
        # the kill. Released on "pulled", the anvils land ON "road"; with 0.8 the shot ended 22 frames after the
        # landing, before the poofs and the drops (they would have bloomed in rd20's push)
        {"text": "Twelve pistons pulled back, and twelve anvils fell on the road.", "id": "b19", "pause": 1.5},
        # slowed after review: by syllables the fastest line (5.4/s at 1.0), on the smallest picture (the bottle)
        {"text": "That left a banner and a bottle.", "id": "b20", "pause": 0.5, "speed": 0.9},
        {"text": "Steve still says redstone is cheating.", "id": "b21", "pause": 0.7},   # the day passes (dip)
        # 0.385: b23 on b12's sub-frame phase (0.62 against 0.60 of a frame, both mid-window): its words fall on the
        # same shot frames as b12's (+2 +5 +10 +11 +16), and cl23 is cl12's length
        {"text": "But they carried all twelve back up before dark.", "id": "b22", "pause": 0.385},
        {"text": "They call it leg day.", "id": "b23", "pause": 0.7},               # = b12; before the last line
        # the last line a tenth slower: the storyteller slows down for the ending (Kokoro speed, before the tape)
        {"text": "I call it reloading.", "id": "b24", "speed": 0.9},
    ],
}

# The music under the voice (the client's track; git-ignored, CONTRACT.md "Music under the narration"). Start 2.619 s
# into the track (beat 4, a downbeat, less the 0.03 s fade-in: the film opens on a bar; tools/music_track.py suggest
# legday ranks it first): the loop's turnaround (its loudest sub-bass hit and the riser) lands twice on the story:
# at 17.28 s (frame 415), ducked under "...and I SAID twelve blocks", as the column rises on the lever (sq09: "said"
# 414), and at 37.74 s (frame 906) in the 1.5 s silence after "...fell on the road." (the music up 5 dB there, the
# film's one full rise): after the anvils land (877) and on the last of the poofs (901-906: the kill on the landing
# since the road's fix pass), with the next loop starting under
# "That left a banner and a bottle.". THE END: the music drains over 0.8 s from "...leg DAY." (b23) and is silent
# on the cut before "I call it reloading." (b24's cut, 1099 = 45.75 s): the punchline, the trap reloaded by their
# workout, and the 2 s hold on the re-armed row play dry, as The Hello's twist does; the Reel's loop brings the music
# back on frame 1. Measured (tools.music_mix film legday; audio-only out/test/music_film_legday.m4a, not committed):
# voice over music in speech 15.7 LU (400 ms windows, p10 13.0), 14.3 (3 s, p10 13.1), through a phone 15.4 / 13.9;
# 1-4 kHz bands >= 14.3 dB; music -31.3 LUFS under speech, up +2.5 dB in pauses (max +6.8); programme -16.00 LUFS,
# -2.02 dBTP. Without the end (out/test/music_film_legday_noend.m4a) the numbers are the same (15.6 / 14.2): the
# end is the story's choice, not the level's. Nobody has listened to it by ear.
MUSIC = {"file": "assets/music/numbers_instrumental.mp3", "start": 2.619, "end": "b24", "fade_out": 0.8}

# The skies (films.lookdev.Stage: arguments of look.set_time / look.setup_compositor). render.py builds the film
# once per sky that has work. az = where the sun stands, degrees counter-clockwise from east (90 = north).
# Two entries, each for a reason (each costs one more build, about 3 s, per render command that has work in it):
SKIES = {
    # beats 1-21, every place: the set's own golden sky (films/legday_set.py SKIES: every scouting still of the set
    # was made under it). THE SUN IS DUE EAST: the anvil wall's road face looks INTO it (lit, its shadow falls west,
    # off the road: the story's "build it so its road face looks at the sun"); the patrol walking south and the
    # runners going north are side-lit on their east halves, and every camera looking north or south along the
    # road has the sun 90 degrees off its axis (CONTRACT: 60-120 degrees for cast shadows). The illagers builder's
    # measurement (beat 15 backlit under the look-dev az 62) is answered by it: under az 0 the patrol's faces, seen
    # from the road looking north, are lit from the east. The square and the pens were staged for it: the players
    # there face EAST or south (the road, the lens). The morning sun of a training town; at dusk the sun has gone
    # round to the west (the day passes over the film).
    "gold": dict(preset="golden", az=0.0, el=27.0, bloom=1.0, grade="warm"),
    # beats 22-24 ("before dark"): the set's dusk, the sun gone down in the WEST behind the wall as seen from the
    # road (az 185, el 5): the road face in shadow, lit by its lanterns (LIGHTS "dusk": 1.4, the look-dev dusk level,
    # never more: lit stone beside a lantern is on the palette limit), an indigo sky with the first stars and pink
    # clouds over the wall top. COMPARED SIDE BY SIDE with gold on the shared frame (cl11 / cl22: the set builder's
    # out/test/legday_set_b11_climb.png against legday_set_b22_climb.png, and the lead's scout stills of the stubs
    # out/test/legday_scout_cl11_climb_704.png / legday_scout_cl22_dusk_1408.png, the same frame of the shot):
    # blue afternoon against indigo with stars, nobody can take one for the other. KNOWN AND ACCEPTED: tools/palette_check's rule "stone not magenta" (G >= 0.92 R) fails on
    # the wall top at dusk (tp24: G/R 0.90, rgb(123,111,105), with the lanterns OFF 0.87): it is the warm dusk sky
    # on the stone, B under G, not magenta; the rule cannot tell warm from magenta (engine/fixtures' notes, the set
    # builder's report). Do not "fix" it by boosting lanterns. (After review the stub's tp24 camera, from the east,
    # passes it: G/R 0.95 on 1545; another frame of the wall top at dusk may fail it again: still accepted.)
    "dusk": dict(preset="dusk", az=185.0, el=5.0, bloom=1.3, grade="warm"),
}

# The shot plan: (shot = the function's name, beat(s), sequence file, sky, where it starts). A start is a sentence
# id (the cut is Sentence.cut: two frames before its first word) or (sentence id, word): a cut inside the sentence
# before that word (nar.cut_before: never inside the word before it). One shot per beat, except beats 2 + 3: one
# take (see the module docstring).
SHOTS = [
    ("sq01_squats", 1, "square", "gold", "b01"),
    ("sq02_reps", 2, "square", "gold", "b02"),              # beats 2 AND 3: one take, 3.88 s
    ("pn04_farms", 4, "pens", "gold", "b04"),
    ("pn05_milk", 5, "pens", "gold", "b05"),
    ("pn06_told", 6, "pens", "gold", "b06"),
    ("sq07_bench", 7, "square", "gold", "b07"),
    ("sq08_arms", 8, "square", "gold", "b08"),
    ("sq09_lifts", 9, "square", "gold", "b09"),
    ("sq10_cheating", 10, "square", "gold", "b10"),
    ("cl11_anvil", 11, "climb", "gold", "b11"),              # the lead's insert (Dec 3): the held anvil big
    ("cl11_climb", 11, "climb", "gold", ("b11", "up")),      # the wide from "up": the take entered 32 frames in
    ("cl12_legday", 12, "climb", "gold", "b12"),
    ("tp13_sticky", 13, "top", "gold", "b13"),
    ("tp14_why", 14, "top", "gold", "b14"),
    ("rd15_pillagers", 15, "road", "gold", "b15"),
    ("rd16_punch", 16, "road", "gold", "b16"),
    ("pn17_cows", 17, "pens", "gold", "b17"),
    ("tp18_lever", 18, "top", "gold", "b18"),
    ("rd19_drop", 19, "road", "gold", "b19"),
    ("rd20_banner", 20, "road", "gold", "b20"),
    ("rd21_still", 21, "road", "gold", "b21"),
    ("cl22_anvil", 22, "climb", "dusk", "b22"),              # after a dip to black (DIPS); the row re-armed in it
    ("cl22_dusk", 22, "climb", "dusk", ("b22", "up")),       # the wide from "up" (= cl11_climb frame for frame)
    ("cl23_legday", 23, "climb", "dusk", "b23"),
    ("tp24_reloading", 24, "top", "dusk", "b24"),
]
BEATS = {"sq02_reps": (2, 3)}                  # a shot that carries more than one beat (default: its own beat)
SKY_CHANGE = {}                                # no sky changes inside a shot
DIPS = {"cl22_anvil": dict(out=3, hold=1, back=3)}    # the day passes: black on the cut and one frame more (1011,
#                                                      1012), fading out from 1008, back by 1016 ("But" is on 1013:
#                                                      its caption is drawn over the dip at full strength)
END_BLACK = 6      # the story's "then cut to black": the last 6 frames (0.25 s, 1165-1170) are black (an encoder dip
#                    with no way back), after a hold of 1.75 s on the narrator at the lever; the Reel then loops

# THE ANVILS ON THE SHELF, shot by shot (the lead's: build() applies it to every shot, stand-ins included; a
# sequence director does not st.use anvils himself). films/legday_common.py SHELF names the states: which set
# (the day set falls in rd19 and lies on the road after it; the dusk set is the one "back up") and which planks
# (index 0 = the south plank, nearest the stair; 11 = the north one beside the lever, "the twelfth").
#   "eight"        day set on planks 3..10: before and during the morning climb (cl11: 8 up, 4 in hands; the
#                  twelfth piston is not there yet: the narrator sets it in tp13)
#   "eleven"       day set on planks 0..10 (tp13; tp14 until Steve sets the twelfth: C.appear(s, C.anvils[11], f))
#   "twelve"       all twelve of the day set: armed (rd15-tp18), falling (rd19), on the road (rd20, rd21)
#   "dusk_eight"   dusk set on planks 3..10 (cl22, cl23: "eight anvils already back in place")
#   "dusk_eleven"  dusk set on planks 0..10 (tp24 until Steve sets the twelfth: C.appear(s, C.anvils_dusk[11], f))
SHELF = {
    "sq01_squats": "eight", "sq02_reps": "eight", "pn04_farms": "eight", "pn05_milk": "eight",
    "pn06_told": "eight", "sq07_bench": "eight", "sq08_arms": "eight", "sq09_lifts": "eight",
    "sq10_cheating": "eight", "cl11_anvil": "eight", "cl11_climb": "eight", "cl12_legday": "eight", "tp13_sticky": "eleven",
    "tp14_why": "eleven", "rd15_pillagers": "twelve", "rd16_punch": "twelve", "pn17_cows": "twelve",
    "tp18_lever": "twelve", "rd19_drop": "twelve", "rd20_banner": "twelve", "rd21_still": "twelve",
    "cl22_anvil": "dusk_eight", "cl22_dusk": "dusk_eight", "cl23_legday": "dusk_eight", "tp24_reloading": "dusk_eleven",
}
# THE RE-ARM (the lead's, keyed by build() just before cl22_dusk's function): the twelve sticky pistons push their
# planks out again starting half a frame before cl22's first frame (the move takes 2.4 frames: [1010.5, 1012.9],
# entirely inside the dip's two black frames 1011-1012; frame 1010, at a third of the picture, still shows them in),
# the lever is on and the dust lit again from 1011. See legday_common.LegDay.rearm.
REARM = "cl22_anvil"


def timeline(nar):
    """The shot plan with its frames, from the spoken narration: [legday_common.ShotInfo] in film order."""
    cuts = []
    for name, _beat, _seq, _sky, start in SHOTS:
        if isinstance(start, str):
            sent, cut = nar.sentence(start), nar.sentence(start).cut
        else:
            sent = nar.sentence(start[0])
            cut = nar.cut_before(nar.word(start[1], sentence=sent))
        cuts.append((sent, cut))
    assert cuts[0][1] == 1, "the first shot starts the film"
    ends = [c - 1 for _s, c in cuts[1:]] + [nar.frames]
    rows = []
    for (name, beat, seq, sky, _start), (sent, a), b in zip(SHOTS, cuts, ends):
        assert b >= a, "shot %s is empty" % name
        mine = [w for w in nar.words if a <= w.frame <= b]
        words = [(w.caption, w.frame) for w in mine]
        # no word across a cut: a word ends inside its shot, or (running speech) in the very frame the next word
        # starts in, which is then the first frame of the next shot and shows that next word
        last = mine[-1]
        assert last.frame_end <= b or (last.frame_end == b + 1 and nar.words[last.index + 1].frame == b + 1), \
            "a word straddles the end of %s" % name
        row = LC.ShotInfo(name=name, beat=beat, beats=BEATS.get(name, (beat,)), sequence=seq, sky=sky,
                          sentence=sent, frame_start=a, frame_end=b, frames=b - a + 1,
                          seconds=(b - a + 1) / float(nar.fps), words=words, shelf=SHELF[name])
        if name in SKY_CHANGE:
            word, sky_after = SKY_CHANGE[name]
            row.change, row.sky_after = nar.at(word, sentence=sent), sky_after
            assert a < row.change <= b
        row.dip = name in DIPS
        rows.append(row)
    for prev, nxt in zip(rows, rows[1:]):
        prev.next, nxt.prev = nxt.name, prev.name
    return rows


def caption_cuts(nar, rows):
    """The frames on which a caption clears: every cut of the plan AND every sentence's own cut (the narrator's
    default, engine.narration captions(cuts=None)). Inside sq02_reps (two sentences, one take) the last word of
    "Steve mines stone with his fists." then clears on the second sentence's cut (126), two frames before "It",
    as at every other sentence start of the film (narration.prove checks exactly that)."""
    return sorted({r.frame_start for r in rows[1:]} | {s.cut for s in nar.sentences[1:]})


def build(scene, sky=None):
    """Build the film with `sky` active (None: the first of SKIES):
    {"film", "captions", "narration", "stage", "context"}."""
    # 1. the voice: stops here (NarrationError) if narration/legday.json was not spoken from NARRATION
    nar = narration.load(__name__, NARRATION, fps=FPS)
    print(nar.summary())
    rows = timeline(nar)

    # 2. the set, the stage (it builds the active sky), the shared context (it builds the moving parts of the set
    #    in their armed state, registers the anvils and keys the wall's state before the film: legday_common)
    v = LC.build_set(scene)
    film = shots.Film(scene, fps=FPS)
    st = L.Stage(scene, film, v, skies=SKIES, sky=sky)
    C = LC.LegDay(st, nar, {r.name: r for r in rows})

    # 3. every shot of the plan, in order, tagged with its sky
    for r in rows:
        s = st.shot(r.name, nar.seconds(r.frames), sky=r.sky)
        assert (s.frame_start, s.frame_end) == (r.frame_start, r.frame_end), (r, s.frame_start, s.frame_end)
        if r.change is not None:
            st.sky_change(r.change, r.sky_after)
        C.shots[r.name] = s
    assert film.shots[-1].frame_end == nar.frames

    # 4. the pictures: each shot's function from its sequence file, IN TIMELINE ORDER (characters and the set's
    #    moving parts are keyed in frame order); particles never live across a change of place. Before each
    #    function: the anvils on the shelf for that shot (SHELF) and, before cl22_dusk, the re-arm (REARM). A
    #    sequence that does not import, or a shot function that raises, gets the stand-in (see STRICT above) and is
    #    named in BROKEN.
    BROKEN.clear()
    modules = {seq: _import(seq) for seq in SEQUENCE_FILES}
    before = None
    for r in rows:
        if before is not None and r.sequence != before:
            C.time_jump(r.frame_start)
        s = C.shots[r.name]
        if r.name == REARM:
            C.rearm(r.frame_start)
        C.shelf(s, r.shelf)
        fn = getattr(modules[r.sequence], r.name, None) if modules[r.sequence] is not None else None
        try:
            if fn is None:
                raise AttributeError("films/legday_%s.py has no function %s" % (r.sequence, r.name))
            fn(st, s, C, nar)
        except Exception:
            if STRICT:
                raise
            BROKEN[r.name] = traceback.format_exc()
            print("[legday] !!! SHOT %s (%s) FAILED: it gets a stand-in\n%s" % (r.name, r.sequence, BROKEN[r.name]),
                  file=sys.stderr)
            C.cam(s, STAND_IN[r.sequence], handheld=0.004)
            C.lights(s, r.sky)
        before = r.sequence
    if BROKEN:
        print("[legday] !!! %d part(s) built as stand-ins: %s" % (len(BROKEN), ", ".join(BROKEN)), file=sys.stderr)

    # 5. the dips to black (the encoder's), the end in black, then hide everybody outside their shots
    for name, kw in DIPS.items():
        st.dip(C.T[name].frame_start, **kw)
    st.dip(nar.frames - END_BLACK + 1, out=0, hold=END_BLACK, back=0)
    st.finish()

    # 6. this film's final quality (a measured study): 540x960 at 16 samples, upscaled to 1080x1920 at encode
    scene.render.resolution_x, scene.render.resolution_y = LC.FINAL_RES
    scene.cycles.samples = LC.FINAL_SAMPLES

    # 7. the captions: one word at a time; a word never stays on past ANY cut (nor past a sentence's start)
    caps = nar.captions(cuts=caption_cuts(nar, rows))
    return {"film": film, "captions": caps, "narration": nar, "stage": st, "context": C}
