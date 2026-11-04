#!/usr/bin/env python3
"""Check the rendered Lecture 9 matrices, bases, correction, and original cues."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json,re,subprocess,xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book,matrices_in_math,mm,transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]

def rank(a):return len(rref(a)[1])
def columns(a,indices):return [[row[i] for i in indices] for row in a]

def main():
    page=(ROOT/'lecture-9-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][8]
    raw=(ROOT/'sources/lecture-9.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==801 and len(p.chapters)==14
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==28
    counts=[0,0]
    for src in p.images:
        assert src.startswith('data:image/')
        data=b64decode(src.split(',',1)[1],validate=True)
        if src.startswith('data:image/svg+xml'):ET.fromstring(data);counts[0]+=1
        else:assert data.startswith(b'\x89PNG\r\n\x1a\n');counts[1]+=1
    assert counts==[14,14]
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page

    # Extract the actual rendered MathML matrices, independently of builder constants.
    q=matrices_in_math(page)
    assert [len(e) for e in q]==[3,1,3,1,1,1,1,2,2]
    v1,v2,zero=q[0]
    assert v1==[[2],[1]] and v2==zero==[[0],[0]]
    assert [[0*v1[i][0]+6*v2[i][0]] for i in range(2)]==zero
    P=q[1][0]
    assert P==[[2,1,F(5,2)],[1,2,-1]]
    assert mm(P,[[-4],[3],[2]])==[[0],[0]]
    assert rref(P)[1]==[0,1] and rank(P)==2
    standard=q[2]
    I=transpose([[v[0] for v in col] for col in standard])
    assert I==[[1,0,0],[0,1,0],[0,0,1]] and rank(I)==3

    bad,good=q[3][0],q[4][0]
    assert bad==[[1,2,3],[1,2,3],[2,5,8]]
    assert mm(bad,[[1],[-2],[1]])==[[0],[0],[0]] and rank(bad)==2
    assert good==[[1,2,5],[1,2,7],[2,5,-14]] and rref(good)[0]==I
    assert 'Correction to the proposed basis.' in page and 'w = −u + 2v' in page
    # The original pair spans exactly the plane x=y; test the displayed coefficients.
    B=columns(bad,[0,1])
    for t,s in [(0,0),(1,0),(0,1),(-2,5),(F(2,3),F(-7,4))]:
        assert mm(B,[[5*t-2*s],[s-2*t]])==[[t],[t],[s]]
    assert rank(B)==2

    A,R=q[5][0],q[6][0]
    assert A==[[1,2,3,1],[1,1,2,1],[1,2,3,1]]
    assert R==rref(A)[0]==[[1,0,1,1],[0,1,1,0],[0,0,0,0]]
    assert rref(A)[1]==[0,1]
    for row in A:assert row[2]==row[0]+row[1] and row[3]==row[0]
    # Verify every proposed column-space basis spans exactly C(A).
    for pair in [(0,1),(0,2),(1,2),(1,3)]:
        basis=columns(A,pair)
        assert rank(basis)==2
        assert rank([basis[i]+A[i] for i in range(3)])==2
    pcol,qcol=q[7]
    assert pcol==[[2],[2],[2]] and qcol==[[7],[5],[7]]
    pivot=columns(A,[0,1]);alternative=transpose([[x[0] for x in pcol],[x[0] for x in qcol]])
    assert mm(pivot,[[2,3],[0,2]])==alternative
    assert mm(alternative,[[F(1,2),F(-3,4)],[0,F(1,2)]])==pivot
    assert rank(alternative)==2
    assert A[0]==A[2] # Every column has x=z.
    assert 'plane is x = z' in page and 'plane x = y' in page

    s1,s2=q[8]
    assert s1==[[-1],[-1],[1],[0]] and s2==[[-1],[0],[0],[1]]
    assert mm(A,s1)==mm(A,s2)==[[0],[0],[0]]
    special=transpose([[x[0] for x in s1],[x[0] for x in s2]])
    assert rank(special)==2 and len(A[0])-rank(A)==2
    assert columns(transpose(special),[2,3])==[[1,0],[0,1]]
    for c,d in [(0,0),(1,0),(0,1),(-4,7),(F(1,3),F(-2,7))]:
        x=mm(special,[[c],[d]])
        assert x==[[-c-d],[-c],[c],[d]] and mm(A,x)==[[0],[0],[0]]

    manifest=json.loads((ROOT/'book/lecture-9/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-9-frames/timestamps.json').read_text())
    assert manifest['cueCount']==801
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    figures=sorted((ROOT/'book/lecture-9/figures').glob('*.svg'))
    assert len(figures)==14
    for f in figures:ET.parse(f)
    for ch in manifest['chapters']:
        name=f'frame-{ch["frame"]:02}.png'
        assert times[name]==ch['frameTime'] and (ROOT/'sources/lecture-9-frames'/name).is_file()
    assert "'9':'lecture-9-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-9-book.html"' in (ROOT/'lecture-8-book.html').read_text()
    assert 'href="lecture-8-book.html"' in page and 'href="lecture-10-book.html"' in page
    script=Path('/private/tmp/strang-lecture9-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 801 verbatim cues, 14 sections, 14 SVG figures, 14 board references, dependence relations, corrected R³ basis, plane equations, alternative column bases, nullspace parameterization, dimensions, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
