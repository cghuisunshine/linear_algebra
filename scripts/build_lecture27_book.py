#!/usr/bin/env python3
"""Build Lecture 27's positive-definiteness, minima, and principal-axis edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq
from build_lecture18_book import fraction_matrix

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='27')
FIGURES=ROOT/'book/lecture-27/figures'
A7=[[2,6],[6,7]]
A18=[[2,6],[6,18]]
A20=[[2,6],[6,20]]
T=[[2,-1,0],[-1,2,-1],[0,-1,2]]
L2=[[1,0],[3,1]]
L3=[[1,0,0],[F(-1,2),1,0],[0,F(-2,3),1]]
D3=[[2,0,0],[0,F(3,2),0],[0,0,F(4,3)]]
def typed(label,rows,alt):
    render=mat if any(isinstance(v,str) for row in rows for v in row) else fraction_matrix
    return math(label+'<mo>=</mo>'+render(rows),alt)
def note(s):return '<aside class="reading-note">'+s+'</aside>'
def chapter(id,start,title,deck,figure,frame,frameTime,kind,caption,notes):
    return dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=frame,frameTime=frameTime,kind=kind,caption=caption,notes=notes)

CHAPTERS=[
chapter('four-tests-for-positive-definiteness',0,
 'Positive definiteness connects eigenvalues, determinants, pivots, and quadratic forms',
 'Throughout the lecture, A is real and symmetric.',
 '01-four-tests.svg',1,250,'Blackboard four equivalent conditions',
 'For a real symmetric matrix, positive eigenvalues, positive leading principal minors, positive elimination pivots, and xᵀAx>0 for every nonzero x are equivalent. Board reference: 4:10.',
 typed('<mi>A</mi>',[['a','b'],['b','c']],'A=[a,b;b,c] is real symmetric.')+eq('A positive definite ⇔ xᵀAx>0 for every x≠0.')+'''
<p>The inequality is a statement about every nonzero vector, not about the individual entries of A. At x=0 the quadratic form is always zero.</p>
<p>For a two-by-two symmetric matrix, four descriptions agree:</p>'''+'''<div class="table-scroll"><table class="case-table"><thead><tr><th>View</th><th>Two-by-two test</th></tr></thead><tbody><tr><td>Eigenvalues</td><td>λ₁>0 and λ₂>0.</td></tr><tr><td>Leading principal minors</td><td>a>0 and ac−b²>0.</td></tr><tr><td>Elimination pivots</td><td>d₁=a>0 and d₂=c−b²/a>0.</td></tr><tr><td>Quadratic form</td><td>ax²+2bxy+cy²>0 whenever (x,y)≠(0,0).</td></tr></tbody></table></div>'''+'''
<p>In n dimensions, use all n eigenvalues, all n upper-left leading principal determinants, or all n scalar pivots from elimination without row exchanges. The quadratic-form definition works directly in any dimension.</p>'''+note('<strong>Scope of the pivot test.</strong> A positive definite matrix admits this elimination with strictly positive pivots. A general symmetric matrix can need symmetric permutations and block pivots. The leading-minor test concerns upper-left principal blocks, not arbitrary subdeterminants.')),
chapter('the-entry-must-exceed-eighteen',264.61,
 'The matrix [2 6;6 c] is positive definite exactly when c>18',
 'Use the determinant or second pivot instead of solving for eigenvalues.',
 '02-threshold-eighteen.svg',2,335,'Blackboard adjustable diagonal entry',
 'For A(c)=[2 6;6 c], the first leading minor is 2 and det A(c)=2c−36. Positive definiteness therefore requires c>18. The lecture’s choice c=19 passes. Board reference: 5:35.',
 typed('<mi>A</mi><mo>(</mo><mi>c</mi><mo>)</mo>',[[2,6],[6,'c']],'A(c)=[2,6;6,c].')+eq('Δ₁=2>0,<br>Δ₂=det A(c)=2c−36,<br>d₁=2, &nbsp; d₂=c−18.')+'''
<p>The strict test is 2c−36>0, or c>18. The lower-right entry must be large enough to compensate for the cross term produced by the two off-diagonal sixes.</p>
<p>For c=19, the determinant is 2 and the pivots are 2 and 1. Equality at c=18 is a separate case: it gives a zero determinant and fails strict positive definiteness.</p>'''),
chapter('the-semidefinite-borderline',336.16,
 'At c=18, one direction is flat and the eigenvalues are 0 and 20',
 'A nonnegative quadratic form need not be strictly positive.',
 '03-semidefinite-border.svg',3,450,'Blackboard singular rank-one boundary',
 'A(18)=[2 6;6 18] has rank one, determinant zero, and eigenvalues 0 and 20. Its null direction is (−3,1)ᵀ. Board reference: 7:30.',
 typed('<mi>A</mi><mo>(</mo><mn>18</mn><mo>)</mo>',A18,'A(18)=[2,6;6,18].')+eq('det A(18)=0, &nbsp; tr A(18)=20,<br>λ₁=0, &nbsp; λ₂=20.')+'''
<p>The second row is three times the first, so the matrix has rank one. Elimination leaves one nonzero pivot, 2, and a zero in the second diagonal position.</p>'''+typed('<mi>v</mi>',[[-3],[1]],'The null vector is v=[-3;1].')+eq('A(18)v=0, &nbsp; vᵀA(18)v=0 with v≠0.')+'''
<p>The quadratic form is nonnegative in every direction, so the matrix is positive semidefinite. It is not positive definite because a whole nonzero line gives zero.</p>'''+note('<strong>Borderline direction supplied.</strong> The lecture identifies rank one and the two eigenvalues. The explicit null vector makes the failure of strict positivity visible. For semidefiniteness in general, simply replacing > by ≥ in the leading-minor test is insufficient; for example diag(0,−1) has both leading minors zero but is not positive semidefinite.')),
chapter('expand-the-quadratic-form',458.05,
 'The two symmetric off-diagonal entries contribute 2bxy',
 'Multiplying a row, a matrix, and a column produces a scalar of degree two.',
 '04-quadratic-expansion.svg',4,685,'Blackboard multiplication of xᵀAx',
 'For A=[a b;b c], (x,y)A(x,y)ᵀ=ax²+2bxy+cy². The example A(18) gives 2x²+12xy+18y². Board reference: 11:25.',
 eq('v=(x,y)ᵀ,<br>Av=(ax+by, bx+cy)ᵀ,<br>vᵀAv = x(ax+by)+y(bx+cy)<br>=ax²+2bxy+cy².')+'''
<p>Ax is a linear function of the vector. Multiplying by the transposed vector adds another factor of the coordinates, producing a quadratic form. Every term has total degree two; there is no linear term or constant term.</p>'''+eq('For A(18): q(x,y)=2x²+12xy+18y².')+'''
<p>Positive definiteness asks whether this scalar is positive for every pair except the origin. The cross term is why positive diagonal entries alone cannot answer the question.</p>'''),
chapter('a-negative-direction-disproves-positivity',689.17,
 'At c=7, the vector (1,−1) gives a negative value',
 'One counterexample direction is enough to fail the all-vectors test.',
 '05-negative-direction.svg',5,845,'Blackboard indefinite example',
 'For A(7)=[2 6;6 7], the determinant is −22 and the pivots are 2 and −11. At (x,y)=(1,−1), q=2−12+7=−3. Board reference: 14:05.',
 typed('<mi>A</mi><mo>(</mo><mn>7</mn><mo>)</mo>',A7,'A(7)=[2,6;6,7].')+eq('det A(7)=14−36=−22,<br>d₁=2, &nbsp; d₂=7−18=−11,<br>q(1,−1)=2−12+7=−3.')+'''
<p>This matrix is indefinite: some nonzero vectors give a positive quadratic form and others give a negative value. For instance q(1,0)=2>0, while q(1,−1)=−3.</p>
<p>The negative determinant means its two real eigenvalues have opposite signs. As an added exact check, its characteristic polynomial is λ²−9λ−22=(λ−11)(λ+2), giving eigenvalues 11 and −2.</p>'''+note('<strong>Eigenvalues completed.</strong> The lecture finds the determinant, pivots, and negative witness without computing the roots. These exact roots are an added confirmation; the witness already proves that the matrix is not positive definite.')),
chapter('the-saddle-can-rise-along-both-axes',847.62,
 'A saddle rises along both coordinate axes but falls in another direction',
 'Testing a few positive slices does not establish a minimum.',
 '06-saddle-surface.svg',6,1138,'Lecture saddle sketch with computed surface',
 'The plotted surface is z=2x²+12xy+7y². Its x- and y-axis slices rise, but its x=−y slice is z=−3x², descending from the origin. Board reference: 18:58.',
 eq('q(x,0)=2x², &nbsp; q(0,y)=7y²,<br>q(t,t)=21t²,<br>q(t,−t)=−3t².')+'''
<p>The origin is a stationary point because every first derivative of this homogeneous quadratic vanishes there. It is not a local minimum: the line (x,y)=(t,−t) reaches negative values arbitrarily close to the origin.</p>
<p>Nor is the origin a local maximum, because the coordinate-axis slices have positive values. This up-in-some-directions and down-in-others behavior is a saddle.</p>
<p>Eigenvector directions make the signs especially clean. The added eigenvectors (2,3)ᵀ and (3,−2)ᵀ have eigenvalues 11 and −2, respectively. Along a unit eigenvector u, q(tu)=λt².</p>'''+note('<strong>Surface and eigendirections supplied.</strong> The lecture sketches the saddle. This figure plots the stated quadratic in the original x,y coordinates and marks the negative witness, rather than treating the coordinate axes as principal axes.')),
chapter('c-twenty-passes-the-tests',1144.28,
 'At c=20, positive determinant and trace confirm two positive eigenvalues',
 'The pivots are 2 and 2, while the eigenvalues are different numbers.',
 '07-positive-tests.svg',7,1268,'Blackboard positive definite example',
 'A(20)=[2 6;6 20] has leading minors 2 and 4, pivots 2 and 2, and trace 22. Its real eigenvalues have positive product and positive sum, so both are positive. Board reference: 21:08.',
 typed('<mi>A</mi><mo>(</mo><mn>20</mn><mo>)</mo>',A20,'A(20)=[2,6;6,20].')+eq('Δ₁=2, &nbsp; Δ₂=40−36=4,<br>d₁=2, &nbsp; d₂=20−18=2,<br>λ₁λ₂=4, &nbsp; λ₁+λ₂=22.')+'''
<p>Real symmetry guarantees real eigenvalues. Their positive product puts them on the same side of zero, and their positive sum rules out both being negative.</p>
<p>The determinant and trace shortcut works for these two real eigenvalues. It does not replace the full positive-definiteness tests in higher dimensions.</p>'''+eq('Added exact roots: λ=11±3√13,<br>approximately 21.8167 and 0.1833.')+note('<strong>Roots added for comparison.</strong> The lecture avoids finding the roots. They are included here to distinguish eigenvalues from pivots: their product is the same, but 2 and 2 are not the eigenvalues.')),
chapter('the-positive-quadratic-is-a-bowl',1271.76,
 'A positive definite quadratic has a unique minimum at the origin',
 'Both the saddle and the bowl have zero first derivatives at zero.',
 '08-bowl-surface.svg',8,1400,'Lecture bowl sketch with computed surface',
 'The plotted bowl is z=2x²+12xy+20y². It is strictly positive away from (0,0), where its value and gradient vanish. The Hessian is 2A(20). Board reference: 23:20.',
 eq('q(x,y)=2x²+12xy+20y²,<br>q(0,0)=0, &nbsp; ∇q(0,0)=0.')+'''
<p>If q(v)>0 for every nonzero v, the origin is its unique global minimum. Every line through the origin rises quadratically, although some directions rise much more slowly than others.</p>
<p>A zero gradient by itself cannot distinguish this bowl from the preceding saddle. Second derivatives reveal the signs of the curvatures in all directions.</p>'''+eq('For symmetric A and q(v)=vᵀAv:<br>∇q(v)=2Av, &nbsp; ∇²q=2A.')+note('<strong>Factor of two made explicit.</strong> The matrix in q=vᵀAv is half the Hessian. The Hessian equals A for the alternative convention q=½vᵀAv. Multiplication by the positive scalar 2 does not change positive definiteness.')),
chapter('the-second-derivative-test-in-many-variables',1500.81,
 'Positive curvature becomes a positive definite Hessian',
 'At an interior stationary point, inspect every direction of the quadratic Taylor term.',
 '09-calculus-translation.svg',9,1604,'Lecture calculus-to-linear-algebra connection',
 'For a twice continuously differentiable function at an interior stationary point v₀, a positive definite Hessian guarantees a strict local minimum. This is a sufficient second-derivative test. Video reference: 26:44.',
 eq('One variable: f′(t₀)=0 and f″(t₀)>0<br>⇒ a strict local minimum.<br>Several variables: ∇f(v₀)=0 and H(v₀) positive definite<br>⇒ a strict local minimum.')+'''
<p>For a C² function near an interior point, Taylor’s formula gives</p>'''+eq('f(v₀+h)=f(v₀)+½hᵀH(v₀)h+o(‖h‖²)<br>when ∇f(v₀)=0.')+'''
<p>A positive definite Hessian makes the quadratic term positive in every nonzero direction and large enough to dominate the higher-order remainder near v₀. This proves a strict local minimum, rather than a claim about all distant points.</p>'''+note('<strong>Sufficient, not necessary.</strong> For a general smooth function, a local minimum need not have a positive definite Hessian. The added example f(x,y)=x⁴+y⁴ has a strict minimum at zero and a zero Hessian there. Positive semidefiniteness is necessary at a C² interior local minimum; a semidefinite Hessian alone makes the second-derivative test inconclusive. For the exact homogeneous quadratic vᵀAv, strict minimality at zero is equivalent to A being positive definite.')),
chapter('complete-the-square',1605.41,
 'Completing the square reveals the threshold c−18',
 'The same formula separates the bowl, flat valley, and saddle.',
 '10-completing-the-square.svg',10,1834,'Blackboard square completion',
 'For every c, 2x²+12xy+cy²=2(x+3y)²+(c−18)y². The remaining coefficient is 2 at c=20, zero at c=18, and −11 at c=7. Board reference: 30:34.',
 eq('2(x+3y)²=2x²+12xy+18y²,<br>q_c(x,y)=2(x+3y)²+(c−18)y².')+'''
<p>The coefficient 3 inside the first square is forced by the cross term: 2·2·3xy=12xy. That square already contributes 18y², leaving c−18 outside the second square.</p>'''+'''<div class="table-scroll"><table class="case-table"><thead><tr><th>c</th><th>Completed form</th><th>Behavior</th></tr></thead><tbody><tr><td>20</td><td>2(x+3y)²+2y²</td><td>Strict bowl; both squares vanish only at zero.</td></tr><tr><td>18</td><td>2(x+3y)²</td><td>Flat minimum along x=−3y.</td></tr><tr><td>7</td><td>2(x+3y)²−11y²</td><td>Indefinite saddle.</td></tr></tbody></table></div>'''+'''
<p>For c=20, saying “a sum of squares” proves nonnegativity immediately. Strict positivity also needs the observation that y=0 and x+3y=0 together force x=y=0.</p>'''),
chapter('level-one-cuts-an-ellipse-or-a-hyperbola',1836.86,
 'The level set q(x,y)=1 is an ellipse for the bowl and a hyperbola for the saddle',
 'Horizontal slices turn quadratic surfaces into conic sections.',
 '11-level-set-comparison.svg',11,1914,'Lecture conic sections with computed contours',
 'The level-one contour of 2x²+12xy+20y² is an ellipse. Replacing 20 by 7 gives a hyperbola. The singular c=18 case gives two parallel lines at level one. Board reference: 31:54.',
 eq('c=20: 2x²+12xy+20y²=1 → ellipse.<br>c=7: 2x²+12xy+7y²=1 → hyperbola.')+'''
<p>A horizontal plane z=1 intersects the upward bowl in a closed curve. Projecting that intersection into the x,y plane gives the same level-one ellipse.</p>
<p>An indefinite quadratic has positive and negative principal curvatures. Its nonzero level sets are hyperbolas in two dimensions.</p>'''+eq('c=18: 2(x+3y)²=1<br>⇒ x+3y=±1/√2.')+note('<strong>Boundary geometry added.</strong> The singular semidefinite case is a flat valley, and its level-one slice consists of two parallel lines. The plotted conics are calculated from the matrices; the coordinate axes are not assumed to be principal axes.')),
chapter('completing-squares-is-elimination',1915.61,
 'The multiplier goes inside the square; the pivots go outside',
 'Symmetric elimination records square completion as A=LDLᵀ.',
 '12-elimination-and-squares.svg',12,2025,'Blackboard elimination connection',
 'For A(20), the elimination multiplier is 3, U=[2 6;0 2], L=[1 0;3 1], and D=diag(2,2). Thus vᵀAv=2(x+3y)²+2y². Board reference: 33:45.',
 typed('<mi>L</mi>',L2,'L=[1,0;3,1].')+typed('<mi>U</mi>',[[2,6],[0,2]],'U=[2,6;0,2].')+typed('<mi>D</mi>',[[2,0],[0,2]],'D=diag(2,2).')+eq('A(20)=LU=LDLᵀ,<br>Lᵀv=(x+3y,y)ᵀ,<br>vᵀAv=(Lᵀv)ᵀD(Lᵀv).')+'''
<p>Subtracting three times row one from row two produces the second pivot 2. The same multiplier appears as the 3 inside x+3y, and the two pivots weight the two squared terms.</p>
<p>Because L is invertible, the new coordinates Lᵀv are zero only when v is zero. Positive diagonal entries in D therefore give strict positivity in every nonzero direction.</p>'''+note('<strong>Symmetric factorization supplied.</strong> The lecture writes A=LU and identifies the pivots and multiplier. Writing U=DLᵀ exposes the full quadratic-form identity. This change of variables is generally a shear, not an orthogonal rotation, so pivots need not be eigenvalues and these square coordinates need not be principal-axis coordinates.')),
chapter('the-two-variable-hessian-test',2117.95,
 'Positive diagonal second derivatives alone are not enough',
 'The cross derivative also enters the determinant test.',
 '13-hessian-test.svg',13,2295,'Blackboard Hessian and mixed derivatives',
 'For a C² function, H=[fxx fxy;fyx fyy] is symmetric. At an interior stationary point, fxx>0 and fxx·fyy−fxy²>0 make H positive definite and imply a strict local minimum. Board reference: 38:15.',
 typed('<mi>H</mi>',[['fₓₓ','fₓᵧ'],['fᵧₓ','fᵧᵧ']],'H=[fxx,fxy;fyx,fyy].')+eq('C² near the point ⇒ fₓᵧ=fᵧₓ,<br>∇f=0, &nbsp; fₓₓ>0, &nbsp; fₓₓfᵧᵧ−fₓᵧ²>0<br>⇒ a strict local minimum.')+'''
<p>All derivatives in the test are evaluated at the stationary point. Continuity of the second partial derivatives ensures equality of the mixed derivatives, giving the real symmetric Hessian needed for these tests.</p>
<p>For the saddle q₇, both pure second derivatives are positive, but the cross derivative makes the determinant negative:</p>'''+typed('<msub><mi>H</mi><mn>7</mn></msub>',[[4,12],[12,14]],'The Hessian H7=2A(7)=[4,12;12,14].')+eq('det H₇=56−144=−88<0.')+'''
<p>For the bowl q₂₀, the Hessian is</p>'''+typed('<msub><mi>H</mi><mn>20</mn></msub>',[[4,12],[12,40]],'The Hessian H20=2A(20)=[4,12;12,40].')+eq('det H₂₀=160−144=16>0, &nbsp; fₓₓ=4>0.')+note('<strong>Nondegenerate test clarified.</strong> Strict positivity of these quantities is sufficient. A zero determinant leaves the general second-derivative test inconclusive; it does not prove that there is no minimum. The explicit Hessians also track the factor 2 between q=vᵀAv and its second derivatives.')),
chapter('three-by-three-minors-and-pivots',2297.11,
 'The tridiagonal example has leading determinants 2, 3, and 4',
 'Their consecutive ratios give the pivots 2, 3/2, and 4/3.',
 '14-tridiagonal-tests.svg',14,2451,'Blackboard three-by-three positivity tests',
 'For T=[2 −1 0;−1 2 −1;0 −1 2], the leading principal minors are 2,3,4. The pivots are 2,3/2,4/3, all positive. Board reference: 40:51.',
 typed('<mi>T</mi>',T,'T=[2,-1,0;-1,2,-1;0,-1,2].')+eq('Δ₀=1, &nbsp; Δ₁=2, &nbsp; Δ₂=3, &nbsp; Δ₃=4,<br>dₖ=Δₖ/Δₖ₋₁,<br>d₁=2, &nbsp; d₂=3/2, &nbsp; d₃=4/3.')+'''
<p>All three leading minors are positive, so T is positive definite. Equivalently, all three pivots are positive. Its negative off-diagonal entries do not contradict positivity of its quadratic form.</p>
<p>The determinant recurrence for these tridiagonal matrices is Δₖ=2Δₖ₋₁−Δₖ₋₂, starting with Δ₀=1 and Δ₁=2. It gives Δₖ=k+1, matching the lecture’s sequence 2,3,4,5,… .</p>'''+note('<strong>Recurrence recalled.</strong> The determinant recurrence connects this example to earlier determinant lectures. Consecutive ratios explain why the determinant sequence and pivot sequence differ.')),
chapter('three-eigenvalues-and-their-directions',2453.57,
 'The eigenvalues are 2−√2, 2, and 2+√2',
 'Trace and determinant are useful checks; exact eigenvectors verify the roots.',
 '15-tridiagonal-eigenpairs.svg',15,2567,'Blackboard eigenvalues with eigenvectors supplied',
 'T has eigenvalues 2−√2,2,2+√2. They sum to 6 and multiply to 4. Added eigenvectors (1,√2,1)ᵀ, (1,0,−1)ᵀ, and (1,−√2,1)ᵀ verify the three values. Board reference: 42:47.',
 math('<msub><mi>λ</mi><mn>1</mn></msub><mo>=</mo><mn>2</mn><mo>−</mo><msqrt><mn>2</mn></msqrt><mo>,</mo><msub><mi>λ</mi><mn>2</mn></msub><mo>=</mo><mn>2</mn><mo>,</mo><msub><mi>λ</mi><mn>3</mn></msub><mo>=</mo><mn>2</mn><mo>+</mo><msqrt><mn>2</mn></msqrt>',
 'The eigenvalues are 2-sqrt2, 2, and 2+sqrt2.')+eq('λ₁+λ₂+λ₃=6=tr T,<br>λ₁λ₂λ₃=2(4−2)=4=det T.')+typed('<msub><mi>v</mi><mn>1</mn></msub>',[[1],['√2'],[1]],'v1=[1;sqrt2;1].')+typed('<msub><mi>v</mi><mn>2</mn></msub>',[[1],[0],[-1]],'v2=[1;0;-1].')+typed('<msub><mi>v</mi><mn>3</mn></msub>',[[1],['−√2'],[1]],'v3=[1;-sqrt2;1].')+'''
<p>Direct multiplication gives Tvᵢ=λᵢvᵢ. The vectors are mutually orthogonal; their lengths are 2, √2, and 2. Thus q₁=v₁/2, q₂=v₂/√2, and q₃=v₃/2 form an orthonormal eigenbasis.</p>'''+note('<strong>Eigenpairs completed.</strong> The lecture recalls the eigenvalues and checks their sum and product. Those checks alone would not prove the three roots; the added eigenvectors verify them individually and prepare the principal-axis description.')),
chapter('three-variable-quadratic-and-squares',2569.81,
 'The three-variable quadratic is a positive sum of weighted squares',
 'The graph lives in four dimensions; its level-one set lives in three.',
 '16-three-variable-squares.svg',16,2780,'Blackboard quadratic with square completion supplied',
 'For T, q(v)=2x₁²+2x₂²+2x₃²−2x₁x₂−2x₂x₃. Square completion gives 2(x₁−x₂/2)²+(3/2)(x₂−2x₃/3)²+(4/3)x₃². Board reference: 46:20.',
 eq('q(v)=vᵀTv<br>=2x₁²+2x₂²+2x₃²−2x₁x₂−2x₂x₃.')+typed('<mi>L</mi>',L3,'L=[1,0,0;-1/2,1,0;0,-2/3,1].')+typed('<mi>D</mi>',D3,'D=diag(2,3/2,4/3).')+eq('T=LDLᵀ,<br>q(v)=2(x₁−x₂/2)²<br>+(3/2)(x₂−2x₃/3)²+(4/3)x₃².')+'''
<p>The squared coordinates vanish together only at v=0 because Lᵀ is invertible. All three weights are positive, proving that this function has a unique global minimum at the origin.</p>
<p>Its graph has three input coordinates and one height coordinate, so it belongs to four-dimensional space. Setting its height equal to one gives the three-dimensional ellipsoid vᵀTv=1.</p>'''+note('<strong>Factorization and three squares completed.</strong> The lecture states that square completion would produce the three pivots as weights. The explicit L,D and squared terms carry out that calculation.')),
chapter('principal-axes-and-ellipsoid-lengths',2786.45,
 'Eigenvectors give the axes, and 1/√λ gives each semiaxis length',
 'Orthogonal diagonalization rotates the ellipsoid into its principal coordinates.',
 '17-principal-axis-ellipsoid.svg',17,3004,'Blackboard principal-axis theorem with lengths clarified',
 'Write T=QΛQᵀ and y=Qᵀv. Then vᵀTv=1 becomes (2−√2)y₁²+2y₂²+(2+√2)y₃²=1. Its semiaxes have lengths 1/√(2−√2),1/√2,1/√(2+√2). Board reference: 50:04.',
 eq('T=QΛQᵀ, &nbsp; y=Qᵀv,<br>vᵀTv=yᵀΛy,<br>λ₁y₁²+λ₂y₂²+λ₃y₃²=1.')+'''
<p>Since Q is orthogonal, this is a rotation or reflection of coordinates, preserving lengths and angles. In y coordinates the cross terms disappear and the axes align with the coordinate directions.</p>'''+eq('Σᵢ yᵢ²/(1/λᵢ)=1,<br>semiaxis aᵢ=1/√λᵢ,<br>full axis length=2/√λᵢ.')+'''
<p>For T the three semiaxis lengths are approximately 1.3066, 0.7071, and 0.5412. The smallest eigenvalue gives the longest axis, because that direction has the least curvature.</p>
<p>If all three eigenvalues are equal, the ellipsoid is a sphere. If exactly two are equal, it has two equal semiaxes and rotational symmetry. Here all three eigenvalues differ, so the three semiaxes have different lengths.</p>'''+note('<strong>Axis lengths clarified.</strong> The recording closes by relating lengths to eigenvalues and briefly says “one over the eigenvalues.” For the level set vᵀTv=1, 1/λᵢ is the squared semiaxis length; the length itself is 1/√λᵢ. The plotted ellipsoid is shown in principal coordinates y=Qᵀv, with each yᵢ corresponding to direction qᵢ in the original coordinates.')+'''
<aside class="takeaway"><span>Four tests, one geometry</span><p>Positive eigenvalues, positive leading minors, positive pivots, and a strictly positive quadratic form describe the same symmetric matrix. Elimination completes squares; orthogonal diagonalization reveals principal axes.</p></aside>'''),
]

def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure']);ref=image_uri(ROOT/f'sources/lecture-27-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The matrix family, quadratic forms, elimination, Hessian connection, and tridiagonal example follow the lecture. Added exact eigenpairs, plotted surfaces and level sets, completed factorizations, calculus qualifications, and axis-length calculations are identified in the study text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-27-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-27-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-27/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-27-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
