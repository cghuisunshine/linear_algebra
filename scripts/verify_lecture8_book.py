#!/usr/bin/env python3
"""Verify Lecture 8 captions, solution families, and the corrected rank summary."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book,matrices_in_math,mm,transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]


def main():
    page=(ROOT/'lecture-8-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][7]
    raw=(ROOT/'sources/lecture-8.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==730 and len(p.chapters)==13
    assert len(p.ids)==len(set(p.ids))
    assert all(fragment in p.ids for fragment in p.fragments)
    assert len(p.images)==26
    counts=[0,0]
    for src in p.images:
        assert src.startswith('data:image/')
        data=b64decode(src.split(',',1)[1],validate=True)
        if src.startswith('data:image/svg+xml'):
            ET.fromstring(data);counts[0]+=1
        else:
            assert data.startswith(b'\x89PNG\r\n\x1a\n');counts[1]+=1
    assert counts==[13,13]
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page

    # Read the actual matrices in the produced page, not the builder constants.
    q=matrices_in_math(page)
    assert [len(e) for e in q]==[1,1,3,2,3,1,1,3,1,1,2,1]
    A=q[0][0]
    assert A==[[1,2,2,2],[2,4,6,8],[3,6,8,10]]
    xp=q[1][0]
    assert xp==[[-2],[0],[Fraction(3,2)],[0]]
    assert q[2][0]==A and q[2][1]==xp
    b=q[2][2]
    assert mm(A,xp)==b==[[1],[5],[6]]
    s1,s2=q[3]
    assert s1==[[-2],[1],[0],[0]] and s2==[[2],[0],[-2],[1]]
    assert q[4]==[xp,s1,s2]
    assert mm(A,s1)==mm(A,s2)==[[0],[0],[0]]
    reduced,pivots=rref(A)
    assert pivots==[0,2] and reduced==[[1,2,0,-2],[0,0,1,2],[0,0,0,0]]
    for c,d in [(-4,3),(0,0),(1,0),(0,1),(Fraction(1,3),Fraction(-2,7))]:
        x=[[xp[i][0]+c*s1[i][0]+d*s2[i][0]] for i in range(4)]
        assert mm(A,x)==b
        assert [v[0] for v in x]==[-2-2*c+2*d,c,Fraction(3,2)-2*d,d]
    # Verify augmented elimination and the consistency relation independently.
    E=[[1,0,0],[-2,1,0],[-1,-1,1]]
    assert mm(E,A)==[[1,2,2,2],[0,0,2,4],[0,0,0,0]]
    assert mm(E,b)==[[1],[3],[0]]
    assert mm(E,[[1],[5],[17]])[-1]==[11]
    assert mm([[-1,-1,1]],A)==[[0,0,0,0]]
    # A particular solution exists for every b that obeys the relation.
    for b1,b2 in [(0,0),(1,5),(-2,3),(Fraction(1,4),Fraction(2,3))]:
        target=[[b1],[b2],[b1+b2]]
        particular=[[3*b1-b2],[0],[(b2-2*b1)/2],[0]]
        assert mm(A,particular)==target

    T=q[5][0]
    assert T==[[1,3],[2,1],[6,1],[5,1]]
    RT=q[6][0]
    assert RT==rref(T)[0]==[[1,0],[0,1],[0,0],[0,0]]
    assert q[7][0]==T and q[7][1]==[[1],[1]]
    assert mm(T,q[7][1])==q[7][2]==[[4],[3],[7],[6]]
    assert len(rref(T)[1])==2
    augmented=[row+[value] for row,value in zip(T,[1,0,0,0])]
    assert len(rref(augmented)[1])>len(rref(T)[1]), 'Extra example must be inconsistent'

    W=q[8][0];RW=q[9][0]
    assert W==transpose(T)
    assert RW==rref(W)[0]==[[1,0,Fraction(-4,5),Fraction(-3,5)],[0,1,Fraction(17,5),Fraction(14,5)]]
    assert len(rref(W)[1])==len(W)==2
    # Invert the pivot submatrix to verify existence for arbitrary two-entry b.
    inverse_pivot=[[Fraction(-1,5),Fraction(2,5)],[Fraction(3,5),Fraction(-1,5)]]
    for target in [[[0],[0]],[[1],[0]],[[0],[1]],[[3],[-7]]]:
        head=mm(inverse_pivot,target)
        assert mm(W,head+[[0],[0]])==target
    assert len(W[0])-len(rref(W)[1])==2

    S,RS=q[10];Sinv=q[11][0]
    I=[[1,0],[0,1]]
    assert S==[[1,2],[3,1]] and RS==rref(S)[0]==I
    assert mm(S,Sinv)==mm(Sinv,S)==I

    # Inspect each rendered summary row so row-rank and column-rank cannot swap.
    rows={name:re.sub('<[^>]+>',' ',body) for name,body in re.findall(r'<tr data-rank-case="([^"]+)">(.*?)</tr>',page,re.S)}
    assert set(rows)=={'square','column','row','deficient'}
    assert 'Exactly one' in rows['square'] and 'Every b' in rows['square']
    assert 'r = n &lt; m' in rows['column'] and 'Zero or one' in rows['column']
    assert 'r = m &lt; n' in rows['row'] and 'Infinitely many' in rows['row'] and 'Every b' in rows['row']
    assert 'Zero or infinitely many' in rows['deficient']
    assert 'final rank-label correction' in page and 'temporary' in page

    manifest=json.loads((ROOT/'book/lecture-8/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-8-frames/timestamps.json').read_text())
    assert manifest['cueCount']==len(p.cues)
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    figures=sorted((ROOT/'book/lecture-8/figures').glob('*.svg'))
    assert len(figures)==13
    for f in figures:ET.parse(f)
    for ch in manifest['chapters']:
        name=f'frame-{ch["frame"]:02}.png'
        assert times[name]==ch['frameTime']
        assert (ROOT/'sources/lecture-8-frames'/name).is_file()
    assert "'8':'lecture-8-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-8-book.html"' in (ROOT/'lecture-7-book.html').read_text()
    assert 'href="lecture-7-book.html"' in page
    script=Path('/private/tmp/strang-lecture8-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 730 verbatim cues, 13 sections, 13 SVG figures, 13 references, consistency test, complete solution family, tall/wide/square examples, corrected rank table, navigation, and JavaScript syntax.')


if __name__=='__main__':main()
