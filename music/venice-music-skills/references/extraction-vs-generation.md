# Music generation versus extraction/transcription

These are separate tasks; do not equate them.

1. **Generate a music track:** text and optional written lyrics → original audio (Venice `/audio/queue`). Main purpose of this skill pack.
2. **Extract lyrics from an existing recording:** audio → transcription/lyric timing. Speech recognition is a starting point but may fail on music; copyright and the provenance of audio matter. Do not assume Venice's transcription endpoint is optimized for singing.
3. **Extract stems / isolate vocals:** existing mixed audio → separated vocal/instrument tracks. Original ACE-Step 1.5 has standalone/local `extract` and cover/repainter tooling; **these editing endpoints are not evidenced in Venice's generic `/audio/queue` schema**. Dedicated separation software may be needed.
4. **Generate music in different languages:** create target-language lyrics and synthesize sung vocals; language support is model- and dialect-dependent.

If a request says 'music extractor,' determine whether it means **new musical tracks**, **lyrics transcription**, or **stem separation** before wiring an API. Never submit an extraction workflow as if it were a standard text-to-music call.

Source: https://github.com/ace-step/ACE-Step-1.5/blob/main/docs/en/Tutorial.md
