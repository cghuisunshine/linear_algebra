#!/usr/bin/env python3
"""Verify captions, embedded artifacts, and the actual typeset Lecture 28 matrices."""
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
    page=(ROOT/'lecture-28-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='28')
    raw=(ROOT/'sources/lecture-28.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==720 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-28/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-28-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==720
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-28/figures'
    assert len(list(figures.glob('*.svg')))==17
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-28-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    A,M,MI,AM,B=mats('a-worked-similarity-transformation')
    assert A==[[2,1],[1,2]] and M==[[1,4],[0,1]] and MI==[[1,-4],[0,1]]
    assert mm(M,MI)==mm(MI,M)==eye(2)
    assert mm(A,M)==AM==[[2,9],[1,6]] and mm(MI,AM)==B==[[-2,-15],[1,6]]
    assert metadata('06-worked-shear.svg')==dict(A=A,M=M,inverse=MI,B=B)
    for a in [A,B,[[3,1],[0,1]],[[3,0],[1,1]]]:
        assert sum(a[i][i] for i in range(2))==4 and det(a)==3
        for t in [-4,0,1,2,3,7]:assert det(minus(scale(eye(2),t),a))==(t-3)*(t-1)
    S=mats('diagonalization-makes-the-vectors-simple')[0]
    assert S==[[1,1],[1,-1]] and mm(S,S)==scale(eye(2),2)
    assert mm(A,S)==mm(S,[[3,0],[0,1]])
    V=mm(MI,S);assert V==[[-3,5],[1,-1]] and det(V)!=0
    assert mm(B,V)==mm(V,[[3,0],[0,1]])
    data=metadata('09-eigenvector-coordinates.svg')
    assert data['S']==S and data['B_eigenvectors']==transpose(V)
    assert data['eigenvalues']==[3,1]

    scalar,J=mats('repeated-eigenvalues-split-the-family')
    assert scalar==scale(eye(2),4) and J==[[4,1],[0,4]]
    N=minus(J,scalar);assert rank(N)==1 and power(N,2)==scale(eye(2),0)
    C,P=mats('more-members-of-the-defective-family')
    assert C==[[5,1],[-1,3]] and P==[[1,1],[-1,0]]
    assert det(P)==1 and mm(C,P)==mm(P,J)
    assert det(C)==16 and sum(C[i][i] for i in range(2))==8
    assert metadata('12-defective-examples.svg')==dict(C=C,P=P,J=J)
    for a in [-19,F(1,7),1,10,1000000]:
        D=[[a,0],[0,1]];T=[[4,a],[0,4]]
        assert det(D)!=0 and mm(T,D)==mm(D,J)
    T=[[4,0],[17,4]];P17=[[0,1],[17,0]]
    assert det(P17)!=0 and mm(T,P17)==mm(P17,J)

    J31=mats('a-jordan-block-of-size-three')[0]
    J22=mats('same-eigenvector-count-different-blocks')[0]
    assert J31==[[0,1,0,0],[0,0,1,0],[0,0,0,0],[0,0,0,0]]
    assert J22==[[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]
    assert nullities(J31)==[2,3,4] and nullities(J22)==[2,4,4]
    assert rank(power(J31,2))==1 and rank(power(J22,2))==0
    for name,a,blocks in [('13-three-plus-one.svg',J31,[3,1]),('14-two-by-two-blocks.svg',J22,[2,2])]:
        data=metadata(name)
        assert data==dict(matrix=a,blockSizes=blocks,nullities=nullities(a))
        for t in [-3,0,1,4]:assert det(minus(scale(eye(4),t),a))==t**4
    # Actual upper-right-seven variation seen on the original board.
    K=[row[:] for row in J31];K[0][3]=7
    PK=eye(4);PK[1][3]=-7
    assert det(PK)==1 and mm(K,PK)==mm(PK,J31)
    assert nullities(K)==[2,3,4]
    symbolic=mats('what-a-jordan-block-records')[0]
    assert symbolic==[['λ',1,0,0],[0,'λ',1,0],[0,0,'λ',1],[0,0,0,'λ']]
    for k in range(1,8):
        N=[[int(j==i+1) for j in range(k)] for i in range(k)]
        for r in range(1,k+2):assert k-rank(power(N,r))==min(r,k)
    eps=mats('diagonalizable-case-and-numerical-sensitivity')[0]
    assert eps==[[4,1],['ε',4]]
    for e in [0,F(1,10**12),1,9,-1]:
        a=[[4,1],[e,4]]
        for t in [0,3,4,5,8]:assert det(minus(scale(eye(2),t),a))==(t-4)**2-e

    # Independently check the opening Gram identity and its rank condition.
    for a in [[[1,0],[0,1],[1,1]],[[1,2],[2,4],[0,0]],[[1,0,1],[0,1,1]]]:
        gram=mm(transpose(a),a)
        assert gram==transpose(gram) and rank(gram)==rank(a)
        for v in [[[1],[-1]],[[F(2,3)],[F(7,5)]]]:
            if len(a[0])==3:v=v+[[2]]
            av=mm(a,v)
            assert mm(transpose(v),mm(gram,v))==mm(transpose(av),av)
    assert 'pivots can be arbitrarily small' in sections['full-column-rank-and-least-squares']
    assert 'where the characteristic polynomial factors into linear terms' in sections['jordans-theorem-and-the-field']
    assert "'28':'lecture-28-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-28-book.html"' in (ROOT/'lecture-27-book.html').read_text()
    assert 'href="lecture-27-book.html"' in page and 'href="lecture-29-book.html"' in page
    script=Path('/private/tmp/strang-lecture28-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-28-book.html')],check=True)
    print('PASS: 720 verbatim cues, 17 sections/SVGs and source frames; exact similarity products, eigenvectors, Jordan chains, ranks and nullities of powers, Gram identity, navigation, and reader controls.')

if __name__=='__main__':main()
