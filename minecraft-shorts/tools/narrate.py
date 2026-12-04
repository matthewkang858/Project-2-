#!/usr/bin/env python
"""The narrator: speak a film's NARRATION and measure when every word starts.

Runs in the TTS environment, NOT under Blender (bpy and the voice model cannot share an interpreter):

    TTS=/path/to/tts-venv/bin/python          # made by tools/setup_tts.sh (kokoro-onnx, faster-whisper, soundfile;
                                              #   a QUESTION LIFT also needs praat-parselmouth 0.4.7, pyworld 0.3.5
                                              #   and setuptools<81, which setup_tts.sh does not install yet: see
                                              #   LIFT_PACKAGES; a film without a lift never imports them)
    $TTS tools/narrate.py <film>              # films/<film>.py NARRATION -> narration/<film>.wav + <film>.json
    $TTS tools/narrate.py <film> --check      # exit 0 if narration/<film>.json is current for the film's text, else 1
    $TTS tools/narrate.py <film> --phonemes   # print how the voice will pronounce every sentence (nothing written)
    $TTS tools/narrate.py <film> --voice bm_george [--speed 1.1] [--tape-speed 1.35]
                                              # a LISTENING copy in another voice: out/test/narrate_<film>_<voice>.wav
                                              #   (+ .json; _x<speed>, _t<tape speed> in the name); narration/ always
                                              #   follows the film's own NARRATION. --tape-speed 1.0 turns a film's off
    $TTS tools/narrate.py <film> --lift-line ID=ST[:WORD]
                                              # a LISTENING copy with a QUESTION LIFT of ST semitones (0 .. 7) on the
                                              #   line with that id (or index), rising from its last word or from WORD:
                                              #   out/test/narrate_<film>_<voice>_lift<ID><ST>.wav (+ .json; repeatable).
                                              #   A film's own lifts are its lines' "lift" keys (engine/narration.py)
    $TTS tools/narrate.py --voices [names] [--tape-speed K]
                                              # pace of each voice: words per second, words that fit in 60 s (with
                                              #   K: played K times faster, as a film with that "tape_speed" has it)
    $TTS tools/narrate.py --selftest [--voice V] [--tape-speed K]
                                              # timing accuracy on 44 film-like sentences, on the path a film takes
                                              #   (resumable: run it again until it prints the report; it stops
                                              #   starting work after 230 s; about six runs on a busy machine). With
                                              #   K: on the FAST voice, against the recogniser and the sound of the
                                              #   fast audio (out/test/narrate_selftest_<V>_t<K>_report.json)
    $TTS tools/narrate_tape.py verify         # the tape-speed resampler against ffmpeg and the approved sample;
                                              #   narrate_tape.py speak / encode / hear / sync: a film's text as a
                                              #   scratch film in that voice, through render.py and narration_sync
    $TTS tools/narrate.py --paragraph-check [--voice V] [--tape-speed K]
                                              # sentence-by-sentence synthesis against whole-paragraph synthesis
    $TTS tools/narrate.py [<film>] --hear FILE     # recognise the words in any audio / video file; with a film,
                                                   #   locate its script words (independent of narration/*.json);
                                                   #   writes out/test/narrate_heard_<name>.json
    $TTS tools/narrate.py --make-timed-model  # once per machine: write kokoro-v1.0.timed.onnx (needs `pip install onnx`)
  options: --threads N (default 2: what the committed narrations were made with), --recogniser-only (time the
  words WITHOUT the voice model's durations: several frames less exact; without this flag a missing
  kokoro-v1.0.timed.onnx stops the narrator with exit code 1).

The spec is the `NARRATION = {...}` literal of the film module (format: engine/narration.py); it is read with ast,
the film is never imported. Model files are looked for in $MC_TTS_MODELS (default: the session scratchpad, see
MODELS below); tools/setup_tts.sh creates the environment and downloads them.

What it does, in this order
  1. Every sentence is synthesised ON ITS OWN (the lines of a PHRASE: in one call, then cut apart, below)
     (Kokoro 82M through kokoro-onnx; deterministic: the same sentence,
     voice and speed give the same samples, so changing a pause changes no word; with another --threads value
     0.2 % of the 16-bit samples differ by one step and every word time stays the same). Its leading and trailing
     silence is cut by energy to a fixed margin (20 ms before the first sound, 50 ms after the last, the release
     of a final stop consonant included: sentence_end) with short fades, and the sentences are levelled to one
     speech level.
     TAPE SPEED ("tape_speed": k in the spec, 1.0 = off; engine/narration.py). The sentence as spoken is what its
     words are timed on (step 4, unchanged: model durations, energy, recogniser). Then the whole take is PLAYED k
     times faster with its pitch rising by k, like a tape run fast: the samples taken as recorded at 24 kHz * k and
     resampled to 48 kHz (tape_speed_up: an exact polyphase Kaiser-windowed sinc; tools/narrate_tape.py verify
     compares it with ffmpeg's asetrate+aresample, the tape of the sample the client approved, which ffmpeg's
     loudnorm then levelled: the narrator's own levelling and limiter do that here), cut with the same
     margins and fades, and every time of the sentence (word starts and ends, first and last sound, silences,
     the recogniser's second opinion) is divided by k (to_clip). Levelling, loudness, limiter and layout (steps
     1-3) then work on the fast clips exactly as on any others; pauses, lead and tail are seconds of FILM time and
     are not divided. Such a narration's wav is 48 kHz (TAPE_SR, the mp4's rate: played x1.35, Kokoro's band
     reaches 16.2 kHz) and its json says "tape_speed" and "sample_rate". Without the key nothing of this runs:
     the wav, the words and the hash of every narration spoken before are bit for bit what they were.
     QUESTION LIFT ("lift": semitones on a line, 0 = off, up to 7; "lift_from": a word; engine/narration.py, where
     WRITING FOR THE VOICE says when to use it). Kokoro gives a "?" NO rising pitch (MEASURED below: am_adam ends
     every question low, a declarative one exactly as its "." take), so a line that must sound like a question is
     lifted, on the take AS SPOKEN, before the tape (which then raises the rise like everything else), and only its
     pitch changes. lift_plan: the rise starts at the TOP of the accent of the last word (or of "lift_from"), its
     highest modal F0 (Praat, cross-correlation), where the voice's own contour has no slope to break, and runs to
     the end of voicing (the last frame pitched by a second pass with a 40 Hz floor: the creak counts). lift_target:
     the F0 glides up by `lift` semitones in the shape of the voice's own terminal rises TIME-NORMALISED TO THE
     SPAN (LIFT_SHAPE: their median shape from the low to the end of voicing, top at 60 % of the span, then held: a
     continuation rise falls back there, a question keeps its top). Not their speed: the voice reaches 90 % of its
     rise in 50-65 ms as spoken whatever its span (10 of 12; spans 80-190 ms, the longer ones hold longer), the lift
     over b23's 282 ms span in about 140 ms (100 ms delivered), a slower, rising-to-the-end glide.
     lift_pitch: the WORLD vocoder (pyworld: Harvest, CheapTrick, D4C) resynthesises that span alone, the spectral
     envelope (the timbre, the words) and the aperiodicity kept and the F0 replaced by the smooth glide. The creak
     there is VOICED (a question does not end in fry): its aperiodicity becomes the modal frames' profile with more
     noise above 0.8-2 kHz and its pulse-to-pulse level jitter is smoothed over 10 ms, which brings its harmonicity
     and band periodicity near the voice's own (MEASURED). The span is aligned to the take's glottal pulses (the lag
     within half a period that matches the two periods before the rise start), crossfaded in over the one period
     before the rise start and out over 15 ms after the end of voicing; every other sample of the take is its own
     and none is added or removed. The words are TIMED on the take as the voice spoke it, the sentence is LEVELLED
     by it, and the film's gain and limiter ceiling are set on the takes without their lifts (the lifted clip gets
     exactly the gain and ceiling its plain take got): a lift moves no word, no duration, no frame, no sample of
     another sentence. The json's sentence says what was done ("lift": rise start, end of voicing, Hz as delivered,
     "vocoded": the span and its crossfades, "edited": where the delivered samples differ from the unlifted ones
     at all, about 3 ms wider at each end because the tape's resampler spreads the edit, by less than one 16-bit
     step beyond 0.3 ms of it; b23: vocoded 47.6742-47.9000 s, edited 47.6712-47.9030 s, the wav differs over
     47.6739-47.8998 s). Deterministic (WORLD reseeds its noise;
     the same take and lift give the same samples in any process). pyworld and praat-parselmouth are imported only
     for a lifted line (LIFT_PACKAGES).
     PHRASES ("phrase": one name on CONSECUTIVE lines; engine/narration.py). Said alone, a short line is a whole
     utterance: a cold start and a final fall. Lava Chicken's "Wheat." alone glided /eɪ/ -> /iː/ and every recogniser
     heard "Wait", whatever its spelling, punctuation or speed; inside its passage the same voice says "wheat"
     (MEASURED, PHRASES below). So the lines of a phrase are spoken in ONE call of the voice (phrase_takes: their
     spoken texts joined with spaces, phonemised as one text, at the phrase's one speed; each line must keep as many
     phoneme words as it has alone, which is checked) and cut back into their lines in the MIDDLE of the voice's own
     silence between them (phrase_gap: the longest run of 10 ms frames, 5 ms hop, all more than 40 dB under the
     call's loudest frame and at least 15 ms long, that overlaps the model's join of the two lines widened by 60 ms,
     the voice's sound leading its token edges by 50-80 ms; else the same at -35, then -30 dB; with none the phrase
     is refused: the voice runs those lines together, end the first with a full stop). A line keeps its phoneme
     words, the space token before them (a word's onset sounds there) and 0.3 s of digital silence around them
     (PHRASE_PAD), and from there it is ONE SENTENCE like any other: trimmed, played at the tape speed, timed by the
     model on its own kept tokens, levelled on its own, laid out with its own pause or start. The call is spoken
     once; deterministic like every take. A line without "phrase" is spoken alone exactly as before, sample for sample.
     STRETCH ("stretch": {word of the line: factor 0.5 .. 3}). The voice model speaks that word `factor` times
     slower: the duration predictor's frames of the word's phonemes (stress marks included, its punctuation not)
     become Round(pred / speed * factor) INSIDE the network (Engines.durctl: the timed model with a dur_scale input,
     built in memory from it, never written; needs the onnx package), and pitch, energy and the decoder run on that
     alignment, so the longer word is the voice's own word, not a time-stretch of the samples. With every factor 1
     the durctl model gives the timed model's audio bit for bit (MEASURED, PHRASES below). A stretched line outside a
     phrase is spoken alone from its own phonemes on the durctl model.
     SETTLE ("settle": True on a line of a phrase that another line of it follows; engine/narration.py). Inside its
     call a line does not END as a line said alone does: the voice is already on its way to the next one. Where the
     voice leaves only 50-80 ms between them, the middle of that silence holds the next line's first click (its
     onset, under the -40 dB of phrase_gap), and the line's last voiced sound can step up to the next line's pitch
     (a pitch RESET: Lava Chicken's "farm." fell into creak, 68-70 Hz as spoken, and its m jumped to 120-125 Hz for
     40 ms, about 14 dB under the vowel, before "Technically"; the "farm." before "Wheat." the same, 23 dB under;
     every in-context take has it and a longer pause inside the call does not remove it: MEASURED, PHRASES). A settled
     line ends where its OWN sound ends (phrase_cut): SETTLE_GUARD after the first quiet frame of the silence after
     it (that frame's end), faded out over its last SETTLE_FADE (raised cosine); a reset on its last voiced sound
     (settle_plan: a frame SETTLE_JUMP semitones over the voice's median in the SETTLE_REF before it, the voice staying
     up to the silence) is re-pitched by lift_pitch with no lift: the F0 HELD at that median from the last frame
     before the reset to the cut (the WORLD vocoder; the spectral envelope and the aperiodicity are the voice's own,
     analysed at its own F0; aligned to the glottal pulses and crossfaded over one period). Its start, its words'
     onsets and every other line of the call are cut exactly as without it; the json's sentence says what was done
     ("phrase": "settle": end, fade, reset: from, jump, hold_hz, jump_hz, edited, seconds of the call as spoken).
     pyworld and praat-parselmouth are imported only for a settled line with a reset (LIFT_PACKAGES).
     GAIN ("gain": dB, -6 .. +6 on any line; engine/narration.py). The line is levelled that much ABOVE the common
     speech level (on top of the move of at most LEVEL_RANGE that levelling gives it) and held under the film's
     ceiling by its own SLOW gain before the limiter (deliver_line: limit() with LINE_HOLD, a level contour over
     about 80 ms instead of the limiter's dip of about two pitch periods): where the line has headroom (its soft
     syllables) it comes up by `gain`, where its peaks already reach the ceiling it stays as loud as before, and the
     film's limiter finds nothing to take off it. For a line the voice says softer with one strong syllable: Lava
     Chicken's tag "Technically." in its phrase (its low glottal pulses peak 18.4 dB over its speech level, other
     lines 15.7-15.8; levelled +3.66 dB the limiter took 3.09 dB off its stressed syllable and its unstressed tail
     stayed soft). The json's sentence has "gain" (db, level_gain_db, held_db) and the loudness report "line_gain";
     max_gain_reduction_db stays the film limiter's own.
     CONTEXT ("context": True on a line of a phrase; engine/narration.py). A line that is SPOKEN in its phrase's call
     like any line of it (its text joined in, its own "stretch" and "stress") and NEVER laid out: no sentence, no words,
     no captions, no samples. normalise() keeps such lines apart from the spec's "lines" (its "context" list, each with
     "at": the laid-out line it is spoken before); phrase_takes() puts them back where they were written (spoken_lines),
     speaks and cuts the call exactly as if they were ordinary lines, and drops their pieces. Every other step sees only
     the laid-out lines. What it is for: a call is not causal (ANY change of its text re-rolls every sample of it from
     the first: PHRASES below), so (1) a committed call whose LAST lines are re-written keeps its text by keeping the
     old lines as context: the lines before them keep every sample; (2) new lines spoken after the passage they follow,
     as context, continue it instead of starting cold. Lava Chicken's opening (take 8) does both: MEASURED below.
     Without the key nothing of this runs.
     STRESS ("stress": {word of the line: "primary" | "secondary"}; engine/narration.py). The FIRST stress mark of that
     word's phoneme word in the phonemes the voice is given becomes ˈ (primary) or ˌ (secondary): one character for
     one, so the call keeps its tokens, its phoneme words and every stretch position (restress; call_phonemes applies
     it to a phrase's call, a line alone with a stress is spoken from its own phonemes as a stretched line is). The
     phonemiser decides a word's stress by its own rules: after "born" it gives "under" only ˌ, and am_adam accents
     the word with ˈ ("I was BORN under the farm"); neither the text, the punctuation, capitals nor a respelling move
     it. A word whose phonemes carry no mark is refused (NarrationError); --phonemes prints the call as the voice gets
     it. Without the key nothing of this runs.
  2. Loudness: one gain for the whole film to -19 LUFS integrated for the MONO wav (ITU-R BS.1770 as measured by
     ffmpeg's ebur128), then a look-ahead limiter keeps its true peak under -2 dBTP. The film carries it as dual
     mono at full level (engine.post.mux_audio), which measures 3.01 LU more: the delivered mp4 is at -16 LUFS,
     true peak under -1.5 dBTP. Gain and limiter work per sentence, so they do not depend on the pauses either.
     GIVEN LEVELS (the spec's "levels": {speech_db, gain_db, ceiling_db}): the sentences' common speech level, the
     film's gain and the limiter's ceiling are these floats, not measured (one pass, nothing moved): copied from a
     committed take, they let its first lines be spoken again while every other sentence keeps its samples (the
     median of the sentences, which the gain follows, would move with the new lines).
  3. The sentences are laid out: `lead` seconds of silence, then each sentence, its first sound exactly `pause`
     seconds after the last sound of the one before, then `tail`; the file is padded to a whole number of frames.
     A line with a "start" has its first sound exactly at that film time instead (the pause before it is what is
     left, at least 0.05 s; the json's "pause_after" says what it is).
  4. Word timing, per sentence, ON THE CLIP AS THE VOICE SPOKE IT (time_clip), never on the levelled and limited
     clip of step 2: silence is judged against the loudest frame, the voice murmurs in its pauses 41-48 dB under
     it, and once a limiter has lowered the peaks that murmur counts as sound (the first version did this: words
     after a pause were put up to 210 ms early, captions 4 to 6 frames). Three sources, each checking the others:
       model       the voice model's OWN phoneme durations. kokoro-v1.0.timed.onnx is the same network with its
                   duration predictor exposed as a second output (--make-timed-model; the audio is bit-identical),
                   so every phoneme has its span and nothing has to be recognised. A word starts 25 ms before
                   the gap before its first phoneme (measured: that is where its sound begins; MODEL_LEAD).
       energy      measured on the samples: the first and the last sound of the sentence, and every silence of
                   140 ms or more inside it. The word after a pause starts where the sound comes back, IF it is
                   clearly audible (28 dB under the loudest frame) within 60 ms; if not, a murmur or a breath came
                   first and the word starts where the model says, between the two (word_onset).
       recogniser  the second opinion (faster-whisper small.en): the SCRIPT's words force-aligned to the audio by
                   the recogniser's cross-attention; where that gives a word no time, its free transcript aligned
                   to the script by letters (it mishears: 'Crammys' -> 'cram is'). Every word's recogniser start
                   is stored beside the final one ("second"); with --recogniser-only it is the timing. Measured
                   (--selftest): inside running speech the recogniser hears a word start early, while the word
                   before is still sounding; the model does not.
     A word no source can place is spread between its neighbours by syllables and listed as ESTIMATED.
  5. A check on the DELIVERED samples (check_onsets): wherever the finished wav is clearly audible again after
     100 ms of quiet, a word of the json must start there. Printed for every narration, stored as "onset_check";
     a word more than two frames off is listed under CHECK. tools.narration_sync repeats it on the encoded mp4.
  6. narration/<film>.json: sentences (text, start, end), words (script text, caption, start, end, sentence,
     source), voice, speed, tape speed, sample rate, duration, loudness, the words guarded against a murmur, the
     onset check and the hash of the spec (engine.narration.spec_hash). (A json written before tape speeds has no
     "tape_speed": engine.narration reads it as 1.0, so JSON_VERSION did not change and no narration went stale.)
  It also prints the film's length against one minute, and a CHECK line with the phonemes of every sentence that
  holds a number, an abbreviation or capitals the phonemiser reads by rules of its own (engine.narration.spoken_risks).

MEASURED (--selftest, am_michael, 44 sentences of the six films' kind, 384 words, spoken as four films of eleven
sentences through the same functions a film goes through; out/test/narrate_selftest_*_report.json)
  * no word had to be estimated; the voice paused 21 times inside a sentence, every time at punctuation. 20 times
    the word after the pause was put on the measured return of the sound, once ('and', after a 100 ms murmur) on
    the model's time
  * THE DELIVERED AUDIO, no word time involved: in the four finished wavs the voice is clearly audible again after
    a silence 65 times, and each time a word of the json starts 0 to 40 ms before that point (median 5 ms): 65 of
    65 within one frame. (The first version, timed on the limited clips, had 4 of 16 such words 165-210 ms early
    on a 75 s probe. The same probe now: 38 of 38 within 45 ms.)
  * timed on the limited delivery clip instead of the spoken one (which films never do), one word of 384 would
    move, by 30 ms: word_onset() alone holds too. At the first version's loudness (up to 14 dB of limiting) 10
    of 569 words move, by 60 ms at most, where they moved by up to 210 ms.
  * the model's phoneme timing against the measured sound after those pauses: median 10 ms, 19 of 20 within a
    frame, 50 ms at most; at the start of a sentence its first phoneme is 45 ms (median) after the first sound,
    which is why the first word starts on the sound
  * the recogniser against the final timing: after pauses the same word on the same onset 20 of 20; inside speech
    median 40 ms apart, 52 % within one frame, 74 % within two, and EARLY on average (-45 ms)
  * the recogniser against ground truth (sentences assembled from pieces whose starts are known to the sample):
    110 ms median error where the pieces butt (8 % within a frame), and 9 of 35 pauses of 250 ms given to the wrong
    word. That is why the recogniser is only the second opinion, and why --recogniser-only must be asked for.
  * cutting the audio at a word's start where the two timings differ by over 100 ms (16 of 65 such words): at the
    final timing the audio before the cut ends with the whole word before in 15 of 16 and both sides are intact in
    13 of 16; at the recogniser's start in 8 and 4 of 16
  * the recogniser run freely over each whole film, against the final timing: median 30 ms, 59 % within one frame,
    82 % within two; its transcript missed or misspelt 13 of 384 words (Crammys, redstoner, Herobrine, trapdoors,
    grown-ups heard as two words; gym, ender not heard): nothing of it is used for the timing of a film
  * loudness of the four films: -19.0 LUFS mono, true peak -2.1 dBTP; the limiter took 3.7 to 8.7 dB off the
    highest peak and more than 3 dB off 0.2 to 4.4 % of the samples (at -16 LUFS mono it was up to 14 dB and 14-27 %)
  * one sentence edited, a pause opened and the lead changed in a film of eleven: no word of the ten other
    sentences moves inside its sentence (0.0000 s); the timing does not depend on the film's gain or limiter
MEASURED AT TAPE SPEED 1.35 (the client's narrator: am_adam, "tape_speed": 1.35; --selftest --voice am_adam
  --tape-speed 1.35, the same 44 sentences as four films, everything heard and measured on the FAST audio;
  out/test/narrate_selftest_am_adam_t1.35_report.json. Frames at 24 fps.)
  * the resampler (tools/narrate_tape.py verify) against ffmpeg's asetrate+aresample on the approved sample's
    SOURCE (am_adam at 1.0): the same number of samples (387,840), lag 0, correlation 0.999996 (difference -51 dB),
    the same energy in every band to 0.00 dB below 13 kHz and to 0.9 dB up to 16 kHz, where the band is at -42 dB;
    above 16.2 kHz ffmpeg's default filter leaves images at -53 dB, this one -130 dB. Clicks put at known instants
    come out at t / 1.35 within 0.8 us; output lengths equal ffmpeg's for k = 1.2, 1.35, 1.6
  * against the APPROVED FILE itself: the same length, lag 0, but whole-file correlation 0.9945, because that file
    was also levelled by ffmpeg's dynamic loudnorm (I=-16:TP=-1.5:LRA=11; verify rebuilds it from its source with
    asetrate+aresample+loudnorm and gets the same file, sha1 for sha1): a gain that moves -1.0 to +2.2 dB from one
    50 ms window to the next, each window correlating 0.99998 (median). The narrator's tape followed by the same
    loudnorm matches the approved file to 0.999995 (difference -50 dB, gain within 0.01 dB in every window). So
    voice, pitch and tempo are the approved ones; the loudness shaping is the narrator's own (sentence levelling,
    -16 LUFS programme, limiter: loudnorm's own targets were -16 LUFS and -1.5 dBTP too)
  * no word estimated, none guarded; the voice paused 13 times inside a sentence, every time at punctuation, and
    all 13 words after a pause start on the measured return of the sound (model against it: median 3.7 ms, 33 ms
    at most, 13 of 13 within a frame)
  * THE DELIVERED AUDIO: in the four fast films the voice is clearly audible again after a silence 57 times, each
    time 4.6 ms before to 11.9 ms after the json's start of the word (median 1.9 ms = 0.06 frames, worst 0.29
    frames); the first sound measured on the fast clip itself: median 0.00 frames, worst 0.12 (5 ms). (At 1.0 the
    two measurements share one 5 ms grid and never disagree the other way; at 1.35 the grids differ by the tape.)
  * the recogniser on the FAST audio against the final timing: all words median 0.53 frames (22 ms), worst 3.82,
    71 % within one frame, 89 % within two; inside speech median 0.64, worst 3.82, early on average (-0.52 frames);
    after pauses median 0.09, worst 2.49. The worst are the recogniser's own early starts inside speech: the same
    recogniser on the voice as SPOKEN (times / 1.35) gives median 0.49 frames, worst 3.91, 71 % and 90 %, and the cut
    test sides with the model (cut at its starts, 10 of 16 sentences keep both words whole; at the recogniser's 1).
    So it does NOT time the fast, high voice worse. It misses or misspells 13 of 384 words of its free transcript on
    the fast voice against 10 as spoken ('twelve', 'ender' not heard, 'trapdoors' split): under 1 % more. Over each
    whole fast film: median 0.43 frames, 91 % within two. The Hello at x1.35: all 161 words heard as written but
    'grownups' (heard 'grown -ups'); one CHECK ('twice.', recogniser +137 ms): on the samples the t of 'twice'
    starts 20 ms after the json, the recogniser had put it on the vowel
  * loudness: -19.0 LUFS, true peak -2.4 dBTP; the limiter took only 1.2 to 2.3 dB (am_michael: 3.7 to 8.7)
MEASURED, THE QUESTION LIFT (tools/narrate_lift.py reference / methods / measure; out/test/narrate_lift_reference.json,
  narrate_lift_methods.json, hello_question_table.json. F0 by Praat on the take as spoken; semitones are the same
  played x1.35)
  * NO QUESTION RISES BY ITSELF: 62 takes of 31 questions in am_adam (yes/no, echo, tag, one word: "Did the player have
    blue eyes?", "The player had blue eyes?", "Blue eyes?", "Really?", "Can you hear me?"; speed 0.9 and 1.0) all END
    LOW: the end of the last word's modal voice 2.8 st under the word before (median), after an accent of +2.1 st,
    often in creak; 43 takes of four questions in 11 other voices (am_michael, am_puck, bm_george, af_heart ...) the
    same; the vocabulary's intonation arrows (↗ ↘ →) given as phonemes change nothing (8 of 8).
  * THE VOICE'S OWN RISES, the target: am_adam does rise before a comma. 12 clean terminal rises in the six films'
    scripts ("In this town," x4, "performs,", "eleven,", "anvil," ...): +3.7 st median (1.8 to 5.2), to 90 % in 60 ms
    as spoken (53 st/s; 71 delivered), the top in MODAL voice (harmonics-to-noise 13.2 dB against 8.9 for the word),
    held, reached at 60 % of the time to the end of voicing (LIFT_SHAPE), then falling back to half by its end.
  * THE METHODS on The Hello's b23 at 0.9, lift 3.5 (from "eyes": a span of 282 ms as spoken, creak from 120 ms in;
    the same from "blue"): PSOLA (Praat overlap-add) changes nothing where it finds no glottal pulses: the creak
    stays (68 % of the span voiced, harmonicity 1.1 dB there); given the creak's own pulses it jumps octaves (10.3 st
    off) and roughens the modal part (3.6 dB). WORLD with only the F0 replaced voices it all (100 %, F0 within
    0.10 st) but too strictly: band periodicity of the creak part 0.80 / 0.63 / 0.33 at 1-2.5 / 2.5-6 / 6-10 kHz,
    the voice's own speech 0.16 / 0.11 / 0.00 (median) and 0.37 / 0.23 / 0.14 (75th percentile): buzz. The noise
    added to the aperiodicity is what cures it (0.38 / 0.24 / 0.03); WORLD as lift_pitch does it (that noise and the
    10 ms smoothing): 100 % voiced, F0 within 0.14 st of the glide (median -0.05), 167.5 Hz at the end (168.0
    wanted), harmonicity 8.5 dB in the creak part (the take's 2.7), band periodicity 0.44 / 0.31 / 0.02; against the
    voice's STEADY frames in narration/hello.wav its harmonic / inter-harmonic ratio sits at their 27th to 72nd
    percentile in every band (the reviewer's buzz probe); no frame of spectral flux over the take's own 99th
    percentile (7.3 dB), the flux at its edges the take's own (4.9 against 5.1 dB at the start, 4.6 against 6.1 at
    the creak's onset, 7.2 against 6.1 at the end), no click (second difference at most 0.25 of the take's own 99.9th
    percentile), third-octave levels above 1 kHz within 0.7 dB of the take (the timbre; below 1 kHz the harmonics
    move with the pitch), the span's level -0.1 dB. Every sample of the take up to one period (7.3 ms) before the
    rise start is its own; over that period the crossfade differs from the take by -15 dB (correlation 0.985; from
    "blue" -10 dB, 0.962); after the LIFT_TAIL every sample is its own again. PSOLA then WORLD (a hybrid) was no
    better and adds a join. The first version also laid the voice's frame-to-frame F0 movement on the glide: its
    one-sided windows at the creak (residuals of -22 to -50 cents on the falling contour) and its pool repeated from
    the start put a step of 0.40 st (2.5 ms, delivered) at the creak's onset and the same dip every 89 ms in the
    held top; without it the largest step in excess of the glide is 0.06 st per 2.5 ms on eyes3p5 (0.06 to 0.09 on
    the eyes and blue5p2 candidates, 0.18 on one frame of blue3p5) and the held top stays within -0.12 .. +0.07 st of
    it on eyes3p5 (down to -0.20 / -0.24 st for one or two frames of eyes2 / blue3p5; Praat, 2.5 ms, on the delivered
    candidates; the reviewer's probe). That movement, measured without the bias (full windows only), is 2 cents
    (std) around a local quadratic and moves no band periodicity by more than 0.03 or harmonicity by more than 0.5
    dB: it was dropped. (The first version's 0.22 at 2.5-6 kHz, against 0.31 now, came from its jumps.)
  * THE WHOLE HELLO with b23 lifted 3.5 (--lift-line b23=3.5) against narration/hello.json: 1220 frames, all 164 word
    times, sentence times, the recogniser's second opinions, captions, gain, limiter ceiling and onset check
    identical; 10,813 of its 2,440,000 samples differ, between 47.6739 and 47.8998 s, inside the json's "edited"
    (47.6712-47.9030). Deterministic in every process.
  * The recogniser is a WEAK proxy for "heard as a question": its punctuation depends on the decoding and on how the
    audio is brought to 16 kHz. On the six candidates (beam 5; hear()'s 48 -> 24 -> 16 kHz, an FFT resampler and
    ffmpeg's): "eyes?" only for lift 5 and only on two of the three paths; "Wait." becomes "Wait," on one to two
    paths for most lifted candidates, and on all three for the committed film's own unlifted ending. Every word is
    heard on every path. Decide a lift by listening.
MEASURED, PHRASES (Lava Chicken's opening, take 7, Dec 4: b01 .. b03b one phrase at speed 0.85, "Wheat" and "under"
stretched 1.3; films/lavachicken.py's voice paragraph has the whole audit; Whisper small.en / medium.en / large-v3)
  * "Wheat." said ALONE was heard "Wait" in about 40 variants of the line alone (spellings, phoneme strings, stress,
    speeds 0.85-1.1, punctuation, scaled phoneme durations, a Praat stretch of the vowel): the script word scored
    -10 .. -14 against "Wait" (log P). The same word spoken inside its passage and cut out: +6.7 / +8.2 / +10.0 in the
    film's opening, +2.0 .. +5.8 cut out alone; the vowel's F1 at 25 % of its voicing 421 Hz delivered (alone: 640, an
    /eɪ/ onset). The stretch adds about 2 to those scores (in the call at speed 0.85 without it: +4.3 .. +4.8 small.en).
  * the opening spoken by narrate() from the film's spec is the lab's candidate bit for bit (the lab's own cut and its
    durctl model written to a file: 0 of 2,622,000 samples differ); with "start" and the given "levels" every sample
    from the first line after the phrase to the end is the committed take's.
  * silences between the lines of the call at -40 dB: 50-405 ms as spoken. A line WITHOUT its full stop runs into the
    next one (no run under -30 dB), and a call that ENDS on a short line loses its last consonant ("A barn" heard
    "A bah"): end every line of a phrase as written, and do not end a phrase on a one-word line.
  * in its passage the voice says a tag line softer: "Technically." 2.5 dB under the sentence before it in rms after
    levelling (+3.7 dB; take 6, said alone: 0.4 dB).
  * ANY duration change inside a call (a stretch, a longer pause token, even the last "." twice as long) changes EVERY
    sample of the call, from its first one (the difference is as large as the signal: the decoder's excitation is
    drawn for the whole length), so it is a new take of every line to be measured again, never a local edit. The
    pitch reset at the end of "farm." survives a pause 2, 3 or 4 x longer inside the call (68 -> 120-125 Hz each
    time), and a "." 3 x longer fills the gap after "barn." with breath at -47 .. -50 dBFS (take 5's "barns").
  * SETTLE (the polished take 7): "A barn." ends 5 ms into the voice's silence instead of its middle; the next "A"'s
    click (3.486-3.490 s of the call, -38 dB under its loudest frame) is out and nothing else of it changed (1113
    samples). barn-vs-bar in context and alone within 0.4 of take 7 for small.en, medium.en and large-v3 (voice, the
    film's music, a phone band), except small.en, the line alone under the music 6 dB louder: -1.2 -> -2.4 ("A bar."
    as for take 7 in the verifiers' mix; a 25 ms fade reaching into the n: -3.8). The reset on b03a's m held at
    70.2 Hz: delivered F0 99 -> 93 Hz to the end (take 7: then 167-156 Hz); Whisper's farm scores within 0.7 of
    take 7; the LM-free wav2vec2 letters hear less of an m (farm-vs-far under the music 9.7 -> 6.0; settled WITHOUT
    the re-pitch: take 7's to the decimal; a hold 1.3 x higher 8.8), so a line is settled only where its reset is
    loud (b03a: 14 dB under its vowel; b01: 23 dB, left alone).
  * GAIN (the polished take 7): "Technically." +3 dB held by LINE_HOLD: the film limiter's largest cut 3.09 -> 0.00
    dB on it (2.11 in the film: take 6's), its stressed syllable as before (-14 dBFS in 20 ms frames), its tail +3 dB,
    the word -20.6 -> -19.9 dBFS (take 6 -18.5); a phase rotation of the line would not do it (its peaks are peaks
    of the Hilbert envelope: 0.25 dB at the best angle); a 12-60 ms limiter window moves the word 0.3 dB at most. The
    LM-free letter recogniser: TECHNICALLY vs TECHNICAL +0.2 -> +3.7 with the music 6 dB louder, +9.6 -> +11.3 on a
    phone band, its greedy decode TECHNICALLY there (was "INTECHNICALLY"); Whisper as before.

MEASURED, CONTEXT AND STRESS (Lava Chicken's take 8, Dec 4: the client changed b03a "Okay, under the farm." to "Okay,
I was born under the farm."; films/lavachicken.py's voice paragraph has the audit; voicelab line2: the labs, two
judges and the lead, all by proxies: nobody here can listen)
  * opt-in: The Hello re-spoken through this narrator into out/test is narration/hello.wav sample for sample (words,
    sentences and spec hash identical); Lava Chicken's DELIVERED take-7 spec (no context, no stress) re-spoken gives the
    delivered wav (sha1 7b9e37ee...) and its json's words and sentences; every film's --check is current.
  * the approved call kept: with take 7's last two lines as ONE context line ("Okay, under the farm. Technically.",
    its stretch on "under") the call is take 7's text, and b01 .. b02c are its samples bit for bit (the wav differs
    from take 7's only from 5.4831 s, after b02c's end at 5.0708). As two context lines the call would be the same
    text and the same cut; one line is simply the shorter spec.
  * the new call: the whole approved passage as ONE context line, then b03a and b03b. As four context lines the cut
    failed: in that call the voice runs "A barn. A farmer" together (no 15 ms under -30 dB: phrase_gap refuses), in
    one context line no cut is needed there. The voice leaves 40 ms before "Okay" and 100 ms before "Technically" in
    the call; "Okay" starts at 166.5 Hz (take 7 176.9) and "Technically" 11.8 semitones over the end of "farm" (take 7
    +10.9); the same pair spoken without the context: 470 ms of silence, "Okay" from 199 Hz, "Technically" +14.5 st.
  * stress: "bˈɔːɹn ˌʌndɚ" -> "bˌɔːɹn ˈʌndɚ" (and "under" stretched 1.8; at speed 0.85 its tokens are one frame each,
    1.3 and 1.5 round to the same two frames, an md5-identical take): "under" 259 ms (born 185), 0.8 semitones under
    "born" (unstressed: 204 ms, 3-4 st under it); Whisper under-vs-on +8.5 median over 52 recogniser / condition
    pairs (unstressed takes +7.5 / +7.7), sampled decodes heard "on" 3 times in 432 (10 and 4 for the unstressed).

PACE (--voices, speed 1.0; words per second while speaking / with the default 0.35 s pauses / words that fit in 60 s
  with lead 0.3 and tail 1.0, on 12 SHORT sentences of 95 mostly one-syllable words: an upper bound):
    am_michael 3.69 / 3.21 / 188    am_fenrir 4.31 / 3.67 / 215    am_puck  4.32 / 3.68 / 215
    bm_george  3.12 / 2.77 / 162    bm_fable  2.96 / 2.64 / 155    af_heart 4.11 / 3.52 / 206
    am_adam    4.11 / 3.52 / 206 (pitch 128 Hz)
  with --tape-speed 1.35:  am_adam 5.55 / 4.53 / 265 (pitch 169 Hz)    am_michael 4.99 / 4.15 / 243
  am_adam x1.35 on film text: 4.83 words/s while speaking on the 44 test sentences (4.11 with 0.35 s pauses: 241 words
  in a minute), 4.8 to 5.2 on the six films' scripts, which run 48.0 to 49.3 s (64 to 66 s with am_michael): with
  their own pauses ONE MINUTE HOLDS 200 TO 210 WORDS (engine/narration.py, WRITING FOR THE VOICE).
  Film text is slower. am_michael on the 44 test sentences (8.7 words, 12 syllables a sentence): 3.2 words/s
  while speaking, 2.8-3.0 with the pauses; on a one-minute script of 165 words in 19 sentences with three opened
  pauses: 61.9 s (2.72 words/s); on a reviewer's script of 185 words in 22 sentences with numbers: 75.0 s (2.51).
  PLAN A ONE-MINUTE FILM AT 140 TO 165 WORDS for am_michael at 1.0, AT 200 TO 210 WORDS for am_adam with "tape_speed":
  1.35 (above); narrate.py prints the length and, over 62 s, how many words to cut, under 55 s how many to add.
  The voice's own pause between two sentences of a paragraph is 0.38-0.54 s (--paragraph-check); the default is 0.35.
  am_adam's: 0.23-0.59 s as spoken, 0.17-0.43 s played x1.35 (--paragraph-check --voice am_adam --tape-speed 1.35;
  its pitch 162-171 Hz, its pace 4.8-7.1 words/s sentence by sentence). A film's pauses are NOT played fast.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import numpy as np                                                  # noqa: E402

from engine import narration as N                                   # noqa: E402  (pure Python: no bpy)

MODELS = os.environ.get(
    "MC_TTS_MODELS", "/tmp/claude-0/-home-user-Project-2-/be90bb9d-3fc7-572c-941a-ff79c8b6ef48/scratchpad/tts_models")
KOKORO_ONNX, KOKORO_TIMED, KOKORO_VOICES, WHISPER = "kokoro-v1.0.onnx", "kokoro-v1.0.timed.onnx", "voices-v1.0.bin", "small.en"
OUT_TEST = os.path.join(ROOT, "out", "test")

SR = 24000                    # Kokoro's sample rate, kept for the delivery wav (the encoder resamples to 48 kHz)
PRE, POST = 0.020, 0.050      # margin kept before the first / after the last sound of a sentence (seconds)
FADE_IN, FADE_OUT = 0.008, 0.030
SILENCE_DB = -40.0            # a 10 ms frame is sound when its RMS is within this of the clip's loudest frame
MIN_RUN, MIN_GAP = 0.025, 0.030   # shorter sounds are blips, shorter gaps belong to the sound around them
TAIL_RUN, TAIL_REACH = 0.010, 0.150   # ... except at the END of a sentence: a sound of 10 ms or more within 150 ms
                              #   of the last one is kept. It is the release of a final stop after a long closure
                              #   (measured: the d of 'emerald.' 60 ms after the vowel at -27 dB, the t of 'want?'
                              #   85 ms after at -36 dB, the t of "didn't." 65 ms after; 3 of 66 sentences)
PAUSE_MIN = 0.140             # a silence this long inside a sentence is a pause (a stop consonant closes for less)
CLEAR_DB = -28.0              # a frame within this of the loudest one is CLEARLY audible speech. The voice murmurs in
                              #   its pauses at -41 .. -48 dB (measured on 47 pauses), just under SILENCE_DB, and now
                              #   and then above it: a return of sound counts as the start of a word only when ...
ONSET_REACH = 0.060           # ... it is clearly audible within this time (measured on the same 47 pauses: 0-15 ms
                              #   for 46 of them, up to 55 ms for the h of a sentence that starts with 'He'; the one
                              #   murmur took 105 ms). Otherwise the word starts where the voice model says, kept
                              #   between the first return of the sound and the clearly audible one.
CLEAR_BACK = 0.030            # without a model: such a word starts this long before it is clearly audible
MODEL_LEAD = 0.025            # model timing inside speech: a word starts this much before the gap before its first
                              #   phoneme. Measured: after pauses the sound is back 10 ms (median; mean 18 ms) before
                              #   that gap starts, and audio cut exactly at it still carried the f of 'farm' and the m
                              #   of 'me' on the side of the word before; 25 ms earlier both cuts are clean.
MODEL_REACH = 0.20            # model timing: a word boundary this close to a pause is moved onto it (the model is
                              #   within 35 ms of the measured sound for 19 of 21 pauses, 50 and 120 ms for two)
SNAP_REACH = 0.25             # recogniser timing: the same, wider (its boundaries drift into the silence) ...
PUNCT_REACH = 0.45            # ... and wider still for a boundary the script punctuates: the voice pauses at
                              #   punctuation (21 of 21 pauses inside the test sentences)
PROGRAMME_LUFS = -16.0        # what the delivered film measures: the mp4 carries the narration as dual mono
TARGET_LUFS = PROGRAMME_LUFS - 3.01   # ... so the MONO wav is made 3.01 LU lower (two equal channels add 3.01 LU in
                              #   BS.1770): -19 LUFS. Made at -16 and lowered at the mux, as it first was, the limiter
                              #   had to take 3 dB more off every peak for nothing (measured on a 75 s film: up to
                              #   14 dB, over 3 dB on 14 % of the samples; at -19: up to 9 dB, over 3 dB on 1 %).
MAX_TRUE_PEAK = -2.0          # dBTP of the wav; the AAC encoder moves peaks by a few tenths, the mp4 stays under -1.5
LEVEL_RANGE = 4.0             # dB a sentence may be moved to meet the common speech level
LIMIT_WINDOW = 0.012          # the limiter looks this far ahead and behind (its gain moves over about 24 ms)
MAX_SENTENCE = 27.0           # seconds: one recogniser window
JSON_VERSION = N.JSON_VERSION # (engine.narration refuses a json of another version: its words were timed otherwise)
SELFTEST_VERSION = 3          # of the selftest's cache file
MINUTE = 60.0                 # the films are 'about one minute': the length a narration is reported against
OVER, SHORT = 2.0, 5.0        # over MINUTE + OVER seconds narrate() says how many words to cut, under MINUTE - SHORT
                              #   how many to add (am_adam x1.35 speaks the scripts written for am_michael in 48-49 s)
MARKS = set(";:,.!?¡¿—…\"«»“”()")       # punctuation in the voice's phoneme alphabet (they carry time, no word)
STRESS = set("ˈˌ")                       # stress marks differ between a word alone and the word in its sentence
STRESS_MARK = {"primary": "ˈ", "secondary": "ˌ"}   # a line's "stress" (engine/narration.py STRESS_MARKS): the mark given
FRAME = 1.0 / 24.0
TAPE_SR = 48000               # a narration with a tape speed is written at the mp4's own rate: played 1.35 x faster,
                              #   Kokoro's band (to 12 kHz) reaches 16.2 kHz. Measured on the approved sample: 12 to
                              #   16.2 kHz holds -28 dB of its energy (the s and t sounds), which a 24 kHz wav would cut
TAPE_HALF, TAPE_CUTOFF, TAPE_BETA = 96, 0.97, 10.0     # the tape resampler (tape_speed_up): a Kaiser-windowed sinc,
                              #   96 taps each side, pass band to 0.97 of the source's Nyquist, stop band -99 dB


# ---------------------------------------------------------------------------------------------------------------
# engines (loaded on first use)
# ---------------------------------------------------------------------------------------------------------------

class Engines:
    """The voice (Kokoro) and the recogniser (faster-whisper), each loaded when first needed."""

    def __init__(self, threads=2, timed=True):
        self.threads, self.want_timed = int(threads), bool(timed)
        self._kokoro = self._whisper = self._tok = None
        self._durctl = None
        self._word_phonemes = {}
        self.model_file = None

    @property
    def kokoro(self):
        if self._kokoro is None:
            import onnxruntime as ort
            from kokoro_onnx import Kokoro

            timed = os.path.join(MODELS, KOKORO_TIMED)
            onnx = timed if (self.want_timed and os.path.exists(timed)) else os.path.join(MODELS, KOKORO_ONNX)
            voices = os.path.join(MODELS, KOKORO_VOICES)
            for p in (onnx, voices):
                if not os.path.exists(p):
                    raise SystemExit("voice model file %s is missing: run tools/setup_tts.sh (or set MC_TTS_MODELS)" % p)
            so = ort.SessionOptions()
            so.intra_op_num_threads, so.inter_op_num_threads = self.threads, 1
            self._kokoro = Kokoro.from_session(ort.InferenceSession(onnx, so, providers=["CPUExecutionProvider"]), voices)
            self.model_file = os.path.basename(onnx)
        return self._kokoro

    @property
    def timed(self):
        """True when the loaded voice model reports its phoneme durations."""
        return bool(self.kokoro.has_timings)

    @property
    def whisper(self):
        if self._whisper is None:
            from faster_whisper import WhisperModel
            from faster_whisper.tokenizer import Tokenizer

            try:
                self._whisper = WhisperModel(WHISPER, device="cpu", compute_type="int8", download_root=MODELS,
                                             cpu_threads=self.threads, local_files_only=True)
            except Exception as e:                                  # noqa: BLE001
                raise SystemExit("recogniser model '%s' not found under %s (%s): run tools/setup_tts.sh" % (WHISPER, MODELS, e))
            self._tok = Tokenizer(self._whisper.hf_tokenizer, self._whisper.model.is_multilingual,
                                  task="transcribe", language="en")
        return self._whisper

    def versions(self):
        import importlib.metadata as md

        out = {"model": self.model_file or KOKORO_ONNX, "voices": KOKORO_VOICES, "recogniser": "faster-whisper " + WHISPER}
        for pkg in ("kokoro-onnx", "faster-whisper", "onnxruntime", "ctranslate2"):
            try:
                out[pkg] = md.version(pkg)
            except md.PackageNotFoundError:
                out[pkg] = "?"
        return out

    # ---- voice
    def lang(self, voice):
        """Kokoro language of a voice name: a* American, b* British."""
        if voice[:1] not in "ab":
            raise SystemExit("voice %r is not an English voice (American a*, British b*)" % voice)
        return "en-gb" if voice.startswith("b") else "en-us"

    def speak(self, text, voice, speed=1.0):
        """Raw synthesis of one text: (float32 samples at 24 kHz with the model's own silence around them,
        [(phoneme, start, end), ...] in seconds or None when the model does not report durations)."""
        k = self.kokoro
        if voice not in k.get_voices():
            raise SystemExit("unknown voice %r; English voices: %s"
                             % (voice, " ".join(v for v in k.get_voices() if v[:1] in "ab")))
        lang = self.lang(voice)
        if not k.has_timings:
            audio, sr = k.create(text, voice=voice, speed=float(speed), lang=lang, trim=False)
            assert sr == SR
            return np.asarray(audio, dtype=np.float32), None
        if len(k.tokenizer.phonemize(text, lang)) > 500:
            raise SystemExit("a sentence of more than 500 phonemes cannot be timed in one pass: split it (%r)" % text[:60])
        audio, sr, spoken = k.create_timed(text, voice=voice, speed=float(speed), lang=lang, trim=False,
                                           sentence_pause=0.0, clause_pause=0.0)      # no silence of its own added
        assert sr == SR
        return np.asarray(audio, dtype=np.float32), [(t.phoneme, float(t.start), float(t.end)) for t in spoken]

    def phonemes(self, text, voice):
        """The phonemes the voice will say for a text (to check a pronunciation without listening)."""
        return self.kokoro.tokenizer.phonemize(text, self.lang(voice))

    @property
    def durctl(self):
        """The timed voice model with its phoneme DURATIONS under control (built in memory on first use, never
        written: needs the `onnx` package, as --make-timed-model does): two more inputs, dur_scale and dur_add (one
        per token, the two pads included), and the duration predictor's frames become Round(pred / speed * dur_scale
        + dur_add). Pitch, energy and the decoder then run on that alignment: a longer word is the model's own
        longer word. dur_scale 1 / dur_add 0 everywhere gives the timed model's audio bit for bit (checked by
        speak_phonemes' callers on the voice's own phonemes: PHRASES in the docstring)."""
        if self._durctl is None:
            try:
                import onnx
                from onnx import TensorProto, helper
            except ImportError:
                raise SystemExit("a line's \"stretch\" needs the `onnx` package (as --make-timed-model): pip install onnx")
            import onnxruntime as ort

            self.kokoro                                             # (the timed model must exist: checked there)
            model = onnx.load(os.path.join(MODELS, KOKORO_TIMED))
            g = model.graph
            div = [n for n in g.node if n.op_type == "Div" and "speed" in n.input]
            rnd = [n for n in g.node if n.op_type == "Round" and div and div[0].output[0] in n.input]
            if len(div) != 1 or len(rnd) != 1:
                raise SystemExit("the duration chain (Div by speed -> Round) is not where it was: not the model "
                                 "this was written for")
            div, rnd = div[0], rnd[0]
            g.input.append(helper.make_tensor_value_info("dur_scale", TensorProto.FLOAT, ["tokens_with_pads"]))
            g.input.append(helper.make_tensor_value_info("dur_add", TensorProto.FLOAT, ["tokens_with_pads"]))
            at = list(g.node).index(div)                            # right after the Div: the graph stays sorted
            g.node.insert(at + 1, helper.make_node("Mul", [div.output[0], "dur_scale"], ["durctl_scaled"], name="durctl_mul"))
            g.node.insert(at + 2, helper.make_node("Add", ["durctl_scaled", "dur_add"], ["durctl_out"], name="durctl_add"))
            for i, name in enumerate(rnd.input):
                if name == div.output[0]:
                    rnd.input[i] = "durctl_out"
            so = ort.SessionOptions()
            so.intra_op_num_threads, so.inter_op_num_threads = self.threads, 1
            self._durctl = ort.InferenceSession(model.SerializeToString(), so, providers=["CPUExecutionProvider"])
        return self._durctl

    def speak_phonemes(self, phonemes, voice, speed=1.0, scale=None):
        """Raw synthesis of a PHONEME string (the voice's own alphabet, e.g. self.phonemes(text)), as speak()
        returns it: (float32 at 24 kHz with the model's own silence, [(phoneme, start, end)]). `scale` = {token
        index: factor} multiplies those tokens' predicted durations (the durctl model); indices count the characters
        of " ".join(phonemes.split()), the pads not included. Without `scale` the timed model itself runs: for the
        phonemes of a text this is speak(text) sample for sample (one window of at most 510 phonemes)."""
        from kokoro_onnx.sliding import timings as _timings, token_edges

        k = self.kokoro
        if voice not in k.get_voices():
            raise SystemExit("unknown voice %r" % voice)
        if not k.has_timings:
            raise SystemExit("[narrate] a phrase or a stretch needs the timed voice model (%s)" % KOKORO_TIMED)
        phonemes = " ".join(phonemes.split())
        tok = k.tokenizer.tokenize(phonemes)
        known = k.tokenizer.known(phonemes)
        style = k.voices[voice][min(len(tok), len(k.voices[voice])) - 1]       # (Kokoro's row for this length)
        feed = {"tokens": np.array([[0, *tok, 0]], dtype=np.int64), "style": np.asarray(style, np.float32),
                "speed": np.array([speed], dtype=np.float32)}
        if scale:
            s = np.ones(len(tok) + 2, np.float32)
            for i, f in scale.items():
                s[int(i) + 1] = float(f)
            feed.update(dur_scale=s, dur_add=np.zeros(len(tok) + 2, np.float32))
            out = self.durctl.run(None, feed)
        else:
            out = k.sess.run(None, feed)
        audio, d = np.asarray(out[0]).ravel(), np.asarray(out[1]).ravel()
        edges = token_edges(d, len(audio))[1:]
        return (np.asarray(audio, dtype=np.float32),
                [(t.phoneme, float(t.start), float(t.end)) for t in _timings(known, edges, SR)])

    def word_phonemes(self, word, voice):
        """Phonemes of one word on its own (cached): what a sentence's phonemes are matched against."""
        key = (word, self.lang(voice))
        if key not in self._word_phonemes:
            self._word_phonemes[key] = self.kokoro.tokenizer.phonemize(word, key[1])
        return self._word_phonemes[key]

    # ---- recogniser
    def _encode(self, a16):
        wm = self.whisper
        feats = wm.feature_extractor(a16)
        frames = int(feats.shape[-1])
        if frames > 3000:
            raise ValueError("more than 30 s in one recogniser window")
        feats = np.pad(feats, [(0, 0), (0, 3000 - frames)])
        return wm.encode(feats), frames

    def forced(self, a16, words):
        """Forced alignment of the SCRIPT's words to 16 kHz audio (at most 30 s): [(start, end, probability)],
        seconds from the start of the audio, 20 ms steps. The words are given, so nothing is recognised."""
        wm = self.whisper
        enc, frames = self._encode(a16)
        tokens, bounds = [], [0]
        for w in words:
            tokens += self._tok.encode(" " + w)
            bounds.append(len(tokens))
        res = wm.model.align(enc, self._tok.sot_sequence, [tokens], frames, median_filter_width=7)[0]
        text_i = np.array([p[0] for p in res.alignments])
        time_i = np.array([p[1] for p in res.alignments])
        jumps = np.pad(np.diff(text_i), (1, 0), constant_values=1).astype(bool)
        jt = time_i[jumps] / float(wm.tokens_per_second)
        end_of_audio = len(a16) / 16000.0
        out = []
        for i in range(len(words)):
            a, b = bounds[i], bounds[i + 1]
            start = float(jt[a]) if a < len(jt) else end_of_audio
            end = float(jt[b]) if b < len(jt) else end_of_audio
            out.append((start, end, float(np.mean(res.text_token_probs[a:b])) if b > a else 0.0))
        return out

    def recognise(self, a16):
        """Free recognition of 16 kHz audio of any length: [(word, start, end, probability)]."""
        segs, _info = self.whisper.transcribe(a16, word_timestamps=True, beam_size=5, vad_filter=False,
                                              condition_on_previous_text=False, language="en")
        return [(w.word.strip(), float(w.start), float(w.end), float(w.probability)) for s in segs for w in s.words]


# ---------------------------------------------------------------------------------------------------------------
# samples
# ---------------------------------------------------------------------------------------------------------------

def db(x):
    """Amplitude ratio -> dB."""
    return 20.0 * math.log10(max(float(x), 1e-12))


def resample(x, sr_in, sr_out):
    """Mono float32 resampled with ffmpeg."""
    if sr_in == sr_out:
        return np.asarray(x, dtype=np.float32)
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr_in), "-ac", "1", "-i", "-",
                        "-ar", str(sr_out), "-ac", "1", "-f", "f32le", "-"],
                       input=np.asarray(x, dtype="<f4").tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype="<f4").copy()


