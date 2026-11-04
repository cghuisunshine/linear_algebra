#!/usr/bin/env python3
"""Verify Lecture 22's diagonalizations, powers, and exact Fibonacci completion."""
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
FIGURES=ROOT/'book/lecture-22/figures'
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
    page=(ROOT/'lecture-22-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][21]
    raw=(ROOT/'sources/lecture-22.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==851 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-22/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-22-frames/timestamps.json').read_text())
    assert manifest['cueCount']==851 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-22-frames'/name).read_bytes()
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
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'{{*}}metadata[@id="{id}"]').text)
    symbolic_lambda=mats('read-as-column-by-column')[0][0]
    assert symbolic_lambda==[['λ₁',0,0],[0,'λ₂',0],[0,0,'λ₃']]
    A,S,L,num=numeric('the-diagonalization-factorization')
    assert A==[[3,1],[1,3]] and S==[[1,-1],[1,1]] and L==[[4,0],[0,2]] and num==[[1,1],[-1,1]]
    Sinv=scale(num,F(1,2))
    assert inverse(S)==Sinv and mm(S,Sinv)==identity(2)
    assert mm(A,S)==mm(S,L) and mm(Sinv,mm(A,S))==L and mm(S,mm(L,Sinv))==A
    assert numbers('03-diagonalization.svg')==flat(S)+flat(L)
    D=numeric('what-squaring-does-to-an-eigenpair')[0]
    assert D==[[1,0],[0,-1]] and power(D,2)==identity(2)
    assert metadata('04-squaring-eigenpairs.svg','squaring-example')==dict(matrix=D,square=identity(2))
    v=[[1],[1]]
    assert rank([[v[i][0],mm(D,v)[i][0]] for i in range(2)])==2
    assert mm(power(D,2),v)==v
    closed=mats('powers-cancel-the-inner-factors')[0][0]
    assert closed==[['4ᵏ+2ᵏ','4ᵏ-2ᵏ'],['4ᵏ-2ᵏ','4ᵏ+2ᵏ']]
    for k in [0,1,2,3,8,100]:
        evaluated=[[F(4**k+(2**k if '+' in cell else -2**k),2) for cell in row] for row in closed]
        assert evaluated==power(A,k)==mm(S,mm(power(L,k),Sinv))
    assert power(A,2)==[[10,6],[6,10]] and numbers('05-powers-of-a.svg')==flat(power(A,2))
    Bnum=numeric('when-powers-go-to-zero')[0]
    assert Bnum==A
    markup=re.findall(r'<math\b.*?</math>',sections['when-powers-go-to-zero'],re.S)[0]
    frac=ET.fromstring(markup).find('.//{*}mfrac')
    assert [''.join(e.itertext()) for e in frac]==['1','8']
    B=scale(Bnum,F(1,8));BL=scale(L,F(1,8))
    assert BL==[[F(1,2),0],[0,F(1,4)]] and mm(B,S)==mm(S,BL)
    for k in range(1,10):
        Bk=power(B,k)
        assert Bk==scale(power(A,k),F(1,8**k))
        assert max(sum(abs(v) for v in row) for row in Bk)==F(1,2**k)
    disk=metadata('06-decay-condition.svg','eigenvalue-disk')
    assert disk==dict(origin=[400,345],radius=145,realValues=['1/2','1/4','-2'])
    dots=svg('06-decay-condition.svg').findall('{*}circle')[1:]
    assert len(dots)==3
    for point,value in zip(dots,map(F,disk['realValues'])):
        assert F(point.attrib['cx'])==400+145*value and F(point.attrib['cy'])==345
        assert (abs(value)<1)==(abs(F(point.attrib['cx'])-400)<145)
    assert 'For diagonalizable A:' in sections['when-powers-go-to-zero']
    assert 'also characterizes decay for general finite square matrices' in sections['when-powers-go-to-zero']
    assert 'shortest nontrivial dependence' in sections['distinct-eigenvalues-are-enough']
    I3=[[1,0,0],[0,1,0],[0,0,1]]
    assert numbers('08-identity-with-repeats.svg')==flat(I3)
    J,N=numeric('a-defective-matrix-blocks-diagonalization')
    assert J==[[2,1],[0,2]] and N==shift(J,-2)==[[0,1],[0,0]]
    assert null_vectors(N)==[[1,0]] and rank(N)==1 and det2(shift(J,-2))==0
    duplicated=[[1,1],[0,0]]
    assert det2(duplicated)==0
    assert numbers('09-defective-example.svg')==flat(J)+flat(N)+flat(duplicated)
    coords=re.findall(r'<math\b.*?</math>',sections['expand-the-initial-vector'],re.S)[0]
    root=ET.fromstring(coords)
    assert ''.join(root.find('.//{*}munderover').itertext())=='∑i=1n'
    assert ''.join(root.find('.//{*}msubsup').itertext())=='λik'
    fibs=[0,1]
    for k in range(100):fibs.append(fibs[-1]+fibs[-2])
    assert metadata('12-fibonacci-sequence.svg','fibonacci-prefix')==fibs[:8]
    assert numbers('12-fibonacci-sequence.svg')==fibs[:8]
    state=mats('turn-the-recurrence-into-a-matrix')
    assert state[0]==[[['Fₖ₊₁'],['Fₖ']]]
    assert state[1][0]==[['Fₖ₊₂'],['Fₖ₊₁']] and state[1][2]==[['Fₖ₊₁'],['Fₖ']]
    FIB,FIB_again,u0=numeric('turn-the-recurrence-into-a-matrix')
    assert FIB==FIB_again==[[1,1],[1,0]] and u0==[[1],[0]]
    assert numbers('13-fibonacci-state.svg')==flat(FIB)+flat(u0)
    for k in range(101):
        assert mm(power(FIB,k),u0)==[[fibs[k+1]],[fibs[k]]]
    shifted=mats('the-fibonacci-eigenvalues')[0][0]
    assert shifted==[['1-λ',1],[1,'-λ']]
    assert det2(FIB)==-1 and FIB[0][0]+FIB[1][1]==1
    for value in map(F,[-2,-1,0,1,2,3]):assert det2(shift(FIB,-value))==value**2-value-1
    # Exact arithmetic in Q(sqrt(5)): pairs (a,b) denote a+b sqrt(5).
    def q(v):
        if isinstance(v,tuple):return v
        return F(v),F(0)
    def qa(a,b):a,b=q(a),q(b);return a[0]+b[0],a[1]+b[1]
    def qn(a):a=q(a);return -a[0],-a[1]
    def qs(a,b):return qa(a,qn(b))
    def qt(a,b):a,b=q(a),q(b);return a[0]*b[0]+5*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def qi(a):
        a=q(a);norm=a[0]**2-5*a[1]**2;assert norm
        return a[0]/norm,-a[1]/norm
    def qd(a,b):return qt(a,qi(b))
    def qp(a,k):
        out=q(1);a=q(a)
        while k:
            if k%2:out=qt(out,a)
            a=qt(a,a);k//=2
        return out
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
    r5=(F(0),F(1));phi=(F(1,2),F(1,2));psi=(F(1,2),F(-1,2))
    def qparse(e):
        tag=e.tag.split('}')[-1]
        if tag=='mn':return q(''.join(e.itertext()).replace('−','-'))
        if tag=='msqrt':assert ''.join(e.itertext())=='5';return r5
        if tag=='mfrac':return qd(qparse(e[0]),qparse(e[1]))
        if tag=='mrow':
            assert len(e)==3 and e[1].tag.endswith('mo')
            return qa(qparse(e[0]),qparse(e[2])) if e[1].text=='+' else qs(qparse(e[0]),qparse(e[2]))
        raise AssertionError(tag)
    root_markup=re.findall(r'<math\b.*?</math>',sections['the-fibonacci-eigenvalues'],re.S)[1]
    fracs=ET.fromstring(root_markup).findall('.//{*}mfrac')
    assert len(fracs)==2 and [qparse(f) for f in fracs]==[phi,psi]
    assert qa(phi,psi)==q(1) and qt(phi,psi)==q(-1) and qs(phi,psi)==r5
    assert all(qs(qs(qt(v,v),v),1)==q(0) for v in [phi,psi])
    native=mats('the-fibonacci-eigenvectors')
    assert native[0]==[FIB,[['λ'],[1]],[['λ+1'],['λ']],[['λ'],[1]]]
    assert native[1]==[[['φ'],[1]],[['ψ'],[1]]]
    assert native[2]==[[['φ','ψ'],[1,1]]] and native[3]==[[['φ',0],[0,'ψ']]]
    Sq=[[phi,psi],[q(1),q(1)]];Lq=[[phi,q(0)],[q(0),psi]]
    Sqinv=[[qi(r5),qd(qn(psi),r5)],[qd(-1,r5),qd(phi,r5)]]
    assert qm(FIB,Sq)==qm(Sq,Lq)
    assert qm(Sq,Sqinv)==[[q(v) for v in row] for row in identity(2)]
    assert qm(Sqinv,qm(FIB,Sq))==Lq
    assert qm(Sq,qm(Lq,Sqinv))==[[q(v) for v in row] for row in FIB]
    assert qa(qt(phi,psi),1)==q(0) and Sqinv!=transpose(Sq)
    assert F(4)<5<F(9)  # 2<sqrt5<3 ⇒ phi>1 and -1<psi<0.
    initial,cells=mats('complete-the-fibonacci-formula')[:2]
    assert initial==[u0,[['φ'],[1]],[['ψ'],[1]]]
    assert cells==[[['1/√5'],['-1/√5']]]
    coeff_markup=re.findall(r'<math\b.*?</math>',sections['complete-the-fibonacci-formula'],re.S)[1]
    cq=[[qparse(c.find('{*}mfrac'))] for c in ET.fromstring(coeff_markup).findall('.//{*}mtd')]
    assert cq==[[qi(r5)],[qd(-1,r5)]] and qm(Sq,cq)==[[q(1)],[q(0)]]
    binet_markup=re.findall(r'<math\b.*?</math>',sections['complete-the-fibonacci-formula'],re.S)[2]
    binet_frac=ET.fromstring(binet_markup).find('.//{*}mfrac')
    assert binet_frac[1].tag.endswith('msqrt') and ''.join(binet_frac[1].itertext())=='5'
    assert [''.join(e.itertext()) for e in binet_frac[0].findall('{*}msup')]==['φk','ψk']
    assert binet_frac[0][1].text=='−'
    for k in range(101):
        exact=qd(qs(qp(phi,k),qp(psi,k)),r5)
        assert exact==q(fibs[k])
        weighted=[[qt(qp(phi,k),cq[0][0])],[qt(qp(psi,k),cq[1][0])]]
        assert qm(Sq,weighted)==[[q(fibs[k+1])],[q(fibs[k])]]
    rendered=int(re.search(r'F₁₀₀ = (\d+)\.',sections['complete-the-fibonacci-formula']).group(1))
    assert rendered==fibs[100]==354224848179261915075
    data=metadata('17-fibonacci-completion.svg','fibonacci-completion')
    assert int(data['F100'])==rendered and data['initial']==flat(u0)
    assert data['coefficients']==['1/sqrt5','-1/sqrt5']
    assert numbers('17-fibonacci-completion.svg')==[rendered]
    assert all(s in page for s in ['independent eigenvectors','geometric multiplicity','additional eigendirections','second component','editorial','Q(√5)'])
    assert "'22':'lecture-22-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-22-book.html"' in (ROOT/'lecture-21-book.html').read_text()
    assert 'href="lecture-21-book.html"' in page and 'href="lecture-23-book.html"' in page
    script=Path('/private/tmp/strang-lecture22-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 851 verbatim cues, 17 sections and SVGs with embedded references; exact diagonalization, powers and decay example, repeated-root dimensions, Fibonacci state indexing, Q(sqrt5) eigenpairs and coefficients, Binet formula and F100, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
