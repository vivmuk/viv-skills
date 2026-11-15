# Venice LLM → lyrics → Venice music: API integration

**As of 2026-11-14.** Official docs: https://docs.venice.ai/api-reference/endpoint/chat/completions and https://docs.venice.ai/guides/features/structured-responses.

## 1. Discover text models and pricing

```bash
export VENICE_API_KEY='your-key-in-a-secure-shell-or-secret-store'
curl -sS 'https://api.venice.ai/api/v1/models?type=text' \
  -H "Authorization: Bearer $VENICE_API_KEY" > /tmp/venice-text-models.json
```

Use `model_spec` to determine active availability, capabilities (including structured output), context limits and pricing. The example IDs in `llm-model-selection.md` are documentation snapshots, not a substitute for the actual catalog.

## 2. Draft lyrics using a Venice text model

```bash
curl -sS 'https://api.venice.ai/api/v1/chat/completions' \
 -H "Authorization: Bearer $VENICE_API_KEY" \
 -H 'Content-Type: application/json' \
 -d '{
    "model":"z-ai-glm-5-3-flash",
    "messages":[
      {"role":"system","content":"You are a careful original lyricist. Write short, singable lyrics. Return a JSON object only, with lyrics_native and style_prompt."},
      {"role":"user","content":"Write an original 45-second English children’s song about a shy firefly learning courage. Two-line verse and two-line repeated chorus. Gentle folk-pop."}
    ],
    "temperature":0.7,
    "max_tokens":900
  }'
```

`temperature` and `max_tokens` should only be sent if the selected model supports those knobs. All original creative lyrics must be reviewed before downstream publication. Models differ in honoring JSON-only prompting.

## 3. Structured JSON responses

Venice supports `response_format` for compatible text models. After verifying that the selected model supports structured outputs, use a `json_schema` with `strict: true`, a top-level object, `required` keys and `additionalProperties:false` for robust machine extraction. **This applies to the text/chat endpoint, not the music queue endpoint.** Some model routes may reject or ignore unsupported response options; validate and fall back to prompt-only JSON + application schema validation.

Minimum lyrics schema fields: `track_id:string`, `title:string`, `language:string`, `lyrics_native:string`, `style_prompt:string`, `review_only:object`. Don't trust unparsed Markdown as JSON. Keep metadata/producer notes separate from sung text.

## 4. Music handoff contract

Approved `lyrics_native` -> music model `lyrics_prompt` ONLY when `model_spec.supports_lyrics` and within `lyrics_character_limit`. Approved `style_prompt` -> music model `prompt`. For models without lyrics capability, consult the model-specific skill rather than inventing fields. Call quote and route through application authorization before `audio/queue`; queue/poll/retrieve/complete are documented in `venice-api-contract.md`.

## 5. Example mapping (pseudocode)

```python
lyrics_artifact = text_model_result
assert lyrics_artifact["approved"] is True
assert music_model_spec["supports_lyrics"] is True
payload = {
    "model": music_model_id,
    "prompt": lyrics_artifact["style_prompt"],
    "lyrics_prompt": lyrics_artifact["lyrics_native"]
}
# Append duration/other fields ONLY when supported by live music model metadata.
# Quote, approve, queue, retrieve and listen before marking the track finished.
```

## 6. Persistence and budget

- Venice chat completions are **stateless** unless the caller resubmits relevant history/context. Store a versioned album bible and approved lyric versions in application storage. Avoid passing the whole draft album repeatedly when a compact context digest is enough.
- Store `album_id`, `track_id`, `brief_hash`, text model ID, prompt version, source-language and adaptation versions, review state, audio model/queue_id and rights metadata.
- Estimate text token cost from actual response usage; separately quote music renders. Require budget sign-off for any batch of full audio generations.
- Keep API key server-side. Never embed credentials in client code or bundled example files. Mask/avoid logging sensitive user stories and unreleased lyrics.
- Handle timeouts, 401, 402, 429, 5xx and malformed model output; retry safely with limits. Avoid automatically retrying **paid** music jobs without idempotency controls.

## 7. CLI reference

`python scripts/venice_lyrics_pipeline.py --help` provides **dry-run by default** `plan`, `draft`, `adapt`, and `review` stages; `--execute` explicitly performs one paid text-model request using the user's key. It never queues audio.

## 8. Validated text-to-music bridge using existing request builder

After a human reviews a result from `venice_lyrics_pipeline.py --execute`, save the parsed **lyric artifact** as an object containing `lyrics_native`, `style_prompt`, and `approved: true` (approval is **set by the application or human**, not self-declared by the creative LLM). Obtain live music catalog using the account key, then compile:

```bash
python scripts/venice_request_builder.py \
  --catalog /path/to/live-music-models.json \
  --brief /path/to/human-approved-lyrics.json \
  --model minimax-music-v26 --from-llm
```

This prints **queue and quote payloads only**; it never spends credits. The builder blocks unapproved LLM artifacts, checks the live catalog for lyrics support and character limits, and keeps editorial-only data out of the singer input. The caller still obtains an authorized quote, then queues audio separately. This division prevents an LLM's draft from being silently treated as a release master.
