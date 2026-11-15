#!/usr/bin/env python3
"""Compile a music brief to conservative Venice API payloads without spending credits.

Usage:
  python scripts/venice_request_builder.py --catalog models.json --brief examples/my_song.json --model minimax-music-v26

Fetch `models.json` yourself from `GET https://api.venice.ai/api/v1/models?type=music`
using your own Venice key. This script does NOT make HTTP calls.
"""
import argparse
import json
from pathlib import Path


def find_model(catalog, model_id):
    rows = catalog if isinstance(catalog, list) else catalog.get('data', catalog.get('models', []))
    for item in rows:
        if item.get('id') == model_id or item.get('model') == model_id:
            return item
    raise ValueError(f"Model {model_id!r} missing in provided catalog; refresh with your own Venice key")


def build(brief, model):
    spec = model.get('model_spec') or {}
    model_id = model.get('id') or model.get('model')
    prompt = (brief.get('style_prompt') or '').strip()
    if not prompt:
        raise ValueError('Brief must include a non-empty style_prompt')
    lyrics = (brief.get('lyrics') or '').strip()
    instrumental = brief.get('song_type') == 'instrumental'
    auto_lyrics = bool(brief.get('auto_lyrics', False))
    if instrumental and lyrics:
        raise ValueError('Instrumental brief cannot include lyrics')
    if auto_lyrics and (lyrics or instrumental):
        raise ValueError('auto_lyrics cannot coexist with manually supplied lyrics or instrumental')
    if len(prompt) < int(spec.get('min_prompt_length') or 10):
        raise ValueError('Style prompt shorter than the model minimum')
    max_prompt = spec.get('prompt_character_limit')
    if max_prompt is not None and len(prompt) > int(max_prompt):
        raise ValueError(f'Style prompt exceeds {max_prompt} chars')

    warnings=[]
    body={'model': model_id, 'prompt': prompt}
    if instrumental:
        if spec.get('supports_force_instrumental'):
            body['force_instrumental']=True
        else:
            body['prompt'] += ' Instrumental only. No vocals or spoken words.'
            warnings.append('No force_instrumental capability; instrumental requested in text only, not guaranteed')
    elif lyrics:
        if spec.get('supports_lyrics'):
            max_lyrics = spec.get('lyrics_character_limit')
            if max_lyrics is not None and len(lyrics) > int(max_lyrics):
                raise ValueError(f'Lyrics exceed {max_lyrics} chars')
            body['lyrics_prompt'] = lyrics
        else:
            if spec.get('lyrics_required'):
                raise ValueError('Catalog is inconsistent: lyrics required but supports_lyrics is false')
            body['prompt'] += '\n\nLyrics (sing exactly in requested language):\n' + lyrics
            warnings.append('Separate lyrics unsupported; embedded lyrics in text prompt; lower adherence expected')
    elif auto_lyrics:
        if not spec.get('supports_lyrics_optimizer'):
            raise ValueError('This model does not advertise supports_lyrics_optimizer')
        body['lyrics_optimizer']=True
    elif spec.get('lyrics_required'):
        raise ValueError(f'{model_id} requires lyrics_prompt unless using an advertised alternative mode')
    elif not instrumental:
        warnings.append('No supplied lyrics; model may generate lyrics or stay instrumental, depending on model')

    duration = brief.get('duration_seconds')
    if duration is not None:
        opts=spec.get('duration_options') or []
        mn=spec.get('min_duration')
        mx=spec.get('max_duration')
        supports_duration=bool(opts) or mn is not None or mx is not None
        if supports_duration:
            if opts and duration not in opts and str(duration) not in [str(x) for x in opts]:
                raise ValueError(f'Duration {duration} not in supported duration_options {opts}')
            if mn is not None and duration < mn:
                raise ValueError(f'Duration {duration} below min_duration {mn}')
            if mx is not None and duration > mx:
                raise ValueError(f'Duration {duration} above max_duration {mx}')
            body['duration_seconds']=duration
        else:
            warnings.append('Model does not advertise duration parameter; request length in prose or post-edit')

    if spec.get('lyrics_required') and not body.get('lyrics_prompt'):
        raise ValueError('Model requires actual lyrics_prompt; embedded lyrics or optimizer insufficient without explicit compatible rule')
    if spec.get('prompt_character_limit') and len(body['prompt']) > int(spec['prompt_character_limit']):
        raise ValueError('Compiled prompt exceeds prompt_character_limit after adding text')

    quote={'model': model_id}
    if 'duration_seconds' in body:
        quote['duration_seconds'] = body['duration_seconds']
    return {'quote_body':quote,'queue_body':body,'warnings':warnings,
            'post_queue':'Store returned queue_id + model; POST /audio/retrieve; save audio bytes; then POST /audio/complete.'}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--catalog', required=True, help='JSON response from Venice GET /models?type=music')
    ap.add_argument('--brief', required=True, help='JSON object with style_prompt, optional lyrics, song_type, duration_seconds')
    ap.add_argument('--model', required=True, help='Venice model ID')
    ap.add_argument('--from-llm', action='store_true',
                    help='Use approved lyric artifact from venice_lyrics_pipeline; refuses unapproved artifacts')
    args=ap.parse_args()
    cat=json.loads(Path(args.catalog).read_text(encoding='utf-8'))
    brief=json.loads(Path(args.brief).read_text(encoding='utf-8'))
    if isinstance(brief,list):
        raise ValueError('Pass one brief object; examples/briefs.json is a list of demonstrations')
    if args.from_llm:
        artifact = brief.get('parsed', brief)
        if not isinstance(artifact, dict):
            raise ValueError('No valid parsed lyric artifact; review and repair malformed LLM JSON')
        if artifact.get('approved') is not True:
            raise ValueError('LLM lyrics have not been explicitly approved; set approved:true after human review')
        if not artifact.get('lyrics_native') or not artifact.get('style_prompt'):
            raise ValueError('Approved lyric artifact requires lyrics_native and style_prompt')
        brief = {
            'style_prompt': artifact['style_prompt'],
            'lyrics': artifact['lyrics_native'],
            'song_type': 'vocal',
            'duration_seconds': artifact.get('duration_seconds'),
        }
    print(json.dumps(build(brief,find_model(cat,args.model)),ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
