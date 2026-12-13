#!/usr/bin/env python3
"""Build Lecture 16's projection matrices and least-squares reading edition."""
from pathlib import Path
from fractions import Fraction as F
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][15]
FIGURES=ROOT/'book/lecture-16/figures'
A=[[1,1],[1,2],[1,3]]
B=[[1],[2],[2]]
G=[[3,6],[6,14]]
P6=[[5,2,-1],[2,2,2],[-1,2,5]]
Q6=[[1,-2,1],[-2,4,-2],[1,-2,1]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)
def rmat(rows):
    def entry(value):
        value=F(value);n=str(value.numerator).replace('-','−')
        return f'<mn>{n}</mn>' if value.denominator==1 else f'<mfrac><mn>{n}</mn><mn>{value.denominator}</mn></mfrac>'
    return '<mrow><mo fence="true" stretchy="true">[</mo><mtable>'+''.join('<mtr>'+''.join('<mtd>'+entry(v)+'</mtd>' for v in row)+'</mtr>' for row in rows)+'</mtable><mo fence="true" stretchy="true">]</mo></mrow>'

CHAPTERS=[
dict(id='two-extreme-inputs',start=0,title='A projection preserves the target and removes its perpendicular part',
 deck='Test P on vectors already in C(A), then on vectors in N(Aᵀ).',
 figure='01-two-extremes.svg',frame=1,frameTime=150,kind='Blackboard projection recap',
 caption='P = A(AᵀA)⁻¹Aᵀ should satisfy Pb = b on C(A) and Pb = 0 on its orthogonal complement. The columns of A are assumed independent. Board reference: 2:30.',
 notes='''<p>Begin with the projection matrix from Lecture 15:</p>'''+eq('P = A(AᵀA)⁻¹Aᵀ.')+'''
<p>A is m × n with independent columns, so AᵀA is invertible. P maps vectors in Rᵐ to their nearest points in C(A).</p>
<p>Two extreme inputs reveal what the map does. A vector already in C(A) stays fixed. A vector perpendicular to C(A) has nearest point zero. A general input contains both parts, and P keeps only the column-space part.</p>'''+eq('b ∈ C(A) ⇒ Pb = b,<br>b ∈ N(Aᵀ) ⇒ Pb = 0.')+'''
<aside class="reading-note"><strong>Notation.</strong> Lowercase p denotes the projected vector; uppercase P denotes the matrix. The error convention throughout this edition is e = b − p, matching the lecturer’s corrected final vectors.</aside>'''),
dict(id='annihilate-the-left-nullspace',start=150.01,title='The rightmost factor Aᵀ kills a perpendicular input',
 deck='Use the orthogonal-complement theorem before multiplying.',
 figure='02-kernel-action.svg',frame=2,frameTime=248,kind='Blackboard left-nullspace argument',
 caption='If b is perpendicular to C(A), then Aᵀb = 0, so the entire product Pb vanishes. Board reference: 4:08.',
 notes='''<p>The vectors perpendicular to every column of A are exactly N(Aᵀ). For such a b, the rightmost operation in P already gives zero:</p>'''+eq('Pb = A(AᵀA)⁻¹(Aᵀb) = A(AᵀA)⁻¹0 = 0.')+'''
<p>This checks the formula using the four-subspace geometry. It also explains why projection removes the component of an input lying in the left nullspace.</p>'''),
dict(id='fix-the-column-space',start=248.64,title='Write a column-space vector as Ax to see why it stays fixed',
 deck='The adjacent AᵀA cancels its inverse in the correct order.',
 figure='03-range-action.svg',frame=3,frameTime=343,kind='Blackboard cancellation',
 caption='Every b in C(A) can be written b = Ax. Substituting this expression gives P(Ax) = Ax. Board reference: 5:43.',
 notes='''<p>A typical column-space vector is Ax for some x. Substitute that expression into the projection formula:</p>'''+eq('P(Ax) = A(AᵀA)⁻¹AᵀAx<br>= A(AᵀA)⁻¹(AᵀA)x = Ax.')+'''
<p>The cancellation uses the square invertible Gram matrix. It does not require an inverse of rectangular A.</p>
<p>Thus PA = A. Every vector in the target space is fixed, and applying the projection twice gives the same result as once.</p>'''),
dict(id='complementary-projector',start=343.73,title='I − P projects onto the error space',
 deck='The two projected parts add to the original vector.',
 figure='04-complementary-projections.svg',frame=4,frameTime=510,kind='Blackboard orthogonal decomposition',
 caption='b = Pb + (I − P)b, with Pb in C(A) and (I − P)b in N(Aᵀ). Both P and I − P are symmetric and idempotent. Board reference: 8:30.',
 notes='''<p>The remaining part of b is e = b − Pb. Therefore its projection matrix is Q = I − P:</p>'''+eq('p = Pb, &nbsp; e = Qb = (I − P)b,<br>b = p + e, &nbsp; p ⟂ e.')+'''
<p>Since Pᵀ = P, Qᵀ = Q. Since P² = P,</p>'''+eq('Q² = (I − P)² = I − 2P + P² = I − P = Q.')+'''
<p>Thus Q is an orthogonal projector too, with range N(Aᵀ). The products PQ and QP are zero, so either projector removes the other one’s output.</p>'''),
dict(id='three-point-line-fit',start=510.46,title='Return to the line through three nearly collinear observations',
 deck='Fit y = C + Dt to (1, 1), (2, 2), and (3, 2).',
 figure='05-data-and-fit.svg',frame=5,frameTime=712,kind='Blackboard data with computed fitted line',
 caption='The line-fit data give A = [1 1; 1 2; 1 3] and b = (1, 2, 2)ᵀ. The plotted line uses the coefficients calculated later in this lecture. Board reference: 11:52.',
 notes='''<p>The data from the previous lecture are (t, b) = (1, 1), (2, 2), and (3, 2). The model y = C + Dt would fit them exactly if</p>'''+eq('C + D = 1, &nbsp; C + 2D = 2, &nbsp; C + 3D = 2.')+'''
<p>The first two equations force C = 0 and D = 1, which contradicts the third. In matrix form,</p>'''+math(mat(A)+mat([['C'],['D']])+'<mo>=</mo>'+mat(B),'[1,1;1,2;1,3] times [C;D] equals [1;2;2].')+'''
<p>The columns of A are independent, but b is outside their plane in R³. The question is which line gives the best approximate fit.</p>
<aside class="reading-note"><strong>Right-hand side clarified.</strong> The lecturer briefly says “one, two, three” while describing b. The observations, board equations, and later product Aᵀb all use b = (1, 2, 2)ᵀ, as displayed here. Every caption remains unchanged.</aside>'''),
dict(id='sum-of-squared-errors',start=712.37,title='Define “best” by the sum of squared vertical errors',
 deck='Minimizing the residual norm and its square gives the same fit.',
 figure='06-least-squares-objective.svg',frame=6,frameTime=884,kind='Blackboard error objective',
 caption='The objective is E(C,D) = (C + D − 1)² + (C + 2D − 2)² + (C + 3D − 2)² = ‖Ax − b‖². Board reference: 14:44.',
 notes='''<p>At each observed time, compare the model height with the measured height. The objective is</p>'''+eq('E(C,D) = (C + D − 1)²<br>+ (C + 2D − 2)² + (C + 3D − 2)²<br>= ‖Ax − b‖².')+'''
<p>These are vertical discrepancies in the (t, height) data plot. They are not shortest distances from the plotted points to the line in that two-dimensional plot.</p>
<p>A norm is nonnegative, so minimizing it or its square gives the same minimizers. The squared objective is convenient because differentiation produces linear equations.</p>
<aside class="reading-note"><strong>Error signs.</strong> Squaring makes ‖Ax − b‖² and ‖b − Ax‖² equal. For the vector decomposition b = p + e, this edition consistently uses e = b − p.</aside>'''),
dict(id='squares-and-outliers',start=884.92,title='Squaring makes large residuals influential',
 deck='The lecture illustrates sensitivity to an extra outlying observation.',
 figure='07-outlier-comparison.svg',frame=7,frameTime=1022,kind='Illustration of the spoken outlier example',
 caption='An illustrative fourth point at (0, 8) changes the least-squares line from 2/3 + t/2 to 29/5 − 17t/10. The height 8 and the recomputed fit are editorial; the lecture sketches an unspecified outlier at t = 0. Video reference: 17:02.',
 notes='''<p>Suppose another measurement at t = 0 lies far from the original three-point trend. Its residual can be much larger than the others. Squaring magnifies its contribution, so the least-squares line can move substantially.</p>
<p>This is the lecture’s warning about outliers: least squares is widely used, but its squared-error criterion is sensitive to large discrepancies.</p>
<aside class="reading-note"><strong>Numerical illustration added.</strong> The comparison plot chooses the extra point (0, 8), giving the four-point fit y = 29/5 − 17t/10. These values make the qualitative discussion concrete; they are not additional data specified in the recording. An unusual observation may deserve investigation rather than an automatic assumption that it is erroneous.</aside>'''),
dict(id='two-pictures-of-one-problem',start=1022.65,title='The data plot and the projection picture describe the same fit',
 deck='Three fitted heights become one vector p in R³.',
 figure='08-two-pictures.svg',frame=8,frameTime=1213,kind='Blackboard comparison of viewpoints',
 caption='In the data plot, p₁, p₂, p₃ are heights on the fitted line. In R³, p = C(1, 1, 1)ᵀ + D(1, 2, 3)ᵀ lies in C(A), the plane of all model-height vectors. Board reference: 20:13.',
 notes='''<p>There are two distinct spaces in the story. The graph of y = C + Dt lies in a two-dimensional plot of time and height. At the three times, it produces three numbers:</p>'''+eq('p₁ = C + D, &nbsp; p₂ = C + 2D, &nbsp; p₃ = C + 3D.')+'''
<p>Collect those heights into p = (p₁, p₂, p₃)ᵀ. This vector belongs to the two-dimensional column space of A inside R³:</p>'''+eq('p = C(1, 1, 1)ᵀ + D(1, 2, 3)ᵀ.')+'''
<p>Every vector in that plane is a possible set of model heights. The observed b = (1, 2, 2)ᵀ lies off the plane. Its closest point p gives the fitted heights, and the three vertical errors in the data plot are exactly the components of b − p.</p>
<aside class="takeaway"><span>Same coefficients, different pictures</span><p>The line in the data plot is not the column-space plane in R³. C and D specify a line in the first picture and a combination of two column vectors in the second.</p></aside>'''),
dict(id='compute-the-normal-system',start=1213.78,title='Compute AᵀA and Aᵀb',
 deck='The three-point fit produces a two-by-two system.',
 figure='09-normal-system.svg',frame=9,frameTime=1430,kind='Blackboard products and equations',
 caption='AᵀA = [3 6; 6 14] and Aᵀb = (5, 11)ᵀ. Thus the normal equations are 3C + 6D = 5 and 6C + 14D = 11. Board reference: 23:50.',
 notes='''<p>The best-fit coefficients satisfy AᵀA x̂ = Aᵀb. Compute the column dot products and their dot products with b:</p>'''+math('<msup><mi>A</mi><mi>T</mi></msup><mi>A</mi><mo>=</mo>'+mat(G)+'<mo>,</mo><mspace width="1em"/><msup><mi>A</mi><mi>T</mi></msup><mi>b</mi><mo>=</mo>'+mat([[5],[11]]),'A transpose A=[3,6;6,14], and A transpose b=[5;11].')+'''
<p>The entries come from 1 + 1 + 1 = 3, 1 + 2 + 3 = 6, and 1² + 2² + 3² = 14. On the right, 1 + 2 + 2 = 5 and 1·1 + 2·2 + 3·2 = 11.</p>'''+eq('3C + 6D = 5,<br>6C + 14D = 11.')+'''
<p>The Gram matrix is symmetric. Its determinant is 3·14 − 6² = 6, so it is invertible. The independent columns guarantee this before we do the arithmetic.</p>
<aside class="reading-note"><strong>Determinant check added.</strong> The lecture expects symmetry, invertibility, and—using a later term—positive definiteness. The small determinant calculation confirms invertibility directly.</aside>'''),
dict(id='derive-the-equations-with-calculus',start=1444.47,title='Partial derivatives give the same normal equations',
 deck='Differentiate the sum of squares with respect to C and D.',
 figure='10-calculus.svg',frame=10,frameTime=1578,kind='Blackboard calculus explanation completed',
 caption='∂E/∂C = 2(3C + 6D − 5) and ∂E/∂D = 2(6C + 14D − 11). Setting them to zero reproduces the normal system. Board reference: 26:18.',
 notes='''<p>Take the objective E(C,D) from the data errors. Differentiating each squared term gives</p>'''+eq('∂E/∂C = 2[(C + D − 1) + (C + 2D − 2) + (C + 3D − 2)]<br>= 2(3C + 6D − 5),<br>∂E/∂D = 2[(C + D − 1) + 2(C + 2D − 2) + 3(C + 3D − 2)]<br>= 2(6C + 14D − 11).')+'''
<p>Set both derivatives to zero. The result is precisely AᵀA x̂ = Aᵀb.</p>
<p>The stationary point is the unique global minimum. The Hessian is 2AᵀA, and for nonzero h, hᵀ(2AᵀA)h = 2‖Ah‖² > 0 because the columns of A are independent.</p>
<aside class="reading-note"><strong>Derivatives written out.</strong> Strang explains which partial derivatives to take and leaves their expansion to the viewer. The displayed calculations and the minimum check complete that explanation.</aside>'''),
dict(id='solve-for-intercept-and-slope',start=1577.85,title='Eliminate C, then back substitute',
 deck='The best line is y = 2/3 + t/2.',
 figure='11-fit-coefficients.svg',frame=11,frameTime=1680,kind='Blackboard elimination',
 caption='Subtract twice 3C + 6D = 5 from 6C + 14D = 11 to obtain 2D = 1. Then C = 2/3. Board reference: 28:00.',
 notes='''<p>Subtract twice the first normal equation from the second:</p>'''+eq('(6C + 14D) − 2(3C + 6D) = 11 − 10,<br>2D = 1 ⇒ D = 1/2.')+'''
<p>Back substitution into 3C + 6D = 5 gives 3C + 3 = 5, so C = 2/3.</p>'''+math('<mover><mi>x</mi><mo>^</mo></mover><mo>=</mo>'+rmat([['2/3'],['1/2']]),'The best-fit coefficient vector is [2/3;1/2].')+eq('Best-fit line: y = 2/3 + t/2.')+'''
<p>The intercept and slope are the coefficients of the constant and time columns of A. Neither is a component of the three-dimensional projected height vector.</p>'''),
dict(id='fitted-heights-and-signed-residuals',start=1679.89,title='Compute the fitted heights and choose the residual sign consistently',
 deck='Use e = b − p so that b = p + e.',
 figure='12-fitted-and-error.svg',frame=12,frameTime=1940,kind='Blackboard fitted values and corrected signs',
 caption='The fitted heights are p = (7/6, 5/3, 13/6)ᵀ. With e = b − p, the residual is (−1/6, 1/3, −1/6)ᵀ. Board reference: 32:20.',
 notes='''<p>Evaluate the best line at t = 1, 2, and 3:</p>'''+eq('p₁ = 2/3 + 1/2 = 7/6,<br>p₂ = 2/3 + 1 = 5/3,<br>p₃ = 2/3 + 3/2 = 13/6.')+math('<mi>p</mi><mo>=</mo>'+rmat([['7/6'],['5/3'],['13/6']])+'<mo>,</mo><mspace width="1em"/><mi>e</mi><mo>=</mo>'+rmat([['-1/6'],['1/3'],['-1/6']]),'p=[7/6;5/3;13/6], and e=[-1/6;1/3;-1/6].')+'''
<p>The first and third fitted heights are above the observations, giving negative entries in b − p. The middle fitted height is below its observation, giving a positive residual.</p>
<p>The squared error is</p>'''+eq('‖e‖² = 1/36 + 1/9 + 1/36 = 1/6.')+'''
<aside class="reading-note"><strong>Sign correction retained.</strong> The lecturer initially uses the opposite residual sign, then corrects it so that p + e = b. Both signs give the same sum of squares. The final convention is used throughout the explanations; all original captions remain below.</aside>'''),
dict(id='verify-the-whole-column-space',start=1852.09,title='The residual is perpendicular to every modeled height vector',
 deck='Check the two basis columns, not only p.',
 figure='13-explicit-projectors.svg',frame=13,frameTime=2069,kind='Blackboard orthogonality checks with explicit projectors',
 caption='The residual satisfies eᵀp = 0, eᵀ(1, 1, 1)ᵀ = 0, and eᵀ(1, 2, 3)ᵀ = 0. The two displayed projector matrices are editorial computations for the same A. Board reference: 34:29.',
 notes='''<p>The dot product of the computed p and e is</p>'''+eq('pᵀe = (−7 + 20 − 13)/36 = 0.')+'''
<p>More strongly, the residual is perpendicular to both columns of A:</p>'''+eq('eᵀ(1, 1, 1)ᵀ = (−1 + 2 − 1)/6 = 0,<br>eᵀ(1, 2, 3)ᵀ = (−1 + 4 − 3)/6 = 0.')+'''
<p>Those columns span C(A), so e is perpendicular to every vector in the model plane. The column-space condition also gives the plane equation p₁ − 2p₂ + p₃ = 0.</p>
<p>For completeness, evaluating the lecture’s projection formula gives</p>'''+math('<mi>P</mi><mo>=</mo><mfrac><mn>1</mn><mn>6</mn></mfrac>'+mat(P6)+'<mo>,</mo><mspace width="1em"/><mi>I</mi><mo>−</mo><mi>P</mi><mo>=</mo><mfrac><mn>1</mn><mn>6</mn></mfrac>'+mat(Q6),'P is one sixth of [5,2,-1;2,2,2;-1,2,5], and I-P is one sixth of [1,-2,1;-2,4,-2;1,-2,1].')+'''
<p>The first maps b to p; the second maps b to e. Their ranks are 2 and 1, and their outputs are perpendicular.</p>
<aside class="reading-note"><strong>Projection matrices completed.</strong> The lecture checks the vector dot products without evaluating the full three-by-three P. The explicit matrices above complete that operator calculation for the same data.</aside>'''),
dict(id='why-the-gram-matrix-is-invertible',start=2154.47,title='The inverse formula rests on independent columns',
 deck='To prove AᵀA invertible, show that its nullspace is {0}.',
 figure='14-invertibility-goal.svg',frame=14,frameTime=2405,kind='Blackboard theorem and proof setup',
 caption='If the columns of A are independent, then AᵀA is invertible. The proof starts with AᵀAx = 0 and aims to show x = 0. Board reference: 40:05.',
 notes='''<p>The calculations used the invertibility of AᵀA. The hypothesis ensuring it is that A has independent columns.</p>
<p>AᵀA is square. To prove it invertible, it suffices to prove that a vector satisfying AᵀAx = 0 must be zero.</p>
<p>It would not be valid to infer x = 0 directly from AᵀAx = 0 without an argument: Aᵀ itself usually has a nontrivial nullspace. The proof instead turns the equation into a squared norm.</p>'''+eq('AᵀAx = 0 ⇒ xᵀAᵀAx = 0.')+'''
<aside class="reading-note"><strong>Hypothesis kept explicit.</strong> The same Gram matrix can be singular when columns are dependent. The next step shows exactly where independence is used.</aside>'''),
dict(id='squared-norm-proof',start=2405.27,title='Regroup the scalar as ‖Ax‖², then use independence',
 deck='A zero squared norm forces Ax = 0; independent columns then force x = 0.',
 figure='15-squared-norm-proof.svg',frame=15,frameTime=2600,kind='Blackboard central proof',
 caption='0 = xᵀAᵀAx = (Ax)ᵀ(Ax) = ‖Ax‖². Hence Ax = 0, and the independent-column hypothesis gives x = 0. Board reference: 43:20.',
 notes='''<p>Associativity and the transpose rule give</p>'''+eq('0 = xᵀAᵀAx = (Ax)ᵀ(Ax) = ‖Ax‖².')+'''
<p>For real vectors, a sum of squares can vanish only when every component vanishes. Thus Ax = 0.</p>
<p>Now use the hypothesis: with independent columns, N(A) = {0}, so x = 0. The nullspace of AᵀA is trivial, proving invertibility.</p>
<p>The squared-norm step proves N(AᵀA) ⊆ N(A) without the independence hypothesis. The reverse inclusion is immediate. Therefore the more general identity is</p>'''+eq('N(AᵀA) = N(A), &nbsp; rank(AᵀA) = rank A.')+'''
<aside class="reading-note"><strong>General consequence recalled.</strong> The lecture now proves the central invertibility result in detail. The equality of nullspaces and ranks restates the broader consequence discussed in Lecture 14. Complex matrices use conjugate transpose in the analogous argument.</aside>'''),
dict(id='orthonormal-columns',start=2678.36,title='Perpendicular unit columns make the Gram matrix the identity',
 deck='Orthonormal means mutually perpendicular and length one.',
 figure='16-orthonormal-columns.svg',frame=16,frameTime=2816,kind='Blackboard preview of orthonormality',
 caption='For columns q₁, …, qₙ with qᵢᵀqⱼ = 0 when i ≠ j and qᵢᵀqᵢ = 1, QᵀQ = Iₙ. The zero vector is excluded by the unit-length condition. Board reference: 46:56.',
 notes='''<p>Nonzero mutually perpendicular columns are automatically independent. If a combination of them is zero, take its dot product with each column in turn; only that column’s coefficient times its positive squared length remains.</p>
<p>Normalizing their lengths to one gives <em>orthonormal</em> columns:</p>'''+eq('qᵢᵀqⱼ = 0 for i ≠ j, &nbsp; qᵢᵀqᵢ = 1.<br>QᵀQ = Iₙ.')+'''
<p>The three coordinate vectors in R³ provide the simplest example. The unit-length requirement rules out zero columns, which would destroy independence.</p>
<p>Substitution into the known formulas yields x̂ = Qᵀb and P = QQᵀ. For a rectangular Q, this last matrix is generally a projector rather than the full identity. The following lecture develops these advantages and constructs suitable bases.</p>
<aside class="reading-note"><strong>Projection consequence added.</strong> The lecture previews QᵀQ = I. The simplified least-squares and projection formulas follow immediately from the formulas already established.</aside>'''),
dict(id='rotated-orthonormal-basis',start=2816.95,title='A rotated coordinate pair is still orthonormal',
 deck='The columns (cos θ, sin θ)ᵀ and (−sin θ, cos θ)ᵀ have unit length and zero dot product.',
 figure='17-rotation-basis.svg',frame=17,frameTime=2853,kind='Blackboard closing example',
 caption='The rotation matrix Q = [cos θ −sin θ; sin θ cos θ] has QᵀQ = I₂. The drawn angle is illustrative; the formulas hold for every real θ. Board reference: 47:33.',
 notes='''<p>The final example rotates the two coordinate directions:</p>'''+math('<msub><mi>q</mi><mn>1</mn></msub><mo>=</mo>'+mat([['cos θ'],['sin θ']])+'<mo>,</mo><mspace width="1em"/><msub><mi>q</mi><mn>2</mn></msub><mo>=</mo>'+mat([['−sin θ'],['cos θ']]),'q1=[cos theta;sin theta], q2=[-sin theta;cos theta].')+'''
<p>Both squared lengths equal cos²θ + sin²θ = 1. Their dot product is −cos θ sin θ + sin θ cos θ = 0.</p>'''+math('<mi>Q</mi><mo>=</mo>'+mat([['cos θ','−sin θ'],['sin θ','cos θ']]),'Q has rows [cos theta,-sin theta], [sin theta,cos theta].')+eq('QᵀQ = I₂, &nbsp; Q⁻¹ = Qᵀ.')+'''
<p>Here Q is square and its columns span all of R², so QQᵀ = I₂ too. The next lecture studies orthogonal matrices and Gram–Schmidt: how to obtain an orthonormal basis from independent vectors.</p>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-16-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Projection identities, data, fitted values, and proofs follow the lecture. Expanded derivatives, explicit projector matrices, the numerical outlier comparison, and orthonormal projection consequences are identified as editorial additions. The residual convention follows the lecturer’s final sign correction.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-16-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-16-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-16/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-16-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
