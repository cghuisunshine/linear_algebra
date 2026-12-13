#!/usr/bin/env python3
"""Build the source-checked Lecture 7 reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT/'course.json').read_text())['lectures'][6]
FIGURES = ROOT/'book/lecture-7/figures'
A = [[1,2,2,2],[2,4,6,8],[3,6,8,10]]
A1 = [[1,2,2,2],[0,0,2,4],[0,0,2,4]]
U = [[1,2,2,2],[0,0,2,4],[0,0,0,0]]
R = [[1,2,0,-2],[0,0,1,2],[0,0,0,0]]
S1 = [[-2],[1],[0],[0]]
S2 = [[2],[0],[-2],[1]]
N = [[-2,2],[1,0],[0,-2],[0,1]]
B = [[1,2,3],[2,4,6],[2,6,8],[2,8,10]]
B1 = [[1,2,3],[0,0,0],[0,2,2],[0,4,4]]
BU = [[1,2,3],[0,2,2],[0,0,0],[0,0,0]]
BR = [[1,0,1],[0,1,1],[0,0,0],[0,0,0]]
BS = [[-1],[-1],[1]]

CHAPTERS = [
dict(id='elimination-preserves-nullspace',start=0,title='Turn the nullspace definition into an algorithm',
 deck='Row operations preserve the solutions of Ax = 0.',
 figure='01-original-matrix.svg',frame=1,frameTime=125,kind='Blackboard redraw',
 caption='The three-by-four matrix has a dependent second column and a dependent third row. Board reference: 2:05.',
 notes='''<p>Lecture 6 defined the nullspace as all inputs x satisfying Ax = 0. Lecture 7 explains how to compute that whole space, even when a matrix is rectangular and dependencies prevent a pivot in every column.</p>
<p>Strang’s first example is</p>'''+math('<mi>A</mi><mo>=</mo>'+mat(A),'A equals [1,2,2,2;2,4,6,8;3,6,8,10].')+'''
<p>Column 2 is twice column 1. Row 3 is the sum of rows 1 and 2. These relationships should emerge automatically from elimination.</p>
<p>Subtracting a multiple of one equation from another, exchanging equations, or scaling an equation by a nonzero number are reversible operations. They change how the system is written while preserving its solutions. A zero right-hand side stays zero throughout.</p>'''+eq('Ax = 0 &nbsp; → &nbsp; Ux = 0 &nbsp; → &nbsp; Rx = 0<br>The solution set is unchanged.')+'''
<aside class="takeaway"><span>Track what is preserved</span><p>Row operations preserve the nullspace. They can change the column space as a set of output vectors.</p></aside>
<p>The reduced matrices will reveal the free choices in x. Their pivot columns also identify which corresponding columns of the <em>original</em> matrix supply independent directions.</p>'''),
dict(id='skip-a-column',start=219.33,title='Skip a column that has no available pivot',
 deck='A missing pivot is a reason to move right and continue.',
 figure='02-echelon-steps.svg',frame=2,frameTime=395,kind='Blackboard redraw',
 caption='Subtracting 2R₁ from R₂ and 3R₁ from R₃ gives matching lower rows. Column 2 has no remaining pivot, so the next pivot is in column 3. Board reference: 6:35.',
 notes='''<p>The first pivot is the 1 in row 1, column 1. Clear the entries beneath it:</p>'''+eq('R₂ ← R₂ − 2R₁, &nbsp; R₃ ← R₃ − 3R₁.')+math(mat(A)+'<mo>→</mo>'+mat(A1),'Elimination changes A to [1,2,2,2;0,0,2,4;0,0,2,4].')+'''
<p>At the next stage, the prospective pivot in column 2 is zero. The entry below it is zero too, so a row exchange cannot supply a pivot in that column. Leave column 2 and move to column 3.</p>
<p>The 2 in row 2, column 3 is the next pivot. Subtract row 2 from row 3:</p>'''+math(mat(A1)+'<mo>→</mo>'+mat(U),'Subtract row 2 from row 3 to obtain U=[1,2,2,2;0,0,2,4;0,0,0,0].')+'''
<p>The result is in <em>row echelon form</em>: pivots form a staircase moving right as we go down, entries below each pivot are zero, and zero rows sit at the bottom. For a rectangle, the staircase description is more general than calling U upper triangular.</p>'''),
dict(id='rank-pivots-and-free-variables',start=397.87,title='Separate pivot variables from free variables',
 deck='Rank counts the pivots; the other columns provide free choices.',
 figure='03-pivot-free-variables.svg',frame=3,frameTime=550,kind='Blackboard classification',
 caption='There are two pivots, in columns 1 and 3. Variables x₂ and x₄ are free. Board reference: 9:10.',
 notes='''<p>The rank r is the number of pivots. This example has two pivots, so rank(A) = 2.</p>
<p>The variables corresponding to pivot columns are <em>pivot variables</em>. Here those columns are 1 and 3, so x₁ and x₃ are pivot variables. The other variables, x₂ and x₄, are <em>free variables</em>.</p>'''+eq('Pivot variables: x₁, x₃.<br>Free variables: x₂, x₄.')+'''
<p>The nonzero rows of U give two equations:</p>'''+eq('x₁ + 2x₂ + 2x₃ + 2x₄ = 0,<br>2x₃ + 4x₄ = 0.')+'''
<p>The last row contributes only 0 = 0. We can assign any real values to x₂ and x₄, then use back substitution to determine x₃ and x₁.</p>
<p>Although the original system displayed three equations, the zero row reveals a dependent equation. Only two independent constraints remain. The next two sections make convenient zero-and-one choices for the free variables.</p>'''),
dict(id='first-special-solution',start=557.43,title='Set the first free variable to one',
 deck='Choose x₂ = 1 and x₄ = 0, then back substitute.',
 figure='04-first-special-solution.svg',frame=4,frameTime=700,kind='Blackboard calculation',
 caption='The first special solution is (−2, 1, 0, 0). It records the column relation −2a₁ + a₂ = 0. Board reference: 11:40.',
 notes='''<p>Assign x₂ = 1 and x₄ = 0. The bottom nonzero equation becomes 2x₃ = 0, giving x₃ = 0. The top equation then gives x₁ + 2 = 0, so x₁ = −2.</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat(S1),'The first special solution s1 equals [-2;1;0;0].')+'''
<p>Check it in the original matrix:</p>'''+math(mat(A)+mat(S1)+'<mo>=</mo>'+mat([[0],[0],[0]]),'A times [-2;1;0;0] equals the three-component zero vector.')+'''
<p>By columns, the same calculation says −2a₁ + a₂ = 0. It expresses the dependence seen at the beginning: column 2 is twice column 1.</p>
<p>Every multiple cs₁ also belongs to N(A), because A(cs₁) = cAs₁ = 0. Those multiples fill a line in R⁴. However, the line does not yet describe the whole nullspace: the other free variable still has an independent choice.</p>'''),
dict(id='second-special-solution',start=749.39,title='Set the other free variable to one',
 deck='Choose x₂ = 0 and x₄ = 1.',
 figure='05-second-special-solution.svg',frame=5,frameTime=925,kind='Blackboard calculation',
 caption='The second special solution is (2, 0, −2, 1). Its column relation is 2a₁ − 2a₃ + a₄ = 0. Board reference: 15:25.',
 notes='''<p>Now choose x₂ = 0 and x₄ = 1. The bottom equation is 2x₃ + 4 = 0, so x₃ = −2. Substitute upward:</p>'''+eq('x₁ + 2(−2) + 2 = 0 &nbsp; ⇒ &nbsp; x₁ = 2.')+math('<msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat(S2),'The second special solution s2 equals [2;0;-2;1].')+'''
<p>Again check the original matrix:</p>'''+math(mat(A)+mat(S2)+'<mo>=</mo>'+mat([[0],[0],[0]]),'A times [2;0;-2;1] equals the three-component zero vector.')+'''
<p>In column language, 2a₁ − 2a₃ + a₄ = 0. This gives another dependence among A’s columns.</p>
<p>The second solution cannot be a multiple of the first: s₁ has fourth component 0, whereas s₂ has fourth component 1. Each vector turns on a different free variable.</p>
<p>Strang calls these <em>special solutions</em> because their free-variable entries are chosen systematically: one free variable is 1, and the others are 0.</p>'''),
dict(id='all-nullspace-vectors',start=892.42,title='Combine the special solutions to get every solution',
 deck='There is one special solution for each free variable.',
 figure='06-whole-nullspace.svg',frame=6,frameTime=1135,kind='Blackboard conclusion with parameterization',
 caption='Every nullspace vector is a linear combination of the two special solutions. In general, n columns and rank r leave n − r free variables. Board reference: 18:55.',
 notes='''<p>The full nullspace contains all combinations of the two special solutions:</p>'''+eq('x = cs₁ + ds₂, &nbsp; c, d ∈ R.')+math('<mi>x</mi><mo>=</mo><mi>c</mi>'+mat(S1)+'<mo>+</mo><mi>d</mi>'+mat(S2),'Every solution is c times [-2;1;0;0] plus d times [2;0;-2;1].')+'''
<p>To see why no solutions are missed, assign arbitrary free values x₂ = c and x₄ = d. Back substitution gives x₃ = −2d and x₁ = −2c + 2d. Thus</p>'''+eq('x = (−2c + 2d, c, −2d, d)ᵀ.')+'''
<p>This is exactly cs₁ + ds₂. The two coefficients are unique because they can be read directly from x₂ and x₄. Therefore the special solutions are independent and form a basis of N(A).</p>
<aside class="takeaway"><span>The count</span><p>For an m × n matrix with rank r, there are r pivot variables and n − r free variables. The nullspace has n − r independent special solutions.</p></aside>
<p>Here n = 4 and r = 2, so N(A) is two-dimensional inside R⁴. Its vectors have four components even though two parameters suffice to describe them.</p>
<aside class="reading-note"><strong>Completeness written out.</strong> The explicit parameterization and uniqueness argument expand the lecture’s conclusion that the special solutions generate the entire nullspace.</aside>'''),
dict(id='reduce-the-echelon-form',start=1143.10,title='Reduce U until each pivot column is an identity column',
 deck='Clear above the pivots and scale every pivot to one.',
 figure='07-rref-calculation.svg',frame=7,frameTime=1370,kind='Blackboard calculation',
 caption='Subtract row 2 of U from row 1, then divide row 2 by 2. The result R is the reduced row echelon form. Board reference: 22:50.',
 notes='''<p>The echelon form already solves the problem by back substitution. Strang continues to a cleaner form, the <em>reduced row echelon form</em>, denoted R.</p>
<p>Starting with U, subtract its second row from its first. This removes the 2 above the second pivot:</p>'''+math(mat(U)+'<mo>→</mo>'+mat([[1,2,0,-2],[0,0,2,4],[0,0,0,0]]),'Subtract row 2 from row 1 of U, giving [1,2,0,-2;0,0,2,4;0,0,0,0].')+'''
<p>Divide row 2 by its pivot, 2:</p>'''+math('<mi>R</mi><mo>=</mo>'+mat(R),'R equals [1,2,0,-2;0,0,1,2;0,0,0,0].')+'''
<p>Each pivot is now 1, and its column has zeros everywhere else. The zero row remains at the bottom. Together with the echelon staircase, these are the defining conditions of reduced row echelon form.</p>
<p>The zero row arose because the original third row was the sum of the first two rows. Elimination exposed that dependent equation and left 0 = 0.</p>
<p>All operations are reversible, so N(A) = N(U) = N(R). Reducing further makes the same solution set easier to read.</p>'''),
dict(id='read-identity-and-free-parts',start=1380.14,title='Read the identity part and the free part',
 deck='The reduced equations reveal the special solutions directly.',
 figure='08-identity-and-free.svg',frame=8,frameTime=1595,kind='Blackboard pattern with extracted blocks',
 caption='Columns 1 and 3 contain the pivot identity; columns 2 and 4 supply F. Their negatives give the pivot entries in the special solutions. Board reference: 26:35.',
 notes='''<p>In R, take rows 1 and 2 and columns 1 and 3. Those entries form the two-by-two identity matrix. This is the pivot part.</p>
<p>The entries in the same rows but free columns 2 and 4 form</p>'''+math('<mi>F</mi><mo>=</mo>'+mat([[2,-2],[0,2]]),'The free block F equals [2,-2;0,2].')+'''
<p>The equations Rx = 0 now read</p>'''+eq('x₁ + 2x₂ − 2x₄ = 0,<br>x₃ + 2x₄ = 0.')+'''
<p>For the free assignment (x₂, x₄) = (1, 0), the pivot entries (x₁, x₃) are (−2, 0). For the assignment (0, 1), they are (2, −2).</p>
<p>These pivot pairs are precisely the columns of −F. The signs reverse when the free-variable terms move to the other side of the equations.</p>
<aside class="takeaway"><span>Read the equation</span><p>Pivot variables = −F × free variables. The identity pivot block makes further back substitution unnecessary.</p></aside>'''),
dict(id='nullspace-matrix',start=1663.54,title='Collect every special solution in a nullspace matrix',
 deck='After grouping variables, the formula is N = [−F; I].',
 figure='09-nullspace-block-form.svg',frame=9,frameTime=1955,kind='Blackboard block formula with numerical expansion',
 caption='With pivot variables grouped first, the reduced form has blocks [I F; 0 0] and its nullspace matrix has blocks [−F; I]. The numerical N in the redraw restores the original variable order. Board reference: 32:35.',
 notes='''<p>Suppose the pivot columns have been placed first. The reduced form then has a block structure:</p>'''+eq('R = [ I &nbsp; F ; &nbsp; 0 &nbsp; 0 ].')+'''
<p>The pivot identity has size r × r. F has size r × (n − r), and the remaining rows, if any, are zero. With variables split into pivot and free groups,</p>'''+eq('x<sub>pivot</sub> + Fx<sub>free</sub> = 0<br>⇒ x<sub>pivot</sub> = −Fx<sub>free</sub>.')+'''
<p>Set the free-variable part to each column of the identity. All special solutions can be assembled at once:</p>'''+eq('N = [ −F ; I ], &nbsp; RN = 0.')+'''
<p>N has n rows and n − r columns. Its columns are independent because their free-variable entries form an identity. Their combinations give every solution.</p>
<h3>Keep track of variable order</h3>
<p>In the numerical example the grouped order is (x₁, x₃, x₂, x₄). To state answers in the original order (x₁, x₂, x₃, x₄), restore the rows accordingly. The resulting nullspace matrix is</p>'''+math('<mi>N</mi><mo>=</mo>'+mat(N),'In the original variable order, N equals [-2,2;1,0;0,-2;0,1].')+'''
<p>Its columns are s₁ and s₂. They satisfy AN = 0 and RN = 0 using the original column order of A and R.</p>
<aside class="reading-note"><strong>Ordering and software context.</strong> The lecture explicitly supposes the pivot columns come first when introducing the blocks. The row-restoration explanation here expands that assumption. Its MATLAB and teaching-code commands are historical remarks; a software nullspace routine may return a different basis for the same space.</aside>'''),
dict(id='transpose-example',start=1982.57,title='Apply the algorithm to the transpose',
 deck='Use B = Aᵀ to distinguish the second example from the first.',
 figure='10-transpose-example.svg',frame=10,frameTime=2103,kind='Blackboard redraw',
 caption='Strang’s second matrix is the transpose of the first. Its third column is the sum of its first two columns. Board reference: 35:03.',
 notes='''<p>For a second example, Strang transposes the original matrix and calls the new one A again. This edition calls it B = Aᵀ so the two calculations stay distinct:</p>'''+math('<mi>B</mi><mo>=</mo>'+mat(B),'B equals A transpose, [1,2,3;2,4,6;2,6,8;2,8,10].')+'''
<p>B has four rows and three columns. Its column 3 is column 1 plus column 2. The first two columns are independent, so we expect two pivot columns and one free column.</p>
<p>This is the transpose of the row relation in the first example: its third row was the sum of its first two rows. Transposition turns that into a column dependence.</p>
<p>The number of pivots stays two. The lecture states the general fact that A and Aᵀ have equal rank. Their nullspaces, however, can have different dimensions because they have different numbers of columns.</p>
<aside class="takeaway"><span>Predict before calculating</span><p>B has 3 variables and rank 2, so it should have one free variable and one independent special solution.</p></aside>'''),
dict(id='transpose-row-exchange',start=2105.17,title='Exchange rows when a pivot is available below',
 deck='This zero pivot position can be repaired by a row exchange.',
 figure='11-transpose-elimination.svg',frame=11,frameTime=2250,kind='Blackboard calculation',
 caption='Clearing the first column gives a zero second row. Exchange rows 2 and 3, then eliminate the 4 below the new pivot 2. Board reference: 37:30.',
 notes='''<p>The first pivot of B is 1. Subtract twice row 1 from each lower row:</p>'''+math(mat(B)+'<mo>→</mo>'+mat(B1),'Clearing the first column gives [1,2,3;0,0,0;0,2,2;0,4,4].')+'''
<p>The next pivot position contains zero, but unlike the first example there is a nonzero entry below it. Exchange rows 2 and 3 to bring a 2 into that position.</p>
<p>Now subtract twice the new row 2 from row 4. The echelon form is</p>'''+math('<msub><mi>U</mi><mi>B</mi></msub><mo>=</mo>'+mat(BU),'U for B equals [1,2,3;0,2,2;0,0,0;0,0,0].')+'''
<p>There are two pivots, in columns 1 and 2. In column 3, all remaining possible pivot entries are zero. We have checked the last column and can stop.</p>
<p>Thus rank(B) = 2. Variables x₁ and x₂ are pivot variables, and x₃ is the only free variable.</p>
<aside class="takeaway"><span>Two different responses to zero</span><p>If a nonzero pivot candidate exists below, exchange rows. If every candidate in that column is zero, move to the next column.</p></aside>'''),
dict(id='transpose-special-solution',start=2257.76,title='Find the transpose’s one special solution',
 deck='Set x₃ = 1 and back substitute through two equations.',
 figure='12-transpose-nullspace.svg',frame=12,frameTime=2425,kind='Blackboard calculation',
 caption='The second example has special solution (−1, −1, 1). The complete nullspace is the line of all its multiples. Board reference: 40:25.',
 notes='''<p>The nonzero echelon equations for B are</p>'''+eq('x₁ + 2x₂ + 3x₃ = 0,<br>2x₂ + 2x₃ = 0.')+'''
<p>Choose the free variable x₃ = 1. The lower equation gives x₂ = −1. The upper equation then becomes x₁ − 2 + 3 = 0, so x₁ = −1.</p>'''+math(mat(B)+mat(BS)+'<mo>=</mo>'+mat([[0],[0],[0],[0]]),'B times [-1;-1;1] equals the four-component zero vector.')+'''
<p>This is also a quick column check: minus column 1 minus column 2 plus column 3 is zero. The column dependence matches the solution coefficients.</p>'''+eq('N(B) = { c(−1, −1, 1)ᵀ : c ∈ R }.')+'''
<p>It is a line in R³. A single vector gives a basis; the parameter c is needed to describe the entire nullspace.</p>
<p>Compare the examples: A and B have the same rank 2, but A has four columns and a two-dimensional nullspace, whereas B has three columns and a one-dimensional nullspace.</p>'''),
dict(id='transpose-reduced-form',start=2431.51,title='Reduce the second example and read −F again',
 deck='The same block rule finishes the second calculation.',
 figure='13-transpose-rref.svg',frame=13,frameTime=2565,kind='Blackboard conclusion',
 caption='The reduced form for B has pivot identity I₂, free block F = (1, 1)ᵀ, and two zero rows. Its nullspace matrix is (−1, −1, 1)ᵀ. Board reference: 42:45.',
 notes='''<p>Continue from U<sub>B</sub>. Subtract its second row from its first to clear the 2 above the second pivot. Then divide row 2 by 2:</p>'''+math('<msub><mi>R</mi><mi>B</mi></msub><mo>=</mo>'+mat(BR),'The reduced form for B equals [1,0,1;0,1,1;0,0,0;0,0,0].')+'''
<p>The pivot columns come first in this example, so the top two rows are already [I F], with F = (1, 1)ᵀ. The two zero rows impose no additional conditions.</p>'''+math('<mi>F</mi><mo>=</mo>'+mat([[1],[1]])+'<mo>,</mo><mspace width="1em"/><msub><mi>N</mi><mi>B</mi></msub><mo>=</mo>'+mat(BS),'F equals [1;1], and the nullspace matrix for B equals [-1;-1;1].')+'''
<p>The free entry is 1, and the pivot entries are −F. This is exactly the special solution already obtained by back substitution.</p>
<h3>The algorithm to keep</h3>
<ol><li>Eliminate, exchanging rows or skipping columns as needed.</li><li>Locate the pivot columns and the free variables.</li><li>Set each free variable in turn to 1, with the others 0.</li><li>Solve for the pivot variables.</li><li>Take all linear combinations of the resulting special solutions.</li></ol>
<p>Reducing to R makes step 4 a direct reading of the free block, with a minus sign. The lecture closes with the homogeneous problem solved; the next lecture develops the full solution of Ax = b.</p>'''),
]


def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-7-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate the matrix calculations; completed parameterizations and the variable-order explanation expand the lecture as identified in the study text.</p></details></figure>'''


def main():
    nav,sections,count = [],[],0
    for i,ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start']<=c['start']<end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page = (ROOT/'web/lecture-7-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-7-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-7/manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Built lecture-7-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__=='__main__':
    main()
