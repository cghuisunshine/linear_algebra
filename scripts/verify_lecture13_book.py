#!/usr/bin/env python3
"""Check the rendered Lecture 13 review against captions and exact arithmetic."""
from base64 import b64decode
from fractions import Fraction as F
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
FIGURES=ROOT/'book/lecture-13/figures'
def rank(a):return len(rref(a)[1])
def flat(a):return [v for row in a for v in row]
def svg_numbers(name):
    root=ET.parse(FIGURES/name).getroot()
    return [F(e.text) for e in root.findall('{*}text') if re.fullmatch(r'-?\d+',e.text or '')]
def identity(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def row_space(a):return tuple(tuple(row) for row in rref(a)[0] if any(row))
def null_vectors(a):
    reduced,pivots=rref(a);out=[]
    for free in range(len(a[0])):
        if free in pivots:continue
        v=[F(0)]*len(a[0]);v[free]=F(1)
        for i,p in enumerate(pivots):v[p]=-reduced[i][free]
        out.append(v)
    return out
def spaces(a):
    return row_space(transpose(a)),row_space(a),tuple(map(tuple,null_vectors(a))),tuple(map(tuple,null_vectors(transpose(a))))

def main():
    page=(ROOT/'lecture-13-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][12]
    raw=(ROOT/'sources/lecture-13.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==761 and len(p.chapters)==18
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==36 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-13/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-13-frames/timestamps.json').read_text())
    assert manifest['cueCount']==761 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==18
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-13-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def math_markup(id):return re.findall(r'<math\b.*?</math>',sections[id],re.S)
    def mats(id):return matrices_in_math(sections[id])

    examples=[[[1,2,3],[0,0,0]]+[[0,0,0]]*5,[[1,0,1],[0,1,1]]+[[0,0,0]]*5,[[1,0,0],[0,1,0],[0,0,1]]+[[0,0,0]]*4]
    assert [rank(a) for a in examples]==[1,2,3]
    assert all(any(col) for a in examples for col in transpose(a))
    U=matrices_in_math(math_markup('tall-matrix-and-stacked-copy')[0])[0][0]
    assert U==identity(3)+[[0,0,0]]*2 and rank(U)==3
    stacked=U+[[2*v for v in row] for row in U]
    assert rank(stacked)==3 and rref(stacked)[0]==U+[[0,0,0]]*5
    assert not null_vectors(U) and not null_vectors(stacked)
    assert len(null_vectors(transpose(U)))==2
    assert svg_numbers('02-tall-and-stacked.svg')==flat(U)+[0]

    # Parse the displayed symbolic block arrays, expand U, and verify all row steps.
    markup=ET.fromstring(math_markup('two-by-two-block-reduction')[0])
    displayed=[[[''.join(cell.itertext()) for cell in row] for row in t] for t in markup.findall('.//{*}mtable')]
    assert displayed==[[['U','U'],['U','0']],[['U','U'],['0','−U']],[['U','0'],['0','U']]]
    def expand(blocks):
        def item(s):return U if s=='U' else [[-v for v in row] for row in U] if s=='−U' else [[0]*3 for _ in range(5)]
        return [item(left)[i]+item(right)[i] for left,right in blocks for i in range(5)]
    blockC,first,diagonal=map(expand,displayed)
    assert first==blockC[:5]+[[b-a for a,b in zip(top,bottom)] for top,bottom in zip(blockC[:5],blockC[5:])]
    clear=[[a+b for a,b in zip(top,bottom)] for top,bottom in zip(first[:5],first[5:])]+first[5:]
    assert diagonal==clear[:5]+[[-v for v in row] for row in clear[5:]]
    permutation=[0,1,2,5,6,7,3,4,8,9]
    reduced=[diagonal[i] for i in permutation]
    assert reduced==rref(blockC)[0]==identity(6)+[[0]*6]*4
    assert rank(blockC)==6 and len(null_vectors(transpose(blockC)))==4
    assert not null_vectors(blockC)
    rows={name:re.sub('<[^>]+>',' ',body) for name,body in re.findall(r'<tr data-space="([^"]+)">(.*?)</tr>',page,re.S)}
    for name,ambient,dimension in [('column','R¹⁰','6'),('null','R⁶','0'),('row','R⁶','6'),('left','R¹⁰','4')]:
        assert ambient in rows[name] and rows[name].strip().endswith(dimension)

    rhs,xp,n1,n2=mats('read-the-complete-solution')[0]
    assert rhs==[[2],[4],[2]] and xp==[[2],[0],[0]]
    assert n1==[[1],[1],[0]] and n2==[[0],[0],[1]]
    A=mats('recover-the-matrix')[0][0]
    assert A==[[1,-1,0],[2,-2,0],[1,-1,0]] and rank(A)==1
    N=transpose([flat(n1),flat(n2)])
    assert mm(A,xp)==rhs and mm(A,N)==[[0,0]]*3 and rank(N)==2
    assert len(null_vectors(A))==len(null_vectors(transpose(A)))==2
    assert svg_numbers('05-solution-data.svg')==flat(rhs)+flat(xp)+flat(n1)+flat(n2)
    assert svg_numbers('06-recovered-matrix.svg')==flat(A)
    for t,c,d in [(2,0,0),(-3,4,5),(F(2,3),F(-1,7),F(5,9))]:
        x=[[t+c],[c],[d]];b=[[t],[2*t],[t]]
        assert mm(A,x)==b
    assert rank([row+[b] for row,b in zip(A,[0,1,0])])>rank(A)

    J=mats('nonzero-square-zero')[0][0]
    assert J==[[0,1],[0,0]] and any(flat(J))
    left,right,zero=mats('nonzero-square-zero')[1]
    assert left==right==J and mm(J,J)==zero==[[0,0],[0,0]]
    assert mats('square-row-and-column-spaces')[0][0]==J
    assert row_space(J)!=row_space(transpose(J)) and rank(J)==rank(transpose(J))==1
    P=[[int(i==j and i<4) for j in range(5)] for i in range(5)]
    Q=[[int(i==j and i==4) for j in range(5)] for i in range(5)]
    assert rank(P)==4 and rank(Q)==1 and [[x+y for x,y in zip(a,b)] for a,b in zip(P,Q)]==identity(5)

    factorC,D=mats('invertible-left-factor')[0]
    assert factorC==[[1,1,0],[0,1,0],[1,0,1]] and rank(factorC)==3
    assert D==[[1,0,-1,2],[0,1,1,-1],[0,0,0,0]] and rref(D)==(D,[0,1])
    inverse=[[1,-1,0],[0,1,0],[-1,1,1]]
    assert mm(inverse,factorC)==mm(factorC,inverse)==identity(3)
    B=mm(factorC,D)
    assert B==[[1,1,0,1],[0,1,1,-1],[1,0,-1,2]] and rank(B)==2
    assert null_vectors(B)==null_vectors(D)
    assert svg_numbers('12-factored-matrix.svg')==flat(factorC)+flat(D)
    s1,s2=mats('special-solutions-of-the-factor')[0]
    basis=mats('special-solutions-of-the-factor')[1][0]
    assert basis==transpose([flat(s1),flat(s2)])==[[1,-2],[-1,1],[1,0],[0,1]]
    assert rank(basis)==2 and mm(D,basis)==mm(B,basis)==[[0,0]]*3
    assert basis[:2]==[[-v for v in row[2:]] for row in D[:2]] and basis[2:]==identity(2)
    assert svg_numbers('13-special-solutions.svg')==flat(s1)+flat(s2)+flat(basis)
    particular=mats('particular-plus-nullspace')[0][0]
    assert particular==[[1],[0],[0],[0]] and mm(B,particular)==[[1],[0],[1]]
    assert svg_numbers('14-complete-solution.svg')==flat(particular)+flat(s1)+flat(s2)
    for c,d in [(0,0),(1,0),(0,1),(-4,7),(F(2,7),F(-3,8))]:
        x=[[1+c-2*d],[-c+d],[c],[d]]
        assert mm(B,x)==[[1],[0],[1]]
        other=[[x[0]+y[0]] for x,y in zip(particular,s1)]
        reparam=mm(basis,[[c-1],[d]])
        assert [[x[0]+y[0]] for x,y in zip(other,reparam)]==x

    assert spaces(A)==spaces([[-v for v in row] for row in A])
    I=identity(6);diag=[[i+1 if i==j else 0 for j in range(6)] for i in range(6)]
    assert spaces(I)==spaces(diag) and len({diag[i][i] for i in range(6)})==6
    before,after=mats('exchange-two-rows')[0]
    assert before==[[1,0],[0,0]] and after==[before[1],before[0]]
    a,b=spaces(before),spaces(after)
    assert a[0]!=b[0] and a[1]==b[1] and a[2]==b[2] and a[3]!=b[3]
    assert mm(A,N)==[[0,0]]*3 and rank(A)+rank(N)==3
    v=[[1],[2],[3]]
    assert mm(transpose(v),v)==[[14]]
    assert all(s in page for s in ['R(C) = [ I₆ ; 0₄×₆ ]','conjugate transpose','interleaved or displaced','affine plane'])
    assert "'13':'lecture-13-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-13-book.html"' in (ROOT/'lecture-12-book.html').read_text()
    assert 'href="lecture-12-book.html"' in page and 'href="lecture-14-book.html"' in page
    script=Path('/private/tmp/strang-lecture13-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 761 verbatim cues, 18 sections, 18 SVG figures and original lecture frames; block reductions and zero-row permutation, four dimensions, reverse reconstruction, nilpotent example, factored nullspace, complete solution and reparametrization, subspace counterexamples, row exchange, orthogonality, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
