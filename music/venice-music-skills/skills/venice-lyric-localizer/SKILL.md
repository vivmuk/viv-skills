---
name: venice-lyric-localizer
description: Adapt original approved song lyrics into singable multilingual versions while preserving an album's themes, hooks, characters, emotional beats, script choice and approximate rhythmic shape using Venice text LLMs.
---

# Venice Lyric Localizer

Read `../../references/multilingual-guide.md`, `../../references/lyric-writing-prompts.md`, `../../references/lyric-quality-gates.md`, and `../venice-multilingual-songwriting/SKILL.md`.

## Principle

**Adapt for singing; do not literally translate prose.** The unit of fidelity is listener understanding, melodic phrasing, emotional direction, and recurring motifs—not word-by-word equivalence. Distinguish a translation, an adaptation, and a new song inspired by the same album theme in metadata.

## Workflow

1. Input frozen source lyrics, album lexicon, song purpose, desired target language/region/dialect/script, listener age, optional target BPM and line/syllable profile. Never infer a locale from language alone if specificity matters.
2. First generate a faithful **meaning map**: for each section, images, metaphor, rhyme anchors, hook meaning, plot information, important proper nouns and permitted alterations.
3. Write **directly in target native script** with singable line lengths. Do not copy source-language rhyme; build target-language sound pattern and natural prosody. Validate agreement, idioms, dialect and cultural assumptions.
4. Preserve fixed character names from an album glossary. Track approved local aliases/transliterations consistently; do not randomly localize proper names.
5. Provide: `lyrics_native`, English back-translation in `review_only`, transliteration only if useful for **review**, pronunciation flags, syllable/mora estimates per line, tricky phonemes, and a short native-editor checklist.
6. Have a native speaker review. For Gujarati and other unverified sung languages, separately test the **music model's vocal output** before promising release-quality tracks. Rewriting text cannot make a model phonologically competent.
7. Confirm if the song uses one language, section-level bilingual switching, or tightly controlled code-switching; document all decisions in album language bible.
8. Pass only clean native lyrics and a language-specific style prompt to the music director. Exclude English back-translation, glossary and editorial notes from sung content.

## Structured output

```json
{
  "source_language": "en",
  "target_language": "hi",
  "target_locale": "hi-IN",
  "target_script": "Devanagari",
  "adaptation_type": "singable_adaptation",
  "hook_equivalence_note": "Keeps invitation and hopeful tone, adjusts rhyme",
  "lyrics_native": "[Verse 1]\n...\n[Chorus]\n...",
  "review_only": {
    "back_translation_en": "...",
    "romanization": "...",
    "prosody_flags": [],
    "needs_native_review": true
  }
}
```

## Do not

- Send a bilingual glossary as lyrics.
- Declare a machine translation perfectly accurate without native review.
- Force English rhyme or literal syllable parity at the expense of natural language.
- Assume any LLM-supported writing language is automatically supported by ElevenLabs/MiniMax/ACE-Step/Lyria **singing**.
- Change an approved song's meaning or age rating without surfacing it.