_TAPE_TABLES = {}


def tape_speed_up(x, k, sr_in=SR, sr_out=TAPE_SR):
    """Mono samples played `k` times faster with the pitch rising by the same factor, like a tape run fast: the
    samples are taken as recorded at sr_in * k and resampled to sr_out (what ffmpeg's asetrate=sr_in*k,aresample=
    sr_out does; tools/narrate_tape.py verify compares the two). Output sample j is the band-limited value of the
    input at position j * sr_in * k / sr_out, EXACTLY: k has at most 4 decimals (engine.narration.tape_speed_of), so
    the ratio is a fraction and every output sample has its own filter phase (a polyphase Kaiser-windowed sinc,
    TAPE_HALF taps each side, each phase normalised to unit gain; no interpolation between phases). So an instant t
    of the input is the instant t / k of the output, and the output has ceil(len(x) * sr_out / (sr_in * k))
    samples, as many as ffmpeg gives. Deterministic, float64."""
    k = round(float(k), 4)
    num, den = int(sr_out) * 10000, int(sr_in) * int(round(k * 10000))
    g = math.gcd(num, den)
    up, down = num // g, den // g                                   # output j sits at input position j * down / up
    taps = np.arange(-TAPE_HALF + 1, TAPE_HALF + 1)
    h = _TAPE_TABLES.get((up, down))
    if h is None:
        fc = TAPE_CUTOFF * min(1.0, up / float(down))               # (below 1 only when the result is band-limited)
        t = taps[None, :] - np.arange(up)[:, None] / float(up)      # tap minus position, in input samples
        w = np.i0(TAPE_BETA * np.sqrt(np.clip(1.0 - (t / TAPE_HALF) ** 2, 0.0, 1.0))) / np.i0(TAPE_BETA)
        h = fc * np.sinc(fc * t) * w * (np.abs(t) < TAPE_HALF)
        h /= h.sum(axis=1, keepdims=True)
        _TAPE_TABLES[(up, down)] = h
    x = np.asarray(x, dtype=np.float64)
    n_out = -(-len(x) * up // down)
    xp = np.concatenate([np.zeros(TAPE_HALF), x, np.zeros(TAPE_HALF + 1)])
    out = np.empty(n_out)
    for a in range(0, n_out, 16384):
        pos = np.arange(a, min(n_out, a + 16384), dtype=np.int64) * down
        idx = (pos // up)[:, None] + (taps + TAPE_HALF)[None, :]
        out[a:a + len(pos)] = np.einsum("ij,ij->i", xp[idx], h[pos % up])
    return out


def read_audio(path, sr=SR):
    """Any audio or video file -> mono float32 at `sr` (decoded by ffmpeg, first audio stream)."""
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-ar", str(sr), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    if p.returncode != 0 or not p.stdout:
        raise SystemExit("cannot read audio from %s: %s" % (path, p.stderr.decode(errors="replace").strip()[:200]))
    return np.frombuffer(p.stdout, dtype="<f4").copy()


def frame_rms(x, sr=SR, hop=0.005, win=0.010):
    """RMS of `win`-second frames every `hop` seconds: (rms array, hop in seconds)."""
    h, w = int(round(hop * sr)), int(round(win * sr))
    x = np.asarray(x, dtype=np.float64)
    if len(x) < w:
        return np.zeros(0), hop
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    starts = np.arange(0, len(x) - w + 1, h)
    return np.sqrt((c[starts + w] - c[starts]) / w), hop


def sound_runs(x, sr=SR, rel_db=SILENCE_DB, floor_db=-62.0, min_run=MIN_RUN):
    """Where there is sound: [(t0, t1), ...] in seconds. A frame is sound when its RMS is within `rel_db` of the
    loudest frame (and above `floor_db` dBFS); gaps under MIN_GAP are closed, sounds under `min_run` dropped."""
    rms, hop = frame_rms(x, sr)
    if len(rms) == 0 or rms.max() <= 0:
        return []
    thr = max(rms.max() * 10 ** (rel_db / 20.0), 10 ** (floor_db / 20.0))
    act = rms > thr
    runs, i, n = [], 0, len(act)
    while i < n:
        if act[i]:
            j = i
            while j < n and act[j]:
                j += 1
            runs.append([i * hop, j * hop + 0.005])            # a frame covers 10 ms from its start
            i = j
        else:
            i += 1
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] < MIN_GAP:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    return [(a, b) for a, b in merged if b - a >= min_run - 1e-9]


def clear_finder(x, sr=SR, clear_db=CLEAR_DB):
    """find(t) -> the time at or after t at which the clip is CLEARLY audible (a 10 ms frame within `clear_db` of
    the loudest one; a frame that began up to 10 ms before t counts as t), or None when it never is again."""
    rms, hop = frame_rms(x, sr)
    if len(rms) == 0 or rms.max() <= 0:
        return lambda t: None
    loud = np.flatnonzero(rms >= rms.max() * 10 ** (clear_db / 20.0)) * hop

    def find(t):
        k = int(np.searchsorted(loud, t - 0.0101))
        return float(max(loud[k], t)) if k < len(loud) else None

    return find


def sentence_end(raw, runs, sr=SR):
    """Where the sound of a synthesised sentence ends: the end of its last sound run, or of a short sound (TAIL_RUN
    or longer) that begins within TAIL_REACH after it: the release of a final stop consonant, which MIN_RUN alone
    would throw away (see TAIL_RUN above)."""
    t1 = runs[-1][1]
    late = [r for r in sound_runs(raw, sr, min_run=TAIL_RUN) if t1 - 1e-6 < r[0] <= t1 + TAIL_REACH]
    return max([t1] + [r[1] for r in late])


def trim_clip(raw, sr=SR):
    """Cut a synthesised sentence to its sound: PRE seconds before the first sound, POST after the last (the
    release of a final consonant included, see sentence_end), faded in and out. Returns (clip, onset, offset,
    shift): the sound runs from `onset` to `offset` seconds inside the clip, and a time t of the raw audio is
    t - shift in the clip."""
    runs = sound_runs(raw, sr)
    if not runs:
        raise ValueError("the voice produced silence")
    t0, t1 = runs[0][0], sentence_end(raw, runs, sr)
    clip, a = cut_clip(raw, t0, t1, sr)
    return clip, t0 - a / sr, t1 - a / sr, a / sr


def cut_clip(raw, t0, t1, sr=SR):
    """The samples of `raw` from PRE seconds before t0 to POST seconds after t1, faded in and out: (clip, index of
    the clip's first sample in raw)."""
    a, b = max(0, int(round((t0 - PRE) * sr))), min(len(raw), int(round((t1 + POST) * sr)))
    clip = np.array(raw[a:b], dtype=np.float64)
    n_in, n_out = min(len(clip) // 2, int(FADE_IN * sr)), min(len(clip) // 2, int(FADE_OUT * sr))
    clip[:n_in] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(n_in) / n_in)
    clip[len(clip) - n_out:] *= 0.5 + 0.5 * np.cos(np.pi * (np.arange(n_out) + 1) / n_out)
    return clip, a


def speech_level(x, sr=SR):
    """Level of the speech itself in dBFS: RMS over the 20 ms frames within 25 dB of the loudest one."""
    rms, _hop = frame_rms(x, sr, hop=0.010, win=0.020)
    if len(rms) == 0 or rms.max() <= 0:
        return -120.0
    act = rms[rms > rms.max() * 10 ** (-25.0 / 20.0)]
    return db(math.sqrt(float(np.mean(act * act))))


def loudness(x, sr=SR):
    """(integrated loudness in LUFS, true peak in dBTP) of mono samples, measured by ffmpeg's ebur128 filter."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       input=np.asarray(x, dtype="<f4").tobytes(), capture_output=True)
    text = p.stderr.decode(errors="replace")
    tail = text[text.rfind("Summary:"):]
    i = re.search(r"I:\s*(-?[\d.]+|-inf)\s*LUFS", tail)
    tp = re.search(r"Peak:\s*(-?[\d.]+|-inf)\s*dBFS", tail)
    if not i or not tp:
        raise RuntimeError("could not read ffmpeg's ebur128 summary:\n" + text[-400:])
    return float(i.group(1)), float(tp.group(1))


def limit(x, ceiling, sr=SR, window=LIMIT_WINDOW):
    """Look-ahead peak limiter: no sample of the result exceeds `ceiling` (linear). The gain is the smallest gain
    needed within +-window, smoothed with a Hann window of the same reach, so it moves over about two pitch
    periods and never faster. Returns (limited samples, gain curve)."""
    x = np.asarray(x, dtype=np.float64)
    need = np.minimum(1.0, ceiling / np.maximum(np.abs(x), 1e-9))
    if need.min() >= 1.0:
        return x.copy(), np.ones(len(x))
    w = max(1, int(round(window * sr)))
    padded = np.pad(need, (w, w), constant_values=1.0)
    low = np.lib.stride_tricks.sliding_window_view(padded, 2 * w + 1).min(axis=1)
    kernel = np.hanning(2 * w + 3)[1:-1]
    kernel /= kernel.sum()
    gain = np.convolve(np.pad(low, (w, w), constant_values=1.0), kernel, mode="valid")
    gain = np.minimum(gain, need)                                   # (already true; guards rounding)
    return x * gain, gain


def write_wav(path, x, sr=SR):
    """Mono 16-bit PCM wav (written under a temporary name first)."""
    import soundfile as sf

    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    sf.write(tmp, np.clip(np.asarray(x, dtype=np.float64), -1.0, 1.0), sr, subtype="PCM_16", format="WAV")
    os.replace(tmp, path)


def pitch(x, sr=SR, lo=60.0, hi=350.0):
    """Median fundamental frequency (Hz) of the voiced 40 ms frames of a clip, by autocorrelation; 0 if none."""
    n, hop = int(0.040 * sr), int(0.010 * sr)
    x = np.asarray(x, dtype=np.float64)
    rms, _ = frame_rms(x, sr, hop=0.010, win=0.040)
    if len(rms) == 0:
        return 0.0
    thr = rms.max() * 10 ** (-20.0 / 20.0)
    lag0, lag1 = int(sr / hi), int(sr / lo)
    win = np.hanning(n)
    f0 = []
    for k in np.flatnonzero(rms > thr):
        seg = x[k * hop:k * hop + n]
        if len(seg) < n:
            continue
        seg = (seg - seg.mean()) * win
        spec = np.fft.rfft(seg, 2 * n)
        ac = np.fft.irfft(spec * np.conj(spec))[:n]
        if ac[0] <= 0:
            continue
        ac = ac / ac[0]
        lag = lag0 + int(np.argmax(ac[lag0:lag1]))
        if ac[lag] > 0.45:
            f0.append(sr / lag)
    return float(np.median(f0)) if f0 else 0.0


# ---------------------------------------------------------------------------------------------------------------
# word timing
# ---------------------------------------------------------------------------------------------------------------

def global_align(a, b):
    """Global alignment of two symbol sequences (match +2, mismatch -1, gap -1): [(i, j, same), ...] for every
    position of `a` that is paired with a position of `b`, in order."""
    n, m = len(a), len(b)
    if n == 0 or m == 0:
        return []
    score = np.zeros((n + 1, m + 1), dtype=np.int32)
    score[:, 0] = -np.arange(n + 1)
    score[0, :] = -np.arange(m + 1)
    b_arr = np.array(list(b))
    for i in range(1, n + 1):
        sub = np.where(b_arr == a[i - 1], 2, -1)
        row, prev = score[i], score[i - 1]
        best = np.maximum(prev[:-1] + sub, prev[1:] - 1)             # paired, or a symbol of `a` left alone
        for j in range(1, m + 1):                                    # ... or a symbol of `b` left alone
            v = row[j - 1] - 1
            row[j] = best[j - 1] if best[j - 1] >= v else v
    pairs = []
    i, j = n, m
    while i > 0 and j > 0:
        s = score[i, j]
        same = a[i - 1] == b[j - 1]
        if s == score[i - 1, j - 1] + (2 if same else -1):
            pairs.append((i - 1, j - 1, same))
            i, j = i - 1, j - 1
        elif s == score[i - 1, j] - 1:
            i -= 1
        else:
            j -= 1
    return pairs[::-1]


def words_from_timings(timings, spoken, phonemes_of):
    """Word times from the voice model's own phoneme timings. `timings` = [(phoneme, start, end), ...] of one
    synthesised text, `spoken` = its words as they were given to the voice, phonemes_of(word) = that word's
    phonemes on its own. Returns one (start, end) per word, or None for a word no phoneme could be given to.
    A word STARTS where the gap before its first phoneme starts (the model renders a word's onset inside the
    space before it: measured against the sound after pauses), and ends with its last phoneme."""
    n = len(spoken)
    groups, cur = [], []                         # the phoneme words, as the phonemiser spaced them
    for k, (ph, _a, _b) in enumerate(timings):
        if ph == " ":
            if cur:
                groups.append(cur)
                cur = []
        elif ph not in MARKS:
            cur.append(k)
    if cur:
        groups.append(cur)
    owner = {}
    if len(groups) == n:
        for i, g in enumerate(groups):
            for k in g:
                owner[k] = i
    else:
        # the phonemiser joined words ('on the' -> one phoneme word) or split one: match letters instead
        a_sym, a_own = [], []
        for i, w in enumerate(spoken):
            for ch in phonemes_of(w):
                if ch != " " and ch not in MARKS and ch not in STRESS:
                    a_sym.append(ch)
                    a_own.append(i)
        b_idx = [k for g in groups for k in g if timings[k][0] not in STRESS]
        for ai, bj, _same in global_align(a_sym, [timings[k][0] for k in b_idx]):
            owner[b_idx[bj]] = a_own[ai]
        matched, last = set(owner.values()), 0
        for g in groups:
            # a phoneme no letter was matched to (a stress mark, a sound the word has only in this sentence)
            # goes with the phoneme AFTER it in its phoneme word, the last ones with the phoneme before; a
            # phoneme word with no match at all is the next script word if that one has no phoneme yet
            nxt = None
            for k in reversed(g):
                if k in owner:
                    nxt = owner[k]
                elif nxt is not None:
                    owner[k] = nxt
            if nxt is None:
                nxt = last + 1 if (last + 1 < n and last + 1 not in matched) else last
                matched.add(nxt)
            for k in g:
                if k in owner:
                    nxt = owner[k]
                owner[k] = max(owner.get(k, nxt), last)          # ... and never back to an earlier word
                last = owner[k]
    first, final = {}, {}
    for k in sorted(owner):
        first.setdefault(owner[k], k)
        final[owner[k]] = k
    out = []
    for i in range(n):
        if i not in first:
            out.append(None)
            continue
        k = first[i] - 1
        while k >= 0 and timings[k][0] in MARKS:
            k -= 1
        start = timings[k][1] if (k >= 0 and timings[k][0] == " ") else timings[first[i]][1]
        out.append((start, timings[final[i]][2]))
    return out


def align_text(script, heard):
    """Map recognised words onto script words by their letters (global alignment of the two letter strings).
    Returns for each script word the list of indices of the recognised words it shares letters with: [] = not
    heard, one = heard (maybe misspelt), several = heard as several words; two script words that point at the
    same recognised word were heard as one."""
    a_txt, a_own, b_txt, b_own = [], [], [], []
    for i, w in enumerate(script):
        for ch in N.letters(w):
            a_txt.append(ch)
            a_own.append(i)
    for j, w in enumerate(heard):
        for ch in N.letters(w):
            b_txt.append(ch)
            b_own.append(j)
    links = [[] for _ in script]
    count = {}
    for i, j, same in global_align(a_txt, b_txt):
        if same:
            key = (a_own[i], b_own[j])
            count[key] = count.get(key, 0) + 1
    for (wi, hj), c in sorted(count.items()):
        la, lb = len(N.letters(script[wi])), len(N.letters(heard[hj]))
        if c >= max(1, math.ceil(0.5 * min(la, lb))):                # half of the shorter word: one stray letter is no link
            links[wi].append(hj)
    return links


def _share(script, ks, t0, t1):
    """Spread the span t0..t1 over the script words `ks` by syllables: [[start, end], ...]."""
    weights = [N.syllables(script[k]) + 0.15 * len(N.letters(script[k])) for k in ks]
    total, t, out = sum(weights), t0, []
    for wgt in weights:
        d = (t1 - t0) * wgt / total
        out.append([t, t + d])
        t += d
    return out


def from_recognition(script, heard, lo, hi):
    """Times for the script words from a free transcript `heard` = [(word, start, end, p)], inside [lo, hi].
    Returns [(start, end, kind)] with kind 'exact' | 'fuzzy' | 'split' (heard as several words) | 'merged' (several
    script words heard as one: the span is shared by syllables) | 'gap' (not heard: spread between its neighbours).
    'merged' and 'gap' are estimates."""
    links = align_text(script, [h[0] for h in heard])
    n = len(script)
    out = [None] * n
    owner = {}
    for i, ls in enumerate(links):
        for j in ls:
            owner.setdefault(j, []).append(i)
    done = set()
    for i, ls in enumerate(links):
        if not ls or i in done:
            continue
        group_w, group_h, frontier = {i}, set(ls), list(ls)
        while frontier:                                              # words that share recognised words, transitively
            j = frontier.pop()
            for k in owner[j]:
                if k not in group_w:
                    group_w.add(k)
                    for j2 in links[k]:
                        if j2 not in group_h:
                            group_h.add(j2)
                            frontier.append(j2)
        ws, hs = sorted(group_w), sorted(group_h)
        t0, t1 = heard[hs[0]][1], max(heard[j][2] for j in hs)
        if len(ws) == 1:
            kind = "split" if len(hs) > 1 else ("exact" if N.letters(script[ws[0]]) == N.letters(heard[hs[0]][0]) else "fuzzy")
            out[ws[0]] = [t0, t1, kind]
        else:
            for k, (a, b) in zip(ws, _share(script, ws, t0, t1)):
                out[k] = [a, b, "merged"]
        done |= group_w
    i = 0
    while i < n:                                                     # the words nobody heard
        if out[i] is not None:
            i += 1
            continue
        j = i
        while j < n and out[j] is None:
            j += 1
        t0 = out[i - 1][1] if i > 0 else lo
        t1 = max(out[j][0] if j < n else hi, t0)
        for k, (a, b) in zip(range(i, j), _share(script, list(range(i, j)), t0, t1)):
            out[k] = [a, b, "gap"]
        i = j
    return [tuple(o) for o in out]


def word_onset(lo, clear, anchor):
    """Where a word starts whose sound returns at `lo` after a silence: (start, measured, guarded).
    `clear` = clear_finder() of the audio, `anchor` = the voice model's start of that word or None.
    The sound is clearly audible within ONSET_REACH: the word starts where the sound returns (measured). If it is
    not, something quiet came first (the voice murmurs in its pauses, and such a murmur would put the caption 4 to
    6 frames early): the word starts where the model says, but not before the sound returns nor after it is
    clearly audible; without a model, CLEAR_BACK before it is clearly audible. guarded = the second case."""
    hi = clear(lo) if clear is not None else None
    if hi is None or hi - lo <= ONSET_REACH:
        return lo, True, False
    if anchor is None:
        return hi - CLEAR_BACK, True, True
    start = min(hi, max(lo, anchor))
    return start, start in (lo, hi), True


def snap_to_sound(times, runs, reach=SNAP_REACH, punctuated=(), punct_reach=PUNCT_REACH, pause_min=PAUSE_MIN,
                  clear=None, anchors=None, end=None):
    """Fit word times to the measured sound of the same audio. `times` = [[start, end], ...] (seconds, in order),
    `runs` = sound_runs() of it. The first word starts with the first sound and the last ends with the last (or at
    `end`); every silence of `pause_min` or more is given to a word boundary: the nearest one the script punctuates
    (indices of the words BEFORE such a boundary in `punctuated`) within `punct_reach`, else the nearest one within
    `reach`. The word before the pause ends where the silence starts, the word after starts where the sound comes
    back, as word_onset() judges it with `clear` (clear_finder() of the audio) and `anchors` (each word's start
    by the voice model, or None). Elsewhere a word ends where the next one starts. Returns (new times, indices of
    the words that START on a measured onset, [(pause start, pause end, index of the word before it or None), ...],
    {index: (first return of the sound, clearly audible, start used)} of the words word_onset() guarded)."""
    t = [[float(a), float(b)] for a, b in times]
    n = len(t)
    if n == 0 or not runs:
        return t, [], [], {}
    on_sound, guarded = [], {}

    def start_at(i, lo):
        start, measured, guard = word_onset(lo, clear, None if anchors is None else anchors[i])
        t[i][0] = start
        if measured:
            on_sound.append(i)
        if guard:
            guarded[i] = (round(lo, 4), round(clear(lo), 4), round(start, 4))

    start_at(0, runs[0][0])
    t[-1][1] = runs[-1][1] if end is None else float(end)
    pauses = [(a[1], b[0]) for a, b in zip(runs, runs[1:]) if b[0] - a[1] >= pause_min]
    taken, report = {}, []
    punctuated = set(punctuated)
    for g0, g1 in pauses:
        dist = []
        for i in range(n - 1):
            b = t[i + 1][0]
            dist.append(0.0 if g0 <= b <= g1 else min(abs(b - g0), abs(b - g1)))
        marked = [i for i in range(n - 1) if i in punctuated and dist[i] <= punct_reach]
        near = [i for i in range(n - 1) if dist[i] <= reach]
        pool = marked or near
        best = min(pool, key=lambda i: dist[i]) if pool else None
        report.append((g0, g1, best))
        if best is None:
            continue
        if best not in taken or (g1 - g0) > (taken[best][1] - taken[best][0]):
            taken[best] = (g0, g1)
    for i, (g0, g1) in taken.items():
        t[i][1] = g0
        start_at(i + 1, g1)
    for i in range(n - 1):                                           # contiguous inside a run of sound
        if i not in taken:
            t[i][1] = t[i + 1][0]
    return t, sorted(on_sound), report, guarded


def repair(times, words, lo, hi, min_len=0.03):
    """Make word times usable whatever a source returned: inside [lo, hi], in order, each at least `min_len`
    long. Words that end up without room (zero length, out of order) are spread, together with their neighbours,
    by syllables. Returns (times, set of indices that were re-spread = ESTIMATED)."""
    t = [[min(max(a, lo), hi), min(max(b, lo), hi)] for a, b in times]
    n = len(t)
    bad = set()
    for i in range(n):
        if t[i][1] - t[i][0] < min_len or (i and t[i][0] < t[i - 1][1] - 1e-6):
            bad.add(i)
    if not bad:
        return t, set()
    spread = set()
    i = 0
    while i < n:
        if i not in bad:
            i += 1
            continue
        j = i
        while j + 1 < n and (j + 1) in bad:
            j += 1
        a, b = max(0, i - 1), min(n - 1, j + 1)                      # the neighbours share their room
        t0, t1 = t[a][0], t[b][1]
        if t1 - t0 < min_len * (b - a + 1):                          # still no room: the whole sentence
            a, b, t0, t1 = 0, n - 1, lo, hi
        ks = list(range(a, b + 1))
        for k, span in zip(ks, _share(words, ks, t0, t1)):
            t[k] = span
            spread.add(k)
        i = b + 1
    return t, spread


def punctuated_words(words):
    """Indices of the script words that end in punctuation (a pause in the voice belongs after one of them)."""
    return [i for i, w in enumerate(words) if re.search(r"[,;:.!?…—–-]+[\"')\]]*$", w.strip())]


def time_by_recogniser(eng, clip, words, onset, offset, sr=SR, free=False):
    """Word times of one sentence clip from the recogniser alone (seconds inside the clip): the script's words
    force-aligned, a word the alignment gives no time taken from the free transcript, the result fitted to the
    measured sound. free=True always makes the free transcript too. Returns a list of dicts {start, end, source,
    estimated, raw_forced, p, recognised: {start, end, kind} or None}."""
    pad = 0.20
    a16 = resample(np.concatenate([np.zeros(int(pad * sr)), clip, np.zeros(int(pad * sr))]), sr, 16000)
    if len(a16) / 16000.0 > 29.5:
        raise SystemExit("a sentence of %.1f s is too long for one recogniser window: split it" % (len(clip) / sr))
    runs = sound_runs(clip, sr)
    n = len(words)
    forced = [(s - pad, e - pad, p) for s, e, p in eng.forced(a16, words)]
    source = ["forced"] * n
    times = [[s, e] for s, e, _p in forced]
    heard_times = None
    weak = [i for i in range(n) if times[i][1] - times[i][0] < 0.02]
    if free or weak:
        heard = [(w, s - pad, e - pad, p) for w, s, e, p in eng.recognise(a16)]
        heard_times = from_recognition(words, heard, onset, offset)
        for i in weak:                                               # the forced alignment gave this word no time
            if heard_times[i][2] in ("exact", "fuzzy", "split"):
                times[i] = [heard_times[i][0], heard_times[i][1]]
                source[i] = "recognised"
    snapped, on_sound, _pauses, guarded = snap_to_sound(times, runs, punctuated=punctuated_words(words),
                                                        clear=clear_finder(clip, sr), end=offset)
    fixed, spread = repair(snapped, words, onset, offset)
    out = []
    for i in range(n):
        est = i in spread
        rec = None
        if heard_times is not None:
            rec = {"start": round(heard_times[i][0], 4), "end": round(heard_times[i][1], 4), "kind": heard_times[i][2]}
        out.append({"start": fixed[i][0], "end": fixed[i][1], "estimated": est,
                    "source": "estimated" if est else ("energy" if i in on_sound else source[i]),
                    "raw_forced": round(forced[i][0], 4), "p": round(forced[i][2], 3), "recognised": rec,
                    "guarded": guarded.get(i)})
    return out


def time_sentence(eng, clip, words, onset, offset, model=None, second_opinion=True, sr=SR):
    """Start and end of every script word of one sentence clip (seconds inside the clip).
    `clip` must be the sentence AS SPOKEN (speak_sentence()'s 'spoken'), never the levelled and limited delivery
    clip: silence is judged against the clip's loudest frame, and a limiter that lowers the peaks lifts the voice's
    murmur in the pauses over that threshold (time_clip() is the call a film's narration goes through).
    `model` = words_from_timings() of the clip (already in clip time) or None. With it the model's durations are
    the timing, fitted to the measured sound, and the recogniser is the second opinion; without it the recogniser
    is the timing. Returns dicts {start, end, source ('model' | 'energy' = starts on a measured onset | 'forced' |
    'recognised' | 'estimated'), estimated, model_raw, second, second_source, guarded, pauses}."""
    second = time_by_recogniser(eng, clip, words, onset, offset, sr) if (second_opinion or model is None) else None
    if model is None:
        for w in second:
            w.update(model_raw=None, second=None, second_source=None)
        return second
    n = len(words)
    runs = sound_runs(clip, sr)
    times, missing, prev = [], set(), onset
    for i, m in enumerate(model):
        if m is None:                                                # no phoneme for this word: repaired below
            times.append([prev, prev])
            missing.add(i)
        else:
            times.append([m[0] - (MODEL_LEAD if i else 0.0), m[1]])
            prev = m[1]
    anchors = [None if i in missing else times[i][0] for i in range(n)]
    snapped, on_sound, pauses, guarded = snap_to_sound(times, runs, reach=MODEL_REACH, punctuated=punctuated_words(words),
                                                       clear=clear_finder(clip, sr), anchors=anchors, end=offset)
    fixed, spread = repair(snapped, words, onset, offset)
    out = []
    for i in range(n):
        est = i in spread or i in missing
        out.append({"start": fixed[i][0], "end": fixed[i][1], "estimated": est,
                    "source": "estimated" if est else ("energy" if i in on_sound else "model"),
                    "model_raw": None if model[i] is None else round(model[i][0], 4),
                    "second": None if second is None else second[i]["start"],
                    "second_source": None if second is None else second[i]["source"],
                    "raw_forced": None if second is None else second[i]["raw_forced"],
                    "guarded": guarded.get(i)})
    if out:
        out[0]["pauses"] = [(round(g0, 4), round(g1, 4), b) for g0, g1, b in pauses]
    return out


def time_clip(eng, c, words, second_opinion=True):
    """Word times of one synthesised sentence `c` (a speak_sentence() dict, before or after synthesise()): always
    measured on the clip as it was spoken. narrate(), --selftest and --paragraph-check all time through here."""
    return time_sentence(eng, c["spoken"], words, c["onset"], c["offset"], model=c["model"], second_opinion=second_opinion)


# ---------------------------------------------------------------------------------------------------------------
# a film's narration
# ---------------------------------------------------------------------------------------------------------------

def speak_sentence(eng, text, spoken, voice, speed, tape=1.0, lift=0.0, lift_word=None, take=None):
    """One sentence, spoken and cut to its sound: {'spoken' (the samples as the voice made them: what the words
    are TIMED on), 'onset', 'offset' (its first and last sound, seconds inside it), 'model' (word times from the
    voice model in that time, or None), 'clip' (what is DELIVERED, once synthesise() has levelled and limited it),
    'clip_onset', 'clip_offset' (first and last sound inside 'clip'), 'sr' (its sample rate), 'tape', 'raw_level'}.
    Without a tape speed 'clip' IS 'spoken' (same samples, same times) until synthesise() levels and limits it; gain
    and limiter move no sample in time, so times measured on 'spoken' hold for 'clip'.
    With a tape speed k the whole take (with the model's own silence around it, so that the resampler never meets
    a cut edge) is played k times faster with its pitch up (tape_speed_up, at TAPE_SR) and cut with the same margins
    as 'spoken' (PRE / POST seconds around the sound, the same fades): its first and last sound are those of the
    take divided by k, and to_clip(c, t) takes any time measured on 'spoken' to 'clip'.
    With a `lift` (semitones; lift_word = the index of the word it starts on, default the last) the TAKE is lifted
    (lift_plan, lift_pitch: only its pitch, from that word's accent top to the end of voicing; not one sample more or
    less) before it is cut and played fast, so the tape raises the rise like everything else. 'spoken', 'onset',
    'offset', 'model' and 'raw_level' stay those of the take as the voice spoke it: the words are timed, and the
    sentence levelled, exactly as without the lift. 'clip' is the lifted delivery, 'clip_plain' the same without
    the lift (what synthesise() measures the loudness on), 'lift' what was done (times as spoken, Hz as spoken).
    `take` = (raw, timings) spoken already (a line of a PHRASE cut out of its call, or a STRETCHED line: phrase_takes)
    instead of eng.speak(spoken): everything else is done to it exactly as to the voice's own take of the line."""
    tape = float(tape)
    raw, timings = take if take is not None else eng.speak(spoken, voice, speed)
    clip, onset, offset, shift = trim_clip(raw)
    model = None
    if timings is not None:
        words = words_from_timings(timings, N.words_of(spoken), lambda w: eng.word_phonemes(w, voice))
        if len(words) == len(N.words_of(text)):
            model = [None if w is None else (w[0] - shift, w[1] - shift) for w in words]
    c = {"spoken": clip, "clip": clip, "onset": onset, "offset": offset, "model": model,
         "raw_level": speech_level(clip), "tape": 1.0, "sr": SR, "shift": shift,
         "clip_onset": onset, "clip_offset": offset, "clip_shift": shift}
    take = raw
    if lift:
        k = len(N.words_of(text)) - 1 if lift_word is None else int(lift_word)
        if model is None or model[k] is None:
            raise SystemExit("[narrate] the lift on %r needs the voice model's word timing (kokoro-v1.0.timed.onnx, "
                             "and one spoken word for each script word)" % text)
        spans = [None if m is None else (m[0] + shift, m[1] + shift) for m in model]      # in the take
        nxt = next((s for s in spans[k + 1:] if s is not None), None)
        spans = spans[:k] + [spans[k], nxt or (offset + shift, offset + shift)]
        try:
            plan = lift_plan(raw, SR, spans, offset + shift, k)
        except ValueError as e:
            raise SystemExit("[narrate] cannot lift %r from %r: %s; start it on another word (\"lift_from\")"
                             % (text, N.words_of(text)[k], e))
        take, info = lift_pitch(raw, SR, plan, lift)
        lifted, a = cut_clip(take, onset + shift, offset + shift)      # the very samples the plain clip was cut from
        if len(lifted) != len(clip) or a != int(round(shift * SR)):
            raise AssertionError("the lifted clip is not cut like the take (%d / %d samples)" % (len(lifted), len(clip)))
        c.update(clip=lifted, clip_plain=clip,
                 lift={"semitones": float(lift), "word": k, "rise_start": plan["t_rise"] - shift,
                       "creak_from": plan["t_creak"] - shift, "end_of_voicing": plan["t_vend"] - shift,
                       "start_hz": plan["f_rise"], "end_hz": float(lift_target([plan["t_vend"]], plan, lift)[0]),
                       "edit_from": info["first"] / float(SR) - shift, "edit_to": info["last"] / float(SR) - shift,
                       "align_lag_samples": info["lag"], "align_corr": info["align_corr"]})
    if tape != 1.0:
        t0, t1 = (onset + shift) / tape, (offset + shift) / tape    # the take's first and last sound, played fast
        fast, a = cut_clip(tape_speed_up(raw, tape), t0, t1, TAPE_SR)
        c.update(clip=fast, tape=tape, sr=TAPE_SR, clip_onset=t0 - a / float(TAPE_SR), clip_offset=t1 - a / float(TAPE_SR),
                 clip_shift=a / float(TAPE_SR), raw_level=speech_level(fast, TAPE_SR))
        if lift:
            c.update(clip=cut_clip(tape_speed_up(take, tape), t0, t1, TAPE_SR)[0], clip_plain=fast)
    return c


def to_clip(c, t):
    """A time measured on a sentence as it was SPOKEN (c['spoken']: where its words are timed) -> the same instant
    in the clip that is DELIVERED (c['clip']): with a tape speed k, divided by k (the take's own time, t + shift,
    divided by k, minus where the delivered clip starts in the fast take); without one, t itself."""
    if c["tape"] == 1.0:
        return t
    return (t + c["shift"]) / c["tape"] - c["clip_shift"]


# ---------------------------------------------------------------------------------------------------------------
# the question lift (a line's "lift": engine/narration.py; QUESTION LIFT in the docstring)
# ---------------------------------------------------------------------------------------------------------------

# The glide's time course from the rise start (u = 0) to the end of voicing (u = 1): the voice's OWN terminal rises
# (tools/narrate_lift.py reference: the 12 rises of am_adam before a comma in the six films' scripts, median shape
# from leaving the low to the end of voicing, each normalised to its own span of 80-190 ms) reach their top at 60 %
# of that span; a continuation rise then falls back (to 0.49 at the end of voicing), a question keeps its top.
# Monotone cubic, flat at both ends. Time-normalised: on a longer span (b23: 282 ms as spoken) it rises more slowly
# than the voice does (its rises reach 90 % in 50-65 ms as spoken, whatever their span).
LIFT_SHAPE = ((0.0, 0.0), (0.1, 0.168), (0.2, 0.346), (0.3, 0.536), (0.4, 0.762), (0.5, 0.940), (0.6, 1.0), (1.0, 1.0))
LIFT_PITCH = (60.0, 400.0)    # Hz as spoken: the modal voice's pitch range (Praat, cross-correlation)
LIFT_MODAL = 0.72             # a frame pitched under 0.72 x the sentence's median F0 is the voice's creak (50-65 Hz)
LIFT_STEP = 0.005             # s: the analysis step (Praat and WORLD)
LIFT_MIN = 0.060              # s: the rise needs this much voice after its start (else: refused, say where it starts)
LIFT_TAIL = 0.015             # s: the crossfade from the edit back into the take after the end of voicing


def lift_shape(u):
    """The glide's fraction (0 .. 1) at u = 0 .. 1 of its span (LIFT_SHAPE, monotone cubic Hermite, flat ends)."""
    xs = np.array([p[0] for p in LIFT_SHAPE])
    ys = np.array([p[1] for p in LIFT_SHAPE])
    u = np.clip(np.asarray(u, dtype=np.float64), 0.0, 1.0)
    h, d = np.diff(xs), np.diff(ys) / np.diff(xs)
    m = np.zeros(len(xs))
    for k in range(1, len(xs) - 1):                                  # Fritsch-Carlson slopes: no overshoot
        if d[k - 1] * d[k] > 0:
            w1, w2 = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]
            m[k] = (w1 + w2) / (w1 / d[k - 1] + w2 / d[k])
    k = np.clip(np.searchsorted(xs, u, side="right") - 1, 0, len(xs) - 2)
    s = (u - xs[k]) / h[k]
    return ((2 * s ** 3 - 3 * s ** 2 + 1) * ys[k] + (s ** 3 - 2 * s ** 2 + s) * h[k] * m[k]
            + (-2 * s ** 3 + 3 * s ** 2) * ys[k + 1] + (s ** 3 - s ** 2) * h[k] * m[k + 1])


LIFT_PACKAGES = '"praat-parselmouth==0.4.7" "pyworld==0.3.5" "setuptools<81"'   # (pyworld imports pkg_resources)


def lift_module(name):
    """parselmouth or pyworld, which only a question lift needs (imported on the first lifted line, so a film without
    one speaks without them); missing -> SystemExit naming what to install (tools/setup_tts.sh does not yet)."""
    import importlib
    import warnings

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return importlib.import_module(name)
    except ImportError as e:
        raise SystemExit("[narrate] a question lift (a line's \"lift\") needs pyworld and praat-parselmouth in the TTS "
                         "environment: %s -m pip install %s  (%s: %s)" % (sys.executable, LIFT_PACKAGES, type(e).__name__, e))


def _praat_pitch(x, sr, creak=False):
    """(times, F0 or 0) every LIFT_STEP: the modal voice (cross-correlation, LIFT_PITCH), or with creak=True a pass
    with a 40 Hz floor that also pitches the voice's creak."""
    parselmouth = lift_module("parselmouth")

    snd = parselmouth.Sound(np.asarray(x, dtype=np.float64), sampling_frequency=sr)
    if creak:
        p = snd.to_pitch_ac(time_step=LIFT_STEP, pitch_floor=40.0, pitch_ceiling=LIFT_PITCH[1], voicing_threshold=0.3)
    else:
        p = snd.to_pitch_cc(time_step=LIFT_STEP, pitch_floor=LIFT_PITCH[0], pitch_ceiling=LIFT_PITCH[1])
    return np.asarray(p.xs()), np.asarray(p.selected_array["frequency"])


def lift_plan(x, sr, spans, offset, k):
    """Where a question lift goes in a take `x` (the sentence as the voice spoke it, seconds from its first sample):
    `spans` = [(start, end)] of its words (the voice model's timing), `offset` = the end of its sound, k = the word
    the rise starts on. The rise starts at the TOP of that word's accent (its highest modal F0, at least LIFT_MIN
    before the voice ends: the voice's own contour is kept up to there and has no slope to break) and runs to the end
    of voicing (the last frame pitched by either pass, creak included). Returns {'t_rise', 'f_rise', 't_vend',
    't_creak' (where the creak begins inside the span, or t_vend), 'median_hz'}; raises ValueError if the word has no
    modal voice to start from."""
    t, f = _praat_pitch(x, sr)
    ct, cf = _praat_pitch(x, sr, creak=True)
    v = f[(f > 0) & (t <= offset)]
    if not len(v):
        raise ValueError("no voice in the sentence")
    med = float(np.median(v))
    modal = (f > LIFT_MODAL * med) & (t <= offset)
    last_modal = float(t[modal][-1])
    a = spans[k][0]
    b = spans[k + 1][0] if k + 1 < len(spans) else offset
    m = modal & (t >= a) & (t <= min(b, last_modal - LIFT_MIN + LIFT_STEP))
    if not m.any():
        raise ValueError("the word %d has no modal voice %.0f ms before the voice ends" % (k, 1000 * LIFT_MIN))
    i = int(np.argmax(np.where(m, f, -1.0)))
    t_rise, f_rise = float(t[i]), float(f[i])
    voiced = ((cf > 0) | (np.interp(ct, t, f) > 0)) & (ct <= offset) & (ct > t_rise)
    t_vend = max(float(ct[voiced][-1]) + LIFT_STEP / 2 if voiced.any() else last_modal, t_rise + LIFT_MIN)
    creak = (cf > 0) & (cf < LIFT_MODAL * med) & (ct > t_rise) & (ct <= t_vend)
    return {"t_rise": t_rise, "f_rise": f_rise, "t_vend": t_vend,
            "t_creak": float(ct[creak][0]) if creak.any() else t_vend, "median_hz": med}


def lift_target(times, plan, lift):
    """The lifted F0 (Hz) at `times` inside [t_rise, t_vend]: f_rise raised by lift * lift_shape(u) semitones."""
    u = (np.asarray(times, dtype=np.float64) - plan["t_rise"]) / (plan["t_vend"] - plan["t_rise"])
    return plan["f_rise"] * 2.0 ** (float(lift) * lift_shape(u) / 12.0)


def _xfade(a, b, i0, n):
    """a up to i0, then a raised-cosine crossfade into b over n samples, then b."""
    out = np.array(a, dtype=np.float64)
    w = 0.5 - 0.5 * np.cos(np.pi * (np.arange(n) + 0.5) / n)
    out[i0:i0 + n] = a[i0:i0 + n] * (1.0 - w) + b[i0:i0 + n] * w
    out[i0 + n:] = b[i0 + n:]
    return out


def lift_pitch(x, sr, plan, lift, analysis="modal", smooth=0.010, aperiodicity=0.7, align=True):
    """The take `x` with its pitch lifted (lift_plan, lift_target), by the WORLD vocoder (pyworld: Harvest F0,
    CheapTrick spectral envelope, D4C aperiodicity; Morise 2016). Over [t_rise, t_vend] the F0 is replaced by the
    glide; the spectral envelope (the voice's timbre, its words) is kept, analysed at the take's own F0 where it is
    modal voice (the cross-correlation pass, or the 40 Hz pass where that one finds the modal range) and at the
    start F0 in the creak (creak has no usable one). The creak in the span is VOICED: its pulse-to-pulse level jitter
    averaged over `smooth` seconds, its aperiodicity replaced by the modal frames' profile (median per frequency)
    with `aperiodicity` = 0.7 of the remaining periodicity turned to noise from 0.8 to 2 kHz upward (the modal part
    of the span gets at least that much); the frication of a final s or z after t_vend is the take's own.
    Measured (tools/narrate_lift.py methods, The Hello's b23, the creak part of the span; band periodicity at
    1-2.5 / 2.5-6 / 6-10 kHz): with the F0 replaced and nothing else 0.80 / 0.63 / 0.33, a buzz (the voice's own
    speech 0.16 / 0.11 / 0.00 median, 0.37 / 0.23 / 0.14 75th percentile); the added noise alone 0.38 / 0.24 / 0.03;
    with the smoothing too 0.44 / 0.31 / 0.02 and a harmonics-to-noise ratio of 8.5 dB, the voice's own for a word.
    (The first version also laid the voice's frame-to-frame F0 movement on the glide. Measured without bias (full
    windows) it is 2 cents (std) around a local quadratic and moves none of these figures by more than 0.03 (0.5 dB
    of harmonicity), so it was dropped; the first version's one-sided windows at the creak and its pool repeated from
    the start made a 0.4 st step at the creak's onset and the same dip every 89 ms delivered.)
    Only that span is resynthesised: the vocoded part is aligned to the take's glottal pulses (the lag within half a
    period that best matches the take over the two periods before t_rise), joined to it by a one-period crossfade
    ending at t_rise and handed back by a LIFT_TAIL crossfade after t_vend. Every sample before t_rise - one period
    and after t_vend + LIFT_TAIL is the take's own; the length never changes. Deterministic (WORLD reseeds its noise
    on every synthesis: same input, same samples, in any process). The other values of the options are the variants
    tools/narrate_lift.py methods compares (analysis 'rise': the start F0 for every frame that is not modal by the
    cross-correlation pass, as the first version did; 'target'; aperiodicity 'modal' / 'replace' / 'max' / 'kept';
    smooth 0; align False). Returns (samples, {'lag', 'align_corr', 'first', 'last'}: the lag applied and the first
    and last sample index of the edit)."""
    pyworld = lift_module("pyworld")
    x = np.asarray(x, dtype=np.float64)
    per = int(round(sr / plan["f_rise"]))
    s0 = max(0, int((plan["t_rise"] - 0.20) * sr))                 # WORLD works on the span with 200 ms before it
    s1 = min(len(x), int((plan["t_vend"] + 0.10) * sr))            # and 100 ms after it
    seg = x[s0:s1]
    fp = 1000.0 * LIFT_STEP
    f0h, tt = pyworld.harvest(seg, sr, f0_floor=LIFT_PITCH[0], f0_ceil=LIFT_PITCH[1], frame_period=fp)
    tt = tt + s0 / float(sr)                                       # frame times in the take
    pt, pf = _praat_pitch(seg, sr)
    fpr = np.interp(tt, pt + s0 / float(sr), pf)
    span = (tt >= plan["t_rise"]) & (tt <= plan["t_vend"] + LIFT_TAIL)
    modal = fpr > LIFT_MODAL * plan["median_hz"]
    glide = lift_target(np.clip(tt, plan["t_rise"], plan["t_vend"]), plan, lift)
    f0a = f0h.copy()                                               # the F0 the envelope is analysed with
    other = glide if analysis == "target" else np.full(len(tt), plan["f_rise"])
    if analysis == "modal":                                        # voice the cc pass misses but the 40 Hz pass
        ct, cf = _praat_pitch(seg, sr, creak=True)                 # pitches in the modal range: its own F0
        cfr = np.interp(tt, ct + s0 / float(sr), cf)
        other = np.where(cfr > LIFT_MODAL * plan["median_hz"], cfr, other)
    f0a[span] = np.where(modal[span], fpr[span], other[span])
    sp = pyworld.cheaptrick(seg, f0a, tt - s0 / float(sr), sr)
    ap = pyworld.d4c(seg, f0a, tt - s0 / float(sr), sr)
    creak = (tt >= plan["t_creak"]) & (tt <= plan["t_vend"] + LIFT_TAIL)
    if smooth > 0 and creak.sum() > 2:                            # the creak's pulse-to-pulse level jitter
        n = max(1, int(round(smooth / LIFT_STEP)))
        lg = np.log(sp)
        idx = np.flatnonzero(creak)
        for i in idx:
            lo, hi = max(idx[0], i - n // 2), min(idx[-1], i + n // 2)
            sp[i] = np.exp(lg[lo:hi + 1].mean(axis=0))
    ref = (tt >= plan["t_rise"] - 0.06) & (tt < plan["t_creak"]) & modal
    if not ref.sum() >= 3:
        ref = span & modal
    if not ref.any():                                              # (no modal frame at all: the span's own)
        ref = span
    if aperiodicity == "modal":
        ap[creak] = np.minimum(ap[creak], np.median(ap[ref], axis=0)[None, :])
    elif aperiodicity == "replace":
        ap[creak] = np.median(ap[ref], axis=0)[None, :]
    elif aperiodicity == "max":
        ap[creak] = np.maximum(ap[creak], np.median(ap[ref], axis=0)[None, :])
    elif isinstance(aperiodicity, (int, float)):                   # the modal profile with more noise above 800 Hz
        fr = np.linspace(0.0, sr / 2.0, ap.shape[1])
        boost = float(aperiodicity) * np.clip((fr - 800.0) / 1200.0, 0.0, 1.0)
        prof = np.median(ap[ref], axis=0)
        prof = 1.0 - (1.0 - prof) * (1.0 - boost)
        ap[span] = np.where(creak[span, None], prof[None, :], np.maximum(ap[span], prof[None, :]))
    f0n = f0a.copy()
    f0n[span] = glide[span]
    y = pyworld.synthesize(f0n, sp, ap, sr, fp)
    y = np.concatenate([np.zeros(s0), y])
    y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]
    i0, i1 = int(round(plan["t_rise"] * sr)), int(round(plan["t_vend"] * sr))
    lag, corr = 0, None
    if align and i0 - 2 * per - per // 2 - 1 >= 0:                # (never at the take's very first samples)
        ref_seg = x[i0 - 2 * per:i0]
        best = -2.0
        for g in range(-(per // 2), per // 2 + 1):
            cand = y[i0 - 2 * per - g:i0 - g]
            c = float(np.dot(ref_seg, cand) / (np.linalg.norm(ref_seg) * np.linalg.norm(cand) + 1e-12))
            if c > best:
                best, lag = c, g
        corr = best
        y = np.concatenate([np.zeros(max(0, lag)), y[max(0, -lag):len(y) - max(0, lag)], np.zeros(max(0, -lag))])
    out = _xfade(x, y, i0 - per, per)
    n1 = int(round(LIFT_TAIL * sr))
    out = _xfade(out, x, i1, n1)
    return out, {"lag": int(lag), "align_corr": None if corr is None else round(corr, 4), "first": i0 - per, "last": i1 + n1}


# ---------------------------------------------------------------------------------------------------------------
# phrases and stretches (a line's "phrase" / "stretch": engine/narration.py; PHRASES in the docstring)
# ---------------------------------------------------------------------------------------------------------------

PHRASE_QUIET = (-40.0, -35.0, -30.0)   # dB under the call's loudest 10 ms frame: a phrase is cut in the voice's own
                              #   silence between two lines, the strictest of these levels that has one
PHRASE_MIN_QUIET = 0.015      # s: a silence shorter than this is not one (10 ms frames, 5 ms hop)
PHRASE_REACH = 0.060          # s: the silence must overlap the model's join of the two lines widened by this (the
                              #   voice's sound leads the model's token edges by 50-80 ms: a word's onset sounds
                              #   inside the space or punctuation before it)
PHRASE_PAD = 0.300            # s of digital silence put around a line cut out of its call (the trim and the tape
                              #   resampler then meet the same edges as on a take of the line alone)
# a line's "settle" (SETTLE in the docstring): it ends where its OWN sound ends, as a line said alone would
SETTLE_GUARD = 0.005          # s: the line ends this long after the centre of the first quiet frame of the voice's
                              #   silence after it (that frame's end), not in the middle of the silence: the next line's
                              #   first click (its onset, inside the silence) is not in it
SETTLE_FADE = 0.010           # s as spoken: a raised-cosine fade ending there, over the tail under the silence level
                              #   (Lava Chicken's b02b: its n drops by itself 12 ms before; a 25 ms fade, reaching
                              #   into the n, lost 1.5 more of barn-vs-bar under loud music, small.en, line alone)
SETTLE_LOOK = 0.250           # s before that silence searched for a pitch RESET on the line's last voiced sound:
SETTLE_JUMP = 5.0             #   a voiced frame this many semitones over the voice's median in the SETTLE_REF before it
SETTLE_REF = 0.040            #   (after at most SETTLE_BREAK of unvoiced frames), every later voiced frame staying
SETTLE_BREAK = 0.030          #   SETTLE_STAY or more over that median up to the silence: the voice, reading on, has
SETTLE_STAY = 3.0             #   stepped its last sound up to the next line's pitch
LINE_HOLD = 0.040             # s: a line with a "gain" is held under the film's ceiling by limit() with this reach
                              #   (a level contour over about 80 ms) before the film's limiter (LIMIT_WINDOW)


def phoneme_words(timings):
    """[[token indices]] of a take's phoneme words: split at the ' ' tokens (punctuation stays on its word)."""
    words, cur = [], []
    for k, (ph, _a, _b) in enumerate(timings):
        if ph == " ":
            if cur:
                words.append(cur)
                cur = []
        else:
            cur.append(k)
    if cur:
        words.append(cur)
    return words


def quiet_runs(raw, rel_db, sr=SR, min_run=PHRASE_MIN_QUIET):
    """[(t0, t1)] seconds (10 ms frame centres, 5 ms hop) where every frame is more than |rel_db| dB under the take's
    loudest frame, for at least `min_run`."""
    rms, hop = frame_rms(raw, sr, hop=0.005, win=0.010)
    q = rms <= rms.max() * 10 ** (rel_db / 20.0)
    out, i, n = [], 0, len(q)
    while i < n:
        if q[i]:
            j = i
            while j < n and q[j]:
                j += 1
            t0, t1 = i * hop + 0.005, (j - 1) * hop + 0.005
            if t1 - t0 >= min_run - 1e-9:
                out.append((t0, t1))
            i = j
        else:
            i += 1
    return out


def phrase_gap(raw, timings, wa, cache):
    """The voice's own silence between phoneme words wa and wa + 1 of a call: the LONGEST quiet run that overlaps
    the span from PHRASE_REACH before wa's last token ends to PHRASE_REACH after wa + 1's first token starts, at
    the strictest level of PHRASE_QUIET that has one: (t0, t1, dB). Raises NarrationError when there is none."""
    words = phoneme_words(timings)
    lo, hi = timings[words[wa][-1]][2] - PHRASE_REACH, timings[words[wa + 1][0]][1] + PHRASE_REACH
    for lv in PHRASE_QUIET:
        if lv not in cache:
            cache[lv] = quiet_runs(raw, lv)
        cand = [g for g in cache[lv] if g[1] > lo and g[0] < hi]
        if cand:
            g = max(cand, key=lambda g: g[1] - g[0])
            return g[0], g[1], lv
    raise N.NarrationError("the phrase has no silence between its phoneme words %d and %d (%.3f-%.3f s as spoken, "
                           "%g dB): the voice runs those two lines together; end the first with a full stop, or "
                           "put them in separate phrases" % (wa, wa + 1, lo, hi, PHRASE_QUIET[-1]))


def settle_plan(raw, t_end, t_from, sr=SR):
    """A pitch RESET at the end of a phrase line (SETTLE in the docstring): the voice, already reading the next line
    of its call, steps its last voiced sound up to that line's pitch (Lava Chicken's 'farm.' before 'Technically':
    the vowel falls into creak, 68-70 Hz as spoken, and its m jumps to 120-125 Hz for 40 ms; every in-context take
    has it). Searched from max(t_from, t_end - SETTLE_LOOK) to t_end (where the voice's silence after the line
    begins) on both pitch passes (_praat_pitch: the cross-correlation pass, else the 40 Hz pass that also pitches
    creak): the first voiced frame SETTLE_JUMP semitones or more over the median of the voice in the SETTLE_REF
    before it (after at most SETTLE_BREAK unvoiced; at least 3 frames), every later voiced frame staying SETTLE_STAY
    or more over that median. None, or {'t_hold' (the last voiced frame before the reset: the pitch is held from
    there), 't_jump', 'hold_hz' (that median), 'jump_hz', 'median_hz' (of the voice searched)}; seconds of `raw`."""
    a = max(0, int(round(max(t_from, t_end - SETTLE_LOOK) * sr)))
    seg = np.asarray(raw[a:int(round(t_end * sr))], dtype=np.float64)
    if len(seg) < int(0.06 * sr):
        return None
    t, f = _praat_pitch(seg, sr)
    ct, cf = _praat_pitch(seg, sr, creak=True)
    fcc = np.zeros(len(ct))
    if len(t):                                                       # the cc pass on the 40 Hz pass's frames (nearest)
        k = np.searchsorted(t, ct)
        k0, k1 = np.clip(k - 1, 0, len(t) - 1), np.clip(k, 0, len(t) - 1)
        k = np.where(np.abs(t[k0] - ct) <= np.abs(t[k1] - ct), k0, k1)
        fcc = np.where(np.abs(t[k] - ct) <= LIFT_STEP / 2 + 1e-9, f[k], 0.0)
    F = np.where(fcc > 0, fcc, cf)
    times = ct + a / float(sr)
    v = np.flatnonzero(F > 0)
    for n in range(1, len(v)):
        i, last = v[n], v[n - 1]
        if times[i] - times[last] > SETTLE_BREAK + LIFT_STEP + 1e-9:
            continue
        ref = [k for k in v[:n] if times[k] > times[last] - SETTLE_REF + 1e-9]
        if len(ref) < 3:
            continue
        hold = float(np.median(F[ref]))
        if F[i] >= hold * 2 ** (SETTLE_JUMP / 12.0) and np.all(F[v[n:]] >= hold * 2 ** (SETTLE_STAY / 12.0)):
            return {"t_hold": float(times[last]), "t_jump": float(times[i]), "hold_hz": hold, "jump_hz": float(F[i]),
                    "median_hz": float(np.median(F[v]))}
    return None


def phrase_cut(raw, timings, w0, w1, cache, sr=SR, settle=False):
    """Phoneme words w0..w1 of a call, cut out in the MIDDLE of the voice's own silence before and after them
    (phrase_gap; the call's own ends at its first and last word) with PHRASE_PAD of digital silence around:
    (take, timings, info) as speak() returns a take, the timings those of the kept tokens (the space before w0
    included: the model renders a word's onset there) on the new clock.
    With `settle` (the line's "settle"; SETTLE in the docstring) the line ENDS where its own sound ends: SETTLE_GUARD
    after the first quiet frame of the silence after it, faded over SETTLE_FADE, and a pitch reset on its last voiced
    sound (settle_plan) is re-pitched to the pitch the voice had reached (lift_pitch with no lift: the F0 held from
    the last frame before the reset, the spectral envelope and aperiodicity the voice's own); info['settle'] says
    what was done. Its start, and every other line of the call, are cut as without it."""
    words = phoneme_words(timings)
    a = b = None
    info = {}
    src = raw
    if w0 > 0:
        g = phrase_gap(raw, timings, w0 - 1, cache)
        a = 0.5 * (g[0] + g[1])
        info["before"] = [round(g[0], 4), round(g[1], 4), g[2]]
    if w1 < len(words) - 1:
        g = phrase_gap(raw, timings, w1, cache)
        b = 0.5 * (g[0] + g[1])
        info["after"] = [round(g[0], 4), round(g[1], 4), g[2]]
        if settle:
            b = g[0] + SETTLE_GUARD
            plan = settle_plan(raw, g[0], 0.0 if a is None else a)
            info["settle"] = {"end": round(b, 4), "fade": SETTLE_FADE, "reset": None}
            if plan is not None:
                src, done = lift_pitch(raw, sr, {"t_rise": plan["t_hold"], "f_rise": plan["hold_hz"], "t_vend": b,
                                                 "t_creak": b, "median_hz": plan["median_hz"]}, 0.0,
                                       aperiodicity="kept", smooth=0.0)
                info["settle"]["reset"] = {"from": round(plan["t_hold"], 4), "jump": round(plan["t_jump"], 4),
                                           "hold_hz": round(plan["hold_hz"], 1), "jump_hz": round(plan["jump_hz"], 1),
                                           "edited": [round(done["first"] / float(sr), 4), round(b, 4)]}
    elif settle:
        raise N.NarrationError("a line with \"settle\" ends where the voice goes on to the next line of its phrase: "
                               "the last line of a phrase ends with the call itself")
    i0 = 0 if a is None else int(round(a * sr))
    i1 = len(raw) if b is None else int(round(b * sr))
    seg = np.array(src[i0:i1], np.float64)
    if settle:
        n = min(len(seg), int(round(SETTLE_FADE * sr)))
        seg[len(seg) - n:] *= 0.5 + 0.5 * np.cos(np.pi * (np.arange(n) + 1) / n)
    pad = np.zeros(int(PHRASE_PAD * sr))
    out = np.concatenate([pad, seg, pad]).astype(np.float32)
    shift = PHRASE_PAD - i0 / float(sr)
    k0, k1 = words[w0][0], words[w1][-1]
    if k0 > 0 and timings[k0 - 1][0] == " ":
        k0 -= 1
    kept = [(ph, max(0.0, x + shift), min(y + shift, len(out) / float(sr))) for ph, x, y in timings[k0:k1 + 1]]
    info["cut"] = [round(i0 / float(sr), 4), round(i1 / float(sr), 4)]
    return out, kept, info


def stretch_scale(phonemes, blocks, norm):
    """{token index: factor} of a call's phonemes for the lines' "stretch" words: every token of the word's phoneme
    word but its punctuation. blocks = [(line index, first phoneme word, last phoneme word)]; a line with a stretch
    needs as many phoneme words as script words (raises NarrationError otherwise)."""
    text = " ".join(phonemes.split())
    pos = [[]]
    for k, ch in enumerate(text):
        if ch == " ":
            pos.append([])
        elif ch not in MARKS:
            pos[-1].append(k)
    scale = {}
    for i, a, b in blocks:
        line = norm["lines"][i]
        if not line.get("stretch"):
            continue
        script = N.words_of(line["text"])
        if b - a + 1 != len(script):
            raise N.NarrationError("line %d (%r): %d phoneme words for %d words, so the stretch cannot be placed: "
                                   "see --phonemes" % (i, line["text"], b - a + 1, len(script)))
        for j, word in enumerate(script):
            f = line["stretch"].get(N.letters(word))
            if f is not None:
                for k in pos[a + j]:
                    scale[k] = f
    return scale


def restress(phonemes, blocks, norm):
    """A call's phoneme string with the lines' "stress" words re-marked: the FIRST stress mark (ˈ or ˌ) of each such
    word's phoneme word becomes ˈ ("primary") or ˌ ("secondary"), one character for one, so the call keeps its
    tokens, its phoneme words and every stretch position. blocks as stretch_scale(); a line with a stress needs as
    many phoneme words as script words, and a stressed word a stress mark (raises NarrationError otherwise)."""
    words = " ".join(phonemes.split()).split(" ")
    for i, a, b in blocks:
        line = norm["lines"][i]
        if not line.get("stress"):
            continue
        script = N.words_of(line["text"])
        if b - a + 1 != len(script):
            raise N.NarrationError("line %d (%r): %d phoneme words for %d words, so the stress cannot be placed: "
                                   "see --phonemes" % (i, line["text"], b - a + 1, len(script)))
        for j, word in enumerate(script):
            want = line["stress"].get(N.letters(word))
            if want is None:
                continue
            pw = words[a + j]
            k = next((n for n, ch in enumerate(pw) if ch in STRESS), None)
            if k is None:
                raise N.NarrationError("line %d (%r): the voice's phonemes of %r (%s) carry no stress mark to change"
                                       % (i, line["text"], word, pw))
            words[a + j] = pw[:k] + STRESS_MARK[want] + pw[k + 1:]
    return " ".join(words)


def spoken_lines(norm):
    """(lines, where): every line the voice SPEAKS, in the spec's order: the laid-out lines with the CONTEXT lines
    (norm["context"], "context": True on each) put back where they were written; where[j] = the index in
    norm["lines"] of lines[j], None for a context line. Without context lines: (norm["lines"], [0, 1, ...])."""
    if not norm.get("context"):
        return norm["lines"], list(range(len(norm["lines"])))
    lines, where = [], []
    for k in range(len(norm["lines"]) + 1):
        for c in norm["context"]:
            if c["at"] == k:
                lines.append(dict(c, id=None, context=True))
                where.append(None)
        if k < len(norm["lines"]):
            lines.append(norm["lines"][k])
            where.append(k)
    return lines, where


def call_phonemes(eng, view, idx, voice):
    """(phonemes, blocks) of one call: the lines view["lines"][i] for i in idx (a phrase, or one line spoken from
    its own phonemes) joined, phonemised as one text, with their "stress" applied (restress); blocks = [(line index,
    first phoneme word, last phoneme word)]. Raises NarrationError when the lines' phoneme words alone do not add up
    to the call's (the phonemiser joins or splits a word across a line's edge)."""
    lines = [view["lines"][i] for i in idx]
    text = " ".join(line["spoken"] for line in lines)
    ph = " ".join(eng.phonemes(text, voice).split())
    counts = [len(eng.phonemes(line["spoken"], voice).split()) for line in lines]
    if sum(counts) != len(ph.split()):
        raise N.NarrationError("phrase %r: its lines have %s phoneme words alone and %d spoken together (the "
                               "phonemiser joins or splits words across a line's edge): see --phonemes"
                               % (lines[0].get("phrase"), counts, len(ph.split())))
    blocks, w = [], 0
    for i, n in zip(idx, counts):
        blocks.append((i, w, w + n - 1))
        w += n
    if any(line.get("stress") for line in lines):
        ph = restress(ph, blocks, view)
    return ph, blocks


def phrase_groups(norm):
    """[(phrase name or None, [line indices])]: the spec's phrases (consecutive lines with one "phrase" name) and,
    as groups of one with no name, the lines that are spoken alone."""
    out = []
    for i, line in enumerate(norm["lines"]):
        name = line.get("phrase")
        if name is not None and out and out[-1][0] == name:
            out[-1][1].append(i)
        else:
            out.append((name, [i]))
    return out


def phrase_takes(eng, norm, log=print):
    """The takes that are not the voice's own take of a line alone: {line index: (take, timings, info)} for every
    line of a PHRASE (its call spoken once, the line cut out of it: phrase_cut) and every STRETCHED or STRESSED line
    (spoken from its own phonemes, on the durctl model for a stretch). A line in neither is spoken by
    speak_sentence() as always. The CONTEXT lines of a phrase are spoken in its call and cut out like the others;
    their pieces are dropped (spoken_lines)."""
    out = {}
    voice = norm["voice"]
    full, where = spoken_lines(norm)
    view = norm if full is norm["lines"] else dict(norm, lines=full)

    def label(j):
        return "context" if where[j] is None else (full[j]["id"] or where[j])

    for name, idx in phrase_groups(view):
        lines = [full[i] for i in idx]
        if name is None and not (lines[0].get("stretch") or lines[0].get("stress")):
            continue
        t = time.time()
        speed = norm["speed"] * lines[0]["speed"]
        ph, blocks = call_phonemes(eng, view, idx, voice)
        scale = stretch_scale(ph, blocks, view)
        raw, timings = eng.speak_phonemes(ph, voice, speed, scale)
        if len(phoneme_words(timings)) != len(ph.split()):
            raise N.NarrationError("phrase %r: the take has %d phoneme words, its phonemes %d"
                                   % (name, len(phoneme_words(timings)), len(ph.split())))
        cache = {}
        for i, a, b in blocks:
            if name is None:                                         # a stretched line alone: the whole take
                take, kept, info = raw, timings, {}
            else:
                take, kept, info = phrase_cut(raw, timings, a, b, cache, settle=bool(full[i].get("settle")))
            info.update(phrase=name, words=[a, b], speed=speed)
            if scale:
                info["stretch"] = full[i].get("stretch")
            if full[i].get("stress"):
                info["stress"] = full[i]["stress"]
            out[i] = (take, kept, info)
        stretched = sorted(scale)
        stressed = ["%s %s" % (w_, m) for i in idx for w_, m in (full[i].get("stress") or {}).items()]
        log("  %s %s: %d line%s, one call of %d phonemes at speed %s in %.1f s%s%s%s"
            % ("phrase" if name is not None else "stretched line" if scale else "stressed line",
               name if name is not None else label(idx[0]), len(idx),
               "" if len(idx) == 1 else "s", len(ph), speed, time.time() - t,
               "" if not stretched else "; durations scaled on %d tokens (%s)" % (
                   len(stretched), ", ".join("%s x%s" % (w_, f) for i in idx for w_, f in
                                             (full[i].get("stretch") or {}).items())),
               "" if not stressed else "; stress %s" % ", ".join(stressed),
               "" if name is None else "; cut in the voice's silences at %s" % ", ".join(
                   "%s|%s %.0f ms (%g dB)" % (label(i), label(j),
                                              1000 * (out[j][2]["before"][1] - out[j][2]["before"][0]),
                                              out[j][2]["before"][2]) for i, j in zip(idx, idx[1:]))))
        if stressed:
            log("    phonemes given: %s" % ph)
        for i in idx:
            q = out[i][2].get("settle")
            if q:
                r = q["reset"]
                log("    settled %s: ends at %.4f s of the call (its silence from %.4f), faded over %.0f ms%s"
                    % (label(i), q["end"], out[i][2]["after"][0], 1000 * q["fade"],
                       "" if r is None else "; its pitch reset at %.4f s (%.0f -> %.0f Hz as spoken) held at %.1f Hz "
                       "from %.4f s" % (r["jump"], r["hold_hz"], r["jump_hz"], r["hold_hz"], r["from"])))
    return {where[j]: take for j, take in out.items() if where[j] is not None}


def synthesise(eng, norm, log=print):
    """Speak every sentence of a normalised spec: a list of speak_sentence() dicts whose 'clip' is levelled and
    limited to the delivery loudness (independently of the pauses) while 'spoken' stays as the voice made it,
    and the loudness report. The lines of a "phrase" are cut out of their call, a "stretch" is spoken on the durctl
    model (phrase_takes); with the spec's "levels" the level target, film gain and ceiling are those, not measured."""
    clips = []
    tape = norm.get("tape_speed", 1.0)
    takes = phrase_takes(eng, norm, log)
    for i, line in enumerate(norm["lines"]):
        t = time.time()
        lift = line.get("lift", 0.0)
        take = takes.get(i)
        c = speak_sentence(eng, line["text"], line["spoken"], norm["voice"], norm["speed"] * line["speed"], tape,
                           lift=lift, lift_word=N.lift_start(line["text"], line.get("lift_from")) if lift else None,
                           take=None if take is None else take[:2])
        if take is not None:
            c["phrase"] = take[2]
        if c["offset"] - c["onset"] > MAX_SENTENCE:
            raise SystemExit("sentence %d is %.1f s long (limit %.0f s): split it into two lines"
                             % (i, c["offset"] - c["onset"], MAX_SENTENCE))
        clips.append(c)
        log("  spoke %2d  %5.2f s in %4.1f s  level %6.1f dB  %s%s"
            % (i, c["clip_offset"] - c["clip_onset"], time.time() - t, c["raw_level"], line["spoken"],
               "" if tape == 1.0 else "  (spoken in %.2f s, played x %s)" % (c["offset"] - c["onset"], tape)))
        if lift:
            q = c["lift"]
            log("           lifted %+.2f st from %r: kept to its accent top at %.3f s, %.0f -> %.0f Hz (as delivered) "
                "by the end of voicing at %.3f s%s; samples %.3f-%.3f s of the sentence as spoken edited, none moved"
                % (lift, N.words_of(line["text"])[q["word"]], q["rise_start"], q["start_hz"] * tape, q["end_hz"] * tape,
                   q["end_of_voicing"], "" if q["creak_from"] >= q["end_of_voicing"] else
                   ", voiced through the creak from %.3f s" % q["creak_from"], q["edit_from"], q["edit_to"]))
    sr = clips[0]["sr"]                                              # (SR, or TAPE_SR for a film with a tape speed)
    # 1. one speech level for every sentence (a lifted one by its voice as spoken: the lift does not re-level it);
    #    the spec's "levels" give it (and the gain and ceiling below): kept from an earlier take, not measured
    levels = norm.get("levels")
    target = levels["speech_db"] if levels else float(np.median([c["raw_level"] for c in clips]))
    holds = [bool(line.get("gain")) for line in norm["lines"]]       # a line's "gain": raised, held (deliver_line)
    for c, line in zip(clips, norm["lines"]):
        c["level_gain"] = max(-LEVEL_RANGE, min(LEVEL_RANGE, target - c["raw_level"]))
        if line.get("gain"):                                         # (beyond LEVEL_RANGE: the spec asks for it)
            c["level_gain"] += line["gain"]
        c["clip"] = c["clip"] * 10 ** (c["level_gain"] / 20.0)
        if "clip_plain" in c:
            c["clip_plain"] = c["clip_plain"] * 10 ** (c["level_gain"] / 20.0)

    # 2. one gain for the film, then the limiter; measured on the sentences 0.35 s apart, whatever the film's pauses
    def canon(parts):
        gap = np.zeros(int(0.35 * sr))
        seq = [gap]
        for p in parts:
            seq += [p, gap]
        return np.concatenate(seq)

    # (measured on the sentences as the voice spoke them: gain and ceiling are those of the film without its lifts,
    #  so a lift changes no sample of any other sentence; the lifted ones then get the same gain and limiter)
    base = [c.get("clip_plain", c["clip"]) for c in clips]
    lufs0, tp0 = loudness(canon(base), sr)
    if levels:                                                       # given: one pass, nothing measured or moved
        gain, ceiling = levels["gain_db"], levels["ceiling_db"]
        out, curves = [], []
        for p, hold in zip(base, holds):
            y, g = deliver_line(p, gain, ceiling, sr, hold)
            out.append(y)
            curves.append(g)
        used = (gain, ceiling)
    else:
        gain, ceiling = TARGET_LUFS - lufs0, MAX_TRUE_PEAK - 0.5
        out, curves = base, [np.ones(1)]
        used = (gain, ceiling)                                       # the gain and ceiling `out` was made with
        for _ in range(8):
            out, curves = [], []
            used = (gain, ceiling)
            for p, hold in zip(base, holds):
                y, g = deliver_line(p, gain, ceiling, sr, hold)
                out.append(y)
                curves.append(g)
            lufs, tp = loudness(canon(out), sr)
            if tp > MAX_TRUE_PEAK - 0.05:
                ceiling -= (tp - (MAX_TRUE_PEAK - 0.05)) + 0.1
                continue
            if abs(lufs - TARGET_LUFS) <= 0.05:
                break
            gain += TARGET_LUFS - lufs
    allg = np.concatenate(curves)
    for c, y, hold in zip(clips, out, holds):
        if hold:                                                     # what the hold took off its peaks (its report)
            _x, held = limit(c.get("clip_plain", c["clip"]) * 10 ** (used[0] / 20.0), 10 ** (used[1] / 20.0), sr,
                             window=LINE_HOLD)
            c["held_db"] = -db(float(held.min()))
        if "clip_plain" in c:                                        # a lifted sentence: exactly what its plain take
            ylift, _g = deliver_line(c["clip"], used[0], used[1], sr, hold)                      # got in `out`
            d = np.flatnonzero(ylift != y)                           # where the delivery really differs from it
            c["lift_differs"] = None if not len(d) else (int(d[0]), int(d[-1]))
            y = ylift
        c["clip"] = y
        c["level"] = speech_level(y, sr)
    report = {"target_lufs": round(TARGET_LUFS, 2), "programme_target_lufs": PROGRAMME_LUFS,
              "max_true_peak_db": MAX_TRUE_PEAK, "before_lufs": round(lufs0, 2), "before_true_peak_db": round(tp0, 2),
              "gain_db": round(gain, 2), "limiter_ceiling_db": round(ceiling, 2),
              "max_gain_reduction_db": round(-db(float(allg.min())), 2),
              "share_limited_over_1db": round(float(np.mean(allg < 10 ** (-1 / 20.0))), 4),
              "share_limited_over_3db": round(float(np.mean(allg < 10 ** (-3 / 20.0))), 4),
              "sentence_level_gain_db": [round(c["level_gain"], 2) for c in clips],
              "sentence_level_db": [round(c["level"], 2) for c in clips]}
    if levels:
        report["levels_given"] = {"speech_db": levels["speech_db"], "gain_db": levels["gain_db"],
                                  "ceiling_db": levels["ceiling_db"]}
    if any(holds):                                                   # (the film's limiter is max_gain_reduction_db)
        report["line_gain"] = [{"line": i, "id": norm["lines"][i]["id"], "gain_db": norm["lines"][i]["gain"],
                                "held_db": round(c["held_db"], 2)} for i, c in enumerate(clips) if holds[i]]
    return clips, report


def deliver_line(p, gain_db, ceiling_db, sr, hold=False):
    """A levelled sentence through the film's gain and limiter: (samples, the limiter's gain curve). With `hold` (a
    line with a "gain") it is first held under the same ceiling by limit() with LINE_HOLD's reach, a level contour
    over about 80 ms instead of the limiter's dip of about two pitch periods: raised by its "gain", the line comes up
    where it has headroom (its soft syllables) and its peaks stay at the ceiling, so the limiter finds nothing left to
    do on it (measured: Lava Chicken's b03b). Without `hold`: limit(p * gain, ceiling) as every sentence always was."""
    x = p * 10 ** (gain_db / 20.0)
    if hold:
        x, _held = limit(x, 10 ** (ceiling_db / 20.0), sr, window=LINE_HOLD)
    return limit(x, 10 ** (ceiling_db / 20.0), sr)


def layout(norm, clips):
    """Place the sentence clips on the film's time line: (samples at clips[0]['sr'], [(onset, offset) of each
    sentence in seconds], duration). The first sound is at `lead`; each sentence starts `pause` after the sound of
    the one before ends. These are seconds of FILM time: a tape speed shortens the sentences, never the pauses.
    A line with a "start" starts exactly there (the pause before it is what is left: at least 0.05 s)."""
    fps = norm["fps"]
    sr = clips[0]["sr"]
    t = norm["lead"]
    spans = []
    for i, (line, c) in enumerate(zip(norm["lines"], clips)):
        if line.get("start") is not None:
            if line["start"] < spans[-1][1] + 0.05 - 1e-9:
                raise N.NarrationError("line %d (%r) has \"start\" %.4f s, but the line before it ends at %.4f s: "
                                       "it needs at least 0.05 s more" % (i, line["text"], line["start"], spans[-1][1]))
            t = line["start"]
        dur = c["clip_offset"] - c["clip_onset"]
        spans.append((t, t + dur))
        t += dur + line["pause"]
    end = spans[-1][1] + norm["tail"]
    frames = int(math.ceil(end * fps - 1e-6))
    duration = frames / float(fps)
    out = np.zeros(int(round(duration * sr)), dtype=np.float64)
    for (t0, _t1), c in zip(spans, clips):
        a = int(round((t0 - c["clip_onset"]) * sr))
        seg = c["clip"]
        lo, hi = max(0, a), min(len(out), a + len(seg))
        out[lo:hi] += seg[lo - a:hi - a]                             # margins may overlap in a short pause: they add
    return out, spans, duration


def clear_onsets(audio, sr=SR, quiet=0.100, clear_db=CLEAR_DB):
    """Every time the voice comes back CLEARLY in a finished audio file: the start of each 10 ms frame within
    `clear_db` of the file's loudest frame that follows at least `quiet` seconds without such a frame (the file's
    beginning counts as quiet). No model, no recogniser and none of the narrator's word times are involved: this
    is what the json's word starts are checked against, in the delivered wav and in the encoded mp4."""
    rms, hop = frame_rms(audio, sr)
    if len(rms) == 0 or rms.max() <= 0:
        return np.zeros(0)
    loud = np.flatnonzero(rms >= rms.max() * 10 ** (clear_db / 20.0)) * hop
    if len(loud) == 0:
        return loud
    first = np.concatenate([[True], np.diff(loud) >= quiet])
    return loud[first]


def after_silence(words, quiet=0.100):
    """Indices of the words (dicts or objects with start / end) that start after `quiet` seconds or more without a
    word: the first word, the first word of every sentence, every word after a pause inside a sentence."""
    get = (lambda w, k: w[k]) if words and isinstance(words[0], dict) else getattr
    return [i for i, w in enumerate(words) if i == 0 or get(w, "start") - get(words[i - 1], "end") >= quiet - 1e-6]


def check_onsets(words, audio, sr=SR, quiet=0.100):
    """The word starts of a narration against its delivered audio: for every word that starts after a silence, how
    long after its `start` the voice is clearly audible (clear_onsets; the nearest one from 250 ms before to 450 ms
    after). Returns {'words', 'median_ms', 'min_ms', 'max_ms', 'within_1_frame', 'within_2_frames', 'not_found',
    'rows': [(word index, text, start, clearly audible or None)], 'far': rows more than 2 frames off}."""
    on = clear_onsets(audio, sr, quiet)
    get = (lambda w, k: w[k]) if words and isinstance(words[0], dict) else getattr
    rows = []
    for i in after_silence(words, quiet):
        t = get(words[i], "start")
        near = on[(on >= t - 0.25) & (on <= t + 0.45)]
        rows.append((i, get(words[i], "text"), round(float(t), 4),
                     round(float(near[np.argmin(np.abs(near - t))]), 4) if len(near) else None))
    d = np.array([r[3] - r[2] for r in rows if r[3] is not None]) * 1000.0
    out = {"words": len(rows), "not_found": sum(r[3] is None for r in rows), "rows": rows,
           "far": [r for r in rows if r[3] is not None and abs(r[3] - r[2]) > 2 * FRAME + 1e-6]}
    if len(d):
        out.update(median_ms=round(float(np.median(d)), 1), min_ms=round(float(d.min()), 1), max_ms=round(float(d.max()), 1),
                   within_1_frame=int(np.sum(np.abs(d) <= 1000 * FRAME + 1e-6)),
                   within_2_frames=int(np.sum(np.abs(d) <= 2000 * FRAME + 1e-6)))
    return out


def lift_lines_spec(spec, lift_lines):
    """The spec with question lifts set on some lines: lift_lines = {line id or index: (semitones, word or None)}
    (--lift-line). Raises NarrationError for a line that does not exist."""
    spec = dict(spec)
    lines = []
    for i, line in enumerate(spec.get("lines") or []):
        if isinstance(line, str):
            line = {"text": line}
        elif isinstance(line, (list, tuple)) and len(line) == 2:
            line = {"text": line[0], "pause": line[1]}
        lines.append(dict(line))
    known = {str(i): i for i in range(len(lines))}
    known.update({str(line.get("id")): i for i, line in enumerate(lines) if line.get("id") is not None})
    for key, (st, word) in lift_lines.items():
        if str(key) not in known:
            raise N.NarrationError("--lift-line %s: no line has that id or index (ids: %s)"
                                   % (key, ", ".join(sorted(k for k in known if not k.isdigit()))))
        line = lines[known[str(key)]]
        line["lift"] = st
        if word:
            line["lift_from"] = word
        else:
            line.pop("lift_from", None)
    spec["lines"] = lines
    return spec


def narrate(film, eng, voice=None, speed=None, log=print, second_opinion=True, tape=None, lift_lines=None):
    """Build the narration of a film from its NARRATION spec. With `voice` / `speed` / `tape` (a tape speed; 1.0
    turns the film's own off) / `lift_lines` ({line id or index: (semitones, word or None)}: question lifts, see
    lift_lines_spec) the result is a listening copy under out/test (the committed narration always follows the
    film's own spec). Returns the json dict."""
    spec = N.read_spec(film)
    audition = voice is not None or speed is not None or tape is not None or bool(lift_lines)
    if audition:
        spec = dict(spec)
        if voice:
            spec["voice"] = voice
        if speed:
            spec["speed"] = speed
        if tape is not None:
            spec["tape_speed"] = tape
        if lift_lines:
            spec = lift_lines_spec(spec, lift_lines)
    norm = N.normalise(spec)
    k = norm.get("tape_speed", 1.0)
    name = N.film_name(film)
    if eng.want_timed and not eng.timed:
        # (refused, not warned about: timed by the recogniser alone, words inside speech start about 115 ms early
        # and one pause in four goes to the wrong word, and nothing downstream would show it)
        raise SystemExit("[narrate] %s is missing in %s: the words cannot be timed from the voice model.\n"
                         "          Make it once with  $TTS tools/narrate.py --make-timed-model  (needs `pip install onnx`; "
                         "tools/setup_tts.sh does both),\n          or pass --recogniser-only to time the words with "
                         "the recogniser alone (several frames less exact)." % (KOKORO_TIMED, MODELS))
    log("[narrate] %s: %d sentences, voice %s, speed %s%s"
        % (name, len(norm["lines"]), norm["voice"], norm["speed"],
           "" if k == 1.0 else ", played x %s with the pitch up (tape speed): timed as spoken, then every time / %s"
           % (k, k)))
    for i, line in enumerate(norm["lines"]):
        risky = N.spoken_risks(line["text"])
        if risky:
            log("[narrate]   CHECK how sentence %d is said (%s): %s\n[narrate]       %s\n[narrate]       write it in "
                "words, or respell it with \"say\", if that is not what you mean"
                % (i, ", ".join("%r is %s" % r for r in risky), line["spoken"], eng.phonemes(line["spoken"], norm["voice"])))
    t_start = time.time()
    clips, loud = synthesise(eng, norm, log)
    if not eng.timed:
        log("[narrate]   WARNING: --recogniser-only: the words are timed by the recogniser alone (measured: about "
            "115 ms early inside speech, one pause in four given to the wrong word)")
    audio, spans, duration = layout(norm, clips)
    sr = clips[0]["sr"]
    words, sentences, estimated, guarded = [], [], [], []
    for i, (line, c, (s0, s1)) in enumerate(zip(norm["lines"], clips, spans)):
        script = N.words_of(line["text"])
        if eng.timed and c["model"] is None:
            log("[narrate]   sentence %d: the voice was given %d words for %d script words (a respelling in 'say' "
                "must stay one word): timed by the recogniser" % (i, len(N.words_of(line["spoken"])), len(script)))
        timed = time_clip(eng, c, script, second_opinion=second_opinion)     # on the clip AS SPOKEN, never the limited one

        def film_time(t, c=c, s0=s0):
            """A time measured on the sentence as spoken -> film seconds (with a tape speed: divided by it)."""
            return round(s0 + to_clip(c, t) - c["clip_onset"], 4)

        first = len(words)
        for text, caption, tw in zip(script, N.caption_forms(script), timed):
            entry = {"text": text, "caption": caption, "start": film_time(tw["start"]), "end": film_time(tw["end"]),
                     "sentence": i, "source": tw["source"], "estimated": tw["estimated"]}
            if tw.get("second") is not None:                         # the recogniser's start, for the record
                entry["second"] = film_time(tw["second"])
                entry["second_source"] = tw["second_source"]
            if tw["estimated"]:
                estimated.append(len(words))
            if tw.get("guarded"):
                lo, hi, used = (film_time(v) for v in tw["guarded"])
                guarded.append({"word": len(words), "text": text, "sound_returns": lo, "clearly_audible": hi, "start": used})
            words.append(entry)
        nxt = norm["lines"][i + 1] if i + 1 < len(norm["lines"]) else None
        sentences.append({"index": i, "id": line["id"], "text": line["text"], "spoken": line["spoken"],
                          "start": round(s0, 4), "end": round(s1, 4),
                          "pause_after": line["pause"] if nxt is None or nxt.get("start") is None
                          else round(spans[i + 1][0] - s1, 4),
                          "speed": line["speed"], "first_word": first, "last_word": len(words) - 1})
        if c.get("phrase"):                                          # (seconds of the call as spoken)
            q = c["phrase"]
            sentences[-1]["phrase"] = {k: q[k] for k in ("phrase", "words", "speed", "cut", "before", "after", "stretch",
                                                         "stress", "settle") if q.get(k) is not None}
        if line.get("start") is not None:
            sentences[-1]["start_given"] = line["start"]
        if line.get("gain"):                                         # (dB: the line's own level move, its hold)
            sentences[-1]["gain"] = {"db": line["gain"], "level_gain_db": round(c["level_gain"], 2),
                                     "held_db": round(c["held_db"], 2)}
        if c.get("lift"):                                            # (film seconds; Hz as delivered)
            q = c["lift"]
            sentences[-1]["lift"] = {
                "semitones": q["semitones"], "from_word": first + q["word"], "from": script[q["word"]],
                "rise_start": film_time(q["rise_start"]), "end_of_voicing": film_time(q["end_of_voicing"]),
                "creak_voiced_from": None if q["creak_from"] >= q["end_of_voicing"] else film_time(q["creak_from"]),
                "start_hz": round(q["start_hz"] * c["tape"], 1), "end_hz": round(q["end_hz"] * c["tape"], 1),
                "vocoded": [film_time(q["edit_from"]), film_time(q["edit_to"])]}
            # every delivered sample that differs from the sentence without its lift, by however little, lies in
            # "edited" (the tape's resampler spreads the vocoded span by about 3 ms; rounded outwards)
            d = c.get("lift_differs")
            a = int(round((s0 - c["clip_onset"]) * sr))                # where layout() put the clip's first sample
            sentences[-1]["lift"]["edited"] = None if d is None else [
                math.floor((a + d[0]) / float(sr) * 1e4) / 1e4, math.ceil((a + d[1] + 1) / float(sr) * 1e4) / 1e4]
    for a, b in zip(words, words[1:]):                               # rounding must not break the order
        if b["start"] < a["end"]:
            b["start"] = a["end"]
    lufs, tp = loudness(audio, sr)
    loud.update(integrated_lufs=round(lufs, 2), true_peak_db=round(tp, 2), programme_lufs=round(lufs + 3.01, 2))
    if tp > MAX_TRUE_PEAK or abs(lufs - TARGET_LUFS) > 0.6:
        log("[narrate]   WARNING: the file measures %.2f LUFS, true peak %.2f dBTP (wanted %.1f +- 0.6, under %.1f)"
            % (lufs, tp, TARGET_LUFS, MAX_TRUE_PEAK))
    # the word starts against the DELIVERED samples: where the voice is clearly audible after every silence
    check = check_onsets(words, audio, sr)
    if audition:
        lifted = "" if not lift_lines else "_lift" + "_".join(
            "%s%s%s" % (key, ("%g" % st).replace(".", "p"), "" if not w else "-" + N.letters(w)) for key, (st, w) in lift_lines.items())
        wav = os.path.join(OUT_TEST, "narrate_%s_%s%s%s%s.wav" % (name, norm["voice"], "" if not speed else "_x%s" % speed,
                                                                "" if tape is None else "_t%s" % k, lifted))
    else:
        wav = N.wav_path(name)
    write_wav(wav, audio, sr)
    speech = sum(s1 - s0 for s0, s1 in spans)
    overall = len(words) / max(spans[-1][1] - spans[0][0], 1e-6)
    data = {
        "film": name, "json_version": JSON_VERSION, "spec_hash": N.spec_hash(norm), "spec": norm,
        "voice": norm["voice"], "lang": eng.lang(norm["voice"]), "speed": norm["speed"], "tape_speed": k,
        "sample_rate": sr, "channels": 1, "fps": norm["fps"],
        "duration": round(duration, 6), "frames": int(round(duration * norm["fps"])),
        "lead": norm["lead"], "tail": round(duration - spans[-1][1], 4),
        "speech_seconds": round(speech, 3), "words_per_second_speaking": round(len(words) / speech, 3),
        "words_per_second_overall": round(overall, 3),
        "timing": "model" if eng.timed else "recogniser",
        "loudness": loud, "wav": os.path.basename(wav), "wav_sha1": N.file_sha1(wav),
        "sentences": sentences, "words": words, "estimated_words": estimated, "guarded_words": guarded,
        "onset_check": {k: v for k, v in check.items() if k != "rows"}, "tools": eng.versions(),
    }
    js = wav[:-4] + ".json"
    tmp = js + ".part"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, js)
    bad = [c for c in (w["caption"] for w in words) if any(ord(ch) > 126 or ord(ch) < 32 for ch in c)]
    log("[narrate] %s: %.2f s (%d frames at %d fps), %d words, %.2f words/s while speaking, %.2f overall; "
        "wav %d Hz, %.1f LUFS mono = %.1f LUFS as the film's dual mono, true peak %.1f dBTP (limiter took up to %.1f dB, "
        "over 3 dB on %.1f %% of the samples); timing by %s, %d words estimated%s; %.0f s"
        % (name, duration, data["frames"], norm["fps"], len(words), data["words_per_second_speaking"],
           overall, sr, lufs, lufs + 3.01, tp, loud["max_gain_reduction_db"], 100 * loud["share_limited_over_3db"],
           data["timing"], len(estimated),
           (": " + ", ".join("%d %r" % (k, words[k]["text"]) for k in estimated)) if estimated else "",
           time.time() - t_start))
    # the length against one minute: what the words cost in frames to render
    room = MINUTE - norm["lead"] - norm["tail"]
    fit = int(room * overall)
    if duration > MINUTE + OVER:
        log("[narrate]   LENGTH: %.1f s is %.1f s over one minute (%d more frames to render). At this pace (%.2f "
            "words/s with the pauses) one minute holds about %d words: this script has %d, cut about %d words or "
            "shorten pauses" % (duration, duration - MINUTE, int(round((duration - MINUTE) * norm["fps"])), overall,
                                fit, len(words), len(words) - fit))
    elif duration < MINUTE - SHORT:
        log("[narrate]   LENGTH: %.1f s is %.1f s SHORT of one minute (%d frames). At this pace (%.2f words/s with "
            "the pauses) one minute holds about %d words: this script has %d, add about %d words or open the pauses "
            "by about %.1f s in all" % (duration, MINUTE - duration, data["frames"], overall, fit, len(words),
                                        max(0, fit - len(words)), MINUTE - duration))
    else:
        log("[narrate]   length: %.1f s; at this pace (%.2f words/s with the pauses) one minute holds about %d words"
            % (duration, overall, fit))
    if guarded:
        log("[narrate]   %d word(s) start where the voice model says, because the first sound after the pause was not "
            "clearly a word within %d ms (a murmur or a breath): %s"
            % (len(guarded), round(1000 * ONSET_REACH),
               ", ".join("%r at %.3f s (sound from %.3f, clear at %.3f)" % (g["text"], g["start"], g["sound_returns"],
                                                                            g["clearly_audible"]) for g in guarded)))
    if check.get("median_ms") is not None:
        log("[narrate]   delivered audio: %d words start after a silence; the voice is clearly audible (%d dB under the "
            "loudest frame) %.0f ms after the json's start in the median, %.0f .. %.0f ms; %d within one frame, %d "
            "within two%s" % (check["words"], round(CLEAR_DB), check["median_ms"], check["min_ms"], check["max_ms"],
                              check["within_1_frame"], check["within_2_frames"],
                              "" if not check["not_found"] else "; %d not found" % check["not_found"]))
    if check["far"] or check["not_found"]:
        log("[narrate]   CHECK these word starts by ear or on a spectrogram, the delivered audio disagrees by more "
            "than two frames: " + ", ".join("%r json %.3f s, clearly audible %s" % (r[1], r[2], "%.3f s" % r[3] if r[3] is not None else "nowhere near")
                                            for r in check["far"] + [r for r in check["rows"] if r[3] is None]))
    seconds = [w for w in words if "second" in w and not w["estimated"] and w["second_source"] != "estimated"]
    if seconds:
        d = np.array([w["second"] - w["start"] for w in seconds]) * 1000.0
        log("[narrate]   second opinion (recogniser) on %d words: median |difference| %.0f ms, %d%% within one "
            "frame, %d%% within two; largest %+.0f ms"
            % (len(d), float(np.median(np.abs(d))), round(100 * float(np.mean(np.abs(d) <= 1000 * FRAME))),
               round(100 * float(np.mean(np.abs(d) <= 2000 * FRAME))), float(d[np.argmax(np.abs(d))])))
        # the recogniser runs EARLY inside speech (--selftest: it hears a word start while the one before is still
        # sounding), so only the other direction, or a very large difference, is worth a second look
        far = [w for w in seconds if w["second"] - w["start"] > 0.10 or w["second"] - w["start"] < -0.30]
        if far:
            log("[narrate]   CHECK: the recogniser puts these words more than 100 ms later or 300 ms earlier: "
                + ", ".join("%r (%+.0f ms)" % (w["text"], 1000 * (w["second"] - w["start"])) for w in far))
    if bad:
        log("[narrate]   WARNING: captions with characters the Minecraft font page lacks: %s" % sorted(set(bad)))
    log("[narrate] wrote %s and %s" % (os.path.relpath(wav, ROOT), os.path.relpath(js, ROOT)))
    return data


def make_timed_model(log=print):
    """Write kokoro-v1.0.timed.onnx beside kokoro-v1.0.onnx: the same network with the duration predictor's
    result (frames per phoneme: Div by speed -> Round -> Clip -> Cast -> Gather, the tensor its CumSum reads)
    exposed as a second output named 'duration', which kokoro-onnx turns into phoneme timings. Needs the `onnx`
    package (pip install onnx; not needed afterwards). The audio output is untouched (checked: bit-identical)."""
    try:
        import onnx
        from onnx import TensorProto, helper
    except ImportError:
        raise SystemExit("the `onnx` package is needed once for this: pip install onnx (or put it on PYTHONPATH)")
    src, dst = os.path.join(MODELS, KOKORO_ONNX), os.path.join(MODELS, KOKORO_TIMED)
    model = onnx.load(src)
    g = model.graph
    if any(o.name == "duration" for o in g.output):
        raise SystemExit("%s already has a duration output" % src)
    readers = {}
    for node in g.node:
        for name in node.input:
            readers.setdefault(name, []).append(node)
    div = [node for node in g.node if node.op_type == "Div" and "speed" in node.input]
    if len(div) != 1:
        raise SystemExit("expected one Div by the speed input in the graph, found %d: not the model this was written for" % len(div))
    cur, prev, chain = div[0], None, ["Div"]
    while cur.op_type != "CumSum":
        nxt = readers.get(cur.output[0], [])
        if len(nxt) != 1:
            raise SystemExit("unexpected graph after the speed division (%s): not the model this was written for" % chain)
        prev, cur = cur, nxt[0]
        chain.append(cur.op_type)
    if chain != ["Div", "Round", "Clip", "Cast", "Gather", "CumSum"]:
        raise SystemExit("unexpected duration chain %s: not the model this was written for" % chain)
    g.node.append(helper.make_node("Identity", [prev.output[0]], ["duration"], name="expose_duration"))
    g.output.append(helper.make_tensor_value_info("duration", TensorProto.INT64, ["tokens_with_pads"]))
    onnx.save(model, dst + ".part")
    os.replace(dst + ".part", dst)
    plain, timed = Engines(2, timed=False), Engines(2, timed=True)
    text = "In this bastion, I'm the only one who doesn't like gold."
    a, none = plain.speak(text, N.DEFAULT_VOICE)
    b, timings = timed.speak(text, N.DEFAULT_VOICE)
    same = none is None and timings is not None and len(a) == len(b) and float(np.abs(a - b).max()) == 0.0
    log("[narrate] wrote %s (duration tensor %s); audio identical to %s: %s; %d phoneme timings for the test sentence"
        % (dst, prev.output[0], KOKORO_ONNX, same, len(timings or [])))
    if not same:
        raise SystemExit("the timed model does not reproduce the audio of the original")
    return dst


# ---------------------------------------------------------------------------------------------------------------
# measurements
# ---------------------------------------------------------------------------------------------------------------

PACING_TEXT = [
    "In this village, everyone is afraid of the player.",
    "He builds farms out of iron golems.",
    "I watched him do it.",
    "First he trapped three villagers at the top of a tower.",
    "Then he put a zombie where they could see it.",
    "They got scared, so a golem came to protect them.",
    "It fell straight into the lava.",
    "My dad says we should not look up.",
    "But I look up every single night.",
    "Tonight, I am going to climb.",
    "Somebody has to open that trapdoor.",
    "And I am the only one small enough to fit.",
]

TEST_SENTENCES = [
    "In this village, everyone is afraid of the player.",
    "He makes farms out of our iron golems.",
    "The villagers get trapped at the top, and the golems fall into the lava.",
    "I am just a baby villager, but I saw everything.",
    "In this town, everyone is musical except me.",
    "The biggest Crammy party is today, and I never have anything to perform.",
    "Steve plays the note blocks, and Alex sings.",
    "Even the jukebox has more talent than I do.",
    "Tonight at the Crammys, I finally found my sound.",
    "In this town, everyone wants to get ripped.",
    "There's a chicken farm, and a cow farm for protein shakes.",
    "But I'm a redstoner.",
    "They laughed at my pistons and my sticky trapdoors.",
    "Then one night, the raid came.",
    "One of my traps saved the whole village.",
    "Now the gym bros carry my redstone for me.",
    "In this town, the player has an underground base.",
    "My dad got taken down there last week.",
    "It's a villager trading hall.",
    "They turn villagers into zombies, then cure them for better trades.",
    "He came back selling Mending for one emerald.",
    "He doesn't remember my name.",
    "In this town, the player used to protect us.",
    "But one day he went into the woods, wearing his best armor.",
    "Now he just stands around and watches us.",
    "His eyes are white, and he never blinks.",
    "The grown-ups call him Herobrine.",
    "I don't think he is our player anymore.",
    "In this bastion, I'm the only one who doesn't like gold.",
    "The speedrunners trap piglins in holes to trade with them.",
    "They throw gold ingots, and my brothers throw back ender pearls.",
    "I'm a piglin brute, and I don't trade.",
    "I just keep attacking him.",
    "Every new world, there he is again, with his bucket and his boat.",
    "He needs twelve pearls, and I need him gone.",
    "His speedrun died at fourteen minutes, and I did that.",
    "Netherite armor doesn't scare me.",
    "He respawned, looked at me, and quit the game.",
    "Creepers, zombies and skeletons don't come here anymore.",
    "The redstoner's pickaxe had Mending and Unbreaking three.",
    "Why does nobody ask the villagers what they want?",
    "Wait... is that an enderman holding my bed?",
    "Obsidian, cobblestone, and a bucket of lava: that's all it took.",
    "We count who made it home, and tonight, somebody didn't.",
]


def voices_report(eng, names, log=print, tape=1.0):
    """Pace of each voice at speed 1.0 on PACING_TEXT, sentence by sentence with the default pauses; with a tape
    speed, the sentences as a film delivers them (played that much faster, the pauses as they are)."""
    pause, lead, tail = N.DEFAULTS["pause"], N.DEFAULTS["lead"], N.DEFAULTS["tail"]
    n_words = sum(len(N.words_of(s)) for s in PACING_TEXT)
    rows = []
    for v in names:
        speech, f0 = 0.0, []
        for s in PACING_TEXT:
            c = speak_sentence(eng, s, N.spoken_text(s), v, 1.0, tape)
            speech += c["clip_offset"] - c["clip_onset"]
            f0.append(pitch(c["clip"], c["sr"]))
        speaking = n_words / speech
        overall = n_words / (speech + (len(PACING_TEXT) - 1) * pause)
        fit = (60.0 - lead - tail) * overall
        rows.append({"voice": v, "tape_speed": tape, "words_per_second_speaking": round(speaking, 2),
                     "words_per_second_with_pauses": round(overall, 2), "words_in_60s": int(fit),
                     "median_pitch_hz": round(float(np.median([f for f in f0 if f > 0])), 0)})
        log("  %-11s %.2f words/s while speaking, %.2f with the default %.2f s pauses -> %3d words in 60 s "
            "(lead %.1f, tail %.1f); pitch %3.0f Hz%s" % (v, speaking, overall, pause, fit, lead, tail,
                                                          rows[-1]["median_pitch_hz"],
                                                          "" if tape == 1.0 else "  (played x %s)" % tape))
    return {"text_words": n_words, "sentences": len(PACING_TEXT), "tape_speed": tape, "voices": rows}


def paragraph_check(eng, voice, log=print, tape=1.0):
    """Sentence-by-sentence synthesis against one whole-paragraph synthesis of the same six sentences: speech
    level, pitch and pace of every sentence in both, the pauses the model makes on its own, and the joins. With a
    tape speed both are measured as DELIVERED (played that much faster): the paragraph's own pauses are then the
    voice's pauses played fast (divided by it), while a film's pauses stay seconds of film time."""
    text = PACING_TEXT[:6]
    norm = N.normalise(dict({"voice": voice, "lines": text}, **({} if tape == 1.0 else {"tape_speed": tape})))
    clips, _loud = synthesise(eng, norm, log=lambda *_: None)
    audio, spans, _dur = layout(norm, clips)
    sr = clips[0]["sr"]                                             # (TAPE_SR with a tape speed)
    own = {"level": [speech_level(c["clip"], sr) for c in clips], "pitch": [pitch(c["clip"], sr) for c in clips],
           "rate": [len(N.words_of(s)) / (c["clip_offset"] - c["clip_onset"]) for s, c in zip(text, clips)]}
    # the joins: the loudest sample within 15 ms of where one clip's margin ends and the next begins, and the
    # largest step between neighbouring samples there, against the largest step inside speech
    step = np.abs(np.diff(audio))
    edge_peak, edge_step = 0.0, 0.0
    for (_a0, a1), (b0, _b1) in zip(spans, spans[1:]):
        for t in (a1 + POST, b0 - PRE):
            k = int(round(t * sr))
            lo, hi = max(0, k - int(0.015 * sr)), min(len(audio) - 1, k + int(0.015 * sr))
            edge_peak = max(edge_peak, float(np.abs(audio[lo:hi]).max()))
            edge_step = max(edge_step, float(step[lo:hi].max()))
    whole = speak_sentence(eng, " ".join(text), " ".join(N.spoken_text(s) for s in text), voice, 1.0, tape)
    words = [w for s in text for w in N.words_of(s)]
    timed = time_clip(eng, whole, words, second_opinion=whole["model"] is None)
    para = {"level": [], "pitch": [], "rate": [], "pauses": []}
    k, prev_end = 0, None
    for s in text:
        n = len(N.words_of(s))
        t0, t1 = to_clip(whole, timed[k]["start"]), to_clip(whole, timed[k + n - 1]["end"])   # (as delivered)
        seg = whole["clip"][int(t0 * sr):int(t1 * sr)]
        para["level"].append(speech_level(seg, sr))
        para["pitch"].append(pitch(seg, sr))
        para["rate"].append(n / (t1 - t0))
        if prev_end is not None:
            para["pauses"].append(t0 - prev_end)
        prev_end = t1
        k += n

    def spread(v):
        return float(max(v) - min(v))

    res = {
        "voice": voice, "sentences": len(text), **({} if tape == 1.0 else {"tape_speed": tape}),
        "level_db": {"sentence_by_sentence": [round(x, 1) for x in own["level"]], "paragraph": [round(x, 1) for x in para["level"]]},
        "level_spread_db": {"sentence_by_sentence": round(spread(own["level"]), 2), "paragraph": round(spread(para["level"]), 2)},
        "pitch_hz": {"sentence_by_sentence": [round(x) for x in own["pitch"]], "paragraph": [round(x) for x in para["pitch"]]},
        "pitch_spread_semitones": {
            "sentence_by_sentence": round(12 * math.log2(max(own["pitch"]) / min(own["pitch"])), 2),
            "paragraph": round(12 * math.log2(max(para["pitch"]) / min(para["pitch"])), 2)},
        "words_per_second": {"sentence_by_sentence": [round(x, 2) for x in own["rate"]], "paragraph": [round(x, 2) for x in para["rate"]]},
        "paragraph_own_pauses_s": [round(p, 2) for p in para["pauses"]],
        "join_peak_dbfs": round(db(edge_peak), 1), "join_largest_step_dbfs": round(db(edge_step), 1),
        "speech_largest_step_dbfs": round(db(float(step.max())), 1),
    }
    for key, val in res.items():
        log("  %-26s %s" % (key, val))
    return res


def _stats(errs):
    """Summary of signed errors in seconds: absolute median / mean / p90 / max in ms, shares within 1 and 2 frames,
    and the share that is LATE by more than a frame (positive = later than the reference)."""
    e = np.asarray(errs, dtype=np.float64)
    if len(e) == 0:
        return {"n": 0}
    a = np.abs(e) * 1000.0
    return {"n": int(len(a)), "median_ms": round(float(np.median(a)), 1), "mean_ms": round(float(a.mean()), 1),
            "p90_ms": round(float(np.percentile(a, 90)), 1), "max_ms": round(float(a.max()), 1),
            "signed_mean_ms": round(1000 * float(e.mean()), 1),
            "within_1_frame": round(float(np.mean(a <= 1000 * FRAME + 1e-6)), 3),
            "within_2_frames": round(float(np.mean(a <= 2000 * FRAME + 1e-6)), 3),
            "late_over_1_frame": round(float(np.mean(e > FRAME + 1e-9)), 3)}


def selftest(eng, voice, part_seconds, log=print, tape=1.0):
    """Timing accuracy on TEST_SENTENCES, measured ON THE PATH A FILM TAKES, cached step by step
    (out/test/narrate_selftest_<voice>.json), so the command can be run again until everything is done.
    With a tape speed (tape != 1.0; cache and report narrate_selftest_<voice>_t<tape>*) every step runs on the FAST
    voice a film with that "tape_speed" delivers: the films are spoken with it, the recogniser hears the sped-up
    clips (A, B, C, E), and every time is in delivered seconds. T adds the word starts against the recogniser on
    the fast audio and against the sound measured on it, in frames, and the recogniser on the fast voice against
    the same recogniser on the voice as spoken (how much worse it hears the fast, high voice).
      F  the film path. The sentences are spoken as four films of eleven: synthesise() (levelled and limited
         together to the delivery loudness), layout(), every word timed by time_clip(), exactly as narrate() does.
         Then two checks no word time of the narrator enters: in the DELIVERED samples of each film, where the
         voice is clearly audible after every silence (check_onsets) against the word that starts there; and the
         same sentences timed on the limited delivery clip instead of the spoken one (what the narrator first did,
         putting words on the murmur of the pauses): the difference must stay small now that word_onset() guards.
      A  the voice model's phoneme timing against the SOUND, on those films: after every pause (and at the
         sentence start) the first sound is measured on the samples. Then the final timing (model + energy)
         against the recogniser's (forced alignment + energy), word by word.
      B  ground truth for the recogniser: the sentence synthesised in pieces of 2-4 words, each cut to its exact
         first and last sound and joined, alternately with NO gap and with a 250 ms gap. Every piece start is
         known to the sample; the recogniser timing must find the first word of each piece there.
      C  the recogniser run freely over each whole delivered film, its words matched to the script by letters,
         against the final timing.
      D  what the free transcript got wrong (misheard, split or merged words).
      E  who is right where the two timings differ by more than 100 ms inside speech: the sentence is cut at the
         final start of such a word and at the recogniser's, and the recogniser says what it hears on each side."""
    if not eng.timed:
        raise SystemExit("the selftest compares the model's timing with the recogniser's: run --make-timed-model first")
    tape = N.tape_speed_of(tape)
    tag = voice if tape == 1.0 else "%s_t%s" % (voice, tape)
    path = os.path.join(OUT_TEST, "narrate_selftest_%s.json" % tag)
    try:
        with open(path, encoding="utf-8") as f:
            cache = json.load(f)
    except (OSError, ValueError):
        cache = {}
    if cache.get("version") != SELFTEST_VERSION or cache.get("tape", 1.0) != tape:
        cache = {"version": SELFTEST_VERSION}
        if tape != 1.0:
            cache["tape"] = tape
    t0 = time.time()
    rng_cuts = np.random.default_rng(7)
    plans = []
    for s in TEST_SENTENCES:                                         # the same pieces on every run
        n = len(N.words_of(s))
        cuts, k = [], 0
        while True:
            k += int(rng_cuts.integers(2, 5))
            if k >= n - 1:
                break
            cuts.append(k)
        plans.append(cuts)

    def save():
        os.makedirs(OUT_TEST, exist_ok=True)
        with open(path + ".part", "w", encoding="utf-8") as f:
            json.dump(cache, f, indent=1)
        os.replace(path + ".part", path)

    def out_of_time():
        return time.time() - t0 > part_seconds

    # ---- F: the four films, through synthesise() / layout() / time_clip()
    group = 11
    n_films = math.ceil(len(TEST_SENTENCES) / group)
    for g in range(n_films):
        key = "film%d" % g
        sents = TEST_SENTENCES[g * group:(g + 1) * group]
        if key in cache and cache[key].get("texts") == sents:
            continue
        if out_of_time():
            break
        spec = {"voice": voice, "lines": sents}
        if tape != 1.0:
            spec["tape_speed"] = tape
        norm = N.normalise(spec)
        clips, loud = synthesise(eng, norm, log=lambda *_: None)
        audio, spans, _dur = layout(norm, clips)
        sr = clips[0]["sr"]
        film_words, per = [], []
        for s, c, (s0, _s1) in zip(sents, clips, spans):
            words = N.words_of(s)
            final = time_clip(eng, c, words, second_opinion=False)

            def m(t, c=c):                                           # spoken -> delivered clip time (tape: / tape)
                return round(to_clip(c, t), 4)

            # the same sentence timed on the limited delivery clip: NOT the film path, the robustness check (with a
            # tape speed: timed directly on the FAST delivered clip, the voice model's times divided by the tape)
            if tape == 1.0:
                limited = time_sentence(eng, c["clip"], words, c["onset"], c["offset"], model=c["model"],
                                        second_opinion=False)
            else:
                fast_model = None if c["model"] is None else \
                    [None if x is None else (to_clip(c, x[0]), to_clip(c, x[1])) for x in c["model"]]
                limited = time_sentence(eng, c["clip"], words, c["clip_onset"], c["clip_offset"], model=fast_model,
                                        second_opinion=False, sr=sr)
            per.append({"text": s, "words": words, "span_start": round(s0, 4),
                        "final": [m(w["start"]) for w in final], "end": [m(w["end"]) for w in final],
                        "source": [w["source"] for w in final],
                        "model_raw": [None if w["model_raw"] is None else m(w["model_raw"]) for w in final],
                        "estimated": [i for i, w in enumerate(final) if w["estimated"]],
                        "guarded": {str(i): [m(v) for v in w["guarded"]] for i, w in enumerate(final) if w.get("guarded")},
                        "pauses": [(m(g0), m(g1), b) for g0, g1, b in final[0].get("pauses", [])],
                        "punctuated": punctuated_words(words),
                        "onset": round(c["clip_onset"], 4), "offset": round(c["clip_offset"], 4),
                        "on_limited_clip": [round(w["start"], 4) for w in limited],
                        "runs_spoken": len(sound_runs(c["spoken"])), "runs_limited": len(sound_runs(c["clip"], sr))})
            film_words += [{"text": t, "start": s0 + to_clip(c, w["start"]) - c["clip_onset"],
                            "end": s0 + to_clip(c, w["end"]) - c["clip_onset"]} for t, w in zip(words, final)]
        check = check_onsets(film_words, audio, sr)
        lufs, tp = loudness(audio, sr)
        wav = os.path.join(OUT_TEST, "narrate_selftest_%s_film%d.wav" % (tag, g))
        write_wav(wav, audio, sr)
        cache[key] = {"texts": sents, "sentences": per, "wav": os.path.basename(wav),
                      "starts": [round(w["start"], 4) for w in film_words],
                      "loudness": dict(loud, integrated_lufs=round(lufs, 2), true_peak_db=round(tp, 2)),
                      "onset_check": check}
        save()
        log("  film %d/%d  %5.1f s  %d sentences, %.1f LUFS, limiter up to %.1f dB" % (g + 1, n_films, time.time() - t0, len(sents), lufs, loud["max_gain_reduction_db"]))
    films = [cache.get("film%d" % g) for g in range(n_films)]
    films = [f for f in films if f]
    finals = [d for f in films for d in f["sentences"]]             # one record per sentence, in order

    # ---- A (recogniser part) and B, per sentence
    if len(films) == n_films:
        for idx, (s, cuts) in enumerate(zip(TEST_SENTENCES, plans)):
            key = "s%02d" % idx
            if key in cache and cache[key].get("text") == s:
                continue
            if out_of_time():
                break
            words = N.words_of(s)
            rec = {"text": s, "words": words}
            c = speak_sentence(eng, s, N.spoken_text(s), voice, 1.0, tape)  # the same samples as in the film (deterministic)
            # (without a tape speed c["clip"] IS c["spoken"]: the recogniser hears the voice as spoken, as it always did)
            recog = time_by_recogniser(eng, c["clip"], words, c["clip_onset"], c["clip_offset"], free=True, sr=c["sr"])
            rec["R"] = {"recogniser": [round(w["start"], 4) for w in recog], "recogniser_source": [w["source"] for w in recog],
                        "raw_forced": [w["raw_forced"] for w in recog], "kind": [w["recognised"]["kind"] for w in recog]}
            if tape != 1.0:
                # the same recogniser on the voice as SPOKEN (its times divided by the tape speed): how much worse it
                # hears the fast, high voice; and where the sound starts on the fast clip, measured there
                spoken = time_by_recogniser(eng, c["spoken"], words, c["onset"], c["offset"], free=True)
                rec["R_spoken"] = {"recogniser": [round(to_clip(c, w["start"]), 4) for w in spoken],
                                   "kind": [w["recognised"]["kind"] for w in spoken]}
                rec["fast_sound_starts"] = [round(a, 4) for a, _b in sound_runs(c["clip"], c["sr"])]
            # B: pieces with known boundaries, timed by the recogniser alone (with a tape speed: each piece played fast)
            srp = SR if tape == 1.0 else TAPE_SR
            edges = [0] + cuts + [len(words)]
            firsts, truth, gaps, buf, cur = [], [], [], [], 0.0
            for p, (a, b) in enumerate(zip(edges, edges[1:])):
                raw, _t = eng.speak(N.spoken_text(" ".join(words[a:b])), voice, 1.0)
                if tape != 1.0:
                    raw = tape_speed_up(raw, tape)
                rr = sound_runs(raw, srp)
                x = np.array(raw[int(round(rr[0][0] * srp)):int(round(rr[-1][1] * srp))], dtype=np.float64)
                nf = int(0.003 * srp)
                x[:nf] *= np.linspace(0.0, 1.0, nf)
                x[-nf:] *= np.linspace(1.0, 0.0, nf)
                gap = 0.0 if (p == 0 or p % 2 == 1) else 0.25           # pieces 1, 3, ... butt against the one before
                if p:
                    buf.append(np.zeros(int(round(gap * srp))))
                    cur += int(round(gap * srp)) / srp
                truth.append(cur)
                gaps.append(gap)
                buf.append(x)
                cur += len(x) / srp
                firsts.append(a)
            joined = np.concatenate([np.zeros(int(PRE * srp))] + buf + [np.zeros(int(POST * srp))])
            t_b = time_by_recogniser(eng, joined, words, PRE, PRE + cur, sr=srp)
            rec["B"] = {"first_words": firsts, "gap": gaps, "truth": [round(PRE + t, 4) for t in truth],
                        "recogniser": [round(t_b[a]["start"], 4) for a in firsts],
                        "raw_forced": [t_b[a]["raw_forced"] for a in firsts], "source": [t_b[a]["source"] for a in firsts]}
            cache[key] = rec
            save()
            log("  %2d/%d %5.1f s  %s" % (idx + 1, len(TEST_SENTENCES), time.time() - t0, s))
    done = [cache.get("s%02d" % i) for i in range(len(TEST_SENTENCES))]
    done = [d for d in done if d]

    # ---- C: the recogniser, freely, over each delivered film
    if len(films) == n_films and len(done) == len(TEST_SENTENCES):
        for g, f in enumerate(films):
            key = "whole%d" % g
            if key in cache:
                continue
            if out_of_time():
                break
            audio = read_audio(os.path.join(OUT_TEST, f["wav"]), SR)
            words = [w for d in f["sentences"] for w in d["words"]]
            heard = eng.recognise(resample(audio, SR, 16000))
            runs = sound_runs(audio, rel_db=CLEAR_DB)
            ht = from_recognition(words, heard, runs[0][0], runs[-1][1])
            snapped, _on, _p, _g = snap_to_sound([[a, b] for a, b, _k in ht], runs, punctuated=punctuated_words(words))
            cache[key] = {"whole_file": [round(a, 4) for a, _b in snapped],
                          "whole_file_raw": [round(a, 4) for a, _b, _k in ht], "kind": [k for _a, _b, k in ht],
                          "heard": " ".join(h[0] for h in heard), "script": " ".join(words)}
            save()
            log("  whole film %d/%d  %5.1f s" % (g + 1, n_films, time.time() - t0))
    wholes = [cache[k] for k in ("whole%d" % g for g in range(n_films)) if k in cache]

    # ---- E: who is right where the two timings disagree inside speech? Cut the sentence at each of the two
    # starts of such a word and let the recogniser say what it hears on either side: with the cut in the right
    # place the audio before it ends with the whole word before, and the audio after it begins with the word.
    gating_done = False
    if len(films) == n_films and len(done) == len(TEST_SENTENCES) and len(wholes) == n_films:
        disputed = [(idx, i) for idx, (d, fd) in enumerate(zip(done, finals)) for i in range(1, len(d["words"]))
                    if fd["source"][i] == "model" and abs(d["R"]["recogniser"][i] - fd["final"][i]) > 0.10]
        pick = disputed[::max(1, len(disputed) // 16)][:16]
        gate = cache.setdefault("gating", {"disputed": len(disputed), "cuts": {}})
        gate["disputed"] = len(disputed)
        for idx, i in pick:
            key = "%d:%d" % (idx, i)
            if key in gate["cuts"]:
                continue
            if out_of_time():
                break
            d, fd = done[idx], finals[idx]
            c = speak_sentence(eng, d["text"], N.spoken_text(d["text"]), voice, 1.0, tape)
            res = {"word": d["words"][i], "before": d["words"][i - 1],
                   "difference_ms": round(1000 * (d["R"]["recogniser"][i] - fd["final"][i]))}
            src, srp = c["clip"], c["sr"]                                # (the voice as spoken, or played fast)
            for name, t in (("model", fd["final"][i]), ("recogniser", d["R"]["recogniser"][i])):
                k = int(round(t * srp))
                nf = int(0.004 * srp)
                a, b = np.array(src[:k]), np.array(src[k:])
                a[-nf:] *= np.linspace(1.0, 0.0, nf)
                b[:nf] *= np.linspace(0.0, 1.0, nf)
                pad = np.zeros(int(0.2 * srp))
                ha = [h[0] for h in eng.recognise(resample(np.concatenate([pad, a, pad]), srp, 16000))]
                hb = [h[0] for h in eng.recognise(resample(np.concatenate([pad, b, pad]), srp, 16000))]
                res[name] = {"heard_before": " ".join(ha), "heard_after": " ".join(hb),
                             "before_ends_with_word": bool(ha) and N.letters(ha[-1]) == N.letters(d["words"][i - 1]),
                             "after_starts_with_word": bool(hb) and N.letters(hb[0]) == N.letters(d["words"][i])}
            gate["cuts"][key] = res
            save()
            log("  cut %d/%d  %5.1f s  %r" % (len(gate["cuts"]), len(pick), time.time() - t0, res["word"]))
        gating_done = all("%d:%d" % k in gate["cuts"] for k in pick)
    if len(films) < n_films or len(done) < len(TEST_SENTENCES) or len(wholes) < n_films or not gating_done:
        log("[narrate] selftest: %d of %d films, %d of %d sentences, %d of %d whole-film recognitions, cuts %s; "
            "run the same command again to continue"
            % (len(films), n_films, len(done), len(TEST_SENTENCES), len(wholes), n_films, "done" if gating_done else "not done"))
        return None

    # ---- report
    n_words = sum(len(d["words"]) for d in done)
    estimated, kinds, misheard, guarded = 0, {}, [], []
    onset_model, onset_forced, a_all, a_mid, a_onset, first_model = [], [], [], [], [], []
    pauses_total, pauses_punct, pauses_unassigned = 0, 0, 0
    moved, runs_changed, after_pause = [], 0, 0
    for d, fd in zip(done, finals):
        R = d["R"]
        estimated += len(fd["estimated"])
        runs_changed += fd["runs_spoken"] != fd["runs_limited"]
        for i, g in fd["guarded"].items():
            guarded.append("%s (sound from %.3f, clear at %.3f, starts %.3f) in %r" % (d["words"][int(i)], g[0], g[1], g[2], d["text"][:32]))
        for _g0, _g1, b in fd["pauses"]:
            pauses_total += 1
            pauses_unassigned += b is None
            pauses_punct += b is not None and b in fd["punctuated"]
        for i, w in enumerate(d["words"]):
            kinds[R["kind"][i]] = kinds.get(R["kind"][i], 0) + 1
            if R["kind"][i] != "exact":
                misheard.append("%s (%s)" % (N.caption_form(w), R["kind"][i]))
            a_all.append(R["recogniser"][i] - fd["final"][i])
            if abs(fd["on_limited_clip"][i] - fd["final"][i]) > 0.020:
                moved.append("%s %+d ms" % (N.caption_form(w), round(1000 * (fd["on_limited_clip"][i] - fd["final"][i]))))
            if i == 0:                                               # the sentence start: nothing precedes it, the
                if fd["model_raw"][i] is not None:                   # model's first phoneme against the first sound
                    first_model.append(fd["model_raw"][i] - fd["final"][i])
            elif fd["source"][i] == "energy":                        # final[i] IS the measured onset of the sound
                after_pause += 1
                if fd["model_raw"][i] is not None:
                    onset_model.append(fd["model_raw"][i] - fd["final"][i])
                onset_forced.append(R["raw_forced"][i] - fd["final"][i])
                a_onset.append(R["recogniser"][i] - fd["final"][i])
            else:
                a_mid.append(R["recogniser"][i] - fd["final"][i])
    b_butt, b_gap, b_raw_butt, b_raw_gap = [], [], [], []
    for d in done:
        B = d["B"]
        for p in range(1, len(B["truth"])):
            e, r = B["recogniser"][p] - B["truth"][p], B["raw_forced"][p] - B["truth"][p]
            (b_gap if B["gap"][p] > 0 else b_butt).append(e)
            (b_raw_gap if B["gap"][p] > 0 else b_raw_butt).append(r)
    c_diff, c_raw, c_kinds = [], [], {}
    for f, w in zip(films, wholes):
        c_diff += [x - p for x, p in zip(w["whole_file"], f["starts"])]
        c_raw += [x - p for x, p in zip(w["whole_file_raw"], f["starts"])]
        for k in w["kind"]:
            c_kinds[k] = c_kinds.get(k, 0) + 1
    # the delivered audio of the four films: json start -> clearly audible, for every word after a silence
    rows = [r for f in films for r in f["onset_check"]["rows"]]
    found = np.array([r[3] - r[2] for r in rows if r[3] is not None])
    delivered = {"words_after_a_silence": len(rows), "not_found": sum(r[3] is None for r in rows)}
    if len(found):
        delivered.update(clearly_audible_after_json_start_ms={"median": round(1000 * float(np.median(found)), 1),
                                                              "min": round(1000 * float(found.min()), 1),
                                                              "max": round(1000 * float(found.max()), 1)},
                         within_1_frame=int(np.sum(np.abs(found) <= FRAME + 1e-6)),
                         within_2_frames=int(np.sum(np.abs(found) <= 2 * FRAME + 1e-6)),
                         more_than_2_frames=["%s json %.3f, audible %.3f" % (r[1], r[2], r[3]) for r in rows
                                             if r[3] is not None and abs(r[3] - r[2]) > 2 * FRAME + 1e-6])
    report = {
        "voice": voice, "sentences": len(done), "words": n_words, "estimated_words_in_final_timing": estimated,
        "F_films": [{"sentences": len(f["texts"]), "integrated_lufs": f["loudness"]["integrated_lufs"],
                     "true_peak_db": f["loudness"]["true_peak_db"], "limiter_max_db": f["loudness"]["max_gain_reduction_db"],
                     "limited_over_1db": f["loudness"]["share_limited_over_1db"],
                     "limited_over_3db": f["loudness"]["share_limited_over_3db"]} for f in films],
        "F_delivered_audio_word_starts_vs_clearly_audible": delivered,
        "F_words_guarded_against_a_murmur": guarded,
        "F_if_timed_on_the_limited_clip": {"sentences_whose_sound_runs_differ": runs_changed,
                                           "word_starts_that_would_move_over_20ms": moved},
        "pauses_inside_sentences": {"found": pauses_total, "at_punctuation": pauses_punct, "given_to_no_word": pauses_unassigned,
                                    "words_started_on_the_measured_sound": after_pause},
        "A_model_vs_measured_onset_after_pauses": _stats(onset_model),
        "A_model_first_phoneme_vs_first_sound_of_sentence": _stats(first_model),
        "A_raw_forced_alignment_vs_measured_onset_after_pauses": _stats(onset_forced),
        "A_recogniser_vs_final_all_words": _stats(a_all),
        "A_recogniser_vs_final_inside_speech": _stats(a_mid),
        "A_recogniser_vs_final_after_pauses": _stats(a_onset),
        "B_recogniser_vs_truth_no_gap": _stats(b_butt), "B_recogniser_vs_truth_250ms_gap": _stats(b_gap),
        "B_raw_forced_vs_truth_no_gap": _stats(b_raw_butt), "B_raw_forced_vs_truth_250ms_gap": _stats(b_raw_gap),
        "C_whole_file_recognition_vs_final": _stats(c_diff), "C_whole_file_raw_vs_final": _stats(c_raw),
        "C_whole_file_word_kinds": c_kinds,
        "D_free_transcript_word_kinds": kinds, "D_not_heard_as_written": misheard,
    }
    cuts = list(cache["gating"]["cuts"].values())
    report["E_words_where_the_timings_differ_over_100ms"] = cache["gating"]["disputed"]
    report["E_cut_tests"] = len(cuts)
    for name in ("model", "recogniser"):
        report["E_cut_at_%s_start" % name] = {
            "audio_before_ends_with_the_word_before": sum(c[name]["before_ends_with_word"] for c in cuts),
            "audio_after_starts_with_the_word": sum(c[name]["after_starts_with_word"] for c in cuts),
            "both": sum(c[name]["before_ends_with_word"] and c[name]["after_starts_with_word"] for c in cuts)}
    if tape != 1.0:
        # T: the word starts of the fast voice against what can be measured on the fast audio itself, in frames
        def frames(st):
            if not st.get("n"):
                return st
            return {"n": st["n"], "median_frames": round(st["median_ms"] / (1000 * FRAME), 2),
                    "worst_frames": round(st["max_ms"] / (1000 * FRAME), 2), "within_1_frame": st["within_1_frame"],
                    "within_2_frames": st["within_2_frames"],
                    "signed_mean_frames": round(st["signed_mean_ms"] / (1000 * FRAME), 2)}

        fast_sound, sp_all, sp_mid, sp_kinds, sp_misheard = [], [], [], {}, []
        for d, fd in zip(done, finals):
            starts = np.array(d["fast_sound_starts"])
            for i, w in enumerate(d["words"]):
                if i == 0 or fd["source"][i] == "energy":            # the sound starts with this word
                    fast_sound.append(float(starts[np.argmin(np.abs(starts - fd["final"][i]))]) - fd["final"][i])
                e = d["R_spoken"]["recogniser"][i] - fd["final"][i]
                sp_all.append(e)
                if i and fd["source"][i] != "energy":
                    sp_mid.append(e)
                kind = d["R_spoken"]["kind"][i]
                sp_kinds[kind] = sp_kinds.get(kind, 0) + 1
                if kind != "exact":
                    sp_misheard.append("%s (%s)" % (N.caption_form(w), kind))
        report.update({
            "T_tape_speed": tape, "T_sample_rate": TAPE_SR,
            "T_word_starts_vs_clearly_audible_voice_in_the_delivered_films": frames(_stats(found)),
            "T_word_starts_vs_first_sound_measured_on_the_fast_clip": frames(_stats(fast_sound)),
            "T_word_starts_vs_recogniser_on_the_fast_audio_all_words": frames(report["A_recogniser_vs_final_all_words"]),
            "T_word_starts_vs_recogniser_on_the_fast_audio_inside_speech": frames(report["A_recogniser_vs_final_inside_speech"]),
            "T_word_starts_vs_recogniser_on_the_fast_audio_after_pauses": frames(report["A_recogniser_vs_final_after_pauses"]),
            "T_word_starts_vs_recogniser_on_the_whole_fast_films": frames(report["C_whole_file_recognition_vs_final"]),
            "T_same_recogniser_on_the_voice_as_spoken_all_words": frames(_stats(sp_all)),
            "T_same_recogniser_on_the_voice_as_spoken_inside_speech": frames(_stats(sp_mid)),
            "T_recogniser_vs_truth_no_gap_fast": frames(report["B_recogniser_vs_truth_no_gap"]),
            "T_recogniser_vs_truth_250ms_gap_fast": frames(report["B_recogniser_vs_truth_250ms_gap"]),
            "T_free_transcript_fast": {"kinds": kinds, "not_heard_as_written": misheard},
            "T_free_transcript_as_spoken": {"kinds": sp_kinds, "not_heard_as_written": sp_misheard},
        })
    out = os.path.join(OUT_TEST, "narrate_selftest_%s_report.json" % tag)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)
    for key, val in report.items():
        log("  %-44s %s" % (key, val))
    log("[narrate] selftest report -> %s" % os.path.relpath(out, ROOT))
    m = report["A_model_vs_measured_onset_after_pauses"]
    ok = (estimated == 0 and pauses_unassigned == 0 and m["n"] > 0 and m["within_2_frames"] >= 0.9
          and delivered["not_found"] == 0 and not delivered.get("more_than_2_frames")
          and report["E_cut_at_model_start"]["both"] >= report["E_cut_at_recogniser_start"]["both"])
    log("[narrate] selftest %s" % ("passed" if ok else "FAILED its limits (no estimated word; every pause inside a "
        "sentence given to a word; the model's own timing within two frames of the measured sound for 90 % of the "
        "words after a pause; in the delivered audio every word after a silence within two frames of where the "
        "voice is clearly audible; cutting at the model's word starts leaves at least as many words whole as "
        "cutting at the recogniser's)"))
    return report if ok else False


def hear(eng, path, film=None, log=print):
    """Recognise the words in an audio or video file. With `film`, the film's script words are located in it by
    the recogniser's free transcript matched by letters and fitted to the measured sound: nothing of
    narration/<film>.json is used, so this is an independent measurement of what is really in the file."""
    audio = read_audio(path, SR)
    heard = eng.recognise(resample(audio, SR, 16000))
    out = {"file": os.path.relpath(os.path.abspath(path), ROOT), "duration": round(len(audio) / SR, 4),
           "heard": [{"word": w, "start": round(s, 3), "end": round(e, 3)} for w, s, e, _p in heard]}
    lufs, tp = loudness(audio)
    out["integrated_lufs_mono_downmix"], out["true_peak_db_mono_downmix"] = round(lufs, 2), round(tp, 2)
    if film:
        norm = N.normalise(N.read_spec(film))
        words = [w for line in norm["lines"] for w in N.words_of(line["text"])]
        # (a finished file is levelled and limited: its silences are judged at CLEAR_DB, where the voice is clearly
        #  audible, not at SILENCE_DB, which the murmur in its pauses can reach once the peaks are lower)
        runs = sound_runs(audio, rel_db=CLEAR_DB)
        lo, hi = (runs[0][0], runs[-1][1]) if runs else (0.0, len(audio) / SR)
        ht = from_recognition(words, heard, lo, hi)
        snapped, on_sound, _p, _g = snap_to_sound([[a, b] for a, b, _k in ht], runs, punctuated=punctuated_words(words))
        fixed, _spread = repair(snapped, words, lo, hi)
        out["film"] = N.film_name(film)
        out["words"] = [{"text": w, "caption": N.caption_form(w), "start": round(t[0], 4), "end": round(t[1], 4),
                         "raw_start": round(k[0], 4), "kind": k[2], "on_sound": i in on_sound}
                        for i, (w, t, k) in enumerate(zip(words, fixed, ht))]
    name = os.path.splitext(os.path.basename(path))[0]
    dst = os.path.join(OUT_TEST, "narrate_heard_%s.json" % name)
    os.makedirs(OUT_TEST, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    log("[narrate] heard %d words in %s (%.2f s, %.1f LUFS as mono) -> %s"
        % (len(heard), out["file"], out["duration"], lufs, os.path.relpath(dst, ROOT)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="narrate", description="Speak a film's NARRATION and time every word.")
    ap.add_argument("film", nargs="?", help="module name under films/ (its NARRATION literal is the script)")
    ap.add_argument("--voice", help="listen to another voice: writes out/test/narrate_<film>_<voice>.wav, not narration/")
    ap.add_argument("--speed", type=float, help="listen at another speed (also a copy under out/test)")
    ap.add_argument("--tape-speed", type=float, metavar="K",
                    help="play the voice K times faster with its pitch up (1.0 .. 1.6; 1.0 = off): a listening copy "
                         "under out/test for a film, the pace for --voices, the fast-voice run of --selftest and "
                         "--paragraph-check (not with --check, --hear, --phonemes)")
    ap.add_argument("--lift-line", action="append", default=[], metavar="ID=ST[:WORD]",
                    help="listen to a QUESTION LIFT of ST semitones (0 .. 7) on the line with that id (or index), "
                         "rising from its last word or from WORD: a copy under out/test (repeatable; the film's own "
                         "lifts are its spec's \"lift\" keys)")
    ap.add_argument("--check", action="store_true", help="only say whether narration/<film>.json is current (exit 0 / 1)")
    ap.add_argument("--force", action="store_true", help="speak again even when the narration is current")
    ap.add_argument("--phonemes", action="store_true", help="print the phonemes of every sentence and stop")
    ap.add_argument("--voices", nargs="*", metavar="VOICE", help="pace table for these voices (default: the six tried)")
    ap.add_argument("--selftest", action="store_true", help="timing accuracy on the built-in test sentences (resumable)")
    ap.add_argument("--paragraph-check", action="store_true", help="sentence-by-sentence against whole-paragraph synthesis")
    ap.add_argument("--hear", metavar="FILE", help="recognise the words in an audio / video file (with a film: locate its script words)")
    ap.add_argument("--make-timed-model", action="store_true", help="write %s (needs the onnx package once)" % KOKORO_TIMED)
    ap.add_argument("--recogniser-only", action="store_true", help="time the words without the voice model's durations")
    ap.add_argument("--part-seconds", type=float, default=230.0, help="--selftest: stop starting new work after this long")
    ap.add_argument("--threads", type=int, default=2, help="CPU threads for the voice and the recogniser (default 2)")
    args = ap.parse_args(argv)
    if args.check and (args.voice is not None or args.speed is not None or args.tape_speed is not None or args.lift_line):
        ap.error("--check says whether narration/<film>.json is current for the film's OWN NARRATION; --voice, --speed, "
                 "--tape-speed and --lift-line make a listening copy under out/test, which is never checked: leave them out")
    lift_lines = {}
    for item in args.lift_line:
        key, eq, rest = item.partition("=")
        st, _colon, word = rest.partition(":")
        try:
            if not eq or not key:
                raise N.NarrationError("--lift-line wants ID=SEMITONES[:WORD], got %r" % item)
            try:
                value = float(st)
            except ValueError:
                raise N.NarrationError("--lift-line %s: %r is not a number of semitones" % (key, st))
            lift_lines[key] = (N.lift_of(value), word or None)
        except N.NarrationError as e:
            ap.error(str(e))
    if lift_lines and (args.voices is not None or args.selftest or args.paragraph_check or args.hear or args.phonemes):
        ap.error("--lift-line makes a listening copy of a film: leave out --voices, --selftest, --paragraph-check, "
                 "--hear and --phonemes")
    if args.tape_speed is not None and (args.hear or args.phonemes or args.make_timed_model):
        ap.error("--tape-speed changes nothing for --hear (it measures the file as it is), --phonemes or "
                 "--make-timed-model: leave it out")
    if args.make_timed_model:
        make_timed_model()
        return 0
    eng = Engines(args.threads, timed=not args.recogniser_only)
    voice = args.voice or N.DEFAULT_VOICE
    tape = None
    if args.tape_speed is not None:
        try:
            tape = N.tape_speed_of(args.tape_speed)
        except N.NarrationError as e:
            ap.error(str(e))

    if args.voices is not None:
        names = args.voices or ["am_michael", "am_fenrir", "am_puck", "bm_george", "bm_fable", "af_heart"]
        print("[narrate] pace on %d sentences, %d words, speed 1.0%s:" % (len(PACING_TEXT), sum(len(N.words_of(s)) for s in PACING_TEXT),
                                                                        "" if not tape or tape == 1.0 else ", played x %s" % tape))
        rep = voices_report(eng, names, tape=tape or 1.0)
        os.makedirs(OUT_TEST, exist_ok=True)
        with open(os.path.join(OUT_TEST, "narrate_voices%s.json" % ("" if not tape or tape == 1.0 else "_t%s" % tape)),
                  "w", encoding="utf-8") as f:
            json.dump(rep, f, indent=1)
        return 0
    if args.selftest:
        rep = selftest(eng, voice, args.part_seconds, tape=tape or 1.0)
        return 0 if rep else (2 if rep is None else 1)
    if args.paragraph_check:
        print("[narrate] sentence-by-sentence against paragraph synthesis, voice %s%s:"
              % (voice, "" if not tape or tape == 1.0 else ", both played x %s" % tape))
        rep = paragraph_check(eng, voice, tape=tape or 1.0)
        os.makedirs(OUT_TEST, exist_ok=True)
        with open(os.path.join(OUT_TEST, "narrate_paragraph_%s%s.json" % (voice, "" if not tape or tape == 1.0 else "_t%s" % tape)),
                  "w", encoding="utf-8") as f:
            json.dump(rep, f, indent=1)
        return 0
    if args.hear:
        hear(eng, args.hear, args.film)
        return 0
    if not args.film:
        ap.error("give a film (or --voices / --selftest / --paragraph-check / --hear FILE / --make-timed-model)")
    name = N.film_name(args.film)
    norm = N.normalise(N.read_spec(name))
    if args.phonemes:
        for i, line in enumerate(norm["lines"]):
            print("%2d  %s\n    %s" % (i, line["spoken"], eng.phonemes(line["spoken"], args.voice or norm["voice"])))
        full, where = spoken_lines(norm)
        view = norm if full is norm["lines"] else dict(norm, lines=full)
        for name, idx in phrase_groups(view):                       # a phrase is spoken from its lines joined
            if name is not None or full[idx[0]].get("stress"):
                print("%s %r (lines %s, one call at speed %s)%s:\n    %s"
                      % ("phrase" if name is not None else "line", name if name is not None else full[idx[0]]["text"],
                         " ".join("context" if where[i] is None else str(where[i]) for i in idx),
                         norm["speed"] * full[idx[0]]["speed"],
                         " with its stress" if any(full[i].get("stress") for i in idx) else "",
                         call_phonemes(eng, view, idx, args.voice or norm["voice"])[0]))
        return 0
    current = False
    if os.path.exists(N.json_path(name)):
        try:
            N.load(name)
            current = True
        except N.NarrationError as e:
            print("[narrate] %s" % e)
    if args.check:
        print("[narrate] narration of '%s' is %s" % (name, "current" if current else "NOT current"))
        return 0 if current else 1
    if current and not (args.force or args.voice or args.speed or tape is not None or lift_lines):
        print("[narrate] narration of '%s' is current (spec %s): nothing to do (--force speaks it again)" % (name, N.spec_hash(norm)))
        return 0
    try:
        narrate(name, eng, voice=args.voice, speed=args.speed, tape=tape, lift_lines=lift_lines or None)
    except N.NarrationError as e:
        ap.error(str(e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
