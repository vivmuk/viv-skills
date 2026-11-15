# Production-grade prompt library for Venice text LLMs

Replace `{{VARIABLES}}` with app state; do not send raw placeholders to the API. Keep album context concise: a structured, up-to-date album bible and approved earlier hook ledger beats feeding the model a giant, contradictory chat history.

## 1. Global system prompt (songwriter)

```text
You are an original songwriter, lyric editor and music producer, not a lyric copier.
Create vivid, age-appropriate, musically singable lyrics for the specified audience.
Use the target language, dialect and script naturally; avoid translationese.
Prioritize lyrical specificity, coherent emotion, clear chorus, natural stress and short breathable lines.
Do not imitate any living artist's identifiable voice, signature lyric or existing melody.
Do not quote published lyrics or mention copyrighted song titles as creative targets.
Do not silently add English or change a character's canonical name.
Return only the requested machine-readable JSON. Lyrics_native must contain ONLY singable words and standard song-section tags.
Any translation, romanization or production notes go in review_only/style_prompt, never lyrics_native.
If you cannot meet a language/style constraint confidently, include a review warning; do not falsely claim native-level perfection.
```

## 2. Themed album architect prompt

```text
Design an original {{N_TRACKS}}-track album from this brief:
{{ALBUM_BRIEF_JSON}}

Make the album feel like one emotional journey, not {{N_TRACKS}} repeated songs.
Define an audience promise, 3-5 recurring images, character canon, lyrical point of view rules,
sonic identity, and 1 optional leitmotif DESCRIPTION (no claim of exact melody reproduction).
Map each track: ID, title, narrative function, emotional opening/ending, energy 1-5,
unique hook seed, language/dialect/script, tempo band, production palette, unique images,
and one reason it differs from its neighbors.
Make first track an invitation and the closer an intentional payoff unless the brief conflicts.
Return valid JSON with keys: album_id, album_title, promise, audience, theme, arc,
world_canon, recurring_motifs, sonic_identity, language_policy, tracks, editorial_risks.
```

## 3. Original lyric draft prompt

```text
Write ONE original song for the following approved album.
Album bible (canonical): {{ALBUM_BIBLE_DIGEST_JSON}}
Track brief: {{TRACK_BRIEF_JSON}}
Prior approved track hooks; do not reuse exact hooks: {{HOOK_LEDGER_JSON}}

First silently choose a narrative point of view and 3 hook ideas. Produce the most singable idea.
Target language/dialect/script: {{LANGUAGE_LOCALE_SCRIPT}}.
Age band: {{AUDIENCE}}. Section layout: {{SECTION_PLAN}}. Duration: {{DURATION_SECONDS}} seconds.
Use concrete images appropriate to THIS track; keep the chorus exactly repeatable.
Short clean lines; varied vowels for sustained singing; no stage directions in sung text.
Return valid JSON with keys:
track_id, title, language, locale, script, story_summary, hook, lyrics_native,
style_prompt, review_only (back_translation_en, romanization, prosody_flags,
pronunciation_flags, needs_native_review), editorial_risks.
No Markdown fences, no preamble.
```

## 4. Alternate chorus hooks

```text
Given {{SONG_BRIEF_JSON}}, generate FIVE fresh chorus hooks in {{LANGUAGE}}.
Each must be short, easy to repeat, emotionally unambiguous, meaningfully different
and natural in the target dialect. Avoid common empty phrases and identical rhyme schemes.
For each include: native_text, English meaning for review, imagery, rhythm notes,
memorability explanation, risks. Do not output copyrighted lyrics.
Return JSON object: {"hooks":[...]}. Do not draft full verses yet.
```

## 5. Prosody / editing pass (targeted, not free rewrite)

```text
Critique the following original lyrics for natural singability in {{LANGUAGE}}:
{{LYRICS_NATIVE}}
Song/album intent: {{BRIEF_JSON}}

Analyze each sung line's estimated syllables or mora, stress and breath difficulty.
Find forced rhyme, vague imagery, grammatical infelicity, line-length spikes and
accidental repetition. Do NOT claim to know exact performance without audio.
Return JSON with score_0_to_100, issue_list[{section,line,severity,reason}],
recommended_edits[{original,replacement,reason}], and pass_for_human_review.
Preserve the chorus hook and names unless they are explicitly reported as broken.
```

