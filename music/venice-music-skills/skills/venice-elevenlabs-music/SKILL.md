---
name: venice-elevenlabs-music
description: Craft expressive original song and instrumental prompts for ElevenLabs Music, Music v2 and Music v2.5 through Venice, with precise genre, BPM, key, production vocabulary, arrangement, multilingual vocals and lyrics. Differentiate Venice queue from ElevenLabs-native composition plans and audio reference.
---

# ElevenLabs Music on Venice — v2.5-first

**Venice IDs:** `elevenlabs-music-v2-5` preferred; `elevenlabs-music-v2` for comparison; legacy `elevenlabs-music` for compatibility. **Provider-native ID:** `music_v2_5` is not the Venice ID.

## Core prompting principles

ElevenLabs' official guide says every music prompt implicitly answers **genre, mood, instrumentation, tempo, production era**. Explicit decisions produce more control. Detailed studio vocabulary makes audible changes: `close-mic'd`, `dry room`, `tape saturation`, `plate reverb`, `sidechained`, `warm analog`, `tight four-on-the-floor`. Name instruments with roles instead of listing ten instruments. Request BPM and key in the *text*, and arrange a beginning/middle/end.

1. Compose one cohesive sentence establishing purpose and genre.
2. State tempo and key (e.g. `108 BPM, G major, 4/4`) and no more than 2–4 lead/backing elements.
3. Vocal type: register/timbre and execution (`clear warm mezzo lead, conversational delivery, crisp consonants, short phrases`). For multi-singer, request `two voices harmonize in the chorus`.
4. Give chronological cues (`start with solo kalimba; after eight bars add light handclaps; chorus doubles the marimba; final four bars resolve`). If negative space is important, say `just piano`, not only `piano intro`.
5. For lyrics, mark `[Verse 1]`, `[Chorus]`, etc. The official provider-native composition-plan `text` uses `[Verse]` headers, plain lines, `(ooh)` for sung sounds, and `{guitar solo}` for short events. Keep stylistic descriptors in `positive_styles` **only on the provider-native plan**, not the Venice queue.
6. For instrumentals use `instrumental only; no singing or spoken words` in `prompt` and `force_instrumental:true` **only if model metadata allows it**.

## Strong Venice-friendly example: premium story song

```json
{
  "model": "elevenlabs-music-v2-5",
  "prompt": "Original Spanish-language children's adventure song, 108 BPM in G major, warm acoustic indie-pop with marimba lead, gentle nylon guitar and soft brushed percussion. Clear youthful-sounding adult mezzo voice with crisp Spanish diction. Short gentle intro, light first verse, uplifting repeated chorus and a resolved final chord. Lyrics: [Verse 1]\nLa luna cuida nuestro jardín\nUn nuevo camino espera por fin\n[Chorus]\nVamos juntos a descubrir\nMil estrellas por compartir"
}
```

**This example embeds lyrics in `prompt`,** because a separate Venice `lyrics_prompt` is only valid when supported by the runtime `model_spec`. If it is, you may move the lyric block to that field. The example is a template; not a claim of verbatim lyric adherence.

## Alternative: cinematic instrumental

```text
Original 90-second cinematic instrumental, chamber orchestra with expressive cello lead,
soft bansuri answering phrases and delicate piano, 78 BPM, A minor to C major lift.
Begin sparsely with one recurring four-note original motif; introduce suspended strings
at 0:25; at 1:05 the motif resolves in bright major harmony; clean resolved ending.
Warm room ambience, wide strings, close recorded solo instruments.
Instrumental only, no lyrics, no dialogue, no reference to existing film themes.
```

## Multilingual approach

- Give target singing language unambiguously in the style sentence and put exact original lyrics in target script.
- Use 2–4 short lines per section; state native delivery, minimal melisma, clear diction, no translation, no unrequested English interjections.
- Test EN, ES, DE and JA first where documentation gives clear examples; do not claim every dialect/script is equally reliable. For Gujarati and other low-resource scripts, classify as experimental and A/B against ACE-Step.
- Translate *song meaning* before meter; localized copy must sing naturally, not word-by-word.

## Native-provider feature boundary

Provider-native ElevenLabs Music v2/v2.5 supports composition plans, `positive_styles`/`negative_styles`, section duration in milliseconds, audio reference, and inpainting. These are **not documented as generic Venice `/audio/queue` fields**. Do not send a `composition_plan` object to Venice. If your product requires exact section-level control, implement a separate ElevenLabs-native integration subject to licensing and pricing, rather than silently passing unsupported fields.

### Example provider-native plan **NOT** for Venice

```json
{
  "model_id": "music_v2_5",
  "composition_plan": {
    "chunks": [
      {"text":"[Verse 1]\nDawn begins a bright new day", "duration_ms":16000, "positive_styles":["acoustic indie folk","clear female lead","112 BPM","G major"],"negative_styles":["harsh drums"]},
      {"text":"[Chorus]\nWe can find our way", "duration_ms":16000, "positive_styles":["uplifting harmonies","marimba hook"]}
    ]
  }
}
```

Check provider-native schema before actual requests; the block illustrates **the distinction in shape**, not a guaranteed complete direct request.

## Troubleshooting

- Sound too generic → specify production era, acoustic space and instruments with roles.
- Chorus flat → say `repeat short four-note hook in the chorus, add third harmony on final pass`.
- Words smeared → short lines, fewer ad-libs, drier vocals and less reverb.
- Too crowded → `start with just [instrument], add [instrument] later`.
- Unwanted singing → request instrumental in text plus supported force flag.

Sources: https://elevenlabs.io/docs/overview/capabilities/music/best-practices ; https://elevenlabs.io/docs/eleven-api/guides/how-to/music/composition-plans ; https://venice.ai/models/elevenlabs-music-v2-5
