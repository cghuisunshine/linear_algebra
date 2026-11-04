#!/usr/bin/env python3
"""Build one portable HTML file from the archived MIT lecture data."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'course.json').read_text(encoding='utf-8'))
template = (ROOT / 'web/tutorial.html').read_text(encoding='utf-8')
payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
page = template.replace('{{PAGE_TITLE}}', 'Linear Algebra — Gilbert Strang’s MIT 18.06 Lectures').replace('__LECTURE_DATA__', payload)
assert '__LECTURE_DATA__' not in page and '{{PAGE_TITLE}}' not in page
(ROOT / 'index.html').write_text(page, encoding='utf-8')
print(f'Built index.html: {len(page.encode()):,} bytes, {len(data["lectures"])} lectures')
