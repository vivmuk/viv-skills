---
name: venice-ace-step-15
description: Prompt ACE-Step 1.5 on Venice for budget original songs, many-language vocal exploration, instrumentals and fast song-structure experiments. Distinguish the Venice text-to-music wrapper from ACE-Step's standalone vocal_language, extract, repaint, audio reference and editing modes.
---

# ACE-Step 1.5 on Venice

**Venice ID:** `ace-step-15`. The original upstream ACE-Step 1.5 is an open-weight audio system with a planner and diffusion synthesis. Upstream docs report 50+ lyric languages and recommend detailed descriptions plus section tags. Venice's generic queue exposes a narrower request contract.

## Writing the caption

Describe music as if briefing a production team: `[genre] + [tempo/feel] + [melodic instruments] + [groove] + [voice character/language] + [mood] + [song development]`. The upstream model accepts terse comma-separated tags or natural language; specificity tends to help adherence. Do **not** copy a native `caption`, `vocal_language`, `bpm`, `keyscale`, `thinking`, `reference_audio`, `task_type`, or `sample_mode` field into Venice `/audio/queue`; use its documented `prompt` and capability-approved `lyrics_prompt`, etc.

## Venice-friendly lyric example (Bengali)

```json
{
  "model":"ace-step-15",
  "prompt":"Original Bengali-language light indie-folk song, 96 BPM, lilting 6/8 feel, acoustic guitar picking, airy bamboo flute, gentle hand percussion, clear warm female vocals in natural Bengali, short relaxed verses and uplifting recurring chorus, clean intimate recording",
  "lyrics_prompt":"[Verse 1]\nনতুন ভোরে আলো হাসে\nছোট্ট পাখি গান শোনায়\n[Chorus]\nচলো সবাই পথের ডাকে\nস্বপ্ন নিয়ে দূরে যাই"
}
```

**Gate the `lyrics_prompt` field on `model_spec.supports_lyrics`**; do not blindly submit this draft. If unsupported, move a clearly separated lyric block into `prompt` and note that accurate singing is less reliable.

## Other practical examples

- Instrumental: `Original 40-second whimsical chamber-folk instrumental, 114 BPM, marimba and pizzicato violins carry a bouncing 4-note motif over soft shakers and warm upright bass; cheerful resolved ending; no vocals`. Use `force_instrumental:true` only if model supports it.
- Arabic vocal: `Original Modern Standard Arabic warm folk-pop, 90 BPM, oud, qanun and soft hand drums, clear intimate vocals and short syllabic phrases`; put Arabic lyrics in `lyrics_prompt`.
- Japanese vocal: `Original Japanese-language dreamy city pop, 105 BPM, electric piano, round synth bass, clean female lead with carefully enunciated Japanese`; use kana/kanji and shorten overloaded lines.

## Languages and boundaries

Upstream published list includes English, Chinese, Cantonese, Japanese, Korean, Hindi, Bengali, Tamil, Telugu, Arabic, German, French, Spanish, Portuguese, etc. The published source whitelist does **not** include Gujarati (`gu`) as of this research snapshot: classify Gujarati output as experimental rather than established support. Language metadata in the standalone ACE-Step APIs cannot be passed to Venice unless specifically supported by current Venice schema.

## Standalone ACE-Step versus Venice

Upstream open-weight project supports `vocal_language`, `bpm`, `keyscale`, source-audio `extract`, cover, repainting, audio codes and optional local instrumentals. The upstream tagged prompt format `<prompt>...</prompt><lyrics>...</lyrics>` is relevant to some *other* API hosts; it does **not** imply Venice uses XML tags as request fields. Use separate actual Venice JSON fields.

## Evaluate

Compare 2–3 outputs for articulation and rhythm at a low BPM before spending on longer versions. Native listeners score words and proper names. Estimate the approved-track cost, not merely per-call cost. ACE-Step is an effective inexpensive test candidate, not guaranteed to outperform premium models.

Sources: https://github.com/ace-step/ACE-Step-1.5/blob/main/docs/en/Tutorial.md ; https://github.com/ace-step/ACE-Step-1.5/blob/main/acestep/constants.py ; https://huggingface.co/docs/diffusers/api/pipelines/ace_step ; https://venice.ai/models/ace-step-15
