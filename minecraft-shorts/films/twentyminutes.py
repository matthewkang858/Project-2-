"""Twenty Minutes: 49.17 narrated seconds (1180 frames), 24 sentences, 25 shots, one sky, music under the voice. Told
by a baby villager who grows up during the film (a baby villager grows up in twenty minutes: a Minecraft day).

    "In this village, everyone is afraid of the player. ... I'm afraid of the zombie. Apparently that counts."
                 (stories/ironfarm.json: the story, the picture of every beat, the risks and their fallbacks;
                  SHOTLISTS.md has the same as a table)

This file is the lead director's: the narration (the clock of the film), the sky, the shot plan, the second bed
(BED2_FROM) and build(). The pictures are made by five sequence files, one place each, one function per shot (the
contract, the set, the places, the shared cameras, the cast and the helpers: films/twentyminutes_common.py; the set
itself: films/twentyminutes_set.py, built on engine/towers.py):

    films/twentyminutes_square.py  sq01 sq02 sq03 sq04_tilt sq04_hat sq05   the square (the player, the push, the
                                                                            tilt to the tower, the straw hat at the
                                                                            glass) and the foot of the tower
    films/twentyminutes_cell.py    ce06 ce07 ce08 ce23                      in the pod: the bed and the zombie, the
                                                                            arms that cannot reach, the fear (the
                                                                            window camera, twice)
    films/twentyminutes_golem.py   gm09 gm10 gm11 gm12 gm24                 the platform: the golem comes, again,
                                                                            the water and the lava, its iron in the
                                                                            hopper, and the last golem
    films/twentyminutes_gap.py     gp13 gp14 gp15 gp20 gp22                 the dirt staircase and the gap: the baby
                                                                            climbs in, the grown narrator cannot get
                                                                            out, the player breaks the top step
    films/twentyminutes_grow.py    gr16 gr17 gr18 gr19 gr21                 Mom and the baby: never looked at, twenty
                                                                            minutes, the bounce, growing up, the count

    $TTS tools/narrate.py twentyminutes --check          # the voice is spoken and committed: narration/twentyminutes.*
    $TTS tools/twentyminutes_narrate.py                  # (tools/narrate.py resumable: how am_michael was spoken)
    $BPY -m tools.twentyminutes_timeline [--check|--json]    # the shot plan with frames and words; caption proof
    $BPY -m tools.twentyminutes_revoice [--map F ...]    # every shot's frames and words: planned film (1542) -> now
    $BPY -m tools.music_mix film twentyminutes           # the voice with its MUSIC, measured (no frames needed)
    $BPY -m tools.twentyminutes_shots render --shots gm09_golem --frame 420 --zones    # stills of single shots
                                                         #   (540x960, 16 samples by default)
    $BPY -m tools.twentyminutes_shots tiles; ... sheet   # one tile per shot -> out/test/twentyminutes_shots_sheet.png
    $BPY -m tools.twentyminutes_geo ce23_afraid:1092     # heads, face pixels, angle to the lens, what blocks them
    $BPY -m tools.twentyminutes_palette 1092             # tools/palette_check on one frame at final quality
    $BPY -m tools.twentyminutes_probe [events looks heroes cams missing]   # the BUILT film measured, no render: every
                                                         #   event's frame, every look vs the zombie, hero boxes
    $BPY -m render twentyminutes --still 12.0 --zones    # one frame through render.py
    $BPY -m render twentyminutes --frames gm11_lava --res 270x480 --samples 7 --threads 2    # one shot as a
                                                         #   preview (each sequence its own sample count: _common)
    $BPY -m render twentyminutes --frames all --max-seconds 240    # FINAL frames: this film's final quality is
                                                         #   540x960 at 16 samples (set in build(); never --res)

THE VOICE IS COMMITTED (the client's narrator since Dec 2: am_adam with "tape_speed": 1.35, Kokoro's am_adam played
1.35 x faster with the pitch rising, the reels' ElevenLabs "Adam" sped up in CapCut with pitch on; tools/narrate.py,
TAPE SPEED. "My mom lives ..." at Kokoro speed 0.95 and the last line "Apparently that counts." at 0.9, as the series'
endings: the storyteller slows down for the punchline. Respelled for the voice only, the captions keep the script:
"lives" -> "livs" (the phonemiser says /laɪvz/, the noun) and "poppies" -> "poppy's" (/ˈpɑːpiz/; as written,
/ˈpɑːpɪz/, the recogniser heard "poppas" in the whole film, twice; the respelled take is heard "poppies"). No line is
a question: no "lift"). Changing a word, a pause, the voice or a speed below makes narration/twentyminutes.json stale
(build stops) and, once spoken again, moves every cut after it: do not, unless the orchestrator says so.
  Spoken three times: am_michael at 1.0 (b04 0.95, b24 0.9), 63.83 s, then with two pauses opened, 64.25 s = 1542
frames (the plan of Nov 26, its reviews and the start of the shoot); then (Dec 2) in the client's narrator with every
word and every pause as before but b03's (0.8 -> 1.2 s: the tilt of beat 4 starts in that silence, see THE EDIT):
49.17 s = 1180 frames (tools/narrate.py twentyminutes, 95-125 s a run on this machine; the resumable
tools/twentyminutes_narrate.py is no longer needed). Speech 31.1 s at 5.18 words a second (46.6 s at 3.46 before);
48 kHz, -19.0 LUFS mono (-16.0 as the film's dual mono), true peak -2.4 dBTP, the limiter at most 1.6 dB; timed by the
voice model, no word estimated or guarded; the delivered-audio onset check: 30 words after a silence, all within one
frame (median 2 ms). EVERY CUT MOVED: the directors re-time from the lead's re-voice notes (scratchpad
twentyminutes_revoice_plan.json; tools/twentyminutes_revoice prints every shot old -> new with its words). The client
knows the films now run about 50 s, not a minute: narrate.py's "LENGTH: ... SHORT of one minute" is expected.
  Heard (--hear on narration/twentyminutes.wav, the recogniser, nothing of the json used): all 161 words located, 158
exact; "grownups" twice as "grown -ups" (known: The Hello's too) and "twenty" written "20"; heard starts against the
json: median 0.36 frames, 149 of 161 within two frames, worst -4.2 ("and" in "the iron and leaves": the recogniser's
early start inside running speech, as in the narrator's self-test). Its second opinion while speaking: median 18 ms,
92 % within two frames. Nobody has listened to it by ear (no audio playback here).
  CAPTIONS: at 5.2 words a second, short words follow each other ("of the player", "and a zombie", "When we get"):
engine.narration's captions() left EIGHT captions on screen for one frame. caption_plan() below keeps the narrator's
rules (never late, at most one frame early, never across a cut) and carries its early start one caption further
back: three remain ("the" 44 in "of the player", "a" 297 in "in a box", "the" 755 in "at the zombie"), and
tools/twentyminutes_timeline --check proves by trying every placement that no placement under those rules has fewer.

GUARDED BUILD: each sequence file is imported, and each shot function called, inside a guard (see STRICT below): a
broken file or shot prints "[twentyminutes] !!! ..." and gets a stand-in; TWENTYMINUTES_STRICT=1 makes errors fatal.

THE EDIT (the story's devices, designed into the plan below; frames of the re-voiced film, 1180)
  * ONE SHOT PER BEAT, 25 shots, with two exceptions (below). THE SHOT LENGTHS (the faster voice): every shot is 1.38
    to 2.75 s (sq04_hat 1.38 s, the shortest; gm24_counts 2.75 s, the longest; with am_michael 1.75 to 3.67 s). None
    is under 1.3 s: under that a shot carries one action, not two. Seven run 1.38-1.67 s (sq02, sq04_tilt, sq04_hat,
    ce07, gm10, gp15, gp20): each carries one action or one action and a hold; what the story asks of each still fits
    (the lead's re-voice notes, per sequence).
  * BEAT 4 IS TWO SHOTS, cut inside the line before "glass" (180): sq04_tilt (CAMS "tilt": a real, even tilt of 11.7
    degrees from the ground by the well's wall past the baby's shoulder up to the tower, from CAMS "plaza"'s lens,
    ending 2.5 degrees above its aim with the pod in the safe area: "My mom lives at the top of his") and sq04_hat (the
    300 mm straw hat at the glass: "glass tower now"; the set's 200 mm until the square's shoot): the story's own
    fallback, Mom is a few pixels from the square.
    RE-VOICED: with the cut 2 frames before "My" the tilt was 28 frames (1.17 s) for its 11.7 degrees AND a focus
    pull; so the pause after "He only takes grownups." is 1.2 s (was 0.8) and the tilt STARTS IN THAT SILENCE, 12
    frames before "My" (SHOTS: ("before", "b04", 12)): sq03 keeps 1.79 s (43 frames), sq04_tilt has 1.54 s (37 frames,
    143-179), the tower entering on "mom" .. "lives".
  * BEATS 23 AND 24: ce23_afraid (the window camera) is HELD through "Apparently that" ("Same shot, held"), and the cut
    falls ON "counts" (1115: "that" runs into it, so the cut is on the word's own first frame) to gm24_counts on
    CAMS "platform": the story's own fallback for the last line ("cut on that word to the low-angle platform framing
    of line 9 with the grown narrator now among the shapes behind the glass"). The platform is empty for 10 frames,
    then the golem appears out of nothing (1125), turns its head, steps and begins to slide; 2.3 s after the word the
    picture goes black (END_BLACK) before it reaches the rim. The music is gone by then (MUSIC: it ends on b24's
    cut, 1099, in ce23): the punchline and the last golem play dry.
  * THE JUMP CUT gm09 -> gm10: the identical framing (CAMS "platform", the same handheld seed), the platform EMPTY for
    11 frames while "It comes" is spoken (450-460; 15 with am_michael), a new golem on the same block ON "every" (461),
    its step on "time". gm09's golem appears on 417, ON the music's turnaround hit (17.31 s), 2 frames before "golem".
  * THE LOCKED FRAMING gr17 / gr19 (CAMS "grow", the same handheld seed): Mom as the height ruler; the baby becomes
    the grown narrator in one frame ON "ended" (888): 24 frames of the baby before it in gr19 (the story's risk asks
    for at least 12), 29 after it, with the music's turnaround in that held second (907).
  * THE SECOND BED: P.bed2 is in every shot from gr21_count on (BED2_FROM: build() st.use's it), never before; it
    appears ON the frame gr21 gives C.bed2_at (the stub: 989, on Steve's swing after "brought").
  * THE TOP STEP: never registered with the Stage: it stands in gp13-gp20 and gp22 breaks it.
  * NO DIP TO BLACK inside the film: one day, one light (SKIES); the twenty minutes pass in the words and the swap.
  * THE END: "counts" is held 2.0 s, then the last 6 frames are black (1175-1180, END_BLACK); the Reel loops to frame 1.

THE LEAD'S FINAL PASS (Dec 11, after the five sequence shoots, their fix passes and their reviews; nothing of the
narration, the music, the cuts, the sky or the length changed)
  APPLIED (each re-shot at 540x960 / 16 spp, looked at, its preview frames re-rendered at its sequence's sample count,
  its docstring's NOW / MEASURED brought up to date):
    gm11 / gm24  the golem WALKS ON THE SPOT while the water carries it (films/twentyminutes_golem.py _carried_gait:
                 the game's walk animation from the water's push; engine/fixtures.py slide() keys no legs)
    gm12         the two lying poppies nearest the lens out of the caption band under "poppies" (GM12_POPPIES)
    gr16         the push LINEAR (it was ease_out: the last 1.5 s and gr17's locked frame after it were still)
    the contract (films/twentyminutes_common.py MAY): a sequence animates a set fixture only it shows (gm12's chest
                 lid) and uses engine calls that key hide_render on their own objects or a mob's twins (undead.hurt,
                 chickenfarm.burn); CAMS "platform" = the golem file's PLATFORM; CAMS "grow"'s stale comment
    tools        twentyminutes_probe "looks" measures only who must look at the zombie (Mom, and C.zombie_looks: every
                 check_look against the zombie's eyes, with its frames), "events" counts the golem's red hurt twins,
                 "heroes" marks the reviewed entries / exits as "OUT (designed: ...)"; the examples past the film's
                 1180 frames in this docstring and in tools/twentyminutes_geo / _palette corrected
  REFUTED OR LEFT (the reasons are in the files named):
    FOUR (the cell director: the librarian onto the window lens's line behind the narrator in ce23): every spot hidden
                 behind him from the window lens stands IN FRONT of him from the platform in gm24 ((-21.8, 19.47):
                 x 64.5 % against his 65.7 on 1150, geo), and beat 23's cast is the four; FOUR stays
    gr18         back_1 / back_2 empty in the north-east camera: beat 18's cast is Mom and the baby; kept
    engine       the golem through the lava at free-fall speed (gm11 hides it), towers' bounce docstrings, the 35-degree
                 head pitch (the game's Entity clamps at 90; Mob.getMaxHeadXRot 40 is a per-tick step): requests for
                 the engine's owner, the engine is frozen; geo's golem head box (larger than its head: it can only
                 over-report OUT)
    three one-frame captions ('the' 44, 'a' 297, 'the' 755): the narrator's rules' minimum (timeline --check)
  THE CUTS BETWEEN SEQUENCES (9: 262|263, 390|391, 587|588, 721|722, 916|917, 954|955, 1013|1014, 1057|1058,
  1114|1115), the frames on both sides from the sequences' current previews, side by side
  (out/test/twentyminutes_lead_cuts.png): nothing jumps that should not. 721|722 put a villager from behind at
  about the same place on both sides (the cleric at the plug, Mom at the bed): fixed by THE LEAD'S CHECK below.
  gp20 (917) opens on gp15's frame again, on purpose (the match).
  THE STORY STRIP (one preview frame per shot, in order): out/test/twentyminutes_lead_story_strip.png.

THE LEAD'S CHECK (Dec 11, the independent check of the final pass: no blocker, no major, two minors; both confirmed
and fixed; nothing of the narration, the music, the cuts, the sky or the length changed)
  721|722      CONFIRMED on the previews (714 / 717 / 721 | 722 / 723 / 726): the cleric's back at x 15-45 % to the cut,
               Mom's back in the same box under the same glass roof on 722. gp15 now has the cleric WATCH THE BABY GO
               (films/twentyminutes_gap.py _watch: the game's LookControl, 10 degrees a tick, and BodyRotationControl,
               the body dragged round at the head's reach) from "do" + 2 (707) to the cut: to his RIGHT, the way the
               baby passes him (its bearing from him sweeps 130 -> -22 degrees clockwise on 707-721; turning toward its
               exit at the left, as the check proposed, he would have turned the long way and his head would whip
               across his back), his head bowed to it: off the lens 150 on 707, 73 on 716, 39 on 721 (gap probe), his
               eye and nose to the lens at the cut against Mom's upright back and straw hat on 722
               (out/test/twentyminutes_lead2_cut721.png; stills twentyminutes_lead2_gp15_fit_712 / _717 / _719 / _721).
  the evidence THE SQ03 BABY (the re-voice plan's "baby off the left edge") is inside the safe area: geo, baby_sq's head
               box x 23-35 / y 49-54 % on 100, 20-32 / 49-54 on 108, 28-40 / 49-55 on 117, 24-37 / 49-55 on 126,
               16-30 / 49-55 on 142 (the final pass's report cited the probe's box of MOM there, the wrong character).
               THE LOOKS: 36 rows, not 37 (that count took in the section's heading); the 17 that printed "worst 0.0
               at None" were measured, every sampled frame exactly on the zombie's eyes. tools/twentyminutes_probe now
               prints the frames measured per row, "exact" / "not visible", and a total: 36 looks, 17 exact, 19 off by
               a little (the worst 3.0, narrator_gm on 1161), none hidden, none off the zombie.

THE LAST PASS (Dec 11-12, after four independent reviews of the whole-film preview (viewer, truth, motion, sync: no
blocker, no major, five minors) and the render's first look (two flags); begun by one lead, cut off by a container
restart at 00:44 on Dec 12 (its edits kept as the work-in-progress commit 6172348), audited and finished by a second;
nothing of the narration, the music, the cuts, the sky or the length changed)
  FIXED (each looked at in stills at 540x960 / 16 spp (+ _zones), out/test/twentyminutes_review_fix_<shot>_<frame>,
  and in the re-encoded preview; NOW / MEASURED in the files named)
    the slot     (truth) engine/towers.py leaves the kill slot open on its inner side under the platform's west edge:
                 the lava blade was seen from BELOW (sq05 213-232 top left, gp13's right edge, and a small orange patch
                 under the platform, seen from the plaza all through sq01 and sq04_tilt) and the grass 20 blocks down
                 showed through the 0.11-block slit between the lava and the platform's stone in the golem framing
                 (gm09, gm10 450-465, the punchline shot gm24). films/twentyminutes_set.py SLOT_WALL / _close_slot:
                 stone at x -28, y 16..24, z 5..8 (the engine is frozen: the film closes it; the golem's fall stays
                 west of it; the set's self-test ok, 77,341 faces). Every preview frame re-rendered; against the Dec 11
                 mp4 only those corners and that patch changed (scratchpad takeover/diffold.py, shot by shot).
    sq03         (motion) Steve ended the second shove inside Mom (centres 0.27-0.32 apart on 137-142, his head in her
                 brim: one lump with two heads into the tilt): towers.push with release 0.5 (PUSH_RELEASE; the
                 review's 0.55 fits only 1.2 of the 1.3 blocks before the cut): 0.87-0.89 apart from 134 to the cut.
    sq04_hat     (the first look's flag (a), viewer, motion) the flat cream wall behind Mom was the underside of ONE
                 cloud slab on the 300 mm: the lens 1.75 blocks to the left (HAT pos (8.36, -2.07, 0.9)) puts the gap
                 between two cloud cells, blue sky, behind the glass roof and beside her hat. Still the brightest
                 shot (luma 160 against 130 / 100 either side: the game's cloud), with colour behind her now.
    the sync tool (flag (b), sync) tools/narration_sync compared the mp4 with engine.narration's DEFAULT captions: it
                 now reads the captions the film handed the encoder (the meta.json beside the encode record that
                 names the mp4; else the default, as before) and checks, independently of any plan, that every
                 caption starts on its word's frame or one before. caption_plan() is unchanged (the ten short-word
                 pairs are its design: the default would leave eight one-frame captions, not three). Proved: the tool
                 as of 2b3f656 and as now give byte-identical json and identical output on out/hello.mp4,
                 out/legday.mp4 and out/lavachicken.mp4 (all PASSED). tools/twentyminutes_timeline's table marks
                 "(cap N)" where a word's caption starts before its spoken frame (its --json and --check unchanged).
  LEFT
    179|180      (the viewer's option: re-aim sq04_tilt's end to the hat's sky) the 40 mm and the 300 mm are two crops
                 of one sky, the pod against the white cloud, then her hat against cloud and blue: the cut reads.
    sq03 109     the first contact (centres 0.36 apart, one tick of the shove) is his approach, the same at any release.
    SKIES        unchanged (a cloud offset would move the clouds of every shot).
  PROVED (Dec 12): every preview frame current (render --frames all: 0 to render) and both mp4s re-encoded;
  tools/narration_sync PASSED on both (the film's own plan; no caption late, the earliest -1.87 frames against the
  narration and -1.6 against the clearly audible voice; audio lag 0 ms; -16.0 LUFS, -2.0 dBTP with the music; voice
  over music 15.4 LU median); the strict build (no '!!!', no stand-in); tools/twentyminutes_timeline --check (all
  checks passed; 'the' 44, 'a' 297, 'the' 755 the minimum); tools/narrate.py --check (current);
  tools/twentyminutes_probe (36 looks, none off the zombie; every OUT designed); tools/twentyminutes_palette 136 / 194
  / 215 / 600 every check ok, 420 / 1125 the known warm sunlit stone (G/R 0.90) and the hero golem inside.

FINAL QC (Dec 12, after the independent QC of the FINAL render (540x960 / 16 spp, out/twentyminutes.mp4 and
out/music/twentyminutes_music.mp4) and a skeptic's re-check of every finding: one major, one minor, both confirmed on the
delivered frames and fixed; integrity: ship. Nothing of the narration, the music, the cuts, the sky, the captions or
the length changed)
  gm12 543-569  (major) the chest under the hopper rendered BLACK while its lid stood open and dropped: a black niche
                beside Steve, then an empty black hole on "leaves" / "the" (luma 3-4 on 565-569) and the chest popping in
                on 570. The scene was right (never hidden, hit by rays, keyed as documented, fingerprints equal to the
                stamps; the preview shows it): a fault of that one render process (495-569). NO CODE CHANGE: the 27
                frames rendered again in fresh processes (559-569, then 543-558). On the new mp4 at 360x640 the niche
                is 28-33 on 565-569 (the open chest), 47.5 on 570, 61 on 571, within 4.3 of the preview per 40x40 block
                (was 10-45). Details: films/twentyminutes_golem.py gm12_iron, FINAL QC.
  the cell roof (minor) black bars at every joint, a black lower band and pairs of black squares on the cell's
                stone-slab roof (ce06 279-312 right above the zombie, luma 26-32 against 105; ce07; the edges of gr16 /
                gr17 / gr19): the roof panes' faces in the plane of the slab's sides (towers' bottom slabs at z 12, the
                roof's layer; fixtures.glass_box drops a glass face only toward glass or a full cube) blocked the
                slab's light, a black mirror of the glass texture; not sun shadows. engine/chickenfarm.py's "bug 1"
                fix, done in the film (the engine is frozen): films/twentyminutes_set.py roof_twins, five nudged twins
                (the coplanar face 0.002 into the glass block, no shadow or diffuse rays, the panes' own camera keys)
                swapped in only on ROOF_TWIN_SHOTS (ce06, ce07, gr16, gr17, gr19), so render.py found exactly those
                239 frames stale (263-348, 722-821, 864-916) and no other. Re-rendered: the joints are now the glass's
                light frame lines (ce06 300: 26 -> 200; pixels under luma 35 1.7 -> 0.55 %), no 10-px block darker by
                more than 20 in any of them; the process boundaries (321, 760, 818) are seamless on the mp4.
  PROVED (Dec 12): render --frames all: 0 to render; both mp4s re-encoded; tools/narration_sync PASSED on both with
  the recogniser (no caption late, the earliest -1.87 frames; audio lag 0 ms; -16.0 LUFS; voice over music 15.4 LU
  median); the strict build (no '!!!', no stand-in); tools/twentyminutes_timeline --check (all checks passed);
  tools/twentyminutes_probe (36 looks, none off the zombie; every OUT designed); tools/narrate.py --check (current).
  The new frames at phone size and their cuts (262|263, 348|349, 542|543, 721|722, 779|780, 821|822, 863|864,
  916|917) looked at.
"""
import importlib
import os
import sys
import traceback
import types

