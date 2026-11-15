---
name: venice-multilingual-songwriting
description: Prepare culturally fluent, singable, original lyrics and compatible music prompts for Venice AI models in English, Spanish, Portuguese, French, German, Hindi, Bengali, Gujarati (experimental), Mandarin, Japanese, Korean, Arabic, Tamil and bilingual mixes; handle script, pronunciation, dialect and quality assurance.
---

# Multilingual songwriting for AI music

This skill turns a music idea into **singable** lyrics, production prompts and pronunciation QA. For Venice LLM-generated lyric drafts use `../venice-lyric-writer/SKILL.md`; for cross-language album adaptations use `../venice-lyric-localizer/SKILL.md` and preserve the versioned album glossary. Read `../../references/multilingual-guide.md`, `../../references/multilingual-examples.md`, `../../references/evaluation.md` plus the selected model skill.

## Source-of-truth separation

Produce these distinct artifacts:

```yaml
language: hi
locale: hi-IN
script: Devanagari
prompt_en: "Original Hindi-language children's folk-pop..."
lyrics_native: |
  [Verse 1]
  सुबह की किरणें आईं
  नया सवेरा संग लाई
  [Chorus]
  चलो, चलो, साथ चलो
  सपनों के पथ पर आगे बढ़ो
romanization_for_review_only: "..."
translation_for_review_only: "..."
code_switching: prohibited
native_review: required
```

Only `prompt_en` and `lyrics_native` go into the Venice composition request. Do not accidentally pass translations/transliterations as sung lyrics.

## Process

1. Determine original story/topic, intended age, target singer language, dialect, script, vocal delivery, genre and length.
2. Write a **new** lyric directly in the target language. Localize imagery and cultural references; avoid literal translation if it forces unnatural rhythm.
3. Use simple structures: `[Verse 1]` two to four short lines, `[Chorus]` two repeatable lines, optionally `[Bridge]` and `[Outro]`. Keep structural markers in English.
4. Make 2–4 syllable/mora musical hooks; if intended for a child, prioritize simple repeated phrases and a warm, clear adult voice.
5. Create a concise **English** style caption naming the vocal language, dialect when relevant and specific instruments. In native Lyria settings, the prompting language itself can be tested; on Venice the request is text-based and English technical captions are a dependable starting hypothesis, not a universal rule.
6. If provider supports a separate lyric field, use it; otherwise embed `Lyrics:` plus exact original lines in prompt. Never send `language_code` unless metadata shows support.
7. Ask native reviewer to check spelling, natural diction, names and pronunciation; **listen to actual output**. Record language failures and retry selectively.
8. For code switching, assign one language per line or one language to verse and another to chorus. Do not use accidental English filler; repeat the exact requested mix.

## Model selection for languages

- First compare **ElevenLabs Music v2.5** and **MiniMax v2.6** for polished vocals; **ACE-Step 1.5** for inexpensive multilingual explorations.
- **Lyria 3 Pro** on Venice lists EN, DE, ES, FR, HI, JA, KO and PT. Do not send unsupported-language requirements to it as a guaranteed capability.
- ACE-Step native whitelist includes `hi`, `bn`, `ta`, `te`, `ar`, `yue` and others, but not `gu` at research time. **Gujarati is experimental** on the documented stack. If sung Gujarati fidelity is crucial, do not claim a confirmed solution until a rendered sample has been judged by a native speaker.

## Bilingual example (Spanish/English)

```text
Production prompt: Original bilingual Spanish-English upbeat acoustic pop,
110 BPM, G major; precise Spanish pronunciation in verse and English in chorus,
nylon guitar, light hand percussion, warm approachable lead voice, children-safe.
Lyrics:
[Verse 1 - Spanish]
Vamos juntos a explorar
Una estrella brillará
[Chorus - English]
Side by side, we find our way
Every path begins today
```

If tags with language names cause sung tag leakage, use standard `[Verse]`/`[Chorus]` markers and place language switching instructions exclusively in production caption.

## Unacceptable assumptions

- '59 languages' does not mean equal pronunciation quality for every tongue.
- Transliteration is not a universal fix for a model that lacks support for a script.
- Native voice or TTS capability is not equivalent to **sung** vocal capability.
- Named cultural genres must be used respectfully; do not represent an entire region as one sound.
- Don't replace the user's requested language with Hindi, Spanish or English without permission.

Useful examples: `../../references/multilingual-examples.md`.
