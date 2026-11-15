---
name: venice-album-architect
description: Design and manage original themed music albums using Venice LLMs, including concept bibles, tracklist arcs, recurring motifs, narrative continuity, language strategy, lyric handoff and album-level quality control.
---

# Venice Album Architect

Read `../../references/album-production-playbook.md`, `../../references/llm-model-selection.md`, `../../references/lyric-writing-prompts.md`, and `../venice-lyric-writer/SKILL.md`.

## Core objective

Translate a **theme** (e.g. magical library, ocean explorer, kindness, sleep adventures, nature through the seasons) into an album that sounds and reads like a coherent project, **not** N near-identical standalone songs.

## Album creation

1. **Album brief**: target listeners, theme, purpose, 4–12 tracks (default 6), approximate track length, primary and secondary languages, genre range, vocal/instrumental balance, sensitivity, price ceiling, commercial status and desired story/emotional arc.
2. **Album bible** in persistent JSON: `album_id`, project/series, working title, one-sentence promise, audience, listening situations, world and character canon, positive/negative thematic boundaries, recurrent images, optional musical leitmotif description, sonic palette, preferred vocal register/voice description, language/dialect/script plan, pacing policy, track titles, hook policy, banned repeated phrases, legal/review flags. A `leitmotif_description` is a creative instruction; the same text does **not** guarantee the generated melody will recur identically across independent AI audio calls.
3. **Track map**: each track must have a specific topic/scene, narrative role, emotion at start/end, target energy, tempo band, instrumentation, lyric persona, refrain seed, 3 distinctive images, language and adjacency constraints. Spread track energy across the album; separate similar genres and tempos. Track 1 establishes, middle develops and varies, closer resolves or leaves a deliberate reprise.
4. **Lyrical arc**: produce 3 hook candidates per track and pick the least generic; ban recycled couplets between songs. Use cross-track motif ledger to repeat *ideas* sparingly, with intentional evolution.
5. **Generate one track at a time** with `venice-lyric-writer`. Freeze earlier approved lyrics; provide a short context digest of album bible and prior approved hooks so the context stays relevant.
6. **Localize at album scale**, not independently: character name spelling, repeated catchphrase, pronouns, age register and style should be consistent within each language. Use `venice-lyric-localizer`.
7. **Prepare music queue** via `venice-music-director` and the applicable provider skill. Respect per-model language and lyrical capability. Repeat stable sonic descriptors to encourage identity but assess actual continuity by ear.
8. **Album QC**: track lyrical scores, language review, quality of audio, relative loudness and transitions, recurring imagery counts, exact repeated line overlap, child-safety and licensing/commercial review. Keep rejected variants distinguishable from approved masters.

## Deterministic metadata examples

```yaml
album_id: cloud-library-001
album_title: The Library of Little Stars
theme: Finding courage through curiosity
arc: wonder -> uncertainty -> discovery -> teamwork -> joyful resolution
motifs: [paper lanterns, maps, constellations]
sonic_identity:
  instrumentation: acoustic guitar, gentle celesta, brushed percussion
  stable_vocal_description: warm clear adult voice; friendly enunciation
  leitmotif_description: four-note ascending hopeful figure, used as an *inspiration* not exact audio control
tracks:
  - id: t01
    title: The First Spark
    story_role: invitation
    energy: medium
    lyric_pov: first-person plural
    hook_seed: every door begins with a question
    language: en
  - id: t02
    title: The Quiet Corridor
    story_role: moment of doubt
    energy: low
    lyric_pov: first-person singular
    hook_seed: a small light can be enough
    language: es
```

## Deliverables

- Editable album bible JSON + prose summary
- Ordered tracklist and distinctive song briefs
- For each track: lyric prompt and structured native lyrics, approved status, production prompt, selected music model/capability check, optional translated variants, QA notes
- Album-level consistency report; provenance and budget report

No audio is rendered by this skill unless explicitly requested, account access exists, budget/authorization conditions are met, and a supported music API request is constructed. The album bible is a persistent **application file**, not memory magically shared across Venice API calls.
