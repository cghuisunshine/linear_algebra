#!/usr/bin/env python3
"""Build Lecture 13's illustrated first-quiz review edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][12]
FIGURES=ROOT/'book/lecture-13/figures'
U=[[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]]
A=[[1,-1,0],[2,-2,0],[1,-1,0]]
J=[[0,1],[0,0]]
C=[[1,1,0],[0,1,0],[1,0,1]]
D=[[1,0,-1,2],[0,1,1,-1],[0,0,0,0]]
B=[[1,1,0,1],[0,1,1,-1],[1,0,-1,2]]
S1=[[1],[-1],[1],[0]]
S2=[[-2],[1],[0],[1]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)

CHAPTERS=[
dict(id='dimensions-of-a-span',start=0,title='Three nonzero vectors can span one, two, or three dimensions',
 deck='Count independent directions, rather than components.',
 figure='01-span-dimensions.svg',frame=1,frameTime=145,kind='Blackboard question with examples',
 caption='For nonzero u, v, w in R⁷, dim span{u, v, w} can be 1, 2, or 3. Coordinate-vector examples make all three possibilities explicit. Board reference: 2:25.',
 notes='''<p>The first review question asks what dimensions can be spanned by three nonzero vectors u, v, and w in R⁷. The answer is</p>'''+eq('dim span{u, v, w} ∈ {1, 2, 3}.')+'''
<p>The dimension cannot exceed three because the list has only three vectors. It cannot be zero because the span contains a nonzero vector.</p>
<p>All three possibilities occur. Using coordinate vectors in R⁷, the lists {e₁, 2e₁, 3e₁}, {e₁, e₂, e₁ + e₂}, and {e₁, e₂, e₃} have span dimensions 1, 2, and 3, respectively.</p>
<p>Seven is the ambient dimension; it does not force the span to have dimension seven. If all three vectors had been allowed to be zero, dimension zero would also be possible.</p>
<aside class="reading-note"><strong>Examples supplied.</strong> The lecture gives the dimension bounds. The three lists above realize each allowed case.</aside>'''),
dict(id='tall-matrix-and-stacked-copy',start=149.25,title='Stacking a multiple of U adds no new column freedom',
 deck='A five-by-three matrix of rank three has no nonzero null vectors.',
 figure='02-tall-and-stacked.svg',frame=2,frameTime=360,kind='Blackboard rank and block reduction',
 caption='U has shape 5 × 3 and rank 3. Stacking U above 2U gives a 10 × 3 matrix B with the same rank and nullspace. Board reference: 6:00.',
 notes='''<p>The next question starts with a five-by-three echelon matrix U with three pivots. Every column is a pivot column, so</p>'''+eq('N(U) = {(0, 0, 0)ᵀ}, &nbsp; rank U = 3.')+'''
<p>For the block reductions, the lecturer then assumes U is in <em>reduced</em> row echelon form. With full column rank, that determines U completely:</p>'''+typed('<mi>U</mi>',U,'The reduced five-by-three U is the three-by-three identity followed by two zero rows.')+'''
<p>Now stack U and twice U:</p>'''+math('<mi>B</mi><mo>=</mo>'+mat([['U'],['2U']])+'<mo>→</mo>'+mat([['U'],['0']]),'The stacked matrix B=[U;2U] reduces to [U;0] by subtracting twice each top-block row from the corresponding bottom-block row.')+'''
<p>Subtract twice each top-block row from its corresponding bottom-block row. The added five rows vanish. B has ten rows but still only three independent columns, so rank B = 3 and N(B) = {0}.</p>
<p>In reduced form its first three rows are I₃ and its remaining seven rows are zero.</p>'''),
dict(id='two-by-two-block-reduction',start=361.81,title='A two-by-two block array has rank six',
 deck='Clear both off-diagonal blocks, then move all zero rows to the bottom.',
 figure='03-block-reduction.svg',frame=3,frameTime=505,kind='Blackboard block calculation',
 caption='C = [U U; U 0] reduces through [U U; 0 −U] to [U 0; 0 U]. Reordering the zero rows produces the actual reduced echelon form. Board reference: 8:25.',
 notes='''<p>Use the same five-by-three reduced U to build a ten-by-six matrix:</p>'''+math('<mi>C</mi><mo>=</mo>'+mat([['U','U'],['U','0']])+'<mo>→</mo>'+mat([['U','U'],['0','−U']])+'<mo>→</mo>'+mat([['U','0'],['0','U']]),'C=[U,U;U,0] becomes [U,U;0,-U] after subtracting the top block from the bottom, and then becomes [U,0;0,U] after clearing and changing signs.')+'''
<p>First replace the lower five rows by lower minus upper. Next add the new lower block to the upper block, which clears the upper-right U. Finally change the signs of the lower block.</p>
<p>There are now two independent groups of three pivots, giving rank C = 6. However, the diagonal block array still has two zero rows from the first U sitting above the nonzero rows of the second U.</p>
<p>Move those zero rows to the bottom. The strict reduced row echelon form is</p>'''+eq('R(C) = [ I₆ ; 0₄×₆ ].')+'''
<p>A direct nullspace check gives the same result. If C(p, q)ᵀ = 0, then Up = 0 and U(p + q) = 0. Since N(U) = {0}, p = q = 0, so all six columns are independent.</p>
<aside class="reading-note"><strong>Block operations written precisely.</strong> The lecture describes the reduction and the final zero-row shuffle. The intermediate sign and the nullspace argument are made explicit here.</aside>'''),
dict(id='left-nullspace-dimension',start=543.33,title='For N(Cᵀ), subtract rank from C’s row count',
 deck='C has ten rows, six columns, and rank six.',
 figure='04-four-dimensions.svg',frame=4,frameTime=625,kind='Blackboard dimension count',
 caption='C is 10 × 6 of rank 6, so dim N(Cᵀ) = 10 − 6 = 4. Both row and column spaces have dimension 6; N(C) has dimension 0. Board reference: 10:25.',
 notes='''<p>Be careful which side supplies the free variables. C is ten by six, but Cᵀ is six by ten. The equation Cᵀy = 0 has ten unknowns and rank six:</p>'''+eq('dim N(Cᵀ) = m − r = 10 − 6 = 4.')+'''
<div class="table-scroll"><table class="case-table"><thead><tr><th>Space</th><th>Ambient space</th><th>Dimension</th></tr></thead><tbody>
<tr data-space="column"><td>C(C)</td><td>R¹⁰</td><td>6</td></tr>
<tr data-space="null"><td>N(C)</td><td>R⁶</td><td>0</td></tr>
<tr data-space="row"><td>C(Cᵀ)</td><td>R⁶</td><td>6</td></tr>
<tr data-space="left"><td>N(Cᵀ)</td><td>R¹⁰</td><td>4</td></tr>
</tbody></table></div>
<p>The two dimensions in R⁶ sum to 6; the two in R¹⁰ sum to 10. Full column rank eliminates N(C), but it need not eliminate N(Cᵀ).</p>
<aside class="reading-note"><strong>Notation.</strong> Here C(C) means “the column space of the matrix named C.” The four-space table gathers the dimension counts behind the question.</aside>'''),
dict(id='read-the-complete-solution',start=637.63,title='Read rank and nullity from a complete solution',
 deck='The arbitrary directions describe the entire nullspace.',
 figure='05-solution-data.svg',frame=5,frameTime=805,kind='Blackboard reverse problem',
 caption='The given complete solution is x = (2, 0, 0)ᵀ + c(1, 1, 0)ᵀ + d(0, 0, 1)ᵀ for Ax = (2, 4, 2)ᵀ. The two independent free directions give nullity 2 and rank 1. Board reference: 13:25.',
 notes='''<p>The next problem reverses the usual order: the complete solution is given, while the matrix is unknown.</p>'''+math('<mi>A</mi><mi>x</mi><mo>=</mo>'+mat([[2],[4],[2]])+'<mo>,</mo><mspace width="1em"/><mi>x</mi><mo>=</mo>'+mat([[2],[0],[0]])+'<mo>+</mo><mi>c</mi>'+mat([[1],[1],[0]])+'<mo>+</mo><mi>d</mi>'+mat([[0],[0],[1]]),'Ax=[2;4;2] has complete solution [2;0;0]+c[1;1;0]+d[0;0;1].')+'''
<p>The three-component x and right-hand side make A a three-by-three matrix. The two vectors with arbitrary coefficients must be in N(A), because varying either coefficient leaves Ax unchanged.</p>
<p>They are independent and describe all homogeneous freedom because the solution was specified as <em>complete</em>. Therefore</p>'''+eq('dim N(A) = 2, &nbsp; rank A = 3 − 2 = 1.')+'''
<p>Consequently, the row and column spaces each have dimension 1, and the left nullspace has dimension 2.</p>
<aside class="takeaway"><span>Read the data carefully</span><p>A complete solution gives one particular vector and every nullspace direction. A list of only some solutions would not by itself determine the nullity.</p></aside>'''),
dict(id='recover-the-matrix',start=824.01,title='Recover A one column at a time',
 deck='The particular vector fixes column 1; the null vectors fix columns 2 and 3.',
 figure='06-recovered-matrix.svg',frame=6,frameTime=945,kind='Blackboard column reconstruction',
 caption='A(2, 0, 0)ᵀ = (2, 4, 2)ᵀ fixes the first column. The null vectors (1, 1, 0)ᵀ and (0, 0, 1)ᵀ force column 2 to be its negative and column 3 to be zero. Board reference: 15:45.',
 notes='''<p>Let a₁, a₂, and a₃ denote A’s columns. The particular vector gives 2a₁ = (2, 4, 2)ᵀ, so a₁ = (1, 2, 1)ᵀ.</p>
<p>The first null vector gives a₁ + a₂ = 0, hence a₂ = −a₁. The second null vector is e₃, so a₃ = 0. We have recovered</p>'''+typed('<mi>A</mi>',A,'A=[1,-1,0;2,-2,0;1,-1,0].')+'''
<p>The matrix has rank 1, as predicted. Applying it to any vector gives</p>'''+eq('Ax = (x₁ − x₂)(1, 2, 1)ᵀ.')+'''
<p>For the original right-hand side, the only constraint is x₁ − x₂ = 2; x₃ is free. This reproduces the supplied complete solution exactly.</p>'''),
dict(id='solvability-and-full-rank',start=953.05,title='Solvability asks whether b lies in the column space',
 deck='Distinguish “every b” from “at most one solution.”',
 figure='07-solvability.svg',frame=7,frameTime=1085,kind='Blackboard consistency with full-rank summary',
 caption='For the reconstructed A, Ax = b is solvable exactly when b is a multiple of (1, 2, 1)ᵀ. The full-rank rules clarify the lecturer’s reminder about r = m and r = n. Board reference: 18:05.',
 notes='''<p>The reconstructed matrix can produce only multiples of its first column:</p>'''+eq('C(A) = span{(1, 2, 1)ᵀ}.')+'''
<p>Thus Ax = b is consistent exactly when b₂ = 2b₁ and b₃ = b₁. For b = t(1, 2, 1)ᵀ, one complete solution is</p>'''+eq('x = (t, 0, 0)ᵀ + c(1, 1, 0)ᵀ + d(0, 0, 1)ᵀ.')+'''
<p>Every consistent right-hand side has infinitely many solutions because the nullspace has dimension 2. A right-hand side outside that line has no solution.</p>
<p>Strang then recalls the full-rank cases for a general m × n matrix:</p>'''+eq('r = m: every b ∈ Rᵐ is attainable.<br>r = n: each attainable b has a unique solution.<br>r = m = n: every b has exactly one solution.')+'''
<p>Full row rank concerns existence for every right-hand side. Full column rank concerns uniqueness whenever a solution exists. The square invertible case has both properties.</p>
<aside class="reading-note"><strong>Full-rank rules expanded.</strong> The lecture briefly recalls the r = m and r = n cases. The statements above separate their consequences.</aside>'''),
dict(id='square-trivial-nullspaces',start=1111.01,title='For a square matrix, one trivial nullspace forces the other',
 deck='The square hypothesis makes the two nullities equal.',
 figure='08-square-nullspaces.svg',frame=8,frameTime=1150,kind='Spoken review with dimension argument',
 caption='If A is square and N(A) = {0}, then A has full rank and N(Aᵀ) = {0}. A tall rectangular example shows why the square hypothesis matters. Video reference: 19:10.',
 notes='''<p>For a square n × n matrix, N(A) = {0} means n − r = 0. Thus r = n. The transpose has the same rank and the same number of columns, so N(Aᵀ) = {0} too.</p>
<p>For a rectangular matrix, the nullities are n − r and m − r, which need not match. For example, the five-by-three full-column-rank U from the earlier problem has nullity 0, while Uᵀ has nullity 2.</p>
<p>Always carry the matrix shape alongside the rank. It determines which dimensions can be inferred from a trivial nullspace.</p>'''),
dict(id='matrix-subspace-tests',start=1151.63,title='Neither invertible nor singular matrices form a subspace',
 deck='Containing zero is necessary, but closure under addition is still required.',
 figure='09-subspace-counterexamples.svg',frame=9,frameTime=1230,kind='Spoken review with explicit counterexamples',
 caption='Among five-by-five matrices, the invertible set excludes zero. The singular set includes zero but fails addition: complementary singular diagonal matrices can sum to I₅. Video reference: 20:30.',
 notes='''<p>All real five-by-five matrices form a 25-dimensional vector space. Restricting to invertible matrices fails the subspace test immediately: zero times an invertible matrix is the noninvertible zero matrix.</p>
<p>Addition can fail too: I₅ and −I₅ are both invertible, but their sum is zero.</p>
<p>The singular matrices contain zero, but they still fail addition. For example,</p>'''+eq('P = diag(1, 1, 1, 1, 0),<br>Q = diag(0, 0, 0, 0, 1),<br>P + Q = I₅.')+'''
<p>Both summands are singular, while their sum is invertible. A set needs all the subspace conditions, not just the zero vector.</p>
<aside class="reading-note"><strong>Counterexamples supplied.</strong> Strang explains both failures. The identity pair and complementary diagonal pair verify them explicitly.</aside>'''),
dict(id='nonzero-square-zero',start=1234.34,title='A nonzero matrix can have square zero',
 deck='Matrix multiplication permits behavior that scalar multiplication does not.',
 figure='10-square-zero.svg',frame=10,frameTime=1320,kind='Blackboard counterexample',
 caption='J = [0 1; 0 0] is nonzero, but J² = 0. It sends e₂ to e₁ and then e₁ to zero. Board reference: 22:00.',
 notes='''<p>The statement “B² = 0 implies B = 0” is false for square matrices. The lecturer uses the counterexample</p>'''+typed('<mi>J</mi>',J,'J=[0,1;0,0].')+'''
<p>Direct multiplication gives</p>'''+math('<msup><mi>J</mi><mn>2</mn></msup><mo>=</mo>'+mat(J)+mat(J)+'<mo>=</mo>'+mat([[0,0],[0,0]]),'J squared is the zero two-by-two matrix.')+'''
<p>The action on coordinate vectors explains why: J sends e₂ to e₁ and sends e₁ to zero. After two applications, every vector has reached zero, even though the first application need not give zero.</p>
<p>This matrix will also supply a useful counterexample when comparing row and column spaces later in the review.</p>
<aside class="reading-note"><strong>Notation separated.</strong> The lecture calls its square-zero example B. This edition calls it J to distinguish it from the larger matrix B in the next worked problem.</aside>'''),
dict(id='square-independent-columns',start=1325.27,title='Independent columns solve every square system',
 deck='A square matrix with independent columns is invertible.',
 figure='11-square-solvability.svg',frame=11,frameTime=1515,kind='Spoken true-or-false with rank argument',
 caption='For an m × m matrix, independent columns mean rank m. Therefore the column space is Rᵐ, and Ax = b has one solution for every b. Video reference: 25:15.',
 notes='''<p>Is a system of m equations in m unknowns solvable for every right-hand side if its columns are independent? Yes.</p>
<p>There are m independent columns in Rᵐ. They form a basis for all of Rᵐ, so every b can be expressed as their combination. Independence also makes the coefficients unique.</p>'''+eq('m × m and independent columns<br>⇒ rank m ⇒ invertible ⇒ exactly one solution for every b.')+'''
<p>The square condition matters. The two-by-one matrix (1, 0)ᵀ has an independent column, but it cannot produce (0, 1)ᵀ. A tall full-column-rank matrix guarantees uniqueness for consistent systems, not consistency for every b.</p>'''),
dict(id='invertible-left-factor',start=1526.36,title='An invertible left factor leaves the nullspace unchanged',
 deck='Use the factorization instead of multiplying everything out.',
 figure='12-factored-matrix.svg',frame=12,frameTime=1845,kind='Blackboard factored example',
 caption='In this new problem B = CD, where C is an invertible three-by-three matrix and D is already reduced. Thus N(B) = N(D), rank B = 2, and N(B) lies in R⁴. Board reference: 30:45.',
 notes='''<p>The next matrix is given as a product. The letters B and C are reused in this new problem; they no longer denote the earlier block matrices.</p>'''+math('<mi>B</mi><mo>=</mo>'+mat(C)+mat(D),'B is [1,1,0;0,1,0;1,0,1] times [1,0,-1,2;0,1,1,-1;0,0,0,0].')+'''
<p>Call the first factor C and the second D. C is invertible. For instance, C(a, b, c)ᵀ = 0 gives b = 0 from its second row, then a = 0 from the first and c = 0 from the third.</p>
<p>It follows that</p>'''+eq('Bx = 0 ⇔ CDx = 0 ⇔ Dx = 0,<br>N(CD) = N(D) when C is invertible.')+'''
<p>One direction is immediate: Dx = 0 implies CDx = 0. For the other, multiply CDx = 0 by C⁻¹. The reversibility is essential.</p>
<p>D has two pivots and four columns, so rank B = 2 and dim N(B) = 4 − 2 = 2. Its null vectors have four components even though B has only three rows.</p>
<aside class="reading-note"><strong>Different tasks use different factors.</strong> The factorization makes the homogeneous problem simple. To solve Bx = b with b ≠ 0, the transformed equation is Dx = C⁻¹b; the right-hand side must be transformed too.</aside>'''),
dict(id='special-solutions-of-the-factor',start=1849.32,title='Read the two special solutions directly from D',
 deck='The free columns are 3 and 4.',
 figure='13-special-solutions.svg',frame=13,frameTime=1930,kind='Blackboard nullspace basis',
 caption='The special solutions are s₁ = (1, −1, 1, 0)ᵀ and s₂ = (−2, 1, 0, 1)ᵀ. Their pivot-coordinate block is −F and their free-coordinate block is I₂. Board reference: 32:10.',
 notes='''<p>The two nonzero equations in Dx = 0 are</p>'''+eq('x₁ − x₃ + 2x₄ = 0,<br>x₂ + x₃ − x₄ = 0.')+'''
<p>Set the free variables x₃ and x₄ one at a time to 1. This gives</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat(S1)+'<mo>,</mo><mspace width="1em"/><msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat(S2),'Nullspace basis s1=[1;-1;1;0], s2=[-2;1;0;1].')+'''
<p>The free-coordinate pairs are (1, 0) and (0, 1), proving independence. Any solution is obtained by choosing x₃ = c and x₄ = d:</p>'''+eq('x_null = cs₁ + ds₂ = (c − 2d, −c + d, c, d)ᵀ.')+'''
<p>In the reduced matrix [I F; 0 0], the free-variable equations give x_pivot = −F x_free. Here the nullspace basis matrix is</p>'''+typed('<mi>N</mi>',[[1,-2],[-1,1],[1,0],[0,1]],'The nullspace basis matrix has rows [1,-2], [-1,1], [1,0], [0,1].')+'''
<p>Its top block is −F and its bottom block is I₂. Both B and D annihilate its columns.</p>'''),
dict(id='particular-plus-nullspace',start=1933.11,title='A particular solution plus the nullspace gives every solution',
 deck='The first column of B is exactly the requested right-hand side.',
 figure='14-complete-solution.svg',frame=14,frameTime=2035,kind='Blackboard complete solution',
 caption='For Bx = (1, 0, 1)ᵀ, choose x_p = (1, 0, 0, 0)ᵀ. The complete solution is x_p + cs₁ + ds₂. A particular solution is a choice, not a unique distinguished vector. Board reference: 33:55.',
 notes='''<p>Now solve Bx = (1, 0, 1)ᵀ. The first column of D is (1, 0, 0)ᵀ, so the first column of B = CD is the first column of C, namely (1, 0, 1)ᵀ. Therefore</p>'''+typed('<msub><mi>x</mi><mi>p</mi></msub>',[[1],[0],[0],[0]],'A particular solution is xp=[1;0;0;0].')+'''
<p>Using the nullspace basis just found, the complete solution is</p>'''+eq('x = x_p + cs₁ + ds₂<br>= (1 + c − 2d, −c + d, c, d)ᵀ.')+'''
<p>Why does this include every solution? If Bx = b and Bx_p = b, then B(x − x_p) = 0. The difference lies in N(B). Conversely, adding any null vector to x_p leaves the right-hand side unchanged.</p>
<p>A student asks whether a different particular solution could be used. Yes: x_p + s₁, for example, is another solution. Choosing it as the particular vector changes the parameters’ origin, but leaves the complete solution set unchanged.</p>
<aside class="reading-note"><strong>Geometry of the solution set.</strong> This is a two-dimensional affine plane in R⁴. Because the right-hand side is nonzero, the plane does not pass through zero and is not a vector subspace. The word “particular” means choose one fixed solution; it does not prescribe which one.</aside>'''),
dict(id='square-row-and-column-spaces',start=2202.99,title='A square matrix can have different row and column spaces',
 deck='Equal dimensions do not imply equal subspaces.',
 figure='15-row-versus-column.svg',frame=15,frameTime=2255,kind='Spoken review using the earlier counterexample',
 caption='For J = [0 1; 0 0], the column space is span{(1, 0)ᵀ}, while the row space is span{(0, 1)ᵀ}. Both have dimension 1, but they are different lines. Video reference: 37:35.',
 notes='''<p>Is it true that m = n forces row space to equal column space? No. The square-zero matrix from earlier is again a useful counterexample:</p>'''+typed('<mi>J</mi>',J,'J=[0,1;0,0].')+'''
<p>Its only nonzero column is (1, 0)ᵀ; its only nonzero row, written as a column, is (0, 1)ᵀ. Thus</p>'''+eq('C(J) = span{(1, 0)ᵀ},<br>C(Jᵀ) = span{(0, 1)ᵀ}.')+'''
<p>Both spaces have dimension rank J = 1, yet they are different subsets of R². A square matrix merely puts the two spaces in the same ambient space.</p>
<p>For a symmetric matrix, Aᵀ = A does give equal row and column spaces. A square invertible matrix also has both spaces equal to the whole ambient space.</p>'''),
dict(id='same-four-subspaces',start=2282.28,title='The same four subspaces need not determine the matrix',
 deck='Nonzero scaling preserves all four spaces; the converse is false.',
 figure='16-shared-subspaces.svg',frame=16,frameTime=2515,kind='Blackboard invertible counterexample with explicit choices',
 caption='A and −A share all four subspaces. Yet A = I₆ and B = diag(1, 2, 3, 4, 5, 6) also share all four spaces without being scalar multiples. The explicit diagonal pair expands the lecture’s invertible-matrix argument. Board reference: 41:55.',
 notes='''<p>A and −A have the same column space, row space, nullspace, and left nullspace. Multiplying an entire matrix by any nonzero scalar preserves the spans and the equations defining the two nullspaces.</p>
<p>Does having the same four subspaces force one matrix to be a scalar multiple of the other? No. Strang suggests taking invertible six-by-six matrices. Every such matrix has</p>'''+eq('C(A) = C(Aᵀ) = R⁶,<br>N(A) = N(Aᵀ) = {0}.')+'''
<p>For an explicit pair, take</p>'''+eq('A = I₆, &nbsp; B = diag(1, 2, 3, 4, 5, 6).')+'''
<p>Both are invertible and have the four spaces above, but no single scalar times I₆ has six different diagonal entries.</p>
<p>Their shared subspaces do force equal rank, because the column-space dimension is rank. They do not specify how the matrix maps one space to the other.</p>
<aside class="reading-note"><strong>Counterexample made explicit.</strong> The lecture uses arbitrary invertible six-by-six matrices. The chosen diagonal pair ensures they are not scalar multiples. It illustrates a limitation of the four-space data, not a failure of the rank theorems.</aside>'''),
dict(id='exchange-two-rows',start=2603.07,title='A row exchange preserves row space and nullspace',
 deck='The other two spaces are permuted and can change as sets.',
 figure='17-row-exchange.svg',frame=17,frameTime=2638,kind='Spoken review with explicit example',
 caption='Swapping rows preserves C(Aᵀ) and N(A). It sends C(A) to PC(A) and N(Aᵀ) to PN(Aᵀ), which need not equal the original sets. The two-by-two example is editorial. Video reference: 43:58.',
 notes='''<p>Let P exchange two rows and write the new matrix as PA. Its rows are the same rows in a different order, so the row space is unchanged. The equations PAx = 0 and Ax = 0 are equivalent, so the nullspace is unchanged too.</p>'''+eq('C((PA)ᵀ) = C(Aᵀ), &nbsp; N(PA) = N(A).')+'''
<p>The column space and left nullspace instead undergo the coordinate permutation P:</p>'''+eq('C(PA) = P C(A), &nbsp; N((PA)ᵀ) = P N(Aᵀ).')+'''
<p>These spaces can change. For an explicit example, swap the rows of</p>'''+math(mat([[1,0],[0,0]])+'<mo>→</mo>'+mat([[0,0],[1,0]]),'Swapping the rows takes [1,0;0,0] to [0,0;1,0].')+'''
<p>The column-space line moves from span{e₁} to span{e₂}. The left-nullspace line moves the other way. The row space remains span{e₁}, and the nullspace remains span{e₂}.</p>
<aside class="reading-note"><strong>“Can change” versus “must change.”</strong> A particular column space may be invariant under a row swap, for example if it is the entire ambient space. The lecture’s answer identifies which spaces are guaranteed to stay the same for every matrix.</aside>'''),
dict(id='row-space-perpendicular-to-nullspace',start=2640.28,title='A nonzero row-space vector cannot also be a null vector',
 deck='The dot product links the two spaces in Rⁿ.',
 figure='18-orthogonality.svg',frame=18,frameTime=2835,kind='Blackboard closing argument',
 caption='If v = (1, 2, 3)ᵀ were both a row of A and in N(A), the corresponding component of Av would be 1² + 2² + 3² = 14, contradicting Av = 0. The general row-space argument extends the example. Board reference: 47:15.',
 notes='''<p>The lecture ends by asking why v = (1, 2, 3)ᵀ cannot be both in the nullspace and a row of A. If that row appears in A, its contribution to Av is</p>'''+eq('vᵀv = 1² + 2² + 3² = 14 ≠ 0.')+'''
<p>Thus Av cannot be zero. More generally, Ax = 0 says every row of A has dot product zero with x. Every linear combination of rows also has dot product zero with x. The whole row space is perpendicular to N(A).</p>
<p>If a vector v belongs to both spaces, it is perpendicular to itself, so</p>'''+eq('v ∈ C(Aᵀ) ∩ N(A) ⇒ vᵀv = 0 ⇒ v = 0.<br>C(Aᵀ) ∩ N(A) = {0}.')+'''
<p>The dimensions r and n − r add to n, so in real Euclidean space N(A) is exactly the orthogonal complement of the row space. This prepares the next lecture’s study of orthogonality.</p>
<aside class="reading-note"><strong>The shared zero vector.</strong> “No overlap” means no nonzero overlap; both subspaces still contain zero. The self-dot-product argument uses real vectors and the Euclidean inner product. Over complex numbers, the corresponding norm uses conjugate transpose.</aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-13-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Matrix entries and worked examples follow the board and spoken questions. Added proofs, complete block reductions, counterexamples, and geometric interpretations are identified in the study text.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-13-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-13-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-13/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-13-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
