#!/usr/bin/env python3
"""Verify captions, embedded artifacts, and the actual typeset Lecture 30 matrices."""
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
    page=(ROOT/'lecture-30-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='30')
    raw=(ROOT/'sources/lecture-30.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==729 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-30/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-30-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==729
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-30/figures'
    assert len(list(figures.glob('*.svg')))==17
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-30-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    R0=mats('rotation-is-linear')[0]
    reflection=mats('matrix-multiplication-and-reflection')[0]
    S,standard,coordinates=mats('coordinates-come-from-a-basis')
    Lambda=mats('projection-in-an-eigenvector-basis')[0]
    P,Q0=mats('the-same-projection-in-standard-coordinates')
    V,W,C=mats('why-the-column-rule-works')
    D=mats('the-derivative-matrix-and-composition')[0]
    assert R0==[[1,-1],[1,1]]
    assert mm(transpose(R0),R0)==scale(eye(2),2) and det(R0)==2
    assert scale(mm(R0,R0),F(1,2))==[[0,-1],[1,0]]
    assert power(R0,8)==scale(eye(2),16)
    assert reflection==[[1,0],[0,-1]] and det(reflection)==-1 and mm(reflection,reflection)==eye(2)
    assert S==[[1,1,0],[0,1,0],[0,0,1]] and det(S)==1
    assert standard==[[3],[2],[4]] and coordinates==[[1],[2],[4]]
    assert mm(S,coordinates)==standard and mm(transpose(S),standard)!=coordinates
    assert metadata('10-same-vector-two-coordinates.svg')==dict(S=S,coordinates=[1,2,4],standard=[3,2,4])
    assert Lambda==[[1,0],[0,0]] and mm(Lambda,Lambda)==Lambda
    assert P==[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
    assert P==transpose(P) and mm(P,P)==P and rank(P)==1 and det(P)==0
    assert Q0==[[1,1],[1,-1]] and mm(transpose(Q0),Q0)==scale(eye(2),2)
    assert scale(mm(transpose(Q0),mm(P,Q0)),F(1,2))==Lambda
    assert scale(mm(Q0,mm(Lambda,transpose(Q0))),F(1,2))==P
    assert mm(P,[[1],[1]])==[[1],[1]] and mm(P,[[1],[-1]])==[[0],[0]]
    assert metadata('12-projection-in-adapted-basis.svg')==dict(matrix=Lambda)
    assert metadata('13-standard-projection.svg')==dict(P=P,Qnumerator=Q0,QdenominatorSquared=2,Lambda=Lambda)

    assert V==[[1,1],[1,0]] and W==[[1,0],[1,1]] and C==[[1,F(1,2)],[0,0]]
    assert det(V)==-1 and det(W)==1
    WI=[[1,0],[-1,1]];assert mm(WI,W)==eye(2)
    assert mm(P,V)==mm(W,C) and mm(WI,mm(P,V))==C
    input_column=[[2],[3]];actual_input=mm(V,input_column)
    assert actual_input==[[5],[2]]
    assert mm(C,input_column)==[[F(7,2)],[0]]
    assert mm(P,actual_input)==mm(W,mm(C,input_column))==[[F(7,2)],[F(7,2)]]
    data=metadata('15-column-rule-worked-example.svg')
    assert data==dict(P=P,V=V,W=W,C=C,inputCoordinates=[2,3],input=[5,2],outputCoordinates=[3.5,0],output=[3.5,3.5])
    # A common nonorthogonal change of basis preserves idempotence, not ordinary symmetry.
    VI=[[0,1],[1,-1]];assert mm(VI,V)==eye(2)
    common=mm(VI,mm(P,V))
    assert mm(common,common)==common and common!=transpose(common)

    assert D==[[0,1,0],[0,0,2]] and rank(D)==2
    assert mm(D,[[3],[2],[4]])==[[2],[8]] and mm(D,[[7],[0],[0]])==[[0],[0]]
    D1=[[0,1]];assert mm(D1,D)==[[0,0,2]]
    data=metadata('17-derivative-matrix.svg')
    assert data==dict(matrix=D,exampleInput=[3,2,4],exampleOutput=[2,8],secondDerivative=[0,0,2])
    integral=[[0,0],[1,0],[0,F(1,2)]]
    assert mm(D,integral)==eye(2) and mm(integral,D)!=eye(3)
    for a,b,k in [(F(2),F(7),F(8)),(F(-1,3),F(7,5),F(-11))]:
        assert mm(D,[[k],[a],[b/2]])==[[a],[b]]

    # Check linearity identities on exact vectors, and explicit nonlinear witnesses.
    for x,y in [([[1],[2]],[[3],[-1]]),([[F(2,3)],[F(-7,5)]],[[F(-1,2)],[4]])]:
        for a in [P,reflection,R0]:
            plus=[[u[0]+v[0]] for u,v in zip(x,y)]
            assert mm(a,plus)==[[u[0]+v[0]] for u,v in zip(mm(a,x),mm(a,y))]
            assert mm(a,scale(x,-3))==scale(mm(a,x),-3)
    shift=[[2],[-1]];x=[[1],[3]]
    translated_double=[[2*u[0]+v[0]] for u,v in zip(x,shift)]
    double_translated=[[2*(u[0]+v[0])] for u,v in zip(x,shift)]
    assert translated_double!=double_translated and shift!=[[0],[0]]
    assert sqrt(3**2+4**2)==sqrt((-3)**2+(-4)**2)==5

    # The actual projection drawing uses perpendicular feet on its declared line.
    data=metadata('01-projection-without-axes.svg')
    assert data['line']==[1,1]
    for v,pv in zip([data['v'],data['w']],data['projected']):
        assert isclose(pv[0],pv[1],abs_tol=1e-12)
        assert isclose(sum(v)-sum(pv),0,abs_tol=1e-12)
        assert all(isclose(z[0],expected,abs_tol=1e-12) for z,expected in zip(mm(P,[[q] for q in v]),pv))
    def area(points):return sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(points,points[1:]))/2
    for name,kind in [('05-rotation-and-addition.svg','rotation'),('06-house-rotation.svg','rotation'),('07-house-reflection.svg','reflection')]:
        data=metadata(name);a=data['matrix']
        if kind=='rotation':
            assert all(isclose(a[i][j],float(R0[i][j])/sqrt(2),abs_tol=1e-14) for i in range(2) for j in range(2))
        else:assert a==reflection
        assert len(data['input'])==len(data['output'])
        for points,out in zip(data['input'],data['output']):
            assert len(points)==len(out)
            for v,w in zip(points,out):
                expected=mm(a,[[z] for z in v])
                assert all(isclose(z[0],q,abs_tol=1e-12) for z,q in zip(expected,w))
                assert isclose(sum(z*z for z in v),sum(z*z for z in w),abs_tol=1e-12)
            for v,w,p,q in zip(points,points[1:],out,out[1:]):
                assert isclose(sum((u-t)**2 for u,t in zip(v,w)),sum((u-t)**2 for u,t in zip(p,q)),abs_tol=1e-12)
        input_area=area(data['input'][0]);output_area=area(data['output'][0])
        assert input_area>0
        assert isclose(output_area,input_area*(1 if kind=='rotation' else -1),abs_tol=1e-12)
    assert metadata('06-house-rotation.svg')['angleDegrees']==45
    # Guard the important scope and coordinate distinctions in the study text.
    assert 'necessary test for linearity, but passing it is not sufficient' in sections['the-two-linearity-laws']
    assert 'Basis outputs' in manifest['chapters'][8]['caption']
    assert 'output basis has m vectors' in sections['two-bases-one-coordinate-matrix']
    assert 'correct only when the output basis is standard' in sections['the-first-column-is-an-output-coordinate-column']
    assert all(s in sections['the-derivative-matrix-and-composition'] for s in ['bijective map','no two-sided inverse','same intermediate basis','right inverse'])
    assert "'30':'lecture-30-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-30-book.html"' in (ROOT/'lecture-29-book.html').read_text()
    assert 'href="lecture-29-book.html"' in page and 'href="lecture-31-book.html"' in page
    script=Path('/private/tmp/strang-lecture30-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-30-book.html')],check=True)
    print('PASS: 729 verbatim cues, 17 sections/SVGs and source frames; exact projections, coordinate matrices, derivative/composition, linearity witnesses, computed rotations/reflections, navigation, and reader controls.')

if __name__=='__main__':main()
