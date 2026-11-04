#!/usr/bin/env python3
"""Verify Lecture 17's source integrity, orthogonal matrices, Gram–Schmidt, and QR."""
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
FIGURES=ROOT/'book/lecture-17/figures'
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
    page=(ROOT/'lecture-17-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][16]
    raw=(ROOT/'sources/lecture-17.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==780 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-17/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-17-frames/timestamps.json').read_text())
    assert manifest['cueCount']==780 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-17-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):
        out=[]
        def value(cell):
            def parse(e):
                tag=e.tag.split('}')[-1]
                if tag=='msqrt':return '√'+''.join(e.itertext())
                if tag=='mfrac':
                    a,b=map(parse,list(e))
                    return a/b if isinstance(a,F) and isinstance(b,F) else str(a)+'/'+str(b)
                text=''.join(e.itertext()).replace('−','-')
                try:return F(text)
                except ValueError:return text
            return parse(cell[0])
        for markup in re.findall(r'<math\b.*?</math>',sections[id],re.S):
            out.append([[[value(cell) for cell in row] for row in table] for table in ET.fromstring(markup).findall('.//{*}mtable')])
        return out

    def identity(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
    def scale(a,s):return [[F(v)*s for v in row] for row in a]
    def sub(a,b):return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def inverse(a):
        n=len(a);out,_=rref([list(row)+identity(n)[i] for i,row in enumerate(a)])
        assert [row[:n] for row in out]==identity(n)
        return [row[n:] for row in out]
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    def proj(a):return mm(a,mm(inverse(mm(transpose(a),a)),transpose(a)))
    perm=mats('permutation-example')[0][0]
    assert perm==[[0,0,1],[1,0,0],[0,1,0]]
    assert mm(transpose(perm),perm)==mm(perm,transpose(perm))==identity(3)
    assert svg_numbers('04-permutation.svg')==flat(perm)
    H2=mats('planar-examples-and-normalization')[0][0]
    H4=mats('four-by-four-sign-pattern')[0][0]
    assert H2==[[1,1],[1,-1]] and H2[0][0]*H2[1][1]-H2[0][1]*H2[1][0]==-2
    assert H4==[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
    for H,n in [(H2,2),(H4,4)]:assert mm(transpose(H),H)==scale(identity(n),n)
    assert svg_numbers('05-two-dimensional-examples.svg')==flat(H2)
    assert svg_numbers('06-four-by-four-pattern.svg')==flat(H4)
    rect=mats('rectangular-orthonormal-columns')[0][0]
    complete=mats('rectangular-orthonormal-columns')[1][0]
    assert rect==[[1,-2],[2,-1],[2,2]] and complete==[[1,-2,2],[2,-1,-2],[2,2,1]]
    Q=scale(rect,F(1,3));fullQ=scale(complete,F(1,3))
    assert mm(transpose(Q),Q)==identity(2)
    assert mm(transpose(fullQ),fullQ)==mm(fullQ,transpose(fullQ))==identity(3)
    assert svg_numbers('07-rectangular-example.svg')==flat(rect)+flat(complete)
    pn=mats('projection-with-orthonormal-columns')[0][0]
    P=scale(pn,F(1,9));n=[[2],[-2],[1]]
    assert pn==[[5,4,-2],[4,5,2],[-2,2,8]]
    assert P==mm(Q,transpose(Q))==proj(rect)!=identity(3)
    assert mm(P,P)==P==transpose(P) and rank(P)==2 and mm(P,Q)==Q
    assert mm(P,n)==[[0]]*3 and P==sub(identity(3),scale(mm(n,transpose(n)),F(1,9)))
    assert svg_numbers('08-orthonormal-projector.svg')==flat(pn)
    for b in [[[1],[2],[3]],[[-3],[0],[7]],n]:
        x=mm(transpose(Q),b);pvec=mm(Q,x);e=sub(b,pvec)
        assert mm(transpose(Q),e)==[[0],[0]] and mm(P,b)==pvec
        assert dot(flat(e),flat(pvec))==0
    A=mats('numerical-orthogonalization')[0][0]
    u1,u2=mats('numerical-orthogonalization')[1]
    assert A==[[1,1],[1,0],[1,2]] and u1==[[1],[1],[1]] and u2==[[0],[-1],[1]]
    a,b=transpose(A);u,v=flat(u1),flat(u2)
    assert dot(a,b)==dot(a,a)==3 and v==[y-x for x,y in zip(a,b)]
    assert dot(u,v)==0 and dot(u,u)==3 and dot(v,v)==2
    assert svg_numbers('13-numerical-example.svg')==u+b+v
    # Check actual native MathML square roots, including their placement in denominators.
    q=mats('normalize-the-example')[0][0]
    assert q==[['1/√3',0],['1/√3','-1/√2'],['1/√3','1/√2']]
    R=mats('gram-schmidt-as-qr')[0][0]
    assert R==[['√3','√3'],[0,'√2']]
    # q_i=u_i/sqrt(d_i). R_ij=(u_i dot a_j)/sqrt(d_i).
    # In this example the nonzero dot products equal d_i, giving sqrt(d_i).
    U=transpose([u,v]);D=[3,2];dots=mm(transpose(U),A)
    assert dots==[[3,3],[0,2]]
    assert [[('√'+str(D[i])) if dots[i][j]==D[i] else dots[i][j] for j in range(2)] for i in range(2)]==R
    # Multiplying each exact q_i r_ij cancels its matching square root.
    reconstructed=[[sum(U[k][i]*dots[i][j]/D[i] for i in range(2)) for j in range(2)] for k in range(3)]
    assert reconstructed==A
    commonnum=mats('preserve-the-column-space')[0][0]
    common=scale(commonnum,F(1,6));normal=[[-2],[1],[1]]
    assert commonnum==[[2,2,2],[2,5,-1],[2,-1,5]]
    assert common==proj(A)==sub(identity(3),scale(mm(normal,transpose(normal)),F(1,6)))
    assert common==mm(U,mm([[F(1,3),0],[0,F(1,2)]],transpose(U)))
    assert mm(common,common)==common and mm(common,A)==A
    assert mm(transpose(A),normal)==[[0],[0]]
    assert svg_numbers('15-same-plane.svg')==flat(commonnum)
    assert svg_numbers('16-numerical-qr.svg')==flat(A)+[0,0]
    # Exact unnormalized Gram–Schmidt on independent and dependent column lists.
    for M in [A,[[1,1,2],[1,0,1],[1,2,0],[0,1,1]],[[1,2],[2,4],[3,6]]]:
        cols=transpose(M);outputs=[]
        for j,col in enumerate(cols):
            residual=list(map(F,col))
            for old in outputs:
                coeff=dot(old,col)/dot(old,old)
                residual=[x-coeff*y for x,y in zip(residual,old)]
            if not any(residual):
                assert rank(transpose(cols[:j+1]))==rank(transpose(cols[:j]));continue
            assert all(dot(residual,old)==0 for old in outputs)
            outputs.append(residual)
            assert row_space(cols[:j+1])==row_space(outputs)
        assert len(outputs)==rank(M)
        # Upper triangularity: a_j is perpendicular to later output directions.
        if rank(M)==len(cols):
            assert all(dot(outputs[i],cols[j])==0 for i in range(len(cols)) for j in range(i))
            assert all(dot(outputs[i],cols[i])==dot(outputs[i],outputs[i])>0 for i in range(len(cols)))
    # The drawn orthonormal pair has equal lengths and an exact right angle.
    svg=ET.parse(FIGURES/'01-orthonormal-definition.svg').getroot()
    vectors=[(float(e.attrib['x2'])-float(e.attrib['x1']),float(e.attrib['y2'])-float(e.attrib['y1'])) for e in svg.findall('{*}line')[2:4]]
    assert dot(*vectors)==0 and all(dot(v,v)==205**2 for v in vectors)
    assert all(s in page for s in ['zero residual','reflection','Hadamard','editorial','R = QᵀA','rⱼⱼ = ‖uⱼ‖'])
    assert "'17':'lecture-17-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-17-book.html"' in (ROOT/'lecture-16-book.html').read_text()
    assert 'href="lecture-16-book.html"' in page and 'href="lecture-18-book.html"' in page
    script=Path('/private/tmp/strang-lecture17-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 780 verbatim cues, 17 sections and SVGs, embedded source references; exact orthogonal matrices, projectors, Gram–Schmidt, native radical MathML and QR reconstruction, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
