# Venice-hosted text models for lyrics, narrative and album planning

**Research snapshot: 2026-11-14.** Venice text models write or review **words**; Venice music models generate **audio**. Use Venice's OpenAI-compatible `POST https://api.venice.ai/api/v1/chat/completions` for the text stage and `POST /audio/queue` for supported music generation. One Venice API key can generally access both subject to the user's account and quota. Always verify `GET /api/v1/models?type=text` and model-spec capabilities at runtime; prices, model IDs and availability can change.

| Model ID | Intended experiment / candidate role | Documented token pricing per 1M input / output (USD) | Caution |
|---|---|---:|---|
| `z-ai-glm-5-3-flash` | Budget first-pass drafts, bulk revisions, consistency lint, prompt shaping | $0.15 / $0.50 | Designed for reasoning, code, agents; creative quality needs testing |
| `aion-labs-aion-3-5` | Album concept, narrative character arcs, lyric story ideas | $3.75 / $7.50 | Provider positions model for stories, not validated by a songwriting benchmark |
| `claude-fable-5-2` | Higher-budget second opinion, line editing, imagery and storytelling QA | $8.00 / $40.00 | Not established as the best lyricist; high output-token cost |
| `qwen-3-8-max` | Multilingual alternative drafts and translation critique | $2.50 / $7.50 | Multilingual lyric fluency per language must be independently reviewed |
| `aion-labs-aion-3-5-mini` | Low-cost story outline alternatives | $0.875 / $1.75 | Narrative aptitude must be tested for short singable lyrics |

**Experimental routing (not a definitive ranking):**

- A themed children’s song in a well-supported language: GLM 5.3 Flash drafts 3 hooks; Aion 3.5 builds a story arc; human picks one; optional Fable 5.2 polishes; native editor signs off; music model synthesizes.
- A multi-track concept album: Aion 3.5 drafts album bible; GLM 5.3 Flash drafts individual tracks with short album-bible excerpts; Fable 5.2 evaluates final transitions selectively.
- Hindi, Spanish, Japanese or bilingual adaptation: Qwen 3.8 Max and GLM 5.3 Flash provide different candidate lyrics; native speaker judges naturalness. Do **not** claim language model competence based on marketing labels.
- Premium album: compare two different LLMs on **the same brief** and human-grade outcomes rather than assuming a costlier model always wins.

## Pricing formula

`text_generation_cost_USD = (input_tokens / 1_000_000 * input_rate) + (output_tokens / 1_000_000 * output_rate)`.

Example: one GLM Flash draft with 2,000 input tokens and 1,000 output tokens costs approximately $0.0008 at the snapshot rate, before retries, tool/search surcharges or minimums. This illustrates why lyric planning can be cheaper than repeated audio renders; do not confuse token price with the music-model track price.

## Model behavior that must be evaluated, not assumed

- Punchy refrain and distinct verse/chorus voice.
- Semantic accuracy and phonological/prosodic naturalness in each language/dialect.
- Stable character and motif memory **when supplied** in the request (not persistent memory automatically retained by Venice).
- Lyrics free of near-copying or overly similar hooks across tracks.
- Clean machine-readable JSON with or without native schema mode, depending on actual capability.

## Sources

- Venice text catalog: https://docs.venice.ai/models/text
- Venice chat endpoint: https://docs.venice.ai/api-reference/endpoint/chat/completions
- Venice Aion 3.5: https://venice.ai/models/aion-labs-aion-3-5
- Venice Fable 5.2: https://venice.ai/models/claude-fable-5-2
- Venice GLM 5.3 Flash: https://venice.ai/models/z-ai-glm-5-3-flash
- Venice Qwen 3.8 Max: https://venice.ai/models/qwen-3-8-max
