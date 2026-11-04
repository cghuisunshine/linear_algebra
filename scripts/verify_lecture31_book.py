#!/usr/bin/env python3
"""Verify captions, embedded artifacts, and the actual typeset Lecture 31 matrices."""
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
    page=(ROOT/'lecture-31-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='31')
    raw=(ROOT/'sources/lecture-31.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==755 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-31/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-31-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==755
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-31/figures'
    assert len(list(figures.glob('*.svg')))==17
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-31-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    H=mats('put-the-wavelets-in-columns')[0]
    A,M,B=mats('an-averaging-map-in-two-bases')
    columns=[
        [1,1,1,1,1,1,1,1], [1,1,1,1,-1,-1,-1,-1],
        [1,1,-1,-1,0,0,0,0], [0,0,0,0,1,1,-1,-1],
        [1,-1,0,0,0,0,0,0], [0,0,1,-1,0,0,0,0],
        [0,0,0,0,1,-1,0,0], [0,0,0,0,0,0,1,-1],
    ]
    squared=[8,8,4,4,2,2,2,2]
    diagonal=[[F(squared[i]) if i==j else 0 for j in range(8)] for i in range(8)]
    diagonal_inverse=[[F(1,squared[i]) if i==j else 0 for j in range(8)] for i in range(8)]
    assert H==transpose(columns) and rank(H)==8
    assert mm(transpose(H),H)==diagonal
    HI=mm(diagonal_inverse,transpose(H))
    assert mm(HI,H)==mm(H,HI)==eye(8)
    assert metadata('07-haar-basis-strips.svg')==dict(columns=columns,normsSquared=squared)
    assert metadata('09-haar-matrix.svg')==dict(matrix=H)
    assert metadata('10-normalization-and-inverse.svg')==dict(normsSquared=squared,normalized=False)
    # Verify numerical entries actually visible in the SVG matrix, not just metadata.
    def visible_numbers(name):
        out=[]
        for e in ET.parse(figures/name).getroot().findall('{*}text'):
            value=''.join(e.itertext()).replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+)?',value):out.append(F(value))
        return out
    assert visible_numbers('09-haar-matrix.svg')==[v for row in H for v in row]
    alternating=[1,-1]*4
    coords=[[0],[0],[0],[0],[1],[1],[1],[1]]
    assert mm(H,coords)==[[v] for v in alternating]
    assert metadata('08-alternating-vector.svg')==dict(alternating=alternating,coefficients=[v[0] for v in coords])
    Q=[[float(H[i][j])/sqrt(squared[j]) for j in range(8)] for i in range(8)]
    QQ=mm(transpose(Q),Q)
    assert all(isclose(QQ[i][j],int(i==j),abs_tol=1e-14) for i in range(8) for j in range(8))

    data=metadata('11-numerical-compression.svg')
    p=[[v] for v in data['pixels']];c=mm(HI,p)
    assert data['pixels']==[50,54,50,54,198,202,198,202]
    assert c==[[126],[-74],[0],[0],[-2],[-2],[-2],[-2]]
    assert [v[0] for v in c]==data['rawCoefficients'] and mm(H,c)==p
    a=mm(transpose(Q),p)
    for j in range(8):assert isclose(a[j][0],float(c[j][0])*sqrt(squared[j]),abs_tol=1e-12)
    tau=data['threshold'];assert tau==3
    retained=[j for j,v in enumerate(a) if abs(v[0])>=tau]
    assert retained==data['retained']==[0,1]
    chat=[[c[j][0] if j in retained else 0] for j in range(8)]
    phat=mm(H,chat);assert [v[0] for v in phat]==data['reconstruction']==[52,52,52,52,200,200,200,200]
    squared_error=sum((u[0]-v[0])**2 for u,v in zip(p,phat))
    assert squared_error==data['squaredError']==32
    assert squared_error/8==data['mse']==4 and sqrt(squared_error/8)==data['rmse']==2
    assert sum(squared[j]*(c[j][0]-chat[j][0])**2 for j in range(8))==squared_error
    ahat=[[v[0] if j in retained else 0] for j,v in enumerate(a)]
    assert all(isclose(v[0],w[0],abs_tol=1e-12) for v,w in zip(mm(Q,ahat),phat))
    # In a fixed orthonormal basis, these are the best two retained coefficients by squared error.
    from itertools import combinations
    for kept in combinations(range(8),2):
        error=sum(squared[j]*c[j][0]**2 for j in range(8) if j not in kept)
        assert error>=squared_error
    threshold=lambda z: z if abs(z)>=3 else 0
    assert threshold(2+2)!=threshold(2)+threshold(2)
    assert threshold(3)==3 and threshold(-3)==-3 and threshold(0)==0

    assert A==[[F(1,2),F(1,2)],[F(1,2),F(1,2)]] and M==[[1,1],[1,-1]] and B==[[1,0],[0,0]]
    MI=scale(transpose(M),F(1,2))
    assert mm(MI,M)==mm(M,MI)==eye(2)
    assert mm(A,M)==mm(M,B) and mm(MI,mm(A,M))==B
    assert mm(A,A)==A and rank(A)==rank(B)==1
    x=[[4],[2]];new=mm(MI,x)
    assert new==[[3],[1]] and mm(B,new)==[[3],[0]]
    assert mm(M,mm(B,new))==mm(A,x)==[[3],[3]]
    assert visible_numbers('14-averaging-similarity.svg')==[v for row in A+M+B for v in row]
    assert metadata('14-averaging-similarity.svg')==dict(A=A,M=M,B=B,old=[4,2],new=[3,1],outputOld=[3,3],outputNew=[3,0])
    # Fixed deletion of the six detail components is a linear projection in pixel coordinates.
    keep=[[int(i==j and i<2) for j in range(8)] for i in range(8)]
    filter_matrix=mm(H,mm(keep,HI))
    expected=[[F(1,4) if i//4==j//4 else 0 for j in range(8)] for i in range(8)]
    assert filter_matrix==expected and mm(filter_matrix,filter_matrix)==filter_matrix
    assert mm(HI,mm(filter_matrix,H))==keep
    assert mm(filter_matrix,p)==phat

    # Data budgets and prediction arithmetic are checked against the figure data.
    budget=metadata('01-image-data-budget.svg')
    assert budget==dict(side=512,bitsPerSample=8,pixels=512**2,grayscaleBytes=512**2,threeChannelBytes=3*512**2)
    assert budget['grayscaleBytes']//1024==256 and budget['threeChannelBytes']//1024==768
    assert (512//8)**2==4096 and 4096*64==512**2
    data=metadata('02-constant-image-basis.svg')
    assert [data['rawCoefficient']*v for v in data['constantVector']]==data['samples']==[128]*8
    frames=metadata('06-prediction-and-residual.svg')
    assert all(a+b==c for r,s,t in zip(frames['prediction'],frames['residual'],frames['current']) for a,b,c in zip(r,s,t))
    assert frames['nonzeroResidual']==sum(v!=0 for row in frames['residual'] for v in row)==6

    # The actual displayed cosine patterns come from an orthonormal 8-point DCT-II.
    data=metadata('03-block-transform-patterns.svg');dct=data['matrix']
    assert data['transform']=='orthonormal DCT-II' and data['frequencies']==[[0,0],[0,1],[7,7]]
    from math import cos,pi
    for k in range(8):
        for j in range(8):
            expected=(1/sqrt(8) if k==0 else .5)*cos(pi*k*(2*j+1)/16)
            assert isclose(dct[k][j],expected,abs_tol=1e-14)
    gram=mm(dct,transpose(dct))
    assert all(isclose(gram[i][j],int(i==j),abs_tol=1e-14) for i in range(8) for j in range(8))
    for (u,v),pattern in zip(data['frequencies'],data['patterns']):
        assert all(isclose(pattern[i][j],dct[u][i]*dct[v][j],abs_tol=1e-14) for i in range(8) for j in range(8))
        assert isclose(sum(x*x for row in pattern for x in row),1,abs_tol=1e-14)

    assert all(s in sections['block-transforms-and-frequency-patterns'] for s in ['Baseline JPEG','discrete cosine transform','quantizes','https://www.w3.org/Graphics/JPEG/itu-t81.pdf'])
    assert all(s in sections['still-images-video-and-historical-context'] for s in ['Historical context','1999','not present-day operational guarantees'])
    assert all(s in sections['threshold-and-reconstruct'] for s in ['encoded bitstreams','generally nonlinear','fixed basis'])
    assert all(s in sections['orthogonal-is-not-yet-orthonormal'] for s in ['H⁻¹=D⁻¹Hᵀ','aⱼ=‖hⱼ‖cⱼ','squared lengths are 8'])
    assert 'columns of W are new basis vectors expressed in old coordinates' in manifest['chapters'][11]['caption']
    assert all(s in sections['an-eigenvector-basis-makes-the-matrix-diagonal'] for s in ['diagonalizable','not automatically','not itself an operator'])
    assert "'31':'lecture-31-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-31-book.html"' in (ROOT/'lecture-30-book.html').read_text()
    assert 'href="lecture-30-book.html"' in page and 'href="lecture-32-book.html"' in page
    assert 'https://jpeg.org/jpeg2000/' in page and 'https://jpeg.org/jpeg/' in page
    script=Path('/private/tmp/strang-lecture31-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-31-book.html')],check=True)
    print('PASS: 755 verbatim cues, 17 sections/SVGs and source frames; exact Haar inverse/normalization, threshold error, fixed projections, similarity, DCT patterns, data budgets, navigation, and reader controls.')

if __name__=='__main__':main()
