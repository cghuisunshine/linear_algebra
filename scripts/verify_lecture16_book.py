#!/usr/bin/env python3
"""Verify Lecture 16's fitted values, calculus, projectors, and orthonormal preview."""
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
FIGURES=ROOT/'book/lecture-16/figures'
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
    page=(ROOT/'lecture-16-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][15]
    raw=(ROOT/'sources/lecture-16.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==749 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-16/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-16-frames/timestamps.json').read_text())
    assert manifest['cueCount']==749 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-16-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):
        out=[]
        def value(cell):
            frac=cell.find('.//{*}mfrac')
            if frac is not None:
                return F(''.join(frac[0].itertext()).replace('−','-'))/F(''.join(frac[1].itertext()))
            text=''.join(cell.itertext()).replace('−','-')
            try:return F(text)
            except ValueError:return text
        for markup in re.findall(r'<math\b.*?</math>',sections[id],re.S):
            out.append([[[value(cell) for cell in row] for row in table] for table in ET.fromstring(markup).findall('.//{*}mtable')])
        return out

    def identity(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
    def inverse(a):
        n=len(a);assert all(len(row)==n for row in a)
        reduced,_=rref([list(row)+identity(n)[i] for i,row in enumerate(a)])
        assert [row[:n] for row in reduced]==identity(n)
        return [row[n:] for row in reduced]
    def sub(a,b):return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def dot(a,b):return mm(transpose(a),b)[0][0]
    def projector(a):return mm(a,mm(inverse(mm(transpose(a),a)),transpose(a)))
    A,coeff_labels,b=mats('three-point-line-fit')[0]
    assert A==[[1,1],[1,2],[1,3]] and coeff_labels==[['C'],['D']] and b==[[1],[2],[2]]
    assert rank(A)==2 and rank([row+[b[i][0]] for i,row in enumerate(A)])==3
    G,rhs=mats('compute-the-normal-system')[0]
    assert G==mm(transpose(A),A)==[[3,6],[6,14]]
    assert rhs==mm(transpose(A),b)==[[5],[11]]
    assert G[0][0]*G[1][1]-G[0][1]*G[1][0]==6
    assert svg_numbers('09-normal-system.svg')==flat(G)+flat(rhs)
    xhat=mats('solve-for-intercept-and-slope')[0][0]
    assert xhat==mm(inverse(G),rhs)==[[F(2,3)],[F(1,2)]]
    p,e=mats('fitted-heights-and-signed-residuals')[0]
    assert p==mm(A,xhat)==[[F(7,6)],[F(5,3)],[F(13,6)]]
    assert e==sub(b,p)==[[F(-1,6)],[F(1,3)],[F(-1,6)]]
    assert dot(p,e)==0 and dot(e,e)==F(1,6) and dot(p,p)==F(53,6)
    assert dot(b,b)==dot(p,p)+dot(e,e)==9
    assert mm(transpose(A),e)==[[0],[0]]
    # The actual expanded gradients match 2Aᵀ(Ax-b), including their constants.
    calculus=sections['derive-the-equations-with-calculus']
    assert '2(3C + 6D − 5)' in calculus and '2(6C + 14D − 11)' in calculus
    for C,D in [(F(0),F(0)),(F(2,3),F(1,2)),(F(-3,7),F(5,4))]:
        x=[[C],[D]];residual=sub(mm(A,x),b)
        gradient=[[2*v[0]] for v in mm(transpose(A),residual)]
        assert gradient==[[2*(3*C+6*D-5)],[2*(6*C+14*D-11)]]
        shift=mm(A,sub(x,xhat))
        assert dot(residual,residual)==dot(e,e)+dot(shift,shift)

    pnum,qnum=mats('verify-the-whole-column-space')[0]
    assert pnum==[[5,2,-1],[2,2,2],[-1,2,5]] and qnum==[[1,-2,1],[-2,4,-2],[1,-2,1]]
    P=[[v/6 for v in row] for row in pnum];Q=[[v/6 for v in row] for row in qnum]
    assert P==projector(A) and Q==sub(identity(3),P)
    assert P==transpose(P) and Q==transpose(Q)
    assert mm(P,P)==P and mm(Q,Q)==Q and mm(P,Q)==mm(Q,P)==[[0]*3]*3
    assert rank(P)==2 and rank(Q)==1 and mm(P,b)==p and mm(Q,b)==e
    assert mm(P,A)==A and mm(Q,A)==[[0,0]]*3
    assert null_vectors(P)==null_vectors(transpose(A))
    assert row_space(transpose(P))==row_space(transpose(A))
    assert svg_numbers('13-explicit-projectors.svg')==flat(pnum)+flat(qnum)
    n=[[1],[-2],[1]]
    assert mm(transpose(A),n)==[[0],[0]] and mm(P,n)==[[0]]*3 and mm(Q,n)==n
    assert dot(n,p)==0
    # Exact squared-norm identities verify the proof across full, deficient, and zero rank.
    for M in [A,[[1,2],[2,4],[3,6]],[[0,0,0]],[[1,0],[0,1]],[[1,2,3],[0,1,-1],[1,3,2]]]:
        Gram=mm(transpose(M),M)
        assert rank(Gram)==rank(M) and null_vectors(Gram)==null_vectors(M)
        x=[[F(i+1,3)] for i in range(len(M[0]))]
        assert dot(x,mm(Gram,x))==dot(mm(M,x),mm(M,x))

    # Both Matplotlib charts retain exact data provenance, and the paths match the fits.
    for name,outlier in [('05-data-and-fit.svg',False),('07-outlier-comparison.svg',True)]:
        root=ET.parse(FIGURES/name).getroot()
        data=json.loads(root.find('.//{*}metadata[@id="fit-data"]').text)
        assert data['observations']==[[1,1],[2,2],[3,2]] and list(map(F,data['originalFit']))==flat(xhat)
        ylimit=9 if outlier else 3
        rectangle=root.find('.//{*}clipPath/{*}rect')
        left,top,width,height=[float(rectangle.attrib[key]) for key in ('x','y','width','height')]
        def verify_path(gid,c,d):
            group=root.find(f'.//{{*}}g[@id="{gid}"]');assert group is not None
            path=group.find('{*}path').attrib['d']
            values=list(map(float,re.findall(r'-?\d+(?:\.\d+)?(?:e[-+]?\d+)?',path)))
            assert len(values)>=4 and len(values)%2==0
            for px,py in zip(values[::2],values[1::2]):
                t=-.15+(px-left)/width*3.65
                y=ylimit-(py-top)/height*ylimit
                assert abs(y-(float(c)+float(d)*t))<1e-6
        verify_path('fit-original',F(2,3),F(1,2))
        if outlier:
            assert data['addedPoint']==[0,8]
            OA=[[1,0]]+A;ob=[[8]]+b
            fitted=mm(inverse(mm(transpose(OA),OA)),mm(transpose(OA),ob))
            assert fitted==[[F(29,5)],[F(-17,10)]]
            assert list(map(F,data['newFit']))==flat(fitted)
            verify_path('fit-with-outlier',F(29,5),F(-17,10))
        else:
            assert all(root.find(f'.//{{*}}g[@id="residual-{i}"]') is not None for i in [1,2,3])

    # The last pair is symbolic in the page, and the drawn pair has a true right angle.
    first,second=mats('rotated-orthonormal-basis')[0]
    rotation=mats('rotated-orthonormal-basis')[1][0]
    assert first==[['cos θ'],['sin θ']] and second==[['-sin θ'],['cos θ']]
    assert rotation==[['cos θ','-sin θ'],['sin θ','cos θ']]
    root=ET.parse(FIGURES/'17-rotation-basis.svg').getroot();lines=root.findall('{*}line')
    vectors=[(float(a.attrib['x2'])-float(a.attrib['x1']),float(a.attrib['y2'])-float(a.attrib['y1'])) for a in lines[2:4]]
    assert abs(sum(x*y for x,y in zip(*vectors)))<1e-8
    assert all(abs(sum(v*v for v in a)-205**2)<1e-7 for a in vectors)
    rectQ=[[1,0],[0,1],[0,0]]
    assert mm(transpose(rectQ),rectQ)==identity(2)
    assert mm(rectQ,transpose(rectQ))==[[1,0,0],[0,1,0],[0,0,0]]!=identity(3)
    assert all(s in page for s in ['e = b − p','partial derivatives','orthonormal','(1, 2, 2)','editorial','zero columns'])
    assert "'16':'lecture-16-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-16-book.html"' in (ROOT/'lecture-15-book.html').read_text()
    assert 'href="lecture-15-book.html"' in page and 'href="lecture-17-book.html"' in page
    script=Path('/private/tmp/strang-lecture16-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 749 verbatim cues, 17 sections, 17 SVG figures and lecture references; exact fractional fit and residual, calculus gradients, complementary projectors, Gram proof, Matplotlib data/path verification, outlier calculation, orthonormal geometry, navigation, and JavaScript syntax.')

if __name__=='__main__':main()

