# Text-to-music prompt grammar and vocabulary

## The high-value six-slot formula

`[Intended usage and length] + [genre/subgenre/era] + [primary mood and emotional change] + [lead and backing instruments] + [BPM/key/meter] + [vocal characterization OR no vocals] + [arrangement timeline] + [mix/recording aesthetic] + [exclusions that matter]`

Genre, mood, instrumentation, tempo and production era are the five core variables documented in ElevenLabs' prompting guide. Overlong keyword piles may reduce coherence; concise, precise decisions are better than adjectives without musical function.

### Template: instrumental underscore

```text
Original {duration} instrumental underscore for {scene_or_app_use}.
{style_and_era}; {BPM} BPM, {key_and_meter}; lead {instrument},
supported by {two_to_three_layers}, {percussion_character}.
0–{a}s: sparse introduction. {a}–{b}s: add rhythmic momentum.
{b}–{c}s: emotional peak with a memorable original motif.
Last {n}s: simple resolved ending suitable for an edit.
{mix_texture}. Instrumental only; no singing, no spoken words.
```

### Template: vocal song with predefined lyrics

```text
Original {target_language}-language {genre} song for {audience}, {bpm} BPM in {key}.
{vocalist_register_and_delivery}, with intelligible consonants and natural native pronunciation.
Lead: {instrument}; supporting {instrument2} and {instrument3}; {mix_character}.
[Intro]: {8 seconds, no singing}. [Verse 1]: restrained. [Chorus]: singable memorable hook.
[Bridge]: shift energy. [Final chorus]: wider harmonies. [Outro]: resolved ending.
Perform only the supplied lyrics in {script}; do not translate, paraphrase or add English words.
```

In Venice use `lyrics_prompt` **only when supported** by that model; otherwise include a clearly separated `Lyrics:` block in the `prompt` as a best-effort textual strategy (not a guarantee of verbatim adherence).

## Vocabulary: choose 1–3 per dimension

| Dimension | Terms that give useful control |
|---|---|
| Genre | chamber pop, indie folk, neo-soul, cinematic hybrid orchestral, Afrobeat, bossa nova, city pop, lo-fi jazz, synthwave, bluegrass, qawwali-inspired original arrangement |
| Timbre | warm Rhodes, resonant bansuri, rounded upright bass, bright koto, nylon-string guitar, pizzicato strings, hammered dulcimer, muted trumpet, handpan |
| Rhythm | swung eighths, four-on-the-floor, half-time feel, syncopated bass, light 6/8 sway, brushed snare, palmas, tabla groove, clave-informed percussion |
| Dynamics | start sparse, restrained verse, lift into chorus, add counter-melody, sudden stop, crescendo over eight bars, decrescendo, clear ending cadence |
| Singing | warm mezzo-soprano, youthful clear tenor, intimate close-mic, gentle legato, clipped rhythmic phrasing, call-and-response, simple unison chorus, no melisma |
| Production | dry close-mic, room ambience, warm tape saturation, plate reverb, wide stereo strings, tight kick, sidechain compression, vinyl texture (intentional) |
| Emotional progression | curious → courageous, lonely → hopeful, mysterious → relieved, playful → triumphant, calm → energized |
| Negative constraints in prose | no recognizable melody, no abrupt loud transient, no harsh distortion, no vocals, no excessive reverb over consonants |

Not every model supports a dedicated negative prompt API parameter. A natural-language exclusion in `prompt` is a *request*, not guaranteed control.

## Structural tags

Most models recognize some of: `[Intro]`, `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Verse 2]`, `[Bridge]`, `[Drop]`, `[Instrumental]`, `[Outro]`. For MiniMax, `[Hook]`, `[Build Up]`, `[Interlude]`, `[Solo]`, `[Break]` are documented by providers. Keep tags in English and lyric body in the target language. In direct ElevenLabs **composition plans**, chunk text uses section tags, short `{instrumental break}` cues, and parenthesized phonetic vocalizations; but the plan JSON is **not a generic Venice field**.

## Controlled iteration

Start with one strong prompt. Listen and classify failure into (a) language/lyrics, (b) genre, (c) groove, (d) vocal tone, (e) arrangement, (f) duration, or (g) final mix. Alter **one** major factor per iteration. When testing across models, hold lyric text and creative brief fixed.

## Bad → better

- Bad: `happy kids music` → Better: `60-second original playful chamber-pop instrumental, 112 BPM, plucky marimba lead, pizzicato strings, light handclaps, curious opening then celebratory final cadence, no vocals`.
- Bad: `Hindi Bollywood song` → Better: `Hindi-language original pop-folk anthem, 106 BPM, dholak and acoustic guitar, bright clear Hindi vocals, short repeated refrain, modern warm mix; supply Devanagari lyrics.`
- Bad: `make music like [famous song/artist]` → Better: specify **era, arrangement, chord feel and production**, invent an original melody and words, avoid identifiable vocal imitation.

Source: https://elevenlabs.io/docs/overview/capabilities/music/best-practices ; https://kb.stability.ai/knowledge-base/stable-audio-2.5-prompt-guide
