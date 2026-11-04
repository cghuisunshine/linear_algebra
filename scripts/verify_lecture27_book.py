#!/usr/bin/env python3
"""Verify source preservation and the positive-definiteness mathematics in Lecture 27."""
from pathlib import Path
from base64 import b64decode
from hashlib import sha256
from fractions import Fraction as F
from math import sqrt,isclose
import json,re,subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import mm,transpose
from verify_lecture26_book import CaptionBook

ROOT=Path(__file__).resolve().parents[1]
FIGURES=ROOT/'book/lecture-27/figures'
def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*v*det([row[:j]+row[j+1:] for row in a[1:]]) for j,v in enumerate(a[0]))
def form(a,v):return mm(transpose(v),mm(a,v))[0][0]
def scale(a,t):return [[v*t for v in row] for row in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def svg(name):return ET.parse(FIGURES/name).getroot()
def metadata(name,id):return json.loads(svg(name).find(f'.//{{*}}metadata[@id="{id}"]').text)
def visible_numbers(name):
    out=[]
    for e in svg(name).findall('{*}text'):
        s=''.join(e.itertext()).replace('−','-')
        if re.fullmatch(r'-?\d+(?:/\d+)?',s):out.append(F(s))
    return out
def matrices(section):
    def parse(e):
        tag=e.tag.split('}')[-1]
        if tag=='mfrac':return parse(e[0])/parse(e[1])
        s=''.join(e.itertext()).replace('−','-')
        try:return F(s)
        except ValueError:return s
    out=[]
    for markup in re.findall(r'<math\b.*?</math>',section,re.S):
        for table in ET.fromstring(markup).findall('.//{*}mtable'):
            out.append([[parse(cell[0]) for cell in row] for row in table])
    return out

def main():
    page=(ROOT/'lecture-27-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='27')
    raw=(ROOT/'sources/lecture-27.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==766 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-27/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-27-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==766
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(FIGURES/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-27-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])
    assert mats('four-tests-for-positive-definiteness')==[[['a','b'],['b','c']]]
    assert mats('the-entry-must-exceed-eighteen')==[[[2,6],[6,'c']]]
    A18,v=mats('the-semidefinite-borderline')
    A7=mats('a-negative-direction-disproves-positivity')[0]
    A20=mats('c-twenty-passes-the-tests')[0]
    assert A18==[[2,6],[6,18]] and A7==[[2,6],[6,7]] and A20==[[2,6],[6,20]]
    assert v==[[-3],[1]] and mm(A18,v)==[[0],[0]]
    assert det(A18)==0 and sum(A18[i][i] for i in range(2))==20
    assert mm(A18,[[1],[3]])==[[20],[60]]
    assert form(A7,[[1],[-1]])==-3 and form(A7,[[1],[0]])==2
    assert mm(A7,[[2],[3]])==[[22],[33]] and mm(A7,[[3],[-2]])==[[-6],[4]]
    assert det(A7)==-22 and det(A20)==4 and sum(A20[i][i] for i in range(2))==22
    for c in [F(-5),F(7),F(18),F(19),F(20),F(181,10)]:
        a=[[2,6],[6,c]]
        assert det(a)==2*(c-18)
        for x,y in [(F(1),F(-1)),(F(-3),F(1)),(F(2,3),F(-4,7)),(F(0),F(0))]:
            assert form(a,[[x],[y]])==2*x*x+12*x*y+c*y*y==2*(x+3*y)**2+(c-18)*y*y
    L,U,D=mats('completing-squares-is-elimination')
    assert L==[[1,0],[3,1]] and U==[[2,6],[0,2]] and D==[[2,0],[0,2]]
    assert mm(L,U)==A20 and mm(D,transpose(L))==U and mm(L,mm(D,transpose(L)))==A20
    for c in [7,18,19,20]:
        Dc=[[2,0],[0,c-18]]
        assert mm(L,mm(Dc,transpose(L)))==[[2,6],[6,c]]
    H,H7,H20=mats('the-two-variable-hessian-test')
    assert H==[['fₓₓ','fₓᵧ'],['fᵧₓ','fᵧᵧ']]
    assert H7==scale(A7,2) and H20==scale(A20,2)
    assert det(H7)==-88 and det(H20)==16
    assert visible_numbers('03-semidefinite-border.svg')==[v for row in A18 for v in row]
    assert visible_numbers('05-negative-direction.svg')==[v for row in A7 for v in row]
    assert visible_numbers('07-positive-tests.svg')==[v for row in A20 for v in row]
    # Exact roots of A20 in Q(sqrt13): 11±3sqrt13 have sum 22 and product 4.
    assert 11**2-3**2*13==4 and 2*11==22 and 11**2>9*13

    T=mats('three-by-three-minors-and-pivots')[0]
    assert T==[[2,-1,0],[-1,2,-1],[0,-1,2]]
    minors=[F(1)]+[det([row[:k] for row in T[:k]]) for k in [1,2,3]]
    pivots=[minors[k]/minors[k-1] for k in [1,2,3]]
    assert minors==[1,2,3,4] and pivots==[2,F(3,2),F(4,3)]
    assert visible_numbers('14-tridiagonal-tests.svg')==[v for row in T for v in row]
    L3,D3=mats('three-variable-quadratic-and-squares')
    assert L3==[[1,0,0],[F(-1,2),1,0],[0,F(-2,3),1]]
    assert D3==[[2,0,0],[0,F(3,2),0],[0,0,F(4,3)]]
    assert mm(L3,mm(D3,transpose(L3)))==T and det(L3)==1
    for x1,x2,x3 in [(F(1),F(2),F(3)),(F(-3),F(1),F(7)),(F(1,2),F(-2,3),F(4,7))]:
        v=[[x1],[x2],[x3]]
        assert form(T,v)==2*(x1-x2/2)**2+F(3,2)*(x2-F(2,3)*x3)**2+F(4,3)*x3*x3
        assert form(T,v)==form(D3,mm(transpose(L3),v))>0

    # Exact arithmetic in Q(sqrt2); each pair represents a+b sqrt2.
    def q(a):return a if isinstance(a,tuple) else (F(a),F(0))
    def add(a,b):a,b=q(a),q(b);return a[0]+b[0],a[1]+b[1]
    def mul(a,b):a,b=q(a),q(b);return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def qm(a,b):
        out=[]
        for row in a:
            outrow=[]
            for col in transpose(b):
                z=q(0)
                for x,y in zip(row,col):z=add(z,mul(x,y))
                outrow.append(z)
            out.append(outrow)
        return out
    def radical(v):return {'√2':q((F(0),F(1))),'-√2':q((F(0),F(-1)))}.get(v,q(v) if isinstance(v,F) else None)
    vectors=mats('three-eigenvalues-and-their-directions')
    assert vectors==[[[1],['√2'],[1]],[[1],[0],[-1]],[[1],['-√2'],[1]]]
    ev=[(F(2),F(-1)),q(2),(F(2),F(1))]
    exact=[[[radical(v[0])] for v in col] for col in vectors]
    for col,lam in zip(exact,ev):
        assert qm(T,col)==[[mul(lam,v[0])] for v in col]
    normalizers=[q(F(1,2)),(F(0),F(1,2)),q(F(1,2))]
    cols=[[[mul(v[0],a)] for v in col] for col,a in zip(exact,normalizers)]
    Q=transpose([[v[0] for v in col] for col in cols]);QT=transpose(Q)
    Lambda=[[ev[i] if i==j else q(0) for j in range(3)] for i in range(3)]
    assert qm(QT,Q)==[[q(v) for v in row] for row in eye(3)]
    assert qm(Q,qm(Lambda,QT))==[[q(v) for v in row] for row in T]
    data=metadata('15-tridiagonal-eigenpairs.svg','tridiagonal-eigenvectors')
    assert data['vectors']==[['1','√2','1'],['1','0','−1'],['1','−√2','1']]
    assert data['eigenvalues']==['2−√2','2','2+√2']

    # Read actual numerical data retained with the four plotted artifacts.
    for name,a in [('06-saddle-surface.svg',A7),('08-bowl-surface.svg',A20)]:
        data=metadata(name,'plot-data')
        assert data['kind']=='surface' and data['matrix']==a and len(data['samples'])==49
        for x,y,z in data['samples']:assert isclose(z,form(a,[[x],[y]]),abs_tol=1e-12)
        assert len(svg(name).findall('.//{*}path'))>100
    data=metadata('11-level-set-comparison.svg','plot-data')
    assert data['kind']=='conics' and [r['matrix'] for r in data['records']]==[A20,A7]
    assert [len(r['curves']) for r in data['records']]==[1,2]
    for r in data['records']:
        for curve in r['curves']:
            assert len(curve)>100
            for x,y in curve:assert isclose(form(r['matrix'],[[x],[y]]),1,abs_tol=1e-11)
    data=metadata('17-principal-axis-ellipsoid.svg','plot-data')
    lambdas=[2-sqrt(2),2,2+sqrt(2)]
    assert data['kind']=='ellipsoid' and data['matrix']==T and data['coordinates']=='principal'
    assert all(isclose(a,b,abs_tol=1e-14) for a,b in zip(data['eigenvalues'],lambdas))
    for lam,axis in zip(lambdas,data['semiaxes']):assert isclose(axis*axis*lam,1,abs_tol=1e-14)
    for v in data['samples']:assert isclose(sum(l*x*x for l,x in zip(lambdas,v)),1,abs_tol=1e-12)
    assert data['semiaxes'][0]>data['semiaxes'][1]>data['semiaxes'][2]>0
    assert 'Hessian equals A for the alternative convention' in sections['the-positive-quadratic-is-a-bowl']
    assert all(s in sections['the-second-derivative-test-in-many-variables'] for s in ['Sufficient, not necessary','x⁴+y⁴','inconclusive','C²'])
    assert all(s in sections['principal-axes-and-ellipsoid-lengths'] for s in ['semiaxis aᵢ=1/√λᵢ','squared semiaxis length','principal coordinates'])
    assert "'27':'lecture-27-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-27-book.html"' in (ROOT/'lecture-26-book.html').read_text()
    assert 'href="lecture-26-book.html"' in page and 'href="lecture-28-book.html"' in page
    script=Path('/private/tmp/strang-lecture27-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-27-book.html')],check=True)
    print('PASS: 766 verbatim cues, 17 sections/SVGs with source frames; exact positivity thresholds, quadratic forms, Hessians, LDLᵀ factors, Q(sqrt2) eigenpairs, plotted surfaces/conics/ellipsoid, axis lengths, navigation, and reader controls.')

if __name__=='__main__':main()
