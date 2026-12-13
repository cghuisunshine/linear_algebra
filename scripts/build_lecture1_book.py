#!/usr/bin/env python3
"""Build the standalone book edition, including every original Lecture 1 cue."""
from base64 import b64encode
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT / 'course.json').read_text())['lectures'][0]
FIGURES = ROOT / 'book/lecture-1/figures'


def matrix(rows):
    return '<mrow><mo fence="true" stretchy="true">[</mo><mtable>'+''.join('<mtr>'+''.join('<mtd>'+('<mi>'+str(v)+'</mi>' if str(v) in ['x','y','z'] else '<mn>'+str(v).replace('-','−')+'</mn>')+'</mtd>' for v in row)+'</mtr>' for row in rows)+'</mtable><mo fence="true" stretchy="true">]</mo></mrow>'


def math(body, label):
    return f'<div class="equation"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="{escape(label,quote=True)}"><mrow>{body}</mrow></math></div>'


M2 = matrix([[2,-1],[-1,2]])
M3 = matrix([[2,-1,0],[-1,2,-1],[0,-3,4]])
eq2 = math(M2+matrix([['x'],['y']])+'<mo>=</mo>'+matrix([[0],[3]]), 'Matrix [2,-1;-1,2] times vector [x;y] equals [0;3].')
eq3 = math(M3+matrix([['x'],['y'],['z']])+'<mo>=</mo>'+matrix([[0],[-1],[4]]), 'Matrix [2,-1,0;-1,2,-1;0,-3,4] times [x;y;z] equals [0;-1;4].')


