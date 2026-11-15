# Themed album creation: from idea to approved album masters

## Editorial architecture

Album = **one promise, many distinct experiences**. Build these before writing song #1:

1. Album promise and demographic (`audience`, `age_band`, `listening_context`, `tone_policy`).
2. Canon (`characters`, `world`, `story_conditions`, `sensitive_topics`, `brand_lexicon`).
3. Musical identity (`genre_family`, `instrument_palette`, `vocal_profile`, `production_texture`, `energy_curve`, `optional_leitmotif_description`). Keep sonic identity stable without rendering every track in the same genre/tempo.
4. Emotional shape from beginning to ending (e.g., curiosity → unexpected challenge → problem solving → celebration → restful landing).
5. Track table: id, working title, one scene, narrative role, distinctive hook, languages, lyrics type, target seconds, BPM range, energy level, primary instrumentation, three unique objects/images and banned repeated phrases.
6. Variations: planned instrumental interludes, spoken-word exclusions, short reprises or bilingual versions as separate **tracks** only if intentionally released.
7. Metadata: version, creator, text model and date, prompts, lyric edits, editorial review, published vs draft status, rights/consent checks.

## Required album-level consistency checks

- **Canon**: no character renaming, timeline contradiction, pronoun drift, inconsistent ability/setting or unexplained metaphors.
- **Track differentiation**: adjacent songs should differ in at least two of narrative role, tempo band, perspective, arrangement, energy or main imagery.
- **Hook ledger**: each chorus has its own anchor. A deliberately shared motif must evolve in wording or meaning; no exact repeated chorus across unrelated songs.
- **Theme density**: every track contributes directly to the album's promise; weakly related filler tracks are revised or cut.
- **Energy curve**: plan transitions; avoid stacking six high-energy choruses or six slow introductions unintentionally.
- **Language map**: language for each song, script, dialect, names/pronunciation, whether adaptations reuse the same arrangement. A translation is a separate approved master.
- **Audio continuity**: a written `leitmotif_description` and instrument palette **encourage** but do not guarantee identical melody, voice, BPM, key or mix across model generations. Test reference-audio features only where the **actual API** exposes them; editing/DAW or stems may be needed for exact continuity.
- **Commercial release**: check provider terms, Venice terms, distribution platform restrictions, rights to any user-supplied story elements, metadata and content review before publication.

## Album bible JSON (minimum shape)

```json
{
  "album_id": "forest-lanterns-v1",
  "title": "Lanterns Through the Forest",
  "theme": "Small acts of courage add up",
  "audience": "Children 5-9 and their families",
  "arc": ["arrival", "curiosity", "uncertainty", "friendship", "discovery", "homecoming"],
  "brand_lexicon": {"Lantern Fox": "retain as a proper noun"},
  "sonic_identity": {
    "style": "Warm acoustic folk-pop with hand percussion and celesta",
    "signature_motif": "A bright ascending 4-note flourish, described as optional creative inspiration"
  },
  "tracks": [
    {"id":"01", "title":"The Lantern Door", "purpose":"invitation", "energy":3, "language":"en", "hook_seed":"open the door to try"},
    {"id":"02", "title":"A Path of Pebbles", "purpose":"decision", "energy":2, "language":"es", "hook_seed":"one step is enough"}
  ]
}
```

## State machine and approvals

`idea → album_bible_draft → bible_approved → track_outline → lyric_draft → lyric_localized → lyric_approved → quoted → audio_queued → audio_reviewed → master_approved → released`.

An agent must not skip `lyric_approved` or budget approval if the application requires them. Rejected audio is not published. Keep the source English lyrics separate from alternate-language **singable adaptations** and keep the exact approved master text immutable (versioned) before audio render.

## Suggested album experiment

Test one 6-song album first, with lyrics in English, two Spanish adaptations and one Hindi track. Compare two LLMs for lyric quality before spending on music renders. Score hook memorability, lyrical uniqueness, native pronunciation and story coherence, followed by actual audio review. Expand to other languages only after listening tests.
