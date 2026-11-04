#!/usr/bin/env python3
"""Verify Lecture 23's differential solutions, exponentials, stability, and plotted curves."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from itertools import permutations
import random
from math import exp, factorial
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]
FIGURES=ROOT/'book/lecture-23/figures'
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
    page=(ROOT/'lecture-23-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][22]
    raw=(ROOT/'sources/lecture-23.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==838 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-23/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-23-frames/timestamps.json').read_text())
    assert manifest['cueCount']==838 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-23-frames'/name).read_bytes()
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
    def scale(a,t):return [[v*t for v in row] for row in a]
    def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def shift(a,t):return [[F(v)+t*(i==j) for j,v in enumerate(row)] for i,row in enumerate(a)]
    def inverse(a):
        n=len(a);out,_=rref([list(row)+identity(n)[i] for i,row in enumerate(a)])
        assert [row[:n] for row in out]==identity(n)
        return [row[n:] for row in out]
    def power(a,k):
        out=identity(len(a))
        while k:
            if k%2:out=mm(out,a)
            a=mm(a,a);k//=2
        return out
    def det2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    def trace(a):return sum(a[i][i] for i in range(len(a)))
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'.//{{*}}metadata[@id="{id}"]').text)
    A,u0=numeric('a-constant-coefficient-system')
    assert A==[[-1,2],[1,-2]] and u0==[[1],[0]]
    assert mm(A,u0)==[[-1],[1]] and det2(A)==0 and trace(A)==-3
    assert numbers('01-initial-system.svg')==flat(A)
    symbolic=mats('zero-and-minus-three')[0][0]
    assert symbolic==[['-1-λ',2],[1,'-2-λ']]
    for lam in map(F,[-5,-3,-1,0,1,2]):assert det2(shift(A,-lam))==lam**2+3*lam
    x0,A3,xm=numeric('two-eigenvector-directions')
    assert x0==[[2],[1]] and xm==[[1],[-1]] and A3==shift(A,3)==[[2,2],[1,1]]
    assert mm(A,x0)==[[0],[0]] and mm(A,xm)==scale(xm,-3)
    assert null_vectors(A)==[[2,1]] and null_vectors(A3)==[[-1,1]]
    assert numbers('03-eigenvectors.svg')==flat(x0)+flat(xm)+flat(A3)
    general=mats('pure-exponential-solutions')[1]
    assert general==[x0,xm]
    initial,solution=mats('fit-the-initial-condition')
    assert initial==[x0,xm,u0] and solution==[x0,xm]
    steady=numeric('approaching-the-steady-state')[0]
    assert steady==[[F(2,3)],[F(1,3)]] and mm(A,steady)==[[0],[0]]
    left=[[1,1]]
    assert mm(left,A)==[[0,0]] and mm(left,u0)==[[1]]
    N=numeric('steady-states-and-growing-components')[0]
    assert N==[[0,1],[0,0]] and mm(N,N)==[[0,0],[0,0]]
    for t in map(F,[0,1,2,-1]):
        EN=add(identity(2),scale(N,t));du=N
        assert mm(N,EN)==du and mm(EN,[[0],[1]])==[[t],[1]]
    counter=numeric('the-two-by-two-stability-test')[0]
    assert counter==[[-2,0],[0,1]] and trace(counter)==-1 and det2(counter)==-2
    assert numbers('09-trace-determinant-test.svg')==flat(counter)
    s,clabels,u0again=mats('coefficients-are-eigenvector-coordinates')[0]
    num=numeric('coefficients-are-eigenvector-coordinates')[2]
    coeff=numeric('coefficients-are-eigenvector-coordinates')[3]
    assert s==[[2,1],[1,-1]] and clabels==[['c₁'],['c₂']] and u0again==u0
    assert num==[[1,1],[1,-2]] and coeff==[[F(1,3)],[F(1,3)]]
    sinv=scale(num,F(1,3));L=[[0,0],[0,-3]]
    assert sinv==inverse(s) and mm(s,coeff)==u0 and mm(sinv,u0)==coeff
    assert mm(A,s)==mm(s,L) and mm(sinv,mm(A,s))==L
    assert numbers('10-initial-coordinates.svg')==flat(s)+flat(num)
    for z in [F(0),F(1,4),F(1,2),F(1),F(2)]:
        u=add(scale(x0,coeff[0][0]),scale(xm,coeff[1][0]*z))
        expected=[[(2+z)/3],[(1-z)/3]]
        derivative=scale(xm,-3*z*coeff[1][0])
        assert u==expected and mm(A,u)==derivative and mm(left,u)==[[1]]
    assert 'Re λᵢ &lt; 0' in sections['decay-requires-negative-real-parts']
    # A damped real rotation realizes the lecture's -3±6i example.
    damped=[[-3,-6],[6,-3]]
    assert trace(damped)==-6 and det2(damped)==45
    for lam in map(F,[-4,-3,-1,0,2]):assert det2(shift(damped,-lam))==(lam+3)**2+36
    assert all(s in sections['the-two-by-two-stability-test'] for s in ['tr A &lt; 0','det A &gt; 0','α² + β²'])
    series_markup=re.findall(r'<math\b.*?</math>',sections['define-the-matrix-exponential-by-a-series'],re.S)[0]
    root=ET.fromstring(series_markup)
    assert ''.join(root.find('.//{*}munderover').itertext())=='∑k=0∞'
    frac=root.find('.//{*}mfrac')
    assert ''.join(frac[0].itertext())=='(At)k' and ''.join(frac[1].itertext())=='k!'
    assert 'I + At + A²t²/2! + A³t³/3!' in sections['define-the-matrix-exponential-by-a-series']
    assert 'not the scalar exponential applied separately to each entry' in sections['define-the-matrix-exponential-by-a-series']
    # Factorial coefficient recurrence gives E'(t)=AE(t), with constant term I.
    terms=[scale(power(A,k),F(1,factorial(k))) for k in range(10)]
    assert terms[0]==identity(2)
    for k in range(9):assert scale(terms[k+1],k+1)==mm(A,terms[k])
    # Neumann series: the inverse can exist even outside the convergence region.
    assert mm(A,A)==scale(A,-3)
    for t in [F(0),F(1,12),F(-1,6),F(1,4),F(1)]:
        G=add(identity(2),scale(A,t/(1+3*t)))
        assert G==inverse(shift(scale(A,-t),1))
        for n in [1,3,8]:
            partial=identity(2)
            for k in range(1,n+1):partial=add(partial,scale(power(A,k),t**k))
            remainder=scale(A,t*(-3*t)**n/(1+3*t))
            assert add(partial,remainder)==G
    assert inverse(scale(identity(2),-1))==scale(identity(2),-1)
    assert '|μ| &lt; 1' in sections['the-geometric-series-has-a-restriction']
    cells=mats('the-diagonal-exponential-and-the-example')[1][0]
    assert cells==[['2+z','2-2z'],['1-z','1+2z']]
    # Parse the literal linear coefficients in the rendered symbolic matrix.
    linear={'2+z':(2,1),'2-2z':(2,-2),'1-z':(1,-1),'1+2z':(1,2)}
    C0=[[F(linear[cell][0],3) for cell in row] for row in cells]
    C1=[[F(linear[cell][1],3) for cell in row] for row in cells]
    assert C0==[[F(2,3),F(2,3)],[F(1,3),F(1,3)]]
    assert C1==[[F(1,3),F(-2,3)],[F(-1,3),F(2,3)]]
    assert add(C0,C1)==identity(2) and mm(A,C0)==[[0,0],[0,0]] and mm(A,C1)==scale(C1,-3)
    assert mm(C0,C0)==C0 and mm(C1,C1)==C1 and mm(C0,C1)==mm(C1,C0)==[[0,0],[0,0]]
    assert mm(C0,u0)==steady
    for z in [F(0),F(1),F(1,3),F(2)]:
        E=add(C0,scale(C1,z))
        assert E==mm(s,mm([[1,0],[0,z]],sinv))
        assert mm(left,E)==left and mm(E,u0)==[[(2+z)/3],[(1-z)/3]]
        assert scale(C1,-3*z)==mm(A,E)
        for w in [F(0),F(1),F(2,5)]:assert mm(E,add(C0,scale(C1,w)))==add(C0,scale(C1,z*w))
    # Independent Taylor evaluation, using rational partial sums, agrees with the analytic form.
    for t in [F(0),F(1,10),F(1,2),F(1)]:
        partial=identity(2)
        for k in range(1,65):partial=add(partial,scale(power(A,k),t**k/F(factorial(k))))
        expected=add(C0,scale(C1,exp(-3*float(t))))
        assert max(abs(float(x)-y) for r,sr in zip(partial,expected) for x,y in zip(r,sr))<1e-12
    # Verify both Matplotlib curve paths in the actual SVG, not just their metadata.
    data=metadata('06-solution-flow.svg','solution-data')
    assert data==dict(initial=[1,0],steady=['2/3','1/3'],transient=['1/3','-1/3'],rate=-3,tRange=[0,2],yRange=[0,1.05],samples=401)
    chart=svg('06-solution-flow.svg');clip=chart.find('.//{*}clipPath/{*}rect')
    leftx,topy,width,height=[float(clip.attrib[k]) for k in ['x','y','width','height']]
    for gid,index in [('component-first',0),('component-second',1),('steady-first',0),('steady-second',1)]:
        path=chart.find(f'.//{{*}}g[@id="{gid}"]/{{*}}path').attrib['d']
        nums=list(map(float,re.findall(r'-?\d+(?:\.\d+)?(?:e[-+]?\d+)?',path)))
        assert len(nums)%2==0 and len(nums)>=4
        if gid.startswith('component'):assert len(nums)==2*data['samples']
        for px,py in zip(nums[::2],nums[1::2]):
            t=2*(px-leftx)/width;y=1.05*(1-(py-topy)/height)
            value=float(F(data['steady'][index]))
            if gid.startswith('component'):value+=float(F(data['transient'][index]))*exp(-3*t)
            assert abs(y-value)<1e-7
    regions=metadata('16-stability-regions.svg','stability-regions')
    assert regions==dict(origins=[[220,340],[590,340]],scale=65,realSamples=['-2','1/2'],inside=[[True,False],[False,True]])
    dots=svg('16-stability-regions.svg').findall('{*}circle')
    points=[e for e in dots if e.attrib.get('r')=='5']
    assert len(points)==4
    for i,(ox,oy) in enumerate(regions['origins']):
        for j,value in enumerate(map(F,regions['realSamples'])):
            e=points[2*i+j]
            assert F(e.attrib['cx'])==ox+65*value and F(e.attrib['cy'])==oy
            expected_inside=value<0 if i==0 else abs(value)<1
            assert regions['inside'][i][j]==expected_inside
            assert e.attrib['fill']==('#315e4d' if expected_inside else '#b27b2d')
    state,derivative=mats('reduce-a-second-order-equation')[0]
    companion=mats('reduce-a-second-order-equation')[1][0]
    assert state==[['y′'],['y']] and derivative==[['y″'],['y′']]
    assert companion==[['-b','-k'],[1,0]]
    for b,k in [(F(3),F(2)),(F(0),F(1)),(F(-1),F(2)),(F(2),F(0)),(F(1,2),F(3,4))]:
        T=[[-b,-k],[1,0]]
        assert trace(T)==-b and det2(T)==k
        for lam in [F(-2),F(0),F(3,2)]:assert det2(shift(T,-lam))==lam**2+b*lam+k
        assert (trace(T)<0 and det2(T)>0)==(b>0 and k>0)
    assert 'e<sup>λt</sup>' in sections['pure-exponential-solutions']
    assert 'e<sup>At</sup>' in sections['diagonalization-inside-the-series']
    assert all(s in page for s in ['conserved total','magnitude','every square A','steady state','editorial'])
    assert "'23':'lecture-23-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-23-book.html"' in (ROOT/'lecture-22-book.html').read_text()
    assert 'href="lecture-22-book.html"' in page and 'href="lecture-24-book.html"' in page
    script=Path('/private/tmp/strang-lecture23-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 838 verbatim cues, 17 sections and SVGs with source references; exact eigenpairs, coefficients, ODE and conservation identities, full exponential and series, zero-root and stability cases, analytic Matplotlib paths, second-order conversion, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
