"""Lava Chicken: 54.62 narrated seconds (1311 frames), 33 sentences in 20 beats, 23 shots, two skies. Told by a chick.

    "I was born on a farm. ... I'm almost tall enough now. Tomorrow, I get to be lava chicken."
    (stories/lavachicken.json: the client's script word for word, the picture of every beat, the risks, the
     fallbacks; SHOTLISTS.md section 7 has the same as a table; SCRIPTS.md section 7 the text)

This file is the lead director's: the narration (the clock of the film), the music, the skies, the shot plan and
build(). The pictures are made by five sequence files, one place or chapter each, one function per shot (the
contract, the set, the places, the shared cameras, the cast, the light and the helpers: films/lavachicken_common.py;
the set itself: films/lavachicken_set.py on engine/chickenfarm.py):

    films/lavachicken_farm.py     fa01_born fa02_barn fa02_farmer fa03_under fa04_mom fa05_tube
                                  the farm at dawn, the barn, the crane down through the ground (dawn -> under),
                                  the coop, the tube                                       sky dawn (fa03 -> under)
    films/lavachicken_nursery.py  nu05_pop nu05_me nu06_kids nu20_tomorrow
                                  the slot from the ROOM, its east end: the egg thrown at the wall and the newborn,
                                  the nursery whole, the last close-up                     sky under
    films/lavachicken_gary.py     ga09_touch ga10_gary ga11_poof
                                  the slot from the ROOM, its west end: the push to Gary, Gary, the growth and the
                                  poof                                                     sky under
    films/lavachicken_slot.py     sl07_ceiling sl08_seeds sl12_back sl14_hug sl18_eating sl19_tall
                                  INSIDE the slot, the chicks' view: the ceiling, the feeding, the chest, the "hug",
                                  the narrator fed, the gap over its back                  sky under
    films/lavachicken_room.py     rm13_face rm15_inside rm16_name rm17_sign
                                  the basement room: the farmer lifts Gary to his face, the stomach, the ladder and
                                  the sign, the sign insert                                sky under

    $TTS tools/narrate.py lavachicken --check            # the voice is spoken and committed: narration/lavachicken.*
    $BPY -m tools.lavachicken_timeline [--check|--json]  # the shot plan with frames and words; caption proof
    $BPY -m tools.music_mix film lavachicken             # the narration with its MUSIC, measured (no frames)
    $BPY -m tools.lavachicken_shots render --shots ga11_poof --frame 730 --zones    # stills of single shots (one
                                                         #   build per sky; 540x960, 16 samples by default)
    $BPY -m tools.lavachicken_shots tiles --sky under; ... sheet   # one tile per shot -> lavachicken_shots_sheet.png
    $BPY -m tools.lavachicken_geo --sky under ga11_poof:730   # heads, face pixels, angle to the lens, what blocks
    $BPY -m tools.lavachicken_palette --sky under 730    # tools/palette_check on one frame at final quality
    $BPY -m render lavachicken --still 30.5 --zones      # one frame through render.py
    $BPY -m render lavachicken --frames ga11_poof --res 270x480 --samples 7 --threads 2    # one shot as a preview
                                                         #   (each sequence its own sample count: _common)
    $BPY -m render lavachicken --frames all --max-seconds 240   # FINAL frames: this film's final quality is 540x960
                                                         #   at 16 samples (set in build(); never pass --res/--samples)

THE VOICE IS COMMITTED (Dec 3, re-spoken after the checks and once more after the preview review: see the fifth
and sixth takes below; Dec 4 its OPENING once more, the seventh take: the client heard "Wheat" as "wait"; Dec 4 again
the eighth take: the client's one change of line, "Okay, I was born under the farm.", everything else approved).
The client's narrator: Kokoro's am_adam at speed 1.0 played 1.35 x faster with the pitch rising ("tape_speed": the
reels' ElevenLabs "Adam" sped up in CapCut with pitch on; tools/narrate.py, TAPE SPEED), exactly as films/hello.py. The
text is the client's approved script, 181 words, word for word (178 until the client changed beat 3 on Dec 4: take 8
below; the story file and SCRIPTS.md section 7), one entry per SENTENCE: 33 sentences, ids b01 .. b20 by beat with a
letter where a beat has several (b02a "Wheat.", b02b "A barn.", b02c "A farmer who ..."). No line is a question: no
"lift". The OPENING (b01 .. b03b) is spoken in two calls of the voice at speed 0.85 (take 7's call for b01 .. b02c,
take 8's for the new b03a and b03b; below) and the LAST line a tenth slower (speed 0.9: the storyteller opens calmly
and slows for the punchline). Pronunciation
(tools/narrate.py --phonemes): the phonemiser read "Mom lives upstairs" and "where the kids live" as the adjective
(/laɪvz/, /laɪv/, as in "live music"): "say": {"live": "liv"} gives /lɪvz/ and /lɪv/ (the caption keeps the script);
"ooh" is /uː/, "Gary" /ɡæɹi/, "lava" /lɑːvə/, "Technically" /tɛknɪkli/: kept. Spoken seven times: (1) the storyteller's
pauses as planned, 55.75 s (1338 frames: over the series' 50-55 s); (2) 21 pauses inside the beats 0.05-0.1 s shorter
and the tail 2.3 -> 2.0 s, 54.21 s; (3) the first line at speed 0.9: at 1.0 "on a" lasted 1.8 and 0.9 frames and the
caption "a" was on for ONE frame (engine.narration captions() cannot lengthen two short words in a row), at 0.9 they
are 2.2 and 1.3; (4) the lead 0.3 -> 0.3245 s and b04b's pause 0.45 -> 0.4385 s (+24.5 ms, -11.5 ms: inaudible), the
middles of the windows in which every caption of the film is on for two frames or more (simulated on the spoken json
before speaking: "on a" of b01 needs the lead +17.6 .. +31.4 ms, "them at a wall" of b05a a total shift of +7 .. +19
ms); (5) AFTER THE CHECKS: "That's how you get a me." was 6 words in 0.79 s (7.6 words a second, the series'
fastest line; its "a" 37 ms) with only a secondary stress on "me" (/ɐ mˌiː/), and the recogniser heard "get to me":
"say" "me" -> "mee" (/ɐ mˈiː/; "me" is in the script once) and b05b at speed 0.95 (0.87 s, "a" 56 ms; tested on
narrate's own engines: at 1.0 with "mee" heard "a me" 0.96 / 0.56, at 0.95 0.96 / 0.59); its pause 0.4945 = 0.5
minus the +0.089 s plus exactly 2 frames, and b15a's pause 0.4 -> 0.608333 (+ exactly 5 frames: "On the inside."
had the shortest pause of any turn): so every later word moved by EXACTLY +2 frames (from b06) and +7 (from b15b),
verified word by word against the old take, and the docstrings were shifted by that (tools/lavachicken_timeline
--docs checks them). 54.62 s = 1311 frames: speech 36.4 s at 4.88 words a second, lead 0.32 s, tail 2.0 s.
narrate.py's "LENGTH: ... SHORT of one minute" is expected for this voice (the client accepted about 50 s). Timing by
the voice model, no word estimated; the delivered-audio onset check: 37 words after a silence, all within one frame
(median 2 ms). tools/lavachicken_timeline --check: every caption on 2 frames or more, none across a cut,
engine.narration.prove passes on the shots. The recogniser (--hear on take 5) heard 175 of 178 words exactly ("That's
how you get a me." as written) and "ooh, warm" as written; it wrote "Wheat. A barn." as "Wait, a barn's?" and "Tan."
as "tanned". (6) THE SIXTH TAKE (Dec 3, the preview review's sync blocker): the "s" of "barn's" WAS in the voice:
take 5 ended "A barn." with a breath that the tape speed lifts into an s (2.95-3.01 s: -24 to -29 dBFS, 97-100 % of
its energy above 4 kHz, centre 6.6-8.7 kHz, 8 dB under the vowel; no other sentence end of the 33 has such a noise
after a sound that is not s, z, t or f). b02b is now "A barn" without the full stop (the caption strips punctuation;
the story file keeps "A barn."), its pause 0.35 + 0.0593 s (the line is that much shorter): the hiss is gone (the wav
after 2.9726 s is silent until b02c), "barn" starts 3.7 ms later (frame 63 as before), and every sentence after it is
the SAME samples 1-2 samples (0.02-0.04 ms) later (checked sample by sample against take 5: the pause has 0.1 ms
steps); no word's caption STARTS on another frame (tools.lavachicken_timeline; checked word by word). Two caption
ENDS moved 4 frames, by a float tie at engine.narration's LONG_PAUSE (0.60 s: the pause after each is the spec's
0.6, 0.0001 s rounding decides 'longer'): "morning" (b02c) now stays to the cut (on 114-132, was off after 128) and
"ceiling" (b09) goes off 4 frames before the cut (624-640, was to 644); neither crosses a cut. --hear on take 6: "... farm, wait a barn a farmer who
...": "barn", no s. "WHEAT" IS HEARD "WAIT" AND THAT IS THE VOICE, NOT A GUESS (the review's measurement): the vowel
glides like /eɪ/ (F1/F2 556/2234 Hz at 25 % of its voicing, inside the /eɪ/ words' range in this take: laying, gave,
name, face, straight) and only reaches /iː/ (405/3212) by 50 %. Tried through narrate's own speak_sentence and
recogniser, none better: "Wheat." at speeds 0.85, 0.9 and 1.1; with "!", ",", "..." or no punctuation; Wheet, Weet,
Wheeet, Weeet, Wiyt, Whe-eat, Hweet, "Wheet!" (all "Wait", "weigh it", "We ate" or "tweet"). "Tan." is heard "Ten" /
"10" alone and "tanned" in the film; "Tann", "Tan!", speed 0.9 the same, "Taan" gives "ton". Do not spend a re-speak
on either: the captions carry them ("Wheat" over the sharp ripe ears 46-60, "Tan" on the drumstick 825-842). In the
delivery notes: "Wheat" is the one word a listener may hear as "Wait". Nobody has listened with ears (no playback
here). (Superseded for "Wheat" by the seventh take: said alone it cannot be fixed, said inside its passage it can.)
(7) THE SEVENTH TAKE (Dec 4; the client on the preview: "The pronounciation on a lot of the opening is wrong. ok under
the barn technically sounds really choppy and wheat still sounds like wait"). EVERY WORD OF THE OPENING AUDITED, by
proxies (nobody here can listen): three recognisers (Whisper small.en, medium.en, large-v3; free decodes and forced
scores of the script word against its likely mishearings, the opening and each line alone, the voice alone and
under the film's music), a phoneme recogniser (wav2vec2 espeak), Praat formants against this voice's own "wheat" and
"wait", pitch and spectrograms looked at (scratchpad voicelab: the labs, two judges and the lead). TAKE 6: (a)
"Wheat" WAS "wait": every unprompted decode wrote "Wait", forced Wheat-vs-Wait -10.1 .. -14.0; its vowel began as
/eɪ/ (F1 640 Hz at 25 % of its voicing, 652 at most in the first half: inside this voice's "wait" range, 600-771; its
"wheat" is 432-567). Said ALONE, "Wheat." is a whole utterance that this voice glides into: about 40 variants of the
word alone (spellings, phoneme strings, stress, speeds, punctuation, the model's durations, a Praat stretch) were all
"Wait". Said INSIDE its passage it is "wheat". (b) "farm" in "Okay, under the farm." was "farm" to every model
(farm-vs-barn +8.6 .. +13.7; 70-106 ms of /f/ frication, born / barn 0-16 ms): the client's "barn" is memory or b02b's
"A barn", not the sound. (c) "choppy": every line was its own utterance: "farm." fell into creak (88 Hz) and
"Technically" restarted 0.40 s later at 216 Hz (+15.6 semitones) and ended level (147 Hz: no cadence); "under" was
148 ms, run into "Okay" (under-vs-onto +1.7 at worst). (d) "A barn" alone under the music read "The barn"
(A-vs-The -1.2); medium.en drops "I" under the music (the decoder: take 7 the same). WHAT WAS DONE (NARRATION's
opening comment; tools/narrate.py PHRASES): b01 .. b03b are spoken in ONE call at speed 0.85 and cut back into their
six lines in the middle of the voice's own silences (375 / 405 / 50 / 85 / 80 ms as spoken), "Wheat" and "under"
slowed 1.3 x inside the voice model; b02a, b02c, b03a and b03b sound exactly where take 6's did and take 6's levels
are given, so every sample from "Mom" (b04a, 8.1931 s, sample 393269) to the end is take 6's (checked sample for
sample), the cuts 44 / 80 / 133 and the sky change 168 stay, and NO frame changed (the opening's scene is the same:
render.py, 0 to render, preview and final; only the sound and the captions differ: "on" 19, "a" 21, "farm" 23,
"farmer" 84, "under" 145, "the" 150, "farm" 152). MEASURED on take 7: large-v3 decodes "I was born on a farm. Wheat. A
barn. A farmer who visits every single morning. Okay under the farm, technically." (small.en and medium.en the same
words); Wheat-vs-Wait +6.7 / +8.2 / +10.0 (small / medium / large, voice) and +7.1 / +8.4 / +9.7 under the music, the
word cut out alone +2.0 .. +5.8; the phoneme recogniser hears w iː t (iː 0.31, eɪ 0.0003); F1 421 / 394 / 327 Hz at 25
/ 50 / 75 %, 466 at most in the first half, F2 at /iː/ (3281 Hz) by 50 %, the word 314 ms (370). "under" 222 ms,
under-vs-onto +8.1 or more everywhere (take 6 +1.7); A-vs-The +2.2 or more; farm-vs-barn +9.0 or more; barn-vs-barns
+8.1 or more ("A barn." has its full stop back: inside the phrase it ends in the voice's own silence before "A
farmer", 0.4 % of its tail's energy above 4 kHz, take 5's breath gone). "Technically" comes 0.30 s after "farm" and
FALLS, 189 -> 96 Hz (a cadence; it starts 2.3 semitones lower than take 6's); "farm" itself still falls (162 -> 93
Hz) and ends on a short quiet up-step to 165 Hz on its m (30 ms, 14 dB under the word: every in-context take has it;
listen for it); "Technically" is 2.5 dB under "Okay, under the farm." in rms (take 6 0.4; levelled +3.7 dB, the
voice says it softer in context). narration_sync on both previews: PASSED, and its recogniser hears every word of
the opening exactly (one word of 178 wrong in the film, "Tan", as before). Not changed: "Tan" (above).
TAKE 7 POLISHED (Dec 4, the same call: the independent verifiers' three minor flaws, all at the joins the client
called choppy; tools/narrate.py SETTLE and GAIN; by proxies, nobody listened). (a) "A barn." was cut in the middle of
the 50 ms the voice leaves before "A farmer": its n stops by itself (a 10 dB drop in 2 ms) and the cut kept the next
"A"'s onset click (-38 dB under the call's loudest frame, 3.486-3.490 s of the call; -46 dBFS at 3.011 s delivered).
"settle" ends it 5 ms into the voice's silence (3.475 s of the call), faded over 10 ms: no click, 1113 samples of its
last 25 ms differ from take 7, nothing else. barn-vs-bar small / medium / large: in context +9.1 / +7.6 / +7.9 as
before; the line alone +5.6 / +6.2 / +7.3 voice, +3.0 / +4.9 / +6.9 under the music (take 7 +5.3 / +5.9 / +7.4 and
+3.1 / +5.1 / +6.9); under the music 6 dB louder small.en alone still writes "A bar." (-2.4; take 7 -1.2, take 6
+4.9; medium / large +3.6 / +6.2): without the next onset in its tail; a fade reaching into the n (25 ms) cost 1.5
more, so it is 10 ms. (b) "farm." (b03a) fell into creak (68-70 Hz as spoken) and its m jumped to 125 Hz (169
delivered) for 40 ms, 14 dB under the vowel, before "Technically" (a pause 2-4 x longer inside the call keeps the
jump: it is the next line's pitch in the voice's own prediction). "settle" ends it where its sound ends (7.295 s of
the call, take 7 cut at 7.33) and holds the m at the pitch the word fell to, 70.2 Hz (WORLD, the voice's own
envelope and aperiodicity; 7.193-7.295 s of the call edited): delivered, the last 150 ms run 99 -> 93 Hz with no step
(take 7: 94, then 167-156). Whisper hears farm as before (farm-vs-barn / -far within 0.7 of take 7 in every
condition); the LM-free letter recogniser hears less of an m (farm-vs-far under the music 9.7 -> 6.0, with music 6
dB louder 4.8 -> -0.1; its greedy decode is "UNDER THE FARM" everywhere; settled without the re-pitch it is take 7's
to the decimal). b01's "farm." has the same step 23 dB under its vowel: left as take 7. (c) "Technically." was
levelled +3.66 dB and the limiter took 3.09 dB off its stressed syllable (its low glottal pulses peak 18.4 dB over its
speech level, other lines 15.7): "gain" 3 dB holds it under the ceiling by its own 80 ms gain contour, the
stressed syllable stays where it was (-14 dBFS), its tail "-nically" comes up 3 dB, the film limiter takes 0.00 dB
off it and 2.11 dB at most in the whole film (take 6's; take 7 3.09). "Technically" -19.9 dBFS, 3.5 dB under "Okay"
(take 7 4.2, take 6 2.2); the LM-free letter recogniser now decodes TECHNICALLY on the phone band (take 7
"INTECHNICALLY") and TECHNICALLY under the louder music (take 7 "T ECHNICALYM"; Technically-vs-Technical +3.7, take 7
+0.2). Kept: b01, b02a ("Wheat": the same samples; Wheat-vs-Wait +6.9 / +8.0 / +10.1, under the music +6.9 / +8.2 /
+9.9, alone +4.7 / +4.9 / +5.7) and b02c bit for bit take 7's, every word time and caption frame of the opening take
7's, every sample from "Mom" (8.1931 s) on take 6's; all 21 words right in every condition for all three Whisper
models (medium.en drops "I" under the music, as for take 7); render.py: 0 frames to render.
(8) TAKE 8, THE CLIENT'S ONE CHANGE (Dec 4, on the previews: "I think we need to change one line to 'Ok I was born
under the farm technically'" ... "but other than that it looks good"). b03a "Okay, under the farm." is now "Okay, I was
born under the farm." (the caption spells it "Okay," as before; 178 -> 181 words); b03b "Technically." stays its own
sentence (the sky changes on it). The line echoes b01, "I was born ON a farm", and corrects it: the joke is the word
"under". EVERYTHING ELSE IS APPROVED: b01 .. b02c keep take 7's samples bit for bit, every sample from "Mom" on is take
6's, no other word, shot or look changes. HOW (NARRATION's opening comment; tools/narrate.py CONTEXT and STRESS, two
opt-in line keys added for this): (a) a call is not causal, any change of its text re-rolls every sample of it from
the first, so the approved call keeps its TEXT: take 7's last two lines stay in it as a "context" line, spoken and
never laid out, and b01 .. b02c are cut from it exactly as before (checked: the delivered take-7 spec re-spoken through
the new narrator gives the delivered wav, sha1 7b9e37ee..., word for word); (b) the new pair is a call of its own,
phrase "correction", spoken after the whole approved passage as context (one text: as separate context lines the voice
ran "A barn. A farmer" together and the cut failed), so "Okay" continues the passage (40 ms after "morning." in the
call; F0 84.6 -> 166.5 Hz at the join, take 7 84.6 -> 176.9) and "Technically" continues the line (+11.8 semitones over
the end of "farm", take 7 +10.9; said in a call of its own, without the context: +14.5, the restart-high the client
called choppy); (c) espeak gives "under" only a SECONDARY stress after "born" ("bˈɔːɹn ˌʌndɚ") and the voice said "I
was BORN under the farm" (under 3-4 semitones below born, 204 ms against born's 278): "stress" gives it "bˌɔːɹn
ˈʌndɚ" (one character for one: the call keeps its tokens), with "under" stretched 1.8 (at speed 0.85 its tokens are
one frame each: 1.3 and 1.5 round to the same two frames, an md5-identical take): under 259 ms, born 185 ms, under
0.8 st below born, the longest word of the clause; settle on b03a (its m stepped to the next line's pitch, 62 -> 119
Hz as spoken: held at 62.4 Hz), gain 3 dB on b03b as in take 7. Starts: "Okay" 5.5008 s (frame 133: the cut to fa03 on
131, was 133), "Technically" 7.2686 s (frame 175: the sky change, was 168; 20 frames of the crane's end before fa04 on
195); pauses 0.430 s before "Okay" (take 7 0.556), 0.290 before "Technically" (0.308), 0.480 before "Mom" (0.777).
CHOSEN of six candidates (three keeping b01 .. b02c, three re-speaking the whole opening in one call) by two judges
working on proxies (nobody here can listen: Whisper tiny.en .. large-v3 free and forced decodes, wav2vec2 letters and
espeak phonemes, Praat F0 / durations / levels, the film's music mixed under each candidate, a phone band; voicelab
line2): the three re-spoken openings lose "farm", "Wheat" or "barn" against the approved samples (heard "far"/"FIRE",
"weed"/"WET", "bar"); of the three that keep them, this one (K2) is first for both judges. MEASURED on it (the wav is
the judged candidate bit for bit): large-v3 decodes all 24 opening words, voice and music; under-vs-on +8.5 median,
+2.9 at worst over 52 recogniser / condition pairs (take 7's "Okay, under the farm." +8.8 / +6.8), +9.5 / +8.5 for
medium.en / large-v3 in the film's condition (in context, with the music); under-vs-onto +11.8 / +8.0; sampled decodes
heard "on" 3 times in 432; farm-vs-far +6.6 at worst (the settled m: a weak spot of another candidate, +1.6);
born-vs-burn +2.2 on the phoneme recogniser, b01's approved "born" the same (the voice's own margin); Wheat-vs-Wait
+6.5 / +7.3 / +9.3 in context (b02a's samples are take 7's; only the decoding window changed). One soft spot, in the
harshest isolated test only: "Technically" cut out alone, music through a phone band, the LM-free letter recogniser
writes "TENEGLAM" (Technically-vs-Technical -8.3; take 7 +0.4), +17.9 in context; 0.6 dB more level did not change it.
Levels: b03a -18.2, b03b -19.9 LUFS-ish (the lines after it -18.1 median), the film -19.0 LUFS, true peak -2.4 dBTP,
limiter 2.11 dB at most (take 6's); line ends decay in 34-35 ms, no click in the zooms; the delivered-audio onset check
37 of 37 within a frame. narration_sync on both previews: PASSED; small.en's free transcript of the voice preview is
"... A farmer who visits every single morning. Okay, I was born under the farm. Technically. Mom lives upstairs." and
of the music preview the same but b01's first "I" (dropped there by the decoder for take 7 as well). PROVED (numpy):
the wav is take 7's to sample 263190 (5.4831 s, after b02c's end at 5.0708) and take 6's from sample 393269 (8.1931 s)
to the end; all 157 words from "Mom" on keep their times; b04a starts at 8.193059259259257. THE PICTURE moved only
where its keys did (films/lavachicken_farm.py fa02_farmer and fa03_under, TAKE 8): fa02_farmer 80-130 (51 f), fa03_under
131-194 (64 f), the crane from the cut to "Technically" + 4 (131 -> 179), the sky change on 175; no code of the farm
file changed; render.py at final settings: 0 of frames 195-1311 to render.

THE MUSIC (MUSIC below): the client's track under the voice from 8.15 s into it. tools/music_track.py suggest
lavachicken (take 5) ranks the beat-grid start 8.403 (beat 13): its loop turnaround (the loudest sub hit and the riser)
falls in the 1.0 s pause after "... and went poof." (31.59-32.59 s), but at 31.98 s the music is up only 1.2 dB there
(it is still rising). Measured with the engine's own duck curve on take 5 (scratch lc_music.py): start 8.35 +1.6,
8.30 +1.9, 8.25 +2.1, 8.20 +2.3, 8.15 +2.5, 8.117 +2.5, 8.10 +2.5 dB: 8.15 puts the hit at 32.24 s (frame 774), 0.65 s
into that pause with the music up 2.5 dB: the story's turn (Gary is cooked); the next loop starts 0.62 s later, under
"Then he was back." (the dip to black, the next morning). (Take 4 had 8.2 for the same place: the voice after b05b
moved 2 frames later.) Its first turnaround (11.78 s) falls under "The eggs roll down a tube", ducked; the third would
be after the music. Frame 1 is 0.25 s before a beat. (The suggester also offers 13.517, beat 21, whose hit falls +3.6
dB in the 1.1 s hold after "Lava chicken.", the title drop, but its other two hits land under speech (b03a, b10):
kept the poof.) It DRAINS: "end": "b20", "fade_out": 1.0 = it fades over the last word of "I'm almost tall enough
now." and the 0.9 s pause after it and stops at 50.96 s, nu20's cut: "Tomorrow, I get to be lava chicken." and the
close-up play dry, as The Hello's and Two Apples' endings do. The Reel's loop brings it back on frame 1. Measured
before any frame (tools/music_mix.py film lavachicken, the exact stems, take 5): voice over music in speech 16.2 LU
median / 12.8 the worst tenth (400 ms windows), 14.2 / 13.2 (3 s), phone 16.0 / 12.3 (400 ms), 13.8 / 12.8 (3 s); 1-4
kHz bands >= 14.0 dB; the music -31.3 LUFS under speech, up +2.6 dB in the pauses (max +3.9); programme -16.00 LUFS,
-2.02 dBTP, limiter 0.24 dB (out/test/music_film_lavachicken.m4a). (The Hello's default level: 15.3 / 12.8, 13.7 /
11.7.)

THE EDIT
  * ONE SHOT PER BEAT, except beats 2 and 5 (the story's two-shot beats) and beats 10 / 11 (one camera, two
    shots): 23 shots. The cut is two frames before a sentence's first word (Sentence.cut), or before a word inside a
    sentence (nar.cut_before: never inside the word before it).
  * Beat 2: "Wheat. A barn." (fa02_barn) | "A farmer who visits every single morning." (fa02_farmer).
  * Beat 5: "The eggs roll down a tube, a machine" (fa05_tube, the tilt down the column ends above the dispenser on
    "machine") | "throws them at a wall, and pop." (nu05_pop: the dispenser throws ON "throws", the hero egg's burst
    and the newborn ON "pop") | "That's how you get a me." (nu05_me: the newborn turns to the lens on "me"). The
    story wanted the second and third as ONE 3.7 s push; the set builder measured that no camera holds both: the
    flight needs the whole slot (20 mm from the room's south-west, more than 3.5 blocks from the mouth), the newborn
    "in the middle of the frame" needs 50 mm through slab 4's glass, and the room has no east-end position beyond
    the end wall (films/lavachicken_set.py b05b / b05c). So a cut-in on the newborn, on "That's". The cut fa05|nu05
    is before "throws", not before "a machine": "The eggs roll down a tube," alone is 1.13 s, under the 1.2 s floor.
  * Beats 10 and 11: ga10_gary ZOOMS OUT into CAMS["gary"] (from its own position at 40 mm aimed 3 degrees east of
    north, to 24 mm at 15.5 degrees on "tallest": films/lavachicken_gary.py GA10_ZOOM); ga11_poof is CAMS["gary"]
    LOCKED with ga10's handheld pair: the cut between them does not move the picture (the story's "the same camera,
    locked off": the growth is the only change). (Until the checks ga10 pushed in FROM it and ga11 cut back: an axial
    jump 15 frames before the growth; then a dolly push in from 0.45 back, which opened on Gary small behind glass
    1's outline: replaced by the gary director's zoom, signed off by the lead in the final pass.)
  * Gary's growth is pinned to the voice: the poof ON "poof" (751), the growth 26 frames before (725, 6 frames after
    "straight", 1 before "said"), the lava tick on 727: red and flames 3 frames before "ooh" (730) (chickenfarm:
    grow_up, cook on next_tick, gone + 24).
  * THE EATING spans three shots in two sequences (rm13 | sl14 | rm15): it starts ON "face" (930: EAT_FRAME), the
    last bite (16 crumbs) at 968, 6 frames after "hug" begins (962), the hand empty from 969
    (lavachicken_common EAT, C.eat: one pose, one clock; the crumbs emitted once and crossing the two cuts, which
    are exempt from the particle stop at sequence changes: NO_TIME_JUMP).
  * A DIP TO BLACK on sl12_back (DIPS): the night that passed between the poof and "Then he was back." (the story's
    "the next morning"); the music's next loop starts there.
  * THE SIGN (SIGN_FROM): the east board is BLANK until rm16's first frame (1059), then reads "Lava / Chicken"
    (films/lavachicken_set.py sign_written: a player can write on a sign at any time). The story's default kept the
    words in the set and "soft or out of frame until beat 16"; MEASURED, that cannot be had for nu05_pop: its framing
    must hold the whole slot (the egg's flight) and the newborn at the end wall right UNDER the board, which is then
    126 px wide at 540 and 0.6 blocks off the focus at f/2.8, READABLE (out/test/lavachicken_scout_nu05_pop_326.png,
    the stub with the words; the set builder's b05b the same); the crane's end shows it 56 px wide at f/8. So the
    farmer writes the name after he has eaten Gary: "He even gave Gary a new name" is literally true in the chick's
    world, and the reveal is unspoilable. Between ga11 and rm16 no shot sees the board's face (the slot shots see its
    blank back; rm13 / rm15 look away from it: C.sign_check), so the words appear unseen.
  * THE END: "Tomorrow, I get to be lava chicken." on the close-up, the caption "chicken" held 0.5 s, the image about
    1.5 s more, the last 6 frames black (END_BLACK: the story's "then cut to black").

THE SHOT LENGTHS: every shot is 1.33 to 3.75 s (sl14_hug 1.33 s, the shortest: the last bite on "hug"; nu05_me 1.38
s, ONE action, the newborn's turn on "me"; sl12_back 3.75 s, the longest: four short sentences on one framing, the
take from the chest). MIN_SHOT 1.2, MAX_SHOT 5.0; no shot outside them (LENGTH_REASONS empty).

THE LIGHT PLAN (SKIES below; the recipes are films/lavachicken_common.py LIGHTS / FILLS; the set's scouting stills
out/test/lavachicken_set_*.png and the lead's out/test/lavachicken_scout_*.png)
  dawn   the farm (fa01, fa02), the barn (fa04), the tube (fa05) and the crane's start (fa03): the series' golden sun
         at azimuth 62, elevation 27 (compass bearing 28, north-north-east), played as MORNING as The Hello plays it
         (story risk 16: the game's sun rises due east; with it low house_g's shadow would cover the barn). LIGHTS
         "farm" (the barn's lantern near the door) / "barn" (inside); FILLS "tube" (fa05: the soil's slot).
  under  everything below the ground (fa03 from "Technically", nu, ga, sl, rm): Two Apples' "under" (the dusk preset
         with no key, no ambient, no haze; grade neutral, bloom 1.3): no sky light reaches the room; the lava's four
         lights (engine/chickenfarm.py, the game's block-light colours of levels 12-14) and the room's lantern
         (LIGHTS "under") are the only light. Down there it is never day or night: "every morning" is when the
         farmer comes down the ladder (story risk 7).
  THE SKY CHANGE inside fa03_under (SKY_CHANGE): ON "Technically" (175 since take 8, the client's new line; 168 until
  then: the numbers below are take 7's, at 168; films/lavachicken_farm.py fa03_under TAKE 8 has the new ones: the
  crane eases into 179, the grass edge leaves the top on 168, the switch's step is the same). RE-PLANNED after the
  checks (the drop was front-loaded, 26 blocks/s on frame 134, then 30 frames dead still with the switch inside that
  hold, where its step shows most): the crane is now 28 mm (the grass edge leaves the top of a 28 mm frame 0.53 above
  the end, at 165; 24 mm: only 0.1 above it) and eases into "Technically" + 4 (172): on 168 the lens is 0.18 above
  its end and still creeping down when the sky changes. From 168 to the shot's end the lead keys FILLS "section"
  (lavachicken_common: RE-TUNED for this framing, 150 W, 8 x 3, at (-20, -27.8, -6), shadowless), the stand-in of
  dawn's ground-bounce lamps that the under build has not got (without a fill the section drops from grey to black on
  the switch frame).
  MEASURED at 540x960 / 16 spp, 167 (dawn) | 168 (under), mean grey of the frame / the top fifth (dirt) / the left
  eighth / the middle (the room) / the bottom fifth (stone): 71.9 / 22.8 / 43.7 / 94.4 / 116.4 | 73.4 / 25.4 / 50.9 /
  96.9 / 115.1 (out/test/lavachicken_scout_crane_switch.png; the previous fill on this framing: 72.9 / 32.7 / 50.0 /
  98.1 / 105.6). The black lower band of the mid-descent frames (the checks: 150, grey 16 in the bottom fifth) is
  still there: the farm director judges it in motion (fa03's docstring has the remedies). The story's fallback stays
  available: a hard cut on "Technically" (take 7: Sentence.cut 166: 133-165 dawn | 166-194 under, 1.38 s and 1.21 s;
  take 8: Sentence.cut 173: 131-172 | 173-194, 1.75 s and 0.92 s, the second under MIN_SHOT: it would need a
  LENGTH_REASONS entry, or the cut two or more frames before "Technically").

THE LEAD'S FINAL PASS (Dec 3, after the five sequence shoots and their two reviews each; the whole film taken back)
  * engine/chickenfarm.py (only this film loads it; grep: no other film or tool imports it but tools/check_chickenfarm
    and this film's probes): cooker() cuts its west shell only beside the hoppers above the dispenser; the two cells
    behind and under the dispenser stay solid (role "shell"): the farm's fa05 cover blocks are gone, fa05's end aim
    is 0.2 lower (the lowest hopper and the lava glow y 40-56 %, palette hero 78 % inside) and its hopper fill sits
    in the section's plane (no brighter dirt strip around the slot). The self-test passes (0 checks failed). This
    edit changes every frame's scene fingerprint (the World's mesh): every preview frame of this film is stale.
  * THE FIRST EAT LOOK (lavachicken_common EAT_HOLD_LOOK): the drumstick's real item point in the EAT pose, shared by
    sl12's end and rm13's start: no head jump at 870 | 871 and he looks AT the drumstick on both sides (sl12's "He
    smelled amazing" now looks at its real point at the chest stand's yaw: the motion review's last major, never
    re-reviewed, was true: 29 degrees beside it). rm13 then lifts his head to a happy look 25 degrees off its lens
    (873-881). sl14's half-covered face: KEPT (the drumstick at his mouth is 0.43 in front of his eyes, within 14
    degrees of his look; turning EAT_LOOK 20 degrees moves it 0.04-0.09 block across a half-block face, and would
    move rm13 / rm15's faces: no gain for the cost).
  * CAMS["gary"] = the gary director's GARY_CAM; ga10's zoom-out signed off, GARY_PUSH deleted. C.at / ShotInfo.at
    documented as case-insensitive. C.climb keeps the limbs still (the game draws no limb swing on a ladder).
  * fa04: Mom looks at the lens from "lives" to the cut (LookAtPlayerGoal lasts 2-4 s; laying does not end it).
    fa03: y1 turns on the spot at 185 (the quiet tail). rm16: the 6 W face fill kept (verified), its MUST text
    re-written to the staging that shows his face first.
  * THE CUTS BETWEEN SEQUENCES (303|304, 417|418, 588|589, 780|781, 870|871, 947|948, 979|980, 1140|1141,
    1223|1224 and the sky change 167|168): each pair re-rendered at 270x480 with its sequence's sample count after
    the engine edit and looked at side by side with the 3 frames before: no unwanted jump left. 870|871 had the
    head jump's cause (two different drumstick looks): fixed above, the pose identical across the cut. The lava
    glow mid-frame on both sides of 303|304; Gary (tan) and the narrator on BORDER's spots at 417|418 and 588|589;
    the drumstick at his mouth on both sides of 947|948, his hand empty on both sides of 979|980; 167|168 no step
    visible. Accepted, not changed: 1223|1224 (the narrator slab 3 -> slab 4, a cut-in of similar size at another
    angle: no landmark in common at that scale).
  * THE STORY at 360x640 (a beat sheet of the previews): Gary grown with his head in the lava (725), burning
    (735), the white puff (751); the drumstick "back" in his hand at the chest, its tan face turned to us on
    "Smaller" / "Tan" (807-830); eaten (930-968); the sign's words readable in rm17 (soft and small at rm16's
    end); the narrator fed in sl18 (his arm and the green seeds at the left edge, the sparkle tips over it: small
    on a phone, the line carries it).

THE LEAD'S CHECKS PASS (Dec 3, after the two integration checks of the final pass: cuts 8.5, story 7.5)
  * rm13 (both checks): its opening showed the CROWN of his bowed head on "The farmer" (871-876), not the profile
    the final pass reported. RM13_LOOK_UP now lifts his head from the cut frame over 5 frames (871-876): 871 is still
    sl12's 870 pose (no jump at the cut), 873 "The" both eyes and the beard come up, 875 "farmer" frontal, 31
    degrees off the lens, 25 from 876.
  * sl12 "Then he was back" (story, major): the aim sat on his face until "back", so the returned Gary (the drumstick)
    hung behind the caption word and the opening lid under the Reels text. The aim now sits just above the drumstick
    from the first frame (y 54-61 %, above the caption band, his face above it, the lid low in the frame) and the
    rack lands on "back"; the cut 870 | 871 is unchanged.
  * sl18 (story, minor): 15 mm aimed 4 degrees toward the farmer: his arm and the seeds inside the safe area (x
    11-35 %), the narrator still inside (x 65-81 %).
  * THE FULL PREVIEW must run with --rerender-stale (the cuts check reproduced exit 3 without it): the final pass's
    engine edit left old-engine frames in the five 270x480 preview directories, and render.py --frames stops on a
    requested frame stamped with other engine sources (the 360x640_8spp directory has only new-engine frames).

GUARDED BUILD: each sequence file is imported, and each shot function called, inside a guard (see STRICT below): a
broken file or shot prints "[lavachicken] !!! ..." and gets a stand-in; LAVACHICKEN_STRICT=1 makes every error fatal.
"""
import importlib
import os
import sys
import traceback
import types

