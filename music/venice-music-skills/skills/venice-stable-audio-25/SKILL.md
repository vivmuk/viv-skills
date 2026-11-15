---
name: venice-stable-audio-25
description: Prompt Stable Audio 2.5 through Venice for polished instrumental underscores, ambient beds, transitions and sound design using genre-first, detailed instrumentation, BPM, mood, spatial sound and production-era descriptions; distinguish native inpainting from Venice queue support.
---

# Stable Audio 2.5 on Venice

**Venice ID:** `stable-audio-25`. Prefer for instrumentals, atmosphere and production texture when exact multilingual singing is not the core objective. The Stability AI official guide recommends the following priority: **genre/subgenre → principal/secondary instruments → mood → BPM/rhythm → production character → arrangement and use case**.

## Strong prompt

```text
Original 70-second cinematic lo-fi chamber instrumental for a children's night-sky story.
Warm felt piano lead repeating a simple original four-note motif, airy bowed strings,
soft mallet bells and a quiet brushed snare; 76 BPM, 6/8, dreamy and reassuring.
Begin with isolated piano and long rests; add strings at 0:20; subtle harmonic lift at
0:50; resolve gently on the final chord. Close-mic'd piano, soft analog saturation,
moderate room reverb, no singing, no spoken voice, no abrupt loud percussion.
```

## Technique

- Target a real *use* (underscore under narration, opening titles, game ambience) to inform musical density.
- Describe only 1–2 foreground instruments and 2–3 background textures.
- Use nuanced mood (`curious and slightly wistful, later reassuring`) instead of `happy`.
- Specify a tempo range or BPM and mix (`dry close-mic`, `large hall`, `analog warmth`) for distinctive result.
- Include structure, but do not assume sub-second alignment.
- Native Stable Audio 2.5 supports audio inpainting, whereas the generic Venice `/audio/queue` request does **not** document an inpainting field for this model. Don't fake this feature; use a verified separate native integration if needed.
- Avoid putting lyrics into instrumental candidates. Use `force_instrumental` only when live metadata allows it, otherwise textual `instrumental only`.

## Multilingual use

For a Spanish or Hindi story, the **narration language** need not become the music language. The underscore can carry culturally appropriate instrumentation without token-language artifacts. Do not treat an instrumental response as evidence of native sung-language support.

Sources: https://kb.stability.ai/knowledge-base/stable-audio-2.5-prompt-guide ; https://venice.ai/models/stable-audio-25