from engine import narration, shots
from films import lookdev as L
from films import twentyminutes_common as TC

FPS = 24

# FIVE DIRECTORS EDIT FIVE FILES AT THE SAME TIME: a half-written sequence file must not stop the other four from
# building and scouting. So each sequence module is imported, and each shot function called, inside a guard: an error
# is printed loudly (module, shot, traceback) and that shot gets a plain stand-in (its location's camera, its torch
# levels, nobody in it); the rest of the film builds. TWENTYMINUTES_STRICT=1 in the environment turns the guard off
# (the orchestrator's merge, the final render and the contact sheets of record run strict).
STRICT = os.environ.get("TWENTYMINUTES_STRICT", "") not in ("", "0")
SEQUENCE_FILES = {"square": "films.twentyminutes_square", "cell": "films.twentyminutes_cell",
                  "golem": "films.twentyminutes_golem", "gap": "films.twentyminutes_gap",
                  "grow": "films.twentyminutes_grow"}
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
        print("[twentyminutes] !!! SEQUENCE %s DOES NOT IMPORT: its shots get stand-ins\n%s" % (seq, BROKEN[seq]),
              file=sys.stderr)
        return None


# The narration: stories/ironfarm.json word for word, one entry per sentence (161 words). Pauses are after the
# sentence, voice to voice, in FILM seconds (the tape speed never shortens them); default 0.35 s.
# THE CLIENT'S NARRATOR (Dec 2): am_adam played 1.35 x faster with the pitch rising (tape_speed: the reels'
# ElevenLabs "Adam" sped up in CapCut with pitch on; tools/narrate.py, TAPE SPEED). Every word and every pause as
# before but b03's (0.8 -> 1.2 s: the tilt of beat 4 starts in that silence, see SHOTS). No line is a question (no
# "lift"). See THE VOICE IS COMMITTED in the docstring for the numbers (it was 64.25 s = 1542 frames with am_michael).
NARRATION = {
    "voice": "am_adam", "speed": 1.0, "tape_speed": 1.35,
    "tail": 2.3,                                    # the last image holds two seconds after the last word, then the
    #                                                 last 6 frames are black (END_BLACK: the story's cut to black)
    "say": {"lives": "livs",                        # "My mom lives at the top": the verb (the phonemiser says /laɪvz/,
            #                                         the noun, in either voice)
            "poppies": "poppy's"},                  # /ˈpɑːpiz/ (as written: /ˈpɑːpɪz/, which the recogniser heard as
    #                                                 "poppas" in the film, twice; the game's flower, the golem's drop)
    "lines": [
        {"text": "In this village, everyone is afraid of the player.", "id": "b01", "pause": 0.4},
        {"text": "I'm not.", "id": "b02", "pause": 1.15},          # opened: Steve's legs, then the baby alone
        # 1.2 s (was 0.8): the push and the baby's run keep their 1.8 s, and the tilt of beat 4 starts 0.5 s before
        # "My": with the cut 2 frames before "My" the tilt was 1.17 s for 11.7 degrees and a focus pull (re-voice)
        {"text": "He only takes grownups.", "id": "b03", "pause": 1.2},
        {"text": "My mom lives at the top of his glass tower now.", "id": "b04", "pause": 0.65, "speed": 0.95},
        #   (0.95 since am_michael, whose "at the top" at 1.0 gave the caption "the" ONE frame; kept: it is the tilt's
        #    sentence, and every frame of it counts; the pause so the straw hat after the cut holds about 1.3 s)
        {"text": "I would wave, but our arms don't do that.", "id": "b05", "pause": 0.6},   # a beat on the stillness
        {"text": "He gave her a bed, and a zombie in a box.", "id": "b06", "pause": 0.35},
        {"text": "The zombie can't reach her.", "id": "b07", "pause": 0.45},
        {"text": "It doesn't have to.", "id": "b08", "pause": 0.95},        # opened: the fear, then the golem
        {"text": "When we get scared, an iron golem comes to save us.", "id": "b09", "pause": 0.35},
        {"text": "It comes every time.", "id": "b10", "pause": 0.65},       # opened: the jump cut's new golem steps
        {"text": "The water pushes it into the lava.", "id": "b11", "pause": 0.95},   # the slide, the drop, the puff
        {"text": "He takes the iron and leaves the poppies.", "id": "b12", "pause": 0.4},
        {"text": "He never took down his dirt staircase.", "id": "b13", "pause": 0.5},
        {"text": "At the top there's a gap, one block high.", "id": "b14", "pause": 0.4},
        {"text": "Grownups don't fit, but I do.", "id": "b15", "pause": 0.55},
        {"text": "Mom never looks at me, only at the zombie.", "id": "b16", "pause": 0.7},   # the story turns: the
        #                                                                                    clock starts
        {"text": "Childhood here lasts twenty minutes.", "id": "b17", "pause": 0.5},
        {"text": "I spent mine with her.", "id": "b18", "pause": 0.9},      # the bounce, then beside her
        {"text": "I was still inside when it ended.", "id": "b19", "pause": 1.0},     # a second held after "ended"
        {"text": "Now I don't fit.", "id": "b20", "pause": 0.85},           # opened: he stops at the plug
        {"text": "He counted us twice, then brought one more bed.", "id": "b21", "pause": 0.6},
        {"text": "I'm still not afraid of the player.", "id": "b22", "pause": 0.6},
        {"text": "I'm afraid of the zombie.", "id": "b23", "pause": 0.75},  # before the last line
        # the last line a tenth slower: the storyteller slows down for the punchline (the series' endings; The Hello's
        # ending in the same voice is at 0.9 too). A statement, not a question: no "lift"
        {"text": "Apparently that counts.", "id": "b24", "speed": 0.9},
    ],
}