from engine import narration, shots
from films import lavachicken_common as LC
from films import lookdev as L

FPS = 24

# FIVE DIRECTORS EDIT FIVE FILES AT THE SAME TIME: a half-written sequence file must not stop the other four from
# building and scouting. So each sequence module is imported, and each shot function called, inside a guard: an
# error is printed loudly (module, shot, traceback) and that shot gets a plain stand-in (its location's camera,
# its light levels, nobody in it); the rest of the film builds. LAVACHICKEN_STRICT=1 in the environment turns the
# guard off (the orchestrator's merge, the final render and the contact sheets of record run strict).
STRICT = os.environ.get("LAVACHICKEN_STRICT", "") not in ("", "0")
SEQUENCE_FILES = {"farm": "films.lavachicken_farm", "nursery": "films.lavachicken_nursery",
                  "gary": "films.lavachicken_gary", "slot": "films.lavachicken_slot",
                  "room": "films.lavachicken_room"}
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
        print("[lavachicken] !!! SEQUENCE %s DOES NOT IMPORT: its shots get stand-ins\n%s" % (seq, BROKEN[seq]),
              file=sys.stderr)
        return None


# The narration: stories/lavachicken.json word for word, one entry per SENTENCE (181 words, 33 sentences in 20
# beats; ids by beat). Pauses are after the sentence, voice to voice, in FILM seconds (the tape speed never shortens
# them); default 0.35 s. Longer where the story turns (comments).
NARRATION = {
    "voice": "am_adam", "speed": 1.0, "tape_speed": 1.35,
    "lead": 0.3245,                                 # 0.3 + 24.5 ms (inaudible): the middle of the window (17.6-31.4
    #                                                 ms) in which "on" and "a" of the first line each own two frames
    #                                                 (tools.lavachicken_timeline --check; see b01, b04b; measured
    #                                                 on take 6's first line: take 7's passes the same check)
    "tail": 2.0,                                    # after "chicken": its caption holds 0.5 s (engine.narration
    #                                                 LAST_HOLD), the close-up about 1.5 s more ("hold 1.5 s after
    #                                                 'chicken'"), the last 6 frames black (END_BLACK)
    "say": {"live": "liv", "me": "mee"},           # "Mom lives upstairs", "where the kids live": the phonemiser read
    #                                                 the adjective (/laɪvz/, /laɪv/); "liv" gives the verb (/lɪvz/,
    #                                                 /lɪv/). "a me" (b05b, the only "me" of the script) had only a
    #                                                 secondary stress (/ɐ mˌiː/) and was heard "get to me"; "mee"
    #                                                 gives /ɐ mˈiː/, heard "a me". The caption keeps the script
    "levels": {"speech_db": -16.600300620211737, "gain_db": -1.2199999999999953, "ceiling_db": -2.5},
    #                                                 take 6's levelling to the float (its sentences' median speech
    #                                                 level, the film gain and the limiter ceiling that narrate
    #                                                 measured then): given, not measured again, so the re-spoken
    #                                                 opening moves no sample of the 27 sentences after it
    "lines": [
        # THE OPENING IS TWO CALLS OF THE VOICE (take 8, Dec 4: the client's one change, "Ok I was born under the farm
        # technically"; the voice paragraph above has the audit). THE FIRST CALL, phrase "opening", is take 7's call
        # (Dec 4, polished) to the sample: b01 .. b02c are spoken in ONE call of the voice at speed 0.85 ("phrase":
        # tools/narrate.py PHRASES) and cut back into their lines in the middle of the voice's own silences: said
        # alone, "Wheat." is a whole utterance that glides /eɪ/ -> /iː/ (heard "Wait"); inside its passage the voice
        # says "wheat". "stretch": the voice model itself speaks "Wheat" 1.3 x slower inside the call. "start": b02a
        # and b02c sound exactly where take 6's did (the cuts 44 and 80 stay); the pause before each is what is left
        # (0.574, 0.381 s; 0.35 after "Wheat."). "A barn." has its full stop back: inside the phrase it ends in the
        # voice's silence before "A farmer", with none of the breath that take 5's "barn." ended in alone (the tape
        # lifted it into an s, "barns"). The first line is no longer a tenth slower on its own: the whole opening is
        # 0.85 ("on" 2.2, "a" 1.3 frames: every caption still two frames or more). "settle" on b02b ends it where its
        # OWN sound ends (tools/narrate.py SETTLE), not in the middle of the 50 ms the voice leaves before "A
        # farmer" (whose click it carried), faded over its last 10 ms. b01's "farm." has a quiet pitch step on its m
        # 23 dB under its vowel: left as it was (a re-pitched m costs an LM-free recogniser some of its m)
        {"text": "I was born on a farm.", "id": "b01", "speed": 0.85, "phrase": "opening"},     # the hook's postcard
        {"text": "Wheat.", "id": "b02a", "speed": 0.85, "phrase": "opening", "stretch": {"Wheat": 1.3},
         "start": 1.887462962962963, "pause": 0.35},
        {"text": "A barn.", "id": "b02b", "speed": 0.85, "phrase": "opening", "settle": True},  # the cut to the farmer
        {"text": "A farmer who visits every single morning.", "id": "b02c", "speed": 0.85, "phrase": "opening",
         "start": 3.3819481481481475},                                                         # before the correction
        # CONTEXT ONLY (never laid out: no sentence, no words, no captions, no samples; tools/narrate.py CONTEXT). These
        # are take 7's last two lines, the ones the client changed. They stay in the first call ONLY so that its text,
        # speed and stretch are take 7's: a call is not causal (any change of its text re-rolls every sample of it,
        # from its first), so without them b01 .. b02c ("Wheat" above all) would be new takes to be proved again. With
        # them the call is take 7's and b01 .. b02c are the approved samples, bit for bit (checked). Not the film's
        # words
        {"text": "Okay, under the farm. Technically.", "speed": 0.85, "phrase": "opening", "stretch": {"under": 1.3},
         "context": True},
        # THE SECOND CALL, phrase "correction": the new line and its tag, spoken after the whole approved passage as
        # CONTEXT (its text, speed and "Wheat" stretch: one text, because the voice runs "A barn. A farmer" together
        # when they are two context lines, and the cut between them then fails). So "Okay" continues the passage
        # instead of starting cold (40 ms after "morning." in the call; "Okay" from 166.5 Hz, take 7 176.9) and
        # "Technically" continues the line (+11.8 semitones over "farm"'s end; take 7 +10.9; spoken in a call of its
        # own +14.5, the restart-high the client called choppy). b03a "I was born UNDER the farm" echoes b01 "I was
        # born ON a farm": the joke is the word "under". espeak gives "under" only a SECONDARY stress after "born"
        # ("bˈɔːɹn ˌʌndɚ"), so the voice said "I was BORN under the farm" (under 3-4 st below born); "stress"
        # (tools/narrate.py STRESS) gives the voice "bˌɔːɹn ˈʌndɚ": "under" is now the longest word of the clause
        # (259 ms; born 185) and 0.8 st under "born". "stretch" under 1.8 (at speed 0.85 under's tokens are one frame
        # each: 1.3 and 1.5 round to the same two frames, an md5-identical take; 1.8 gives n and d three). "settle" on
        # b03a: its m stepped up to the next line's pitch (62 -> 119 Hz as spoken) and is held at 62.4 Hz; "gain" 3 dB
        # on b03b: the voice says the tag softer, held by its own slow gain (the limiter takes nothing off it).
        # "start": b03a's "Okay" on frame 133 (the cut to fa03 on 131) and "Technically" on 175 (the sky change; 20
        # frames of the crane's end before fa04 on 195); the pauses are 0.430 s before "Okay", 0.290 s before
        # "Technically", 0.480 s before "Mom". Chosen of six candidates by two judges (words heard; joke and flow;
        # voicelab line2): proxies, nobody listened
        {"text": "I was born on a farm. Wheat. A barn. A farmer who visits every single morning.", "speed": 0.85,
         "phrase": "correction", "stretch": {"Wheat": 1.3}, "context": True},
        {"text": "Okay, I was born under the farm.", "id": "b03a", "speed": 0.85, "phrase": "correction",
         "stretch": {"under": 1.8}, "stress": {"under": "primary", "born": "secondary"}, "settle": True,
         "start": 5.5008},                                                                     # the crane drops
        {"text": "Technically.", "id": "b03b", "speed": 0.85, "phrase": "correction", "gain": 3.0,
         "start": 7.2686},                                            # the slot glows, the sky changes: the joke lands
        # "start": take 6's b04a to the float, and "levels" (above) take 6's levelling: from here to the end every
        # sample is take 6's (the final frames 195-1311 and the music stay as they are)
        {"text": "Mom lives upstairs.", "id": "b04a", "pause": 0.35, "start": 8.193059259259257},
        # 0.4385, not 0.45 (-11.5 ms, inaudible, with the lead's +24.5 ms: b05a starts 13 ms later than at 0.3 /
        # 0.45): the middle of the window (7-19 ms) in which the fast "them at a wall" puts every caption on two
        # frames ("at" was on ONE frame: tools.lavachicken_timeline --check); the egg's 9 frames after "eggs"
        {"text": "Her whole job is laying eggs.", "id": "b04b", "pause": 0.4385},
        {"text": "The eggs roll down a tube, a machine throws them at a wall, and pop.", "id": "b05a", "pause": 0.5},
        #                                                                          the burst and the newborn settle
        # 0.95 (and "mee" above): at 1.0 it was 6 words in 0.79 s, the fastest line of the series, its "a" 37 ms;
        # at 0.95 it is 0.87 s, "a" 56 ms. The pause is 0.5 minus that +0.089 s plus exactly 2 frames, so every
        # later word moves by exactly +2 frames (the docstrings were shifted by that, not re-estimated)
        {"text": "That's how you get a me.", "id": "b05b", "pause": 0.4945, "speed": 0.95},
        {"text": "Downstairs is where the kids live.", "id": "b06", "pause": 0.4},
        {"text": "Our ceiling is orange.", "id": "b07a", "pause": 0.35},
        {"text": "It glows.", "id": "b07b", "pause": 0.35},
        {"text": "It's always warm.", "id": "b07c", "pause": 0.5},
        {"text": "The farmer throws us seeds every morning.", "id": "b08a", "pause": 0.35},
        {"text": "He says they help us grow up faster.", "id": "b08b", "pause": 0.4},
        {"text": "And when you grow up, you get to touch the ceiling.", "id": "b09", "pause": 0.6},   # the turn
        {"text": "Gary went first.", "id": "b10a", "pause": 0.35},
        {"text": "Gary was always the tallest.", "id": "b10b", "pause": 0.45},
        # THE TURN: Gary grows, burns, tips over; the poof ON "poof" and a second of it after (the music's
        # turnaround in this pause), then the dip to black (the night)
        {"text": "He stood up straight, said \"ooh, warm,\" and went poof.", "id": "b11", "pause": 1.0},
        {"text": "Then he was back.", "id": "b12a", "pause": 0.35},
        {"text": "Smaller.", "id": "b12b", "pause": 0.3},
        {"text": "Tan.", "id": "b12c", "pause": 0.35},
        {"text": "He smelled amazing.", "id": "b12d", "pause": 0.45},
        # 0.5 s: the eating starts on "face" and its last bite (38 frames later) falls just after "hug"
        {"text": "The farmer was so happy to see him, he held him right up to his face.", "id": "b13", "pause": 0.5},
        {"text": "I think that's a hug.", "id": "b14", "pause": 0.5},
        # 0.4 + exactly 5 frames: the darkest punchline gets a beat before it, like the other turns (0.6-1.1 s)
        {"text": "Then Gary went to live with the farmer.", "id": "b15a", "pause": 0.608333},
        {"text": "On the inside.", "id": "b15b", "pause": 0.6},                 # the hold on his stomach
        {"text": "He even gave Gary a new name.", "id": "b16", "pause": 0.4},
        {"text": "Lava chicken.", "id": "b17", "pause": 1.1},                    # the insert: hold a full second
        {"text": "I've been eating all my seeds.", "id": "b18", "pause": 0.4},
        {"text": "I'm almost tall enough now.", "id": "b19", "pause": 0.9},     # before the last line
        # the last line a tenth slower: the storyteller slows down for the punchline (the series' endings)
        {"text": "Tomorrow, I get to be lava chicken.", "id": "b20", "speed": 0.9},
    ],
}

