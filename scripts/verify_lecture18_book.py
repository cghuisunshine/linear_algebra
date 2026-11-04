#!/usr/bin/env python3
"""Verify Lecture 18's determinant rules, numerical examples, proofs, and sources."""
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
FIGURES=ROOT/'book/lecture-18/figures'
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
    page=(ROOT/'lecture-18-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][17]
    raw=(ROOT/'sources/lecture-18.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==733 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-18/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-18-frames/timestamps.json').read_text())
    assert manifest['cueCount']==733 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-18-frames'/name).read_bytes()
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
    def inversion(order):return sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order)))
    def det(a):
        n=len(a);assert all(len(row)==n for row in a)
        total=F(0)
        for order in permutations(range(n)):
            term=F((-1)**inversion(order))
            for i,j in enumerate(order):term*=a[i][j]
            total+=term
        return total
    def det_by_elimination(a):
        a=[list(map(F,row)) for row in a];n=len(a);sign=1
        for k in range(n):
            pivot=next((i for i in range(k,n) if a[i][k]),None)
            if pivot is None:return F(0)
            if pivot!=k:a[k],a[pivot]=a[pivot],a[k];sign=-sign
            for i in range(k+1,n):
                factor=a[i][k]/a[k][k]
                a[i]=[x-factor*y for x,y in zip(a[i],a[k])]
        result=F(sign)
        for i in range(n):result*=a[i][i]
        return result
    def inverse(a):
        n=len(a);out,_=rref([list(row)+identity(n)[i] for i,row in enumerate(a)])
        assert [row[:n] for row in out]==identity(n)
        return [row[n:] for row in out]
    def numeric_matrices(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def numbers(name):
        root=ET.parse(FIGURES/name).getroot()
        return [F(e.text) for e in root.findall('{*}text') if re.fullmatch(r'-?\d+(?:/\d+)?',e.text or '')]
    # Verify the displayed determinant scalars against the actual native MathML matrices.
    displayed=0
    for id,section in sections.items():
        for markup in re.findall(r'<math\b.*?</math>',section,re.S):
            root=ET.fromstring(markup);children=list(root[0])
            if len(children)==3 and children[0].tag.endswith('mrow') and children[-1].tag.endswith('mn'):
                first=list(children[0])[0]
                if first.text!='|':continue
                a=[[F(''.join(c.itertext()).replace('−','-')) for c in row] for row in root.find('.//{*}mtable')]
                assert a in numeric_matrices(id)
                assert det(a)==F(children[-1].text.replace('−','-'));displayed+=1
    assert displayed==5
    I,swap=numeric_matrices('identity-exchanges-and-permutations')
    assert I==identity(2) and swap==[[0,1],[1,0]] and det(swap)==-1
    assert numbers('02-identity-and-exchange.svg')==flat(I)+flat(swap)
    base,scaled=numeric_matrices('scale-one-row')
    assert base==[[1,2],[3,4]] and scaled==[[5,10],[3,4]]
    assert scaled[0]==[5*v for v in base[0]] and scaled[1]==base[1]
    assert det(scaled)==5*det(base)==-10
    assert numbers('03-one-row-scaling.svg')==flat(base)+flat(scaled)
    combined,first,second=numeric_matrices('add-within-one-row')
    assert first==[[1,2],[2,3]] and second==[[3,-1],[2,3]] and combined==[[4,1],[2,3]]
    assert combined[0]==[x+y for x,y in zip(first[0],second[0])]
    assert combined[1]==first[1]==second[1] and det(combined)==det(first)+det(second)==10
    assert numbers('04-one-row-addition.svg')==flat(combined)+flat(first)+flat(second)
    assert det(scale(I,2))==4!=det(I)+det(I)==2
    A,U=numeric_matrices('elimination-preserves-the-determinant')
    assert A==[[2,1],[6,5]] and U==[[2,1],[0,2]]
    assert U[1]==[x-3*y for x,y in zip(A[1],A[0])] and U[0]==A[0]
    assert det(A)==det(U)==4
    assert numbers('06-row-replacement.svg')==flat(A)+flat(U)
    A,U=numeric_matrices('pivots-and-row-exchange-signs')
    assert A==[[0,2,1],[1,3,4],[2,1,0]] and U==[[1,3,4],[0,2,1],[0,0,F(-11,2)]]
    reduced=[list(row) for row in A];reduced[0],reduced[1]=reduced[1],reduced[0]
    reduced[2]=[x-2*y for x,y in zip(reduced[2],reduced[0])]
    reduced[2]=[x+F(5,2)*y for x,y in zip(reduced[2],reduced[1])]
    assert reduced==U and det(A)==-det(U)==11
    assert numbers('09-pivots-and-sign.svg')==flat(A)+flat(U)
    S=numeric_matrices('singularity-and-determinants')[0]
    assert S==[[1,2,3],[2,4,6],[0,1,1]] and rank(S)==2 and det(S)==0
    symbolic=mats('recover-ad-minus-bc')[0]
    assert symbolic==[[['a','b'],['c','d']],[['a','b'],[0,'d-cb/a']]]
    # Independently recover all a=0 subcases without any division by zero.
    for b,c,d in [(2,3,4),(2,0,4),(0,3,0),(0,0,0)]:
        M=[[0,b],[c,d]];assert det_by_elimination(M)==det(M)==-b*c
    A,B,AB=numeric_matrices('determinant-of-a-product')
    assert A==[[1,2],[0,3]] and B==[[2,0],[1,4]] and AB==[[4,8],[3,12]]
    assert mm(A,B)==AB and det(AB)==det(A)*det(B)==24
    assert numbers('12-product-rule.svg')==flat(A)+flat(B)+flat(AB)
    diagonal,inv=numeric_matrices('determinant-of-the-inverse')
    assert diagonal==[[2,0],[0,3]] and inv==[[F(1,2),0],[0,F(1,3)]]
    assert mm(diagonal,inv)==I and det(diagonal)==6 and det(inv)==F(1,6)
    assert numbers('13-inverse-rule.svg')==flat(diagonal)+flat(inv)
    assert 'det(2A) = 2ⁿ det A' in sections['powers-and-whole-matrix-scaling']
    assert 'det(A²) = (det A)²' in sections['powers-and-whole-matrix-scaling']
    # Exercise the row rules, triangular rule, product, transpose, inverse, and scaling
    # using exact fractions and an independent permutation-expansion oracle.
    rng=random.Random(18)
    for n in range(1,5):
        for _ in range(12):
            M=[[F(rng.randrange(-3,4)) for j in range(n)] for i in range(n)]
            N=[[F(rng.randrange(-3,4)) for j in range(n)] for i in range(n)]
            D=det(M)
            assert D==det_by_elimination(M)==det(transpose(M))
            assert (D!=0)==(rank(M)==n)
            assert det(mm(M,N))==D*det(N)
            assert det(mm(M,M))==D*D
            assert det(scale(M,2))==2**n*D
            if D:assert det(inverse(M))==1/D
            T=[[M[i][j] if i<=j else F(0) for j in range(n)] for i in range(n)]
            prod=F(1)
            for i in range(n):prod*=T[i][i]
            assert det(T)==det(transpose(T))==prod
            for t in [F(0),F(-2),F(3,2)]:
                changed=[row[:] for row in M];changed[0]=[t*v for v in M[0]]
                assert det(changed)==t*D
            if n>1:
                exchanged=[row[:] for row in M];exchanged[0],exchanged[-1]=exchanged[-1],exchanged[0]
                assert det(exchanged)==-D
                repeated=[row[:] for row in M];repeated[-1]=M[0][:]
                assert det(repeated)==0
                replaced=[row[:] for row in M];replaced[-1]=[x-F(5,2)*y for x,y in zip(M[-1],M[0])]
                assert det(replaced)==D
                r=[F(rng.randrange(-3,4)) for j in range(n)]
                split=[row[:] for row in M];split[0]=r
                combined=[row[:] for row in M];combined[0]=[x+y for x,y in zip(M[0],r)]
                assert det(combined)==D+det(split)
    # Every transposition flips inversion parity, including nonadjacent positions.
    for n in range(1,6):
        for order in permutations(range(n)):
            P=[[int(j==order[i]) for j in range(n)] for i in range(n)]
            sign=(-1)**inversion(order)
            assert det(P)==det(transpose(P))==sign
            for i in range(n):
                for j in range(i+1,n):
                    changed=list(order);changed[i],changed[j]=changed[j],changed[i]
                    assert (-1)**inversion(changed)==-sign
    assert inversion([3,1,2])==2
    assert '2(j − i) − 1' in sections['permutation-parity-and-consistency']
    assert all(s in page for s in ['no row scaling','Property 3A','inversion count','zero-pivot','editorial','transcription artifacts'])
    assert "'18':'lecture-18-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-18-book.html"' in (ROOT/'lecture-17-book.html').read_text()
    assert 'href="lecture-17-book.html"' in page and 'href="lecture-19-book.html"' in page
    script=Path('/private/tmp/strang-lecture18-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 733 verbatim cues, 17 sections and SVG figures with embedded references; exact determinant rules, elimination signs, zero pivots, products, inverse, scaling, transpose, parity, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
