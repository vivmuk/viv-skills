# Lyrics and albums: quality rubric and release gates

Score each **lyrics** draft out of 100, independent of audio. Do not mistake a text score for an actual sung rendition.

| Dimension | Max | Reject / revise when |
|---|---:|---|
| Theme/story specificity | 15 | Generic words could belong to any song |
| Original memorable hook | 15 | No clear repeatable chorus, or feels derivative |
| Singability and prosody | 20 | Hard to breathe/sing, uneven stresses, crowded syllables |
| Natural language and idiom | 15 | Forced grammar, awkward literal translation, inconsistent dialect |
| Emotional arc | 10 | No movement or unresolved conflicting meaning |
| Form and repetition | 10 | Missing sections, section tags sung as words, accidental duplication |
| Imagery and tone | 10 | Bland clichés, unsettling child imagery, inappropriate register |
| Album canon/track differentiation | 5 | Character drift or largely recycled phrases |

**Suggested passing thresholds**: 85+ textual score for a candidate draft, **no critical safety/rights flags**, native review for any non-native-language release and listening review of generated audio. Scores are editorial heuristics, not scientific benchmarks.

## Practical checks

- Hooks: Could the listener remember one sentence after one hearing? Is it related to the song's particular story? Are repeated chorus lines textually identical?
- Prosody: Estimate syllable count (for Japanese, mora). Highlight tricky consonant clusters and stressed beats; inspect rather than forcing one formula across all languages.
- Script: Proper Unicode, consistent script, no accidentally inserted English line or repeated transliteration and native script in a sung block.
- Album overlap: comparison of exact normalized lines across **different** tracks (not repeated chorus within one track) and repeated uncommon phrases. Human review for semantic similarity.
- Creative quality: after automatic checks, a native-speaking human should revise weak hooks, idioms and rhyme, especially for children.
- Audio: listen to actual model output for omitted or invented words, language drift, pronunciation, rhythm, overly loud mix and long silence. This is a separate 100-point audio QA score found in `evaluation.md`.

## Revision directives that work

- "Keep hook exactly; change Verse 2's perspective to the child navigator and remove abstract adjectives."
- "Preserve the emotional promise of the Spanish original but reduce each Japanese line to a comfortable sung phrase; use natural mora and rhyme where it arises."
- "Replace rhymes that demand unnatural grammar. Three alternatives, ordered by singability."
- "Retain album motif ‘paper lantern’, but find a different interpretation than Track 1."

Avoid automated copyright conclusions; no overlap test can prove a text is legally original.