# The music under the voice (the client's track; git-ignored, CONTRACT.md "Music under the narration"). Start 8.15 s
# into the track: its loop turnaround lands at 32.24 s (frame 774), 0.65 s into the 1.0 s pause after "... and went
# poof." (up 2.5 dB: Gary is cooked) and the next loop starts under "Then he was back."; it drains over 1.0 s into nu20's cut:
# the last line and the close-up play dry. Measured: the docstring, THE MUSIC.
MUSIC = {"file": "assets/music/numbers_instrumental.mp3", "start": 8.15, "end": "b20", "fade_out": 1.0}

# The skies (films.lookdev.Stage: arguments of look.set_time / look.setup_compositor). render.py builds the film
# once per sky that has work. az = where the sun stands, degrees counter-clockwise from east. TWO entries, each for a
# reason (each costs one more build per render command that has work in it):
SKIES = {
    # the farm, the barn and the crane's start (fa01-fa05): the series' golden sun, played as morning (The Hello's
    # dawn shots and the look-dev golden film use it): from the north-north-east, elevation 27. Every scouting still
    # of the set's farm and barn was made under exactly this sky (films/lavachicken_set.py SKIES "dawn"): house_g's
    # shadow falls south-west of it and does not reach the barn; the barn's north wall and its door are in full sun
    "dawn": dict(preset="golden", az=62.0, el=27.0, bloom=1.0, grade="warm"),
    # everything below the ground (fa03 from "Technically", then every nu, ga, sl and rm shot): Two Apples' "under",
    # = engine/chickenfarm.py UNDER: the dusk preset with NO sun, no sky fill, no haze and a neutral grade. Under
    # "dawn" its four shadowless ground-bounce lamps would light the room and the chicks' bellies through the soil.
    # It does not read as another time of day: no sky is ever seen from below
    "under": dict(preset="dusk", az=187.0, el=5.0, key=0.0, ambient=0.0, bloom=1.3, grade="neutral", haze=0.0),
}

