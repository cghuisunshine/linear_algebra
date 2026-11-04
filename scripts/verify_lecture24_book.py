#!/usr/bin/env python3
"""Verify Lecture 24's Markov powers, stationary vectors, and Fourier projections."""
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
FIGURES=ROOT/'book/lecture-24/figures'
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
    page=(ROOT/'lecture-24-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][23]
    raw=(ROOT/'sources/lecture-24.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==872 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-24/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-24-frames/timestamps.json').read_text())
    assert manifest['cueCount']==872 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-24-frames'/name).read_bytes()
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
    def power(a,k):
        out=identity(len(a))
        while k:
            if k%2:out=mm(out,a)
            a=mm(a,a);k//=2
        return out
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:\.\d+|/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'.//{{*}}metadata[@id="{id}"]').text)
    def markov(a):return all(v>=0 for v in flat(a)) and all(sum(row[j] for row in a)==1 for j in range(len(a)))
    A=numeric('nonnegative-columns-sum-to-one')[0]
    assert A==[[F(1,10),F(1,100),F(3,10)],[F(1,5),F(99,100),F(3,10)],[F(7,10),0,F(2,5)]]
    assert markov(A) and numbers('01-markov-definition.svg')==flat(A)
    left=[[1,1,1]]
    assert mm(left,A)==left and all(v>0 for v in flat(power(A,2)))
    for k in range(9):assert markov(power(A,k)) and mm(left,power(A,k))==left
    # The printed shifted matrix must exhibit the claimed row dependence.
    shifted=numeric('the-left-nullspace-proves-one')[0]
    assert shifted==shift(A,-1) and rank(shifted)==2 and mm(left,shifted)==[[0,0,0]]
    assert numbers('04-left-nullspace.svg')==flat(shifted)+[0,0,0]
    raw,pi=numeric('normalize-the-three-state-equilibrium')
    assert raw==[[F(3,5)],[33],[F(7,10)]] and pi==[[F(6,343)],[F(330,343)],[F(7,343)]]
    assert mm(A,raw)==raw and mm(A,pi)==pi and mm(left,pi)==[[1]]
    assert sum(flat(raw))==F(343,10) and scale(raw,F(10,343))==pi
    assert null_vectors(shifted)==[[F(6,7),F(330,7),1]]
    assert numbers('06-three-state-stationary.svg')==flat(raw)
    # Transpose has the same characteristic determinant at independent test shifts.
    def determinant(a):
        total=F(0)
        for pmt in permutations(range(len(a))):
            sign=(-1)**sum(pmt[i]>pmt[j] for i in range(len(a)) for j in range(i+1,len(a)))
            term=F(sign)
            for i,j in enumerate(pmt):term*=a[i][j]
            total+=term
        return total
    for lam in [F(-2),F(-1,2),F(0),F(1),F(3,2)]:
        assert determinant(shift(A,-lam))==determinant(shift(transpose(A),-lam))
    assert mm(transpose(A),transpose(left))==transpose(left)
    assert mm(A,transpose(left))!=transpose(left)
    P=numeric('when-the-transient-disappears')[0]
    assert P==[[0,1],[1,0]] and markov(P) and power(P,2)==identity(2)
    assert mm(P,[[1],[-1]])==[[-1],[1]]
    assert all(s in sections['when-the-transient-disappears'] for s in ['some power','strictly positive','does not require diagonalizability','identity matrix'])
    B=numeric('migration-columns-mean-origins')[0]
    assert B==[[F(9,10),F(1,5)],[F(1,10),F(4,5)]] and markov(B)
    assert numbers('07-migration-model.svg')==flat(B)
    u0,u1=numeric('a-thousand-people-remain-a-thousand')
    assert u0==[[0],[1000]] and u1==mm(B,u0)==[[200],[800]]
    u2=mm(B,u1);assert u2==[[340],[660]]
    assert numbers('08-first-steps.svg')==[0,0,1000,1,200,800,2,340,660]
    bm1,x,bm7,y=numeric('migration-eigenpairs')
    assert bm1==shift(B,-1) and bm7==shift(B,F(-7,10))
    assert x==[[2],[1]] and y==[[-1],[1]] and mm(B,x)==x and mm(B,y)==scale(y,F(7,10))
    assert numbers('09-migration-eigenpairs.svg')==flat(x)+flat(y)
    assert sum(flat(x))==3 and sum(flat(y))==0
    assert determinant(B)==F(7,10) and sum(B[i][i] for i in range(2))==F(17,10)
    general=mats('the-complete-migration-solution')[0]
    assert general==[x,y]
    cells=mats('the-complete-migration-solution')[1][0]
    assert cells==[['2+r','2-2r'],['1-r','1+2r']]
    linear={'2+r':(2,1),'2-2r':(2,-2),'1-r':(1,-1),'1+2r':(1,2)}
    C0=[[F(linear[cell][0],3) for cell in row] for row in cells]
    C1=[[F(linear[cell][1],3) for cell in row] for row in cells]
    assert add(C0,C1)==identity(2) and mm(C0,C0)==C0 and mm(C1,C1)==C1
    assert mm(C0,C1)==[[0,0],[0,0]] and mm(C1,C0)==[[0,0],[0,0]]
    assert mm(B,C0)==C0 and mm(B,C1)==scale(C1,F(7,10))
    assert mm(C0,u0)==[[F(2000,3)],[F(1000,3)]]
    assert mm(C1,u0)==[[F(-2000,3)],[F(2000,3)]]
    for k in list(range(25))+[50,100]:
        r=F(7,10)**k
        Ak=add(C0,scale(C1,r));assert Ak==power(B,k) and markov(Ak)
        state=mm(Ak,u0)
        assert state==[[F(2000,3)*(1-r)],[F(1000,3)+F(2000,3)*r]]
        assert sum(flat(state))==1000
        assert mm(B,state)==mm(power(B,k+1),u0)
    assert abs(float(F(7,10)**100)/3.23e-16-1)<.002
    assert all(s in sections['the-complete-migration-solution'] for s in ['2c₁ − c₂ = 0','c₁ = 1000/3','c₂ = 2000/3','Cₖ = (2000/3)[1 − (0.7)ᵏ]','Mₖ = 1000/3 + (2000/3)(0.7)ᵏ'])
    row=numeric('row-vector-conventions')[0]
    assert row==transpose(B) and mm([[F(2,3),F(1,3)]],row)==[[F(2,3),F(1,3)]]
    assert numbers('11-row-column-conventions.svg')==flat(B)+flat(row)
    assert mm(transpose(u0),row)==transpose(u1)
    q,v,coordinates=numeric('q-transpose-gives-the-coordinates')
    assert q==[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]] and v==[[5],[0]] and coordinates==[[3],[-4]]
    assert mm(transpose(q),q)==identity(2) and mm(q,transpose(q))==identity(2)
    assert mm(transpose(q),v)==coordinates and mm(q,coordinates)==v
    geom=metadata('13-q-transpose-coordinates.svg','coordinate-geometry')
    assert geom==dict(origin=[180,405],scale=70,projection=['9/5','12/5'],endpoint=[5,0],q1=['3/5','4/5'],q2=['-4/5','3/5'],coordinates=[3,-4])
    q1=[[q[i][0]] for i in range(2)];q2=[[q[i][1]] for i in range(2)]
    assert scale(q1,3)==[[F(t)] for t in geom['projection']]
    assert add(scale(q1,3),scale(q2,-4))==v
    def point(a):return [F(geom['origin'][0])+70*a[0][0],F(geom['origin'][1])-70*a[1][0]]
    lines=svg('13-q-transpose-coordinates.svg').findall('{*}line')
    arrows=[e for e in lines if e.attrib.get('stroke-width')=='3']
    assert len(arrows)==3
    expected=[([180,405],point(scale(q1,3))),([180,405],point(v)),(point(scale(q1,3)),point(v))]
    for e,(a,b) in zip(arrows,expected):
        assert [F(e.attrib[k]) for k in ['x1','y1','x2','y2']]==a+b
    # Check literal Fourier formulas in MathML, including denominators and limits.
    fourier=sections['fourier-coefficients-are-projections']
    formulas=[ET.fromstring(s) for s in re.findall(r'<math\b.*?</math>',fourier,re.S)]
    assert len(formulas)==4
    for e in formulas:
        integral=e.find('.//{*}msubsup');assert integral is not None
        assert [''.join(t.itertext()) for t in integral]==['∫','0','2π']
    for e,coefficient,denominator,function in zip(formulas[1:],['an','bn','a0'],['π','π','2π'],['cos(nx)','sin(nx)','']):
        literal=''.join(e.itertext());assert literal.startswith(coefficient+'=1'+denominator)
        frac=e.find('.//{*}mfrac');assert [''.join(t.itertext()) for t in frac]==['1',denominator]
        assert function in literal and 'f(x)' in literal
    assert 'a₀ + a₁ cos x' in sections['functions-as-vectors']
    assert 'mean square (L²)' in sections['functions-as-vectors'] and 'pointwise equality' in sections['functions-as-vectors']
    # Exact exponential-frequency algebra: integrate each finite product by retaining
    # its zero frequency. Values returned below are integrals divided by pi.
    def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
    def harmonic(kind,n=0):
        if kind=='constant':return {0:(F(1),F(0))}
        if kind=='cos':return {n:(F(1,2),F(0)),-n:(F(1,2),F(0))}
        return {n:(F(0),F(-1,2)),-n:(F(0),F(1,2))}
    def inner_pi(a,b):
        zero=(F(0),F(0))
        for k,v in a.items():zero=cadd(zero,cmul(v,b.get(-k,(0,0))))
        assert zero[1]==0
        return 2*zero[0]
    basis=[harmonic('constant')]+[harmonic(kind,n) for n in range(1,7) for kind in ['cos','sin']]
    for i,a in enumerate(basis):
        for j,b in enumerate(basis):assert inner_pi(a,b)==(2 if i==j==0 else 1 if i==j else 0)
    entries=[e.text for e in svg('16-fourier-gram-matrix.svg').findall('{*}text')][2:27]
    expected_gram=[['2π' if i==j==0 else 'π' if i==j else '0' for j in range(5)] for i in range(5)]
    assert entries==flat(expected_gram)
    for i in range(5):
        for j in range(5):assert inner_pi(basis[i],basis[j])=={'0':0,'π':1,'2π':2}[expected_gram[i][j]]
    f={}
    for h,amount in [(harmonic('constant'),2),(harmonic('cos',1),3),(harmonic('sin',2),-2)]:
        for k,vv in h.items():f[k]=cadd(f.get(k,(0,0)),(amount*vv[0],amount*vv[1]))
    assert inner_pi(f,basis[0])/2==2
    for n in range(1,7):
        assert inner_pi(f,harmonic('cos',n))==(3 if n==1 else 0)
        assert inner_pi(f,harmonic('sin',n))==(-2 if n==2 else 0)
    # The rendered Matplotlib paths must carry the actual discrete solution values.
    data=metadata('10-migration-solution.svg','migration-data')
    assert data==dict(initial=[0,1000],steady=['2000/3','1000/3'],transient=['-2000/3','2000/3'],ratio='7/10',kRange=[0,20],yRange=[0,1050],samples=21)
    chart=svg('10-migration-solution.svg')
    for gid,index in [('component-first',0),('component-second',1),('steady-first',0),('steady-second',1)]:
        group=chart.find(f'.//{{*}}g[@id="{gid}"]');assert group is not None
        path=group.find('{*}path');assert path is not None
        coords=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',path.attrib['d'])))
        assert len(coords)==(42 if gid.startswith('component') else 4)
        clip=path.attrib['clip-path'].split('#')[1].split(')')[0]
        rect=chart.find(f'.//{{*}}clipPath[@id="{clip}"]/{{*}}rect')
        ox,oy,w,h=[float(rect.attrib[k]) for k in ['x','y','width','height']]
        for j,(px,py) in enumerate(zip(coords[::2],coords[1::2])):
            k=(px-ox)/w*20;value=(oy+h-py)/h*1050
            expected=float(F(data['steady'][index]))
            if gid.startswith('component'):
                assert abs(k-j)<1e-6
                expected+=float(F(data['transient'][index]))*.7**j
            assert abs(value-expected)<1e-5
    assert "'24':'lecture-24-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-24-book.html"' in (ROOT/'lecture-23-book.html').read_text()
    assert 'href="lecture-23-book.html"' in page and 'index.html#lecture-24b' in page and 'href="lecture-25-book.html"' in page
    script=Path('/private/tmp/strang-lecture24-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 872 verbatim cues, 17 sections and SVGs with source references; exact stationary vectors, Markov powers, migration coefficients and chart paths, orthogonal coordinates and geometry, Fourier integrals, norms and coefficients, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
