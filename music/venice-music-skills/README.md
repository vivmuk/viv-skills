# Venice Music Prompt Engineering — Agent Skill Pack

**Research snapshot:** 2026-11-14. **Status:** Documentation-backed playbooks; no billable generation or live audio evaluation performed.

This package provides modular `SKILL.md` files (Agent Skills-style YAML frontmatter) for **Venice LLM-powered original lyric writing, themed album production, multilingual adaptation**, and generating original instrumental and vocal music through Venice AI, plus prompt templates, API compatibility rules, evaluation rubrics, and examples. The target is **original music tracks**, not sound-extraction from copyrighted recordings. An optional extraction guide explains what the underlying ACE-Step model can do and what is not confirmed through Venice.

## Installation

Copy any `skills/<name>` directory into your agent's skill search path (e.g. `.agents/skills/` or `.claude/skills/`). Install `venice-music-director` first for routing, and the specialist skills for your models and languages. Reference files live in `references/` and are referenced using relative paths from the pack root; keep the full directory together if your tool does not resolve relative paths across skills.

## Index

- `skills/venice-music-director/SKILL.md` — music brief → model selection → safe Venice request → QA
- `skills/venice-album-architect/SKILL.md` — theme → canonical album bible → track narrative/sonic arc → release QA
- `skills/venice-lyric-writer/SKILL.md` — Venice text LLM → original lyrics → music-model handoff
- `skills/venice-lyric-localizer/SKILL.md` — singable multilingual lyrical adaptation, back-translation and native review
- `skills/venice-elevenlabs-music/SKILL.md` — Music, v2, v2.5; premium vocals and structure
- `skills/venice-minimax-music/SKILL.md` — Music 2, 2.5, 2.6; structured lyrics and vocal tracks
- `skills/venice-ace-step-15/SKILL.md` — low-cost multilingual exploration
- `skills/venice-lyria-3-pro/SKILL.md` — Lyria 3 Pro; lyric language, cinematic structures
- `skills/venice-stable-audio-25/SKILL.md` — instrumental beds and sound design
- `skills/venice-sonilo-v1-1/SKILL.md` — scoring video scenes
- `skills/venice-multilingual-songwriting/SKILL.md` — language-specific lyric authoring and pronunciation QA
- `skills/venice-music-quality-review/SKILL.md` — grading, failure taxonomy, iteration loop
- `references/model-matrix.md` — supported routes and model choices
- `references/venice-api-contract.md` — quote → queue → poll → save → complete
- `references/prompt-patterns.md` — strong prompt formula and music vocabulary
- `references/multilingual-guide.md` — text encoding, code-switching, script and diction
- `references/multilingual-examples.md` — original prompts/short lyrics in 12 languages
- `references/evaluation.md` — 100-point acceptance rubric and test protocol
- `references/extraction-vs-generation.md` — source separation, audio extraction distinctions
- `references/llm-model-selection.md` — Venice text model IDs, costs and experimental routing
- `references/venice-llm-api.md` — text-generation API, structured JSON and lyric handoff
- `references/lyric-writing-prompts.md` — 9 complete LLM prompt patterns for album/track/localization/editing
- `references/lyric-quality-gates.md` — scoring rubric and revision policy
- `references/album-production-playbook.md` — album bible, track map, continuity, release gates
- `examples/briefs.json` — sample input briefs for songs and instrumentals
- `examples/album-briefs.json` — 2 themed album briefs for LLM planning
- `examples/album-blueprint.json` — partial original mock album bible for track drafting
- `examples/dry-run-album-plan.json`, `examples/dry-run-track-lyrics.json` — API request previews, not generated lyrics
- `scripts/venice_request_builder.py` — conservative, free dry-run request compiler using supplied catalog metadata; `--from-llm` requires human approval
- `scripts/venice_lyrics_pipeline.py` — executable text LLM album plan / song lyric draft / adaptation / review, **dry run by default**, opt-in live call, never audio
- `scripts/check_package.py` — validates skill headers, links and bundled JSON

## Suggested workflow

