#!/usr/bin/env python3
"""Check Lecture 10's rendered four bases, elimination record, and matrix space."""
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
    page=(ROOT/'lecture-10-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][9]
    raw=(ROOT/'sources/lecture-10.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==769 and len(p.chapters)==15
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==30
    counts=[0,0]
    for src in p.images:
        assert src.startswith('data:image/')
        data=b64decode(src.split(',',1)[1],validate=True)
        if src.startswith('data:image/svg+xml'):ET.fromstring(data);counts[0]+=1
        else:assert data.startswith(b'\x89PNG\r\n\x1a\n');counts[1]+=1
    assert counts==[15,15]
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page

    # Check matrices parsed from the produced MathML, not builder constants.
    q=matrices_in_math(page)
    assert [len(e) for e in q]==[1,1,1,1,2,1,1,1,2,3]
    bad=q[0][0]
    assert bad==[[1,2,3],[1,2,3],[2,5,8]] and rank(bad)==2
    assert mm(bad,[[1],[-2],[1]])==[[0],[0],[0]]
    A,U,R=q[1][0],q[2][0],q[3][0]
    assert A==[[1,2,3,1],[1,1,2,1],[1,2,3,1]]
    first=[[1,0,0],[-1,1,0],[-1,0,1]]
    second=[[1,0,0],[0,-1,0],[0,0,1]]
    third=[[1,-2,0],[0,1,0],[0,0,1]]
    assert U==mm(first,A)==[[1,2,3,1],[0,-1,-1,0],[0,0,0,0]]
    assert R==mm(third,mm(second,U))==rref(A)[0]
    assert R==[[1,0,1,1],[0,1,1,0],[0,0,0,0]] and rref(A)[1]==[0,1]
    assert rank(A)==rank(transpose(A))==2
    # Original pivot columns span x=z, while reduced pivot columns span z=0.
    pivot=columns(A,[0,1]);reduced_pivot=columns(R,[0,1])
    assert rank(pivot)==rank(reduced_pivot)==2 and A[0]==A[2]
    assert reduced_pivot==[[1,0],[0,1],[0,0]]
    assert rank([reduced_pivot[i]+[1] for i in range(3)])==3

    q1,q2=q[4]
    row_basis=transpose([[v[0] for v in q1],[v[0] for v in q2]])
    assert transpose(row_basis)==R[:2] and rank(row_basis)==2
    assert mm(row_basis,[[1,1,1],[2,1,2]])==transpose(A)
    assert mm(transpose(A),[[-1,1],[2,-1],[0,0]])==row_basis
    for a,b in [(0,0),(1,0),(0,1),(-2,7),(F(2,3),F(-1,4))]:
        assert mm(row_basis,[[a],[b]])==[[a],[b],[a+b],[a]]

    E=q[5][0]
    assert E==mm(third,mm(second,first))==[[-1,2,0],[1,-1,0],[-1,0,1]]
    assert rank(E)==3 and mm(E,A)==q[6][0]==R
    inverse=[[1,2,0],[1,1,0],[1,2,1]]
    assert mm(inverse,R)==A and mm(inverse,E)==[[1,0,0],[0,1,0],[0,0,1]]
    y=q[7][0]
    assert y==[[-1],[0],[1]] and transpose(y)==[E[-1]]
    assert mm(transpose(A),y)==[[0],[0],[0],[0]]
    assert mm(transpose(y),A)==[[0,0,0,0]] and len(A)-rank(A)==1
    # Corresponding E rows form a basis: independent and annihilate A.
    zero_indices=[i for i,row in enumerate(R) if not any(row)]
    left_rows=[E[i] for i in zero_indices]
    assert rank(left_rows)==1 and mm(left_rows,A)==[[0,0,0,0]]

    s1,s2=q[8]
    null_basis=transpose([[v[0] for v in s1],[v[0] for v in s2]])
    assert null_basis==[[-1,-1],[-1,0],[1,0],[0,1]]
    assert rank(null_basis)==2 and len(A[0])-rank(A)==2
    assert mm(A,null_basis)==[[0,0],[0,0],[0,0]]
    for c,d in [(-4,7),(1,0),(0,1),(F(2,5),F(-1,3))]:
        x=mm(null_basis,[[c],[d]])
        assert x==[[-c-d],[-c],[c],[d]] and mm(R,x)==[[0],[0],[0]]

    diagonals=q[9]
    assert diagonals==[[[1,0,0],[0,0,0],[0,0,0]],[[0,0,0],[0,3,0],[0,0,0]],[[0,0,0],[0,0,0],[0,0,7]]]
    flat=transpose([[v for row in mat for v in row] for mat in diagonals])
    assert rank(flat)==3
    for a,b,c in [(1,2,3),(0,0,0),(-7,5,9),(F(2,3),F(-3,4),F(5,6))]:
        result=[[a*diagonals[0][i][j]+F(b,3)*diagonals[1][i][j]+F(c,7)*diagonals[2][i][j] for j in range(3)] for i in range(3)]
        assert result==[[a,0,0],[0,b,0],[0,0,c]]
    assert 'U ∩ S = D' in page and 'full reduced echelon form of the entire augmented array' in page

    rows={name:re.sub('<[^>]+>',' ',body) for name,body in re.findall(r'<tr data-space="([^"]+)">(.*?)</tr>',page,re.S)}
    assert set(rows)=={'column','null','row','left'}
    assert 'Rᵐ' in rows['column'] and 'r' in rows['column']
    assert 'Rⁿ' in rows['null'] and 'n − r' in rows['null']
    assert 'Rⁿ' in rows['row'] and 'r' in rows['row']
    assert 'Rᵐ' in rows['left'] and 'm − r' in rows['left']
    manifest=json.loads((ROOT/'book/lecture-10/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-10-frames/timestamps.json').read_text())
    assert manifest['cueCount']==769 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    figures=sorted((ROOT/'book/lecture-10/figures').glob('*.svg'));assert len(figures)==15
    for f in figures:ET.parse(f)
    for ch in manifest['chapters']:
        name=f'frame-{ch["frame"]:02}.png'
        assert times[name]==ch['frameTime'] and (ROOT/'sources/lecture-10-frames'/name).is_file()
    assert "'10':'lecture-10-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-10-book.html"' in (ROOT/'lecture-9-book.html').read_text()
    assert 'href="lecture-9-book.html"' in page and 'href="lecture-11-book.html"' in page
    script=Path('/private/tmp/strang-lecture10-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1]);subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 769 verbatim cues, 15 sections, 15 SVG figures, 15 board references, all four bases and dimensions, row-space preservation, EA=R and inverse steps, left-null extraction, diagonal basis, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