# The shot plan: (shot = the function's name, beat, sequence file, sky, where it starts). A start is a sentence id
# (the cut is Sentence.cut: two frames before its first word) or (sentence id, word[, n]): a cut inside the sentence
# before its n-th such word (nar.cut_before: never inside the word before it).
SHOTS = [
    ("fa01_born", 1, "farm", "dawn", "b01"),               # the hook: the wheat, the barn, nobody
    ("fa02_barn", 2, "farm", "dawn", "b02a"),              # "Wheat. A barn."
    ("fa02_farmer", 2, "farm", "dawn", "b02c"),            # "A farmer who visits every single morning."
    ("fa03_under", 3, "farm", "dawn", "b03a"),             # the crane down; under from "Technically" (SKY_CHANGE)
    ("fa04_mom", 4, "farm", "dawn", "b04a"),               # the coop, Mom lays on "eggs"
    ("fa05_tube", 5, "farm", "dawn", "b05a"),              # "The eggs roll down a tube, a machine"
    ("nu05_pop", 5, "nursery", "under", ("b05a", "throws")),   # "throws them at a wall, and pop."
    ("nu05_me", 5, "nursery", "under", "b05b"),            # "That's how you get a me."
    ("nu06_kids", 6, "nursery", "under", "b06"),
    ("sl07_ceiling", 7, "slot", "under", "b07a"),
    ("sl08_seeds", 8, "slot", "under", "b08a"),
    ("ga09_touch", 9, "gary", "under", "b09"),
    ("ga10_gary", 10, "gary", "under", "b10a"),            # zooms out into CAMS["gary"] (40 -> 24 mm)
    ("ga11_poof", 11, "gary", "under", "b11"),             # CAMS["gary"] locked: the growth, the poof ON "poof"
    ("sl12_back", 12, "slot", "under", "b12a"),            # after a dip to black (DIPS): the next morning
    ("rm13_face", 13, "room", "under", "b13"),             # CAMS["eat_side"]; the eating starts ON "face"
    ("sl14_hug", 14, "slot", "under", "b14"),              # the last bite just after "hug"
    ("rm15_inside", 15, "room", "under", "b15a"),          # on CAMS["eat_side"]'s axis, tighter
    ("rm16_name", 16, "room", "under", "b16"),             # the ladder, then the sign: its words in focus
    ("rm17_sign", 17, "room", "under", "b17"),             # the insert
    ("sl18_eating", 18, "slot", "under", "b18"),
    ("sl19_tall", 19, "slot", "under", "b19"),
    ("nu20_tomorrow", 20, "nursery", "under", "b20"),      # the close-up; the last 6 frames black (END_BLACK)
]
SKY_CHANGE = {"fa03_under": ("Technically", "under")}     # inside this shot the sky changes ON this word
DIPS = {"sl12_back": dict(out=4, hold=1, back=4)}         # the night between the poof and "Then he was back."
END_BLACK = 6      # the story's "then cut to black": the last 6 frames (0.25 s) are black (an encoder dip with no
#                    way back), after the close-up's hold; the Reel then loops
SIGN_FROM = "rm16_name"     # THE SIGN: the east board is BLANK until this shot's first frame, then reads "Lava /
#                            Chicken" (films/lavachicken_set.py sign_written; the docstring, THE SIGN)
NO_TIME_JUMP = {"sl14_hug", "rm15_inside"}                # sequence changes that keep the particles (the eating's
#                                                           crumbs cross rm13 | sl14 | rm15: one moment)
EAT_WORD = ("face", "b13")                                # THE EATING starts on this word (lavachicken_common EAT)
MIN_SHOT, MAX_SHOT = 1.2, 5.0                             # seconds: a shot outside needs its reason here
LENGTH_REASONS = {}