1. For **albums from themes**: start with `venice-album-architect`, ask a Venice-hosted LLM for a tracklist and album bible, then use `venice-lyric-writer` per track (and `venice-lyric-localizer` for multilingual versions). Persist and approve the source lyrics before music rendering. The same Venice API key handles both text and music endpoints if access is enabled.
2. Read `venice-music-director` and choose the model by task, quality, language and budget.
3. Read `venice-multilingual-songwriting` for any sung language other than English or for code-switching.
4. Read the model-specific skill and appropriate examples. Write **style instructions in English** and **lyrics in the target language/script** unless a specific provider advises otherwise.
5. Call Venice `GET /api/v1/models?type=music` with the actual account key, if available, and build requests **only from `model_spec` flags**; cached model names are not a substitute for runtime capability checks.
6. For each candidate: quote before queue, save returned bytes, review pronunciation and policy/licensing, then keep or revise one controlled variable.

## Production safeguards

- Do not fabricate `language_code`, `negative_prompt`, `composition_plan`, `bpm`, `audio_reference`, `image`, `seed`, or other fields on Venice `/audio/queue`: these are **not general fields** on that endpoint. Some exist in a **provider-native** API, not necessarily on Venice.
- `lyrics_prompt` is supported only when `model_spec.supports_lyrics`; `force_instrumental`, `lyrics_optimizer`, and duration are capability-gated.
- Hindi and Japanese examples are documentary-supported on selected models; Gujarati and other lower-resourced languages are **experimental unless explicitly verified per model**. Do not equate a 50+-language statement with guaranteed quality in every language.
- Do not request replicas of identifiable artists' voices or copyrighted melodies/lyrics. Verify music licensing and the account's permitted use prior to commercial distribution.
- This is a **prompt-engineering skill pack**, not a claim that every example has been rendered or objectively benchmarked.

## Primary official sources

- Venice official music skill: https://github.com/veniceai/skills/blob/main/skills/venice-audio-music/SKILL.md
- Venice model discovery skill: https://github.com/veniceai/skills/blob/main/skills/venice-models/SKILL.md
- Venice model directory: https://venice.ai/models
- ElevenLabs best practices: https://elevenlabs.io/docs/overview/capabilities/music/best-practices
- ElevenLabs composition plans: https://elevenlabs.io/docs/eleven-api/guides/how-to/music/composition-plans
- ACE-Step official guide: https://github.com/ace-step/ACE-Step-1.5/blob/main/docs/en/ace_step_musicians_guide.md
- Stable Audio 2.5 guide: https://kb.stability.ai/knowledge-base/stable-audio-2.5-prompt-guide
- Venice Lyria 3 Pro: https://venice.ai/models/lyria-3-pro
- Venice MiniMax Music 2.6: https://venice.ai/models/minimax-music-v26

## Important version boundary

Provider-native **ElevenLabs** API supports `music_v2_5` composition plans; **Venice** uses `elevenlabs-music-v2-5` on its own `/audio/queue`. Do not pass an ElevenLabs-native JSON plan directly to Venice unless its live API contract explicitly adds that support. Similarly, Google's newer provider-native Lyria 3.5 documentation does **not** prove that `lyria-3.5` is on Venice; this pack documents the Venice-listed `lyria-3-pro`.

## Example: Venice LLM creates lyrics for a themed album

Both commands below are **offline dry runs** and do not spend credits or generate audio:

```bash
python scripts/venice_lyrics_pipeline.py plan \
  --input examples/album-briefs.json --album-index 0 \
  --output /tmp/album-plan-request.json

python scripts/venice_lyrics_pipeline.py draft \
  --input examples/album-blueprint.json --track-id 02 \
  --output /tmp/lyric-request.json
```

For a **real** single text-generation call, set `VENICE_API_KEY` securely and add `--execute --output /tmp/venice-lyric-result.json` after confirming model availability, budget and API terms. That generates **text only**. A separate music queue call is required after human lyric approval.

Original themed album examples and templates in this package are illustrative; no billed LLM calls or audio listens were executed during creation.

## From approved Venice-generated words to a real music-model payload

Once the lyricist LLM has generated a candidate, a human/editor (or your explicit application approval step) saves `lyrics_native` and `style_prompt` together with `approved: true`. With a **fresh Venice music-model catalog**, the existing `venice_request_builder.py --from-llm` compiles a supported `quote_body` and `queue_body` without spending any credits. Unapproved lyrics are rejected. See `references/venice-llm-api.md` for the full example.
