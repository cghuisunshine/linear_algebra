#!/usr/bin/env python3
"""Verify Lecture 11's retained transcript, rendered examples, and graph distances."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from collections import deque
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose
from verify_lecture6_book import rref

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT/'book/lecture-11/figures'

def rank(a): return len(rref(a)[1])
def add(a,b): return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def flatten(a): return [v for row in a for v in row]
def is_symmetric(a): return a == transpose(a)
def is_upper(a): return all(a[i][j] == 0 for i in range(len(a)) for j in range(i))

def svg_matrices(name, count):
    # Read the actual matrix numerals in drawing order; labels are nonnumeric.
    root = ET.parse(FIGURES/name).getroot()
    vals = [int(e.text) for e in root.findall('.//{*}text') if re.fullmatch(r'-?\d+', e.text or '')]
    assert len(vals) == count*9
    return [[vals[k+i:k+i+3] for i in (0,3,6)] for k in range(0,len(vals),9)]

def graph_distances(name):
    root = ET.parse(FIGURES/name).getroot()
    points = [(float(e.attrib['cx']), float(e.attrib['cy'])) for e in root.findall('{*}circle')]
    def near(x,y):
        matches=[i for i,(a,b) in enumerate(points) if abs(x-a)<.02 and abs(y-b)<.02]
        assert len(matches)==1
        return matches[0]
    adj=[set() for _ in points]
    for e in root.findall('{*}line'):
        a=near(float(e.attrib['x1']),float(e.attrib['y1']))
        b=near(float(e.attrib['x2']),float(e.attrib['y2']))
        adj[a].add(b);adj[b].add(a)
    distances=[]
    for source in range(len(points)):
        dist={source:0};q=deque([source])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if v not in dist:dist[v]=dist[u]+1;q.append(v)
        distances.append(dist)
    return adj,distances

def main():
    page=(ROOT/'lecture-11-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][10]
    raw=(ROOT/'sources/lecture-11.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==687 and len(p.chapters)==16
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==32
    counts=[0,0]
    for src in p.images:
        assert src.startswith('data:image/')
        data=b64decode(src.split(',',1)[1],validate=True)
        if src.startswith('data:image/svg+xml'):ET.fromstring(data);counts[0]+=1
        else:assert data.startswith(b'\x89PNG\r\n\x1a\n');counts[1]+=1
    assert counts==[16,16]
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices_in_math(sections[id])

    # Independence, spanning, and intersection of bases actually drawn in SVG.
    standard=svg_matrices('02-coordinate-basis.svg',9)
    sym=svg_matrices('03-symmetric-basis.svg',6)
    assert rank(transpose([flatten(a) for a in standard]))==9
    assert all(sum(flatten(a))==1 for a in standard)
    assert len({tuple(flatten(a)) for a in standard})==9
    assert all(is_symmetric(a) for a in sym)
    assert rank(transpose([flatten(a) for a in sym]))==6
    upper=[a for a in standard if is_upper(a)]
    diagonal=[a for a in standard if is_upper(a) and is_symmetric(a)]
    combined=transpose([flatten(a) for a in sym+upper])
    assert len(upper)==6 and len(diagonal)==3 and rank(combined)==9
    assert 6+6-rank(combined)==len(diagonal)

    P,Q,total=mats('union-and-sum')[0]
    assert is_symmetric(P) and is_upper(Q)
    assert add(P,Q)==total and not is_symmetric(total) and not is_upper(total)
    # Independently check the symbolic decomposition for distinct/rational entries.
    markup=ET.fromstring(re.findall(r'<math\b.*?</math>',sections['sum-is-all-matrices'],re.S)[0])
    displayed=[[[''.join(cell.itertext()) for cell in row] for row in table] for table in markup.findall('.//{*}mtable')]
    assert displayed==[[['a','b','c'],['d','e','f'],['g','h','i']],[['0','d','g'],['d','0','h'],['g','h','0']],[['a','b−d','c−g'],['0','e','f−h'],['0','0','i']]]
    for values in [range(1,10),[F(i,7) for i in range(-4,5)]]:
        a,b,c,d,e,f,g,h,i=values
        original=[[a,b,c],[d,e,f],[g,h,i]]
        symmetric=[[0,d,g],[d,0,h],[g,h,0]]
        triangular=[[a,b-d,c-g],[0,e,f-h],[0,0,i]]
        assert add(symmetric,triangular)==original
        assert is_symmetric(symmetric) and is_upper(triangular)

    A,u,vrow=mats('rank-one-outer-product')[0]
    assert A==[[1,4,5],[2,8,10]] and mm(u,vrow)==A and rank(A)==1
    assert rank(u)==rank(vrow)==1
    # Build a nontrivial rank-two factorization and expand it into outer products.
    C=[[1,2],[0,1],[1,-1]];B=[[1,0,3,2],[0,1,-2,4]]
    product=mm(C,B)
    blocks=[mm([[row[k]] for row in C],[B[k]]) for k in range(2)]
    assert rank(product)==2 and all(rank(a)==1 for a in blocks)
    assert add(*blocks)==product
    first,second,identity=mats('rank-constraints-not-subspaces')[0]
    assert rank(first)==rank(second)==1 and rank(identity)==2 and add(first,second)==identity
    P=[[int(i==j and i<4) for j in range(17)] for i in range(5)]
    Q=[[int(i==j and 1<=i<=4) for j in range(17)] for i in range(5)]
    assert rank(P)==rank(Q)==4 and rank(add(P,Q))==5

    row=mats('zero-sum-nullspace')[0][0]
    basis=mats('zero-sum-nullspace')[1]
    N=transpose([flatten(s) for s in basis])
    assert row==[[1,1,1,1]] and rank(row)==1
    assert N==[[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1]]
    assert mm(row,N)==[[0,0,0]] and rank(N)==3 and len(row[0])-rank(row)==3
    for a,b,c in [(0,0,0),(-2,3,5),(F(1,3),F(-2,5),F(7,9))]:
        x=mm(N,[[a],[b],[c]])
        assert x==[[-a-b-c],[a],[b],[c]] and mm(row,x)==[[0]]
    assert rank(transpose(row))==1 and len(row)-rank(row)==0
    rows={name:re.sub('<[^>]+>',' ',body) for name,body in re.findall(r'<tr data-space="([^"]+)">(.*?)</tr>',page,re.S)}
    assert set(rows)=={'row','null','column','left'}
    assert 'R⁴' in rows['row'] and 'R⁴' in rows['null']
    assert 'R¹' in rows['column'] and '∅' in rows['left']
    assert all(text in page for text in ['empty set','complex coefficients','real-valued solution space','universal bound','not a direct sum'])

    adj,dist=graph_distances('15-nodes-edges.svg')
    assert len(adj)==5 and sum(map(len,adj))==12 and dist[0][2]==2
    adj,dist=graph_distances('16-small-world.svg')
    assert len(adj)==16 and sum(len(a) for a in adj[:8])==16 and sum(len(a) for a in adj[8:])==18
    assert dist[0][4]==4 and dist[8][12]==1
    assert all(dist[i+8][j+8]<=dist[i][j] for i in range(8) for j in range(8))

    manifest=json.loads((ROOT/'book/lecture-11/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-11-frames/timestamps.json').read_text())
    assert manifest['cueCount']==687 and [ch['id'] for ch in manifest['chapters']]==p.chapters
    figures=sorted(FIGURES.glob('*.svg'));assert len(figures)==16
    for f in figures:ET.parse(f)
    for ch,src in zip(manifest['chapters'],p.images[::2]):
        name=f'frame-{ch["frame"]:02}.png'
        assert times[name]==ch['frameTime'] and (ROOT/'sources/lecture-11-frames'/name).is_file()
        assert b64decode(src.split(',',1)[1])==(FIGURES/ch['figure']).read_bytes()
    assert "'11':'lecture-11-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-11-book.html"' in (ROOT/'lecture-10-book.html').read_text()
    assert 'href="lecture-10-book.html"' in page and 'href="lecture-12-book.html"' in page
    script=Path('/private/tmp/strang-lecture11-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 687 verbatim cues, 16 sections, 16 embedded SVG figures and board references; matrix bases, intersection/sum dimensions, decomposition, rank counterexamples, outer products, nullspace basis, graph distances, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
