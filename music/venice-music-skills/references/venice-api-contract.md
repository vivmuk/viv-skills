# Venice music API: validated production lifecycle

**New upstream option:** To write original lyrics through Venice LLMs before music generation, use `venice-lyric-writer` and `references/venice-llm-api.md`. Venice **chat completions** and **music queue** use distinct model IDs, costs, input formats and capability flags. Keep an `album_id`, `track_id` and approved lyric version linking the two stages.

**Base:** `https://api.venice.ai/api/v1`. Before paid generation obtain a quote and verify `GET /models?type=music` with the caller's key. Example curl (a **template**, not an executed request):

```bash
curl -s 'https://api.venice.ai/api/v1/models?type=music' \
 -H 'Authorization: Bearer '"$VENICE_API_KEY" > music-models.json

curl -s 'https://api.venice.ai/api/v1/audio/quote' \
 -H 'Content-Type: application/json' \
 -d '{"model":"elevenlabs-music-v2-5","duration_seconds":60}'

curl -s 'https://api.venice.ai/api/v1/audio/queue' \
 -H "Authorization: Bearer $VENICE_API_KEY" \
 -H 'Content-Type: application/json' \
 -d '{"model":"elevenlabs-music-v2-5","prompt":"Bright instrumental children's adventure theme, 110 BPM, marimba, pizzicato strings, gentle percussion; no singing","duration_seconds":60,"force_instrumental":true}'
```

The last two fields above are only permitted if this specific model's `model_spec` advertises support. Do not send them blindly.

### Metadata flags to inspect

`supports_lyrics`, `lyrics_required`, `lyrics_character_limit`, `supports_lyrics_optimizer`, `supports_force_instrumental`, `supports_loop`, `supports_language_code`, `supports_speed`, `duration_options`, `min_duration`, `max_duration`, `default_duration`, `min_prompt_length`, `prompt_character_limit`, `supported_formats`, `default_format`, and `pricing`.

**Only documented generic `/audio/queue` fields**: `model`, `prompt`, `lyrics_prompt` (if supported), `duration_seconds` (if supported), `force_instrumental` (if supported), `lyrics_optimizer` (if supported), `loop` (if supported), `voice` (voice models), `language_code` (if supported), `speed` (if supported). As of the official Venice skill reference, **no current music-category model sets `supports_language_code=true`**. Write target-language instructions in `prompt` and lyrics in native script; do not invent a `language` field.

### Vocal track with lyrics

```json
{
  "model":"minimax-music-v26",
  "prompt":"Warm acoustic Spanish-language children's song, 112 BPM in G major, clear gentle lead voice, nylon guitar, playful marimba, two short verses and a repeated hook, clean close-mic vocals",
  "lyrics_prompt":"[Verse 1]\nSale el sol sobre el jardín\nUna aventura espera aquí\n[Chorus]\nVamos, vamos, ven a jugar\nCada paso nos hará soñar"
}
```

For `minimax-music-v26` the official Venice skill says lyrics are required unless the model supports and is asked to generate instrumentals. For v25, `lyrics_optimizer=true` can replace manual lyrics, but cannot accompany them. **Don't assume v26 exposes the optimizer** based on provider-native capabilities; test live `model_spec`.

### Queue / retrieve / finish

1. `/audio/queue` returns a JSON object with `model`, `queue_id`, `status:"QUEUED"`. Store model+queue_id persistently; key the task by your own application request/idempotency token to avoid duplicate paid jobs after retries.
2. `/audio/retrieve` is POST JSON `{"model":"...","queue_id":"..."}`. During processing it returns JSON with `status:"PROCESSING"`, `average_execution_time` and `execution_duration` (both milliseconds). Once done it returns **audio bytes** and audio headers; inspect `Content-Type`, don't parse binary as JSON.
3. Poll ~2–5 seconds apart; progressively back off. A failed generation can refund credits, but a retry is a new submission; never auto-resubmit indefinitely.
4. Download and persist the bytes before cleanup. Use `POST /audio/complete` with `model` and `queue_id` to delete stored media, or retrieve with `delete_media_on_completion:true` to complete in one step. Audio is ephemeral.
5. Cache by normalized brief+lyrics+model+version; preserve variants, execution metadata and the original creative brief.

### Error and operational handling

- `400`: unsupported parameter, prompt-length violations, invalid duration, mutually exclusive lyric mode, invalid job ID.
- `401`: auth; `402`: insufficient credits; `403`: privacy/region; `404`: unknown/expired/deleted model/job.
- `422`: provider content-policy error, which can include a `suggested_prompt`.
- `429`: rate limit; `500`: inference failure; `503`: model capacity.
- Keep API keys server-side. Never log sensitive story/user names or complete lyrics in telemetry unless appropriate. Mask and rotate keys.
- Separate *prompt engineering* (model agnostic) from *request schema*. Upstream providers often offer options (native audio reference, inpainting, native composition plans, exact vocal-language code) not advertised on Venice `/audio/queue`.

Source: https://github.com/veniceai/skills/blob/main/skills/venice-audio-music/SKILL.md
