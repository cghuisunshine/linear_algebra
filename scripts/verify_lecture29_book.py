#!/usr/bin/env python3
"""Verify captions, embedded artifacts, and the actual typeset Lecture 29 matrices."""
from pathlib import Path
from base64 import b64decode
from hashlib import sha256
from fractions import Fraction as F
import json,re,subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import mm,transpose
from verify_lecture26_book import CaptionBook
from verify_lecture27_book import matrices,det
from math import sqrt,isclose

ROOT=Path(__file__).resolve().parents[1]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def minus(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,t):return [[v*t for v in row] for row in a]
def power(a,k):
    out=eye(len(a))
    for _ in range(k):out=mm(out,a)
    return out
def rank(a):
    a=[[F(v) for v in row] for row in a];p=0
    for j in range(len(a[0])):
        q=next((i for i in range(p,len(a)) if a[i][j]),None)
        if q is None:continue
        a[p],a[q]=a[q],a[p];z=a[p][j];a[p]=[v/z for v in a[p]]
        for i in range(p+1,len(a)):
            z=a[i][j];a[i]=[v-z*w for v,w in zip(a[i],a[p])]
        p+=1
        if p==len(a):break
    return p
def nullities(a):return [len(a)-rank(power(a,k)) for k in [1,2,3]]

