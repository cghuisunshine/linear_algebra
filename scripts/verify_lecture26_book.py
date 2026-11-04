#!/usr/bin/env python3
"""Check source preservation and the mathematics in the generated Lecture 26 book."""
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
from fractions import Fraction
from math import pi,cos,sin,log2
import cmath
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book,mm,transpose

ROOT=Path(__file__).resolve().parents[1]
FIGURES=ROOT/'book/lecture-26/figures'
def adjoint(a):return [[complex(v).conjugate() for v in col] for col in zip(*a)]
def scale(a,t):return [[v*t for v in row] for row in a]
def identity(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def scalar(s):
    s=s.replace('−','-').replace(' ','')
    if re.fullmatch(r'-?\d+',s):return int(s)
    if re.fullmatch(r'(?:-?\d+[+-])?-?(?:\d+)?i',s):
        return complex(s.replace('i','j'))
    return s
def matrices(section):
    out=[]
    for markup in re.findall(r'<math\b.*?</math>',section,re.S):
        root=ET.fromstring(markup)
        for table in root.findall('.//{*}mtable'):
            out.append([[scalar(''.join(cell.itertext())) for cell in row] for row in table])
    return out
def svg(name):return ET.parse(FIGURES/name).getroot()
def metadata(name,id):return json.loads(svg(name).find(f'.//{{*}}metadata[@id="{id}"]').text)
def svg_text(name):return [''.join(e.itertext()) for e in svg(name).findall('{*}text')]

class CaptionBook(Book):
    def __init__(self):
        super().__init__();self.captions=[];self.in_caption=False
    def handle_starttag(self,tag,attrs):
        super().handle_starttag(tag,attrs)
        if tag=='figcaption':self.in_caption=True;self.captions.append('')
    def handle_data(self,data):
        super().handle_data(data)
        if self.in_caption:self.captions[-1]+=data
    def handle_endtag(self,tag):
        super().handle_endtag(tag)
        if tag=='figcaption':self.in_caption=False

def main():
    page=(ROOT/'lecture-26-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='26')
    raw=(ROOT/'sources/lecture-26.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==745 and len(p.chapters)==17
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==34 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-26/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-26-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==745
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']], 'Figure captions must survive HTML parsing, including < signs'
    assert len(list(FIGURES.glob('*.svg')))==17
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(FIGURES/ch['figure']).read_bytes();ET.fromstring(image)
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n')
        assert frame==(ROOT/'sources/lecture-26-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<17 else lecture['duration'])
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])

    z=mats('complex-length-needs-conjugation')[0]
    assert z==[[1],[1j]]
    assert mm(transpose(z),z)==[[0]] and mm(adjoint(z),z)==[[2]]
    y=[[1],[1]]
    assert mm(adjoint(y),z)==[[1+1j]] and mm(adjoint(z),y)==[[1-1j]]
    H=mats('hermitian-matrices')[0]
    assert H==[[2,3+1j],[3-1j,5]] and adjoint(H)==H and transpose(H)!=H
    assert H[0][0]*H[1][1]-H[0][1]*H[1][0]==0 and H[0][0]+H[1][1]==7
    z0=[[-3-1j],[2]];z7=[[2],[3-1j]]
    assert mm(H,z0)==[[0],[0]] and mm(H,z7)==scale(z7,7)
    assert mm(adjoint(z0),z7)==[[0]]
    hermitian=metadata('04-hermitian-example.svg','hermitian-example')
    assert [[scalar(str(v)) for v in row] for row in hermitian['matrix']]==H
    assert hermitian['eigenvalues']==[0,7]

    F=mats('the-four-point-matrix')[0]
    assert F==[[1,1,1,1],[1,1j,-1,-1j],[1,-1,1,-1],[1,-1j,-1,1j]]
    assert F==[[1j**(j*k) for k in range(4)] for j in range(4)]
    assert transpose(F)==F and adjoint(F)!=F
    assert mm(adjoint(F),F)==scale(identity(4),4)
    U=scale(F,Fraction(1,2));inverse=scale(adjoint(F),Fraction(1,4))
    assert mm(adjoint(U),U)==identity(4) and mm(U,adjoint(U))==identity(4)
    assert mm(F,inverse)==identity(4) and mm(inverse,F)==identity(4)
    four=metadata('08-fourier-four.svg','fourier-four')
    assert [[scalar(str(v)) for v in row] for row in four['matrix']]==F
    assert four['sign']=='positive' and four['normalized'] is False
    # Check the visible matrix entries too, independently of SVG metadata.
    visible=svg_text('08-fourier-four.svg')[3:19]
    assert [scalar(v) for v in visible]==[v for row in F for v in row]
    f1,f3=mats('fourier-column-orthogonality')
    assert f1==[[row[1]] for row in F] and f3==[[row[3]] for row in F]
    assert mm(transpose(f1),f3)==[[4]] and mm(adjoint(f1),f3)==[[0]]

    P=mats('separate-even-and-odd-inputs')[0]
    assert P==[[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]]
    assert mm(transpose(P),P)==identity(4)
    block=[[1,1,0,0],[1,-1,0,0],[0,0,1,1],[0,0,1,-1]]
    B=[[1,0,1,0],[0,1,0,1j],[1,0,-1,0],[0,1,0,-1j]]
    assert mm(B,mm(block,P))==F
    symbolic=mats('the-sparse-fourier-factorization')
    assert symbolic==[[['I','D'],['I','-D']],[['Fₘ',0],[0,'Fₘ']]]
    E,O,DO,out=mats('twiddle-factors-and-the-butterfly')
    x=[[1],[2],[3],[4]];F2=[[1,1],[1,-1]]
    assert E==mm(F2,[[1],[3]])==[[4],[-2]]
    assert O==mm(F2,[[2],[4]])==[[6],[-2]]
    assert DO==mm([[1,0],[0,1j]],O)==[[6],[-2j]]
    assert out==[[10],[-2-2j],[-2],[-2+2j]]==mm(F,x)==mm(B,mm(block,mm(P,x)))
    assert mm(inverse,out)==x
    worked=metadata('14-twiddle-butterfly.svg','worked-transform')
    assert worked['input']==[v[0] for v in x] and worked['even']==[v[0] for v in E] and worked['odd']==[v[0] for v in O]
    assert [scalar(v) for v in worked['output']]==[v[0] for v in out]
    perm=metadata('13-even-odd-permutation.svg','even-odd-order')
    assert perm==dict(n=8,order=[0,2,4,6,1,3,5,7])
    bit=metadata('15-recursion-and-bit-reversal.svg','bit-reversal')
    assert bit==dict(n=8,order=[int(f'{i:03b}'[::-1],2) for i in range(8)])

    # Verify the drawn roots against the mathematical unit circle and SVG nodes.
    geom=metadata('07-roots-of-unity.svg','root-geometry')
    assert geom['n']==6 and geom['origin']==[390,355] and geom['radius']==175
    dots=[e for e in svg('07-roots-of-unity.svg').findall('{*}circle') if e.attrib.get('r')=='6']
    assert len(dots)==6
    for k,(point,node) in enumerate(zip(geom['points'],dots)):
        expected=[390+175*cos(2*pi*k/6),355-175*sin(2*pi*k/6)]
        actual=[float(node.attrib['cx']),float(node.attrib['cy'])]
        assert all(abs(a-b)<1e-5 for a,b in zip(point,expected))
        assert all(abs(a-b)<1e-5 for a,b in zip(actual,expected))

    # An independent recursive sum checks all output signs/order at larger sizes.
    def fft(v):
        n=len(v)
        if n==1:return v
        e,o=fft(v[::2]),fft(v[1::2]);w=cmath.exp(2j*pi/n)
        return [e[j]+w**j*o[j] for j in range(n//2)]+[e[j]-w**j*o[j] for j in range(n//2)]
    for n in [2,4,6,8,16]:
        w=cmath.exp(2j*pi/n)
        assert abs(w**n-1)<1e-12
        assert abs(w*w-cmath.exp(2j*pi/(n//2)))<1e-12
        for a in range(n):
            for b in range(n):
                total=sum(w**(j*(b-a)) for j in range(n))
                assert abs(total-(n if a==b else 0))<1e-10
        if n==6:continue  # Pure radix two recurses fully for powers of two.
        vector=[complex(k-3,(k*k)%5) for k in range(n)]
        direct=[sum(w**(j*k)*vector[k] for k in range(n)) for j in range(n)]
        assert max(abs(a-b) for a,b in zip(fft(vector),direct))<1e-10

    def products(n):return 0 if n==1 else 2*products(n//2)+n//2
    def additions(n):return 0 if n==1 else 2*additions(n//2)+n
    for pwr in range(11):
        n=2**pwr
        assert products(n)==n*pwr//2 and additions(n)==n*pwr
    counts=metadata('17-fft-savings.svg','operation-counts')
    assert counts==dict(n=1024,dense=1024**2,twiddle=products(1024),additions=additions(1024),ratio='204.8')
    assert Fraction(counts['dense'],counts['twiddle'])==Fraction(counts['ratio'])
    assert all(t in sections['normalization-and-inverse'] for t in ['FₙᴴFₙ=nI','Fₙ⁻¹=(1/n)Fₙᴴ','F₄ᴴ/4'])
    assert all(t in sections['why-the-count-is-n-log-n'] for t in ['nominal count of complex multiplications','n log₂n','including multiplication by trivial twiddle factors'])
    assert 'An arbitrary unitary matrix need not' in sections['a-thousand-point-transform']
    assert "'26':'lecture-26-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-26-book.html"' in (ROOT/'lecture-25-book.html').read_text()
    assert 'href="lecture-25-book.html"' in page and 'href="lecture-27-book.html"' in page
    script=Path('/private/tmp/strang-lecture26-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-26-book.html')],check=True)
    print('PASS: 745 verbatim cues, 17 sections/SVGs and source frames; complex norms, Hermitian eigenpairs, Fourier orthogonality/inverse, exact four-point FFT factorization and example, root geometry, recursive transforms, permutations, operation counts, navigation, and reader controls.')

if __name__=='__main__':main()
