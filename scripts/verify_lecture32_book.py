#!/usr/bin/env python3
"""Verify captions, embedded artifacts, and the actual typeset Lecture 32 matrices."""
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
    page=(ROOT/'lecture-32-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='32')
    raw=(ROOT/'sources/lecture-32.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==794 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-32/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-32-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==794
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-32/figures'
    assert len(list(figures.glob('*.svg')))==17
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-32-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    K=mats('the-skew-symmetric-system')[0]
    vectors=mats('the-parameterized-eigenbasis')
    A0,A1=mats('symmetry-and-positive-semidefiniteness')
    A29,V0,U29=mats('the-svd-sign-correction')
    rank_one=mats('a-zero-singular-value-exposes-the-nullspaces')[0]
    reflection=mats('true-or-false-for-symmetric-orthogonal-matrices')[0]
    assert K==[[0,-1,0],[1,0,-1],[0,1,0]] and transpose(K)==scale(K,-1)
    assert rank(K)==2 and mm(K,[[1],[0],[1]])==[[0],[0],[0]]
    assert power(K,3)==scale(K,-2)
    for t in [F(-5),F(-1),F(0),F(1),F(7,3)]:
        assert det(minus(scale(eye(3),t),K))==t*(t*t+2)
    assert metadata('02-skew-system.svg')==dict(K=K,nullVector=[1,0,1])
    data=metadata('03-imaginary-eigenvalues.svg')
    assert data['characteristicCoefficients']==[1,0,2,0] and data['field']=='r = i sqrt(2)'
    assert data['eigenvaluePairs']==[[0,0],[0,1],[0,-1]]
    assert data['positiveEigenvectorPairs']==[[1,0],[0,-1],[-1,0]]
    # Exact field Q(i sqrt(2)): a+b*r, r^2=-2, conjugate(r)=-r.
    def q(x):return tuple(map(F,x)) if isinstance(x,(tuple,list)) else (F(x),F(0))
    def plus(a,b):a,b=q(a),q(b);return (a[0]+b[0],a[1]+b[1])
    def times(a,b):a,b=q(a),q(b);return (a[0]*b[0]-2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def conjugate(a):a=q(a);return (a[0],-a[1])
    def inner(a,b):
        z=q(0)
        for x,y in zip(a,b):z=plus(z,times(conjugate(x),y))
        return z
    x0=[q(1),q(0),q(1)]
    xp=[q(v) for v in data['positiveEigenvectorPairs']];xm=[conjugate(v) for v in xp]
    for col,lam in [(x0,q(0)),(xp,q((0,1))),(xm,q((0,-1)))]:
        for row,v in zip(K,col):
            z=q(0)
            for a,b in zip(row,col):z=plus(z,times(a,b))
            assert z==times(lam,v)
    assert [inner(v,v) for v in [x0,xp,xm]]==[q(2),q(4),q(4)]
    assert inner(x0,xp)==inner(x0,xm)==inner(xp,xm)==q(0)

    from math import sin,cos,pi
    period=pi*sqrt(2);k2=mm(K,K)
    def exponential(t):
        return [[int(i==j)+sin(sqrt(2)*t)*K[i][j]/sqrt(2)+(1-cos(sqrt(2)*t))*k2[i][j]/2 for j in range(3)] for i in range(3)]
    def close(a,b,tol=2e-12):return all(isclose(x,y,abs_tol=tol) for row,col in zip(a,b) for x,y in zip(row,col))
    data=metadata('06-matrix-exponential.svg')
    assert data['K']==K and data['Ksquared']==k2
    for sample in data['samples']:
        t=sample['t'];e=sample['E']
        assert close(e,exponential(t)) and close(mm(transpose(e),e),eye(3))
        derivative=[[cos(sqrt(2)*t)*K[i][j]+sin(sqrt(2)*t)*k2[i][j]/sqrt(2) for j in range(3)] for i in range(3)]
        assert close(derivative,mm(K,e))
    assert close(exponential(0),eye(3)) and close(exponential(period),eye(3))
    for t,s in [(.2,.7),(-.3,period/4),(period/3,period/2)]:
        assert close(exponential(t+s),mm(exponential(t),exponential(s)))
    axis=[[1/sqrt(2)],[0],[1/sqrt(2)]];a=[[1/sqrt(2)],[0],[-1/sqrt(2)]];b=[[0],[1],[0]]
    assert close(mm(K,a),scale(b,sqrt(2))) and close(mm(K,b),scale(a,-sqrt(2)))
    assert close(mm(exponential(.7),axis),axis)
    data=metadata('04-periodic-motion.svg')
    assert isclose(data['period'],period,abs_tol=1e-14) and data['axisCoefficient']==.5
    assert data['initialPlaneCoordinates']==[1,0] and len(data['samples'])==65
    initial=[[1.5/sqrt(2)],[0],[-.5/sqrt(2)]]
    for sample in data['samples']:
        u=[[v] for v in sample['u']]
        assert close(u,mm(exponential(sample['t']),initial))
        assert isclose(sum(v[0]**2 for v in u),1.25,abs_tol=1e-12)
        assert isclose(mm(transpose(axis),u)[0][0],.5,abs_tol=1e-12)
    assert close([[v] for v in data['samples'][0]['u']],[[v] for v in data['samples'][-1]['u']])

    assert vectors==[[[1],[1],[1]],[[1],[-1],[0]],[[1],[1],[-2]]]
    S=transpose([[v[0] for v in col] for col in vectors]);ST=transpose(S)
    norms=[3,2,6]
    assert mm(ST,S)==[[norms[i] if i==j else 0 for j in range(3)] for i in range(3)]
    SI=mm([[F(1,norms[i]) if i==j else 0 for j in range(3)] for i in range(3)],ST)
    assert mm(SI,S)==mm(S,SI)==eye(3)
    assert A0==scale(mm(vectors[2],transpose(vectors[2])),F(1,3))
    assert A1==scale(mm(vectors[1],transpose(vectors[1])),F(1,2))
    def family(c):return [[x+c*y for x,y in zip(r,s)] for r,s in zip(A0,A1)]
    def form(a,v):return mm(transpose(v),mm(a,v))[0][0]
    for c in [F(-3),F(-1,2),F(0),F(1,7),F(1),F(2),F(9)]:
        a=family(c);lam=[[0,0,0],[0,c,0],[0,0,2]]
        assert a==transpose(a) and mm(a,S)==mm(S,lam) and mm(S,mm(lam,SI))==a
        assert rank(a)==(1 if c==0 else 2)
        assert mm(a,vectors[0])==[[0],[0],[0]]
        assert all(sum(row[j] for row in a)==0 for j in range(3))
        assert form(a,vectors[1])==2*c and form(a,vectors[2])==12
        for t in [-2,0,1,3]:assert det(minus(scale(eye(3),t),a))==t*(t-c)*(t-2)
        projection=scale(a,F(1,2))
        assert minus(mm(projection,projection),projection)==scale(A1,c*(c-2)/4)
    data=metadata('07-parameterized-eigenbasis.svg')
    assert data==dict(vectors=[[v[0] for v in col] for col in vectors],eigenvalues=['0','c','2'],normsSquared=norms)
    parse_matrix=lambda a:[[F(v) for v in row] for row in a]
    data=metadata('08-symmetry-and-positivity.svg')
    assert parse_matrix(data['constantMatrix'])==A0 and parse_matrix(data['coefficientMatrix'])==A1
    complex_family=family(1j)
    assert complex_family==transpose(complex_family)
    assert complex_family!=[[complex(v).conjugate() for v in row] for row in transpose(complex_family)]
    data=metadata('10-scaled-projections.svg')
    p0=parse_matrix(data['atZero']);p2=parse_matrix(data['atTwo'])
    assert p0==scale(family(0),F(1,2)) and p2==scale(family(2),F(1,2))
    assert rank(p0)==1 and rank(p2)==2
    for p in [p0,p2]:assert p==transpose(p) and mm(p,p)==p
    assert p2==minus(eye(3),scale(mm(vectors[0],transpose(vectors[0])),F(1,3)))
    swap=[[0,1],[1,0]]
    assert mm(swap,[[1],[-1]])==[[-1],[1]] and all(sum(col)==1 for col in zip(*swap))
    nilpotent=[[0,1],[0,0]];assert mm(nilpotent,nilpotent)==[[0,0],[0,0]]!=nilpotent

    # Read the recalled SVD factors from the actual generated MathML.
    assert A29==[[4,4],[-3,3]] and V0==[[1,1],[1,-1]] and U29==[[1,0],[0,-1]]
    assert mm(transpose(V0),V0)==scale(eye(2),2) and mm(transpose(U29),U29)==eye(2)
    assert mm(U29,mm([[4,0],[0,3]],transpose(V0)))==A29
    assert mm(A29,V0)==[[8,0],[0,-6]]
    assert metadata('12-svd-sign-pairing.svg')==dict(A=A29,Vnumerator=V0,VdenominatorSquared=2,U=U29,singularValuesSquared=[32,18])
    data=metadata('13-singular-values-and-invertibility.svg')
    assert data==dict(singularValues=[3,2],rank=2,absoluteDeterminant=6)
    nonreal_example=[[0,-2],[3,0]]
    assert mm(transpose(nonreal_example),nonreal_example)==[[9,0],[0,4]] and det(nonreal_example)==6
    for t in [-3,0,1,4]:assert det(minus(scale(eye(2),t),nonreal_example))==t*t+6
    assert rank_one==[[F(9,5),F(12,5)],[0,0]] and rank(rank_one)==1
    v1=[[F(3,5)],[F(4,5)]];v2=[[F(-4,5)],[F(3,5)]]
    assert mm(rank_one,v1)==[[3],[0]] and mm(rank_one,v2)==[[0],[0]]
    assert mm(transpose(rank_one),[[0],[1]])==[[0],[0]]
    data=metadata('14-rank-one-four-subspaces.svg')
    assert parse_matrix(data['example'])==rank_one and data['rightNumerators']==[[3,4],[-4,3]]
    assert data['rightDenominator']==5 and data['singularValues']==[3,0] and data['U']==eye(2)
    assert mm([[1,0],[0,-1]],[[3,0],[0,5]])==[[3,0],[0,-5]]

    assert reflection==[[1,0],[0,-1]] and metadata('16-true-false-summary.svg')==dict(counterexample=reflection)
    # Projection and converse identities on several exact symmetric involutions.
    tests=[reflection,eye(3),scale(eye(3),-1),[[F(7,25),F(-24,25)],[F(-24,25),F(-7,25)]]]
    for r in tests:
        I=eye(len(r));zero=scale(I,0)
        assert r==transpose(r) and mm(r,r)==I
        plus=scale([[x+y for x,y in zip(a,b)] for a,b in zip(I,r)],F(1,2))
        minus_p=scale(minus(I,r),F(1,2))
        assert plus==transpose(plus) and mm(plus,plus)==plus and mm(minus_p,minus_p)==minus_p
        assert mm(plus,minus_p)==zero and minus(plus,minus_p)==r
        assert rank(plus)==(len(r)+sum(r[i][i] for i in range(len(r))))/2
        recovered=minus(scale(plus,2),I)
        assert recovered==r and mm(transpose(recovered),recovered)==I
    data=metadata('17-reflection-to-projection.svg')
    assert data==dict(reflection=reflection,plusProjector=[[1,0],[0,0]],minusProjector=[[0,0],[0,1]])
    assert all(s in sections['normality-and-complex-orthogonality'] for s in ['over C','conjugate transpose','arbitrary eigenvectors need not'])
    assert 'no least positive period' in sections['periodic-motion-with-constant-length']
    assert all(s in sections['symmetry-and-positive-semidefiniteness'] for s in ['Hermitian only when c is real','never strictly positive'])
    assert 'not a singular-value diagonal' in sections['what-singular-values-three-and-two-tell-us']
    assert 'not ½R+I' in sections['a-reflection-determines-a-projection']
    assert "'32':'lecture-32-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-32-book.html"' in (ROOT/'lecture-31-book.html').read_text()
    assert 'href="lecture-31-book.html"' in page and 'href="lecture-33-book.html"' in page
    assert 'https://jpeg.org/' not in page
    script=Path('/private/tmp/strang-lecture32-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-32-book.html')],check=True)
    print('PASS: 794 verbatim cues, 17 sections/SVGs and source frames; exact skew eigenpairs, exponential/orbit checks, spectral parameter cases, SVD sign/rank, complementary projectors, navigation, and reader controls.')

if __name__=='__main__':main()
