#!/usr/bin/env python3
"""Offline structural validation for the skill pack; no network, credentials or API calls."""
from pathlib import Path
import json, re
BASE = Path(__file__).resolve().parent.parent
skills = sorted((BASE/'skills').glob('*/SKILL.md'))
assert len(skills) == 12, f'Expected 12 skills, found {len(skills)}'
for path in skills:
    s=path.read_text(encoding='utf8')
    assert s.startswith('---\n'), f'No YAML header: {path}'
    assert '\n---\n' in s[4:], f'Unterminated YAML header: {path}'
    header=s.split('---',2)[1]
    name=re.search(r'(?m)^name: ([a-z0-9-]+)$',header)
    assert name, f'No valid name: {path}'
    assert path.parent.name == name.group(1), f'Directory mismatch: {path}'
    assert re.search(r'(?m)^description: .{40,}$',header), f'Missing description: {path}'
    for linked in re.findall(r'(?:\.\./){2}references/[\w.-]+\.md',s):
        assert (path.parent/linked).exists(), f'Missing reference {linked} in {path}'
examples=json.loads((BASE/'examples'/'briefs.json').read_text(encoding='utf8'))
assert len(examples)>0
assert (BASE/'references'/'multilingual-examples.md').exists()
for required in ['venice-llm-api.md','llm-model-selection.md','lyric-writing-prompts.md','lyric-quality-gates.md','album-production-playbook.md']:
    assert (BASE/'references'/required).exists(), f'Missing new reference {required}'
albums=json.loads((BASE/'examples'/'album-briefs.json').read_text(encoding='utf8'))
assert len(albums)>=2, 'Expected >=2 album examples'
blueprint=json.loads((BASE/'examples'/'album-blueprint.json').read_text(encoding='utf8'))
assert blueprint['tracks'], 'Missing track samples'
for artifact in ['dry-run-album-plan.json','dry-run-track-lyrics.json']:
    draft=json.loads((BASE/'examples'/artifact).read_text(encoding='utf8'))
    assert draft['paid_request_sent'] is False, 'Never bundle a claimed executed run' 
    assert draft['audio_generated'] is False

print(f'PASS: {len(skills)} skills, {len(examples)} music briefs, {len(albums)} album briefs, all linked references present')