# The music under the voice (the client's track; git-ignored, CONTRACT.md "Music under the narration"). Start 2.619 s
# into the track (beat 4, a downbeat, less the 0.03 s fade-in: the film opens on a bar): the loop's turnaround (its
# loudest sub hit and the riser) lands twice on the story (tools/music_track.py suggest twentyminutes, beat 4): at
# 17.31 s, ducked under "an iron golem comes", ON the golem's appearance (the word "golem" is frame 419 = 17.42 s: gm09
# puts the pop-in on the hit), and at 37.77 s in the 1.0 s silence after "it ended" (the turn of the story: the music
# comes up there, +1.7 dB), the next loop starting under "Now I don't fit". It sinks under "I'm afraid of the zombie"
# and is gone at the cut before "Apparently" (a 1.0 s fade ending on b24's cut, 45.75 s): the punchline, the golem
# appearing out of nothing and the 2 s hold play DRY (his fear counts; the Reel's loop brings the music back on frame 1).
# Measured (tools/music_mix.py film twentyminutes): voice over music 15.7 LU in the median 400 ms window of speech
# (p10 12.6; phone 15.3), every 1-4 kHz band 13.6 dB or more, the music -31.1 LUFS under speech, up +3.2 dB in the
# pauses (+5.2 at most), programme -16.0 LUFS, -2.0 dBTP.
MUSIC = {"file": "assets/music/numbers_instrumental.mp3", "start": 2.619, "end": "b24", "fade_out": 1.0}

