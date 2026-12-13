#!/usr/bin/env python3
"""Build the illustrated four-subspace Lecture 10 reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][9]
FIGURES=ROOT/'book/lecture-10/figures'
BAD=[[1,2,3],[1,2,3],[2,5,8]]
A=[[1,2,3,1],[1,1,2,1],[1,2,3,1]]
R=[[1,0,1,1],[0,1,1,0],[0,0,0,0]]
E=[[-1,2,0],[1,-1,0],[-1,0,1]]
I=[[1,0,0],[0,1,0],[0,0,1]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)

CHAPTERS=[
dict(id='correcting-the-proposed-basis',start=0,title='Equal rows expose the earlier basis error',
 deck='Row dependence and column dependence meet in the rank.',
 figure='01-basis-correction.svg',frame=1,frameTime=250,kind='Blackboard correction',
 caption='The matrix with columns (1, 1, 2), (2, 2, 5), and (3, 3, 8) has two identical rows and rank 2. Strang corrects the proposed R³ basis from Lecture 9. Board reference: 4:10.',
 notes='''<p>Strang opens by correcting the proposed basis from the previous lecture. The vectors u = (1, 1, 2)ᵀ and v = (2, 2, 5)ᵀ are independent, but adding w = (3, 3, 8)ᵀ does not give a basis for R³.</p>'''+typed('<mi>M</mi>',BAD,'M equals [1,2,3;1,2,3;2,5,8].')+'''
<p>The first two rows are identical, so M cannot be invertible. Its first and third rows are independent, making its row space two-dimensional. Its column space also has dimension 2, so the three columns are dependent.</p>
<p>The dependence can be checked directly:</p>'''+eq('w = −u + 2v, &nbsp; or u − 2v + w = 0.')+'''
<p>The important new connection is that row information can reveal column information. The two spaces need not contain the same vectors, but their dimensions are always equal.</p>
<aside class="reading-note"><strong>Correction carried forward.</strong> Lecture 9’s reading edition already marked this slip. Here the lecturer explicitly corrects it. The displayed relation is an editorial check of the corrected conclusion.</aside>'''),
dict(id='define-the-four-spaces',start=261.50,title='Name all four fundamental subspaces',
 deck='The transpose turns rows into columns and supplies the fourth space.',
 figure='02-four-definitions.svg',frame=2,frameTime=500,kind='Blackboard definitions',
 caption='The four spaces are C(A), N(A), C(Aᵀ), and N(Aᵀ). The latter two are the row space and left nullspace of A. Board reference: 8:20.',
 notes='''<p>An m × n matrix A comes with four fundamental subspaces. The first two are familiar:</p>'''+eq('C(A) = {Ax : x ∈ Rⁿ},<br>N(A) = {x ∈ Rⁿ : Ax = 0}.')+'''
<p>The <em>row space</em> contains all combinations of A’s rows. To keep using column vectors, transpose each row. These become the columns of Aᵀ, so the row space is written C(Aᵀ).</p>'''+eq('C(Aᵀ) = {Aᵀy : y ∈ Rᵐ}.')+'''
<p>Transposition also supplies another nullspace:</p>'''+eq('N(Aᵀ) = {y ∈ Rᵐ : Aᵀy = 0}.')+'''
<p>This is the <em>left nullspace of A</em>. Its vectors describe combinations of A’s rows that give the zero row, just as N(A) describes combinations of columns that give the zero column.</p>
<p>All rows span the row space, but they are a basis only if independent. As with the column space, a spanning list may contain redundant vectors.</p>'''),
dict(id='where-the-spaces-live',start=508.41,title='Place the spaces in Rⁿ and Rᵐ',
 deck='Count components before comparing vectors or spaces.',
 figure='03-ambient-spaces.svg',frame=3,frameTime=700,kind='Reconstruction of the four-space sketch',
 caption='The row space and nullspace contain n-component vectors. The column space and left nullspace contain m-component vectors. The diagram is schematic. Board reference: 11:40.',
 notes='''<p>A column of A has m entries; a row has n. The equation Ax = 0 uses n unknowns, while Aᵀy = 0 uses m. Thus the spaces split into two ambient spaces:</p>
<div class="three-ideas"><div><span>IN Rⁿ</span><h3>C(Aᵀ) and N(A)</h3><p>Row combinations and homogeneous input vectors.</p></div><div><span>IN Rᵐ</span><h3>C(A) and N(Aᵀ)</h3><p>Column combinations and left-null vectors.</p></div><div><span>SHAPE</span><h3>A is m × n</h3><p>A maps n-component inputs to m-component outputs.</p></div></div>
<p>For the three-by-four example used later, the row-space and nullspace vectors have four components. The column-space and left-nullspace vectors have three.</p>
<p>Equal dimensions do not identify spaces. Row space and column space can even live in different ambient spaces. A drawing organizes their names and component counts; it does not replace their defining equations.</p>'''),
dict(id='column-space-basis',start=704.82,title='Use original pivot columns for the column space',
 deck='A basis answers both what the space is and how large it is.',
 figure='04-column-space-basis.svg',frame=4,frameTime=865,kind='Blackboard basis rule',
 caption='Reduce A to identify pivot columns, then take those columns from the original A. There are r of them, so dim C(A) = r. Board reference: 14:25.',
 notes='''<p>To understand each space, Strang asks two questions: how can we construct a basis, and what is its dimension?</p>
<p>For the column space, row reduction identifies the pivot indices. The corresponding columns of the <em>original A</em> are independent and span all columns. They form a basis for C(A).</p>'''+eq('Basis for C(A): original pivot columns.<br>dim C(A) = r.')+'''
<p>The rank r counts the pivots. Every nonpivot column is a combination of pivot columns; elimination preserves those dependence coefficients.</p>
<p>Do not substitute the pivot columns of the reduced matrix for the original ones. Row operations can change the column space as a set, even though its dimension stays r. The worked example below makes that difference visible.</p>'''),
dict(id='equal-row-and-column-rank',start=882.46,title='The row space has the same dimension as the column space',
 deck='Rank counts independent rows as well as independent columns.',
 figure='05-equal-rank.svg',frame=5,frameTime=980,kind='Blackboard rank theorem',
 caption='The opening matrix has two independent rows, so its column space is also two-dimensional. In general dim C(Aᵀ) = dim C(A) = r. Board reference: 16:20.',
 notes='''<p>The central rank theorem is</p>'''+eq('dim C(Aᵀ) = dim C(A) = r,<br>rank(Aᵀ) = rank(A).')+'''
<p>The opening example explains why this matters. Two identical rows immediately rule out three independent rows. Since the remaining two distinct rows are independent, the row dimension is exactly 2. The column dimension is therefore also 2.</p>
<p>This theorem applies to rectangular matrices too. It does not assert that row and column spaces are equal; it asserts that their basis sizes are equal.</p>
<p>The row-reduction argument developed shortly will produce r independent nonzero rows spanning the original row space. That proves its dimension is r, matching the number of original pivot columns.</p>'''),
dict(id='the-four-dimensions',start=1026.79,title='Count the two nullspaces by their free variables',
 deck='The four dimensions are r, n − r, r, and m − r.',
 figure='06-four-dimensions.svg',frame=6,frameTime=1260,kind='Blackboard dimension summary',
 caption='N(A) has one special solution for each of n − r free variables. Applying the same rule to Aᵀ gives dim N(Aᵀ) = m − r. Board reference: 21:00.',
 notes='''<p>We already know how to build a basis for N(A): choose one free variable to be 1 and the others to be 0, then solve for the pivot variables. Repeat for each free variable.</p>
<p>The special solutions are independent because their free-coordinate patterns are distinct coordinate vectors. They span the nullspace because every homogeneous solution is determined by its free values.</p>'''+eq('dim N(A) = n − r.')+'''
<p>Now apply the same reasoning to Aᵀ. This matrix has m columns and the same rank r. Its homogeneous system therefore has m − r free variables:</p>'''+eq('dim N(Aᵀ) = m − r.')+'''
<div class="table-scroll"><table class="case-table"><thead><tr><th>Space</th><th>Ambient space</th><th>Dimension</th><th>Basis construction</th></tr></thead><tbody>
<tr data-space="column"><td>C(A)</td><td>Rᵐ</td><td>r</td><td>Original pivot columns</td></tr>
<tr data-space="null"><td>N(A)</td><td>Rⁿ</td><td>n − r</td><td>Special solutions of Ax = 0</td></tr>
<tr data-space="row"><td>C(Aᵀ)</td><td>Rⁿ</td><td>r</td><td>Nonzero rows of reduced R, transposed</td></tr>
<tr data-space="left"><td>N(Aᵀ)</td><td>Rᵐ</td><td>m − r</td><td>Special solutions of Aᵀy = 0, or tracked elimination</td></tr>
</tbody></table></div>
<p>The two dimensions in Rⁿ add to n; the two in Rᵐ add to m. The following sections supply the row-space and tracked-elimination basis constructions in detail.</p>'''),
dict(id='reduce-the-working-matrix',start=1269.79,title='Reduce the familiar three-by-four matrix',
 deck='Two pivots and two free columns emerge from three row operations.',
 figure='07-row-reduction.svg',frame=7,frameTime=1440,kind='Blackboard calculation',
 caption='Subtract row 1 from rows 2 and 3, reverse the sign of row 2, then clear the 2 above its pivot. The result is R. Board reference: 24:00.',
 notes='''<p>The example returns to the matrix from Lecture 9:</p>'''+typed('<mi>A</mi>',A,'A equals [1,2,3,1;1,1,2,1;1,2,3,1].')+'''
<p>Perform R₂ ← R₂ − R₁ and R₃ ← R₃ − R₁. This leaves</p>'''+typed('<mi>U</mi>',[[1,2,3,1],[0,-1,-1,0],[0,0,0,0]],'The intermediate matrix is [1,2,3,1;0,-1,-1,0;0,0,0,0].')+'''
<p>Multiply row 2 by −1 to make its pivot 1. Then subtract twice this new row 2 from row 1:</p>'''+typed('<mi>R</mi>',R,'The reduced matrix R equals [1,0,1,1;0,1,1,0;0,0,0,0].')+'''
<p>Columns 1 and 2 are pivot columns, columns 3 and 4 are free, and rank(A) = 2. The zero bottom row reflects the original equality of rows 1 and 3.</p>
<p>We now use A and R for different basis tasks. The original pivot columns give C(A); the nonzero reduced rows give the row space.</p>'''),
dict(id='what-row-operations-preserve',start=1436.34,title='Row operations preserve the row space, but can move the column space',
 deck='Equal rank does not mean equal column spaces.',
 figure='08-preserved-spaces.svg',frame=8,frameTime=1510,kind='Blackboard comparison with explicit planes',
 caption='C(A) is the plane x = z, while C(R) is the plane z = 0. Their row spaces are equal. The plane equations are editorial checks. Board reference: 25:10.',
 notes='''<p>The column spaces of A and R are different. The vector (1, 1, 1)ᵀ is a column of A, but cannot lie in C(R), whose vectors all have third component zero.</p>
<p>More explicitly, the two independent original pivot columns span the plane x = z. The pivot columns of R are e₁ and e₂, which span z = 0:</p>'''+eq('C(A) = {(t, s, t)ᵀ : t, s ∈ R},<br>C(R) = {(t, s, 0)ᵀ : t, s ∈ R}.')+'''
<p>Both planes have dimension 2, but they are different subsets of R³.</p>
<p>Row space behaves differently. Each new row is a combination of old rows, and every allowed row operation can be reversed. The old rows are therefore also combinations of the new ones. The two row spans are exactly equal.</p>
<p>The homogeneous solution set also stays fixed: Ax = 0 and Rx = 0 are equivalent systems. Thus N(A) = N(R).</p>
<aside class="reading-note"><strong>Explicit comparison.</strong> The lecture supplies the column-space counterexample and the row-space conclusion. The plane equations and nullspace restatement make the preserved and changed sets precise.</aside>'''),
dict(id='a-row-space-basis',start=1524.69,title='The nonzero rows of R form a row-space basis',
 deck='Reversibility proves spanning; pivot positions prove independence.',
 figure='09-row-space-basis.svg',frame=9,frameTime=1770,kind='Blackboard proof with coordinate formulas',
 caption='The row-space basis is (1, 0, 1, 1)ᵀ and (0, 1, 1, 0)ᵀ. The first r rows of R work; the first r rows of the original A need not always work. Board reference: 29:30.',
 notes='''<p>Read the two nonzero rows of R and stand them up as column vectors:</p>'''+math('<msub><mi>q</mi><mn>1</mn></msub><mo>=</mo>'+mat([[1],[0],[1],[1]])+'<mo>,</mo><mspace width="1em"/><msub><mi>q</mi><mn>2</mn></msub><mo>=</mo>'+mat([[0],[1],[1],[0]]),'A row-space basis is q1=[1;0;1;1] and q2=[0;1;1;0].')+'''
<p>These are independent: in a combination αq₁ + βq₂, the first component is α and the second is β. A zero vector forces both coefficients to vanish.</p>
<p>They span the row space because row reduction is reversible. Let aᵢ denote the original row i, written as a column. In this example the relations are</p>'''+eq('q₁ = −a₁ + 2a₂, &nbsp; q₂ = a₁ − a₂,<br>a₁ = q₁ + 2q₂, &nbsp; a₂ = q₁ + q₂, &nbsp; a₃ = a₁.')+'''
<p>Each list is built from the other. The shared row space is</p>'''+eq('C(Aᵀ) = {(α, β, α + β, α)ᵀ : α, β ∈ R}.')+'''
<p>In general, the r nonzero rows of a reduced echelon matrix are independent because of their pivot positions. They span the original row space, so dim C(Aᵀ) = r.</p>
<aside class="takeaway"><span>Use the correct source matrix</span><p>For a column-space basis, take pivot columns from A. For a row-space basis, take nonzero rows from R and transpose them.</p></aside>
<aside class="reading-note"><strong>Relations written out.</strong> The lecture explains the forward and reverse row operations. The coefficient identities above are their explicit values for this example.</aside>'''),
dict(id='why-left-nullspace',start=1788.80,title='A left-null vector annihilates A from the left',
 deck='Aᵀy = 0 is equivalent to yᵀA = 0.',
 figure='10-left-nullspace.svg',frame=10,frameTime=1940,kind='Blackboard transpose argument',
 caption='Transposing Aᵀy = 0 reverses the product order, giving yᵀA = 0. The coefficient vector y has m entries. Board reference: 32:20.',
 notes='''<p>The fourth space contains vectors y satisfying Aᵀy = 0. Why call it the left nullspace of A?</p>
<p>Transpose the whole equation. A product reverses order under transpose:</p>'''+eq('(Aᵀy)ᵀ = yᵀ(Aᵀ)ᵀ = yᵀA = 0ᵀ.')+'''
<p>The row vector yᵀ now sits on the left of A. Its entries weight the rows of A, and the result is the zero row.</p>
<p>Thus a left-null vector encodes a row dependence. In comparison, a vector in N(A) encodes a column dependence.</p>
<p>The convention in this edition, as in the lecture, is to keep y as a column with m components and define the space using Aᵀy = 0. Its transpose yᵀ has shape 1 × m, so yᵀA has shape 1 × n.</p>'''),
dict(id='track-elimination-with-the-identity',start=2005.97,title='Track every row operation beside the identity',
 deck='The right-hand block records an invertible matrix E with EA = R.',
 figure='11-track-elimination.svg',frame=11,frameTime=2280,kind='Blackboard augmented construction',
 caption='Apply the operations that reduce A to both blocks of [A | Iₘ]. They produce [R | E] with EA = R. In the square invertible case E = A⁻¹. Board reference: 38:00.',
 notes='''<p>To recover the left nullspace without starting a new reduction of Aᵀ, keep a record of the operations used on A. Append the m × m identity:</p>'''+eq('[ A | Iₘ ] → [ R | E ].')+'''
<p>Apply every operation to the entire augmented row. If their combined effect is multiplication by E on the left, the identity block becomes E and the original block becomes EA. Consequently,</p>'''+eq('EA = R.')+'''
<p>E is invertible because every elementary row operation is reversible. It is an m × m change of rows, even if A is rectangular.</p>
<p>When A is square and invertible, R = I, so EA = I and E = A⁻¹. For a rectangular A, E is still a valid invertible row-operation matrix, but it is not an inverse of A.</p>
<aside class="reading-note"><strong>Where to stop.</strong> Reduce the A block to R and carry those same operations through the identity block. The displayed [R | E] need not be the full reduced echelon form of the entire augmented array: further pivots inside E can change its entries. The board’s E records the stated reduction of A.</aside>'''),
dict(id='extract-the-left-null-basis',start=2300.37,title='Read the left-nullspace basis from the zero rows',
 deck='The matching rows of E are the row-dependence coefficients.',
 figure='12-left-null-basis.svg',frame=12,frameTime=2400,kind='Blackboard computation and summary',
 caption='For this A, E = (−1, 2, 0; 1, −1, 0; −1, 0, 1). Its last row annihilates A, so (−1, 0, 1)ᵀ is a left-nullspace basis. Board reference: 40:00.',
 notes='''<p>Repeat the three reduction steps on I₃. Subtract row 1 from rows 2 and 3; multiply row 2 by −1; then subtract twice the new row 2 from row 1. The accumulated matrix is</p>'''+typed('<mi>E</mi>',E,'E equals [-1,2,0;1,-1,0;-1,0,1].')+'''
<p>Its product with the original matrix checks the calculation:</p>'''+math('<mi>E</mi><mi>A</mi><mo>=</mo>'+mat(R),'E A equals [1,0,1,1;0,1,1,0;0,0,0,0].')+'''
<p>The last row of R is zero. Therefore the last row of E, (−1, 0, 1), gives a zero row combination of A. Transpose it to obtain</p>'''+typed('<mi>y</mi>',[[-1],[0],[1]],'A left-nullspace basis vector is y=[-1;0;1].')+'''
<p>Indeed, yᵀA = −row₁(A) + row₃(A) = 0. Since m − r = 3 − 2 = 1, this single nonzero vector is a basis for N(Aᵀ).</p>
<p>In general, the m − r rows of E corresponding to zero rows of R are independent, since they are a subset of the rows of an invertible matrix. Each annihilates A, so their transposes form a basis for the left nullspace.</p>
<p>For this example all four dimensions are now accounted for: the row space and nullspace in R⁴ have dimensions 2 and 2; the column space and left nullspace in R³ have dimensions 2 and 1.</p>
<p>For reference, the two special solutions of Ax = 0 from Lecture 9 are</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat([[-1],[-1],[1],[0]])+'<mo>,</mo><mspace width="1em"/><msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat([[-1],[0],[0],[1]]),'A nullspace basis is s1=[-1;-1;1;0] and s2=[-1;0;0;1].')+'''
<p>Their combinations are (−c − d, −c, c, d)ᵀ, matching every solution of the two reduced homogeneous equations. Together with the original pivot columns, the reduced row basis, and y, they complete the example’s four bases.</p>
<aside class="reading-note"><strong>General basis argument.</strong> The lecture identifies the relevant row of E and states the construction. Independence and the dimension count above explain why the selected rows always form a basis.</aside>'''),
dict(id='matrices-can-be-vectors',start=2553.70,title='Matrices themselves can form a vector space',
 deck='The required operations are addition and scalar multiplication.',
 figure='13-matrix-vector-space.svg',frame=13,frameTime=2700,kind='Blackboard change of viewpoint',
 caption='The space M consists of all real three-by-three matrices. Its “vectors” can be added and multiplied by scalars. Matrix multiplication is extra structure. Board reference: 45:00.',
 notes='''<p>In the closing minutes, Strang expands the meaning of a vector. A vector need not be drawn as an arrow or written as a single column. Consider M, the set of all real three-by-three matrices.</p>
<p>The vector-space operations are familiar: add two matrices entry by entry, and multiply every entry by a real scalar. Combinations such as 3P − 5Q stay in M. The zero vector is now the all-zero matrix.</p>
<p>These operations obey the vector-space rules. For example, addition is associative and commutative, the zero matrix leaves P unchanged, and multiplying P by 1 returns P.</p>
<p>The fact that matrices also have a matrix product PQ is irrelevant to this question. A vector space requires addition and scalar multiplication; it does not require a product of two vectors.</p>
<aside class="takeaway"><span>The object changes; the definitions stay</span><p>Independence, spanning, basis, and dimension apply to lists of matrices using exactly the same linear-combination tests.</p></aside>'''),
dict(id='matrix-subspaces-and-intersection',start=2714.22,title='Upper triangular and symmetric matrices are subspaces',
 deck='Their intersection consists exactly of diagonal matrices.',
 figure='14-matrix-subspaces.svg',frame=14,frameTime=2805,kind='Blackboard subspaces with entry patterns',
 caption='Inside M, the upper triangular matrices U and symmetric matrices S are subspaces. A matrix that belongs to both must be diagonal, so U ∩ S = D. Board reference: 46:45.',
 notes='''<p>Within M, let U contain all upper triangular three-by-three matrices and S contain all symmetric three-by-three matrices.</p>
<p>Both sets contain the zero matrix. Adding upper triangular matrices leaves zeros below the diagonal, and scalar multiplication preserves them. Adding symmetric matrices preserves Pᵀ = P, and scalar multiplication does too. Thus both are subspaces.</p>
<p>What belongs to their intersection? An upper triangular matrix has zero entries below its diagonal. If it is also symmetric, each matching entry above the diagonal must be zero too. Only the diagonal entries remain free.</p>'''+eq('U ∩ S = D, the subspace of diagonal matrices.')+'''
<p>Conversely, every diagonal matrix is both upper triangular and symmetric, so the equality holds in both directions.</p>
<p>The lecture leaves the upper triangular and symmetric basis counts for the next lecture. It closes by constructing a basis for D.</p>'''),
dict(id='a-basis-of-diagonal-matrices',start=2847.63,title='Count basis matrices to find the diagonal dimension',
 deck='Three independent diagonal directions give dim D = 3.',
 figure='15-diagonal-basis.svg',frame=15,frameTime=2915,kind='Blackboard basis with coefficient check',
 caption='Strang chooses three diagonal matrices, supported at the three separate diagonal entries. Nonzero scaling of those entries preserves a basis. Board reference: 48:35.',
 notes='''<p>A diagonal matrix has three freely chosen entries. A convenient basis uses one nonzero entry at a time. In the lecture’s final choice, the diagonal entries are 1, 3, and 7:</p>'''+math('<msub><mi>D</mi><mn>1</mn></msub><mo>=</mo>'+mat([[1,0,0],[0,0,0],[0,0,0]])+'<mo>,</mo><mspace width=".6em"/><msub><mi>D</mi><mn>2</mn></msub><mo>=</mo>'+mat([[0,0,0],[0,3,0],[0,0,0]])+'<mo>,</mo><mspace width=".6em"/><msub><mi>D</mi><mn>3</mn></msub><mo>=</mo>'+mat([[0,0,0],[0,0,0],[0,0,7]]),'The basis matrices are diagonal with diagonal lists (1,0,0), (0,3,0), and (0,0,7).')+'''
<p>The matrices are independent: if αD₁ + βD₂ + γD₃ is zero, the diagonal entries force α = 0, 3β = 0, and 7γ = 0.</p>
<p>They span D because any diagonal matrix can be written</p>'''+eq('diag(a, b, c) = aD₁ + (b/3)D₂ + (c/7)D₃.')+'''
<p>The three coefficients can choose the three diagonal entries separately. Therefore {D₁, D₂, D₃} is a basis and dim D = 3. Replacing the nonzero 3 and 7 by 1 gives the usual diagonal coordinate basis.</p>
<aside class="reading-note"><strong>Coefficient check added.</strong> The lecture states independence and spanning for its displayed diagonal matrices. The entrywise argument above verifies both properties explicitly.</aside>'''),
]

def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-10-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate its definitions, matrix calculations, and arguments. Completed calculations, schematic diagrams, and clarifications are identified in the study text.</p></details></figure>'''


def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end]
        count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-10-book.html').read_text()
    page=page.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-10-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-10/manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Built lecture-10-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__=='__main__':main()
