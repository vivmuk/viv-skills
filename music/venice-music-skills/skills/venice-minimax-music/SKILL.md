---
name: venice-minimax-music
description: Compose original vocal songs, bilingual hooks and instrumentals using MiniMax Music 2.0, 2.5 and 2.6 on Venice; construct an English style prompt plus structurally tagged lyrics_prompt, handle lyrics_optimizer/instrumental mutual exclusion and validate model support.
---

# MiniMax music prompting through Venice

**Model IDs:** `minimax-music-v26` preferred for high-quality songs, `minimax-music-v25` for proven Venice lyric optimizer flow, `minimax-music-v2` as low-cost older benchmark. Different model IDs have different required fields.

## Two separate creative inputs

- `prompt` = concise English music caption: genre, cultural/period context, mood, timbres, BPM/key, vocal timbre/delivery, mix. Prefer **positive** sonic instructions (`nylon guitar with light syncopated bass`) to unsupported negative-style fields.
- `lyrics_prompt` = actual sung content in target language/script; use `[Intro]`, `[Verse]`, `[Pre Chorus]`, `[Chorus]`, `[Bridge]`, `[Hook]`, `[Inst]`, `[Solo]`, `[Outro]` where relevant. Leave space with line breaks; keep chorus repeated word-for-word.

A style prompt for Hindi lyrics should be in English unless empirical tests show otherwise; label the track `Hindi-language`, describe vocal pronunciation and instrumentation, and place Devanagari in the lyrics field. Never translate provided lyrics without permission.

## Example: Hindi children's celebration

```json
{
  "model": "minimax-music-v26",
  "prompt": "Original Hindi-language children's folk-pop anthem, 108 BPM, G major. Gentle clear adult female lead in natural Hindi pronunciation, bright dholak pulse, acoustic guitar, playful bansuri answering phrases, light handclaps, warm radio-ready mix. Short verses with a very memorable chorus; no English words unless written in the supplied lyrics.",
  "lyrics_prompt": "[Verse 1]\nसुबह की किरणें आईं\nनई कहानी संग लाईँ\n[Chorus]\nचलो चलें, साथ चलें\nसपनों के रंगों में ढलें"
}
```

The lyrics are original sample lines; review spelling, accent and cadence with a native Hindi reader before publishing. Do not send `duration_seconds` unless Venice model metadata advertises it; MiniMax 2.6's generic Venice skill documentation does not promise that field.

## Accepted patterns by documented Venice contract

| Task | v2 | v25 | v26 |
|---|---|---|---|
| Manual vocals | nonblank `lyrics_prompt` required | allowed, minimum length per spec | allowed, minimum length per spec |
| Auto lyrics | not assumed | `lyrics_optimizer:true` supported; omit manual lyrics | **verify** `supports_lyrics_optimizer` first |
| Instrumental | not assumed | `force_instrumental:true` supported; no lyric block | `force_instrumental:true` supported; no lyric block |
| Desired duration | describe song length in text if needed | do not assume `duration_seconds` | do not assume `duration_seconds` |

Model rule from Venice: `v25` needs lyrics >=10 chars unless `force_instrumental` or `lyrics_optimizer`; `v26` needs lyrics >=10 chars unless `force_instrumental`; `v2` needs nonblank lyrics. Always honor *current* live metadata if it differs.

## Production templates

```text
{target_language}-language {genre/subgenre} song, {BPM} BPM, {key}.
{lead_voice_character}, natural native pronunciation, clean rhythmic phrasing.
Lead {instrument}, supporting {instrument2}, {groove} percussion.
Gentle verse → rising prechorus → short repeated chorus; {production_texture}.
Avoid adding unsupplied filler lyrics or spoken section headings.
```

When lyrics are unknown and optimizer is **available**, prompt it to write a song about a specific topic and language; prefer custom original pre-written lyrics for tight brand/character controls and names. English UI instructions + target-script lyrics are distinct from code-switching.

## Multilingual special checks

MiniMax documents no broad native-speaker benchmark for every language. Test bilingual EN/ES, EN/ZH and Hindi compositions as *measured* experiments. For unsupported scripts, don't claim success without listening. Compare user-supplied lyrics versus optimizer and log unwanted language switches.

## Troubleshooting

- Wrong language → lead prompt with `Original {language}-language song`; ensure *all* supplied lyric lines are in script; shorten lines; switch model if necessary.
- Repeats verse endlessly → include `[Chorus]` with short contrasting text and a clear `[Outro]`.
- Too generic → specify exact instrument roles, groove and mix, not an artist name.
- Request fails 400 → check `lyrics_prompt` minimum length and that `lyrics_optimizer` doesn't coexist with manual lyrics.

Sources: https://github.com/veniceai/skills/blob/main/skills/venice-audio-music/SKILL.md ; https://venice.ai/models/minimax-music-v26 ; https://developers.cloudflare.com/ai/models/minimax/music-2.6/
