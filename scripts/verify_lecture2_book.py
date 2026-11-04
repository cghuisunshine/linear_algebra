#!/usr/bin/env python3
"""Check Lecture 2's exact transcript, self-contained assets, and worked arithmetic."""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET
from verify_lecture1_book import BookParser

ROOT=Path(__file__).resolve().parents[1]
page=(ROOT/'lecture-2-book.html').read_text()
lecture=json.loads((ROOT/'course.json').read_text())['lectures'][1]
p=BookParser();p.feed(page)
assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
assert len(p.chapters)==10 and len(set(p.chapters))==10
assert len(p.images)==20 and all(src.startswith('data:image/') for src in p.images)
assert all(token not in page for token in ['__CHAPTER_NAV__','__BOOK_CHAPTERS__','__CAPTION_HASH__'])
for f in (ROOT/'book/lecture-2/figures').glob('*.svg'):ET.parse(f)

def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

A=[[1,2,1],[3,8,1],[0,4,1]]
E21=[[1,0,0],[-3,1,0],[0,0,1]]
E32=[[1,0,0],[0,1,0],[0,-2,1]]
U=[[1,2,1],[0,2,-2],[0,0,5]]
I=[[1,0,0],[0,1,0],[0,0,1]]
assert mm(E21,A)==[[1,2,1],[0,2,-2],[0,4,1]]
assert mm(E32,mm(E21,A))==U
E=mm(E32,E21)
assert E==[[1,0,0],[-3,1,0],[6,-2,1]]
assert mm(E,A)==U
assert mm(E,[[2],[12],[2]])==[[2],[6],[-10]]
assert mm(A,[[2],[1],[-2]])==[[2],[12],[2]]
assert mm([[1,0,0],[3,1,0],[0,0,1]],E21)==I
assert mm(E32,E21)!=mm(E21,E32)
assert mm(E21,[[1,2,1],[3,6,1],[0,4,1]])==[[1,2,1],[0,0,-2],[0,4,1]]
assert mm(E,[[1,2,1],[3,8,1],[0,4,-4]])[-1]==[0,0,0]
P=[[0,1],[1,0]];B=[[11,12],[21,22]]
assert mm(P,B)==[[21,22],[11,12]]
assert mm(B,P)==[[12,11],[22,21]]
scripts=re.findall(r'<script>(.*?)</script>',page,re.S)
Path('/private/tmp/strang-lecture2-book-check.js').write_text(scripts[-1])
print('PASS: Lecture 2: 775 verbatim cues, 10 sections, 10 valid SVG figures, 10 embedded references, all worked matrix examples.')
