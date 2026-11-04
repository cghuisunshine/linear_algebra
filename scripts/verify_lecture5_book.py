#!/usr/bin/env python3
"""Verify Lecture 5 caption fidelity, offline assets, and displayed mathematics."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose

ROOT = Path(__file__).resolve().parents[1]


def add(u, v):
    return [x+y for x, y in zip(u, v)]


def scale(c, v):
    return [c*x for x in v]


def main():
    page = (ROOT / 'lecture-5-book.html').read_text()
    lecture = json.loads((ROOT / 'course.json').read_text())['lectures'][4]
    raw = (ROOT / 'sources/lecture-5.vtt').read_bytes()
    assert sha256(raw).hexdigest() == lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig')) == lecture['cues']
    p = Book()
    p.feed(page)
    assert p.cues == [[c['start'], c['text']] for c in lecture['cues']]
    assert len(p.cues) == 740 and len(p.chapters) == 13
    assert len(p.ids) == len(set(p.ids))
    assert all(fragment in p.ids for fragment in p.fragments)
    assert len(p.images) == 26
    svg_count, png_count = 0, 0
    for src in p.images:
        assert src.startswith('data:image/')
        data = b64decode(src.split(',', 1)[1], validate=True)
        if src.startswith('data:image/svg+xml'):
            ET.fromstring(data)
            svg_count += 1
        else:
            assert data.startswith(b'\x89PNG\r\n\x1a\n')
            png_count += 1
    assert (svg_count, png_count) == (13, 13)
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__', page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page

    # Read the actual displayed matrices, including all completed product entries.
    equations = matrices_in_math(page)
    assert [len(eq) for eq in equations] == [2, 1, 3, 1, 3]
    B, R = equations[0]
    assert B == [[1, 3], [2, 3], [4, 1]] and R == transpose(B)
    S = equations[1][0]
    assert S == [[3, 1, 7], [1, 2, 9], [7, 9, 4]] == transpose(S)
    first, second, product = equations[2]
    assert first == B and second == R
    assert mm(first, second) == product == [[10, 11, 7], [11, 13, 11], [7, 11, 17]]
    assert transpose(product) == product
    assert equations[3][0] == B
    c1, c2, total = equations[4]
    assert add([v[0] for v in c1], [v[0] for v in c2]) == [v[0] for v in total] == [4, 5, 5]
    a1, a2 = [v[0] for v in c1], [v[0] for v in c2]

    # Check the plane equation independently of the figure and builder constants.
    normal = [-10, 11, -3]
    for c, d in [(0,0),(1,0),(0,1),(1,1),(-2,3),(Fraction(1,2),Fraction(-3,4))]:
        v = add(scale(c, a1), scale(d, a2))
        assert sum(n*x for n, x in zip(normal, v)) == 0
    assert a1[0]*a2[1]-a2[0]*a1[1] != 0, 'The columns must be nonparallel'
    assert '−10x + 11y − 3z = 0' in page
    assert scale(-5, [3,2]) == [-15,-10]
    assert add([3,2],[-3,-2]) == scale(0,[3,2]) == [0,0]
    I = [[1,0,0],[0,1,0],[0,0,1]]
    for order in permutations(range(3)):
        P = [I[i] for i in order]
        assert mm(P, transpose(P)) == mm(transpose(P), P) == I
    assert len(list(permutations(range(5)))) == 120

    manifest = json.loads((ROOT / 'book/lecture-5/manifest.json').read_text())
    timestamps = json.loads((ROOT / 'sources/lecture-5-frames/timestamps.json').read_text())
    assert manifest['cueCount'] == len(p.cues)
    assert [ch['id'] for ch in manifest['chapters']] == p.chapters
    figures = sorted((ROOT / 'book/lecture-5/figures').glob('*.svg'))
    assert len(figures) == 13
    for f in figures:
        ET.parse(f)
    for ch in manifest['chapters']:
        name = f'frame-{ch["frame"]:02}.png'
        assert timestamps[name] == ch['frameTime']
        assert (ROOT / 'sources/lecture-5-frames' / name).is_file()
    assert "'5':'lecture-5-book.html'" in (ROOT / 'index.html').read_text()
    assert 'href="lecture-5-book.html"' in (ROOT / 'lecture-4-book.html').read_text()
    assert 'href="lecture-4-book.html"' in page
    script = Path('/private/tmp/strang-lecture5-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>', page, re.S)[-1])
    subprocess.run(['node', '--check', str(script)], check=True)
    print('PASS: 740 verbatim cues, 13 sections, 13 SVG figures, 13 board references, transpose/product identities, column-space plane, navigation, and JavaScript syntax.')


if __name__ == '__main__':
    main()
