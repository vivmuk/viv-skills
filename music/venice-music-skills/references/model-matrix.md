# Venice music model routing matrix

Snapshot 2026-11-14. **Catalog claims and pricing can change.** Always resolve models through `GET /api/v1/models?type=music` with your API key, and examine each returned `model_spec`. Some entries in the `music` category are sound effects or long-form voice, not song composers.

| Venice model ID | Choose for | Prompting priority | Multilingual notes | Venice /queue caution |
|---|---|---|---|---|
| `elevenlabs-music-v2-5` | Premium vocal fidelity, cinematic arrangements, expressive acoustic instruments | Describe genre, mood,  BPM/key, studio production, transitions, vocalist; short original section-tagged lyrics | Eleven Music is multilingual; strong documented examples include EN/ES/DE/JA; specific languages and fidelity depend on model | Lyrics may need to be integrated in `prompt` if `supports_lyrics` is false; native composition plans and audio reference are **not established** on Venice queue |
| `elevenlabs-music-v2` | Premium v2 comparison, rapid structured songs | Similar to v2.5; explicit verse/chorus and vocal delivery | Multilingual supported | Check exact supported fields |
| `elevenlabs-music` | Legacy integration / backwards compatibility | Five-part descriptive prompt; instrumental flag when available | Multilingual described | Do not assume legacy ID is same as v2.5; original integration can be upgraded after tests |
| `minimax-music-v26` | Original lyric songs, pop, strong vocal presence, cost-sensitive | English style prompt + target-script `lyrics_prompt`, `[Verse]` / `[Chorus]` | CN/EN emphasis documented; assess other languages case by case | `lyrics_prompt` minimum 10 chars unless `force_instrumental`; **do not assume** v2.6 accepts `lyrics_optimizer`; verify spec |
| `minimax-music-v25` | Lyric songs, auto-generated lyric experiments | Separated style and lyrics, recognizable song form | Useful for multilingual tests, not guaranteed coverage | Needs nontrivial lyrics unless instrumental **or** `lyrics_optimizer=true`; optimizer and lyrics are mutually exclusive |
| `minimax-music-v2` | Budget baseline vocal song | Vocal color, sectioned lyrics | Test language empirically | Requires nonblank `lyrics_prompt`; no instrumental shortcut claimed |
| `ace-step-15` | Budget iterations, varied vocal languages, new arrangements | Detailed caption, brief repetitive chorus, target native script | Original ACE-Step has 50+ languages; local model supports vocal_language. Venice may not expose it | Check whether `lyrics_prompt`/duration are available; no general `/audio/queue` `vocal_language` flag |
| `lyria-3-pro` | Narrative song/film cue in a supported language | Genre, scene-to-scene arrangement, explicit lyric language and verses | Venice lists EN, DE, ES, FR, HI, JA, KO, PT | Max ~184s; no Venice negative style field; don't conflate with native Lyria 3.5 |
| `stable-audio-25` | Instrumental, texture, ambient or game/ad beds | Genre → instruments → mood → tempo → production | Instrumentals need no language | Native audio inpainting ≠ verified Venice inpainting API |
| `sonilo-v1-1-music` | Matching soundtrack to video mood and edits | Scene action, emotional arc, no sung lyrics by default | Language mostly relevant to preserving accompanying dialogue, not vocals | Video input mechanisms are **not documented** in generic Venice queue; do not fabricate a video field |

**Not song models:** `elevenlabs-sound-effects-v2`, `mmaudio-v2-text-to-audio` are suitable for short effects; the ElevenLabs/other TTS models synthesize spoken voices; neither category is the best general-purpose song composer. Route these separately.

**Source hierarchy:** (1) caller-specific `/models?type=music` runtime metadata, (2) Venice official skill and model pages, (3) provider-native docs for prompting *ideas* but not Venice request fields.

## Model-choice rules

- Need premium acoustic instruments and full vocal arrangement? Start `elevenlabs-music-v2-5`.
- Need many low-cost candidates with custom lyrics? Start `minimax-music-v26`; compare `ace-step-15` for language/style coverage.
- Need 50+-language experimental songwriting, including South Asian language variants? Explore `ace-step-15` cautiously; assess pronunciation by native listener.
- Need a specific language among eight Venice-listed Lyria languages and short narrative composition? Compare `lyria-3-pro`.
- Need instrumental loop/underscore? Compare `stable-audio-25` and `ace-step-15` with `force_instrumental` if supported.
- Need a video-reactive soundtrack? Consider `sonilo-v1-1-music`; verify whether your Venice endpoint actually accepts the media reference.
- Need exact 3-minute cue for film? Render a slightly longer piece and edit to picture; no generative model guarantees frame-accurate cue placement.

## Pricing note

Venice public pages currently advertise ElevenLabs tracks from roughly $0.69 for 60 seconds, MiniMax 2.6 about $0.18/generation, ACE-Step as low as $0.03/track, Lyria 3 Pro around $0.10, and Stable Audio about $0.19, but **these are time-stamped public examples, not authoritative checkout prices**. Use `/audio/quote` for the requested model/length.

Official examples: https://venice.ai/models/elevenlabs-music-v2-5 ; https://venice.ai/models/minimax-music-v26 ; https://venice.ai/models/ace-step-15 ; https://venice.ai/models/lyria-3-pro ; https://venice.ai/models/stable-audio-25
