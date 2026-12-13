#!/usr/bin/env python3
"""Build Lecture 6's illustrated edition with every official caption preserved."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT / 'course.json').read_text())['lectures'][5]
FIGURES = ROOT / 'book/lecture-6/figures'
A = [[1, 1, 2], [2, 1, 3], [3, 1, 4], [4, 1, 5]]
C1 = [[1], [2], [3], [4]]
C2 = [[1], [1], [1], [1]]
C3 = [[2], [3], [4], [5]]
NULL = [[1], [1], [-1]]

CHAPTERS = [
dict(id='closure-and-subspaces', start=0, title='Keep every linear combination inside the space',
 deck='A plane or line through zero can be a subspace of R³.',
 figure='01-subspace-geometry.svg', frame=1, frameTime=265,
 kind='Reconstruction of the board geometry',
 caption='The lecture begins with a plane P and a line L through the origin in R³. Their drawings represent infinite sets. Board reference: 4:25.',
 notes='''<p>Lecture 6 develops two subspaces associated with a matrix: its column space and its nullspace. It begins by recalling the rule that makes a set of vectors a vector space.</p>
<p>Adding vectors in the set must keep the result in the set. Multiplying by any real scalar must do the same. Together, these requirements say that all linear combinations stay inside:</p>'''+eq('v, w in S &nbsp; ⇒ &nbsp; cv + dw in S for all real c, d.')+'''
<p>For a nonempty subset of Rⁿ with the usual operations, this is the subspace test. The algebraic rules for addition and scalar multiplication are inherited from Rⁿ.</p>
<p>Strang sketches a plane through the origin and a line through the origin in R³. Adding vectors within the plane stays in the plane, and any scalar multiple remains there. The same checks work for the line.</p>
<p>Both sets must contain the zero vector. Their drawings have finite extent on the board, but the plane and line continue indefinitely. The next questions ask what happens when we combine these two subspaces as sets.</p>'''),
dict(id='union-can-fail', start=280.54, title='A union can fail the addition test',
 deck='A vector from the plane plus one from the line may leave both.',
 figure='02-union-counterexample.svg', frame=2, frameTime=435,
 kind='Board argument with coordinate illustration',
 caption='For the pictured line L outside the plane P, the union P ∪ L is not a subspace. The coordinate vectors in the redraw make the spoken counterexample explicit. Board reference: 7:15.',
 notes='''<p>The union P ∪ L contains every vector in P or in L, including vectors in both. It does not automatically include sums of vectors taken from the two different sets.</p>
<p>In the lecture’s picture, L is not contained in P. Choose a nonzero vector from L and a suitable vector from P. Their sum lies off the plane and off the line. It is outside their union, so addition is not closed.</p>
<p>For a concrete version, take P to be the plane z = 0 and L to be the vertical axis:</p>'''+eq('v = (1, 0, 0)ᵀ ∈ P, &nbsp; w = (0, 0, 1)ᵀ ∈ L,<br>v + w = (1, 0, 1)ᵀ ∉ P ∪ L.')+'''
<p>The sum has nonzero z, so it is outside P. It has nonzero x, so it is outside L. This one failed sum is enough to rule out a subspace.</p>
<aside class="reading-note"><strong>Illustrative coordinates and scope.</strong> The vectors above give coordinates to the lecture’s geometric argument. A union does not always fail: if one subspace is contained in the other, their union is simply the larger subspace. The pictured line and plane do not have that containment.</aside>'''),
dict(id='intersection-is-a-subspace', start=441.85, title='An intersection always remains a subspace',
 deck='Vectors must satisfy both sets of requirements.',
 figure='03-intersection.svg', frame=3, frameTime=690,
 kind='Blackboard argument with proof layout',
 caption='P ∩ L is {0} in the drawing. The general argument proves that S ∩ T is a subspace whenever S and T are subspaces of the same ambient space. Board reference: 11:30.',
 notes='''<p>The intersection P ∩ L consists of vectors belonging to both sets. Since the pictured line crosses the plane only at the origin, their intersection is {0}. The zero vector alone is a valid subspace.</p>
<p>The same principle works for any two subspaces S and T of a common vector space. They both contain zero, so their intersection is nonempty.</p>
<p>Take v and w in S ∩ T. Both vectors lie in S, so v + w lies in S. Both also lie in T, so the same sum lies in T. Therefore it is in the intersection.</p>
<p>Scalar multiplication works the same way: if v is in both subspaces, then cv is in both for every real c.</p>'''+eq('v, w ∈ S ∩ T &nbsp; ⇒ &nbsp; cv + dw ∈ S and cv + dw ∈ T<br>⇒ cv + dw ∈ S ∩ T.')+'''
<p>Intersection adds requirements but preserves closure. This gives a general way to build a subspace from existing subspaces.</p>'''),
dict(id='the-column-space-example', start=697.98, title='Build the column space of a four-by-three matrix',
 deck='The columns have four components, so their space lies in R⁴.',
 figure='04-matrix-columns.svg', frame=4, frameTime=885,
 kind='Blackboard redraw',
 caption='The lecture’s matrix has columns (1, 2, 3, 4), (1, 1, 1, 1), and (2, 3, 4, 5). Their combinations define C(A). Board reference: 14:45.',
 notes='''<p>The matrix used throughout the rest of the lecture is</p>'''+math('<mi>A</mi><mo>=</mo>'+mat(A), 'A equals [1,1,2;2,1,3;3,1,4;4,1,5].')+'''
<p>Call its columns a₁, a₂, and a₃. Each is in R⁴ because each contains four entries. Taking every real linear combination gives the column space:</p>'''+eq('C(A) = { x₁a₁ + x₂a₂ + x₃a₃ : x₁, x₂, x₃ ∈ R }.')+'''
<p>The three columns by themselves do not make a subspace. Their multiples, sums, and all other combinations must be included. The column space is the smallest subspace containing them.</p>
<p>Adding two combinations gives another combination, and multiplying a combination by a scalar gives another one. This verifies closure.</p>
<p>Three vectors cannot span all of R⁴. Strang first asks this as an intuitive question, then investigates how much smaller this particular column space is. The answer will depend on relations among the columns.</p>'''),
dict(id='which-right-hand-sides', start=960.97, title='Ask which right-hand sides can be reached',
 deck='Four equations in three unknowns cannot be solved for every b.',
 figure='05-reachable-right-hand-sides.svg', frame=5, frameTime=1190,
 kind='Blackboard system with mapping diagram',
 caption='The system Ax = b has a three-component input x and a four-component right-hand side b. The question is which b can be produced. Board reference: 19:50.',
 notes='''<p>The abstract definition of column space has a concrete purpose: understanding when a linear system has a solution. Here the system is</p>'''+eq('x₁ + x₂ + 2x₃ = b₁<br>2x₁ + x₂ + 3x₃ = b₂<br>3x₁ + x₂ + 4x₃ = b₃<br>4x₁ + x₂ + 5x₃ = b₄.')+'''
<p>There are three unknowns and four equations. Each choice of x produces a vector Ax in R⁴, but those outputs do not fill all of R⁴. Consequently, arbitrary choices of b need not be possible.</p>
<p>Having more equations than unknowns does not make every system inconsistent. Some right-hand sides do work. The question is to identify exactly which ones.</p>
<p>The column picture says what an input does: its three entries are weights on the three columns. A solution is a set of weights that produces the requested b.</p>
<aside class="takeaway"><span>The question to answer</span><p>For this fixed A, which vectors b can be written as Ax for some x?</p></aside>'''),
dict(id='easy-solvable-examples', start=1215.03, title='Find solvable examples by choosing x first',
 deck='Zero and the individual columns are guaranteed right-hand sides.',
 figure='06-easy-solutions.svg', frame=6, frameTime=1380,
 kind='Blackboard examples with column-selection diagram',
 caption='The lecture identifies b = 0, b = (1, 2, 3, 4), and b = (1, 1, 1, 1), using x = 0, (1, 0, 0), and (0, 1, 0). Board reference: 23:00.',
 notes='''<p>The zero right-hand side always works: A0 = 0. This fact is true for every matrix, regardless of its size or dependence among its columns.</p>
<p>For b = a₁ = (1, 2, 3, 4)ᵀ, choose x = (1, 0, 0)ᵀ. The product takes one copy of the first column and zero copies of the others:</p>'''+math(mat(A)+mat([[1],[0],[0]])+'<mo>=</mo>'+mat(C1), 'A times [1;0;0] equals [1;2;3;4].')+'''
<p>For b = a₂ = (1, 1, 1, 1)ᵀ, choose x = (0, 1, 0)ᵀ:</p>'''+math(mat(A)+mat([[0],[1],[0]])+'<mo>=</mo>'+mat(C2), 'A times [0;1;0] equals [1;1;1;1].')+'''
<p>These examples avoid solving four equations from scratch. Each input selects a column. More generally, choose any x and calculate b = Ax; the resulting b is automatically one for which the system is solvable.</p>'''),
dict(id='solvability-criterion', start=1389.64, title='Ax = b is solvable exactly when b is in C(A)',
 deck='The column space is the full set of possible outputs.',
 figure='07-column-space-criterion.svg', frame=7, frameTime=1475,
 kind='Blackboard conclusion with explicit parameterization',
 caption='The lecture’s central criterion is b ∈ C(A). The parameterization and equal-difference test in the redraw make that criterion explicit for this matrix. Board reference: 24:35.',
 notes='''<p>A matrix–vector product is a linear combination of the matrix’s columns. Conversely, the coefficients in any such combination form an input vector x. Therefore</p>'''+eq('Ax = b has a solution &nbsp; ⇔ &nbsp; b ∈ C(A).')+'''
<p>This holds for any matrix A. Its column space is exactly the set {Ax : x is an allowed input}. If b is outside that set, no choice of x can produce it.</p>
<p>For the present example, a₃ = a₁ + a₂. Thus every output is a combination of the first two columns alone:</p>'''+eq('b = sa₁ + ta₂ = (s + t, 2s + t, 3s + t, 4s + t)ᵀ.')+'''
<p>The consecutive differences of these four entries are all s. Equivalently, the system is solvable precisely when</p>'''+eq('b₁ − 2b₂ + b₃ = 0,<br>b₂ − 2b₃ + b₄ = 0.')+'''
<p>Conversely, if both equations hold, choose s = b₂ − b₁ and t = 2b₁ − b₂. These values reproduce the first two entries; the two conditions then force the third and fourth entries to match as well.</p>
<aside class="reading-note"><strong>Explicit test added for study.</strong> The lecture states the column-space criterion and then identifies the column dependence. The parameterization and these two equations are editorial consequences for this particular A. For example, b = (1, 0, 0, 0)ᵀ fails the first equation and cannot be reached.</aside>'''),
dict(id='dependent-columns', start=1507.26, title='A dependent column adds no new direction',
 deck='Three columns span a two-dimensional subspace of R⁴.',
 figure='08-column-dependence.svg', frame=8, frameTime=1680,
 kind='Blackboard relation with span diagram',
 caption='The third column is the sum of the first two. Keeping only a₁ and a₂ preserves the column space. Board reference: 28:00.',
 notes='''<p>Does each of the three columns contribute a new direction? For this matrix, the third column is already a combination of the first two:</p>'''+math(mat(C1)+'<mo>+</mo>'+mat(C2)+'<mo>=</mo>'+mat(C3), '[1;2;3;4] plus [1;1;1;1] equals [2;3;4;5].')+'''
<p>Adding a₃ to the list of available columns creates no new combinations. Any expression involving it can be rewritten as</p>'''+eq('x₁a₁ + x₂a₂ + x₃a₃ = (x₁ + x₃)a₁ + (x₂ + x₃)a₂.')+'''
<p>The first two columns point in genuinely different directions. If a₁ were a multiple of a₂, all entries of a₁ would be equal, but they are 1, 2, 3, and 4. So their combinations fill a two-dimensional subspace of R⁴.</p>
<p>Strang notes that a different column could also be discarded: a₁ = a₃ − a₂, so a₂ and a₃ generate the same space. The first-two-columns choice reflects the convention of retaining the first independent columns as pivot columns.</p>
<aside class="takeaway"><span>Count directions, not just columns</span><p>Here C(A) has dimension 2 even though A has 3 columns. Its vectors still have 4 components.</p></aside>'''),
dict(id='nullspace-definition', start=1692.40, title='The nullspace contains inputs that give zero',
 deck='N(A) lives in the input space, which is R³ in this example.',
 figure='09-input-output-spaces.svg', frame=9, frameTime=1920,
 kind='Board definition with input-output diagram',
 caption='The nullspace consists of all three-component x satisfying Ax = 0. The column space consists of four-component outputs. Board reference: 32:00.',
 notes='''<p>The second important space is the <em>nullspace</em>. It contains solution vectors x, rather than right-hand-side vectors b:</p>'''+eq('N(A) = { x ∈ R³ : Ax = 0 }.')+'''
<p>The right-hand side is now fixed at the zero vector. The task is to find all inputs that produce that output.</p>
<p>For our four-by-three matrix, an input has three components. Therefore N(A) is a subset of R³. The column space instead lies in R⁴ because outputs and columns have four components.</p>'''+eq('For an m × n matrix A:<br>C(A) ⊆ Rᵐ, &nbsp; N(A) ⊆ Rⁿ.')+'''
<p>Each entry of x supplies one coefficient for a column. The number of columns is the number of input coordinates; the number of rows is the number of output coordinates.</p>
<p>Zero is always in N(A), since A0 = 0. This is necessary for a subspace. Later in the lecture Strang checks the remaining closure properties for every matrix.</p>'''),
dict(id='find-the-nullspace', start=1924.19, title='Find the entire nullspace line',
 deck='A relation among columns supplies a nonzero solution of Ax = 0.',
 figure='10-nullspace-line.svg', frame=10, frameTime=2190,
 kind='Blackboard calculation with geometric reconstruction',
 caption='The relation a₁ + a₂ − a₃ = 0 gives the null vector (1, 1, −1). All its multiples form the line N(A) in R³. Board reference: 36:30.',
 notes='''<p>The column relation immediately gives a nonzero solution:</p>'''+math(mat(A)+mat(NULL)+'<mo>=</mo>'+mat([[0],[0],[0],[0]]), 'A times [1;1;-1] equals the four-component zero vector.')+'''
<p>Its entries use one copy of a₁, one of a₂, and minus one of a₃. Those columns cancel because a₃ = a₁ + a₂. Every multiple of this input also gives zero, including (2, 2, −2)ᵀ and (7, 7, −7)ᵀ.</p>'''+eq('N(A) = { (c, c, −c)ᵀ : c ∈ R }<br>= { c(1, 1, −1)ᵀ : c ∈ R }.')+'''
<p>This description includes zero when c = 0 and fills an entire line in both directions through the origin.</p>
<h3>Why these are all the solutions</h3>
<p>The first two homogeneous equations are x₁ + x₂ + 2x₃ = 0 and 2x₁ + x₂ + 3x₃ = 0. Subtracting them gives x₁ + x₃ = 0. Substitution gives x₂ + x₃ = 0. Thus x₁ = x₂ = −x₃, exactly the form above; the remaining equations then hold automatically.</p>
<aside class="reading-note"><strong>Completeness check.</strong> The lecture identifies the entire line by inspection of the columns. The two-equation calculation spells out why no other nullspace vectors are missing.</aside>'''),
dict(id='nullspace-closure', start=2206.59, title='Prove that a nullspace is always a subspace',
 deck='Linearity preserves the zero right-hand side.',
 figure='11-nullspace-proof.svg', frame=11, frameTime=2420,
 kind='Blackboard proof',
 caption='The distributive law gives A(v + w) = Av + Aw = 0, and scalar multiplication gives A(12v) = 12Av = 0. Board reference: 40:20.',
 notes='''<p>The example looks like a subspace, but the name <em>nullspace</em> must be justified for any matrix A. Strang checks the two closure properties directly.</p>
<p>Take v and w with Av = 0 and Aw = 0. Matrix multiplication distributes over addition:</p>'''+eq('A(v + w) = Av + Aw = 0 + 0 = 0.')+'''
<p>Therefore v + w is another solution of the homogeneous equations. The sum stays in N(A).</p>
<p>If v is a solution, any real scalar multiple is also a solution:</p>'''+eq('A(cv) = cAv = c0 = 0.')+'''
<p>The lecture uses c = 12 as its concrete scalar example. Together with A0 = 0, these facts verify that N(A) is a subspace.</p>
<aside class="takeaway"><span>The combined statement</span><p>If Av = 0 and Aw = 0, then A(cv + dw) = 0 for every pair of real scalars c and d.</p></aside>
<p>The zero right-hand side is essential. Adding two solutions with the same nonzero right-hand side instead produces twice that right-hand side. This leads to the next example.</p>'''),
dict(id='shifted-solution-line', start=2439.47, title='A nonzero right-hand side gives a shifted line',
 deck='A particular solution plus any nullspace vector stays a solution.',
 figure='12-shifted-solutions.svg', frame=12, frameTime=2635,
 kind='Board examples with completed solution family',
 caption='For b = (1, 2, 3, 4), the lecture finds solutions (1, 0, 0) and (0, −1, 1). The redraw completes their shifted line, parallel to N(A). Board reference: 43:55.',
 notes='''<p>Change the right-hand side to b = (1, 2, 3, 4)ᵀ. We already know that xₚ = (1, 0, 0)ᵀ works, because it selects the first column.</p>
<p>The students find another solution, (0, −1, 1)ᵀ:</p>'''+math(mat(A)+mat([[0],[-1],[1]])+'<mo>=</mo>'+mat(C1), 'A times [0;-1;1] equals [1;2;3;4].')+'''
<p>This subtracts a₂ from a₃, leaving a₁. The two solutions differ by a nullspace vector. In fact, all solutions are</p>'''+eq('x = (1, 0, 0)ᵀ + c(1, 1, −1)ᵀ<br>= (1 + c, c, −c)ᵀ, &nbsp; c ∈ R.')+'''
<p>Adding a nullspace vector does not change the output: A(xₚ + v) = Axₚ + Av = b + 0 = b. Conversely, if x and xₚ both solve Ax = b, then A(x − xₚ) = 0, so their difference belongs to N(A).</p>
<p>The solution set is a line parallel to the nullspace line, shifted to pass through xₚ. It does not pass through zero, because zero does not solve Ax = b when b is nonzero. Therefore this solution set is not a subspace.</p>
<aside class="reading-note"><strong>Completed family.</strong> The lecture identifies two solutions and describes the shifted line. Its full parameterization and the particular-solution-plus-nullspace proof are editorial expansions. At c = −1, the formula gives the students’ second solution.</aside>'''),
dict(id='two-subspace-constructions', start=2641.59, title='Build a space from vectors or describe it by equations',
 deck='Column spaces and nullspaces express two central constructions.',
 figure='13-two-constructions.svg', frame=13, frameTime=2720,
 kind='Synthesis of the concluding board discussion',
 caption='The lecture closes by contrasting a column-space description through combinations with a nullspace description through homogeneous equations. Board reference: 45:20.',
 notes='''<p>The lecture ends with two ways to specify a subspace. One starts with a list of vectors and includes every linear combination. The column space is built this way from the columns of A.</p>
<p>The other starts with homogeneous linear equations and takes every vector satisfying them. The nullspace is described this way by Ax = 0.</p>'''+eq('C(A): all outputs Ax, generated by the columns.<br>N(A): all inputs x satisfying Ax = 0.')+'''
<p>For the example, the column space is a two-dimensional subspace of R⁴ generated by a₁ and a₂. The nullspace is a one-dimensional subspace of R³ generated by (1, 1, −1)ᵀ.</p>
<p>Knowing the column space answers which b permit a solution. Knowing the nullspace describes the freedom among solutions: adding any nullspace vector preserves the output.</p>
<p>Small examples let us see these spaces by inspection. The next lecture develops systematic elimination methods for finding nullspace vectors and organizing pivot and free variables in larger systems.</p>'''),
]


def figure(ch, number):
    uri = image_uri(FIGURES / ch['figure'])
    ref = image_uri(ROOT / f'sources/lecture-6-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate its mathematics and geometric arguments; illustrative coordinates and expanded calculations are identified in the study text.</p></details></figure>'''


def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT / 'web/lecture-6-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT / 'lecture-6-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT / 'book/lecture-6/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-6-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__ == '__main__':
    main()