def timeline(nar):
    """The shot plan with its frames, from the spoken narration: [lavachicken_common.ShotInfo] in film order."""
    cuts = []
    for name, _beat, _seq, _sky, start in SHOTS:
        if isinstance(start, str):
            sent, cut = nar.sentence(start), nar.sentence(start).cut
        else:
            sent = nar.sentence(start[0])
            n = start[2] if len(start) > 2 else 0
            cut = nar.cut_before(nar.word(start[1], n=n, sentence=sent))
        cuts.append((sent, cut))
    assert cuts[0][1] == 1, "the first shot starts the film"
    ends = [c - 1 for _s, c in cuts[1:]] + [nar.frames]
    rows = []
    for (name, beat, seq, sky, _start), (sent, a), b in zip(SHOTS, cuts, ends):
        assert b >= a, "shot %s is empty" % name
        mine = [w for w in nar.words if a <= w.frame <= b]
        words = [(w.caption, w.frame) for w in mine]
        # no word across a cut: a word ends inside its shot, or (running speech: "a machine | throws") in the very
        # frame the next word starts in, which is then the first frame of the next shot and shows that next word
        if mine:
            last = mine[-1]
            assert last.frame_end <= b or (last.frame_end == b + 1 and nar.words[last.index + 1].frame == b + 1), \
                "a word straddles the end of %s" % name
        row = LC.ShotInfo(name=name, beat=beat, sequence=seq, sky=sky, sentence=sent, frame_start=a, frame_end=b,
                          frames=b - a + 1, seconds=(b - a + 1) / float(nar.fps), words=words)
        if name in SKY_CHANGE:
            word, sky_after = SKY_CHANGE[name]
            row.change, row.sky_after = nar.at(word), sky_after
            assert a < row.change <= b
        row.dip = name in DIPS
        sec = row.seconds
        assert MIN_SHOT <= sec <= MAX_SHOT or name in LENGTH_REASONS, "%s is %.2f s: give a reason" % (name, sec)
        rows.append(row)
    for prev, nxt in zip(rows, rows[1:]):
        prev.next, nxt.prev = nxt.name, prev.name
    return rows