# The sky (films.lookdev.Stage: arguments of look.set_time / look.setup_compositor). render.py builds the film once
# per sky that has work. ONE entry, on purpose:
SKIES = {
    # every shot, every place: the set's golden hour (films/twentyminutes_set.py SKIES; every scouting still of the set
    # and every proof of engine/towers.py was made under exactly this sky). THE STORY ASKS FOR ONE SKY ("golden hour,
    # sun about 27 degrees up ... a Minecraft day is twenty minutes, so the sun is truly back in the same place when
    # the narrator grows up"): the twenty minutes of the childhood are one whole day, and the light coming back the
    # same is the joke's arithmetic. The story's fallback for a change of light (a dusk second half from the growing-up
    # shot on) is NOT taken: engine/towers.py measured the glass pod ten blocks up under the look-dev dusk sun
    # (elevation 5) failing tools/palette_check (stone G/R 0.90-0.91, villager skin saturation 0.57), and the passing
    # of the childhood is carried by the narration, the locked framing of gr17 / gr19 and the one-frame swap.
    # The sun stands in the north-north-east (az 62: degrees counter-clockwise from east), elevation 27: the pod's
    # villagers face EAST (the zombie's cell) and are lit by it through the glass; the plaza camera looks north-west
    # with the sun about 85 degrees off its axis (side light, cast shadows); the back of the tower (the dirt zigzag)
    # faces it; from CAMS "platform" it stands at the upper left behind the golem's head ("huge against the gold sky").
    # Not compared with any other sky: there is no other.
    "gold": dict(preset="golden", az=62.0, el=27.0, bloom=1.0, grade="warm"),
}

