#!/usr/bin/env python3
"""Check Lecture 15's projection geometry, operators, and line-fit arithmetic."""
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
FIGURES=ROOT/'book/lecture-15/figures'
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
    page=(ROOT/'lecture-15-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][14]
    raw=(ROOT/'sources/lecture-15.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==731 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-15/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-15-frames/timestamps.json').read_text())
    assert manifest['cueCount']==731 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-15-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices_in_math(sections[id])

    def identity(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
    def inverse(a):
        n=len(a);assert all(len(row)==n for row in a)
        augmented=[list(row)+identity(n)[i] for i,row in enumerate(a)]
        reduced,_=rref(augmented)
        assert [row[:n] for row in reduced]==identity(n)
        return [row[n:] for row in reduced]
    def projector(a):return mm(a,mm(inverse(mm(transpose(a),a)),transpose(a)))
    def subtract(a,b):return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def dot(a,b):return mm(transpose(a),b)[0][0]
    a=[[F(1)],[F(2)]];b=[[F(3)],[F(1)]]
    # Read the coefficient of the displayed rank-one matrix, not just its numerals.
    markup=re.findall(r'<math\b.*?</math>',sections['line-projection-matrix'],re.S)[0]
    root=ET.fromstring(markup);fraction=root.find('.//{*}mfrac')
    scale=F(''.join(fraction[0].itertext()))/F(''.join(fraction[1].itertext()))
    numer=mats('line-projection-matrix')[0][0]
    assert scale==F(1,5) and numer==[[1,2],[2,4]]
    P=[[scale*v for v in row] for row in numer]
    assert P==projector(a) and P==transpose(P) and mm(P,P)==P and rank(P)==1
    projected=mm(P,b);error=subtract(b,projected)
    assert projected==[[1],[2]] and error==[[2],[-1]] and dot(a,error)==0
    assert svg_numbers('04-rank-one-projector.svg')==flat(numer)
    for coefficient in [F(-3),F(2),F(1,7)]:
        changed=[[coefficient*v[0]] for v in a]
        xhat=dot(a,b)/dot(a,a);new=dot(changed,b)/dot(changed,changed)
        assert new==xhat/coefficient and projector(changed)==P
    for coefficient in [F(0),F(2),F(-1,3)]:
        changed=[[coefficient*v[0]] for v in b]
        assert mm(P,changed)==[[coefficient*v[0]] for v in projected]
    for t in [F(-2),F(0),F(1),F(7,3)]:
        candidate=[[t*v[0]] for v in a]
        residual=subtract(b,candidate);offset=subtract(projected,candidate)
        assert dot(residual,residual)==dot(error,error)+dot(offset,offset)

    # The coordinate geometry uses equal scales, so the rendered right angle is real.
    root=ET.parse(FIGURES/'01-line-geometry.svg').getroot();lines=root.findall('{*}line')
    def vector(e):return float(e.attrib['x2'])-float(e.attrib['x1']),float(e.attrib['y2'])-float(e.attrib['y1'])
    parallel,whole,perpendicular=[vector(e) for e in lines[1:4]]
    assert abs(sum(x*y for x,y in zip(parallel,perpendicular)))<1e-8
    assert all(abs(x+y-z)<1e-8 for x,y,z in zip(parallel,perpendicular,whole))
    # Idempotence without symmetry can leave a nonperpendicular residual.
    oblique=[[1,1],[0,0]]
    assert mm(oblique,oblique)==oblique and oblique!=transpose(oblique)
    projected_oblique=mm(oblique,[[0],[1]])
    assert dot(projected_oblique,subtract([[0],[1]],projected_oblique))!=0

    # Parse A, its symbolic coefficient vector, and b from the actual final system.
    markup=re.findall(r'<math\b.*?</math>',sections['write-the-inconsistent-system'],re.S)[0]
    tables=[[[''.join(cell.itertext()) for cell in row] for row in table] for table in ET.fromstring(markup).findall('.//{*}mtable')]
    assert tables==[[['1','1'],['1','2'],['1','3']],[['C'],['D']],[['1'],['2'],['2']]]
    A=[[F(v) for v in row] for row in tables[0]];rhs=[[F(v) for v in row] for row in tables[2]]
    assert rank(A)==2 and rank([row+[rhs[i][0]] for i,row in enumerate(A)])==3
    assert svg_numbers('16-design-matrix.svg')==flat(A)+flat(rhs)
    gram,normal_rhs=mats('normal-system-for-the-line-fit')[0]
    assert gram==mm(transpose(A),A)==[[3,6],[6,14]]
    assert normal_rhs==mm(transpose(A),rhs)==[[5],[11]]
    assert svg_numbers('17-line-fit-normal-system.svg')==flat(gram)+flat(normal_rhs)
    last=sections['normal-system-for-the-line-fit']
    coefficients=re.search(r'C = ([\d/]+), &nbsp; D = ([\d/]+)',last).groups()
    xhat=[[F(v)] for v in coefficients]
    assert xhat==mm(inverse(gram),normal_rhs)==[[F(2,3)],[F(1,2)]]
    fitted_text=re.search(r'p = \(([\d/, ]+)\)ᵀ',last).group(1)
    residual_text=re.search(r'e = b − p = \(([−\d/, ]+)\)ᵀ',last).group(1)
    fitted=[[F(v.strip())] for v in fitted_text.split(',')]
    residual=[[F(v.strip().replace('−','-'))] for v in residual_text.split(',')]
    assert fitted==mm(A,xhat)==[[F(7,6)],[F(5,3)],[F(13,6)]]
    assert residual==subtract(rhs,fitted)==[[F(-1,6)],[F(1,3)],[F(-1,6)]]
    assert mm(transpose(A),residual)==[[0],[0]] and dot(residual,residual)==F(1,6)
    assert sum(flat(residual))==0 and sum((i+1)*v[0] for i,v in enumerate(residual))==0
    for delta in [[[1],[0]],[[0],[1]],[[F(-2,3)],[F(4,7)]]]:
        offset=mm(A,delta);other=subtract(residual,offset)
        assert dot(other,other)==dot(residual,residual)+dot(offset,offset)>dot(residual,residual)

    P=projector(A);I=identity(3);Q=subtract(I,P)
    assert P==[[F(v,6) for v in row] for row in [[5,2,-1],[2,2,2],[-1,2,5]]]
    assert P==transpose(P) and mm(P,P)==P and mm(P,A)==A and rank(P)==2
    assert row_space(transpose(P))==row_space(transpose(A))
    assert null_vectors(P)==null_vectors(transpose(A))
    assert Q==transpose(Q) and mm(Q,Q)==Q and rank(Q)==1 and mm(P,Q)==[[0]*3]*3
    assert mm(P,rhs)==fitted and mm(Q,rhs)==residual and dot(fitted,residual)==0
    L=mm(inverse(gram),transpose(A))
    assert mm(L,A)==identity(2) and mm(A,L)==P and P!=I
    S=[[2,1],[1,1]]
    assert projector(mm(A,S))==P
    for square in [[[1,2],[3,5]],[[2,0],[1,3]]]:assert projector(square)==identity(2)
    redundant=[row+[row[0]+row[1]] for row in A]
    assert rank(redundant)==2 and rank(mm(transpose(redundant),redundant))==2
    assert row_space(transpose(redundant))==row_space(transpose(A))

    # Verify all plotted points and dashed vertical residuals against the exact fit.
    root=ET.parse(FIGURES/'15-line-fit-data.svg').getroot()
    points=[(float(e.attrib['cx']),float(e.attrib['cy'])) for e in root.findall('{*}circle')]
    assert points==[(275,370),(450,220),(625,220)]
    verticals=[e for e in root.findall('{*}line') if 'stroke-dasharray' in e.attrib]
    assert len(verticals)==3
    for i,e in enumerate(verticals):
        assert float(e.attrib['x1'])==float(e.attrib['x2'])==100+175*(i+1)
        assert abs(float(e.attrib['y1'])-(520-150*rhs[i][0]))<1e-8
        assert abs(float(e.attrib['y2'])-(520-150*fitted[i][0]))<1e-8
    assert all(s in page for s in ['editorial preview','leaves the numerical solution for Lecture 16','independent columns','left inverse','a ≠ 0','(2, 2)'])
    assert "'15':'lecture-15-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-15-book.html"' in (ROOT/'lecture-14-book.html').read_text()
    assert 'href="lecture-14-book.html"' in page and 'href="lecture-16-book.html"' in page
    script=Path('/private/tmp/strang-lecture15-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 731 verbatim cues, 17 sections, 17 SVG figures and lecture references; line geometry and scaling, symmetric/idempotent projectors, complementary decomposition, basis invariance, rectangular left inverse, corrected fit data, normal system, fitted heights, residual minimum, navigation, and JavaScript syntax.')

if __name__=='__main__':main()