CHAPTERS = [
 dict(id='three-pictures',start=0,title='One system, three pictures',deck='The row picture, the column picture, and Ax = b.',figure='01-three-pictures.svg',frame=1,frameTime=200,caption='The two-equation example and its matrix form, reconstructed from the board at 2:25–4:20.',kind='Blackboard redraw',notes='''
<p>The central problem of this lecture is to solve a system of linear equations. Strang begins with the square case: <em>n</em> equations in <em>n</em> unknowns. He then presents three ways to see the same problem.</p>
<div class="three-ideas"><div><span>01</span><h3>Row picture</h3><p>Read one equation at a time. Each equation describes a geometric set of possible solutions.</p></div><div><span>02</span><h3>Column picture</h3><p>Read one column at a time. Choose coefficients that combine the columns into the right-hand side.</p></div><div><span>03</span><h3>Matrix form</h3><p>Write all the equations together as <strong>A<strong class="vector">x</strong> = b</strong>.</p></div></div>
<p>The first example is</p><div class="equation plain-equation">2x − y = 0<br>−x + 2y = 3.</div>
<p>The coefficient matrix contains the numbers multiplying the unknowns. The unknowns form a vector, and the right-hand sides form another vector:</p>'''+eq2+'''
<p>Here <em>A</em> is the 2 × 2 matrix, the unknown vector is (x, y)<sup>T</sup>, and <strong>b</strong> is (0, 3)<sup>T</sup>. The next two sections explain what this compact equation means geometrically.</p>'''),
 dict(id='row-picture',start=260.94,title='The row picture: two lines meet',deck='Read one equation at a time and look for the common point.',figure='02-row-picture.svg',frame=14,frameTime=499,caption='The two lines, the sample points, and their common solution, redrawn from the completed board at 8:19.',kind='Blackboard redraw',notes='''
<p>For the first equation, 2x − y = 0, each solution is a point in the xy-plane. Both (0, 0) and (1, 2) satisfy it. All its solutions lie on the line y = 2x.</p>
<p>The second equation, −x + 2y = 3, gives a different line. It passes through (−3, 0) and (−1, 1), the points Strang uses to draw it. It does not pass through the origin, because substituting x = y = 0 gives 0 rather than 3.</p>
<p>A solution of the <em>system</em> must satisfy both equations at once. In the row picture, it must lie on both lines. Their intersection is</p>
<div class="answer">x = 1, &nbsp; y = 2.</div>
<p>Check it directly in the original rows:</p><div class="equation plain-equation">2(1) − 2 = 0<br>−1 + 2(2) = 3.</div>
<p>The two lines tell the same story as the two equations: there is one common point, (1, 2).</p>'''),
 dict(id='column-picture',start=519.679,title='The column picture: build b from columns',deck='A linear combination turns two columns into the desired vector.',figure='03-column-addition.svg',frame=15,frameTime=853,caption='The head-to-tail vector construction, redrawn from the unobstructed board at 14:13. The path uses one first column and two second columns.',kind='Blackboard redraw',notes='''
<p>Now group the x-terms together and the y-terms together. Instead of two separate row equations, read the system as one vector equation:</p>'''+math('<mi>x</mi>'+matrix([[2],[-1]])+'<mo>+</mo><mi>y</mi>'+matrix([[-1],[2]])+'<mo>=</mo>'+matrix([[0],[3]]), 'x times [2;-1] plus y times [-1;2] equals [0;3].')+'''
<p>Call the columns <strong>a₁</strong> = (2, −1)<sup>T</sup> and <strong>a₂</strong> = (−1, 2)<sup>T</sup>. The unknowns x and y are the amounts of those columns needed to make <strong>b</strong>. Multiplying vectors by numbers and adding them is a <em>linear combination</em>.</p>
<p>We already know the right coefficients: x = 1 and y = 2. Start at the origin and draw one copy of a₁. From its tip, add a₂, then add another a₂. The successive endpoints are</p>
<div class="equation path-equation">(0, 0) → (2, −1) → (1, 1) → (0, 3).</div>
<p>The endpoint is precisely b. Entry by entry, 2 + 2(−1) = 0 and −1 + 2(2) = 3.</p>
<h3>What if we allow every x and every y?</h3>
<p>Strang then asks about <em>all</em> combinations of these two columns. For this particular pair, the combinations fill the whole plane. Thus every two-component right-hand side can be reached by choosing suitable coefficients. This broader question will return in three dimensions.</p>'''),
 dict(id='three-planes',start=927.22,title='Three equations become three planes',deck='The row picture continues into three dimensions.',figure='04-three-planes.svg',frame=5,frameTime=1230,caption='A clean parallel projection of the three planes in the 3 × 3 example. The dashed line is the intersection of the first two planes. Board reference: 20:30.',kind='Blackboard redraw · geometric reconstruction',notes='''
<p>The second example has three unknowns:</p><div class="equation plain-equation">2x − y = 0<br>−x + 2y − z = −1<br>−3y + 4z = 4.</div>
<p>Its matrix form is</p>'''+eq3+'''
<p>A single linear equation in x, y, z describes a plane. For example, the second row is satisfied by (1, 0, 0), (0, 0, 1), and (0, −½, 0). These are the three points Strang uses to picture that plane.</p>
<p>The first row also describes a plane: it constrains x and y but leaves z free. The two planes intersect in a line. The third row contributes a third plane, and in this example the three planes meet at one point.</p>
<p>That common point is the solution of the system. The drawing indicates it by P; the next section identifies its coordinates. Strang’s point is that the row picture remains valid, but three intersecting planes are harder to read than two intersecting lines.</p>'''),
 dict(id='three-columns',start=1319.34,title='The third column is already the answer',deck='Choose the combination before doing any elimination.',figure='05-three-columns.svg',frame=16,frameTime=1510,caption='The three column vectors and the choice x = 0, y = 0, z = 1, reconstructed from the board at 25:10. The arrows are shown in parallel projection.',kind='Blackboard redraw',notes='''
<p>Read the same 3 × 3 system by columns:</p>'''+math('<mi>x</mi>'+matrix([[2],[-1],[0]])+'<mo>+</mo><mi>y</mi>'+matrix([[-1],[2],[-3]])+'<mo>+</mo><mi>z</mi>'+matrix([[0],[-1],[4]])+'<mo>=</mo>'+matrix([[0],[-1],[4]]),'x[2;-1;0] + y[-1;2;-3] + z[0;-1;4] = [0;-1;4].')+'''
<p>The right-hand side b is identical to column 3. To produce it, take none of column 1, none of column 2, and one of column 3:</p>
<div class="answer">x = 0, &nbsp; y = 0, &nbsp; z = 1.</div>
<p>So P, the common point of the three planes, is (0, 0, 1). Substitution confirms it: the three left-hand sides become 0, −1, and 4, respectively.</p>
<p>This right-hand side was deliberately chosen to make the column picture easy. Strang notes that a systematic procedure is still needed for general systems; the following lecture introduces elimination.</p>'''),
 dict(id='new-right-hand-side',start=1569.05,title='Keep the columns; change the right-hand side',deck='A second solution for the same coefficient matrix.',figure='06-changed-right-hand-side.svg',frame=17,frameTime=1650,caption='The new right-hand side (1, 1, −3) is column 1 plus column 2. This calculation is developed at 26:09–27:48; board reference at 27:30.',kind='Blackboard redraw',notes='''
<p>Keep A fixed but replace b by the sum of the first two columns:</p>'''+math(matrix([[2],[-1],[0]])+'<mo>+</mo>'+matrix([[-1],[2],[-3]])+'<mo>=</mo>'+matrix([[1],[1],[-3]]),'[2;-1;0] + [-1;2;-3] = [1;1;-3].')+'''
<p>The required combination is now one of column 1, one of column 2, and none of column 3. Therefore the new solution is</p><div class="answer">x = 1, &nbsp; y = 1, &nbsp; z = 0.</div>
<p>Check the rows: 2(1) − 1 = 1; −1 + 2(1) − 0 = 1; and −3(1) + 4(0) = −3.</p>
<p>In the row picture, changing the right-hand sides changes the planes and their common point. In the column picture, the three column vectors stay fixed. Only the target b and the coefficients used to reach it change.</p>'''),
 dict(id='every-right-hand-side',start=1668.73,title='Can the columns reach every b?',deck='The difference between a good square matrix and a singular one.',figure='07-singular-plane.svg',frame=None,caption='Concept illustration of Strang’s spoken singular-case example at 30:35–32:22. It illustrates a₃ = a₁ + a₂; it is not a literal copy of a separate board drawing.',kind='Illustration from the lecture discussion',notes='''
<p>Solving one system leads to a more general question: can A<strong class="vector">x</strong> = b be solved for <em>every</em> right-hand side b?</p>
<p>In three dimensions, the equivalent geometric question is whether the combinations of the three columns fill all of three-dimensional space. Strang says the answer is yes for the matrix in the worked example. He calls such a square matrix <em>non-singular</em> or <em>invertible</em>.</p>
<h3>What can go wrong?</h3>
<p>Suppose instead that all three columns lie in the same plane through the origin. For example, suppose column 3 is the sum of columns 1 and 2. Multiplying these columns by numbers and adding them never takes us outside that plane.</p>
<p>A right-hand side in the plane can be reached. A right-hand side outside it cannot. Thus the system is solvable for some b, but not for every b. That is the singular, non-invertible case described in the lecture.</p>
<aside class="takeaway"><span>The geometric test</span><p>To solve A<strong class="vector">x</strong> = b for every b in three dimensions, the column combinations must fill the whole three-dimensional space.</p></aside>'''),
 dict(id='nine-dimensions',start=1945.74,title='The same question in nine dimensions',deck='The picture becomes hard to draw; the algebraic idea stays the same.',figure=None,notes='''
<p>Imagine nine equations in nine unknowns. A now has nine columns, and each column is a vector with nine components. We are still choosing a linear combination of the columns to reach a prescribed b.</p>
<div class="dimension-panel"><span class="dimension-number">9 × 9</span><div><strong>Nine columns in ℝ⁹</strong><p>Can their combinations reach every nine-component vector b?</p></div></div>
<p>The question does not depend on our ability to draw nine-dimensional space. If the columns supply enough independent directions, their combinations fill the whole space.</p>
<p>But suppose the ninth column simply repeats the eighth. It contributes no new direction. There are then right-hand sides that cannot be reached, just as a plane in three-dimensional space misses points outside it.</p>
<aside class="reading-note"><strong>A precision note.</strong> Strang describes an “eight dimensional plane” as the typical outcome in this example. With a repeated column, the combinations occupy at most eight dimensions; they occupy exactly eight if the remaining eight columns are independent. This clarification is editorial.</aside>'''),
 dict(id='matrix-vector-product',start=2133.16,title='Multiplication means combining columns',deck='Two calculations, one result.',figure='08-matrix-vector.svg',frame=12,frameTime=2350,caption='The final board calculation, redrawn from the clear board at 39:10. Both the column combination and row dot products give (12, 7).',kind='Blackboard redraw',notes='''
<p>The lecture ends by making the column interpretation of A<strong class="vector">x</strong> explicit. Strang uses a new matrix and a new vector:</p>'''+math(matrix([[2,5],[1,3]])+matrix([[1],[2]])+'<mo>=</mo>'+matrix([[12],[7]]),'Matrix [2,5;1,3] times [1;2] equals [12;7].')+'''
<h3>Compute a column at a time</h3>
<p>The vector (1, 2)<sup>T</sup> asks for one copy of the first column and two copies of the second:</p>'''+math('<mn>1</mn>'+matrix([[2],[1]])+'<mo>+</mo><mn>2</mn>'+matrix([[5],[3]])+'<mo>=</mo>'+matrix([[2+10],[1+6]]),'One [2;1] plus two [5;3] equals [12;7].')+'''
<h3>Compute a row at a time</h3>
<p>The first row gives 2·1 + 5·2 = 12. The second gives 1·1 + 3·2 = 7. Strang identifies these row calculations with the dot products studied later in the course.</p>
<p>Both methods agree. The column method also explains the geometry of the system: the entries of the unknown vector tell us how much of each column to take.</p>
<blockquote><p>“A times x is a combination of the columns of A.”</p><cite>Gilbert Strang · Lecture 1, 38:24</cite></blockquote>
<p>If b were (12, 7)<sup>T</sup> for this new matrix, (1, 2)<sup>T</sup> would be the solution of A<strong class="vector">x</strong> = b. The next lecture takes up the systematic method for finding solutions: elimination.</p>'''),
]


