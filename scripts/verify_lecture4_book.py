#!/usr/bin/env python3
"""Check the rendered Lecture 4 content against captions and exact arithmetic."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from html.parser import HTMLParser
from itertools import permutations
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt

ROOT = Path(__file__).resolve().parents[1]


class Book(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cues, self.images, self.chapters, self.ids, self.fragments = [], [], [], [], []
        self.in_cue = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'a' and a.get('href', '').startswith('#'):
            self.fragments.append(a['href'][1:])
        if tag == 'span' and a.get('class') == 'caption-cue':
            self.in_cue = True
            self.cues.append([float(a['data-start']), ''])
        if tag == 'img':
            self.images.append(a['src'])
        if tag == 'section' and a.get('class') == 'chapter':
            self.chapters.append(a['id'])

    def handle_data(self, data):
        if self.in_cue:
            self.cues[-1][1] += data

    def handle_endtag(self, tag):
        if tag == 'span':
            self.in_cue = False


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(col) for col in zip(*a)]


def matrices_in_math(page):
    equations = []
    for markup in re.findall(r'<math\b.*?</math>', page, re.S):
        root = ET.fromstring(markup)
        matrices = []
        for table in root.findall('.//{*}mtable'):
            matrices.append([
                [Fraction(''.join(cell.itertext()).replace('−', '-')) for cell in row]
                for row in table
            ])
        equations.append(matrices)
    return equations


def main():
    page = (ROOT / 'lecture-4-book.html').read_text()
    lecture = json.loads((ROOT / 'course.json').read_text())['lectures'][3]
    raw = (ROOT / 'sources/lecture-4.vtt').read_bytes()
    assert sha256(raw).hexdigest() == lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig')) == lecture['cues']
    p = Book()
    p.feed(page)
    assert p.cues == [[c['start'], c['text']] for c in lecture['cues']]
    assert len(p.cues) == 579 and len(p.chapters) == 12
    assert len(set(p.ids)) == len(p.ids), 'Duplicate HTML IDs'
    assert all(fragment in p.ids for fragment in p.fragments)
    assert len(p.images) == 24
    for src in p.images:
        assert src.startswith('data:image/')
        content = b64decode(src.split(',', 1)[1], validate=True)
        if src.startswith('data:image/svg+xml'):
            ET.fromstring(content)
        else:
            assert content.startswith(b'\x89PNG\r\n\x1a\n')
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__', page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page

    # Parse the actual typeset matrices instead of just checking script constants.
    eq = matrices_in_math(page)
    assert [len(e) for e in eq] == [1, 3, 3, 3, 3, 3, 1]
    A = eq[0][0]
    E, original, U = eq[1]
    assert original == A == [[2, 1], [8, 7]]
    assert mm(E, A) == U == [[2, 1], [0, 3]]
    original, L, result = eq[2]
    assert mm(L, result) == original == A and result == U
    assert mm(E, L) == mm(L, E) == [[1, 0], [0, 1]]
    original, D, U0 = eq[3]
    assert mm(D, U0) == original == U
    assert mm(L, mm(D, U0)) == A
    assert U0 == [[1, Fraction(1, 2)], [0, 1]]
    E32, E21, combined = eq[4]
    F21, F32, L3 = eq[5]
    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert mm(E32, E21) == combined and combined[2][0] == 10
    assert mm(F21, F32) == L3 and L3[2][0] == 0
    assert mm(combined, L3) == mm(L3, combined) == I3
    assert mm(E21, F21) == mm(E32, F32) == I3

    # Enumerate every permutation independently; check inverse and closure claims.
    ps = [[I3[i] for i in perm] for perm in permutations(range(3))]
    assert len(ps) == 6 and eq[6][0] == ps[2]
    for P in ps:
        assert mm(P, transpose(P)) == mm(transpose(P), P) == I3
        for Q in ps:
            assert mm(P, Q) in ps
    assert len(list(permutations(range(4)))) == 24
    assert sum(r*r for r in range(1, 100)) == 328350
    assert '328,350' in page and '2n³/3' in page

    figures = sorted((ROOT / 'book/lecture-4/figures').glob('*.svg'))
    assert len(figures) == 12
    for f in figures:
        ET.parse(f)
    manifest = json.loads((ROOT / 'book/lecture-4/manifest.json').read_text())
    assert manifest['cueCount'] == len(p.cues)
    assert [ch['id'] for ch in manifest['chapters']] == p.chapters
    for ch in manifest['chapters']:
        assert (ROOT / f'sources/lecture-4-frames/frame-{ch["frame"]:02}.png').is_file()
    assert "'4':'lecture-4-book.html'" in (ROOT / 'index.html').read_text()
    assert 'href="lecture-4-book.html"' in (ROOT / 'lecture-3-book.html').read_text()
    print('PASS: 579 verbatim cues, 12 sections, 12 SVG figures, 12 embedded board references, exact LU/LDU products, permutation identities, and navigation links.')


if __name__ == '__main__':
    main()
