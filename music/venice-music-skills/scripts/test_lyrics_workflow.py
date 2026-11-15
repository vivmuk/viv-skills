#!/usr/bin/env python3
"""Offline tests. Uses MOCK music catalog only, never makes API calls."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PYTHON = sys.executable


def run(args):
    return subprocess.run([PYTHON, *[str(x) for x in args]], capture_output=True, text=True)


def main():
    with tempfile.TemporaryDirectory(prefix='venice-lyric-skill-test-') as tmp:
        temp = Path(tmp)
        dry = temp / 'dry.json'
        r = run([ROOT/'scripts/venice_lyrics_pipeline.py', 'plan', '--input',
                 ROOT/'examples/album-briefs.json', '--output', dry])
        assert r.returncode == 0, r.stderr
        plan = json.loads(dry.read_text(encoding='utf-8'))
        assert plan['mode'] == 'DRY_RUN_ONLY'
        assert plan['payload']['model'] == 'aion-labs-aion-3-5'
        assert plan['audio_generated'] is False

        r = run([ROOT/'scripts/venice_lyrics_pipeline.py', 'draft', '--input',
                 ROOT/'examples/album-blueprint.json', '--track-id', '02'])
        assert r.returncode == 0, r.stderr
        draft = json.loads(r.stdout)
        assert draft['paid_request_sent'] is False
        assert 'Pequeñas Huellas' in draft['payload']['messages'][1]['content']

        r = run([ROOT/'scripts/venice_lyrics_pipeline.py', 'adapt', '--input',
                 ROOT/'examples/album-blueprint.json'])
        assert r.returncode != 0 and 'target-language' in r.stderr

        # Mock metadata for unit test ONLY, not evidence of real provider capabilities.
        mock_catalog = {'data': [{'id':'test-music-id', 'model_spec': {
            'supports_lyrics': True, 'lyrics_required': True,
            'lyrics_character_limit': 2000, 'min_prompt_length':10,
            'min_duration':30, 'max_duration':150}}]}
        cat = temp / 'mock_catalog.json'
        cat.write_text(json.dumps(mock_catalog), encoding='utf-8')
        artifact = {'title':'The First Spark', 'style_prompt':'Original cheerful folk-pop acoustic song',
                    'lyrics_native':'[Verse]\nA paper lantern lights our way\n[Chorus]\nA tiny spark begins today',
                    'duration_seconds':75,'approved':False}
        art = temp / 'art.json'
        art.write_text(json.dumps(artifact), encoding='utf-8')
        cmd = [ROOT/'scripts/venice_request_builder.py', '--catalog', cat,
               '--brief', art, '--model', 'test-music-id', '--from-llm']
        r = run(cmd)
        assert r.returncode != 0, 'Unapproved lyrics must be refused'
        artifact['approved'] = True
        art.write_text(json.dumps(artifact), encoding='utf-8')
        r = run(cmd)
        assert r.returncode == 0, r.stderr
        queue = json.loads(r.stdout)['queue_body']
        assert queue['lyrics_prompt'] == artifact['lyrics_native']
        assert queue['prompt'] == artifact['style_prompt']
        assert 'review_only' not in queue
    print('PASS: dry-run plan, draft, adaptation guard, unapproved lyric block, approved quote/queue mapping')


if __name__ == '__main__':
    main()
