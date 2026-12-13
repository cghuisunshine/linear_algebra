#!/usr/bin/env python3
"""Build Lecture 21's source-checked eigenvalue and eigenvector reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq
from build_lecture18_book import dmat

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][20]
FIGURES=ROOT/'book/lecture-21/figures'
P=[[1,0,0],[0,1,0],[0,0,0]]
SWAP=[[0,1],[1,0]]
A=[[3,1],[1,3]]
XPLUS=[[1],[1]]
XMINUS=[[-1],[1]]
Q=[[0,-1],[1,0]]
J=[[3,1],[0,3]]
M=[[1,0],[0,2]]
SUM=[[1,1],[1,2]]
PRODUCT=[[0,1],[2,0]]

def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def eigenpair(matrix,vector,value,alt):
 return math(mat(matrix)+mat(vector)+'<mo>=</mo><mn>'+str(value).replace('-','−')+'</mn>'+mat(vector),alt)

CHAPTERS=[
dict(id='a-special-direction',start=0,title='An eigenvector stays on its own line under A',
 deck='Ax = λx with x ≠ 0 defines an eigenvector and its eigenvalue.',figure='01-eigenvector-definition.svg',frame=1,frameTime=214,kind='Blackboard opening definition',
 caption='A typical vector changes direction under A. A nonzero eigenvector satisfies Ax = λx: a real positive λ stretches or contracts its direction, a negative λ reverses it, and λ = 0 sends it to zero. Board reference: 3:34.',
 notes='''<p>A square matrix acts on vectors: an input x produces an output Ax. Most vectors change direction. An eigenvector is a special nonzero input whose output is a scalar multiple of itself.</p>'''+eq('Ax = λx, &nbsp; x ≠ 0.')+'''
<p>The vector x is an <em>eigenvector</em>; its multiplier λ is the corresponding <em>eigenvalue</em>. For real λ, the output stays on the same line. Negative λ reverses direction, and λ = 0 collapses the output to the origin.</p>
<p>The zero vector is excluded: A0 = λ0 holds for every λ and would distinguish no eigenvalue. Any nonzero multiple of an eigenvector is again an eigenvector with the same λ.</p>
<aside class="reading-note"><strong>Geometric scope.</strong> “Same direction” in the recording includes opposite directions and zero output. “Same line” expresses the real-vector picture more precisely. Complex eigenvectors will enter later in the lecture.</aside>'''),
dict(id='zero-eigenvalues-and-the-nullspace',start=218.35,title='Zero is an eigenvalue exactly when A is singular',
 deck='Nonzero vectors in N(A) are the eigenvectors belonging to λ = 0.',figure='02-zero-eigenvalue.svg',frame=2,frameTime=312,kind='Blackboard singularity connection',
 caption='Ax = 0 is the eigenvector equation with λ = 0. A square matrix is singular exactly when its nullspace contains a nonzero vector. Video reference: 5:12.',
 notes='''<p>The zero-eigenvalue case connects the new subject directly to the nullspace:</p>'''+eq('Ax = 0x = 0 ⇒ x ∈ N(A).')+'''
<p>A square matrix is singular exactly when there is a nonzero x in N(A). Therefore</p>'''+eq('0 is an eigenvalue ⇔ A is singular ⇔ det A = 0.')+'''
<p>The eigenspace for zero is N(A). As a subspace it includes the zero vector, but its eigenvectors are its nonzero members.</p>
<p>The new problem asks for both x and λ, unlike Ax = b with a known right-hand side. A useful strategy will find λ first, then solve a nullspace problem for x.</p>'''),
dict(id='projection-eigenvectors',start=329.33,title='A plane projection has eigenvalues 1 and 0',
 deck='Vectors already in the plane stay fixed; perpendicular vectors vanish.',figure='03-projection-eigenvectors.svg',frame=3,frameTime=610,kind='Blackboard projection geometry',
 caption='For orthogonal projection onto a plane in R³, every nonzero in-plane vector has eigenvalue 1, and every nonzero normal vector has eigenvalue 0. The coordinate projector diag(1,1,0) is an added illustration. Board reference: 10:10.',
 notes='''<p>Start with a transformation whose geometry is already familiar: orthogonal projection P onto a plane in R³.</p>
<p>If a nonzero x already lies in the plane, projection leaves it fixed: Px = x, so λ = 1. If x is perpendicular to the plane, Px = 0, so λ = 0.</p>
<p>A vector having both a nonzero in-plane part and a nonzero normal part is generally not an eigenvector: its projection is on a different line.</p>
<p>For the coordinate plane, an explicit illustration is</p>'''+typed('<mi>P</mi>',P,'P=[1,0,0;0,1,0;0,0,0].')+eq('E₁ = span{e₁,e₂}, &nbsp; E₀ = span{e₃}.')+'''
<aside class="reading-note"><strong>Coordinate example added.</strong> The lecture uses a general plane. The diagonal projector makes the same decomposition explicit. The two independent in-plane directions and one normal direction give three independent eigenvectors in this example.</aside>'''),
dict(id='the-swap-matrix',start=632.28,title='Swapping two coordinates gives eigenvalues +1 and −1',
 deck='The directions (1,1) and (−1,1) are preserved or reversed.',figure='04-swap-eigenvectors.svg',frame=4,frameTime=840,kind='Blackboard permutation example',
 caption='For S = [0 1; 1 0], S(1,1)ᵀ = (1,1)ᵀ and S(−1,1)ᵀ = −(−1,1)ᵀ. These eigenvectors lie on perpendicular lines. Board reference: 14:00.',
 notes='''<p>The permutation matrix</p>'''+typed('<mi>S</mi>',SWAP,'S=[0,1;1,0].')+'''
<p>reverses the order of the two components. Equal components do not change; opposite components reverse sign:</p>'''+eigenpair(SWAP,XPLUS,1,'S times [1;1] equals 1 times [1;1].')+eigenpair(SWAP,XMINUS,-1,'S times [-1;1] equals -1 times [-1;1].')+'''
<p>Thus the eigenvalues are +1 and −1. The entries of S are nonnegative, but one eigenvalue is negative.</p>
<p>The vectors (1,1)ᵀ and (−1,1)ᵀ have dot product zero. Their perpendicularity will fit the symmetry discussion later.</p>
<aside class="reading-note"><strong>Matrix name.</strong> The recording calls this matrix A. This edition also uses S when comparing it with the later shifted matrix.</aside>'''),
dict(id='the-trace-adds-the-eigenvalues',start=844.13,title='The sum of the eigenvalues equals the trace',
 deck='Add the diagonal entries to obtain a useful check.',figure='05-trace.svg',frame=5,frameTime=960,kind='Blackboard trace identity',
 caption='tr A = a₁₁ + ··· + aₙₙ = λ₁ + ··· + λₙ, counting eigenvalues with algebraic multiplicity over C. For the swap matrix, 0 + 0 = 1 + (−1). Board reference: 16:00.',
 notes='''<p>The trace is the sum of the diagonal entries:</p>'''+eq('tr A = a₁₁ + a₂₂ + ··· + aₙₙ.<br>λ₁ + λ₂ + ··· + λₙ = tr A.')+'''
<p>For the swap matrix, tr S = 0. Once one eigenvalue is known to be 1, the other must be −1.</p>
<p>In size two this gives the second eigenvalue immediately from the first. In higher sizes, the sum alone does not determine all the eigenvalues.</p>
<aside class="reading-note"><strong>Counting convention.</strong> Over the complex numbers, a degree-n characteristic polynomial has n roots counted with algebraic multiplicity. A repeated root is counted repeatedly in the trace identity. This does not assert the existence of n independent eigenvectors.</aside>'''),
dict(id='make-a-minus-lambda-i-singular',start=966.35,title='Find λ by making A − λI singular',
 deck='The characteristic equation is det(A − λI) = 0.',figure='06-characteristic-equation.svg',frame=6,frameTime=1188,kind='Blackboard determinant method',
 caption='Ax = λx is equivalent to (A−λI)x = 0. A nonzero solution exists precisely when A−λI is singular, giving det(A−λI) = 0. Board reference: 19:48.',
 notes='''<p>Bring both unknown terms to the same side:</p>'''+eq('Ax = λx ⇔ (A − λI)x = 0.')+'''
<p>The requirement x ≠ 0 is decisive. A nontrivial nullspace means A − λI must be singular. Hence the eigenvalues are exactly the roots of</p>'''+eq('p(λ) = det(A − λI) = 0.')+'''
<p>This is the characteristic equation. It removes x from the first step and produces a polynomial equation for λ. Roots can repeat, and real matrices can have nonreal roots.</p>
<p>Subtract λ only from the diagonal entries: the shift is λI, not a subtraction from every entry.</p>
<aside class="reading-note"><strong>Sign convention.</strong> The lecture uses det(A−λI). The alternative monic polynomial det(λI−A) differs by (−1)ⁿ and has the same zeros.</aside>'''),
dict(id='find-the-eigenvectors-second',start=1192.8,title='For each eigenvalue, find the nullspace of A − λI',
 deck='Elimination applies once λ is known.',figure='07-eigenspace-nullspace.svg',frame=7,frameTime=1254,kind='Blackboard second step',
 caption='For each root λ, compute Eλ = N(A−λI). Any basis of that nullspace supplies independent eigenvectors; the zero vector itself is excluded. Video reference: 20:54.',
 notes='''<p>After finding one eigenvalue, substitute it back and solve</p>'''+eq('(A − λI)x = 0, &nbsp; Eλ = N(A − λI).')+'''
<p>Now the matrix entries are known. Row reduction identifies pivot and free variables, just as in earlier nullspace problems.</p>
<p>The entire nullspace is the eigenspace Eλ. A basis gives independent eigenvectors, while every nonzero vector in that subspace is an eigenvector for λ.</p>
<p>If the eigenspace is a line, one nonzero vector describes its direction. Rescaling it changes its coordinates but not its eigenvalue.</p>'''),
dict(id='a-real-symmetric-example',start=1258.07,title='The symmetric example is A = [3 1; 1 3]',
 deck='Real symmetry guarantees real eigenvalues and orthogonality across distinct eigenvalues.',figure='08-symmetric-example.svg',frame=8,frameTime=1397,kind='Blackboard worked matrix',
 caption='The example A = [3 1; 1 3] is real symmetric. Its eigenvalues will be 4 and 2, with eigenvectors (1,1)ᵀ and (−1,1)ᵀ. Board reference: 23:17.',
 notes='''<p>The next matrix is</p>'''+typed('<mi>A</mi>',A,'A=[3,1;1,3].')+'''
<p>It is symmetric, with equal diagonal entries. Real symmetric matrices have real eigenvalues. Eigenvectors for distinct eigenvalues are perpendicular.</p>
<p>The previous swap matrix was symmetric too, and its two displayed eigenvectors were perpendicular. The same pair will work here, with different multipliers.</p>
<aside class="reading-note"><strong>Orthogonality explained.</strong> For real symmetric A and real eigenpairs, xᵢᵀAxⱼ can be written as either λⱼxᵢᵀxⱼ or λᵢxᵢᵀxⱼ. Distinct eigenvalues force xᵢᵀxⱼ = 0. For a repeated eigenvalue, arbitrary eigenvectors in its eigenspace need not be perpendicular, although an orthonormal basis can be chosen.</aside>'''),
dict(id='compute-the-characteristic-quadratic',start=1400.16,title='The characteristic quadratic factors as (λ − 4)(λ − 2)',
 deck='Its linear coefficient gives the trace; its constant gives the determinant.',figure='09-characteristic-quadratic.svg',frame=9,frameTime=1561,kind='Blackboard determinant calculation',
 caption='det(A−λI) = (3−λ)²−1 = λ²−6λ+8 = (λ−4)(λ−2). Thus λ₁ = 4 and λ₂ = 2, with sum 6 = tr A and product 8 = det A. Board reference: 26:01.',
 notes='''<p>Subtract λ from the two diagonal entries:</p>'''+math(dmat([['3−λ',1],[1,'3−λ']])+'<mo>=</mo><msup><mrow><mo>(</mo><mn>3</mn><mo>−</mo><mi>λ</mi><mo>)</mo></mrow><mn>2</mn></msup><mo>−</mo><mn>1</mn>','det(A-lambda I)=(3-lambda)^2-1.')+eq('p(λ) = λ² − 6λ + 8<br>= (λ − 4)(λ − 2).')+'''
<p>Set the polynomial to zero. The eigenvalues are 4 and 2. Their sum is 6 and their product is 8.</p>
<p>For a general two-by-two matrix,</p>'''+eq('det(A − λI) = λ² − (tr A)λ + det A.')+'''
<p>More generally, the product of all eigenvalues, counted with algebraic multiplicity over C, equals det A. Together, the trace and determinant provide useful checks.</p>'''),
dict(id='two-nullspaces-two-eigenvector-lines',start=1563.57,title='The two eigenvalues produce two different nullspace lines',
 deck='For λ = 4 choose (1,1); for λ = 2 choose (−1,1).',figure='10-eigenvector-lines.svg',frame=10,frameTime=1755,kind='Blackboard nullspace calculations',
 caption='A−4I = [−1 1; 1 −1] has nullspace span{(1,1)ᵀ}. A−2I = [1 1; 1 1] has nullspace span{(−1,1)ᵀ}. Both eigenspaces include zero; their eigenvectors are nonzero. Board reference: 29:15.',
 notes='''<p>For λ₁ = 4,</p>'''+typed('<mi>A</mi><mo>−</mo><mn>4</mn><mi>I</mi>',[[-1,1],[1,-1]],'A-4I=[-1,1;1,-1].')+'''
<p>The equation −x₁ + x₂ = 0 gives x₁ = x₂. Choose x⁽¹⁾ = (1,1)ᵀ.</p>
<p>For λ₂ = 2,</p>'''+typed('<mi>A</mi><mo>−</mo><mn>2</mn><mi>I</mi>',[[1,1],[1,1]],'A-2I=[1,1;1,1].')+'''
<p>Now x₁ + x₂ = 0. Choosing the free variable x₂ = 1 gives x⁽²⁾ = (−1,1)ᵀ. Direct multiplication checks both pairs:</p>'''+eigenpair(A,XPLUS,4,'A times [1;1] equals 4 times [1;1].')+eigenpair(A,XMINUS,2,'A times [-1;1] equals 2 times [-1;1].')+'''
<p>Each answer describes a line of eigenvectors, not one preferred vector. The two displayed vectors are perpendicular and independent.</p>'''),
dict(id='adding-a-multiple-of-the-identity',start=1762.25,title='Adding 3I shifts the eigenvalues and preserves the eigenvectors',
 deck='The matrix [3 1; 1 3] is the swap matrix plus 3I.',figure='11-scalar-shift.svg',frame=11,frameTime=1966,kind='Blackboard comparison and shift rule',
 caption='A = S+3I. The eigenvalues 1,−1 of S become 4,2, while its eigenvectors remain the same. In general, (A+cI)x = (λ+c)x whenever Ax = λx. Board reference: 32:46.',
 notes='''<p>The worked example was already encoded in the swap matrix:</p>'''+math(mat(A)+'<mo>=</mo>'+mat(SWAP)+'<mo>+</mo><mn>3</mn><mi>I</mi>','[3,1;1,3]=[0,1;1,0]+3I.')+'''
<p>If Ax = λx, then</p>'''+eq('(A + cI)x = Ax + cx = (λ + c)x.')+'''
<p>Thus adding cI adds c to each eigenvalue and leaves its eigenvectors unchanged. Conversely, subtracting cI reverses the shift, so the corresponding eigenspaces are exactly the same.</p>
<p>Here 1 and −1 become 4 and 2. The vectors (1,1)ᵀ and (−1,1)ᵀ are unchanged.</p>'''),
dict(id='why-general-matrix-sums-are-different',start=1973.44,title='Eigenvalues do not generally add or multiply across different matrices',
 deck='The same eigenvector must work for both matrices before the simple calculation is valid.',figure='12-general-sum-caution.svg',frame=12,frameTime=2205,kind='Blackboard caution with added counterexample',
 caption='If Ax = λx and Bx = αx for the same nonzero x, then (A+B)x = (λ+α)x and ABx = λαx. Knowing only the eigenvalues supplies no common eigenvector. The numerical matrices are editorial. Video reference: 36:45.',
 notes='''<p>The scalar shift worked because every vector is an eigenvector of cI with multiplier c. For a general B, an eigenvector x of A need not be an eigenvector of B.</p>'''+eq('If Ax = λx and Bx = αx for the same x ≠ 0,<br>then (A + B)x = (λ + α)x and ABx = λαx.')+'''
<p>Without that shared vector, the argument has no basis. For an added counterexample, take</p>'''+typed('<mi>M</mi>',M,'M=[1,0;0,2].')+typed('<mi>N</mi>',SWAP,'N=[0,1;1,0].')+'''
<p>M has eigenvalues 1,2, and N has 1,−1. But</p>'''+typed('<mi>M</mi><mo>+</mo><mi>N</mi>',SUM,'M+N=[1,1;1,2].')+typed('<mi>MN</mi>',PRODUCT,'MN=[0,1;2,0].')+eq('det(M + N − λI) = λ² − 3λ + 1,<br>det(MN − λI) = λ² − 2.')+'''
<p>The resulting eigenvalues are (3 ± √5)/2 and ±√2, respectively. Neither spectrum comes from simply pairing and adding or multiplying the original eigenvalues.</p>
<aside class="reading-note"><strong>Counterexample added.</strong> The recording identifies the invalid common-eigenvector assumption. These small matrices make the failure explicit.</aside>'''),
dict(id='a-quarter-turn-has-no-real-eigenvectors',start=2214.58,title='A ninety-degree rotation has no real eigenvector direction',
 deck='Its trace is zero and its determinant is one.',figure='13-quarter-turn.svg',frame=13,frameTime=2470,kind='Blackboard rotation example',
 caption='Q = [0 −1; 1 0] rotates every nonzero real vector through 90°. None can remain on its original line. The eigenvalues must sum to 0 and multiply to 1. Board reference: 41:10.',
 notes='''<p>Now consider the quarter-turn matrix</p>'''+typed('<mi>Q</mi>',Q,'Q=[0,-1;1,0].')+'''
<p>Every nonzero real vector rotates by 90 degrees, so none becomes a real multiple of itself. Thus there is no nonzero real eigenvector.</p>'''+eq('λ₁ + λ₂ = tr Q = 0,<br>λ₁λ₂ = det Q = 1.')+'''
<p>Two real numbers with sum zero have product −λ₁² ≤ 0, so they cannot also have product 1. The eigenvalues must leave the real number line.</p>
<p>This does not contradict the polynomial method; it means the equation will have complex roots.</p>'''),
dict(id='complex-eigenvalues-and-eigenvectors',start=2474.81,title='The rotation’s eigenvalues are i and −i',
 deck='Complex vectors restore the eigenvector equation.',figure='14-complex-eigenpairs.svg',frame=14,frameTime=2548,kind='Blackboard complex roots with completed eigenvectors',
 caption='det(Q−λI) = λ²+1, whose roots are ±i. Added eigenvectors are (1,−i)ᵀ for i and (1,i)ᵀ for −i. Real matrices have conjugate eigenpairs. Board reference: 42:28.',
 notes='''<p>Apply the usual determinant rule:</p>'''+math(dmat([['−λ',-1],[1,'−λ']])+'<mo>=</mo><msup><mi>λ</mi><mn>2</mn></msup><mo>+</mo><mn>1</mn>','det(Q-lambda I)=lambda squared plus 1.')+eq('λ² + 1 = 0 ⇒ λ₁ = i, &nbsp; λ₂ = −i, &nbsp; i² = −1.')+'''
<p>Their sum is zero and their product is one, as required. The corresponding eigenvectors can be found over C:</p>'''+math('<msub><mi>x</mi><mo>+</mo></msub><mo>=</mo>'+mat([[1],['−i']])+'<mo>,</mo><mspace width="1em"/><msub><mi>x</mi><mo>−</mo></msub><mo>=</mo>'+mat([[1],['i']]),'x plus=[1;-i] for eigenvalue i; x minus=[1;i] for eigenvalue -i.')+eq('Qx₊ = i x₊, &nbsp; Qx₋ = −i x₋.')+'''
<p>For a real matrix A, conjugating Ax = λx gives A x̄ = λ̄ x̄. Thus nonreal eigenvalues come with their complex conjugates, and the eigenvectors conjugate too.</p>
<aside class="reading-note"><strong>Eigenvectors completed.</strong> The lecture computes ±i and discusses conjugate eigenvalues. The vectors above and the conjugated equation complete that explanation. The real-plane line-preservation picture must now be interpreted over the complex vector space.</aside>'''),
dict(id='symmetry-and-skew-symmetry',start=2654.53,title='Real symmetry and skew-symmetry lead to different eigenvalue types',
 deck='Aᵀ = A gives real eigenvalues; Aᵀ = −A gives purely imaginary eigenvalues, possibly zero.',figure='15-symmetry-types.svg',frame=15,frameTime=2696,kind='Blackboard structural comparison with qualification',
 caption='The quarter-turn matrix is skew-symmetric: Qᵀ = −Q. Real symmetric matrices have real eigenvalues; real skew-symmetric matrices have eigenvalues with zero real part. The small-perturbation example is editorial. Board reference: 44:56.',
 notes='''<p>The rotation matrix satisfies Qᵀ = −Q, so it is <em>skew-symmetric</em>, also called antisymmetric in the recording. Its eigenvalues ±i have zero real part.</p>
<p>Real symmetric matrices have real eigenvalues. Real skew-symmetric matrices have purely imaginary eigenvalues, with zero allowed. A real matrix can be decomposed into symmetric and skew-symmetric parts:</p>'''+eq('A = (A + Aᵀ)/2 + (A − Aᵀ)/2.')+'''
<p>These structural statements do not make the eigenvalues linear functions of the two parts.</p>
<aside class="reading-note"><strong>“Close to symmetric” qualified.</strong> Exact real symmetry guarantees real eigenvalues. An arbitrarily small nonsymmetric perturbation can produce complex values near a repeated eigenvalue: 3I + εQ has eigenvalues 3 ± iε for every real ε ≠ 0, however small. The recording’s informal proximity remark is therefore not used as a general guarantee. This counterexample follows from the scalar-shift rule and is an editorial addition.</aside>'''),
dict(id='a-repeated-eigenvalue',start=2757.72,title='A triangular example has the repeated eigenvalue 3',
 deck='The diagonal entries give its eigenvalues, counting multiplicity.',figure='16-repeated-root.svg',frame=16,frameTime=2885,kind='Blackboard triangular example',
 caption='J = [3 1; 0 3] has det(J−λI) = (3−λ)². Its two eigenvalues are both 3; this does not yet tell us the dimension of the eigenspace. Board reference: 48:05.',
 notes='''<p>The last example changes one off-diagonal entry of the symmetric matrix to zero:</p>'''+typed('<mi>J</mi>',J,'J=[3,1;0,3].')+math(dmat([['3−λ',1],[0,'3−λ']])+'<mo>=</mo><msup><mrow><mo>(</mo><mn>3</mn><mo>−</mo><mi>λ</mi><mo>)</mo></mrow><mn>2</mn></msup>','det(J-lambda I)=(3-lambda)^2.')+'''
<p>A triangular determinant is the product of its diagonal entries. Therefore a triangular matrix’s eigenvalues are its diagonal entries, including repeats.</p>'''+eq('λ₁ = 3, &nbsp; λ₂ = 3.')+'''
<p>The root 3 has algebraic multiplicity two. To find how many independent eigenvectors it has, compute the nullspace rather than counting the root twice.</p>'''),
dict(id='a-shortage-of-independent-eigenvectors',start=2890.65,title='The repeated root has only one independent eigenvector',
 deck='N(J − 3I) is one line, so a second independent eigenvector does not exist.',figure='17-defective-eigenspace.svg',frame=17,frameTime=3048,kind='Blackboard final nullspace calculation',
 caption='J−3I = [0 1; 0 0] forces x₂ = 0. Its eigenspace is span{(1,0)ᵀ}, of dimension one, despite algebraic multiplicity two. The comparison with 3I is added. Board reference: 50:48.',
 notes='''<p>Substitute the repeated eigenvalue:</p>'''+typed('<mi>J</mi><mo>−</mo><mn>3</mn><mi>I</mi>',[[0,1],[0,0]],'J-3I=[0,1;0,0].')+'''
<p>The equation is x₂ = 0, while x₁ is free. Thus</p>'''+math('<msub><mi>E</mi><mn>3</mn></msub><mo>=</mo><mi>span</mi><mrow><mo>{</mo>'+mat([[1],[0]])+'<mo>}</mo></mrow>','E3 is the span of [1;0].')+'''
<p>All eigenvectors are nonzero multiples of (1,0)ᵀ. Counting λ = 3 twice does not create another independent vector. The matrix is called <em>defective</em>: it lacks a full basis of eigenvectors, even allowing complex vectors.</p>
<p>A repeated eigenvalue does not force this failure. Compare</p>'''+typed('<mn>3</mn><mi>I</mi>',[[3,0],[0,3]],'3I=[3,0;0,3].')+'''
<p>It has the same repeated eigenvalue, but its eigenspace is all of R², so two independent eigenvectors are available.</p>
<aside class="reading-note"><strong>Terminology and comparison added.</strong> The lecture calls the first example degenerate and emphasizes the shortage. “Defective” identifies that shortage precisely; 3I shows why repetition alone is not the problem.</aside>
<aside class="takeaway"><span>Count roots and directions separately</span><p>Find eigenvalues from det(A−λI) = 0. Find each eigenspace from N(A−λI). Roots counted with multiplicity and independent eigenvectors are different counts.</p></aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-21-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Projection, swap, symmetric, rotation, and repeated-root examples follow the lecture. Coordinate illustrations, counterexamples, complex eigenvectors, and qualifications about symmetry and multiplicity are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-21-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-21-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-21/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-21-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
