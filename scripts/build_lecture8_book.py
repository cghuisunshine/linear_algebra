#!/usr/bin/env python3
"""Build Lecture 8's complete-solution reading edition with original captions."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][7]
FIGURES=ROOT/'book/lecture-8/figures'
A=[[1,2,2,2],[2,4,6,8],[3,6,8,10]]
U=[[1,2,2,2],[0,0,2,4],[0,0,0,0]]
XP=[[-2],[0],['3/2'],[0]]
S1=[[-2],[1],[0],[0]]
S2=[[2],[0],[-2],[1]]
TALL=[[1,3],[2,1],[6,1],[5,1]]
WIDE=[[1,2,6,5],[3,1,1,1]]
SQUARE=[[1,2],[3,1]]

CHAPTERS=[
dict(id='consistency-before-solving',start=0,title='Check consistency before finding the solutions',
 deck='A relation among the left-hand sides must also hold on the right.',
 figure='01-consistency.svg',frame=1,frameTime=125,kind='Blackboard system with row-relation diagram',
 caption='The third row of A is the sum of the first two, so a solvable right-hand side must satisfy b₃ = b₁ + b₂. Board discussion: 0:52–2:35.',
 notes='''<p>Lecture 8 solves the full problem Ax = b: first determine whether a solution exists, then find one solution or the entire family. It uses the same three-by-four matrix as Lecture 7:</p>'''+math('<mi>A</mi><mo>=</mo>'+mat(A),'A equals [1,2,2,2;2,4,6,8;3,6,8,10].')+'''
<p>Row 3 equals row 1 plus row 2. For a solution x, the same relation must hold among the corresponding right-hand sides:</p>'''+eq('b₃ = b₁ + b₂.')+'''
<p>If b₁ = 1 and b₂ = 5, the only possible third entry is b₃ = 6. Choosing b₃ = 17 instead makes the equations inconsistent.</p>
<p>This reasoning is independent of any attempt to calculate x. A combination of left-hand sides that is identically zero must be matched by the same zero combination on the right.</p>
<aside class="takeaway"><span>The first question</span><p>Before finding all solutions, check whether the right-hand side obeys every row-dependence condition.</p></aside>'''),
dict(id='augmented-elimination',start=156.08,title='Carry the right-hand side through elimination',
 deck='Apply every row operation to the augmented matrix [A | b].',
 figure='02-augmented-elimination.svg',frame=2,frameTime=340,kind='Blackboard redraw',
 caption='The right-hand side becomes (b₁, b₂ − 2b₁, b₃ − b₂ − b₁). The last coefficient row is zero. Board reference: 5:40.',
 notes='''<p>Append b as an extra column to form [A | b]. The vertical divider distinguishes the coefficient columns from the right-hand side, but a row operation must act on the entire row.</p>
<p>Clear the first column with R₂ ← R₂ − 2R₁ and R₃ ← R₃ − 3R₁. The new lower coefficient rows are both (0, 0, 2, 4), while their right-hand sides are b₂ − 2b₁ and b₃ − 3b₁.</p>
<p>Subtract the new row 2 from the new row 3. The coefficient row becomes zero, and its right-hand side is</p>'''+eq('(b₃ − 3b₁) − (b₂ − 2b₁) = b₃ − b₂ − b₁.')+'''
<p>The final augmented system therefore represents</p>'''+eq('x₁ + 2x₂ + 2x₃ + 2x₄ = b₁,<br>2x₃ + 4x₄ = b₂ − 2b₁,<br>0 = b₃ − b₂ − b₁.')+'''
<p>The last equation is a consistency test. It confirms the row-relation condition from the opening section. In this example, satisfying it is also sufficient: the other two rows have pivots, so they can be solved after choosing the free variables.</p>'''),
dict(id='two-consistency-descriptions',start=345.75,title='Recognize the same consistency condition in two ways',
 deck='Column combinations and row dependencies give equivalent tests.',
 figure='03-consistency-criteria.svg',frame=3,frameTime=600,kind='Blackboard conclusions with numerical right-hand side',
 caption='The lecture states both b ∈ C(A) and the matching row-dependence test. For b = (1, 5, 6), the zero row has zero on the right. Board reference: 10:00.',
 notes='''<p>Take the consistent choice b = (1, 5, 6)ᵀ. The transformed right-hand side is (1, 3, 0)ᵀ, giving</p>'''+eq('x₁ + 2x₂ + 2x₃ + 2x₄ = 1,<br>2x₃ + 4x₄ = 3,<br>0 = 0.')+'''
<p>There are two equivalent descriptions of when Ax = b is solvable. The first is the column-space statement from earlier lectures:</p>'''+eq('Ax = b is solvable ⇔ b ∈ C(A).')+'''
<p>The second uses dependencies among the rows. Whenever a linear combination of A’s rows gives the zero row, the same combination of the entries of b must give zero.</p>
<p>All such row relations are required. Checking only one arbitrarily chosen relation need not be sufficient for a different matrix. Elimination checks the independent conditions by looking at every zero coefficient row it creates.</p>
<aside class="reading-note"><strong>Compact notation.</strong> If yᵀA = 0, consistency requires yᵀb = 0. This notation expresses the lecture’s row-combination statement. For this A, yᵀ = (−1, −1, 1) gives −b₁ − b₂ + b₃ = 0.</aside>'''),
dict(id='find-a-particular-solution',start=612.67,title='Set free variables to zero to find a particular solution',
 deck='Solve only for the pivot variables once consistency is established.',
 figure='04-particular-solution.svg',frame=4,frameTime=890,kind='Blackboard calculation',
 caption='With x₂ = x₄ = 0, back substitution gives x₃ = 3/2 and x₁ = −2. Board reference: 14:50.',
 notes='''<p>To find one convenient solution, set every free variable to zero. For this matrix the pivot columns are 1 and 3, while columns 2 and 4 are free.</p>'''+eq('Choose x₂ = 0 and x₄ = 0.')+'''
<p>The two nonzero echelon equations reduce to</p>'''+eq('x₁ + 2x₃ = 1,<br>2x₃ = 3.')+'''
<p>Back substitution gives x₃ = 3/2, then x₁ = 1 − 2(3/2) = −2. Thus a particular solution is</p>'''+math('<msub><mi>x</mi><mi>p</mi></msub><mo>=</mo>'+mat(XP),'A particular solution xp equals [-2;0;3/2;0].')+'''
<p>Check it in the original system:</p>'''+math(mat(A)+mat(XP)+'<mo>=</mo>'+mat([[1],[5],[6]]),'A times [-2;0;3/2;0] equals [1;5;6].')+'''
<p>Setting the free variables to zero is a convenient convention for selecting one member of the solution family. Other choices can give other particular solutions. For the fixed zero-free-variable choice, the pivot variables are uniquely determined.</p>'''),
dict(id='particular-plus-nullspace',start=942.04,title='Add the nullspace to obtain every solution',
 deck='All solutions differ from a particular solution by a nullspace vector.',
 figure='05-complete-solution-proof.svg',frame=5,frameTime=1060,kind='Blackboard proof with converse',
 caption='The lecture uses A(xₚ + xₙ) = b + 0 = b. The converse below shows why this produces all solutions, not only some. Board discussion: 15:42–17:47.',
 notes='''<p>Let xₚ be one solution of Ax = b. Any nullspace vector xₙ satisfies Axₙ = 0. Therefore</p>'''+eq('A(xₚ + xₙ) = Axₚ + Axₙ = b + 0 = b.')+'''
<p>Adding a nullspace vector preserves the right-hand side. This produces a family of solutions.</p>
<p>It also produces every possible solution. If x is any solution, subtract the particular one:</p>'''+eq('A(x − xₚ) = Ax − Axₚ = b − b = 0.')+'''
<p>So x − xₚ belongs to N(A), and x can be written as xₚ plus a nullspace vector. Hence the complete solution is</p>'''+eq('x = xₚ + xₙ, &nbsp; xₙ ∈ N(A).')+'''
<aside class="reading-note"><strong>Converse made explicit.</strong> The lecture explains why adding nullspace vectors works and states the complete solution. The subtraction argument here verifies that no solutions are omitted.</aside>'''),
dict(id='the-complete-example',start=1070.29,title='Write the complete two-parameter solution',
 deck='Use the two special solutions from Lecture 7.',
 figure='06-complete-example.svg',frame=6,frameTime=1260,kind='Blackboard calculation',
 caption='The full solution is the particular vector plus arbitrary multiples of (−2, 1, 0, 0) and (2, 0, −2, 1). Board reference: 21:00.',
 notes='''<p>For the same matrix, Lecture 7 found two independent special solutions of Ax = 0:</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat(S1)+'<mo>,</mo><mspace width="1em"/><msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat(S2),'The nullspace special solutions are [-2;1;0;0] and [2;0;-2;1].')+'''
<p>Combining them with xₚ gives</p>'''+eq('x = xₚ + cs₁ + ds₂, &nbsp; c, d ∈ R.')+math('<mi>x</mi><mo>=</mo>'+mat(XP)+'<mo>+</mo><mi>c</mi>'+mat(S1)+'<mo>+</mo><mi>d</mi>'+mat(S2),'Every solution is [-2;0;3/2;0] plus c[-2;1;0;0] plus d[2;0;-2;1].')+'''
<p>In coordinates, this is</p>'''+eq('x = (−2 − 2c + 2d, c, 3/2 − 2d, d)ᵀ.')+'''
<p>The free coordinates are x₂ = c and x₄ = d. Every pair of real values gives a solution, and every solution is represented by exactly one such pair.</p>
<aside class="takeaway"><span>Keep the particular part fixed</span><p>The coefficients c and d are arbitrary. The coefficient of xₚ is fixed at 1: scaling it would scale b too.</p></aside>
<aside class="reading-note"><strong>Wording clarified.</strong> The original captions briefly say “two x3 plus two x4” while recalling the homogeneous equation. The checked equation is 2x₃ + 4x₄ = 0, as on the earlier board. This edition preserves the caption wording and uses the correct coefficients in the study calculation.</aside>'''),
dict(id='geometry-of-the-solution-set',start=1269.38,title='The solution set is a shifted nullspace',
 deck='For nonzero b, the solution family does not pass through zero.',
 figure='07-shifted-plane.svg',frame=7,frameTime=1450,kind='Reconstruction of the board geometry',
 caption='The nullspace is a two-dimensional subspace in R⁴. Translating it by xₚ gives the solution set for b = (1, 5, 6). The drawing is schematic. Board reference: 24:10.',
 notes='''<p>Every input x has four components, so these solution vectors live in R⁴. The two independent nullspace directions span a two-dimensional subspace of that ambient space.</p>
<p>Adding the fixed vector xₚ translates the entire nullspace. Its shape and directions are unchanged, but it now passes through xₚ instead of the origin.</p>'''+eq('Solution set = xₚ + N(A).')+'''
<p>This is an <em>affine plane</em>: a translated two-dimensional subspace. It is not a subspace for this nonzero b, because A0 = 0 is not b, so the origin is missing.</p>
<p>The word “plane” describes the two parameters, not the number of components of its vectors. The schematic figure represents the relationship between two parallel sets; their actual vectors remain four-component vectors.</p>
<p>The procedure is now complete: check consistency, find a particular solution, compute the nullspace, and add every nullspace vector to that particular solution.</p>'''),
dict(id='rank-and-shape',start=1470.01,title='Use the rank to organize the possibilities',
 deck='An m × n matrix can have at most min(m, n) pivots.',
 figure='08-rank-and-shape.svg',frame=8,frameTime=1600,kind='Blackboard bounds with counting diagram',
 caption='The pivot count r satisfies r ≤ m and r ≤ n. Full column rank means r = n; full row rank means r = m. Board discussion: 24:30–26:44.',
 notes='''<p>For the general discussion, let A have m rows, n columns, and rank r. A pivot uses one row and one column, and neither can contain two pivots. Therefore</p>'''+eq('r ≤ m, &nbsp; r ≤ n,<br>so r ≤ min(m, n).')+'''
<p>Rank is the number of independent pivot equations and pivot variables. There are n − r free variables. Elimination leaves m − r zero coefficient rows, each of which must have zero on the transformed right-hand side for consistency.</p>
<p>The largest possible rank for a matrix of that shape is min(m, n). Full column rank means every column gets a pivot, r = n. Full row rank means every row gets a pivot, r = m. Both are possible at once only for a square matrix with full rank.</p>
<aside class="takeaway"><span>Existence and uniqueness answer different questions</span><p>Having a pivot in every row guarantees a solution for every b. Having a pivot in every column guarantees at most one solution for any b.</p></aside>
<p>The remaining sections examine these possibilities through concrete examples and summarize them in four cases.</p>'''),
dict(id='full-column-rank',start=1604.31,title='Full column rank gives uniqueness whenever a solution exists',
 deck='No free variables means the nullspace is {0}.',
 figure='09-full-column-rank.svg',frame=9,frameTime=1720,kind='Blackboard conclusion with reduced-form diagram',
 caption='When r = n, every variable is a pivot variable and N(A) contains only zero. A consistent system has exactly one solution. Board discussion: 26:44–30:13.',
 notes='''<p>If r = n, there is a pivot in every column. Thus n − r = 0: there are no free variables and no nonzero special solutions.</p>'''+eq('Full column rank: r = n.<br>N(A) = {0}.')+'''
<p>For a consistent right-hand side, the complete solution x = xₚ + xₙ reduces to x = xₚ, because xₙ can only be zero. So there is exactly one solution if there is one at all.</p>
<p>The absence of free variables does not by itself guarantee existence. When m &gt; n, the extra rows can impose consistency conditions on b. Such a matrix has either zero or one solution for a given b.</p>
<p>The reduced form is an identity over zero rows:</p>'''+eq('R = [ Iₙ ; 0 ].')+'''
<p>For a square matrix, the zero-row block is absent. The next example is strictly tall, with more equations than unknowns, so both the inconsistent and unique-solution possibilities occur.</p>'''),
dict(id='tall-matrix-example',start=1813.50,title='A tall matrix can have zero or one solution',
 deck='The two columns are independent, but they do not fill R⁴.',
 figure='10-tall-example.svg',frame=10,frameTime=2085,kind='Blackboard example',
 caption='The four-by-two matrix has rank 2. Its columns add to (4, 3, 7, 6), whose unique solution is (1, 1). Board reference: 34:45.',
 notes='''<p>Strang’s full-column-rank example is</p>'''+math('<mi>T</mi><mo>=</mo>'+mat(TALL),'T equals [1,3;2,1;6,1;5,1].')+'''
<p>The two columns are not multiples, so rank(T) = 2, equal to the number of columns. The reduced form is</p>'''+math('<msub><mi>R</mi><mi>T</mi></msub><mo>=</mo>'+mat([[1,0],[0,1],[0,0],[0,0]]),'The reduced form of T is [1,0;0,1;0,0;0,0].')+'''
<p>The column space is two-dimensional inside R⁴. Some four-component b lie outside it and have no solution. For instance, b = (1, 0, 0, 0)ᵀ is impossible: rows 2 and 3 would force 2x₁ + x₂ = 0 and 6x₁ + x₂ = 0, hence x₁ = x₂ = 0, contradicting row 1.</p>
<p>For a consistent example, add the two columns:</p>'''+math(mat(TALL)+mat([[1],[1]])+'<mo>=</mo>'+mat([[4],[3],[7],[6]]),'T times [1;1] equals [4;3;7;6].')+'''
<p>The input (1, 1)ᵀ is the only solution for that right-hand side. There is no nullspace freedom to add.</p>
<aside class="reading-note"><strong>Labels and extra check.</strong> The lecture reuses A for its examples. Here T labels the tall matrix. The explicit inconsistent right-hand side is an editorial illustration of the lecture’s zero-or-one conclusion.</aside>'''),
dict(id='full-row-rank',start=2095.47,title='Full row rank guarantees existence for every right-hand side',
 deck='With more columns than rows, free variables leave infinitely many solutions.',
 figure='11-full-row-rank.svg',frame=11,frameTime=2380,kind='Blackboard example with completed reduced entries',
 caption='The transpose of the tall example is two-by-four with rank 2. There are no zero rows in its reduced form. The numerical free block is completed here. Board reference: 39:40.',
 notes='''<p>If r = m, every row has a pivot. There are no zero coefficient rows to impose a consistency condition on the transformed right-hand side. Thus Ax = b has a solution for every b in Rᵐ.</p>
<p>There are n − r = n − m free variables. If n &gt; m, this number is positive, so every right-hand side has infinitely many solutions.</p>
<p>The lecture obtains its example by transposing the tall matrix:</p>'''+math('<mi>W</mi><mo>=</mo>'+mat(WIDE),'W equals [1,2,6,5;3,1,1,1], the transpose of T.')+'''
<p>The first two columns are independent, so columns 1 and 2 become the pivot identity. Completing the numerical row reduction gives</p>'''+math('<msub><mi>R</mi><mi>W</mi></msub><mo>=</mo>'+mat([[1,0,'-4/5','-3/5'],[0,1,'17/5','14/5']]), 'The reduced form of W is [1,0,-4/5,-3/5;0,1,17/5,14/5].')+'''
<p>There are two pivot variables and two free variables. Any right-hand side is attainable; the two free values parameterize the whole solution family.</p>
<aside class="reading-note"><strong>Completed free block.</strong> The board identifies the pivot identity and leaves the remaining block as unspecified entries F. The fractions above are an editorial calculation of that block. For a general full-row-rank matrix, pivot columns may be interspersed with free columns; [I F] requires grouping the pivot columns first.</aside>'''),
dict(id='square-invertible-case',start=2391.84,title='Full rank in a square matrix gives exactly one solution for every b',
 deck='Both existence and uniqueness hold when r = m = n.',
 figure='12-square-invertible.svg',frame=12,frameTime=2545,kind='Blackboard example with inverse check',
 caption='The square example (1, 2; 3, 1) has rank 2 and reduces to I. Every right-hand side has one solution. The inverse shown in the redraw is an editorial check. Board reference: 42:25.',
 notes='''<p>When r = m = n, the matrix is square and every row and column has a pivot. It is invertible, and its reduced form is the identity.</p>
<p>Strang uses the example</p>'''+math('<mi>S</mi><mo>=</mo>'+mat(SQUARE)+'<mo>,</mo><mspace width="1em"/><msub><mi>R</mi><mi>S</mi></msub><mo>=</mo>'+mat([[1,0],[0,1]]),'S equals [1,2;3,1], and its reduced form is the two-by-two identity.')+'''
<p>Full row rank guarantees a solution for every two-component b. Full column rank guarantees uniqueness. Together they give exactly one solution for each right-hand side.</p>'''+eq('x = S⁻¹b, &nbsp; N(S) = {0}.')+'''
<p>As an explicit check, the inverse is</p>'''+math('<msup><mi>S</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo>'+mat([['-1/5','2/5'],['3/5','-1/5']]), 'S inverse equals [-1/5,2/5;3/5,-1/5].')+'''
<p>Multiplying S by this matrix in either order gives I, so it solves any b with no free parameters.</p>
<aside class="reading-note"><strong>Inverse added for verification.</strong> The lecture uses rank and reduced form to establish invertibility. The explicit inverse is an editorial calculation of the displayed square example.</aside>'''),
dict(id='four-rank-cases',start=2553.84,title='Summarize the four rank cases',
 deck='Rank controls consistency and the number of free parameters.',
 figure='13-four-rank-cases.svg',frame=13,frameTime=2790,kind='Corrected synthesis of the final board',
 caption='The final classification separates square full rank, strictly tall full column rank, strictly wide full row rank, and rank deficient matrices. The temporary row/column-label mix-up is corrected. Board reference: 46:30.',
 notes='''<p>The lecture finishes by organizing the solution counts. Over the real numbers, a consistent linear system has either exactly one solution or infinitely many; each free variable can vary through all real values.</p>
<div class="table-scroll"><table class="case-table"><thead><tr><th>Rank condition</th><th>Right-hand sides</th><th>Number of solutions for a fixed b</th></tr></thead><tbody>
<tr data-rank-case="square"><td>r = m = n</td><td>Every b</td><td>Exactly one</td></tr>
<tr data-rank-case="column"><td>r = n &lt; m</td><td>Only b in C(A)</td><td>Zero or one</td></tr>
<tr data-rank-case="row"><td>r = m &lt; n</td><td>Every b</td><td>Infinitely many</td></tr>
<tr data-rank-case="deficient"><td>r &lt; m and r &lt; n</td><td>Only b in C(A)</td><td>Zero or infinitely many</td></tr>
</tbody></table></div>
<p>The existence question is governed by the rows: r = m means there are no zero coefficient rows imposing restrictions on b. If r &lt; m, some right-hand sides are inconsistent.</p>
<p>The uniqueness question is governed by the columns: r = n means there are no free variables. If r &lt; n, any consistent system has n − r free parameters and therefore infinitely many solutions.</p>
<aside class="takeaway"><span>The complete picture</span><p>Check that b is attainable. Then find xₚ and add N(A). Rank tells you how many free parameters remain.</p></aside>
<aside class="reading-note"><strong>Final-board correction.</strong> At about 43:04–44:46 the lecture temporarily mixes the full-row-rank and full-column-rank labels, then corrects them. The table and figure present the corrected cases; all original caption cues remain in the transcript. Rank gives the number of constraints and free parameters. The actual matrix is still needed to decide whether a particular b meets those constraints and to compute the solution entries.</aside>'''),
]


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-8-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate its matrix calculations and arguments; completed entries, geometric schematics, and corrections are identified in the study text.</p></details></figure>'''


def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end]
        count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-8-book.html').read_text()
    page=page.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-8-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-8/manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Built lecture-8-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__=='__main__':main()