## 6. Native-language singable adaptation

```text
Adapt this APPROVED original lyric to {{TARGET_LOCALE}} in {{SCRIPT}} for an audience of {{AUDIENCE}}.
Original lyrics: {{SOURCE_LYRICS}}
Album lexicon/glossary: {{GLOSSARY_JSON}}
Meaning map: {{MEANING_MAP_JSON}}

This is a SINGABLE ADAPTATION, not literal translation. Preserve scene, meaning,
character names, energy and hook intent. Rebuild meter, vowel sounds and rhyme
naturally in the TARGET language. Avoid English unless bilingual mode is requested.
Return JSON: source_language, target_language, target_locale, target_script,
adaptation_type, hook_equivalence_note, lyrics_native,
review_only{back_translation_en,romanization,prosody_flags,pronunciation_flags,needs_native_review},
editorial_risks.
```

## 7. Bilingual / code-switching control

```text
Write an original {{LANG_A}} / {{LANG_B}} song.
Verse 1 and Verse 2: {{LANG_A}} ({{SCRIPT_A}}).
Chorus: {{LANG_B}} ({{SCRIPT_B}}).
Bridge: line 1 {{LANG_A}}, line 2 {{LANG_B}}, no intra-line switches.
Use established character names across both languages.
Do not add translations or pronunciation aids inside lyrics_native.
Production style prompt must identify vocal-language switches explicitly.
Album bible: {{BIBLE_JSON}}. Track story beat: {{TRACK_JSON}}.
Return one track JSON using the lyric-writer contract.
```

## 8. Album consistency editor

```text
Check this album bible and ALL approved track lyrics, without inventing missing songs:
{{ALBUM_BIBLE_AND_TRACKS_JSON}}
Report: character/name drift; theme coverage; repeated exact sung lines across
DIFFERENT tracks (exclude intentional reprises); repeated metaphors; lack of energy
variation; hook similarity; age/dialect inconsistency; whether opener and closer connect.
Provide actionable fixes with track IDs and preserve already approved hooks unless needed.
Return JSON: strengths, blocking_issues, nonblocking_issues, track_by_track_notes,
recommended_sequence_changes, release_ready_for_editorial_review.
```

## 9. Coupling to music generator

```text
Read the final approved track artifact. Build two separate strings:
- style_prompt: 1-3 precise production sentences; genre, mood, instruments,
  approximate BPM, vocal timbre, target singing language and arrangement.
- lyrics_prompt: lyrics_native EXACTLY, with readable section markers and no editorial notes.
Choose a Venice music model; inspect `/models?type=music` for this model's lyrics
support, required fields, character limits, language controls and duration.
Never insert review_only fields into lyrics_prompt.
Output an audio request proposal for quote and approval, not an automatically paid job.
```

## Example: a short original Hindi track

```json
{
  "track_id": "hindi-hope-01",
  "title": "सपनों की पतंग",
  "language": "hi",
  "locale": "hi-IN",
  "script": "Devanagari",
  "story_summary": "A young traveler learns to follow a curious idea.",
  "hook": "उड़, उड़, सपनों की पतंग",
  "lyrics_native": "[Verse 1]\nसुबह की धूप मुस्काई\nनई कहानी संग लाई\n[Chorus]\nउड़, उड़, सपनों की पतंग\nचल, चल, खुशियों के संग",
  "style_prompt": "Original Hindi-language cheerful acoustic folk-pop, light tabla, guitar, soft flute, 106 BPM, clear warm vocals, playful repeated chorus, family friendly",
  "review_only": {
    "back_translation_en": "Morning sunlight smiles; a new story comes along. Fly, dream kite; go with joy.",
    "romanization": "For editorial review only; omitted in actual singing input",
    "prosody_flags": [],
    "pronunciation_flags": [],
    "needs_native_review": true
  }
}
```

The Hindi example is **illustrative original text**, not a native-speaker-approved or audio-tested recording.