def eat_frame(nar):
    """The frame the eating starts on (EAT_WORD): the farmer's hand rises with the drumstick on it."""
    return nar.at(EAT_WORD[0], sentence=EAT_WORD[1])


def build(scene, sky=None):
    """Build the film with `sky` active (None: the first of SKIES):
    {"film", "captions", "narration", "stage", "context"}."""
    # 1. the voice: stops here (NarrationError) if narration/lavachicken.json was not spoken from NARRATION
    nar = narration.load(__name__, NARRATION, fps=FPS)
    print(nar.summary())
    rows = timeline(nar)

    # 2. the set, the stage (it builds the active sky), the shared context
    v, ck = LC.build_set(scene)
    film = shots.Film(scene, fps=FPS)
    st = L.Stage(scene, film, v, skies=SKIES, sky=sky)
    ck.register(st)
    C = LC.LavaChicken(st, ck, nar, {r.name: r for r in rows}, eat_frame=eat_frame(nar))

    # 3. every shot of the plan, in order, tagged with its sky
    for r in rows:
        s = st.shot(r.name, nar.seconds(r.frames), sky=r.sky)
        assert (s.frame_start, s.frame_end) == (r.frame_start, r.frame_end), (r, s.frame_start, s.frame_end)
        if r.change is not None:
            st.sky_change(r.change, r.sky_after)             # fa03: "Okay, I was born under the farm. TECHNICALLY."
        C.shots[r.name] = s
    assert film.shots[-1].frame_end == nar.frames

    # 4. the pictures: each shot's function from its sequence file, IN TIMELINE ORDER (characters are keyed in
    #    frame order); particles never live across a change of place (but the eating's crumbs: NO_TIME_JUMP). A
    #    sequence that does not import, or a shot function that raises, gets the stand-in (see STRICT above).
    BROKEN.clear()
    modules = {seq: _import(seq) for seq in SEQUENCE_FILES}
    before = None
    for r in rows:
        if before is not None and r.sequence != before and r.name not in NO_TIME_JUMP:
            C.time_jump(r.frame_start)
        s = C.shots[r.name]
        fn = getattr(modules[r.sequence], r.name, None) if modules[r.sequence] is not None else None
        try:
            if fn is None:
                raise AttributeError("films/lavachicken_%s.py has no function %s" % (r.sequence, r.name))
            fn(st, s, C, nar)
        except Exception:
            if STRICT:
                raise
            BROKEN[r.name] = traceback.format_exc()
            print("[lavachicken] !!! SHOT %s (%s) FAILED: it gets a stand-in\n%s" % (r.name, r.sequence,
                                                                                     BROKEN[r.name]),
                  file=sys.stderr)
            cam, light, machine = LC.STAND_IN[r.sequence]
            C.cam(s, cam, handheld=0.004)
            C.lights(s, light)
            if r.change is not None:
                C.lights(s, r.sky_after if r.sky_after in LC.LIGHTS else "under", at=r.change)
            if machine:
                C.slot(s)
        before = r.sequence
    if BROKEN:
        print("[lavachicken] !!! %d part(s) built as stand-ins: %s" % (len(BROKEN), ", ".join(BROKEN)),
              file=sys.stderr)
    # the lead's light of the sky change: the crane's section keeps its light after the switch to "under"
    for r in rows:
        if r.change is not None:
            C.section_fill(C.shots[r.name], r.change)
    # the lead's sign: blank until rm16, then "Lava / Chicken" (he gave Gary a new name)
    C.write_sign(C.T[SIGN_FROM].frame_start)

    # 5. the dips to black (the encoder's), the end in black, then hide everybody outside their shots
    for name, kw in DIPS.items():
        st.dip(C.T[name].frame_start, **kw)
    st.dip(nar.frames - END_BLACK + 1, out=0, hold=END_BLACK, back=0)
    st.finish()

    # 6. this film's final quality (a measured study): 540x960 at 16 samples, upscaled to 1080x1920 at encode
    scene.render.resolution_x, scene.render.resolution_y = LC.FINAL_RES
    scene.cycles.samples = LC.FINAL_SAMPLES

    # 7. the captions: one word at a time; a word never stays on past ANY cut
    caps = nar.captions(cuts=[r.frame_start for r in rows[1:]])
    return {"film": film, "captions": caps, "narration": nar, "stage": st, "context": C}
