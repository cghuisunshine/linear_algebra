#!/usr/bin/env python3
"""Verify captions, embedded artifacts, and the actual typeset Lecture 33 matrices."""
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
    page=(ROOT/'lecture-33-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='33')
    raw=(ROOT/'sources/lecture-33.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==654 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-33/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-33-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==654
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-33/figures'
    assert len(list(figures.glob('*.svg')))==17
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-33-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    T,L=mats('the-canonical-left-inverse')
    W,R=mats('the-canonical-right-inverse')
    P=mats('reverse-the-left-inverse-to-get-a-projector')[0]
    A,AP=mats('minimum-norm-least-squares')
    sigma=mats('the-svd-isolates-the-invertible-part')[0]
    sigma_plus=mats('reciprocate-positive-singular-values')[0]
    assert T==[[1,0],[0,1],[1,1]] and W==transpose(T)
    assert L==[[F(2,3),F(-1,3),F(1,3)],[F(-1,3),F(2,3),F(1,3)]]
    assert R==transpose(L)
    gram=mm(transpose(T),T);assert gram==mm(W,transpose(W))==[[2,1],[1,2]]
    gram_inverse=[[F(2,3),F(-1,3)],[F(-1,3),F(2,3)]]
    assert mm(gram_inverse,gram)==eye(2)
    assert mm(gram_inverse,transpose(T))==L
    assert mm(transpose(W),gram_inverse)==R
    assert mm(L,T)==mm(W,R)==eye(2)
    assert P==[[F(2,3),F(-1,3),F(1,3)],[F(-1,3),F(2,3),F(1,3)],[F(1,3),F(1,3),F(2,3)]]
    assert mm(T,L)==mm(R,W)==P and P==transpose(P) and mm(P,P)==P and rank(P)==2
    h=[[-1],[-1],[1]]
    assert P==minus(eye(3),scale(mm(h,transpose(h)),F(1,3)))
    assert mm(P,h)==[[0],[0],[0]]
    parse_matrix=lambda a:[[F(v) for v in row] for row in a]
    assert metadata('03-left-inverse-example.svg')==dict(T=T,L=[[str(v) for v in row] for row in L],gram=gram)
    assert metadata('06-right-inverse-example.svg')==dict(W=W,R=[[str(v) for v in row] for row in R])
    assert parse_matrix(metadata('08-column-space-projector.svg')['projector'])==P
    assert metadata('08-column-space-projector.svg')['leftNull']==[-1,-1,1]
    assert parse_matrix(metadata('09-row-space-projector.svg')['projector'])==P
    # Noncanonical one-sided inverses still give projectors, but can lose symmetry.
    Lalt=[[v+w for v,w in zip(L[0],[-1,-1,1])],L[1][:]]
    assert mm(Lalt,T)==eye(2)
    oblique_column=mm(T,Lalt)
    assert mm(oblique_column,oblique_column)==oblique_column and oblique_column!=transpose(oblique_column)
    Ralt=transpose(Lalt)
    assert mm(W,Ralt)==eye(2)
    oblique_row=mm(Ralt,W)
    assert mm(oblique_row,oblique_row)==oblique_row and oblique_row!=transpose(oblique_row)
    b2=[[2],[-1]];x=mm(R,b2)
    assert mm(W,x)==b2 and mm(transpose(h),x)==[[0]]
    for t in [F(-3),F(0),F(2,7)]:
        other=[[v[0]+t*z[0]] for v,z in zip(x,h)]
        assert mm(W,other)==b2
        assert sum(v[0]**2 for v in other)==sum(v[0]**2 for v in x)+3*t*t

    assert A==[[1,1,0],[2,2,0],[0,0,0]]
    assert AP==[[F(1,10),F(1,5),0],[F(1,10),F(1,5),0],[0,0,0]] and rank(A)==rank(AP)==1
    u=[[1],[2],[0]];v=[[1],[1],[0]]
    assert A==mm(u,transpose(v)) and AP==scale(mm(v,transpose(u)),F(1,10))
    pc=mm(A,AP);pr=mm(AP,A)
    assert pc==scale(mm(u,transpose(u)),F(1,5)) and pr==scale(mm(v,transpose(v)),F(1,2))
    b=[[3],[1],[4]];xplus=mm(AP,b);fitted=mm(A,xplus);residual=minus(b,fitted)
    assert xplus==[[F(1,2)],[F(1,2)],[0]] and fitted==[[1],[2],[0]]
    assert residual==[[2],[-1],[4]] and sum(v[0]**2 for v in residual)==21
    assert mm(transpose(A),residual)==[[0],[0],[0]]
    for t,s in [(F(-3),F(2)),(F(0),F(0)),(F(2,7),F(-1,3))]:
        minimizer=[[F(1,2)+t],[F(1,2)-t],[s]]
        assert mm(A,minimizer)==fitted
        assert sum(v[0]**2 for v in minimizer)==F(1,2)+2*t*t+s*s
    for trial in [[[0],[0],[0]],[[3],[-1],[4]],[[F(1,3)],[F(2,5)],[7]]]:
        err=minus(mm(A,trial),b);delta=minus(mm(A,trial),fitted)
        assert sum(v[0]**2 for v in err)==21+sum(v[0]**2 for v in delta)
    data=metadata('13-minimum-norm-example.svg')
    assert data['A']==A and parse_matrix(data['pseudoinverse'])==AP and data['b']==[3,1,4]
    assert [F(z) for z in data['solution']]==[v[0] for v in xplus]
    assert data['fitted']==[1,2,0] and data['residual']==[2,-1,4] and data['squaredResidual']==21
    # A repeated row does not by itself force dependent columns.
    repeated=[[1,0],[0,1],[1,0]]
    assert rank(repeated)==2 and det(mm(transpose(repeated),repeated))==2

    assert sigma==[[4,0,0,0],[0,2,0,0],[0,0,0,0]]
    assert sigma_plus==[[F(1,4),0,0],[0,F(1,2),0],[0,0,0],[0,0,0]]
    assert len(sigma)==3 and len(sigma[0])==4 and len(sigma_plus)==4 and len(sigma_plus[0])==3
    assert rank(sigma)==rank(sigma_plus)==2
    assert metadata('14-rectangular-sigma.svg')==dict(sigma=sigma,shape=[3,4],rank=2)
    assert parse_matrix(metadata('15-sigma-pseudoinverse.svg')['sigmaPlus'])==sigma_plus
    data=metadata('16-two-pseudoinverse-projectors.svg')
    assert mm(sigma,sigma_plus)==data['columnProjector']==[[1,0,0],[0,1,0],[0,0,0]]
    assert mm(sigma_plus,sigma)==data['rowProjector']==[[1,0,0,0],[0,1,0,0],[0,0,0,0],[0,0,0,0]]
    # A rectangular SVD with nontrivial orthogonal factors checks the factor order.
    U=[[F(3,5),F(-4,5),0],[F(4,5),F(3,5),0],[0,0,1]]
    V=[[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]]
    assert mm(transpose(U),U)==eye(3) and mm(transpose(V),V)==eye(4)
    rectangular=mm(U,mm(sigma,transpose(V)))
    rectangular_plus=mm(V,mm(sigma_plus,transpose(U)))
    assert rectangular==[[F(12,5),0,F(-8,5),0],[F(16,5),0,F(6,5),0],[0,0,0,0]]
    assert rectangular_plus==[[F(3,20),F(1,5),0],[0,0,0],[F(-2,5),F(3,10),0],[0,0,0]]

    def penrose(a,ap):
        m,n=len(a),len(a[0]);assert len(ap)==n and len(ap[0])==m
        col,row=mm(a,ap),mm(ap,a)
        assert mm(col,a)==a and mm(row,ap)==ap
        assert col==transpose(col) and row==transpose(row)
        assert mm(col,col)==col and mm(row,row)==row
        assert rank(col)==rank(row)==rank(a)==rank(ap)
        # Orthogonal direct sums have the dimensions claimed for all rank cases.
        assert rank(minus(eye(n),row))==n-rank(a)
        assert rank(minus(eye(m),col))==m-rank(a)
        assert mm(a,minus(eye(n),row))==[[0]*n for _ in range(m)]
    for a,ap in [(T,L),(W,R),(A,AP),(sigma,sigma_plus),(rectangular,rectangular_plus),([[0,0,0],[0,0,0]],[[0,0],[0,0],[0,0]]),([[2,1],[1,1]],[[1,-1],[-1,2]])]:
        penrose(a,ap)
    # Reverse the restricted map and kill its orthogonal output complement.
    for a,ap in [(A,AP),(T,L),(W,R),(rectangular,rectangular_plus)]:
        col,row=mm(a,ap),mm(ap,a)
        for i in range(len(a)):
            bc=[[r[i]] for r in col]
            assert mm(a,mm(ap,bc))==bc
        for j in range(len(a[0])):
            xr=[[r[j]] for r in row]
            assert mm(ap,mm(a,xr))==xr
        assert mm(ap,minus(eye(len(a)),col))==[[0]*len(a) for _ in range(len(ap))]
    data=metadata('11-pseudoinverse-action.svg')
    illustration=data['A'];illustration_plus=parse_matrix(data['pseudoinverse'])
    penrose(illustration,illustration_plus)
    assert mm(illustration,mm(illustration_plus,[[z] for z in data['b']]))==[[z] for z in data['bColumn']]
    assert mm(illustration_plus,[[z] for z in data['b']])==[[z] for z in data['result']]

    # Ensure the visible matrix entries agree with the retained artifact data.
    def visible_numbers(name):
        out=[]
        for e in ET.parse(figures/name).getroot().findall('{*}text'):
            value=''.join(e.itertext()).replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',value):out.append(F(value))
        return out
    for name,a in [('08-column-space-projector.svg',P),('09-row-space-projector.svg',P),('14-rectangular-sigma.svg',sigma),('15-sigma-pseudoinverse.svg',sigma_plus)]:
        assert visible_numbers(name)==[v for row in a for v in row]
    assert visible_numbers('03-left-inverse-example.svg')==[v for row in T+L for v in row]
    assert visible_numbers('06-right-inverse-example.svg')==[v for row in W+R for v in row]
    assert visible_numbers('13-minimum-norm-example.svg')==[v for row in A+AP for v in row]
    assert 'need not be symmetric' in sections['reverse-the-left-inverse-to-get-a-projector']
    assert 'The infinite-solution conclusion concerns the strict wide case' in sections['full-row-rank-and-many-solutions']
    assert 'Equal dimensions alone would not prove bijectivity' in sections['the-useful-restriction-is-invertible']
    assert 'least-squares problem still has minimizers' in sections['minimum-norm-least-squares']
    assert 'ΣΣ⁺ and AA⁺ are m×m' in sections['the-two-products-are-orthogonal-projectors']
    assert 'zero n×m matrix' in sections['assemble-the-moore-penrose-pseudoinverse']
    assert 'n&lt;m' in page and 'r&lt;j≤n' in page
    assert "'33':'lecture-33-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-33-book.html"' in (ROOT/'lecture-32-book.html').read_text()
    assert 'href="lecture-32-book.html"' in page and 'href="lecture-34-book.html"' in page
    script=Path('/private/tmp/strang-lecture33-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-33-book.html')],check=True)
    print('PASS: 654 verbatim cues, 17 sections/SVGs and source frames; exact one-sided inverses, orthogonal/oblique projectors, minimum-norm least squares, rectangular SVD, all four Penrose identities, navigation, and reader controls.')

if __name__=='__main__':main()
