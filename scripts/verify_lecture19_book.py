#!/usr/bin/env python3
"""Verify Lecture 19's permutation products, signed cofactors, and determinant recurrence."""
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
FIGURES=ROOT/'book/lecture-19/figures'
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
    page=(ROOT/'lecture-19-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][18]
    raw=(ROOT/'sources/lecture-19.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==949 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-19/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-19-frames/timestamps.json').read_text())
    assert manifest['cueCount']==949 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-19-frames'/name).read_bytes()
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
    def inversion(order):return sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order)))
    def terms(a):
        for order in permutations(range(len(a))):
            value=F((-1)**inversion(order))
            for i,j in enumerate(order):value*=a[i][j]
            yield order,value
    def det(a):
        a=[list(map(F,row)) for row in a];n=len(a);result=F(1)
        for j in range(n):
            pivot=next((i for i in range(j,n) if a[i][j]),None)
            if pivot is None:return F(0)
            if pivot!=j:a[j],a[pivot]=a[pivot],a[j];result=-result
            d=a[j][j];result*=d
            for i in range(j+1,n):
                factor=a[i][j]/d
                a[i]=[x-factor*y for x,y in zip(a[i],a[j])]
        return result
    def minor(a,i,j):return [[v for col,v in enumerate(row) if col!=j] for r,row in enumerate(a) if r!=i]
    def cofactor(a,i,j):return (-1)**(i+j)*det(minor(a,i,j))
    def tridiagonal(n):return [[int(abs(i-j)<=1) for j in range(n)] for i in range(n)]
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'{{*}}metadata[@id="{id}"]').text)
    def text_nodes(name):return [e.text for e in svg(name).findall('{*}text')]
    # Check all of the actual sparse symbolic matrices used for the two-row splits.
    groups=mats('split-the-two-by-two')
    assert groups==[
        [[['a','b'],['c','d']],[['a',0],['c','d']],[[0,'b'],['c','d']]],
        [[['a',0],['c','d']],[['a',0],['c',0]],[['a',0],[0,'d']]],
        [[[0,'b'],['c','d']],[[0,'b'],['c',0]],[[0,'b'],[0,'d']]]]
    rng=random.Random(19)
    for _ in range(20):
        vals={s:F(rng.randrange(-4,5)) for s in 'abcd'}
        def evaluate(a):return [[vals.get(v,v) if isinstance(v,str) else v for v in row] for row in a]
        for original,left,right in groups:assert det(evaluate(original))==det(evaluate(left))+det(evaluate(right))
        A=evaluate(groups[0][0]);assert det(A)==vals['a']*vals['d']-vals['b']*vals['c']
    assert numeric('split-the-two-by-two')==[]
    assert numbers('02-two-by-two-splitting.svg')==[0,0,0,0,0,0,0,0]
    assert '27 = 3³' in sections['many-pieces-few-survivors']
    patterns=metadata('04-permutation-patterns.svg','selection-patterns')
    assert patterns==[[1,2,3],[1,3,2]]
    # The highlighted grid positions match the selected columns, not just the metadata.
    rects=svg('04-permutation-patterns.svg').findall('{*}rect')[1:]
    assert len(rects)==6
    for k,(origin,order) in enumerate(zip([65,445],patterns)):
        for i,col in enumerate(order):
            r=rects[k*3+i]
            assert float(r.attrib['x'])==origin+7+(col-1)*90 and float(r.attrib['y'])==185+i*41
    signed=metadata('05-six-terms.svg','signed-permutations')
    assert [p for p,s in signed]==[list(p) for p in permutations([1,2,3])]
    for order,sign in signed:
        assert sign==(-1)**inversion(order)
        rendered=(('+' if sign>0 else '−')+' '+' '.join('a'+str(i)+str(j) for i,j in enumerate(order,1))).translate(str.maketrans('123','₁₂₃'))
        assert rendered in text_nodes('05-six-terms.svg')
    equation=re.findall(r'<div class="equation plain-equation">(.*?)</div>',sections['the-six-term-formula'],re.S)[0]
    assert equation=='det A = a₁₁a₂₂a₃₃ − a₁₁a₂₃a₃₂<br>− a₁₂a₂₁a₃₃ + a₁₂a₂₃a₃₁<br>+ a₁₃a₂₁a₃₂ − a₁₃a₂₂a₃₁.'
    reverse=numeric('the-six-term-formula')[0]
    assert reverse==[[0,0,0,1],[0,0,1,0],[0,1,0,0],[1,0,0,0]] and det(reverse)==1
    assert inversion([4,3,2,1])==6
    general=sections['the-permutation-formula']
    root=ET.fromstring(re.findall(r'<math\b.*?</math>',general,re.S)[0])
    assert ''.join(root.find('.//{*}munder').itertext())=='∑σ∈Sn'
    assert ''.join(root.find('.//{*}munderover').itertext())=='∏i=1n'
    assert ''.join(root.findall('.//{*}msub')[-1].itertext())=='aiσ(i)'
    assert 'For n ≥ 2' in general
    for n in range(1,7):
        orders=list(permutations(range(n)))
        assert len(orders)==__import__('math').factorial(n)
        if n>=2:assert sum(inversion(p)%2==0 for p in orders)==len(orders)//2
        nonzero=[p for p,v in terms(identity(n)) if v]
        assert nonzero==[tuple(range(n))]
    A=numeric('a-sparse-four-by-four')[0]
    assert A==[[0,0,1,1],[0,1,1,0],[1,1,0,0],[1,0,0,1]]
    surviving={tuple(i+1 for i in order):v for order,v in terms(A) if v}
    assert surviving=={(3,2,1,4):F(-1),(4,3,2,1):F(1)} and det(A)==0
    assert metadata('07-sparse-example.svg','nonzero-patterns')==[[4,3,2,1],[3,2,1,4]]
    assert numbers('07-sparse-example.svg')==flat(A)
    actual_rects=svg('07-sparse-example.svg').findall('{*}rect')[1:]
    for k,order in enumerate([[4,3,2,1],[3,2,1,4]]):
        for i,col in enumerate(order):
            r=actual_rects[4*k+i];assert float(r.attrib['x'])==240+7+(col-1)*75 and float(r.attrib['y'])==130+i*41
    x,zero=numeric('see-the-dependence-directly')
    assert x==[[1],[-1],[1],[-1]] and zero==[[0]]*4
    assert mm(A,x)==mm(transpose(A),x)==zero
    assert [a+c for a,c in zip(A[0],A[2])]==[b+d for b,d in zip(A[1],A[3])]==[1]*4
    assert rank(A)==3 and det([row[:3] for row in A[:3]])==-1
    C11=mats('group-terms-by-the-first-row')[0][0]
    C12=mats('the-cofactor-includes-its-sign')[0][0]
    assert C11==[['a₂₂','a₂₃'],['a₃₂','a₃₃']] and C12==[['a₂₁','a₂₃'],['a₃₁','a₃₃']]
    signed_markup=re.findall(r'<math\b.*?</math>',sections['the-cofactor-includes-its-sign'],re.S)[0]
    assert '>−</mo><mrow><mo fence="true" stretchy="true">|' in signed_markup
    signs=metadata('11-cofactor-checkerboard.svg','checkerboard-signs')
    assert signs==[[(-1)**(i+j) for j in range(3)] for i in range(3)]
    assert [s for s in text_nodes('11-cofactor-checkerboard.svg') if s in ('+','−')]==['+' if v==1 else '−' for row in signs for v in row]
    # Check the actual fixed-index row and column formulas in native MathML.
    expansions=re.findall(r'<math\b.*?</math>',sections['expand-along-any-row-or-column'],re.S)
    assert len(expansions)==2
    for markup,index in zip(expansions,['j','i']):
        root=ET.fromstring(markup);summation=root.find('.//{*}munderover')
        assert ''.join(summation.itertext())=='∑'+index+'=1n'
        assert [''.join(e.itertext()) for e in root.findall('.//{*}msub')]==['aij','Cij']
    # Independent exact elimination checks the permutation and every cofactor expansion.
    for n in range(1,6):
        for _ in range(8):
            M=[[F(rng.randrange(-3,4)) for j in range(n)] for i in range(n)]
            D=det(M);assert sum(v for p,v in terms(M))==D
            for i in range(n):assert sum(M[i][j]*cofactor(M,i,j) for j in range(n))==D
            for j in range(n):assert sum(M[i][j]*cofactor(M,i,j) for i in range(n))==D
            if n==3:
                a=M
                grouped=a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])+a[0][1]*(-a[1][0]*a[2][2]+a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
                assert grouped==D
                # The cofactor checkerboard is a multiplier, not the cofactor's final sign.
                assert cofactor(M,0,1)==-det(minor(M,0,1))
    T4,T1,T2,T3=numeric('the-tridiagonal-family')
    assert [T1,T2,T3,T4]==[tridiagonal(n) for n in range(1,5)]
    assert [det(T) for T in [T1,T2,T3,T4]]==[1,0,-1,-1]
    assert numbers('14-tridiagonal-family.svg')==flat(T4)
    original,changed,smaller=numeric('make-a-sparse-row-before-expanding')
    assert original==T3 and changed==[[1,1,0],[1,0,0],[0,1,1]] and smaller==[[1,0],[1,1]]
    assert changed[1]==[a-b for a,b in zip(original[1],original[2])]
    assert changed[0]==original[0] and changed[2]==original[2]
    assert det(original)==det(changed)==-1 and det(smaller)==1 and cofactor(changed,1,0)==-1
    assert numbers('15-sparse-row-expansion.svg')==flat(original)+flat(changed)+flat(smaller)
    B12=numeric('derive-the-tridiagonal-recurrence')[0]
    assert B12==minor(T4,0,1)==[[1,1,0],[0,1,1],[0,1,1]]
    assert minor(B12,0,0)==T2 and det(B12)==det(T2)==0
    assert numbers('16-tridiagonal-recurrence.svg')==flat(B12)
    recurrence_math=re.findall(r'<math\b.*?</math>',sections['derive-the-tridiagonal-recurrence'],re.S)[1]
    assert ''.join(ET.fromstring(recurrence_math).itertext())=='Dn=Dn−1−Dn−2,n≥3'
    sequence=[det(tridiagonal(n)) for n in range(1,73)]
    assert sequence[:12]==[1,0,-1,-1,0,1,1,0,-1,-1,0,1]
    for n in range(3,73):assert sequence[n-1]==sequence[n-2]-sequence[n-3]
    for n in range(1,67):
        assert sequence[n+2]==-sequence[n-1] and sequence[n+5]==sequence[n-1]
    assert sequence[60]==1
    assert all((v==0)==(n%3==2) for n,v in enumerate(sequence,1))
    for n in range(3,12):
        T=tridiagonal(n)
        assert det(minor(T,0,0))==det(tridiagonal(n-1))
        B=minor(T,0,1)
        assert [row[0] for row in B]==[1]+[0]*(n-2)
        assert minor(B,0,0)==tridiagonal(n-2)
        assert cofactor(T,0,1)==-det(tridiagonal(n-2))
    assert metadata('17-period-six.svg','determinant-sequence')==sequence[:12]
    assert numbers('17-period-six.svg')==sequence[:12]
    assert all(s in page for s in ['period six','permutation patterns','signed minor','local positions','editorial','n ≥ 2'])
    assert "'19':'lecture-19-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-19-book.html"' in (ROOT/'lecture-18-book.html').read_text()
    assert 'href="lecture-18-book.html"' in page and 'href="lecture-20-book.html"' in page
    script=Path('/private/tmp/strang-lecture19-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 949 verbatim cues, 17 sections and SVG figures with embedded references; exact permutation products and patterns, sparse matrix and nullspaces, signed cofactors, row/column expansions, tridiagonal recurrence and period six, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