def stamp(t):
    n=int(t)
    return f'{n//60}:{n%60:02}'


def image_uri(path):
    mime='image/svg+xml' if path.suffix=='.svg' else 'image/png'
    return f'data:{mime};base64,'+b64encode(path.read_bytes()).decode()


def figure(chapter, number):
    if not chapter.get('figure'): return ''
    uri=image_uri(FIGURES/chapter['figure'])
    ref=''
    if chapter.get('frame'):
        ref_uri=image_uri(ROOT/f'sources/lecture-1-frames/frame-{chapter["frame"]:02}.png')
        ref=f'<details class="source-reference"><summary>Compare with the original board · {stamp(chapter["frameTime"])}</summary><img src="{ref_uri}" alt="Original lecture board at {stamp(chapter["frameTime"])}" loading="lazy" width="480" height="360"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The figure above redraws its mathematical content.</p></details>'
    return f'<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {chapter["kind"]}</span><a href="{uri}" download="{chapter["figure"]}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(chapter["caption"],quote=True)}"><figcaption>{chapter["caption"]}</figcaption>{ref}</figure>'


def transcript(chapter, cues, end):
    paragraphs=[];acc=[]
    for cue in cues:
        acc.append(cue)
        if sum(len(c['text'].split()) for c in acc)>=65 and re.search(r'[.!?]["\')\]]?\s*$',cue['text']):
            paragraphs.append(acc);acc=[]
    if acc:paragraphs.append(acc)
    body=''
    for group in paragraphs:
        spans=' '.join(f'<span class="caption-cue" data-start="{c["start"]}">{escape(c["text"])}</span>' for c in group)
        body+=f'<div class="transcript-paragraph"><time>{stamp(group[0]["start"])}</time><p>{spans}</p></div>'
    if chapter is CHAPTERS[-1]:body+='<p class="caption-end-note">The official MIT caption file ends mid-sentence. Its ending is retained as published.</p>'
    return f'<details class="original-transcript" id="transcript-{chapter["id"]}"><summary><span>Strang’s original transcript</span><span class="transcript-range">{stamp(cues[0]["start"])}–{stamp(end)} · {len(cues)} cues</span></summary><div class="transcript-intro">Official MIT English captions. Wording retained; line breaks reflowed.</div><div class="transcript-body">{body}</div></details>'


