#!/usr/bin/env python3
"""Build one portable HTML file from the archived MIT lecture data."""
import json
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class BookText(HTMLParser):
    """Collect reading content, including closed transcripts, in document order."""
    boundaries = set("section header h1 h2 h3 h4 p div aside br li tr td th figure figcaption details summary time".split())

    def __init__(self):
        super().__init__()
        self.parts = []
        self.reading = False

    def handle_starttag(self, tag, attrs):
        if dict(attrs).get("class") in ("cover", "edition-note"):
            self.reading = True
        if tag == "footer" or dict(attrs).get("class") == "reader-controls":
            self.reading = False
        if self.reading and tag in self.boundaries:
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if self.reading and tag in self.boundaries:
            self.parts.append(" ")

    def handle_data(self, data):
        if self.reading:
            self.parts.append(data)


books = {}
for path in sorted(ROOT.glob('lecture-*-book.html')):
    parser = BookText()
    parser.feed(path.read_text(encoding='utf-8'))
    books[path.name.split('-')[1]] = ' '.join(''.join(parser.parts).split())
    assert parser.parts, path

data = json.loads((ROOT / 'course.json').read_text(encoding='utf-8'))
template = (ROOT / 'web/tutorial.html').read_text(encoding='utf-8')
payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
page = template.replace('{{PAGE_TITLE}}', 'Linear Algebra — Gilbert Strang’s MIT 18.06 Lectures').replace('__LECTURE_DATA__', payload)
book_payload = json.dumps(books, ensure_ascii=False).replace('<', '\\u003c')
page = page.replace('__BOOK_TEXT__', book_payload)
assert '__LECTURE_DATA__' not in page and '{{PAGE_TITLE}}' not in page
(ROOT / 'index.html').write_text(page, encoding='utf-8')
print(f'Built index.html: {len(page.encode()):,} bytes, {len(data["lectures"])} lectures')
