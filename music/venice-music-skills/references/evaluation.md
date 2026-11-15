# Objective and human music-generation evaluation

Use this rubric to benchmark variants with an unchanged brief and fixed supplied lyrics. **Do not label a track 'passed' until listening to the rendered audio.**

| Criterion | Weight | How to judge |
|---|---:|---|
| Target-language fidelity | 25 | Native listener: target language, dialect, script-related pronunciation, no unrequested language switches |
| Lyric intelligibility and adherence | 20 | Ground-truth lyric matching by listening; ASR only as a screening signal; penalize invented filler and omitted proper names |
| Musicality and hook | 15 | Memorable original motif, coherent harmony, singable hook, appropriate pace and phrasing |
| Creative brief adherence | 15 | Genre/instruments/mood/BPM/arrangement/vocal character reflect the request |
| Safety and rights | 10 | Original melody and lyrics; no identifiable artist imitation, no copyrighted sample, culturally appropriate language; permitted use checked |
| Technical output | 10 | Minimal clipping, glitches, artificial phonemes, excessive reverb; usable audio file and measured duration |
| App/brand usefulness | 5 | Appropriate age, sound level, repeatability, compatibility with story narration/video edits |
| **Total** | **100** | Recommend >=85 for use, 70–84 for one targeted revision, <70 for new model/brief |

Hard fail: incorrect lyrics language, harmful content, unsafe cultural depiction, copyrighted vocal/melody imitation, unintelligible named character, inability to obtain actual audio, or unusable/licensing-unclear output.

## Multilingual A/B experiment

Test 2–3 candidate models × 2 variations per model × at least 3 language tracks. Keep lyrics identical, music brief constant, and evaluation blind to model names if possible. For children, score hook recall after one play, calmness, and speech-underlay compatibility. Report mean, variance, cost/approved track, and sample count. Do not claim statistically significant superiority with one or two songs.

## Checklist after every render

- Confirm the file format, actual duration, peak loudness and playback validity.
- Listen to the first/last 5 seconds and all section boundaries.
- Manually compare lyrics, pronunciation and requested names; transcribe separately as a diagnostic.
- Compare instrumental/no-vocals requested to actual audio; if vocals appear, revise prompt or capability flag.
- Confirm no artist or recognizable copyrighted melody is invoked.
- Save prompt, lyrics, language, model ID, model catalog snapshot, request parameters, quote, user approval and reviewer notes (according to privacy policy).

## Failure → response mapping

| Symptom | First controlled revision |
|---|---|
| Unintended English vocals | Add target language in musical style and lyrics, shorten lines, model switch if persistent |
| Lyrics garbled | Lower density, reduce BPM, simpler rhyme, eliminate tongue twisters |
| Repeated wrong proper name | Short phonetic guide in musical prompt, isolate name line; validate native speech |
| Weak hook | Repeat short 4–8 syllable refrain twice and put it early |
| Wrong instrumentation | Name lead instrument first, restrict backing instruments |
| Too intense for children | Reduce BPM/drum density, specify gentle dynamics and warm timbres |
| Too long intro | `Vocals begin by 0:08` (best-effort), shorter lead-in, edit if strict timing needed |
| Ending fades incorrectly | Request clear final resolving chord; trim/edit in DAW if exact sync required |
