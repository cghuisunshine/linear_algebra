#!/usr/bin/env python3
"""Check Lecture 14's orthogonality, complement, and Gram-matrix mathematics."""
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
FIGURES=ROOT/'book/lecture-14/figures'
def rank(a):return len(rref(a)[1])
def flat(a):return [v for row in a for v in row]
def svg_numbers(name):
    root=ET.parse(FIGURES/name).getroot()
    return [F(e.text) for e in root.findall('{*}text') if re.fullmatch(r'-?\d+',e.text or '')]
def row_space(a):return tuple(tuple(row) for row in rref(a)[0] if any(row))
def null_vectors(a):
    reduced,pivots=rref(a);out=[]
    for free in range(len(a[0])):
        if free in pivots:continue
        v=[F(0)]*len(a[0]);v[free]=F(1)
        for i,p in enumerate(pivots):v[p]=-reduced[i][free]
        out.append(v)
    return out

def main():
    page=(ROOT/'lecture-14-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][13]
    raw=(ROOT/'sources/lecture-14.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==767 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-14/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-14-frames/timestamps.json').read_text())
    assert manifest['cueCount']==767 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-14-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices_in_math(sections[id])

    x=mats('length-squared')[0][0]
    pairx,y,total=mats('pythagoras-example')[0]
    assert x==pairx==[[1],[2],[3]] and y==[[2],[-1],[0]]
    assert total==[[a[0]+b[0]] for a,b in zip(x,y)]==[[3],[1],[3]]
    def dot(a,b):return mm(transpose(a),b)[0][0]
    assert dot(x,y)==0 and dot(x,x)==14 and dot(y,y)==5
    assert dot(total,total)==19==dot(x,x)+dot(y,y)
    assert svg_numbers('03-length-squared.svg')==flat(x)
    # Check that the drawn right triangle has perpendicular legs and their true ratio.
    root=ET.parse(FIGURES/'04-right-triangle.svg').getroot()
    lines=root.findall('{*}line')
    def vector(e):return float(e.attrib['x2'])-float(e.attrib['x1']),float(e.attrib['y2'])-float(e.attrib['y1'])
    u,v,h=[vector(e) for e in lines[:3]]
    norm=lambda a:sum(t*t for t in a)
    assert abs(sum(a*b for a,b in zip(u,v)))<1e-8
    assert abs(norm(u)*5-norm(v)*14)<1e-7
    assert all(abs(a+b-c)<1e-8 for a,b,c in zip(u,v,h))
    assert abs(norm(h)-norm(u)-norm(v))<1e-7
    # The cross-term identity holds for arbitrary real vectors, including nonorthogonal ones.
    for a,b in [(x,y),([[1],[0]],[[1],[1]]),([[0],[0]],[[2],[-3]]),([[F(1,3)],[F(-2,7)]],[[F(5,4)],[2]])]:
        summed=[[s[0]+t[0]] for s,t in zip(a,b)]
        assert dot(summed,summed)==dot(a,a)+2*dot(a,b)+dot(b,b)

    # Read the numerical basis example from the actual vector figure.
    numbers=svg_numbers('06-subspace-definition.svg')
    U=[[v] for v in numbers[:3]];V=[numbers[3+i:3+i+2] for i in (0,2,4)]
    assert U==[[1],[0],[0]] and V==[[0,0],[1,0],[0,1]]
    assert mm(transpose(U),V)==[[0,0]] and rank(U)==1 and rank(V)==2
    assert rank([[U[i][0]]+V[i] for i in range(3)])==3
    # Wall/floor counterexample: a nonzero shared vector defeats the every-pair test.
    floor=[[1,0],[0,1],[0,0]];wall=[[1,0],[0,0],[0,1]]
    assert mm(transpose(floor),wall)==[[1,0],[0,0]]
    e1=[[1],[0]];oblique=[[1],[1]]
    assert dot(e1,oblique)==1 and rank([[1,1],[0,1]])==2

    A=mats('normal-line-and-null-plane')[0][0]
    s1,s2=mats('normal-line-and-null-plane')[1]
    N=transpose([flat(s1),flat(s2)])
    assert A==[[1,2,5],[2,4,10]] and rank(A)==1
    assert N==[[-2,-5],[1,0],[0,1]] and rank(N)==2
    assert mm(A,N)==[[0,0],[0,0]]
    normal=transpose([A[0]])
    assert dot(normal,s1)==dot(normal,s2)==0
    left=[[-2],[1]];column=[[1],[2]]
    assert dot(left,column)==0 and mm(transpose(A),left)==[[0]]*3
    assert svg_numbers('11-normal-and-plane.svg')==flat(A)
    # The two complementary bases together span all node-size/input-size coordinates.
    assert rank([[normal[i][0]]+N[i] for i in range(3)])==3
    assert rank([[column[i][0],left[i][0]] for i in range(2)])==2
    for c,d in [(0,0),(-2,7),(F(1,3),F(-4,5))]:
        n=mm(N,[[c],[d]])
        assert n==[[-2*c-5*d],[c],[d]] and dot(normal,n)==0

    full=mats('independent-column-gram-matrix')[0][0]
    gram=mats('independent-column-gram-matrix')[1][0]
    assert full==[[1,1],[1,2],[1,5]] and rank(full)==2
    assert gram==mm(transpose(full),full)==[[3,8],[8,30]]
    assert gram==transpose(gram) and gram[0][0]*gram[1][1]-gram[0][1]*gram[1][0]==26
    assert not null_vectors(full) and not null_vectors(gram)
    assert svg_numbers('15-full-rank-gram.svg')==flat(full)+flat(gram)
    dependent=mats('dependent-column-gram-matrix')[0][0]
    singular=mats('dependent-column-gram-matrix')[1][0]
    z=mats('dependent-column-gram-matrix')[2][0]
    assert dependent==[[1,3],[1,3],[1,3]]
    assert singular==mm(transpose(dependent),dependent)==[[3,9],[9,27]]
    assert rank(dependent)==rank(singular)==1 and z==[[-3],[1]]
    assert mm(dependent,z)==[[0]]*3 and mm(singular,z)==[[0]]*2
    assert null_vectors(dependent)==null_vectors(singular)
    assert svg_numbers('16-rank-one-gram.svg')==flat(dependent)+flat(singular)+flat(z)
    for matrix in [A,full,dependent,[[0,0,0]],[[1,0],[0,1]],[[1,2,3],[0,1,-1],[1,3,2]]]:
        At=transpose(matrix);G=mm(At,matrix)
        assert G==transpose(G) and rank(G)==rank(matrix)
        assert null_vectors(G)==null_vectors(matrix)
        assert row_space(G)==row_space(matrix)  # C(G)=C(Aᵀ), since G is symmetric.
        basis=null_vectors(matrix)
        if basis:assert mm(matrix,transpose(basis))==[[0]*len(basis)]*len(matrix)

    # Verify the least-squares consequences for a b outside the rendered A's column plane.
    rhs=[[0],[0],[1]];xhat=[[F(-5,13)],[F(7,26)]]
    fitted=mm(full,xhat);error=[[a[0]-b[0]] for a,b in zip(rhs,fitted)]
    assert fitted==[[F(-3,26)],[F(4,26)],[F(25,26)]]
    assert error==[[F(3,26)],[F(-4,26)],[F(1,26)]]
    assert mm(transpose(full),error)==[[0],[0]]
    assert mm(gram,xhat)==mm(transpose(full),rhs)
    for delta in [[[1],[0]],[[0],[1]],[[F(-2,3)],[F(4,5)]]]:
        change=mm(full,delta)
        other=[[a[0]-b[0]] for a,b in zip(error,change)]
        assert dot(other,other)==dot(error,error)+dot(change,change)>dot(error,error)
    # A deficient normal system is consistent for every b but has coefficient freedom.
    for b in [[[1],[2],[4]],[[F(1,2)],[F(-3,5)],[7]]]:
        mean=F(sum(flat(b)))/3;particular=[[mean],[0]]
        assert mm(singular,particular)==mm(transpose(dependent),b)
        for t in [1,F(-3,7)]:
            other=[[particular[i][0]+t*z[i][0]] for i in range(2)]
            assert mm(dependent,other)==mm(dependent,particular)

    assert all(s in page for s in ['length is √14','positive semidefinite','orthogonal complement','conjugate transpose','dihedral angle','Aᵀe = 0'])
    assert "'14':'lecture-14-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-14-book.html"' in (ROOT/'lecture-13-book.html').read_text()
    assert 'href="lecture-13-book.html"' in page and 'href="lecture-15-book.html"' in page
    script=Path('/private/tmp/strang-lecture14-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 767 verbatim cues, 17 sections, 17 SVG figures and lecture references; dot products, true triangle lengths, basis orthogonality, line/plane complements, both Gram products, nullspace/rank identities, full-rank and deficient normal equations, navigation, and JavaScript syntax.')

if __name__=='__main__':main()

