#!/usr/bin/env python3
"""Build Lecture 14's orthogonality and Gram-matrix reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][13]
FIGURES=ROOT/'book/lecture-14/figures'
X=[[1],[2],[3]]
Y=[[2],[-1],[0]]
LINE_A=[[1,2,5],[2,4,10]]
A=[[1,1],[1,2],[1,5]]
G=[[3,8],[8,30]]
DEPENDENT=[[1,3],[1,3],[1,3]]
GD=[[3,9],[9,27]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)

CHAPTERS=[
dict(id='four-spaces-at-right-angles',start=0,title='Add right angles to the four-subspace picture',
 deck='Dimension tells us how large the spaces are; orthogonality tells us how they fit.',
 figure='01-four-space-picture.svg',frame=1,frameTime=155,kind='Blackboard four-space diagram',
 caption='In Rⁿ, C(Aᵀ) and N(A) have dimensions r and n − r. In Rᵐ, C(A) and N(Aᵀ) have dimensions r and m − r. The lecture now establishes orthogonality within each pair. Board reference: 2:35.',
 notes='''<p>For an m × n matrix A of rank r, the four fundamental subspaces come in two pairs. The row space and nullspace live in Rⁿ; the column space and left nullspace live in Rᵐ.</p>'''+eq('In Rⁿ: dim C(Aᵀ) = r, &nbsp; dim N(A) = n − r.<br>In Rᵐ: dim C(A) = r, &nbsp; dim N(Aᵀ) = m − r.')+'''
<p>Previous lectures found their bases and dimensions. This lecture adds a geometric relation: the spaces in each pair are perpendicular.</p>
<p>To understand that statement, we first need a precise test for perpendicular vectors and a definition that applies to entire subspaces.</p>
<aside class="reading-note"><strong>Schematic diagram.</strong> The four-space picture organizes ambient spaces and dimensions. It does not assert that all four spaces lie in one Euclidean drawing or that each is a line or plane.</aside>'''),
dict(id='dot-product-test',start=158.75,title='Orthogonal vectors have dot product zero',
 deck='A row times a column gives a scalar test in any dimension.',
 figure='02-dot-product.svg',frame=2,frameTime=318,kind='Blackboard definition',
 caption='For real vectors x and y of the same size, xᵀy = x₁y₁ + ⋯ + xₙyₙ. Orthogonality means this scalar equals zero. Board reference: 5:18.',
 notes='''<p>Orthogonal means perpendicular. For real column vectors of the same length, the dot product is</p>'''+eq('xᵀy = x₁y₁ + x₂y₂ + ⋯ + xₙyₙ.')+'''
<p>The test for orthogonality is</p>'''+eq('x ⟂ y ⇔ xᵀy = 0.')+'''
<p>For nonzero vectors, this agrees with a right angle because xᵀy = ‖x‖‖y‖ cos θ. The arithmetic definition also applies to the zero vector, for which a geometric angle is not defined.</p>
<p>The vectors must have the same number of components. Orthogonality is a relation inside a common inner-product space.</p>
<aside class="reading-note"><strong>Scalar field.</strong> This lecture uses real vectors. For complex vectors, the standard inner product uses conjugate transpose x* y instead of xᵀy.</aside>'''),
dict(id='length-squared',start=319.60,title='The self-dot-product is length squared',
 deck='For x = (1, 2, 3)ᵀ, the squared length is 14 and the length is √14.',
 figure='03-length-squared.svg',frame=3,frameTime=485,kind='Blackboard norm calculation',
 caption='‖x‖² = xᵀx = x₁² + ⋯ + xₙ². The example (1, 2, 3)ᵀ gives 14 for the squared length. Board reference: 8:05.',
 notes='''<p>To connect the dot-product test with Pythagoras, write the squared length of a real vector as</p>'''+eq('‖x‖² = xᵀx = x₁² + ⋯ + xₙ².')+'''
<p>Every term is nonnegative. The total is positive for a nonzero vector and equals zero only when every component is zero.</p>'''+typed('<mi>x</mi>',X,'x=[1;2;3].')+eq('xᵀx = 1² + 2² + 3² = 14,<br>‖x‖ = √14.')+'''
<p>Pythagoras concerns squared lengths. For orthogonal x and y, it predicts ‖x + y‖² = ‖x‖² + ‖y‖². The next example checks that identity.</p>
<aside class="reading-note"><strong>Spoken slip clarified.</strong> After correctly calculating length squared as 14, the lecturer briefly says “length fourteen.” The length is √14; the squared length is 14. The original caption wording is retained below.</aside>'''),
dict(id='pythagoras-example',start=488.59,title='Check an orthogonal pair in three dimensions',
 deck='The dot product vanishes, and 14 + 5 = 19.',
 figure='04-right-triangle.svg',frame=4,frameTime=590,kind='Blackboard numerical example with triangle',
 caption='x = (1, 2, 3)ᵀ and y = (2, −1, 0)ᵀ have xᵀy = 0. Their squared lengths are 14 and 5; x + y = (3, 1, 3)ᵀ has squared length 19. The triangle is drawn in the plane spanned by these two vectors. Board reference: 9:50.',
 notes='''<p>Choose the two vectors shown on the board:</p>'''+math('<mi>x</mi><mo>=</mo>'+mat(X)+'<mo>,</mo><mspace width="1em"/><mi>y</mi><mo>=</mo>'+mat(Y)+'<mo>,</mo><mspace width="1em"/><mi>x</mi><mo>+</mo><mi>y</mi><mo>=</mo>'+mat([[3],[1],[3]]),'x=[1;2;3], y=[2;-1;0], and x+y=[3;1;3].')+'''
<p>The dot product is 1·2 + 2·(−1) + 3·0 = 0. Thus the vectors are perpendicular. Their squared lengths satisfy</p>'''+eq('‖x‖² = 14, &nbsp; ‖y‖² = 5,<br>‖x + y‖² = 3² + 1² + 3² = 19 = 14 + 5.')+'''
<p>This verifies the connection in one example. A general proof needs the algebraic expansion of the squared length.</p>
<aside class="reading-note"><strong>Triangle placement.</strong> Although these vectors have three components, their span is a two-dimensional plane. The figure uses orthogonal coordinates in that plane and places y head-to-tail after x.</aside>'''),
dict(id='expand-the-squared-length',start=593.19,title='Pythagoras is equivalent to the zero-dot-product test',
 deck='Expanding ‖x + y‖² leaves the cross term 2xᵀy.',
 figure='05-pythagoras-proof.svg',frame=5,frameTime=720,kind='Blackboard expansion',
 caption='For real vectors, (x + y)ᵀ(x + y) = xᵀx + 2xᵀy + yᵀy. Therefore Pythagoras holds exactly when xᵀy = 0. Board reference: 12:00.',
 notes='''<p>Matrix multiplication expands the squared norm:</p>'''+eq('‖x + y‖² = (x + y)ᵀ(x + y)<br>= xᵀx + xᵀy + yᵀx + yᵀy.')+'''
<p>For real vectors xᵀy and yᵀx are the same scalar. Hence</p>'''+eq('‖x + y‖² = ‖x‖² + 2xᵀy + ‖y‖².')+'''
<p>Subtracting ‖x‖² and ‖y‖² shows that the Pythagorean equality is equivalent to 2xᵀy = 0, or xᵀy = 0.</p>
<p>The zero vector fits the algebra too: 0ᵀy = 0 for every y. It is orthogonal to every vector, including itself, even though it has no direction or angle.</p>
<aside class="takeaway"><span>The cross term carries the angle</span><p>Do not drop 2xᵀy unless orthogonality has been established. The Pythagorean equality does not hold for an arbitrary pair of vectors.</p></aside>'''),
dict(id='orthogonal-subspaces',start=800.73,title='Orthogonal subspaces require every pair of vectors to be perpendicular',
 deck='One perpendicular pair is not enough.',
 figure='06-subspace-definition.svg',frame=6,frameTime=1005,kind='Blackboard definition',
 caption='S ⟂ T means sᵀt = 0 for every s in S and every t in T. Checking all cross-pairs of basis vectors is sufficient. The basis test expands the definition. Board reference: 16:45.',
 notes='''<p>For subspaces S and T in the same real Euclidean space, the definition is</p>'''+eq('S ⟂ T ⇔ sᵀt = 0 for every s ∈ S and every t ∈ T.')+'''
<p>The word <em>every</em> appears twice. Finding one orthogonal pair does not show the subspaces are orthogonal.</p>
<p>In practice, a basis test suffices. If u₁, …, u_p span S and v₁, …, v_q span T, and every uᵢᵀvⱼ is zero, then arbitrary combinations also have zero dot product:</p>'''+eq('(∑ᵢ aᵢuᵢ)ᵀ(∑ⱼ bⱼvⱼ) = ∑ᵢ∑ⱼ aᵢbⱼ(uᵢᵀvⱼ) = 0.')+'''
<p>If U and V collect the basis vectors as columns, this test is UᵀV = 0. It checks the full cross-table, not just matching indices.</p>
<aside class="reading-note"><strong>Basis test added.</strong> The lecture gives the definition in terms of all vectors. The finite basis check follows by bilinearity and makes the definition usable computationally.</aside>'''),
dict(id='wall-and-floor',start=1007.01,title='The wall and floor are not orthogonal as vector subspaces',
 deck='Their shared line supplies a nonzero vector in both planes.',
 figure='07-wall-floor.svg',frame=7,frameTime=1155,kind='Illustration of the classroom example',
 caption='Model the floor as span{e₁, e₂} and the wall as span{e₁, e₃}. Both contain e₁, whose self-dot-product is 1. Their normals can be perpendicular while the vector subspaces fail the “every pair” test. Video reference: 19:15.',
 notes='''<p>A wall and a floor meet at a familiar right angle. Does that make their planes orthogonal subspaces of R³? Under the definition just given, no.</p>
<p>Place the origin on their common edge. Model the floor as S = span{e₁, e₂} and the wall as T = span{e₁, e₃}. The vector e₁ runs along their intersection and belongs to both planes. Yet</p>'''+eq('e₁ᵀe₁ = 1 ≠ 0.')+'''
<p>One cross-pair already violates the definition. In general, orthogonal real subspaces can share only the zero vector: a shared vector v must satisfy vᵀv = 0, which forces v = 0.</p>
<p>The right dihedral angle between two planes is a different geometric notion. It does not assert that every vector in one plane is perpendicular to every vector in the other.</p>
<aside class="reading-note"><strong>Coordinate model added.</strong> Strang uses the classroom wall and floor and points to their intersection. The coordinate planes make that argument precise. The drawing is a parallel projection, so displayed angles are schematic.</aside>'''),
dict(id='zero-intersection-is-not-enough',start=1159.49,title='Meeting only at zero does not guarantee orthogonality',
 deck='Two distinct lines can still meet at an oblique angle.',
 figure='08-line-examples.svg',frame=8,frameTime=1235,kind='Spoken examples with a counterexample diagram',
 caption='A line is always orthogonal to {0} and is never orthogonal to the whole plane containing it. Two distinct lines in R² are orthogonal only when their direction vectors have dot product zero. The oblique example is editorial. Video reference: 20:35.',
 notes='''<p>The possible subspaces of R² are {0}, lines through the origin, and R² itself. A nonzero line is orthogonal to {0}, because all its vectors have zero dot product with zero.</p>
<p>A nonzero line cannot be orthogonal to all of R²: the plane contains the line’s own nonzero vectors. Two lines are orthogonal precisely when their directions are perpendicular.</p>
<p>Having only zero in common is necessary but not sufficient. For example, span{(1, 0)ᵀ} and span{(1, 1)ᵀ} intersect only at zero, but their two directions have dot product 1.</p>
<aside class="reading-note"><strong>Converse checked.</strong> The lecture warns that zero intersection alone is not enough. The two displayed oblique lines give an explicit counterexample.</aside>'''),
dict(id='nullspace-orthogonal-to-rows',start=1236.34,title='Ax = 0 makes x perpendicular to each row',
 deck='The orthogonality theorem is already inside the homogeneous equations.',
 figure='09-row-null-proof.svg',frame=9,frameTime=1420,kind='Blackboard componentwise proof',
 caption='Each component of Ax is the dot product of one row of A with x. If Ax = 0, all those dot products vanish. Board reference: 23:40.',
 notes='''<p>Take any x ∈ N(A), so Ax = 0. Write the rows of A as a₁ᵀ, …, aₘᵀ. The matrix equation becomes</p>'''+eq('a₁ᵀx = 0, &nbsp; a₂ᵀx = 0, &nbsp; …, &nbsp; aₘᵀx = 0.')+'''
<p>Thus x is perpendicular to every individual row. No new hypothesis or elimination calculation is needed; this is exactly what Ax = 0 means component by component.</p>
<p>To establish orthogonality to the <em>row space</em>, rather than just the listed rows, we still need to check all their linear combinations.</p>'''),
dict(id='all-row-combinations-and-transpose',start=1420.00,title='Extend to all row combinations, then apply the same argument to Aᵀ',
 deck='Both orthogonal pairs follow from one proof.',
 figure='10-two-orthogonal-pairs.svg',frame=10,frameTime=1570,kind='Blackboard spanning argument and transpose',
 caption='If r = c₁a₁ + ⋯ + cₘaₘ is any row-space vector, rᵀx = 0 follows by adding the zero dot products. Replacing A by Aᵀ proves C(A) ⟂ N(Aᵀ). Board reference: 26:10.',
 notes='''<p>A general row-space vector is a combination r = c₁a₁ + ⋯ + cₘaₘ, with each row written as a column. For x ∈ N(A),</p>'''+eq('rᵀx = c₁(a₁ᵀx) + ⋯ + cₘ(aₘᵀx) = 0.')+'''
<p>This proves the full subspace statement:</p>'''+eq('C(Aᵀ) ⟂ N(A).')+'''
<p>The proof works for every real matrix. Apply it to Aᵀ: the row space of Aᵀ is C(A), and its nullspace is N(Aᵀ). Hence</p>'''+eq('C(A) ⟂ N(Aᵀ).')+'''
<p>The first pair lives in Rⁿ and the second in Rᵐ. We do not compare dot products between spaces whose vectors have different component counts.</p>'''),
dict(id='normal-line-and-null-plane',start=1626.50,title='A one-dimensional row space has a perpendicular null plane in R³',
 deck='Rank one leaves two independent homogeneous directions.',
 figure='11-normal-and-plane.svg',frame=11,frameTime=1770,kind='Blackboard example with projected geometry',
 caption='For A = [1 2 5; 2 4 10], the row space is the line through (1, 2, 5)ᵀ and N(A) is the plane x₁ + 2x₂ + 5x₃ = 0. The nullspace basis and projected plane are editorial completions. Board reference: 29:30.',
 notes='''<p>Two orthogonal lines in R³ leave a third direction unaccounted for. They cannot be the row space and nullspace of the same matrix with three columns, because those dimensions must add to 3.</p>
<p>The lecture’s concrete example is</p>'''+typed('<mi>A</mi>',LINE_A,'A has rows [1,2,5] and [2,4,10].')+'''
<p>The second row is twice the first, so rank A = 1. The row space is the line spanned by a = (1, 2, 5)ᵀ. Its nullspace has dimension 3 − 1 = 2 and is given by</p>'''+eq('x₁ + 2x₂ + 5x₃ = 0.')+'''
<p>Solving for x₁ gives a convenient basis:</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat([[-2],[1],[0]])+'<mo>,</mo><mspace width="1em"/><msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat([[-5],[0],[1]]),'Nullspace basis s1=[-2;1;0] and s2=[-5;0;1].')+'''
<p>Both vectors have dot product zero with a, and their second and third coordinates prove independence. Their combinations fill the entire plane normal to a.</p>
<p>The other pair is equally concrete: C(A) is span{(1, 2)ᵀ} in R², while N(Aᵀ) is span{(−2, 1)ᵀ}. Their directions also have dot product zero.</p>
<aside class="reading-note"><strong>Bases completed.</strong> The lecture identifies the normal line and the null plane and notes that the repeated row adds no constraint. The two special solutions and the R² pair verify both orthogonal pairs explicitly.</aside>'''),
dict(id='orthogonal-complements',start=1856.62,title='An orthogonal complement contains every perpendicular direction',
 deck='Orthogonality plus the dimension count fills the whole ambient space.',
 figure='12-complements.svg',frame=12,frameTime=1980,kind='Blackboard fundamental theorem',
 caption='N(A) = C(Aᵀ)⊥ and N(Aᵀ) = C(A)⊥. The dimensions in each pair add to the ambient dimension, so these are full orthogonal complements. Board reference: 33:00.',
 notes='''<p>For a subspace S ⊂ Rⁿ, its orthogonal complement S⊥ is the set of <em>all</em> vectors perpendicular to every vector in S.</p>
<p>Ax = 0 is equivalent to being perpendicular to every row, so</p>'''+eq('N(A) = C(Aᵀ)⊥,<br>N(Aᵀ) = C(A)⊥.')+'''
<p>The dimensions r and n − r add to n, and the two subspaces intersect only at zero. Consequently every vector in Rⁿ has a unique sum decomposition into a row-space vector and a nullspace vector. Similarly, every vector in Rᵐ splits into a column-space vector and a left-nullspace vector:</p>'''+eq('Rⁿ = C(Aᵀ) ⊕ N(A),<br>Rᵐ = C(A) ⊕ N(Aᵀ).')+'''
<p>Uniqueness follows because two decompositions would differ by a vector in both subspaces, forcing that difference to be zero.</p>
<p>This is the orthogonality part of the fundamental theorem of linear algebra. Orthogonal bases will refine the picture in later lectures.</p>
<aside class="reading-note"><strong>Decomposition stated explicitly.</strong> The lecture emphasizes that the complement contains all perpendicular vectors. The direct-sum formulas express the consequence of that fact and the dimension counts.</aside>'''),
dict(id='when-exact-equations-fail',start=2052.95,title='Noisy measurements can make Ax = b inconsistent',
 deck='Least squares will use all the measurements to choose a best fit.',
 figure='13-inconsistent-systems.svg',frame=13,frameTime=2364,kind='Blackboard coming problem',
 caption='When b is outside C(A), the exact equation Ax = b has no solution. The new task is to choose an attainable vector A x̂ close to b. The diagram illustrates the forthcoming projection idea. Board reference: 39:24.',
 notes='''<p>The next goal is to solve a practical problem: choose a useful approximation when Ax = b has no exact solution. This happens precisely when b is outside C(A).</p>
<p>Repeated measurements often create more equations than unknown parameters. Their right-hand sides can contain noise, so they need not satisfy all the exact compatibility conditions.</p>
<p>The lecture argues for using all the measurements. Selecting a square subsystem would give special status to some observations without a reason for discarding the rest.</p>
<p>In ordinary least squares, “best” means minimizing the total squared Euclidean residual:</p>'''+eq('Choose x̂ to minimize ‖b − Ax̂‖².')+'''
<p>The fitted vector Ax̂ lies in C(A). The task is to choose the closest such vector to b. The geometric construction is developed in the next lecture.</p>
<aside class="reading-note"><strong>Objective made explicit.</strong> This lecture previews a best solution; the least-squares objective and closest-point diagram explain the coming goal. A closest fit is defined relative to the model and this error measure; it does not guarantee that every fitted component is free of measurement noise.</aside>'''),
dict(id='normal-equations',start=2365.32,title='The normal equations introduce the square matrix AᵀA',
 deck='AᵀA x̂ = Aᵀb will characterize a least-squares solution.',
 figure='14-normal-equations.svg',frame=14,frameTime=2588,kind='Blackboard normal-equation preview',
 caption='For m × n A, the matrix AᵀA is n × n and symmetric. The lecture introduces AᵀA x̂ = Aᵀb and asks when its coefficient matrix is invertible. Board reference: 43:08.',
 notes='''<p>The matrix that will play a central role is AᵀA. Its shape is</p>'''+eq('(n × m)(m × n) = n × n.')+'''
<p>It is symmetric because</p>'''+eq('(AᵀA)ᵀ = Aᵀ(Aᵀ)ᵀ = AᵀA.')+'''
<p>The lecture introduces the normal equations</p>'''+eq('AᵀA x̂ = Aᵀb.')+'''
<p>The hat distinguishes the best-fit coefficient vector from an exact solution of Ax = b. If e = b − Ax̂ denotes the residual, the normal equations say Aᵀe = 0. Hence the residual is perpendicular to every column of A.</p>
<p>That perpendicularity characterizes a Euclidean least-squares fit. The normal equations can have a solution even when the original equations are inconsistent. Their geometric justification is the subject of the next lecture.</p>
<aside class="reading-note"><strong>Residual interpretation added.</strong> Strang previews the normal equations here. The rearrangement Aᵀe = 0 links them to the orthogonal subspaces just proved. These statements concern exact algebra; a numerical method for computing the fit is a separate choice.</aside>'''),
dict(id='independent-column-gram-matrix',start=2594.90,title='Independent columns give an invertible Gram matrix',
 deck='The example produces [3 8; 8 30].',
 figure='15-full-rank-gram.svg',frame=15,frameTime=2735,kind='Blackboard matrix product',
 caption='For A = [1 1; 1 2; 1 5], AᵀA = [3 8; 8 30]. The determinant check 90 − 64 = 26 confirms invertibility. Board reference: 45:35.',
 notes='''<p>The lecture chooses a three-by-two matrix with independent columns:</p>'''+typed('<mi>A</mi>',A,'A has rows [1,1], [1,2], [1,5].')+'''
<p>The first column is (1, 1, 1)ᵀ and the second is (1, 2, 5)ᵀ. Their pairwise dot products form the Gram matrix:</p>'''+typed('<msup><mi>A</mi><mi>T</mi></msup><mi>A</mi>',G,'A transpose A=[3,8;8,30].')+'''
<p>The top-left entry is 1 + 1 + 1 = 3. The off-diagonal entries are 1 + 2 + 5 = 8. The bottom-right entry is 1 + 4 + 25 = 30.</p>
<p>The determinant is 3·30 − 8·8 = 26, so this Gram matrix is invertible. The column space of A is only a plane in R³, yet the two-by-two normal equations have a unique solution for every b.</p>
<aside class="reading-note"><strong>Terminology and check added.</strong> The lecture computes the product and identifies its invertibility. “Gram matrix” names this table of column dot products; the determinant calculation confirms the conclusion.</aside>'''),
dict(id='dependent-column-gram-matrix',start=2756.73,title='Dependent columns leave AᵀA singular',
 deck='Taking the second column three times the first preserves rank one in the product.',
 figure='16-rank-one-gram.svg',frame=16,frameTime=2852,kind='Blackboard changed example',
 caption='Changing A to [1 3; 1 3; 1 3] gives AᵀA = [3 9; 9 27]. The null vector (−3, 1)ᵀ works for both A and AᵀA. Board reference: 47:32.',
 notes='''<p>AᵀA is not always invertible. The lecture changes the matrix so that the second column is three times the first:</p>'''+typed('<mi>A</mi>',DEPENDENT,'The changed A has three identical rows [1,3].')+'''
<p>Now the product is</p>'''+typed('<msup><mi>A</mi><mi>T</mi></msup><mi>A</mi>',GD,'The changed A transpose A=[3,9;9,27].')+'''
<p>Its second column is again three times the first. Its determinant is 3·27 − 9² = 0, so it has rank 1 and is singular.</p>
<p>The shared dependence gives the null vector</p>'''+typed('<mi>z</mi>',[[-3],[1]],'The vector z=[-3;1] is in both nullspaces.')+'''
<p>Both Az and AᵀAz vanish. The next statement explains why these two nullspaces agree for every real matrix, not just these examples.</p>'''),
dict(id='gram-nullspace-and-rank',start=2853.81,title='AᵀA has exactly the same nullspace and rank as A',
 deck='It is invertible exactly when A has independent columns.',
 figure='17-gram-nullspace.svg',frame=17,frameTime=2948,kind='Blackboard theorem with completed proof',
 caption='N(AᵀA) = N(A) implies rank(AᵀA) = rank A. Thus AᵀA is invertible exactly when rank A = n. The energy proof completes the lecture’s stated theorem. Board reference: 49:08.',
 notes='''<p>The key theorem is</p>'''+eq('N(AᵀA) = N(A), &nbsp; rank(AᵀA) = rank A.')+'''
<p>One direction is immediate: Ax = 0 implies AᵀAx = 0. For the reverse direction, suppose AᵀAx = 0. Multiply on the left by xᵀ:</p>'''+eq('0 = xᵀAᵀAx = (Ax)ᵀ(Ax) = ‖Ax‖².')+'''
<p>A real vector has zero squared norm only when it is zero. Thus Ax = 0. This proves equality of nullspaces. Both A and AᵀA have n columns, so equal nullity gives equal rank.</p>'''+eq('AᵀA invertible ⇔ N(A) = {0}<br>⇔ rank A = n ⇔ the columns of A are independent.')+'''
<p>Every AᵀA is positive semidefinite because xᵀAᵀAx ≥ 0. It is positive definite exactly in the independent-column case.</p>
<p>The normal equations are consistent for every b: C(AᵀA) is contained in C(Aᵀ), and both spaces have dimension rank A, so they are equal. Full column rank gives a unique x̂. With dependent columns, different coefficient vectors can differ by a vector in N(A), while producing the same fitted vector A x̂.</p>
<aside class="reading-note"><strong>Proof and consequences completed.</strong> The lecture states the equal-nullspace and equal-rank facts and draws the invertibility conclusion. The squared-norm proof, definiteness statement, and consistency argument supply the details. For complex matrices the corresponding theorem uses A* A.</aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-14-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Vector and matrix entries follow the board. Added bases, coordinate models, proofs, and least-squares interpretations are identified in the study text. Geometric drawings are reconstructions or labeled illustrations.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-14-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-14-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-14/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-14-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
