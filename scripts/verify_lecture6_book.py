#!/usr/bin/env python3
"""Verify Lecture 6's captions, offline assets, and displayed solution mathematics."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm

ROOT = Path(__file__).resolve().parents[1]


def rref(rows):
    rows = [[Fraction(v) for v in row] for row in rows]
    pivot_row, pivots = 0, []
    for col in range(len(rows[0])):
        match = next((i for i in range(pivot_row, len(rows)) if rows[i][col]), None)
        if match is None:
            continue
        rows[pivot_row], rows[match] = rows[match], rows[pivot_row]
        pivot = rows[pivot_row][col]
        rows[pivot_row] = [v/pivot for v in rows[pivot_row]]
        for i in range(len(rows)):
            if i == pivot_row:
                continue
            scale = rows[i][col]
            rows[i] = [a-scale*b for a,b in zip(rows[i], rows[pivot_row])]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return rows, pivots


def main():
    page = (ROOT/'lecture-6-book.html').read_text()
    lecture = json.loads((ROOT/'course.json').read_text())['lectures'][5]
    raw = (ROOT/'sources/lecture-6.vtt').read_bytes()
    assert sha256(raw).hexdigest() == lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig')) == lecture['cues']
    p = Book()
    p.feed(page)
    assert p.cues == [[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues) == 759 and len(p.chapters) == 13
    assert len(p.ids) == len(set(p.ids))
    assert all(fragment in p.ids for fragment in p.fragments)
    assert len(p.images) == 26
    counts = [0,0]
    for src in p.images:
        assert src.startswith('data:image/')
        data = b64decode(src.split(',',1)[1],validate=True)
        if src.startswith('data:image/svg+xml'):
            ET.fromstring(data)
            counts[0] += 1
        else:
            assert data.startswith(b'\x89PNG\r\n\x1a\n')
            counts[1] += 1
    assert counts == [13,13]
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page

    # Independently read the matrices actually typeset in the page.
    eqs = matrices_in_math(page)
    assert [len(eq) for eq in eqs] == [1,3,3,3,3,3]
    A = eqs[0][0]
    assert A == [[1,1,2],[2,1,3],[3,1,4],[4,1,5]]
    for idx in [1,2,4,5]:
        matrix, vector, result = eqs[idx]
        assert matrix == A and mm(matrix,vector) == result
    a1,a2,a3 = eqs[3]
    assert [[x[0]+y[0]] for x,y in zip(a1,a2)] == a3
    reduced,pivots = rref(A)
    assert pivots == [0,1] and reduced == [[1,0,1],[0,1,1],[0,0,0],[0,0,0]]
    null = eqs[4][1]
    assert null == [[1],[1],[-1]] and eqs[4][2] == [[0],[0],[0],[0]]
    particular = eqs[1][1]
    b = a1
    for c in [Fraction(-3),Fraction(-1),Fraction(0),Fraction(1,2),Fraction(7)]:
        v = [[c*x[0]] for x in null]
        assert mm(A,v) == [[0],[0],[0],[0]]
        shifted = [[x[0]+y[0]] for x,y in zip(particular,v)]
        assert mm(A,shifted) == b
    assert eqs[5][1] == [[0],[-1],[1]]
    assert [[eqs[5][1][i][0]-particular[i][0]] for i in range(3)] == [[-1],[-1],[1]]

    # Verify the exact necessary and sufficient output constraints.
    constraints = [[1,-2,1,0],[0,1,-2,1]]
    assert mm(constraints,A) == [[0,0,0],[0,0,0]]
    assert len(rref(constraints)[1]) == 2
    assert mm(constraints,[[1],[0],[0],[0]]) != [[0],[0]]
    for s,t in [(-3,5),(0,0),(1,2),(Fraction(1,3),Fraction(-2,5))]:
        output = [[(i+1)*s+t] for i in range(4)]
        assert mm(A,[[s],[t],[0]]) == output
        assert mm(constraints,output) == [[0],[0]]
    for token in ['b₁ − 2b₂ + b₃ = 0','b₂ − 2b₃ + b₄ = 0','(1 + c, c, −c)ᵀ']:
        assert token in page

    manifest = json.loads((ROOT/'book/lecture-6/manifest.json').read_text())
    times = json.loads((ROOT/'sources/lecture-6-frames/timestamps.json').read_text())
    assert manifest['cueCount'] == len(p.cues)
    assert [ch['id'] for ch in manifest['chapters']] == p.chapters
    figures = sorted((ROOT/'book/lecture-6/figures').glob('*.svg'))
    assert len(figures) == 13
    for f in figures:
        ET.parse(f)
    for ch in manifest['chapters']:
        name = f'frame-{ch["frame"]:02}.png'
        assert times[name] == ch['frameTime']
        assert (ROOT/'sources/lecture-6-frames'/name).is_file()
    assert "'6':'lecture-6-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-6-book.html"' in (ROOT/'lecture-5-book.html').read_text()
    assert 'href="lecture-5-book.html"' in page
    script = Path('/private/tmp/strang-lecture6-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 759 verbatim cues, 13 sections, 13 SVG figures, 13 board references, exact column/nullspace calculations, shifted solution family, navigation, and JavaScript syntax.')


if __name__ == '__main__':
    main()
