#!/usr/bin/env python3
"""Verify Lecture 25's spectral theorem, projectors, inertia, and positivity tests."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from itertools import permutations
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]
FIGURES=ROOT/'book/lecture-25/figures'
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
    page=(ROOT/'lecture-25-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][25]
    raw=(ROOT/'sources/lecture-25.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==711 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-25/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-25-frames/timestamps.json').read_text())
    assert manifest['cueCount']==711 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-25-frames'/name).read_bytes()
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

    def identity(n):return [[F(i==j) for j in range(n)] for i in range(n)]
    def scale(a,t):return [[v*t for v in row] for row in a]
    def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def shift(a,t):return [[F(v)+t*(i==j) for j,v in enumerate(row)] for i,row in enumerate(a)]
    def det2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:\.\d+|/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'.//{{*}}metadata[@id="{id}"]').text)
    def form(a,x):return mm(transpose(x),mm(a,x))[0][0]
    def adjoint(a):return [[complex(v).conjugate() for v in col] for col in zip(*a)]
    def gaussian(a):
        lookup={'i':1j,'-i':-1j}
        return [[lookup[v] if isinstance(v,str) else complex(v) for v in row] for row in a]
    # Read the mathematical statements from the generated artifact, not the builder.
    generic=mats('real-symmetric-matrices')[0][0]
    assert generic==[['a','b'],['b','d']]
    I=numeric('orthogonality-and-repeated-eigenvalues')[0];assert I==identity(2)
    assert mm(transpose([[1],[0]]),[[1],[1]])==[[1]]
    choices=metadata('02-repeated-eigenvalues.svg','eigenvector-choices')
    assert choices==dict(origins=[[210,411],[590,411]],scale=100,first=[1,0],second=[[1,1],[0,1]])
    arrows=[e for e in svg('02-repeated-eigenvalues.svg').findall('{*}line') if e.attrib.get('stroke-width')=='3']
    assert len(arrows)==4
    for i,origin in enumerate(choices['origins']):
        for j,vec in enumerate([choices['first'],choices['second'][i]]):
            e=arrows[2*i+j]
            assert [F(e.attrib[k]) for k in ['x1','y1','x2','y2']]==origin+[origin[0]+100*vec[0],origin[1]-100*vec[1]]
            assert mm(I,[[v] for v in vec])==[[v] for v in vec]
    assert 'when λ≠μ' in sections['orthogonality-and-repeated-eigenvalues']
    assert 'can be chosen' in sections['real-symmetric-matrices']
    C,Qnum,Lambda=numeric('the-spectral-theorem')
    assert C==[[3,1],[1,3]] and Qnum==[[1,1],[1,-1]] and Lambda==[[4,0],[0,2]]
    assert C==transpose(C) and mm(transpose(Qnum),Qnum)==scale(I,2)
    assert mm(C,Qnum)==mm(Qnum,Lambda)
    assert scale(mm(Qnum,mm(Lambda,transpose(Qnum))),F(1,2))==C
    assert numbers('04-spectral-theorem.svg')==flat(C)
    normalized=re.findall(r'<math\b.*?</math>',sections['the-spectral-theorem'],re.S)[1]
    frac=ET.fromstring(normalized).find('.//{*}mfrac')
    assert ''.join(frac[0].itertext())=='1' and frac[1].tag.endswith('msqrt') and ''.join(frac[1].itertext())=='2'
    R=numeric('conjugates-preserve-eigenpairs')[0]
    assert R==[[0,-1],[1,0]] and R!=transpose(R)
    z1=[[1],[-1j]];z2=[[1],[1j]]
    assert mm(R,z1)==scale(z1,1j) and mm(R,z2)==scale(z2,-1j)
    assert z2==[[v[0].conjugate() if isinstance(v[0],complex) else v[0]] for v in z1]
    assert numbers('05-conjugate-eigenpairs.svg')==flat(R)
    complex_x=gaussian(mats('the-complex-squared-norm')[0][0])
    assert complex_x==[[1],[1j]]
    assert mm(transpose(complex_x),complex_x)==[[0]]
    assert mm(adjoint(complex_x),complex_x)==[[2]]
    H=gaussian(mats('hermitian-is-the-complex-analogue')[0][0])
    assert H==[[2,1j],[-1j,2]] and adjoint(H)==H and transpose(H)!=H
    assert mm(H,z2)==z2 and mm(H,z1)==scale(z1,3)
    assert mm(adjoint(z2),z1)==[[0]]
    assert det2(H)==3 and sum(H[i][i] for i in range(2))==4
    for matrix,vec,lam in [(C,[[1],[1]],4),(C,[[1],[-1]],2),(H,z2,1),(H,z1,3)]:
        assert mm(matrix,vec)==scale(vec,lam)
        norm=mm(adjoint(vec),vec)[0][0]
        assert norm.real>0 and norm.imag==0
        scalar=mm(adjoint(vec),mm(matrix,vec))[0][0]
        assert scalar==lam*norm==complex(lam).conjugate()*norm
    assert all(s in sections['symmetry-forces-real-eigenvalues'] for s in ['x*Ax=λx*x','x*Ax=λ̄x*x','(λ−λ̄)x*x=0','x*x is strictly positive'])
    assert 'Complex symmetry Aᵀ=A by itself is not enough' in sections['hermitian-is-the-complex-analogue']
    P1,P2,Cagain=numeric('multiply-columns-by-rows')
    assert P1==scale([[1,1],[1,1]],F(1,2)) and P2==scale([[1,-1],[-1,1]],F(1,2))
    assert Cagain==C and add(scale(P1,4),scale(P2,2))==C
    for P in [P1,P2]:assert rank(P)==1 and P==transpose(P) and mm(P,P)==P
    assert add(P1,P2)==I and mm(P1,P2)==[[0,0],[0,0]] and mm(P2,P1)==[[0,0],[0,0]]
    # A zero eigenvalue contributes a rank-zero weighted term, even though P2 has rank one.
    singular=scale(P1,4)
    assert rank(singular)==1 and mm(singular,P2)==[[0,0],[0,0]]
    assert 'each of rank at most one' in sections['multiply-columns-by-rows']
    assert 'zero matrix when λᵢ=0' in sections['multiply-columns-by-rows']
    assert numbers('09-rank-one-decomposition.svg')==flat(scale(P1,2))+flat(scale(P2,2))
    v,p1v,p2v=numeric('orthogonal-eigenprojectors')
    assert v==[[3],[1]] and p1v==[[2],[2]] and p2v==[[1],[-1]]
    assert p1v==mm(P1,v) and p2v==mm(P2,v) and add(p1v,p2v)==v
    assert mm(transpose(p1v),p2v)==[[0]] and mm(C,v)==[[10],[6]]
    geom=metadata('10-eigenprojectors.svg','projection-geometry')
    assert geom==dict(origin=[185,363],scale=105,vector=[3,1],pieces=[[2,2],[1,-1]],image=[10,6])
    lines=[e for e in svg('10-eigenprojectors.svg').findall('{*}line') if e.attrib.get('stroke-width')=='3']
    for e,vec in zip(lines,geom['pieces']+[geom['vector']]):
        assert [F(e.attrib[k]) for k in ['x1','y1','x2','y2']]==[185,363,185+105*vec[0],363-105*vec[1]]
    assert len(lines)==3
    B,L,D=numeric('inertia-matches-pivot-sign-counts')
    assert B==[[1,2],[2,1]] and L==[[1,0],[2,1]] and D==[[1,0],[0,-3]]
    assert mm(L,mm(D,transpose(L)))==B and det2(L)==1
    assert mm(B,[[1],[1]])==[[3],[3]] and mm(B,[[1],[-1]])==[[-1],[1]]
    assert D[0][0]>0>D[1][1] and det2(B)==-3
    for a,b in [(F(1),F(0)),(F(0),F(1)),(F(2),F(-3)),(F(1,2),F(2,3))]:
        vec=[[a],[b]];assert form(B,vec)==form(D,mm(transpose(L),vec))
    assert numbers('12-inertia-and-pivots.svg')==flat(B)
    pivot_note=sections['inertia-matches-pivot-sign-counts']
    assert all(s in pivot_note for s in ['nonzero pivots','no row exchanges','block LDLᵀ','1×1 and 2×2 blocks','not the same','sign counts'])
    swap=[[0,1],[1,0]]
    assert det2(swap)==-1 and swap[0][0]==0
    assert mm(swap,[[1],[1]])==[[1],[1]] and mm(swap,[[1],[-1]])==[[-1],[1]]
    A,L,D=numeric('the-five-two-two-three-example')
    assert A==[[5,2],[2,3]] and L==[[1,0],[F(2,5),1]] and D==[[5,0],[0,F(11,5)]]
    assert mm(L,mm(D,transpose(L)))==A and det2(L)==1
    assert det2(A)==D[0][0]*D[1][1]==11
    assert numbers('15-positive-pivots.svg')==flat(A)
    for a,b in [(F(1),F(0)),(F(0),F(1)),(F(2),F(-5)),(F(1,3),F(-2,7))]:
        vec=[[a],[b]];y=mm(transpose(L),vec)
        assert form(A,vec)==5*a*a+4*a*b+3*b*b==5*(a+F(2,5)*b)**2+F(11,5)*b*b
        assert form(A,vec)==form(D,y)>0
    # Exact arithmetic in Q(sqrt(5)): (a,b) denotes a+b sqrt(5).
    def q(v):return v if isinstance(v,tuple) else (F(v),F(0))
    def qa(a,b):a,b=q(a),q(b);return a[0]+b[0],a[1]+b[1]
    def qn(a):a=q(a);return -a[0],-a[1]
    def qs(a,b):return qa(a,qn(b))
    def qt(a,b):a,b=q(a),q(b);return a[0]*b[0]+5*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def qm(a,b):
        out=[]
        for row in a:
            outrow=[]
            for col in transpose(b):
                value=q(0)
                for x,y in zip(row,col):value=qa(value,qt(x,y))
                outrow.append(value)
            out.append(outrow)
        return out
    char=mats('the-eigenvalues-are-four-plus-or-minus-root-five')[0][0]
    assert char==[['5-λ',2],[2,'3-λ']]
    native=re.findall(r'<math\b.*?</math>',sections['the-eigenvalues-are-four-plus-or-minus-root-five'],re.S)
    assert ''.join(ET.fromstring(native[0]).itertext())=='|5−λ223−λ|=λ2−8λ+11'
    root=ET.fromstring(native[1]);radical=root.find('.//{*}msqrt');assert radical is not None and ''.join(radical.itertext())=='5'
    assert ''.join(root.itertext())=='λ±=4±5'
    plus,minus=(F(4),F(1)),(F(4),F(-1))
    assert qa(plus,minus)==q(8) and qt(plus,minus)==q(11)
    for lam in [plus,minus]:
        assert qa(qs(qt(lam,lam),qt(8,lam)),11)==q(0)
        # x=(2,lambda-5) is an exact nonzero eigenvector.
        vec=[[q(2)],[qs(lam,5)]]
        assert qm(A,vec)==[[qt(lam,x[0])] for x in vec]
    assert F(4)<5<F(9)  # 2<sqrt5<3, so both 4±sqrt5 are positive.
    for lam in [F(-1),F(0),F(2),F(4),F(5),F(7)]:assert det2(shift(A,-lam))==lam*lam-8*lam+11
    shift_data=metadata('13-shift-and-count.svg','shifted-inertia')
    assert shift_data==dict(matrix=A,shifts=[1,4,7],pivots=[[4,1],[1,-5],[-2,-2]],positiveCounts=[2,1,0])
    table=re.search(r'<tbody>(.*?)</tbody>',sections['shift-to-count-eigenvalues'],re.S)[1]
    rows=re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>',table)
    assert [(int(t),[F(v.strip().replace('−','-')) for v in piv.split(',')]) for t,piv,_ in rows]==list(zip(shift_data['shifts'],shift_data['pivots']))
    for t,expected,count in zip(shift_data['shifts'],shift_data['pivots'],shift_data['positiveCounts']):
        shifted=shift(A,-t);d1=shifted[0][0];d2=det2(shifted)/d1
        assert [d1,d2]==expected and sum(v>0 for v in expected)==count
        # Bounds 2<sqrt5<3 give the independently known locations of 4±sqrt5.
        intervals=[(F(6),F(7)),(F(1),F(2))]
        assert all(not lo<t<hi for lo,hi in intervals)
        assert count==sum(t<=lo for lo,hi in intervals)
    assert numbers('13-shift-and-count.svg')==[1,2,4,1,7,0]
    N,K=numeric('leading-principal-minors-complete-the-test')
    assert N==[[-1,0],[0,-3]] and det2(N)==3 and N[0][0]<0
    assert K==[[2,-1],[-1,2]] and K[0][0]==2 and det2(K)==3 and K[0][1]==-1
    assert numbers('17-leading-principal-minors.svg')==flat(A)+flat(N)
    for matrix in [A,N,K,B,C]:
        d1=F(matrix[0][0]);d2=det2(matrix)/d1
        assert d1*d2==det2(matrix)
        assert (d1>0 and d2>0)==(matrix[0][0]>0 and det2(matrix)>0)
    assert all(s in sections['leading-principal-minors-complete-the-test'] for s in ['leading principal minors','n leading ones already suffice','not require all arbitrary minors','dₖ=Δₖ/Δₖ₋₁'])
    assert all(s in sections['positive-definite-means-all-positive'] for s in ['Σᵢλᵢyᵢ²','every nonzero vector','strict pivot and leading-minor tests'])
    assert 'u′=−Au' in sections['the-eigenvalues-are-four-plus-or-minus-root-five']
    assert "'25':'lecture-25-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-25-book.html"' in (ROOT/'lecture-24-book.html').read_text()
    assert 'href="lecture-24-book.html"' in page and 'href="lecture-26-book.html"' in page
    script=Path('/private/tmp/strang-lecture25-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-25-book.html')],check=True)
    print('PASS: 711 verbatim cues, 17 sections and SVGs with source references; exact spectral factors, conjugate eigenpairs, complex norms and Hermitian example, orthogonal projectors and geometry, LDLᵀ factors, Q(sqrt5) eigenvalues, shifted inertia, quadratic forms and leading-minor tests, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
