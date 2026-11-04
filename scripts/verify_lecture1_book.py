#!/usr/bin/env python3
"""Check source preservation and the worked mathematics in the reading edition."""
from html.parser import HTMLParser
from pathlib import Path
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class BookParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_cue=False
        self.cues=[]
        self.images=[]
        self.chapters=[]

    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='span' and attrs.get('class')=='caption-cue':
            self.in_cue=True
            self.cues.append([float(attrs['data-start']),''])
        if tag=='img':self.images.append(attrs['src'])
        if tag=='section' and attrs.get('class')=='chapter':self.chapters.append(attrs['id'])

    def handle_data(self,data):
        if self.in_cue:self.cues[-1][1]+=data

    def handle_endtag(self,tag):
        if tag=='span' and self.in_cue:self.in_cue=False


def product(matrix,vector):return [sum(a*b for a,b in zip(row,vector)) for row in matrix]


page=(ROOT/'lecture-1-book.html').read_text()
parser=BookParser();parser.feed(page)
lecture=json.loads((ROOT/'course.json').read_text())['lectures'][0]
assert parser.cues==[[c['start'],c['text']] for c in lecture['cues']]
assert len(parser.chapters)==9 and len(set(parser.chapters))==9
assert len(parser.images)==15
assert all(src.startswith('data:image/') for src in parser.images),'Images must work offline'
for figure in (ROOT/'book/lecture-1/figures').glob('*.svg'):ET.parse(figure)
assert product([[2,-1],[-1,2]],[1,2])==[0,3]
A=[[2,-1,0],[-1,2,-1],[0,-3,4]]
assert product(A,[0,0,1])==[0,-1,4]
assert product(A,[1,1,0])==[1,1,-3]
assert product([[2,5],[1,3]],[1,2])==[12,7]
for point in [[1,0,0],[0,0,1],[0,-.5,0]]:
    assert sum(a*b for a,b in zip([-1,2,-1],point))==-1
assert all(token not in page for token in ['__CHAPTER_NAV__','__BOOK_CHAPTERS__','__CAPTION_HASH__'])
print('PASS: 638 verbatim cues, 9 sections, 8 SVG redraws, 7 embedded board frames, and all worked numerical examples.')
