#!/usr/bin/env python3
"""Verify Lecture 20's inverse formula, Cramer ratios, and coordinate geometry."""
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
FIGURES=ROOT/'book/lecture-20/figures'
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
    page=(ROOT/'lecture-20-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][19]
    raw=(ROOT/'sources/lecture-20.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==837 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-20/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-20-frames/timestamps.json').read_text())
    assert manifest['cueCount']==837 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-20-frames'/name).read_bytes()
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
    def det(a):
        a=[list(map(F,row)) for row in a];n=len(a);result=F(1)
        for j in range(n):
            pivot=next((i for i in range(j,n) if a[i][j]),None)
            if pivot is None:return F(0)
            if pivot!=j:a[j],a[pivot]=a[pivot],a[j];result=-result
            d=a[j][j];result*=d
            for i in range(j+1,n):
                factor=a[i][j]/d;a[i]=[x-factor*y for x,y in zip(a[i],a[j])]
        return result
    def minor(a,i,j):return [[v for col,v in enumerate(row) if col!=j] for r,row in enumerate(a) if r!=i]
    def cofactors(a):return [[(-1)**(i+j)*det(minor(a,i,j)) for j in range(len(a))] for i in range(len(a))]
    def inverse(a):
        n=len(a);out,_=rref([list(row)+identity(n)[i] for i,row in enumerate(a)])
        assert [row[:n] for row in out]==identity(n)
        return [row[n:] for row in out]
    def replace_column(a,j,b):return [[b[i][0] if k==j else v for k,v in enumerate(row)] for i,row in enumerate(a)]
    def numeric(id):return [a for group in mats(id) for a in group if all(isinstance(v,F) for v in flat(a))]
    def svg(name):return ET.parse(FIGURES/name).getroot()
    def numbers(name):
        out=[]
        for e in svg(name).findall('{*}text'):
            s=(e.text or '').replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',s):out.append(F(s))
        return out
    def metadata(name,id):return json.loads(svg(name).find(f'{{*}}metadata[@id="{id}"]').text)
    original,numerator=mats('recognize-the-two-by-two-inverse')[0]
    assert original==[['a','b'],['c','d']] and numerator==[['d','-b'],['-c','a']]
    markup=re.findall(r'<math\b.*?</math>',sections['recognize-the-two-by-two-inverse'],re.S)[0]
    root=ET.fromstring(markup)
    assert root.find('.//{*}msup')[0].find('{*}mtable') is not None
    C,CT=mats('transpose-the-cofactor-matrix')[0]
    assert C==[['d','-c'],['-b','a']] and CT==transpose(C)==numerator
    assert 'Cⱼᵢ/det A' in sections['transpose-the-cofactor-matrix']
    assert 'ei − fh' in sections['the-algebra-behind-the-inverse']
    diagonal=re.findall(r'<math\b.*?</math>',sections['the-diagonal-products'],re.S)[0]
    root=ET.fromstring(diagonal)
    assert ''.join(root.find('.//{*}munderover').itertext())=='∑k=1n'
    assert [''.join(e.itertext()) for e in root.findall('.//{*}msub')][-2:]==['aik','Cjk']
    repeated=mats('the-off-diagonal-products')[0][0]
    assert repeated==[['a','b'],['a','b']]
    family,numer=mats('changing-one-entry')[0][0],mats('changing-one-entry')[1][0]
    assert family==[['2+t',1],[3,4]] and numer==[[4,-1],[-3,'2+t']]
    assert '5 + 4t' in sections['changing-one-entry'] and 't = −5/4' in sections['changing-one-entry']
    for t in [F(0),F(1),F(-5,4),F(-2),F(1,7)]:
        Mt=[[2+t,1],[3,4]];Nt=[[4,-1],[-3,2+t]]
        assert det(Mt)==5+4*t and Nt==transpose(cofactors(Mt))
        assert mm(Mt,Nt)==scale(identity(2),5+4*t)
        if det(Mt):assert scale(Nt,1/det(Mt))==inverse(Mt)
    A,b,adj,b_again,x=numeric('solve-ax-equals-b')
    assert A==[[2,1],[3,4]] and b==b_again==[[1],[2]]
    assert det(A)==5 and adj==transpose(cofactors(A))==[[4,-1],[-3,2]]
    assert adj!=cofactors(A) and x==[[F(2,5)],[F(1,5)]]
    assert mm(A,x)==b and mm(adj,b)==[[2],[1]] and x==mm(inverse(A),b)
    assert numbers('07-solution-vector.svg')==flat(A)+flat(b)+[2,1,F(2,5),F(1,5)]
    B1,B2=numeric('cramers-rule-replaces-a-column')
    assert B1==replace_column(A,0,b)==[[1,1],[2,4]]
    assert B2==replace_column(A,1,b)==[[2,1],[3,2]]
    assert [det(B1),det(B2)]==[2,1]
    assert [[det(B)/det(A)] for B in [B1,B2]]==x
    assert numbers('08-cramers-rule.svg')==flat(B1)+flat(B2)
    # Exact indexed proof, including singular matrices where division is unavailable.
    rng=random.Random(20)
    examples=[[[1,2],[2,4]],[[0,0],[0,0]],[[1,0,2],[0,1,3],[1,1,5]]]
    for n in range(1,6):
        for _ in range(9):examples.append([[F(rng.randrange(-3,4)) for j in range(n)] for i in range(n)])
    for M in examples:
        n=len(M);D=det(M);C=cofactors(M);adjM=transpose(C)
        assert mm(M,adjM)==mm(adjM,M)==scale(identity(n),D)
        for i in range(n):
            for j in range(n):
                if i==j:continue
                repeated=[list(row) for row in M];repeated[j]=list(M[i])
                assert det(repeated)==0 and cofactors(repeated)[j]==C[j]
                assert sum(M[i][k]*C[j][k] for k in range(n))==0
        rhs=[[F(rng.randrange(-3,4))] for i in range(n)]
        for j in range(n):
            replaced=replace_column(M,j,rhs)
            assert [cofactors(replaced)[i][j] for i in range(n)]==[C[i][j] for i in range(n)]
            assert det(replaced)==sum(C[i][j]*rhs[i][0] for i in range(n))
        for t in [F(2),F(-1,2)]:
            assert cofactors(scale(M,t))==scale(C,t**(n-1))
            assert det(scale(M,t))==t**n*D
        if D:
            actual_inverse=inverse(M)
            assert actual_inverse==scale(adjM,1/D)
            cramer=[[det(replace_column(M,j,rhs))/D] for j in range(n)]
            assert mm(M,cramer)==rhs and cramer==mm(actual_inverse,rhs)
    box=numeric('a-box-from-the-rows')[0]
    assert box==[[2,0,0],[1,2,0],[0,1,3]] and det(box)==12
    data=metadata('10-row-edge-box.svg','box-geometry')
    assert data['rows']==box and data['volume']==abs(det(box))==12
    projected=mm(box,transpose(data['projection']))
    assert projected==data['projectedEdges']==[[180,0],[160,-80],[35,-250]]
    origin=data['origin']
    expected=[]
    from itertools import product
    for bits in product([0,1],repeat=3):
        start=[origin[k]+sum(bits[i]*projected[i][k] for i in range(3)) for k in range(2)]
        for i in range(3):
            if not bits[i]:expected.append(tuple(start+[start[k]+projected[i][k] for k in range(2)]))
    actual=[tuple(F(e.attrib[k]) for k in ['x1','y1','x2','y2']) for e in svg('10-row-edge-box.svg').findall('{*}line')[:12]]
    assert actual==expected
    I=numeric('the-identity-gives-a-unit-cube')[0]
    assert I==identity(3) and det(I)==1
    qs=metadata('12-orthogonal-volume.svg','orthogonal-examples')
    assert [det(Q) for Q in qs]==[1,-1]
    assert all(mm(transpose(Q),Q)==identity(3) for Q in qs)
    arrows=[e for e in svg('12-orthogonal-volume.svg').findall('{*}line') if 'marker-end' in e.attrib]
    assert len(arrows)==6
    for k,Q in enumerate(qs):
        projected=mm(Q,[[105,0],[48,-38],[0,-112]])
        actual=[[F(e.attrib['x2'])-F(e.attrib['x1']),F(e.attrib['y2'])-F(e.attrib['y1'])] for e in arrows[3*k:3*k+3]]
        assert actual==projected
    for t in [F(0),F(2),F(-3,2)]:
        stretched=[row[:] for row in box];stretched[0]=[t*v for v in stretched[0]]
        assert det(stretched)==t*det(box)
        assert abs(det(stretched))==abs(t)*abs(det(box))
    assert metadata('13-edge-scaling.svg','edge-scales')==[1,2]
    # Signed linearity cannot be replaced by additivity of absolute values.
    data=metadata('14-signed-linearity.svg','signed-area-example')
    u,v,up=data['u'],data['v'],data['uPrime'];usum=[a+b for a,b in zip(u,up)]
    assert data['sum']==usum
    values=[det([u,v]),det([up,v]),det([usum,v])]
    assert values==data['determinants']==[4,-2,2]
    assert values[2]==values[0]+values[1] and abs(values[2])!=abs(values[0])+abs(values[1])
    edge_rows=numeric('area-of-a-parallelogram')[0]
    assert edge_rows==[[3,1],[1,2]] and det(edge_rows)==5
    for name,is_triangle in [('15-parallelogram-area.svg',False),('16-origin-triangle.svg',True)]:
        data=metadata(name,'plane-geometry')
        assert data['u']==edge_rows[0] and data['v']==edge_rows[1] and data['triangle']==is_triangle
        assert data['scale']==100 and data['origin']==[160,555]
        poly=svg(name).findall('{*}polygon')[-1]
        vertices=[[0,0],edge_rows[0],edge_rows[1]] if is_triangle else [[0,0],edge_rows[0],[4,3],edge_rows[1]]
        expected=[(160+100*x,555-100*y) for x,y in vertices]
        actual=[tuple(map(F,p.split(','))) for p in poly.attrib['points'].split()]
        assert actual==expected
    symbolicM,edge_difference,M=mats('three-arbitrary-triangle-vertices')[0][0],mats('three-arbitrary-triangle-vertices')[1][0],numeric('three-arbitrary-triangle-vertices')[0]
    assert symbolicM==[['x₁','y₁',1],['x₂','y₂',1],['x₃','y₃',1]]
    assert edge_difference==[['x₂-x₁','y₂-y₁'],['x₃-x₁','y₃-y₁']]
    assert M==[[2,1,1],[5,2,1],[3,3,1]] and det(M)==5
    data=metadata('17-translated-triangle.svg','triangle-geometry')
    assert data['augmented']==M and data['vertices']==[row[:2] for row in M] and F(data['area'])==F(5,2)
    assert numbers('17-translated-triangle.svg')==flat(M)
    p1,p2,p3=data['vertices']
    differences=[[a-b for a,b in zip(p,p1)] for p in [p2,p3]]
    assert differences==edge_rows and abs(det(M))/2==abs(det(differences))/2==F(5,2)
    actual=[tuple(map(F,p.split(','))) for p in svg('17-translated-triangle.svg').find('{*}polygon').attrib['points'].split()]
    assert actual==[(90+85*x,460-85*y) for x,y in data['vertices']]
    for _ in range(16):
        points=[[F(rng.randrange(-5,6)) for j in range(2)] for i in range(3)]
        augmented=[point+[1] for point in points]
        edges=[[a-b for a,b in zip(p,points[0])] for p in points[1:]]
        assert det(augmented)==det(edges)
        shift=[F(3,2),F(-7,3)]
        translated=[[x+s for x,s in zip(p,shift)]+[1] for p in points]
        assert det(translated)==det(augmented)
        reversed_order=[augmented[1],augmented[0],augmented[2]]
        assert det(reversed_order)==-det(augmented)
    assert all(s in page for s in ['ordinary volume','signed area','absolute value','adjugate','column j','not completed','editorial'])
    assert "'20':'lecture-20-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-20-book.html"' in (ROOT/'lecture-19-book.html').read_text()
    assert 'href="lecture-19-book.html"' in page and 'href="lecture-21-book.html"' in page
    script=Path('/private/tmp/strang-lecture20-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 837 verbatim cues, 17 sections and SVGs with source references; exact adjugate identities, perturbations, Cramer ratios, projected box edges, orthogonal signs, signed linearity, triangle areas and translations, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
