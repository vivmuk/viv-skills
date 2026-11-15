#!/usr/bin/env python3
"""Venice LLM → album plan / lyric draft / adaptation / review.

Safe by default: prints an API request (no network). Requires --execute to call one
paid text-inference request. Does NOT generate audio or queue music jobs.
Requires only Python's standard library. JSON output can be validated/approved
by the caller before passing its lyrics_native to a music model.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

BASE = 'https://api.venice.ai/api/v1'
SYSTEM = (
    'You create entirely original, memorable, singable lyrics and coherent album narratives. '
    'Never imitate protected songs, lyrics, melodies, or identifiable artists. '
    'Use requested target language and script, respect album canon and age, '
    'avoid vague clichés, and write short breathable lines. '
    'Return valid JSON only, without Markdown or introductory comments. '
    'Keep lyrics_native strictly to singable lines plus [Verse], [Chorus], '
    '[Bridge] and [Outro] tags. Keep style_prompt, translation, romanization '
    'and pronunciation notes OUTSIDE lyrics_native. Mark uncertainty honestly.'
)
MODEL_HINTS = {
    'plan': 'aion-labs-aion-3-5',
    'draft': 'z-ai-glm-5-3-flash',
    'adapt': 'qwen-3-8-max',
    'review': 'z-ai-glm-5-3-flash',
}


def load_json(path: str) -> Any:
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def pretty(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def select_input(raw: Any, idx: int) -> Any:
    if isinstance(raw, list):
        if idx < 0 or idx >= len(raw):
            raise ValueError(f'--album-index {idx} outside 0..{len(raw)-1}')
        return raw[idx]
    return raw


def build_user_prompt(stage: str, obj: Any, args: argparse.Namespace) -> str:
    context = pretty(obj)
    if stage == 'plan':
        return (
            'Build a coherent 4-12-track ORIGINAL concept album from the following JSON brief. '
            'Do not generate audio. Return JSON containing album_id, album_title, '
            'theme, audience, promise, arc, world_canon, recurring_motifs, '
            'sonic_identity, language_policy, tracks, editorial_risks. '
            'Each track object: id,title,narrative_role,energy (1-5), language, '
            'dialect, script, duration_seconds, hook_seed, unique_images, '
            'vocal_description, style, reason_different_from_neighbors. '
            'Make a clear beginning, development and closing payoff. '
            'Keep the tracks genuinely different while using recurring themes.\n'
            f'ALBUM BRIEF:\n{context}'
        )
    if stage == 'draft':
        if not isinstance(obj, dict):
            raise ValueError('draft input must be an album bible object with tracks[]')
        tracks = obj.get('tracks')
        if not isinstance(tracks, list) or not tracks:
            raise ValueError('draft input needs a nonempty tracks array')
        if args.track_id:
            matching = [t for t in tracks if str(t.get('id')) == args.track_id]
            if not matching:
                raise ValueError(f'No track id {args.track_id!r} in tracks')
            track = matching[0]
        else:
            if args.track_index < 0 or args.track_index >= len(tracks):
                raise ValueError(f'--track-index outside 0..{len(tracks)-1}')
            track = tracks[args.track_index]
        context_bible = {k: v for k, v in obj.items() if k not in ('tracks', 'lyrics', 'generated_audio')}
        prior_hooks = obj.get('approved_hooks', [])
        return (
            'Write ONE original song based on the selected track. The chorus should be '
            'identifiable and memorable and the song should advance the album story. '
            'Choose a distinctive hook; avoid repeating approved hooks from other tracks. '
            'Use short, singable native-language lines and intentional standard section tags. '
            'Return JSON with track_id,title,language,locale,script,story_summary,hook, '
            'lyrics_native,style_prompt,review_only (object containing back_translation_en, '
            'romanization,pronunciation_flags,prosody_flags,needs_native_review), editorial_risks. '
            'Do not add review_only to lyrics_native. Do not copy any existing lyrics.\n'
            f'ALBUM BIBLE:\n{pretty(context_bible)}\n'
            f'TRACK BRIEF:\n{pretty(track)}\n'
            f'ALREADY APPROVED HOOKS:\n{pretty(prior_hooks)}'
        )
    if stage == 'adapt':
        if not args.target_language:
            raise ValueError('adapt requires --target-language')
        return (
            f'Create a singable original adaptation into {args.target_language}. '
            f'Target locale: {args.target_locale or "not specified"}. '
            f'Target script: {args.target_script or "appropriate native script"}. '
            'Preserve meaning, story beats, character names and hook intent; '
            'adapt meter, rhyme and natural diction rather than translating word for word. '
            'No unwanted English code switching. Return JSON with source_language, '
            'target_language,target_locale,target_script,adaptation_type, '
            'hook_equivalence_note,lyrics_native,style_prompt,review_only '
            '(back_translation_en,romanization,prosody_flags,pronunciation_flags,needs_native_review), '
            'editorial_risks. Never put English translation into lyrics_native.\n'
            f'APPROVED SOURCE AND ALBUM GLOSSARY:\n{context}'
        )
    if stage == 'review':
        return (
            'Audit this original lyric or album for theme fidelity, memorable and distinct '
            'hooks, natural language, approximate line rhythm, character continuity, '
            'suitability for intended audience, exact repeated lines across DIFFERENT songs, '
            'and risks to rights/quality. Cannot verify actual audio, do not claim you have. '
            'Return JSON containing score_0_to_100, blocking_issues (array), '
            'nonblocking_issues (array), targeted_revisions (array), '
            'needs_native_review (bool), approval_recommendation (string).\n'
            f'ARTIFACT TO AUDIT:\n{context}'
        )
    raise ValueError('Unknown stage')


def make_payload(stage: str, obj: Any, args: argparse.Namespace) -> dict[str, Any]:
    model = args.model or MODEL_HINTS[stage]
    payload: dict[str, Any] = {
        'model': model,
        'messages': [
            {'role': 'system', 'content': SYSTEM},
            {'role': 'user', 'content': build_user_prompt(stage, obj, args)},
        ],
    }
    if args.temperature is not None:
        payload['temperature'] = args.temperature
    if args.json_mode:
        # Only request after confirming via GET /models that model supports this.
        payload['response_format'] = {'type': 'json_object'}
    return payload


def request_venice(payload: dict[str, Any], timeout: int, stage: str) -> dict[str, Any]:
    token = os.environ.get('VENICE_API_KEY')
    if not token:
        raise ValueError('--execute requires VENICE_API_KEY in environment')
    data = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(
        f'{BASE}/chat/completions',
        data=data,
        headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'},
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            result = json.load(resp)
    except urllib.error.HTTPError as e:
        # Do not dump whole body; may contain user prompts/lyrics in provider errors.
        raise RuntimeError(f'Venice HTTP {e.code}: request failed') from e
    except urllib.error.URLError as e:
        raise RuntimeError(f'Venice network/timeout failure: {e.reason}') from e
    choices = result.get('choices', [])
    if not choices:
        raise ValueError('API response missing choices')
    content = choices[0].get('message', {}).get('content')
    if isinstance(content, list):
        content = ''.join(part.get('text', '') for part in content if isinstance(part, dict))
    if not isinstance(content, str):
        raise ValueError('No textual completion in message.content')
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError:
        parsed = None
    return {
        'stage': stage,
        'model': result.get('model', payload['model']),
        'parsed': parsed,
        'raw_text': content if parsed is None else None,
        'usage': result.get('usage', {}),
        'needs_human_approval': True,
        'audio_generated': False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('stage', choices=tuple(MODEL_HINTS), help='LLM production stage')
    parser.add_argument('--input', required=True, help='JSON input: album brief, album bible, lyric artifact or full album')
    parser.add_argument('--album-index', type=int, default=0, help='Select from a JSON list of album briefs')
    parser.add_argument('--track-index', type=int, default=0, help='Select a track from album bible in draft mode')
    parser.add_argument('--track-id', help='Select track by its id in draft mode')
    parser.add_argument('--target-language', help='Target language for adapt, e.g., Gujarati or hi-IN')
    parser.add_argument('--target-locale', help='Region or dialect, e.g., gu-IN')
    parser.add_argument('--target-script', help='Target native script')
    parser.add_argument('--model', help='Venice text model ID; defaults vary by stage')
    parser.add_argument('--temperature', type=float, help='Optional; send only when live model supports it')
    parser.add_argument('--json-mode', action='store_true', help='Send response_format json_object after verifying support')
    parser.add_argument('--execute', action='store_true', help='Make ONE paid Venice text request (no audio)')
    parser.add_argument('--timeout', type=int, default=90, help='HTTP timeout in seconds when --execute')
    parser.add_argument('--output', help='JSON output file, if absent print to stdout')
    args = parser.parse_args()
    try:
        raw = load_json(args.input)
        obj = select_input(raw, args.album_index)
        payload = make_payload(args.stage, obj, args)
        result = request_venice(payload, args.timeout, args.stage) if args.execute else {
            'mode': 'DRY_RUN_ONLY',
            'purpose': args.stage,
            'endpoint': f'{BASE}/chat/completions',
            'payload': payload,
            'paid_request_sent': False,
            'audio_generated': False,
        }
        output = pretty(result) + '\n'
        if args.output:
            dest = Path(args.output)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(output, encoding='utf-8')
            print(f'Wrote {dest}; execute={args.execute}; audio_generated=False')
        else:
            print(output)
        if args.execute and result['parsed'] is None:
            print('WARNING: model output was not valid JSON; inspect raw_text.', file=sys.stderr)
        return 0
    except (OSError, ValueError, RuntimeError, KeyError) as err:
        print(f'ERROR: {err}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
