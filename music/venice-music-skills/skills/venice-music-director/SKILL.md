---
name: venice-music-director
description: Direct end-to-end original music creation via Venice AI: choose between ElevenLabs Music v2.5, MiniMax 2.6, ACE-Step 1.5, Lyria 3 Pro, Stable Audio 2.5 and Sonilo, write structured prompts, validate model-specific audio queue parameters, and review multilingual vocals. Use for songs, book theme music, film scores, jingles and instrumental backgrounds.
---

# Venice Music Director

## Read first

Root-level sources: `../../references/model-matrix.md`, `../../references/venice-api-contract.md`, `../../references/prompt-patterns.md`, `../../references/multilingual-guide.md`, `../../references/evaluation.md`. This skill governs **composition**, not mere speech or sound-effects synthesis.

## Trigger conditions

Use when an application needs original songs, character theme tunes, background scores, culturally specific music, lyric-to-song rendering, **Venice LLM-generated lyrics**, themed albums, or vocal tracks in languages other than English. Use a specialist skill based on the selected model.

## Lyrics and themed albums: required upstream Venice LLM workflow

If the user asks the application to **write the words** rather than supplying finalized lyrics, first invoke `../venice-lyric-writer/SKILL.md`; if producing a themed **album** or set of connected tracks, first invoke `../venice-album-architect/SKILL.md`, store a persistent, versioned album bible, then invoke the lyric writer **once per track**. For translation or multilingual releases invoke `../venice-lyric-localizer/SKILL.md` before music generation.

The upstream step uses Venice `/chat/completions` with an account-available text LLM; the downstream step uses `/audio/queue` with a music model. These are distinct APIs and request schemas. Only **approved** `lyrics_native` goes to the music model as `lyrics_prompt` if its live metadata says lyrics are supported. `review_only` fields (translation, romanization, prosody/critic notes) must never be sung. Confirm runtime models and permissions; text generation is not audio generation. See `../../references/venice-llm-api.md` and `../../references/album-production-playbook.md`.

## Workflow — mandatory order

1. Convert the request into a `MusicBrief` with: `project`, `audience`, `use_case`, `language`, `dialect`, `script`, `duration_seconds`, `instrumental`, `genre`, `mood_arc`, `instruments`, `bpm`, `key`, `voice`, `original_lyrics`, `must_include`, `must_avoid`, `budget`, `commercial_intent`. If absent, choose sensible creative defaults; only ask for truly blocking inputs.
2. Determine **vocal vs instrumental**. For background music under narration, default instrumental unless the user clearly requests sung vocals. For children's themes, use a simple recurring hook and a controlled mix, avoiding loud transient sounds.
3. Choose model: premium→ElevenLabs Music v2.5; budget song→MiniMax 2.6; multilingual explorations→ACE-Step 1.5; short structured EN/DE/ES/FR/HI/JA/KO/PT→Lyria 3 Pro; instrumental bed→Stable Audio 2.5; existing video soundtrack→Sonilo V1.1 (only where input delivery verified).
4. Read model-specific skill and (for non-English or code switching) `venice-multilingual-songwriting`.
5. Draft production prompt using genre + mood + instruments + tempo + era/mix + vocal style + arrangement + explicit exclusions. Ensure all proposed words and melodies are original; avoid artist imitation.
6. Prepare lyrics separately with native script, natural line rhythm, clear `[Verse]/[Chorus]`, and concise repeated refrain. If lyrics are not provided, use `venice-lyric-writer` and human approval before composing; if model accepts only prompt text, follow its prompt-only recipe (best effort).
7. Fetch model metadata `GET /api/v1/models?type=music` with the user's API key when available; verify model ID, support flags, `lyrics_required`, length and price. **Never infer API parameters from provider-native docs.**
8. Quote the generation, obtain normal app-side authorization/budget approval, queue it, poll status, save bytes, complete cleanup; cache by brief+model. Do not turn one requested generation into multiple paid variants without budget approval.
9. Run language and technical review. If the output fails, revise one variable or switch models. Save quality scores and variants only according to the app's retention policy.

## Return format for an agent

```yaml
recommended_model: elevenlabs-music-v2-5
fallback_models: [minimax-music-v26, ace-step-15]
song_type: instrumental
lyrics_language: none
style_prompt: "Original 45-second..."
lyrics_prompt: null
required_runtime_checks:
  - verify GET /models?type=music capabilities
  - quote before paid queue
quality_gate:
  language_fidelity: not_applicable
  lyric_accuracy: not_applicable
  originality: must_pass
  audio_validity: must_pass
```

## Important compatibility distinctions

- Venice music queue **does not generically accept** `composition_plan`, `audio_reference`, `vocal_language`, `key`, `bpm`, or `negative_prompt` as top-level request fields. They are descriptive text, or native-provider features.
- `lyrics_prompt` allowed only if `supports_lyrics`; `force_instrumental` and `lyrics_optimizer` must be supported by that ID.
- Latest provider model ≠ latest Venice-listed model. Never silently substitute native ElevenLabs `music_v2_5` or Google `lyria-3.5` as Venice IDs.
- A music 'extractor' means a different pipeline; consult `../../references/extraction-vs-generation.md`.