def main():
    nav=[];sections=[];figure_number=0;cue_count=0
    for i,chapter in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']
        cues=[c for c in LECTURE['cues'] if chapter['start']<=c['start']<end]
        cue_count+=len(cues)
        if chapter.get('figure'):figure_number+=1
        nav.append(f'<a href="#{chapter["id"]}"><span>{i+1:02}</span>{chapter["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{chapter['id']}" aria-labelledby="heading-{chapter['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(chapter['start'])}–{stamp(end)}</span></div><h2 id="heading-{chapter['id']}">{chapter['title']}</h2><p class="deck">{chapter['deck']}</p></header><div class="study-text">{chapter['notes']}</div>{figure(chapter,figure_number)}{transcript(chapter,cues,end)}</section>''')
    assert cue_count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-1-book.html').read_text()
    page=page.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-1-book.html').write_text(page,encoding='utf-8')
    (ROOT/'book/lecture-1/manifest.json').write_text(json.dumps({'title':LECTURE['title'],'source':LECTURE['url'],'video':LECTURE['videoUrl'],'captionSource':LECTURE['captionUrl'],'captionSha256':LECTURE['captionSha256'],'cueCount':cue_count,'chapters':[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS]},indent=2))
    print(f'Built lecture-1-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {figure_number} redraws, {cue_count} original caption cues.')


if __name__=='__main__':main()
