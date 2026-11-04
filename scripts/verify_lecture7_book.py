#!/usr/bin/env python3
"""Verify Lecture 7 source fidelity and the actual rendered elimination examples."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]


def subtract_row(a,target,source,multiplier):
    result=[row[:] for row in a]
    result[target]=[x-multiplier*y for x,y in zip(a[target],a[source])]
    return result


def main():
    page=(ROOT/'lecture-7-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][6]
    raw=(ROOT/'sources/lecture-7.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==690 and len(p.chapters)==13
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

    # Extract displayed matrices, then independently perform every row operation.
    q=matrices_in_math(page)
    assert [len(e) for e in q]==[1,2,2,1,3,1,3,2,2,1,1,1,1,2,1,3,1,2]
    A=q[0][0]
    assert A==[[1,2,2,2],[2,4,6,8],[3,6,8,10]]
    assert q[1][0]==A
    A1=subtract_row(subtract_row(A,1,0,2),2,0,3)
    assert q[1][1]==q[2][0]==A1
    U=subtract_row(A1,2,1,1)
    assert q[2][1]==U
    S1=q[3][0];S2=q[5][0]
    assert S1==[[-2],[1],[0],[0]] and S2==[[2],[0],[-2],[1]]
    for idx,special in [(4,S1),(6,S2)]:
        original,vector,zero=q[idx]
        assert original==A and vector==special and mm(original,vector)==zero==[[0],[0],[0]]
    assert q[7]==[S1,S2]
    assert q[8][0]==U
    stage=subtract_row(U,0,1,1)
    assert q[8][1]==stage
    stage[1]=[v/2 for v in stage[1]]
    R=q[9][0]
    assert stage==R==rref(A)[0]
    assert rref(A)[1]==[0,2]
    F=q[10][0];N=q[11][0]
    assert F==[[R[i][j] for j in [1,3]] for i in range(2)]
    assert N==[[S1[i][0],S2[i][0]] for i in range(4)]
    assert mm(A,N)==mm(U,N)==mm(R,N)==[[0,0],[0,0],[0,0]]
    assert [N[i] for i in [1,3]]==[[1,0],[0,1]], 'The free coordinates must form I'
    grouped=[N[i] for i in [0,2,1,3]]
    assert grouped==[[-v for v in row] for row in F]+[[1,0],[0,1]]
    assert len(rref(N)[1])==2
    for c,d in [(-3,2),(0,0),(1,0),(0,1),(Fraction(1,3),Fraction(-4,5))]:
        x=mm(N,[[c],[d]])
        assert [v[0] for v in x]==[-2*c+2*d,c,-2*d,d]
        assert mm(A,x)==[[0],[0],[0]]

    B=q[12][0]
    assert B==transpose(A) and q[13][0]==B
    B1=B
    for row in [1,2,3]:B1=subtract_row(B1,row,0,2)
    assert q[13][1]==B1
    Bswap=[B1[i] for i in [0,2,1,3]]
    BU=subtract_row(Bswap,3,1,2)
    assert q[14][0]==BU
    BR=q[16][0]
    reduced=subtract_row(BU,0,1,1)
    reduced[1]=[v/2 for v in reduced[1]]
    assert reduced==BR==rref(B)[0]
    assert rref(B)[1]==[0,1]
    original,special,zero=q[15]
    assert original==B and special==[[-1],[-1],[1]]
    assert mm(B,special)==mm(BU,special)==mm(BR,special)==zero==[[0],[0],[0],[0]]
    BF,BN=q[17]
    assert BF==[[1],[1]] and BN==special==[[-v for v in row] for row in BF]+[[1]]
    assert len(A[0])-len(rref(A)[1])==2
    assert len(B[0])-len(rref(B)[1])==1

    manifest=json.loads((ROOT/'book/lecture-7/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-7-frames/timestamps.json').read_text())
    assert manifest['cueCount']==len(p.cues)
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    figures=sorted((ROOT/'book/lecture-7/figures').glob('*.svg'))
    assert len(figures)==13
    for f in figures:ET.parse(f)
    for ch in manifest['chapters']:
        name=f'frame-{ch["frame"]:02}.png'
        assert times[name]==ch['frameTime']
        assert (ROOT/'sources/lecture-7-frames'/name).is_file()
    assert "'7':'lecture-7-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-7-book.html"' in (ROOT/'lecture-6-book.html').read_text()
    assert 'href="lecture-6-book.html"' in page
    script=Path('/private/tmp/strang-lecture7-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 690 verbatim cues, 13 sections, 13 SVG figures, 13 board references, all elimination stages, special solutions, variable-order restoration, transpose example, navigation, and JavaScript syntax.')


if __name__=='__main__':main()
