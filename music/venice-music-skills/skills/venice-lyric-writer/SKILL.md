---
name: venice-lyric-writer
description: Write, revise and evaluate original song lyrics with Venice-hosted text LLMs before supplying approved text to a music model. Use for theme songs, concept albums, multilingual lyrics, recurring hooks and multiple lyrical variants.
---

# Venice Lyric Writer

Produce **original, performable lyrics** using Venice `/api/v1/chat/completions`; hand approved lyrics to `../venice-music-director/SKILL.md`. Read `../../references/llm-model-selection.md`, `../../references/lyric-writing-prompts.md`, `../../references/lyric-quality-gates.md`, `../../references/venice-llm-api.md`. For non-English singing, read `../venice-multilingual-songwriting/SKILL.md`.

## Mandatory workflow

1. **Build a lyric brief**: album ID/arc, track ID, audience/age, topic, song purpose, narrator, story beats, key emotion, distinctive imagery, hook intent, musical style, BPM/duration targets, language/dialect/script, must-use/must-avoid words, desired form and commercial intent. Creative defaults are fine if fields are missing.
2. **Read the album bible**, if present. Preserve canonical characters, imagery, narrative development, language map, approved motif variants and previous lyrics. Avoid repeating generic lines across songs.
3. **Choose text model**: `z-ai-glm-5-3-flash` for cheap iteration, `aion-labs-aion-3-5` for narrative concepts, `claude-fable-5-2` for premium edit candidates, `qwen-3-8-max` for multilingual alternate drafts. These are **testable roles, not proven quality rankings**. Confirm current `GET /models?type=text` and account access before an API call.
4. **Plan lyrics**: one-sentence emotional premise, point of view, verse/chorus/bridge functions, 3–5 hook candidates, story-specific images and fresh language. Select hook before full draft when practical.
5. **Draft in requested language** with native script. Typical form: `[Verse 1]` / `[Chorus]` / `[Verse 2]` / `[Chorus]` / `[Bridge]` / `[Final Chorus]`. For short tracks, fewer sections; vary line length by intended singing tempo. Repeat the **same chorus** intentionally.
6. **Edit for singability**: aloud reading, rough syllable/mora count, stress and consonant clusters, breathing, vowel sustain, natural rhyme, diction for age, unique chorus, emotional progression. These heuristics do not prove actual musical fit.
7. **Critique in second pass** (same or different Venice LLM) and apply targeted revisions. Score thematic specificity, hook, storytelling, prosody, natural language, cultural accuracy and original imagery; penalize clichés, inconsistencies and forced rhyme.
8. **Return separated outputs**: `lyrics_native` ONLY section markers and sung lines, `style_prompt` ONLY production instructions, `review_only` for translation/romanization/pronunciation. Never send the `review_only` text to the music model.
9. **Validate music model capability**; use `lyrics_prompt` only with supported IDs and constraints. Quote/approve before any paid queue job.
10. **Save provenance**: input brief and album bible version, text model, prompt/template version, revision, human approval, localization review, music model/job IDs, output hashes and license review.

## Draft output example

```json
{
  "track_id": "t01",
  "title": "Lanterns in the Library",
  "language": "en",
  "song_summary": "An unlikely discovery opens a hopeful journey",
  "hook": "Follow the light, we'll find our way",
  "lyrics_native": "[Verse 1]\n...\n[Chorus]\n...",
  "style_prompt": "Original bright folk-pop, acoustic guitar and celesta, warm clear adult vocal, moderate tempo; distinct chorus",
  "review_only": {"translation_en": null, "romanization": null, "prosody_flags": [], "needs_native_review": false}
}
```

## Multilingual specifics

- **Write naturally** in the target language; do not assume a faithful literal translation will sing well. Localize metaphors and prosody, keep album-specific names constant.
- For bilingual music, assign language per section and document switches. Do not mix English by default. Tags for language may be **spoken aloud** by some music models; keep `[Verse]` tags clean and language details in `style_prompt` if necessary.
- LLM-written Hindi, Japanese, Gujarati etc. is **not** evidence that a selected music model can sing that language accurately. Treat Gujarati vocal output as experimental until native-speaker listening confirms it.
- Include romanization only as an editorial aid, never automatically append it to `lyrics_native`.

## Safeguards

Never copy protected lyrics, promise perfect originality, mimic a named artist's distinctive voice/melody or assume commercial rights. Human editorial/legal review is required for release. No auto-publishing, unlimited paid retries or unapproved audio generation. A model's self-score is not a listening test.

## References

`../../references/lyric-writing-prompts.md`, `../../references/lyric-quality-gates.md`, `../../references/venice-llm-api.md`, `../../scripts/venice_lyrics_pipeline.py`.