# The shot plan: (shot = the function's name, beat, sequence file, sky, where it starts). A start is a sentence id (the
# cut is Sentence.cut: two frames before its first word), (sentence id, word): a cut inside the sentence before that
# word (nar.cut_before: never inside the word before it), or ("before", sentence id, frames): a cut in the silence
# before the sentence, `frames` before its first word (the tilt of beat 4 starts so: 12 frames, half a second, of the
# tilt before "My"; asserted to fall after the word before it has ended). One shot per beat, except beat 4 (two: the tilt, then the
# straw hat on a long lens (300 mm: films/twentyminutes_square.py HAT), the story's own fallback) and beats 23 + 24
# (the window shot of 23 is HELD through "Apparently that", and the cut on "counts" goes to the platform framing of
# beat 9: the story's own fallback for the last line).
SHOTS = [
    ("sq01_afraid", 1, "square", "gold", "b01"),
    ("sq02_imnot", 2, "square", "gold", "b02"),
    ("sq03_grownups", 3, "square", "gold", "b03"),
    ("sq04_tilt", 4, "square", "gold", ("before", "b04", 12)),   # in the silence, 12 frames before "My" (b03's pause)
    ("sq04_hat", 4, "square", "gold", ("b04", "glass")),     # the cut inside the line: the straw hat at the glass
    ("sq05_wave", 5, "square", "gold", "b05"),
    ("ce06_bed", 6, "cell", "gold", "b06"),
    ("ce07_reach", 7, "cell", "gold", "b07"),
    ("ce08_scared", 8, "cell", "gold", "b08"),
    ("gm09_golem", 9, "golem", "gold", "b09"),
    ("gm10_again", 10, "golem", "gold", "b10"),              # the jump cut on the identical framing
    ("gm11_lava", 11, "golem", "gold", "b11"),
    ("gm12_iron", 12, "golem", "gold", "b12"),
    ("gp13_stairs", 13, "gap", "gold", "b13"),
    ("gp14_gap", 14, "gap", "gold", "b14"),
    ("gp15_fit", 15, "gap", "gold", "b15"),
    ("gr16_mom", 16, "grow", "gold", "b16"),
    ("gr17_twenty", 17, "grow", "gold", "b17"),
    ("gr18_bounce", 18, "grow", "gold", "b18"),
    ("gr19_ended", 19, "grow", "gold", "b19"),               # CAMS "grow" again: the swap on "ended"
    ("gp20_nofit", 20, "gap", "gold", "b20"),
    ("gr21_count", 21, "grow", "gold", "b21"),               # the second bed appears here (BED2_FROM)
    ("gp22_step", 22, "gap", "gold", "b22"),
    ("ce23_afraid", 23, "cell", "gold", "b23"),              # held through "Apparently that" (beats 23 and 24)
    ("gm24_counts", 24, "golem", "gold", ("b24", "counts")),  # the cut on "counts": CAMS "platform", the hold, black
]
BEATS = {"ce23_afraid": (23, 24)}              # a shot that carries more than one beat (default: its own beat)
SKY_CHANGE = {}                                # no sky change inside a shot
DIPS = {}                                      # no dip to black inside the film
BED2_FROM = "gr21_count"                       # P.bed2 is shown in this shot and every shot after it (never before);
#                                                gr21 makes it appear on Steve's swing: C.bed2_at(frame)
END_BLACK = 6      # the story's "then cut to black": the last 6 frames (0.25 s) are black (an encoder dip with no
#                    way back), after the hold on the golem; the Reel then loops to frame 1
ROOF_TWIN_SHOTS = ("ce06_bed", "ce07_reach", "gr16_mom", "gr17_twenty", "gr19_ended")   # the shots that show the
#                    cell's slab sides: the five roof panes coplanar with them are swapped for their nudged twins
#                    there (films/twentyminutes_set.py roof_twins; FINAL QC below), every other frame keeps its objects


