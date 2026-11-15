# Multilingual songwriting and singing — production workflow

## Define the language requirement precisely

Treat these as independent choices: `user_interface_locale`, `lyrics_language`, `lyrics_script`, `singer_pronunciation_or_dialect`, `prompt_instruction_language`, `code_switch_policy`, `translated_display_lyrics`, and `model_support_confidence`. English instructions with Hindi lyrics is often a better starting point than a fully translated technical prompt; localize prompts experimentally for Lyria/ElevenLabs when needed.

### Default workflow

1. **Localize, do not simply translate.** Adapt phrases for idiom, age group, rhyme and culture while preserving story concepts, key names and the intended meaning. Obtain a competent native-speaker review for anything distributed publicly.
2. **Choose native writing system** when the model supports it: Hindi Devanagari, Japanese kana/kanji, Korean Hangul, Arabic script, simplified Chinese characters, Gujarati script, etc. Provide faithful romanization only when specifically needed for pronunciation fallback or a separate guide track. Avoid mixed romanized/native spellings within the same line unless intentional.
3. **Write for singing**: one idea per line, short clauses, breathing room, chorus repetition, phoneme-rich open vowels for long notes, and fewer dense multisyllabic lines in fast meters. Count syllables/moras *within the language*; never assume English syllable rules fit Japanese mora timing or Mandarin tones.
4. **Use a stable separation**: `prompt` = English music production + target vocal language, `lyrics_prompt` = exact target-script lines (if model accepts it). Specify `Do not translate, add English filler, or speak section labels`.
5. **Mark dialect carefully**: Brazilian vs European Portuguese, Latin American vs Castilian Spanish, Modern Standard Arabic vs dialect, Mandarin vs Cantonese, Hindi vs Urdu, and regional pronunciations. Do not assume a language label guarantees an accent.
6. **Allow intentional code-switching** only when requested. Keep each line in one script/language if the model mispronounces mixed-script fragments. Use a bilingual call-and-response hook to make transitions clear.
7. **Pronunciation QA**: ask a native listener to score intelligibility, consonants, name pronunciation, code-switch boundaries, lexical tones, vowel length and natural grammar. Transcribe output with independent ASR as an imperfect pre-screen; compare to ground truth by language/segment, not only global WER.
8. **Iterate the lyrics, not just the music prompt**: simplify hard consonant clusters; change bad rhyme, reduce tempo, shorten lines, or isolate a difficult phrase. Retain story names unless user authorizes adaptation.

## Documented model-language boundaries

- **ACE-Step 1.5 native**: developer docs claim 50+ lyric languages; the source-code language whitelist includes EN, ES, FR, DE, IT, PT, ZH, YUE, JA, KO, HI, BN, AR, TA, TE, etc. **Gujarati (`gu`) is not in that published whitelist.** Original model has `vocal_language`; Venice `/audio/queue` currently does not document a direct `vocal_language` parameter. Treat `gu` as experimental and inspect the current catalog before promising it.
- **ElevenLabs**: multilingual vocal capability documented; Music v2 and v2.5 improve delivery. Public provider pages list a wide range, but that does not establish identical fidelity across all scripts/dialects.
- **Lyria 3 Pro on Venice**: Venice explicitly lists eight languages: EN, DE, ES, FR, HI, JA, KO, PT. Do **not** generalize Google's Lyria 3.5 native documentation into Venice 3 Pro capabilities.
- **MiniMax 2.6**: performs strongly on music/vocals but public Venice page cautions that non-CN/EN optimization lacks benchmarking. Verify other languages empirically.
- **Stable Audio / Sonilo**: prefer instrumental/soundtrack use if language fidelity is the primary requirement.

## Special issues by language family

| Language/script | Common failure | Mitigation |
|---|---|---|
| Hindi (देवनागरी) | Schwa insertion/deletion, retroflexes, uneven meter | Shorter lines, deliberate stress cues in production prompt, native reviewer |
| Gujarati (ગુજરાતી) | Model may not support script or pronunciations | Treat as experimental, fallback to Hindi *only with approval*, otherwise instrumental + separately produced spoken narration (not equivalent to sung Gujarati) |
| Bengali (বাংলা) | Vowels/consonant merger and unnatural stress | Native-script simple lines; test chorus at lower BPM |
| Tamil (தமிழ்) / Telugu (తెలుగు) | Long syllable groups and agglutination | Leave extra beat space, short lines, native review |
| Mandarin (简体中文) | Lexical tone conflicts with melody | Short clear phrases, simple melodic contour, human check of meaning |
| Cantonese (粵語) | Tonal/melody interaction and script ambiguity | Explicitly label Cantonese, traditional Chinese where appropriate, native speaker QA |
| Japanese (日本語) | Mora density and small-tsu timing | Count mora, avoid overloaded syllables, separate melody and lyrics |
| Korean (한국어) | Assimilation and syllabic clipping | Short natural Hangul lines, allow vowel room |
| Arabic (العربية) | Dialect mixing, right-to-left rendering, diacritics | Identify dialect, verify punctuation and native review; preserve RTL encoding |
| Spanish (español) | Stress shift between dialects | Specify region if important, balance syllabic hooks |
| Portuguese (português) | Brazilian/European pronunciation divergence | State `Brazilian Portuguese` or `European Portuguese` |
| French (français) | Liaison and silent-letter pronunciation | Prefer sung natural lines, avoid awkward elision |

## Unicode / data handling

Store UTF-8; normalize input to NFC without stripping meaningful accents; retain Chinese characters, Indic signs and Arabic marks. Treat RTL UI direction separately from lyric bytes. Avoid stripping Unicode zero-width joiners indiscriminately in Indic scripts. Do not lowercase proper names or translate name spellings without review. Keep a `display_lyrics` field separate from `singing_lyrics`, and `transliteration_for_review` separate from the actual API payload. Never depend on the model to return a reliable, complete lyric transcript.

## Quality criteria for language

Record: exact desired language and script; whether any other language appears without authorization; human intelligibility 1–5; phonetic or lexical mistakes with timestamps; code-switch correctness; harmful/culturally inappropriate constructions; correctness of character names. If quality is unreliable, move to a different supported model instead of claiming capability.

Sources: https://github.com/ace-step/ACE-Step-1.5/blob/main/acestep/constants.py ; https://huggingface.co/docs/diffusers/api/pipelines/ace_step ; https://venice.ai/models/lyria-3-pro ; https://elevenlabs.io/docs/overview/capabilities/music