def main():
    page=(ROOT/'lecture-29-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='29')
    raw=(ROOT/'sources/lecture-29.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==615 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-29/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-29-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==615
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-29/figures'
    assert len(list(figures.glob('*.svg')))==17
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-29-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    A=mats('complete-the-nullspace-bases')[0]
    G=mats('first-example-right-singular-vectors')[0]
    V0=mats('assemble-v-and-sigma')[0]
    H=mats('first-example-left-gram-matrix')[0]
    U=mats('resolve-the-sign-mismatch')[0]
    assert A==[[4,4],[-3,3]] and det(A)==24
    assert G==mm(transpose(A),A)==[[25,7],[7,25]]
    assert H==mm(A,transpose(A))==[[32,0],[0,18]]
    assert V0==[[1,1],[1,-1]] and U==[[1,0],[0,-1]]
    D=[[4,0],[0,3]]
    assert mm(transpose(V0),V0)==scale(eye(2),2)
    assert mm(transpose(U),U)==eye(2)
    assert mm(G,V0)==mm(V0,[[32,0],[0,18]])
    # Sigma= sqrt(2) D cancels V=V0/sqrt(2) exactly.
    assert mm(U,mm(D,transpose(V0)))==A
    assert mm(A,V0)==[[8,0],[0,-6]]
    wrong=mm(D,transpose(V0));assert wrong==[[4,4],[3,-3]] and wrong!=A
    Valt=[[1,-1],[1,1]]
    assert mm(D,transpose(Valt))==A
    assert det(G)==det(H)==576 and sum(G[i][i] for i in range(2))==50
    data=metadata('08-first-gram-eigenpairs.svg')
    assert data==dict(A=A,gram=G,eigenvalues=[32,18],unnormalizedVectors=transpose(V0))
    assert metadata('09-first-v-and-sigma.svg')==dict(Vnumerator=V0,VdenominatorSquared=2,singularValuesSquared=[32,18])
    assert metadata('10-first-left-gram.svg')==dict(leftGram=H)
    assert metadata('11-corrected-first-svd.svg')==dict(U=U,A=A,chosenVnumerator=V0,incorrectProduct=wrong)

    B=mats('rank-one-and-the-four-lines')[0]
    v1,u1num=mats('normalize-the-rank-one-directions')
    GB=mats('rank-one-gram-eigenvalues')[0]
    UB0,VB=mats('complete-and-check-the-rank-one-svd')
    assert B==[[4,3],[8,6]] and rank(B)==1
    assert v1==[[F(4,5)],[F(3,5)]] and u1num==[[1],[2]]
    assert GB==mm(transpose(B),B)==[[80,60],[60,45]]
    HB=mm(B,transpose(B));assert HB==[[25,50],[50,100]]
    assert UB0==[[1,2],[2,-1]] and VB==[[F(4,5),F(3,5)],[F(3,5),F(-4,5)]]
    assert mm(transpose(UB0),UB0)==scale(eye(2),5)
    assert mm(transpose(VB),VB)==eye(2)
    assert mm(B,v1)==[[5],[10]]
    assert mm(GB,v1)==scale(v1,125)
    v2=[[F(3,5)],[F(-4,5)]];u2num=[[2],[-1]]
    assert mm(B,v2)==[[0],[0]] and mm(transpose(B),u2num)==[[0],[0]]
    assert mm(HB,u1num)==scale(u1num,125)
    assert sum(GB[i][i] for i in range(2))==125 and det(GB)==0
    assert mm(UB0,mm([[5,0],[0,0]],transpose(VB)))==B
    assert metadata('14-rank-one-gram.svg')==dict(gram=GB,eigenvalues=[125,0])
    data=metadata('15-complete-rank-one-svd.svg')
    assert data['Unumerator']==UB0 and data['UdenominatorSquared']==5 and data['B']==B
    assert data['V']==[[float(v) for v in row] for row in VB] and data['singularValuesSquared']==[125,0]
    data=metadata('12-rank-one-subspaces.svg')
    assert data==dict(matrix=B,row=[4,3],null=[3,-4],column=[1,2],leftNull=[2,-1])
    assert sum(x*y for x,y in zip(data['row'],data['null']))==0
    assert sum(x*y for x,y in zip(data['column'],data['leftNull']))==0

    # Verify the four orthogonal projectors and their action on the actual B.
    Pr=mm(v1,transpose(v1));Pc=scale(mm(u1num,transpose(u1num)),F(1,5))
    Pn=minus(eye(2),Pr);Pl=minus(eye(2),Pc)
    for proj in [Pr,Pc,Pn,Pl]:
        assert proj==transpose(proj) and mm(proj,proj)==proj and rank(proj)==1
    assert mm(Pr,Pn)==mm(Pc,Pl)==scale(eye(2),0)
    assert mm(B,Pr)==B and mm(Pc,B)==B
    assert mm(B,Pn)==mm(Pl,B)==scale(eye(2),0)

    # Inspect actual samples retained in the computed circle-to-ellipse artifact.
    data=metadata('02-circle-to-ellipse.svg')
    assert data['matrix']==A and len(data['input'])==len(data['output'])==181
    for x,y in zip(data['input'],data['output']):
        assert isclose(sum(t*t for t in x),1,abs_tol=1e-14)
        expected=[z[0] for z in mm(A,[[x[0]],[x[1]]])]
        assert all(isclose(a,b,abs_tol=1e-14) for a,b in zip(expected,y))
        assert isclose(y[0]**2/32+y[1]**2/18,1,abs_tol=1e-14)
    for i,v in enumerate(data['vectors']):
        av=mm(A,[[z] for z in v]);length=sqrt(sum(z[0]**2 for z in av))
        assert isclose(length,data['singularValues'][i],abs_tol=1e-14)
    assert isclose(sum(x*y for x,y in zip(*data['vectors'])),0,abs_tol=1e-14)
    assert all(isclose(v*v,e,abs_tol=1e-13) for v,e in zip(data['singularValues'],[32,18]))

    # Rectangular cases: rank, kernels, positive spectrum, and zero multiplicities.
    for a in [[[1,0]],[[1],[0]],[[4,3,0],[8,6,0]],[[4,3],[8,6],[0,0]]]:
        m,n=len(a),len(a[0]);r=rank(a)
        right=mm(transpose(a),a);left=mm(a,transpose(a))
        assert rank(right)==rank(left)==r
        assert len(right)-rank(right)==n-r and len(left)-rank(left)==m-r
    assert mm([[1],[0]],[[1,0]])==[[1,0],[0,0]]
    assert mm([[1,0]],[[1],[0]])==[[1]]
    # Norm identity and extrema in a full-rank and a rank-deficient example.
    for x,y in [(F(0),F(1)),(F(1),F(-1)),(F(2,3),F(-4,5)),(F(0),F(0))]:
        v=[[x],[y]];av=mm(A,v);bv=mm(B,v)
        assert sum(z[0]**2 for z in av)==16*(x+y)**2+9*(x-y)**2
        assert sum(z[0]**2 for z in bv)==125*(F(4,5)*x+F(3,5)*y)**2
        assert 18*(x*x+y*y)<=sum(z[0]**2 for z in av)<=32*(x*x+y*y)
    assert all(s in sections['resolve-the-sign-mismatch'] for s in ['Editorial correction','u₂=−e₂','positive σ₂','independent signs'])
    assert all(s in sections['ata-removes-the-left-factor'] for s in ['Existence argument completed','uᵢᵀuⱼ','positive definite exactly when'])
    assert all(s in sections['aat-and-the-pairing-rule'] for s in ['zero multiplicities are n−r and m−r','same orthogonal change'])
    assert all(s in sections['complete-the-nullspace-bases'] for s in ['extra zero columns','Rⁿ','Rᵐ'])
    assert "'29':'lecture-29-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-29-book.html"' in (ROOT/'lecture-28-book.html').read_text()
    assert 'href="lecture-28-book.html"' in page and 'href="lecture-30-book.html"' in page
    script=Path('/private/tmp/strang-lecture29-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-29-book.html')],check=True)
    print('PASS: 615 verbatim cues, 17 sections/SVGs and source frames; exact SVD factors and sign correction, Gram eigenpairs, projectors, rectangular nullities, computed ellipse, navigation, and reader controls.')

if __name__=='__main__':main()
