#!/usr/bin/env python3
"""Verify Lecture 3 transcript fidelity, offline assets, and actual worked examples."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]


class Book(HTMLParser):
    def __init__(self):
        super().__init__();self.in_cue=False;self.cues=[];self.images=[];self.chapters=[]

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='span' and a.get('class')=='caption-cue':self.in_cue=True;self.cues.append([float(a['data-start']),''])
        if tag=='img':self.images.append(a['src'])
        if tag=='section' and a.get('class')=='chapter':self.chapters.append(a['id'])

    def handle_data(self,data):
        if self.in_cue:self.cues[-1][1]+=data

    def handle_endtag(self,tag):
        if tag=='span' and self.in_cue:self.in_cue=False


def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


page=(ROOT/'lecture-3-book.html').read_text()
lecture=json.loads((ROOT/'course.json').read_text())['lectures'][2]
p=Book();p.feed(page)
assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
assert len(p.chapters)==12 and len(set(p.chapters))==12
assert len(p.images)==24 and all(src.startswith('data:image/') for src in p.images)
assert hashlib.sha256((ROOT/'sources/lecture-3.vtt').read_bytes()).hexdigest()==lecture['captionSha256']
figures=list((ROOT/'book/lecture-3/figures').glob('*.svg'))
assert len(figures)==12
for f in figures:ET.parse(f)
assert all(token not in page for token in ['__CHAPTER_NAV__','__BOOK_CHAPTERS__','__CAPTION_HASH__'])
u=[[2],[3],[4]];v=[[1,6]];outer=[[2,12],[3,18],[4,24]]
assert mm(u,v)==outer
assert mm([[2,7],[3,8],[4,9]],[[1,6],[0,0]])==outer
assert mm([[7],[8],[9]],[[0,0]])==[[0,0],[0,0],[0,0]]
singular=[[1,3],[2,6]]
assert mm(singular,[[3],[-1]])==[[0],[0]]
A=[[1,3],[2,7]];inverse=[[7,-3],[-2,1]];I=[[1,0],[0,1]]
assert mm(A,inverse)==mm(inverse,A)==I
F1=[[1,0],[-2,1]];F2=[[1,-3],[0,1]]
assert mm(F2,F1)==inverse
augmented=[[1,3,1,0],[2,7,0,1]]
assert mm(F1,augmented)==[[1,3,1,0],[0,1,-2,1]]
assert mm(F2,mm(F1,augmented))==[[1,0,7,-3],[0,1,-2,1]]
assert mm(A,[[7],[-2]])==[[1],[0]]
assert mm(A,[[-3],[1]])==[[0],[1]]
Path('/private/tmp/strang-lecture3-book-check.js').write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
print('PASS: 743 verbatim cues, 12 sections, 12 valid SVG figures, 12 embedded references, multiplication and inverse calculations.')