def timeline(nar):
    """The shot plan with its frames, from the spoken narration: [twentyminutes_common.ShotInfo] in film order."""
    cuts = []
    for name, _beat, _seq, _sky, start in SHOTS:
        if isinstance(start, str):
            sent, cut = nar.sentence(start), nar.sentence(start).cut
        elif start[0] == "before":                           # in the silence BEFORE a sentence (see SHOTS)
            sent = nar.sentence(start[1])
            first = sent.words[0]
            cut = first.frame - int(start[2])
            if first.index > 0:
                assert nar.words[first.index - 1].frame_end < cut, "%s: the cut is not in a silence" % name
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
        row = TC.ShotInfo(name=name, beat=beat, beats=BEATS.get(name, (beat,)), sequence=seq, sky=sky,
                          sentence=sent, frame_start=a, frame_end=b, frames=b - a + 1,
                          seconds=(b - a + 1) / float(nar.fps), words=words)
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
    default, engine.narration captions(cuts=None)). Inside ce23_afraid (two sentences, one held shot) the last word of
    "I'm afraid of the zombie." then clears on the next sentence's cut, two frames before "Apparently", as at every
    other sentence start of the film (narration.prove checks exactly that)."""
    return sorted({r.frame_start for r in rows[1:]} | {s.cut for s in nar.sentences[1:]})


def caption_plan(nar, cuts):
    """[(caption, first index, end index)] (0-based frame indices, the end exclusive) of the film's captions: the
    narrator's own rules (engine.narration RULES: a caption is never late, at most ONE frame early, never across a
    cut), with its min_frames rule carried one caption further back. With the client's fast narrator two short words
    often follow each other ("of the player", "and a zombie", "When we get"): engine.narration captions() starts a
    one-frame caption a frame early only by taking a frame from the caption before it when that one keeps two, so
    "a" after a two-frame "and" stayed one frame (eight such captions in this film). Here the caption before may
    ALSO start one frame early (each caption at most one frame, as the engine allows any moved-up caption), chosen by
    dynamic programming: the fewest one-frame captions possible under those rules (three here, each with both
    neighbours already as early as allowed: tools.twentyminutes_timeline --check proves the count is the minimum),
    then the fewest captions moved up. Where the engine's own captions are already the best, they are the same."""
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
    # 1. the voice: stops here (NarrationError) if narration/twentyminutes.json was not spoken from NARRATION
    nar = narration.load(__name__, NARRATION, fps=FPS)
    print(nar.summary())
    rows = timeline(nar)

    # 2. the set, the stage (it builds the active sky), the shared context (the farm's parts; the second bed
    #    registered with the Stage, so it is hidden wherever no shot uses it)
    v = TC.build_set(scene)
    film = shots.Film(scene, fps=FPS)
    st = L.Stage(scene, film, v, skies=SKIES, sky=sky)
    C = TC.TwentyMinutes(st, nar, {r.name: r for r in rows})

    # 3. every shot of the plan, in order, tagged with its sky
    for r in rows:
        s = st.shot(r.name, nar.seconds(r.frames), sky=r.sky)
        assert (s.frame_start, s.frame_end) == (r.frame_start, r.frame_end), (r, s.frame_start, s.frame_end)
        if r.change is not None:
            st.sky_change(r.change, r.sky_after)
        C.shots[r.name] = s
    assert film.shots[-1].frame_end == nar.frames

    # 4. the pictures: each shot's function from its sequence file, IN TIMELINE ORDER (characters, the golem and the
    #    farm's parts are keyed in frame order); particles never live across a change of place. The second bed is in
    #    every shot from BED2_FROM on. A sequence that does not import, or a shot function that raises, gets the
    #    stand-in (see STRICT above) and is named in BROKEN.
    BROKEN.clear()
    modules = {seq: _import(seq) for seq in SEQUENCE_FILES}
    before = None
    bed2_on = False
    for r in rows:
        if before is not None and r.sequence != before:
            C.time_jump(r.frame_start)
        s = C.shots[r.name]
        if r.name == BED2_FROM:
            bed2_on = True
        if bed2_on:
            st.use(s, C.P_.bed2)
        fn = getattr(modules[r.sequence], r.name, None) if modules[r.sequence] is not None else None
        try:
            if fn is None:
                raise AttributeError("films/twentyminutes_%s.py has no function %s" % (r.sequence, r.name))
            fn(st, s, C, nar)
        except Exception:
            if STRICT:
                raise
            BROKEN[r.name] = traceback.format_exc()
            print("[twentyminutes] !!! SHOT %s (%s) FAILED: it gets a stand-in\n%s" % (r.name, r.sequence,
                                                                                    BROKEN[r.name]), file=sys.stderr)
            C.cam(s, TC.STAND_IN[r.sequence], handheld=0.004)
            C.lights(s, "square" if r.sequence == "square" else "tower")
        if r.name == BED2_FROM and C.bed2_frame is None:
            f = nar.at("bed", sentence=r.sentence.id)
            print("[twentyminutes] !!! %s did not place the second bed (C.bed2_at): it appears on \"bed\" (%d)"
                  % (r.name, f), file=sys.stderr)
            C.bed2_at(f)
        before = r.sequence
    if BROKEN:
        print("[twentyminutes] !!! %d part(s) built as stand-ins: %s" % (len(BROKEN), ", ".join(BROKEN)),
              file=sys.stderr)

    # 5. the dips to black (the encoder's), the end in black, then hide everybody outside their shots
    for name, kw in DIPS.items():
        st.dip(C.T[name].frame_start, **kw)
    st.dip(nar.frames - END_BLACK + 1, out=0, hold=END_BLACK, back=0)
    st.finish()
    # 5b. the cell roof (FINAL QC): in the shots that show the slab's sides, its five coplanar roof panes are their
    #     nudged twins (no black mirror of the glass texture on the slab); every other frame is untouched
    C.roof_twins = TC.TS.roof_twins(v, C.P_.pod, [(C.T[n].frame_start, C.T[n].frame_end) for n in ROOF_TWIN_SHOTS])

    # 6. this film's final quality (a measured study): 540x960 at 16 samples, upscaled to 1080x1920 at encode
    scene.render.resolution_x, scene.render.resolution_y = TC.FINAL_RES
    scene.cycles.samples = TC.FINAL_SAMPLES

    # 7. the captions: one word at a time; a word never stays on past ANY cut (nor past a sentence's start)
    caps = captions(nar, caption_cuts(nar, rows))      # (the narrator's rules, short words one step further)
    return {"film": film, "captions": caps, "narration": nar, "stage": st, "context": C}
