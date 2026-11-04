#!/usr/bin/env python3
"""Verify Lecture 21's eigenpairs, characteristic equations, geometry, and multiplicities."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from itertools import permutations
import random
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]
FIGURES=ROOT/'book/lecture-21/figures'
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
    page=(ROOT/'lecture-21-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][20]
    raw=(ROOT/'sources/lecture-21.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==826 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-21/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-21-frames/timestamps.json').read_text())
    assert manifest['cueCount']==826 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-21-frames'/name).read_bytes()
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
    def scale(a,t):return [[F(v)*t for v in row] for row in a]
    def shift(a,t):return [[F(v)+t*(i==j) for j,v in enumerate(row)] for i,row in enumerate(a)]
    def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def det(a):
        a=[list(map(F,row)) for row in a];n=len(a);result=F(1)
        for j in range(n):
            pivot=next((i for i in range(j,n) if a[i][j]),None)
            if pivot is None:return F(0)
            if pivot!=j:a[j],a[pivot]=a[pivot],a[j];result=-result
            d=a[j][j];result*=d
            for i in range(j+1,n):
                factor=a[i][j]/d;a[i]=[x-factor*y for x,y in zip(a[i],a[j])]
        return result
    def eigenbasis(a,value):return null_vectors(shift(a,-value))
    def trace(a):return sum(a[i][i] for i in range(len(a)))
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'{{*}}metadata[@id="{id}"]').text)
    def endpoints(e):return [F(e.attrib[k]) for k in ['x1','y1','x2','y2']]
    def vector(e):
        x1,y1,x2,y2=endpoints(e);return [x2-x1,y2-y1]
    # Test the literal rendered eigenpair equations, including their scalar factors.
    pair_count=0
    for id in ['the-swap-matrix','two-nullspaces-two-eigenvector-lines']:
        for markup in re.findall(r'<math\b.*?</math>',sections[id],re.S):
            root=ET.fromstring(markup)
            if len(root.findall('.//{*}mtable'))!=3:continue
            groups=[]
            for table in root.findall('.//{*}mtable'):
                groups.append([[F(''.join(cell.itertext()).replace('−','-')) for cell in row] for row in table])
            matrix,x,x_again=groups;value=F(root[0].find('{*}mn').text.replace('−','-'))
            assert x==x_again and any(flat(x)) and mm(matrix,x)==scale(x,value)
            pair_count+=1
    assert pair_count==4
    P=numeric('projection-eigenvectors')[0]
    assert P==[[1,0,0],[0,1,0],[0,0,0]] and mm(P,P)==P==transpose(P)
    assert rank(P)==2 and det(P)==0
    assert eigenbasis(P,1)==[[1,0,0],[0,1,0]] and eigenbasis(P,0)==[[0,0,1]]
    data=metadata('03-projection-eigenvectors.svg','projection-example')
    assert data['matrix']==P and data['eigenvalues']==[1,1,0]
    arrows=[e for e in svg('03-projection-eigenvectors.svg').findall('{*}line') if 'marker-end' in e.attrib]
    assert [vector(e) for e in arrows]==data['projectedBasis']
    assert all(endpoints(e)[:2]==data['origin'] for e in arrows)
    S=numeric('the-swap-matrix')[0]
    assert S==[[0,1],[1,0]] and trace(S)==0 and det(S)==-1
    assert eigenbasis(S,1)==[[1,1]] and eigenbasis(S,-1)==[[-1,1]]
    assert numbers('04-swap-eigenvectors.svg')==flat(S)
    assert numbers('05-trace.svg')==flat(S)
    data=metadata('04-swap-eigenvectors.svg','swap-directions')
    assert data['vectors']==[[120,-120],[-120,-120]] and data['outputSecond']==[120,120]
    arrows=[e for e in svg('04-swap-eigenvectors.svg').findall('{*}line') if 'marker-end' in e.attrib]
    assert [vector(e) for e in arrows]==data['vectors']+[data['outputSecond']]
    u,v=data['vectors'];assert sum(a*b for a,b in zip(u,v))==0
    symbolic=ET.parse(FIGURES/'06-characteristic-equation.svg').getroot()
    assert any(e.text=='a−λ' for e in symbolic.findall('{*}text'))
    assert any(e.text=='d−λ' for e in symbolic.findall('{*}text'))
    A=numeric('a-real-symmetric-example')[0]
    assert A==[[3,1],[1,3]] and A==transpose(A) and trace(A)==6 and det(A)==8
    assert numbers('08-symmetric-example.svg')==flat(A)
    shifted=mats('compute-the-characteristic-quadratic')[0][0]
    assert shifted==[['3-λ',1],[1,'3-λ']]
    assert 'λ² − 6λ + 8' in sections['compute-the-characteristic-quadratic']
    assert '(λ − 4)(λ − 2)' in sections['compute-the-characteristic-quadratic']
    for value in map(F,[-3,-1,0,1,2,3,4,7]):
        assert det(shift(A,-value))==(3-value)**2-1==value**2-6*value+8==(value-4)*(value-2)
    groups=numeric('two-nullspaces-two-eigenvector-lines')
    A4,A2=groups[:2]
    assert A4==shift(A,-4)==[[-1,1],[1,-1]] and A2==shift(A,-2)==[[1,1],[1,1]]
    x4=eigenbasis(A,4)[0];x2=eigenbasis(A,2)[0]
    assert x4==[1,1] and x2==[-1,1] and sum(a*b for a,b in zip(x4,x2))==0
    assert rank(transpose([x4,x2]))==2 and 4+2==trace(A) and 4*2==det(A)
    assert numbers('10-eigenvector-lines.svg')==flat(A4)+x4+flat(A2)+x2
    shiftA,shiftS=numeric('adding-a-multiple-of-the-identity')
    assert shiftA==A and shiftS==S and shift(S,3)==A
    assert numbers('11-scalar-shift.svg')==flat(S)+flat(A)
    for value,x in [(1,[1,1]),(-1,[-1,1])]:
        for t in [F(0),F(3),F(-5,2)]:
            assert eigenbasis(shift(S,t),value+t)==eigenbasis(S,value)
            column=[[v] for v in x]
            assert mm(shift(S,t),column)==scale(column,value+t)
    M,N,Sum,Product=numeric('why-general-matrix-sums-are-different')
    assert M==[[1,0],[0,2]] and N==S and Sum==add(M,N)==[[1,1],[1,2]]
    assert Product==mm(M,N)==[[0,1],[2,0]]
    assert numbers('12-general-sum-caution.svg')==flat(M)+flat(N)
    for value in map(F,[-2,-1,0,1,2,3]):
        assert det(shift(Sum,-value))==value**2-3*value+1
        assert det(shift(Product,-value))==value**2-2
    assert all(det(shift(Sum,-value)) for value in [0,1,2,3])
    assert all(det(shift(Product,-value)) for value in [-2,-1,1,2])
    Q=numeric('a-quarter-turn-has-no-real-eigenvectors')[0]
    assert Q==[[0,-1],[1,0]] and mm(transpose(Q),Q)==identity(2)
    assert trace(Q)==0 and det(Q)==1 and transpose(Q)==scale(Q,-1)
    assert numbers('13-quarter-turn.svg')==flat(Q)
    data=metadata('13-quarter-turn.svg','quarter-turn-geometry')
    u,v=data['input'],data['output'];assert u==[170,-60] and v==[-60,-170]
    arrows=[e for e in svg('13-quarter-turn.svg').findall('{*}line') if 'marker-end' in e.attrib]
    assert [vector(e) for e in arrows]==[u,v]
    assert all(endpoints(e)[:2]==data['origin'] for e in arrows)
    assert sum(a*b for a,b in zip(u,v))==0 and sum(a*a for a in u)==sum(a*a for a in v)
    assert v==[u[1],-u[0]]  # screen y points downward
    qminus=mats('complex-eigenvalues-and-eigenvectors')[0][0]
    assert qminus==[['-λ',-1],[1,'-λ']]
    for value in map(F,[-5,-1,0,1,3]):assert det(shift(Q,-value))==value**2+1>0
    # Gaussian rational pairs avoid floating-point approximations for complex eigenpairs.
    def z(value):
        if value=='i':return F(0),F(1)
        if value=='-i':return F(0),F(-1)
        return F(value),F(0)
    def zadd(a,b):return a[0]+b[0],a[1]+b[1]
    def zmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    xp,xm=mats('complex-eigenvalues-and-eigenvectors')[1]
    assert xp==[[1],['-i']] and xm==[[1],['i']]
    for value,vec in [('i',xp),('-i',xm)]:
        result=[]
        for row in Q:
            total=z(0)
            for a,x in zip(row,vec):total=zadd(total,zmul(z(a),z(x[0])))
            result.append(total)
        assert result==[zmul(z(value),z(x[0])) for x in vec]
        assert zadd(zmul(z(value),z(value)),z(1))==z(0)
    assert zadd(z('i'),z('-i'))==z(0) and zmul(z('i'),z('-i'))==z(1)
    assert [''.join(e.itertext()).replace('−','-') for e in svg('14-complex-eigenpairs.svg').findall('{*}text') if e.text in ('1','i','−i')]==['1','-i','1','i']
    assert 'every real ε ≠ 0' in sections['symmetry-and-skew-symmetry']
    assert '3 ± iε' in sections['symmetry-and-skew-symmetry']
    for eps in [F(1),F(1,1000),F(-1,7)]:
        T=add(scale(identity(2),3),scale(Q,eps))
        for value in [(F(3),eps),(F(3),-eps)]:
            # (3-lambda)^2+epsilon^2=0 exactly, while the imaginary part is nonzero.
            difference=zadd(z(3),(-value[0],-value[1]))
            assert zadd(zmul(difference,difference),z(eps**2))==z(0) and value[1]
        assert trace(T)==6 and det(T)==9+eps**2
    J=numeric('a-repeated-eigenvalue')[0]
    assert J==[[3,1],[0,3]] and trace(J)==6 and det(J)==9
    jshift=mats('a-repeated-eigenvalue')[1][0]
    assert jshift==[['3-λ',1],[0,'3-λ']]
    for value in map(F,[-2,0,1,3,4,5]):assert det(shift(J,-value))==(3-value)**2
    shiftedJ,eigenvector,scalarI=numeric('a-shortage-of-independent-eigenvectors')
    assert shiftedJ==shift(J,-3)==[[0,1],[0,0]] and eigenvector==[[1],[0]]
    assert eigenbasis(J,3)==[[1,0]] and rank(shiftedJ)==1
    assert scalarI==[[3,0],[0,3]] and eigenbasis(scalarI,3)==[[1,0],[0,1]]
    assert numbers('16-repeated-root.svg')==flat(J)
    assert numbers('17-defective-eigenspace.svg')==flat(J)+flat(scalarI)
    data=metadata('17-defective-eigenspace.svg','eigenspace-comparison')
    assert data==dict(matrices=[J,scalarI],eigenvalue=3,dimensions=[1,2])
    # The coefficient identity in size two and zero-eigenvalue criterion are independent checks.
    rng=random.Random(21)
    for _ in range(24):
        T=[[F(rng.randrange(-4,5)) for j in range(2)] for i in range(2)]
        for value in [F(-2),F(0),F(2,3)]:assert det(shift(T,-value))==value**2-trace(T)*value+det(T)
        assert (det(T)==0)==bool(eigenbasis(T,0))
    assert all(s in page for s in ['x ≠ 0','algebraic multiplicity','complex conjugates','arbitrarily small','defective','editorial'])
    assert "'21':'lecture-21-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-21-book.html"' in (ROOT/'lecture-20-book.html').read_text()
    assert 'href="lecture-20-book.html"' in page and 'href="lecture-22-book.html"' in page
    script=Path('/private/tmp/strang-lecture21-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 826 verbatim cues, 17 sections and SVGs with embedded references; exact eigenpairs, characteristic polynomials, eigenspaces, scalar shifts, sum/product counterexamples, Gaussian-rational complex arithmetic, rotation geometry, repeated-root dimensions, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
