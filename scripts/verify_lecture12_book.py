#!/usr/bin/env python3
"""Check Lecture 12's rendered incidence, cycle, tree, and equilibrium mathematics."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from fetch_lectures import parse_vtt
from verify_lecture4_book import Book, matrices_in_math, mm, transpose
from verify_lecture6_book import rref

ROOT=Path(__file__).resolve().parents[1]
FIGURES=ROOT/'book/lecture-12/figures'

def rank(a):return len(rref(a)[1]) if a else 0
def svg_numbers(name):
    root=ET.parse(FIGURES/name).getroot()
    return [F(e.text) for e in root.findall('{*}text') if re.fullmatch(r'-?\d+',e.text or '')]
def flat(a):return [v for row in a for v in row]

def main():
    page=(ROOT/'lecture-12-book.html').read_text()
    lecture=json.loads((ROOT/'course.json').read_text())['lectures'][11]
    raw=(ROOT/'sources/lecture-12.vtt').read_bytes()
    assert sha256(raw).hexdigest()==lecture['captionSha256']
    assert parse_vtt(raw.decode('utf-8-sig'))==lecture['cues']
    p=Book();p.feed(page)
    assert p.cues==[[c['start'],c['text']] for c in lecture['cues']]
    assert len(p.cues)==763 and len(p.chapters)==16
    assert len(p.ids)==len(set(p.ids)) and all(x in p.ids for x in p.fragments)
    assert len(p.images)==32
    manifest=json.loads((ROOT/'book/lecture-12/manifest.json').read_text())
    times=json.loads((ROOT/'sources/lecture-12-frames/timestamps.json').read_text())
    assert manifest['cueCount']==763 and [c['id'] for c in manifest['chapters']]==p.chapters
    assert len(list(FIGURES.glob('*.svg')))==16
    for i,ch in enumerate(manifest['chapters']):
        svg=b64decode(p.images[2*i].split(',',1)[1],validate=True)
        png=b64decode(p.images[2*i+1].split(',',1)[1],validate=True)
        ET.fromstring(svg)
        assert svg==(FIGURES/ch['figure']).read_bytes()
        name=f'frame-{ch["frame"]:02}.png'
        assert png.startswith(b'\x89PNG\r\n\x1a\n')
        assert png==(ROOT/'sources/lecture-12-frames'/name).read_bytes()
        assert times[name]==ch['frameTime']
    assert all(src.startswith('data:image/') for src in p.images)
    assert not re.search(r'__(?:CHAPTER_NAV|BOOK_CHAPTERS|CAPTION_HASH)__',page)
    assert lecture['url'] in page and 'https://creativecommons.org/licenses/by-nc-sa/4.0/' in page
    sections=dict(re.findall(r'<section class="chapter" id="([^"]+)".*?</header>(.*?)</section>',page,re.S))
    def mats(id):return matrices_in_math(sections[id])

    A=mats('incidence-matrix')[0][0]
    assert A==[[-1,1,0,0],[0,-1,1,0],[-1,0,1,0],[-1,0,0,1],[0,0,-1,1]]
    assert sum(v!=0 for row in A for v in row)==10
    assert all(sum(row)==0 for row in A)
    assert rank(A)==3 and rref(A)[1]==[0,1,2]
    assert [x+y for x,y in zip(A[0],A[1])]==A[2]
    assert svg_numbers('02-incidence-matrix.svg')==flat(A)

    # Compare the actual arrow endpoints and edge labels with the displayed matrix.
    root=ET.parse(FIGURES/'01-directed-network.svg').getroot()
    nodes={int(e.attrib['data-node']):(float(e.attrib['cx']),float(e.attrib['cy'])) for e in root.findall('.//{*}circle')}
    assert set(nodes)=={1,2,3,4}
    edges=[]
    for e in root.findall('.//{*}line'):
        if 'data-edge' not in e.attrib:continue
        k,u,v=(int(e.attrib[key]) for key in ('data-edge','data-tail','data-head'))
        edges.append((u,v))
        assert A[k-1][u-1]==-1 and A[k-1][v-1]==1
        x1,y1=nodes[u];x2,y2=nodes[v]
        # Arrows are trimmed at node circles, preserving direction and collinearity.
        dx,dy=x2-x1,y2-y1
        for keyx,keyy in [('x1','y1'),('x2','y2')]:
            x,y=float(e.attrib[keyx]),float(e.attrib[keyy])
            assert abs((x-x1)*dy-(y-y1)*dx)<.001
            assert 0<(x-x1)*dx+(y-y1)*dy<dx*dx+dy*dy
        assert (float(e.attrib['x2'])-float(e.attrib['x1']))*dx+(float(e.attrib['y2'])-float(e.attrib['y1']))*dy>0
        assert 'marker-end' in e.attrib
    assert edges==[(1,2),(2,3),(1,3),(1,4),(3,4)]

    ones=[[1],[1],[1],[1]]
    assert mm(A,ones)==[[0]]*5 and len(A[0])-rank(A)==1
    Ag=mats('ground-a-node')[0][0]
    assert Ag==[row[:3] for row in A] and rank(Ag)==3
    assert svg_numbers('06-grounding.svg')==flat(Ag)
    for deleted in range(4):assert rank([row[:deleted]+row[deleted+1:] for row in A])==3
    AT=mats('transpose-and-left-nullspace')[0][0]
    assert AT==transpose(A) and rank(AT)==3 and rref(AT)[1]==[0,1,3]
    assert svg_numbers('07-transpose.svg')==flat(AT)
    z1,z2=mats('loop-current-basis')[0]
    Z=transpose([flat(z1),flat(z2)])
    assert z1==[[1],[1],[-1],[0],[0]] and z2==[[0],[0],[1],[-1],[1]]
    assert mm(AT,Z)==[[0,0]]*4 and rank(Z)==len(A)-rank(A)==2
    assert svg_numbers('10-loop-basis.svg')==flat(z1)+flat(z2)
    outside=mats('outer-loop-is-dependent')[0][0]
    assert outside==[[a[0]+b[0]] for a,b in zip(z1,z2)]==[[1],[1],[0],[-1],[1]]
    assert mm(AT,outside)==[[0]]*4
    for alpha,beta in [(1,0),(0,1),(-2,7),(F(1,3),F(-4,5))]:
        y=mm(Z,[[alpha],[beta]])
        assert y==[[alpha],[alpha],[-alpha+beta],[-beta],[beta]]
        assert mm(AT,y)==[[0]]*4
    assert mm(transpose(Z),A)==[[0]*4]*2
    assert rank(transpose(Z))==2 and 5-rank(transpose(Z))==rank(A)
    tree=mats('spanning-tree')[0][0]
    assert tree==[A[i] for i in (0,1,3)] and rank(tree)==3
    assert all(sum(row)==0 for row in tree)

    # Every edge subset tests the component-aware rank/cycle formulas and forest rule.
    for count in range(6):
        for subset in combinations(range(5),count):
            parent=list(range(4))
            acyclic=True
            def find(a):
                while parent[a]!=a:a=parent[a]
                return a
            for k in subset:
                u,v=edges[k]
                if find(u-1)==find(v-1):acyclic=False
                parent[find(u-1)]=find(v-1)
            components=len({find(i) for i in range(4)})
            sub=[A[i] for i in subset];r=rank(sub)
            assert r==4-components
            cycles=len(sub)-r
            assert 4-len(sub)+cycles==components
            assert (r==len(sub))==acyclic

    x,e,f=mats('sources-and-grounding')[0]
    assert x==[[5],[4],[3],[0]] and e==[[-1],[-1],[-2],[-5],[-3]] and f==[[8],[0],[0],[-8]]
    assert mm(A,x)==e and mm(AT,e)==f and sum(flat(f))==0 and x[3]==[0]
    assert svg_numbers('15-source-equation.svg')==flat(x)+flat(e)+flat(f)
    L=mats('symmetric-network-matrix')[0][0]
    assert L==mm(AT,A)==[[3,-1,-1,-1],[-1,2,-1,0],[-1,-1,3,-1],[-1,0,-1,2]]
    assert L==transpose(L) and mm(L,x)==f and mm(L,ones)==[[0]]*4 and rank(L)==3
    assert svg_numbers('16-network-laplacian.svg')==flat(L)
    for k in range(4):
        grounded=[[v for j,v in enumerate(row) if j!=k] for i,row in enumerate(L) if i!=k]
        assert rank(grounded)==3
    weights=[F(1,2),2,3,F(4,3),5]
    C=[[weights[i] if i==j else 0 for j in range(5)] for i in range(5)]
    K=mm(AT,mm(C,A))
    assert K==transpose(K) and rank(K)==3 and mm(K,ones)==[[0]]*4
    assert mm(transpose(x),mm(K,x))[0][0]==sum(weights[i]*e[i][0]**2 for i in range(5))>0
    # Reversing any reference arrow leaves AᵀCA unchanged.
    for k in range(5):
        flipped=[[(-v if i==k else v) for v in row] for i,row in enumerate(A)]
        assert mm(transpose(flipped),mm(C,flipped))==K

    rows={name:re.sub('<[^>]+>',' ',body) for name,body in re.findall(r'<tr data-space="([^"]+)">(.*?)</tr>',page,re.S)}
    assert set(rows)=={'column','null','row','left'}
    for name,ambient,dimension in [('column','R⁵','3'),('null','R⁴','1'),('row','R⁴','3'),('left','R⁵','2')]:
        assert ambient in rows[name] and rows[name].strip().endswith(dimension)
    assert all(s in page for s in ['n − c','independent cycles','forest','y = −CAx','displaced or overlapping','positive definite'])
    assert "'12':'lecture-12-book.html'" in (ROOT/'index.html').read_text()
    assert 'href="lecture-12-book.html"' in (ROOT/'lecture-11-book.html').read_text()
    assert 'href="lecture-11-book.html"' in page and 'href="lecture-13-book.html"' in page
    script=Path('/private/tmp/strang-lecture12-book-check.js')
    script.write_text(re.findall(r'<script>(.*?)</script>',page,re.S)[-1])
    subprocess.run(['node','--check',str(script)],check=True)
    print('PASS: 763 verbatim cues, 16 sections, 16 embedded SVG figures and board references; graph arrows and incidence entries, all four spaces, loop basis, spanning tree, component-aware Euler count, grounded source calculation, weighted Laplacian, orientation invariance, navigation, and JavaScript syntax.')

if __name__=='__main__':main()
