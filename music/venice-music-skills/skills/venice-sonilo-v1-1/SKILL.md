---
name: venice-sonilo-v1-1
description: Develop music-direction briefs and prompts for Sonilo V1.1 Music on Venice, focusing on soundtrack pacing, edit points, dynamic changes and emotional arc for video; verify media-input API support before claiming automated video synchronization.
---

# Sonilo V1.1 — music to picture

**Venice ID:** `sonilo-v1-1-music`. Venice describes this as video-aware soundtrack generation with optional text style direction, but its generic `/audio/queue` documented sample only shows a `prompt` field. **Do not invent a `video_url`, video bytes or `keep_speech` field in the generic queue call without confirming a separate documented media input path.**

## Create a musical spotting brief first

| Time | Visual/action | Musical direction | Speech/SFX |
|---|---|---|---|
| 0–8s | Character spots a mysterious light | Sparse bell, held pad, quiet curiosity | Clear narration space |
| 8–20s | Character follows a trail | Add 104 BPM pizzicato pulse | Preserve footsteps |
| 20–35s | Door opens into a bright new place | Warm orchestral swell and short motif | Lift beneath reveal |
| 35–45s | Character smiles and scene ends | Relax, resolve theme, final chord | Leave room for last line |

## Text-only style prompt example

`Original storybook cinematic instrumental with evolving mood: quiet curiosity, playful rhythmic exploration, broad warm discovery and an unhurried resolved ending. Light woodwinds, harp, pizzicato strings, soft hand percussion, memorable original motif, gentle dynamic range and room for dialogue. No vocals.`

The above is a reasonable music-direction prompt, **not a claim of guaranteed automatic beat-to-edit synchronization** without actual video guidance and supported parameters.

## Best practices

- Use emotional landmarks (reveal, cut, pause), not just genre tags.
- Include a timecoded cue sheet when the underlying verified path supports video input. Check whether preserving speech is offered through the actual integration, not merely in a product UI.
- If the soundtrack is for a 3-minute film, build a consistent motif and render alternate cues only after budget approval; mix and edit in a DAW for exact timings.
- For multilingual film dialogue, leave space for speech and use instrumental music unless singing is requested.

Source: https://venice.ai/models/sonilo-v1-1-music ; https://github.com/veniceai/skills/blob/main/skills/venice-audio-music/SKILL.md
