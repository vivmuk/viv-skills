---
name: venice-lyria-3-pro
description: Create narrative songs and short cinematic music with Google's Lyria 3 Pro through Venice; structure verses, choruses and time-based changes, supply lyrics in documented languages and respect 184-second and API capability limits. Do not conflate Venice's Lyria 3 Pro with provider-native Lyria 3.5.
---

# Lyria 3 Pro on Venice

**Venice ID:** `lyria-3-pro`. Venice public model card (as of 2026-11-14) lists **eight languages**: English, German, Spanish, French, Hindi, Japanese, Korean and Portuguese. Approximate maximum duration: **184 seconds**, but request duration fields must be checked in runtime model metadata.

## Prompt shape

Lead with genre and story context, specify mood arc, BPM and instrumentation, name vocal style and target language, then mark structure. The Google Lyria family documentation recommends purposeful story subjects and clear lyric separation, but the **Lyria 3.5 native endpoint is not the Venice 3 Pro endpoint**.

```text
Original Hindi-language acoustic cinematic folk-pop song, about finding courage to explore.
108 BPM, G major, gentle female alto with crisp natural Hindi enunciation.
Bansuri melodic hook, nylon guitar and soft dholak; rich warm close recording.
[Intro] 5 seconds instrumental flute motif.
[Verse 1] curious and lightly accompanied.
[Chorus] memorable and bright, repeat the same short hook twice.
[Bridge] one-bar quiet pause then hopeful rise.
[Outro] resolve on a clear final chord.
Sing only the following original Hindi lyrics, without translating:
[Verse 1]
नन्हे कदम बढ़ते जाएँ
नई दिशाएँ हमें बुलाएँ
[Chorus]
चलो, चलो, आगे चलो
अपनी रोशनी संग चलो
```

The above is a **Venice `prompt` text string**, not a provider-native object. If the actual catalog advertises `supports_lyrics`, use `lyrics_prompt` for the lyrical lines and keep the production directions in `prompt`.

## Instrumental scene score

`Original 75-second instrumental for a magical forest reveal. Orchestral chamber folk at 92 BPM, harp and celesta lead with plucked strings and low woodwinds. Sparse mystery first 20 seconds, playful movement in the middle, bright major-key release at the end. Clean stereo image, no singing or speech.`

## Boundaries

- Venice does not expose a generic `negative_prompt` field for Lyria; avoid it.
- Google's provider-native documentation may describe image-to-music and sophisticated features; do not invent image upload fields on Venice `/audio/queue`.
- Watermarking/provenance may be present; preserve metadata and confirm distribution policies.
- Try only published language set first. For Gujarati or Mandarin choose another model as a test; do not describe Lyria 3 Pro as certified for either.
- For frame-perfect music-to-video, edit the exported audio after rendering; prompt timestamps are approximate.

Source: https://venice.ai/models/lyria-3-pro ; https://ai.google.dev/gemini-api/docs/music-generation
