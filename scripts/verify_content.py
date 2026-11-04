#!/usr/bin/env python3
"""Verify the core requirement: every official caption is preserved in the page."""
import hashlib
import json
from pathlib import Path
import re
from fetch_lectures import parse_vtt

ROOT = Path(__file__).resolve().parents[1]
course = json.loads((ROOT / 'course.json').read_text(encoding='utf-8'))
page = (ROOT / 'index.html').read_text(encoding='utf-8')
embedded = json.loads(re.search(r'<script id="course-data" type="application/json">(.*?)</script>', page, re.S)[1])
assert course == embedded, 'The HTML must contain the complete archived course data'
expected = [str(n) for n in range(1, 25)] + ['24b'] + [str(n) for n in range(25, 35)]
assert [lecture['id'] for lecture in course['lectures']] == expected
cue_count = 0
for lecture in course['lectures']:
    raw = (ROOT / 'sources' / f'lecture-{lecture["id"]}.vtt').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig')) == lecture['cues'], lecture['title']
    assert lecture['videoUrl'].startswith('https://')
    assert lecture['transcriptPdf'].startswith('https://ocw.mit.edu/')
    assert lecture['poster'].startswith('data:image/jpeg;base64,')
    cues = lecture['cues']
    assert all(cue['end'] >= cue['start'] >= 0 for cue in cues)
    assert all(a['start'] <= b['start'] for a, b in zip(cues, cues[1:]))
    cue_count += len(cues)
assert 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
assert '__LECTURE_DATA__' not in page
print(f'PASS: all 35 lectures, {cue_count:,} exact caption cues, source hashes, video links, and attribution.')
