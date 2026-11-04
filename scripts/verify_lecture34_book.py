#!/usr/bin/env python3
"""Verify Lecture 34's source fidelity, visible mathematics, figures and controls."""
from pathlib import Path
from base64 import b64decode
from hashlib import sha256
from fractions import Fraction as F
from html.parser import HTMLParser
import json,re,subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import mm,transpose
from verify_lecture26_book import CaptionBook
from verify_lecture27_book import matrices,det

ROOT=Path(__file__).resolve().parents[1]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def sub(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,t):return [[v*t for v in r] for r in a]
def power(a,k):
    out=eye(len(a))
    for _ in range(k):out=mm(out,a)
    return out
def column(v):return [[F(z)] for z in v]
def rational(a):return [[F(v) for v in row] for row in a]

def main():
    page=(ROOT/'lecture-34-book.html').read_text()
    lecture=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='34')
    raw=(ROOT/'sources/lecture-34.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=CaptionBook();p.feed(page)
    class Tags(HTMLParser):
        def handle_starttag(self,tag,attrs):
            assert re.fullmatch('[a-z][a-z0-9-]*',tag),f'Malformed HTML tag: {tag}'
    Tags().feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==667 and len(p.chapters)==19
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==38 and all(src.startswith('data:image/') for src in p.images)
    manifest=json.loads((ROOT/'book/lecture-34/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-34-frames/timestamps.json').read_text())
    assert manifest['source']==lecture['url'] and manifest['video']==lecture['videoUrl']
    assert manifest['captionSource']==lecture['captionUrl']
    assert manifest['captionSha256']==lecture['captionSha256'] and manifest['cueCount']==667
    assert [ch['id'] for ch in manifest['chapters']]==p.chapters
    assert p.captions==[ch['caption'] for ch in manifest['chapters']]
    figures=ROOT/'book/lecture-34/figures'
    assert len(list(figures.glob('*.svg')))==19
    for i,ch in enumerate(manifest['chapters']):
        image=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        frame=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        assert image==(figures/ch['figure']).read_bytes()
        root=ET.fromstring(image)
        # SVG coordinates must be decimal numbers, not Python Fraction strings.
        for el in root.iter():
            for attr in ['x','y','x1','y1','x2','y2','cx','cy','r','width','height']:
                if attr in el.attrib:float(el.attrib[attr])
        name=f'frame-{ch["frame"]:02}.png'
        assert frame.startswith(b'\x89PNG\r\n\x1a\n') and frame==(ROOT/'sources/lecture-34-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
        assert ch['start']<=ch['frameTime']<(manifest['chapters'][i+1]['start'] if i+1<19 else lecture['duration'])
    assert not re.search(r'__[A-Z_]+__',page)
    assert not re.search(r'<(?:script|link)\b[^>]*(?:src|href)=["\']https?://',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices(sections[id])
    def metadata(name):return json.loads(ET.parse(figures/name).getroot().find('.//{*}metadata[@id="mathematics"]').text)
    def visible_numbers(name):
        out=[]
        for el in ET.parse(figures/name).getroot().findall('{*}text'):
            value=''.join(el.itertext()).replace('−','-')
            if re.fullmatch(r'-?\d+(?:/\d+|\.\d+)?',value):out.append(F(value))
        return out
    def flat(a):return [v for row in a for v in row]

    # The rendered examples realize every rank permitted by the hypotheses.
    A1,A=mats('construct-both-rank-examples')
    assert A1==[[0],[1],[0]] and A==[[0,0],[1,0],[0,1]]
    G=mats('the-column-gram-matrix')[0];H=mats('the-row-gram-matrix')[0]
    assert mm(transpose(A),A)==G==eye(2)
    assert mm(A,transpose(A))==H==[[0,0,0],[0,1,0],[0,0,1]]
    assert det(G)==1 and det(H)==0 and mm(H,H)==H
    assert mm(transpose(A),column([1,0,0]))==[[0],[0]]
    for c in [[0,0],[2,-3],[F(1,2),F(2,7)]]:
        for t in [-2,0,5]:assert mm(transpose(A),column([t,*c]))==column(c)
    assert metadata('02-column-space-examples.svg')==dict(A1=A1,A2=A)
    assert metadata('03-column-gram.svg')['gram']==G
    assert metadata('04-row-gram.svg')['gram']==H
    assert visible_numbers('02-column-space-examples.svg')==flat(A1+A)
    assert visible_numbers('03-column-gram.svg')==flat(A+G)
    assert visible_numbers('04-row-gram.svg')==flat(H)
    # A column relation provides nonuniqueness only for consistent systems.
    dependent=[[1,1,0],[0,1,1],[2,5,3]];z=column([1,-1,1])
    assert mm(dependent,z)==column([0,0,0])
    for t in [-4,0,F(2,3)]:
        xp=column([3,1,2]);assert mm(dependent,sub(xp,scale(z,t)))==mm(dependent,xp)

    M=mats('markov-eigenvalues-from-structure')[0]
    assert M==[[F(1,5),F(2,5),F(3,10)],[F(2,5),F(1,5),F(3,10)],[F(2,5),F(2,5),F(2,5)]]
    assert all(v>=0 for row in M for v in row)
    assert mm([[1,1,1]],M)==[[1,1,1]]
    x0=column([1,1,-2]);x1=column([3,3,4]);xm=column([1,-1,0])
    assert mm(M,x0)==column([0,0,0]) and mm(M,x1)==x1 and mm(M,xm)==scale(xm,F(-1,5))
    assert det(M)==0 and sum(M[i][i] for i in range(3))==F(4,5)
    assert det([[x0[i][0],x1[i][0],xm[i][0]] for i in range(3)])!=0
    u0=column([0,10,0])
    assert sub(sub(x1,scale(x0,-2)),scale(xm,5))==u0
    for k in range(1,12):
        uk=mm(power(M,k),u0)
        assert uk==sub(x1,scale(xm,5*F(-1,5)**k))
        assert sum(v[0] for v in uk)==10 and all(v[0]>=0 for v in uk)
        if k<=4:assert column(metadata('11-markov-modes.svg')['iterates'][k-1])==uk
    assert rational(metadata('10-markov-eigenvalues.svg')['A'])==M
    assert visible_numbers('10-markov-eigenvalues.svg')==flat(M)
    pi=column([F(3,10),F(3,10),F(2,5)]);limit=mm(pi,[[1,1,1]])
    assert mm(M,limit)==limit and mm(limit,M)==limit and mm(limit,limit)==limit
    assert max(abs(v) for row in sub(power(M,12),limit) for v in row)<F(1,10**8)
    assert metadata('12-markov-steady-state.svg')['steadyState']==[3,3,4]

    P=mats('projection-onto-a-line')[0];a=column([4,-3]);h=column([3,4])
    assert P==scale(mm(a,transpose(a)),F(1,25))
    assert mm(P,a)==a and mm(P,h)==[[0],[0]] and transpose(P)==P and mm(P,P)==P
    assert rational(metadata('13-line-projector.svg')['projector'])==P
    assert visible_numbers('13-line-projector.svg')==flat(P)
    S,L,B=mats('reconstruct-a-matrix-from-eigenpairs')
    Sinv=[[F(-1,3),F(2,3)],[F(2,3),F(-1,3)]]
    assert mm(S,Sinv)==eye(2) and mm(S,mm(L,Sinv))==B==[[4,-2],[2,-1]]
    assert mm(B,column([1,2]))==[[0],[0]] and mm(B,column([2,1]))==column([6,3])
    assert visible_numbers('14-matrix-from-eigenpairs.svg')==flat(S+L+B)
    assert metadata('14-matrix-from-eigenpairs.svg')['A']==B
    C=mats('which-matrices-are-gram-matrices')[0]
    assert C!=transpose(C) and metadata('15-gram-obstruction.svg')['counterexample']==C
    J=mats('orthogonal-eigenvectors-over-the-complex-numbers')[0]
    assert J==[[0,-1],[1,0]] and transpose(J)==scale(J,-1) and mm(transpose(J),J)==eye(2)
    zp=[[1],[-1j]];zm=[[1],[1j]]
    assert mm(J,zp)==scale(zp,1j) and mm(J,zm)==scale(zm,-1j)
    assert sum(x[0].conjugate()*y[0] for x,y in zip(zp,zm))==0
    assert sum(x[0]*y[0] for x,y in zip(zp,zm))==2

    T,b=mats('least-squares-coefficients-and-normal-equations');pfit,e=mats('fitted-vector-residual-and-line')
    assert T==[[1,0],[1,1],[1,2]] and b==column([3,4,1])
    G=mm(transpose(T),T);rhs=mm(transpose(T),b);x=column([F(11,3),-1])
    assert G==[[3,3],[3,5]] and rhs==column([8,6]) and det(G)==6
    assert mm(G,x)==rhs and mm(T,x)==pfit and sub(b,pfit)==e
    assert pfit==column([F(11,3),F(8,3),F(5,3)])
    assert e==column([F(-2,3),F(4,3),F(-2,3)]) and mm(transpose(T),e)==[[0],[0]]
    norm=lambda v:sum(row[0]**2 for row in v)
    assert norm(e)==F(8,3)
    for trial in [column([0,0]),column([3,1]),column([F(1,7),F(-2,3)])]:
        assert norm(sub(b,mm(T,trial)))==norm(e)+norm(sub(pfit,mm(T,trial)))
    h=column([1,-2,1]);assert mm(transpose(T),h)==[[0],[0]] and e==scale(h,F(-2,3))
    data=metadata('17-least-squares-system.svg')
    assert data['A']==T and data['b']==b and rational(data['solution'])==x
    data=metadata('18-line-fit.svg')
    assert rational(data['fitted'])==pfit and rational(data['residual'])==e and F(data['squaredResidual'])==norm(e)
    assert visible_numbers('17-least-squares-system.svg')==flat(T+b+x)
    assert metadata('19-zero-fit.svg')['leftNullVector']==[1,-2,1]
    assert 'when it has one, it has infinitely many' in sections['a-column-relation-destroys-uniqueness']
    assert 'conjugate transpose' in sections['orthogonal-eigenvectors-over-the-complex-numbers']
    assert 'k≥1' in sections['powers-and-decaying-modes']
    assert 'Lowercase p' in sections['fitted-vector-residual-and-line']
    assert 'r&lt;m=3' in sections['infer-rank-from-solvability']
    for name in ['index.html','web/tutorial.html']:
        assert "'34':'lecture-34-book.html'" in (ROOT/name).read_text()
    for name in ['lecture-33-book.html','web/lecture-33-book.html']:
        assert 'href="lecture-34-book.html"' in (ROOT/name).read_text()
    assert 'href="lecture-33-book.html"' in page and 'Return to the full course' in page
    script=Path('/private/tmp/strang-lecture34-book-check.js');script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    subprocess.run(['node',str(ROOT/'scripts/verify_book_controls.js'),str(ROOT/'lecture-34-book.html')],check=True)
    print('PASS: 667 verbatim cues; 19 sections, SVGs, and original frames; exact rank/Gram, Markov, projection, eigenpair, complex-orthogonality and least-squares checks; offline assets, navigation and reader controls.')

if __name__=='__main__':main()
