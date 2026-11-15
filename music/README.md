# 🎵 Music

### venice-music-skills
**Agent Skill Pack — Venice Music Prompt Engineering** (snapshot 2026-11-14). 12 modular skills for original music creation on Venice AI:

- **venice-music-director** — router: brief → model choice (ElevenLabs Music v2.5, MiniMax 2.6, ACE-Step 1.5, Lyria 3 Pro, Stable Audio 2.5, Sonilo V1.1) → safe `/audio/queue` request → QA
- **venice-album-architect** — themed albums: album bible → track narrative/sonic arc → release QA
- **venice-lyric-writer** — Venice text LLM → original lyrics → music-model handoff
- **venice-lyric-localizer** + **venice-multilingual-songwriting** — singable multilingual adaptation, back-translation, pronunciation QA
- **venice-music-quality-review** — 100-point acceptance rubric, failure taxonomy, iteration loop

Plus `references/` (model matrix, API contract, prompt patterns, 9 lyric-writing prompt patterns, evaluation), `scripts/` (dry-run request builder, executable lyrics pipeline — dry run by default), `examples/`.

**Install:** copy any `skills/<name>/` into your agent's skill path; start with `venice-music-director`. Keep the pack directory together (skills reference `../../references/`).
