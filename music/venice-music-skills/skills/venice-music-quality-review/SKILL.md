---
name: venice-music-quality-review
description: Evaluate and iteratively improve Venice-generated music: language accuracy, sung lyric adherence, musicality, prompt alignment, originality, safety, mastering glitches, cost-per-approved-track and storybook/video suitability. Use after a render, before releasing multilingual tracks.
---

# Music Quality Review

Read `../../references/evaluation.md`. Evaluation must be based on **actual generated audio** plus ground-truth brief/lyrics; do not simulate listening or declare a render successful on prompt alone.

## Review sequence

1. Gather original brief, `prompt`, `lyrics_prompt`, locale, model, runtime model capabilities, expected duration and actual audio file.
2. Verify audio integrity (playable file, correct type, measured duration, clipping, silence, glitch/harshness). Confirm instrumental if instrumental requested.
3. Independently transcribe/inspect the output. ASR on singing is noisy: use native human reviewers for precise content and pronunciation, especially proper names and tone languages.
4. Score rubric: language 25, lyric fidelity 20, musicality 15, brief 15, originality/rights 10, audio 10, app use 5. Report scores and reasons, not a naked total.
5. Identify the **single dominant failure category** and propose one controlled next iteration or different model. Keep original lyrics unchanged during model A/B testing.
6. If intended for children, check volume/dynamic surprises, listenability on low-cost phone speakers, repeat fatigue, and room for narration.
7. Verify licensing and originality before commercial use. Avoid asking the generator to copy a known song, performer voice, or protected lyrics.

## Compact output

```yaml
model: minimax-music-v26
language: es
actual_audio_reviewed: true
score:
  language: 22/25
  lyrics: 16/20
  music: 13/15
  brief: 13/15
  originality_and_rights: 10/10
  technical: 9/10
  app_use: 4/5
  total: 87/100
blocking_findings: []
next_step: accept
```

Replace illustrative scores with evidence from actual listening; never publish the sample block as a real benchmark result. For repeated API integration runs, log quoted/genuine cost and the count of accepted tracks.

## New lyric + album gates

Before music rendering, use `../../references/lyric-quality-gates.md` for original text quality, natural prosody and the 85/100 editorial candidate threshold. For albums, score separately on track uniqueness, motif continuity, story arc, age level and bilingual consistency. Distinguish **text-side lyric review** from actual **audio listening evaluation**; passing either alone is not enough to publish. Record the LLM used and approval state.
