#!/usr/bin/env python3
"""Fetch BoardUI's agent skill files from the official registry into this folder."""
import hashlib, json, pathlib, urllib.request

URL = 'https://www.boardui.com/r/skill.json'
here = pathlib.Path(__file__).resolve().parent
req = urllib.request.Request(URL, headers={'User-Agent': 'web-ui-frontend-skill'})
raw = urllib.request.urlopen(req, timeout=60).read()
print('sha256', hashlib.sha256(raw).hexdigest())
data = json.loads(raw)
for f in data.get('files', []):
    rel = f.get('target') or f.get('path') or ''
    name = pathlib.PurePosixPath(rel).name
    if not name or 'content' not in f:
        continue
    out = here / ('UPSTREAM.md' if name == 'SKILL.md' else 'references/' + name)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f['content'], encoding='utf-8')
    print('wrote', out.relative_to(here))
