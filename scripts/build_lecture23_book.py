#!/usr/bin/env python3
"""Build Lecture 23's differential-equation and matrix-exponential reading edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json,re
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq
from build_lecture18_book import dmat,fraction_matrix

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][22]
FIGURES=ROOT/'book/lecture-23/figures'
A=[[-1,2],[1,-2]]
X0=[[2],[1]]
XM=[[1],[-1]]
S=[[2,1],[1,-1]]
SINUM=[[1,1],[1,-2]]
LAMBDA=[[0,0],[0,-3]]
U0=[[1],[0]]
COUNTER=[[-2,0],[0,1]]
NILPOTENT=[[0,1],[0,0]]

def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def ex(body):return '<msup><mi>e</mi><mrow>'+body+'</mrow></msup>'
EAT=ex('<mi>A</mi><mi>t</mi>')
EM3=ex('<mo>−</mo><mn>3</mn><mi>t</mi>')

CHAPTERS=[
dict(id='a-constant-coefficient-system',start=0,title='A first-order differential system turns into an eigenvalue problem',
 deck='Solve u′ = Au with A = [−1 2; 1 −2] and u(0) = (1,0)ᵀ.',figure='01-initial-system.svg',frame=1,frameTime=159,kind='Blackboard opening example',
 caption='The equations are u₁′ = −u₁+2u₂ and u₂′ = u₁−2u₂. Starting from (1,0)ᵀ, the initial derivative is (−1,1)ᵀ. Board reference: 2:39.',
 notes='''<p>For constant-coefficient differential equations, exponentials play the role that powers played in Lecture 22. Begin with</p>'''+eq('u₁′ = −u₁ + 2u₂,<br>u₂′ = u₁ − 2u₂.')+typed('<mi>A</mi>',A,'A=[-1,2;1,-2].')+typed('<mi>u</mi><mo>(</mo><mn>0</mn><mo>)</mo>',U0,'u(0)=[1;0].')+'''
<p>In vector form, u′(t) = Au(t). Initially u′(0) = (−1,1)ᵀ: the first component decreases while the second increases.</p>
<p>The first algebraic task is to find A’s eigenvalues and eigenvectors. They will determine the exponential factors and their directions.</p>'''),
dict(id='zero-and-minus-three',start=159.51,title='The eigenvalues are 0 and −3',
 deck='Singularity supplies zero; the trace supplies the other root.',figure='02-eigenvalues.svg',frame=2,frameTime=373,kind='Blackboard characteristic calculation',
 caption='The columns of A are dependent, so zero is an eigenvalue. Its trace is −3, giving the second eigenvalue −3. Directly, det(A−λI) = λ²+3λ = λ(λ+3). Board reference: 6:13.',
 notes='''<p>The second column is −2 times the first, so A is singular and λ₁ = 0. The eigenvalues sum to tr A = −3, forcing λ₂ = −3.</p>
<p>The determinant confirms both values:</p>'''+math(dmat([['−1−λ',2],[1,'−2−λ']])+'<mo>=</mo><msup><mi>λ</mi><mn>2</mn></msup><mo>+</mo><mn>3</mn><mi>λ</mi>','det(A-lambda I)=lambda squared plus 3 lambda.')+eq('λ(λ + 3) = 0 ⇒ λ₁ = 0, &nbsp; λ₂ = −3.')+'''
<p>The time factors will be e⁰ᵗ = 1 and e⁻³ᵗ. Thus one contribution is constant while the other decays. The initial condition will determine how much of each is present.</p>'''),
dict(id='two-eigenvector-directions',start=380.65,title='Find the constant and decaying eigendirections',
 deck='Choose x₁ = (2,1)ᵀ for zero and x₂ = (1,−1)ᵀ for −3.',figure='03-eigenvectors.svg',frame=3,frameTime=509,kind='Blackboard nullspace calculations',
 caption='Ax₁ = 0 for x₁=(2,1)ᵀ. To find the −3 eigenvector, use A−(−3)I = A+3I = [2 2; 1 1], whose nullspace contains (1,−1)ᵀ. Board reference: 8:29.',
 notes='''<p>For λ₁ = 0, solve Ax₁ = 0. The equation −v₁ + 2v₂ = 0 allows the choice</p>'''+typed('<msub><mi>x</mi><mn>1</mn></msub>',X0,'x1=[2;1].')+'''
<p>For λ₂ = −3, subtract the eigenvalue from the diagonal by adding 3I:</p>'''+typed('<mi>A</mi><mo>+</mo><mn>3</mn><mi>I</mi>',[[2,2],[1,1]],'A+3I=[2,2;1,1].')+typed('<msub><mi>x</mi><mn>2</mn></msub>',XM,'x2=[1;-1].')+eq('Ax₁ = 0, &nbsp; Ax₂ = −3x₂.')+'''
<p>The two independent directions give a full basis for the solution.</p>
<aside class="reading-note"><strong>Signs kept explicit.</strong> The recording corrects its spoken matrix shift to A+3I and its final eigenvector relation to Ax₂ = −3x₂. The displayed calculation follows those corrected signs.</aside>'''),
dict(id='pure-exponential-solutions',start=512.809,title='An eigenpair gives the solution e^{λt}x',
 deck='Differentiation brings down λ, while multiplication by A gives Ax = λx.',figure='04-pure-exponentials.svg',frame=4,frameTime=724,kind='Blackboard exponential ansatz and check',
 caption='If Ax = λx, then u(t)=e^{λt}x satisfies u′=Au. With an eigenvector basis, the general solution is Σᵢcᵢe^{λᵢt}xᵢ, parallel to Σᵢcᵢλᵢᵏxᵢ for difference equations. Board reference: 12:04.',
 notes='''<p>Try an exponential along an eigenvector:</p>'''+math('<mi>u</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>=</mo>'+ex('<mi>λ</mi><mi>t</mi>')+'<mi>x</mi>','u(t)=e^(lambda t) x.')+eq('u′(t) = λe^{λt}x,<br>Au(t) = e^{λt}Ax = λe^{λt}x.')+'''
<p>The two sides agree exactly because Ax = λx. Linear combinations are solutions too, so for our two eigenvectors,</p>'''+math('<mi>u</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>=</mo><msub><mi>c</mi><mn>1</mn></msub>'+mat(X0)+'<mo>+</mo><msub><mi>c</mi><mn>2</mn></msub>'+EM3+mat(XM),'u(t)=c1[2;1]+c2 e^(-3t)[1;-1].')+'''
<p>This matches the previous lecture’s construction: the factors λᵢᵏ in a step-by-step system become e^{λᵢt} in continuous time.</p>
<aside class="reading-note"><strong>Basis assumption.</strong> This sum gives the general solution when the eigenvectors form a basis. The matrix exponential defined later works even when that basis is missing.</aside>'''),
dict(id='fit-the-initial-condition',start=728.75,title='The initial vector gives c₁ = c₂ = 1/3',
 deck='At t = 0, both scalar exponential factors equal one.',figure='05-initial-coefficients.svg',frame=5,frameTime=920,kind='Blackboard coefficient solution',
 caption='c₁(2,1)ᵀ+c₂(1,−1)ᵀ=(1,0)ᵀ gives 2c₁+c₂=1 and c₁−c₂=0. Thus both coefficients are 1/3. Board reference: 15:20.',
 notes='''<p>Set t = 0 in the general solution:</p>'''+math('<msub><mi>c</mi><mn>1</mn></msub>'+mat(X0)+'<mo>+</mo><msub><mi>c</mi><mn>2</mn></msub>'+mat(XM)+'<mo>=</mo>'+mat(U0),'c1[2;1]+c2[1;-1]=[1;0].')+eq('2c₁ + c₂ = 1, &nbsp; c₁ − c₂ = 0,<br>c₁ = c₂ = 1/3.')+math('<mi>u</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+mat(X0)+'<mo>+</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+EM3+mat(XM),'u(t)=one third [2;1]+one third e^(-3t)[1;-1].')+'''
<p>In component form,</p>'''+eq('u₁(t) = (2 + e⁻³ᵗ)/3,<br>u₂(t) = (1 − e⁻³ᵗ)/3.')+'''
<p>These values start at (1,0), and differentiation checks u′ = Au at every time.</p>'''),
dict(id='approaching-the-steady-state',start=924.45,title='The solution approaches (2/3,1/3)ᵀ',
 deck='The decaying contribution disappears and the zero-eigenvalue contribution remains.',figure='06-solution-flow.svg',frame=6,frameTime=956,kind='Lecture solution evaluated as a component chart',
 caption='u(t) = (2/3,1/3)ᵀ + e⁻³ᵗ(1/3,−1/3)ᵀ approaches the first vector. The chart evaluates the lecture’s exact solution; its time range is editorial. Board reference: 15:56.',
 notes='''<p>As t increases, e⁻³ᵗ tends to zero. Therefore</p>'''+math('<mi>u</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>→</mo>'+fraction_matrix([[F(2,3)],[F(1,3)]]),'u(t) approaches [2/3;1/3].')+'''
<p>The limiting vector is a steady state because A(2/3,1/3)ᵀ = 0. The solution starts at one point and moves toward this equilibrium along the decaying eigenvector direction.</p>
<p>There is also a conserved quantity:</p>'''+eq('(u₁ + u₂)′ = (−u₁ + 2u₂) + (u₁ − 2u₂) = 0.')+'''
<p>The total u₁ + u₂ stays equal to its initial value 1, explaining why the limiting components still add to 1.</p>
<aside class="reading-note"><strong>Chart and conservation check added.</strong> The limit follows the lecture’s solution. Plotting the components and writing out the conserved total make its flow interpretation explicit.</aside>'''),
dict(id='decay-requires-negative-real-parts',start=1010.17,title='Decay to zero requires negative real parts of every eigenvalue',
 deck='For λ = α+iβ, |e^{λt}| = e^{αt}.',figure='07-continuous-time-decay.svg',frame=7,frameTime=1170,kind='Blackboard complex stability calculation',
 caption='For λ=−3+6i, e^{λt}=e⁻³ᵗ(cos 6t+i sin 6t), whose magnitude is e⁻³ᵗ. The imaginary part oscillates; the real part determines growth or decay. Board reference: 19:30.',
 notes='''<p>The lecture calls the system stable here when every solution approaches zero, regardless of its initial vector. This is asymptotic decay.</p>'''+eq('e^{(α+iβ)t} = e^{αt}(cos βt + i sin βt),<br>|e^{(α+iβ)t}| = e^{αt}.')+'''
<p>For the example λ = −3 + 6i, the factor e^{6it} has magnitude one and the envelope is e⁻³ᵗ. The real part −3 causes decay; the imaginary part produces oscillation.</p>'''+eq('e^{At} → 0 ⇔ Re λᵢ &lt; 0 for all eigenvalues.')+'''
<aside class="reading-note"><strong>Scope.</strong> A full eigenvector basis proves this immediately by separating exponential factors. The strict criterion holds for every finite constant matrix, including defective matrices; the later power-series definition supplies the exponential in all cases. This criterion concerns every initial condition, rather than one specially chosen solution.</aside>'''),
dict(id='steady-states-and-growing-components',start=1173.23,title='Zero eigenvalues can preserve a steady part; positive real parts permit growth',
 deck='Which components appear still depends on the initial vector.',figure='08-steady-or-growing.svg',frame=8,frameTime=1305,kind='Blackboard qualitative cases with added qualification',
 caption='In the diagonalizable case, zero eigenvalues give constant contributions and strictly negative real parts give decaying ones. Replacing A by −A changes the −3 eigenvalue to +3. The zero-only defective example is added. Video reference: 21:45.',
 notes='''<p>With an eigenvector basis, zero eigenvalues contribute constants. If every other eigenvalue has strictly negative real part, each solution approaches its component in N(A).</p>
<p>Replacing A by −A preserves its eigenvectors and reverses its eigenvalues. Our values 0 and −3 become 0 and +3, so the original initial vector now has a growing e³ᵗ component.</p>
<p>A positive real part means growing solutions exist. An initial vector with no component in those directions may still remain constant or decay.</p>
<aside class="reading-note"><strong>Zero-eigenvalue qualification.</strong> Without diagonalizability, a zero eigenvalue alone need not produce convergence. For the added example</aside>'''+typed('<mi>N</mi>',NILPOTENT,'N=[0,1;0,0].')+'''
<p>both eigenvalues are zero, but u(t) = (t,1)ᵀ solves u′ = Nu and grows. For convergence of every solution to a steady state, the zero eigenvalues must have full eigenspace dimension, with all other eigenvalues in the strict left half-plane. The example makes explicit the eigenvector hypothesis behind the lecture’s steady-state discussion.</p>'''),
dict(id='the-two-by-two-stability-test',start=1311.09,title='For a real two-by-two matrix, stability means tr A < 0 and det A > 0',
 deck='A negative trace alone does not rule out a positive eigenvalue.',figure='09-trace-determinant-test.svg',frame=9,frameTime=1589,kind='Blackboard trace and determinant criterion',
 caption='Both eigenvalue real parts are negative exactly when tr A < 0 and det A > 0. The lecture’s counterexample diag(−2,1) has negative trace but a growing positive eigenvalue. Board reference: 26:29.',
 notes='''<p>For a real two-by-two matrix, the characteristic polynomial is λ² − (tr A)λ + det A. Both eigenvalues have negative real part exactly when</p>'''+eq('tr A &lt; 0 and det A &gt; 0.')+'''
<p>For real roots, a positive product and negative sum force both to be negative. For a conjugate pair α ± iβ, their sum is 2α and their product is α² + β²; the conditions are precisely α &lt; 0.</p>
<p>Negative trace alone is insufficient:</p>'''+typed('<mi>B</mi>',COUNTER,'B=diag(-2,1).')+eq('tr B = −1, &nbsp; det B = −2.')+'''
<p>Its eigenvalues are −2 and +1, so any nonzero second component grows like eᵗ. Our original matrix has trace −3 but determinant 0; it approaches a steady state rather than sending every initial vector to zero.</p>
<aside class="reading-note"><strong>Sufficiency spelled out.</strong> The lecture gives the conditions and notes the conjugate-pair case. The two root cases above explain why the conditions are also sufficient for this real two-by-two problem.</aside>'''),
dict(id='coefficients-are-eigenvector-coordinates',start=1593.75,title='The coefficient calculation is Sc = u(0)',
 deck='The initial eigenvector coordinates are c = S⁻¹u(0).',figure='10-initial-coordinates.svg',frame=10,frameTime=1749,kind='Blackboard matrix form of the initial condition',
 caption='For the example, S=[2 1; 1 −1] and S⁻¹=(1/3)[1 1; 1 −2]. Multiplying u(0)=(1,0)ᵀ gives c=(1/3,1/3)ᵀ. Board reference: 29:09.',
 notes='''<p>The two initial equations were the matrix equation</p>'''+math(mat(S)+mat([['c₁'],['c₂']])+'<mo>=</mo>'+mat(U0),'S[c1;c2]=[1;0], with S=[2,1;1,-1].')+eq('Sc = u(0), &nbsp; c = S⁻¹u(0).')+'''
<p>Here the inverse and the resulting coordinates are</p>'''+math('<msup><mi>S</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+mat(SINUM),'S inverse is one third of [1,1;1,-2].')+math('<mi>c</mi><mo>=</mo>'+fraction_matrix([[F(1,3)],[F(1,3)]]),'c=[1/3;1/3].')+'''
<p>Once the coefficients are correct at t = 0, each pure exponential evolves independently with that fixed coefficient.</p>
<aside class="reading-note"><strong>Inverse evaluated.</strong> The recording identifies S and Sc = u(0). The displayed inverse evaluates this coordinate change explicitly.</aside>'''),
dict(id='uncouple-with-u-equals-sv',start=1751.34,title='Set u = Sv to uncouple the differential equations',
 deck='The new coordinates satisfy v′ = Λv.',figure='11-decoupled-system.svg',frame=11,frameTime=2006,kind='Blackboard change of variables',
 caption='For constant S, u′=Sv′ and Au=ASv. Thus v′=S⁻¹ASv=Λv, with independent scalar equations vᵢ′=λᵢvᵢ. Board reference: 33:26.',
 notes='''<p>Assume A has a full eigenvector basis and write u = Sv. Because S is constant in time,</p>'''+eq('Sv′ = ASv,<br>v′ = S⁻¹ASv = Λv.')+'''
<p>The new equations are uncoupled: vᵢ′ = λᵢvᵢ. Solve each one as vᵢ(t) = e^{λᵢt}vᵢ(0), then convert back:</p>'''+math('<mi>u</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>=</mo><mi>S</mi>'+ex('<mi>Λ</mi><mi>t</mi>')+'<msup><mi>S</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mi>u</mi><mo>(</mo><mn>0</mn><mo>)</mo>','u(t)=S e^(Lambda t) S inverse u(0).')+'''
<p>This motivates the matrix exponential e^{At}. The remaining task is to define it without first requiring diagonalization.</p>'''),
dict(id='define-the-matrix-exponential-by-a-series',start=2018.39,title='The exponential power series defines e^{At} for every square A',
 deck='Replace scalar powers by matrix powers and the constant 1 by I.',figure='12-exponential-series.svg',frame=12,frameTime=2135,kind='Blackboard power-series definition',
 caption='e^{At} = I+At+(At)²/2!+(At)³/3!+···. The factorial denominators make the series converge for every finite matrix A and finite t, including defective matrices. Board reference: 35:35.',
 notes='''<p>Use the scalar exponential series as the definition:</p>'''+math(EAT+'<mo>=</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>0</mn></mrow><mi>∞</mi></munderover><mfrac><msup><mrow><mo>(</mo><mi>A</mi><mi>t</mi><mo>)</mo></mrow><mi>k</mi></msup><mrow><mi>k</mi><mo>!</mo></mrow></mfrac>','e^(At)=sum from k=0 to infinity of (At)^k/k!.')+eq('e^{At} = I + At + A²t²/2! + A³t³/3! + ···.')+'''
<p>The initial term is I. This is a series of matrix powers, not the scalar exponential applied separately to each entry.</p>
<p>It converges absolutely for every finite t. In a submultiplicative matrix norm, the norm of the kth term is at most ‖A‖ᵏ|t|ᵏ/k!, and that scalar series converges.</p>
<p>Differentiating term by term gives E′(t) = AE(t), while E(0) = I. Consequently u(t) = e^{At}u(0) solves the initial-value problem for every square A.</p>
<aside class="reading-note"><strong>Convergence and solution check added.</strong> The lecture emphasizes that the series always converges. The norm comparison and differentiation state the justification and verify the initial condition explicitly. Diagonalizability is not required for this definition.</aside>'''),
dict(id='the-geometric-series-has-a-restriction',start=2138.68,title='The geometric matrix series needs every eigenvalue magnitude below one',
 deck='Without factorials, I+At+(At)²+··· equals (I−At)⁻¹ only in its convergence region.',figure='13-geometric-versus-exponential.svg',frame=13,frameTime=2318,kind='Blackboard geometric-series comparison',
 caption='The Neumann series Σₖ(At)ᵏ converges precisely when every eigenvalue of At has modulus less than 1. The exponential series has no such size restriction. Board reference: 38:38.',
 notes='''<p>The lecture compares the exponential with the geometric series:</p>'''+eq('(I − At)⁻¹ = I + At + (At)² + ···,<br>provided all eigenvalues μ of At satisfy |μ| &lt; 1.')+'''
<p>The absolute value is essential: “below one” here concerns magnitude, including negative and complex eigenvalues. Without the factorial denominators, large powers need not shrink.</p>
<p>The restriction concerns the series, not merely the existence of the inverse. For example, At = 2I gives I−At = −I, which is invertible, but the geometric series diverges.</p>
<p>For our opening matrix, the eigenvalues of At are 0 and −3t, so this series converges exactly when 3|t| &lt; 1. Its matrix exponential remains defined for every finite t.</p>
<aside class="reading-note"><strong>Convergence clarified.</strong> The recording describes the eigenvalues as “smaller than one.” Modulus, rather than signed size, is used here. The invertible −I example is an editorial illustration of why invertibility alone does not guarantee series convergence.</aside>'''),
dict(id='diagonalization-inside-the-series',start=2322.97,title='Substitute A = SΛS⁻¹ into every power-series term',
 deck='The same cancellation as matrix powers gives e^{At} = Se^{Λt}S⁻¹.',figure='14-series-diagonalization.svg',frame=14,frameTime=2617,kind='Blackboard factorization of the exponential series',
 caption='Aᵏ = SΛᵏS⁻¹ lets S and S⁻¹ factor out of the convergent series. The constant term I is SS⁻¹, so all terms have the same outside factors. Board reference: 43:37.',
 notes='''<p>If A is diagonalizable, replace each power by Aᵏ = SΛᵏS⁻¹. Write the constant term as I = SIS⁻¹ too. Then</p>'''+eq('e^{At} = S[I + Λt + Λ²t²/2! + ···]S⁻¹')+math(EAT+'<mo>=</mo><mi>S</mi>'+ex('<mi>Λ</mi><mi>t</mi>')+'<msup><mi>S</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup>','e^(At)=S e^(Lambda t) S inverse.')+'''
<p>The middle series is exactly the exponential of Λt. This derives the diagonalization formula from the general definition.</p>
<p>The distinction remains important: the series defines e^{At} for every square A, while this factorization needs an invertible eigenvector matrix S.</p>'''),
dict(id='the-diagonal-exponential-and-the-example',start=2620.97,title='Exponentiate the diagonal entries, then reconstruct the solution matrix',
 deck='For the opening example, e^{Λt} = diag(1,e⁻³ᵗ).',figure='15-explicit-exponential.svg',frame=15,frameTime=2779,kind='Blackboard diagonal exponential with explicit matrix added',
 caption='For Λ = diag(λᵢ), e^{Λt} = diag(e^{λᵢt}). In our example, writing z=e⁻³ᵗ gives e^{At}=(1/3)[2+z 2−2z; 1−z 1+2z]. The full two-by-two product is editorial. Board reference: 46:19.',
 notes='''<p>For a diagonal Λ, every power is diagonal, so each diagonal position sums the ordinary scalar exponential:</p>'''+math(ex('<mi>Λ</mi><mi>t</mi>')+'<mo>=</mo><mi>diag</mi><mo>(</mo>'+ex('<msub><mi>λ</mi><mn>1</mn></msub><mi>t</mi>')+'<mo>,</mo><mo>…</mo><mo>,</mo>'+ex('<msub><mi>λ</mi><mi>n</mi></msub><mi>t</mi>')+'<mo>)</mo>','e^(Lambda t) is diagonal with entries e^(lambda_i t).')+'''
<p>Off-diagonal entries stay zero. This is not entrywise exponentiation, which would incorrectly turn off-diagonal zeros into ones.</p>
<p>For the example with eigenvalues 0 and −3, let z = e⁻³ᵗ. Multiplying Se^{Λt}S⁻¹ gives</p>'''+math(EAT+'<mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+mat([['2+z','2−2z'],['1−z','1+2z']]),'e^(At)=one third [2+z,2-2z;1-z,1+2z], with z=e^(-3t).')+'''
<p>At t = 0, z = 1 and this is I. Multiplying the matrix by u(0) = (1,0)ᵀ selects its first column and reproduces the solution already found. As z → 0, every initial vector approaches the corresponding steady part.</p>
<aside class="reading-note"><strong>Matrix product completed.</strong> The lecture gives the general factorization and diagonal exponential. The explicit two-by-two result evaluates that formula for its opening example.</aside>'''),
dict(id='two-different-stability-regions',start=2781.42,title='Continuous-time decay uses a half-plane; discrete-time decay uses a disk',
 deck='Re λ < 0 controls e^{At}; |λ| < 1 controls Aᵏ.',figure='16-stability-regions.svg',frame=16,frameTime=2850,kind='Blackboard complex-plane comparison',
 caption='All eigenvalues must lie in the strict left half-plane for e^{At}→0, and in the open unit disk for Aᵏ→0. Boundary points are excluded from both strict decay conditions. Board reference: 47:30.',
 notes='''<p>On the complex eigenvalue plane, the two evolution problems have different decay regions:</p>'''+eq('u′ = Au: &nbsp; Re λᵢ &lt; 0 for every i,<br>uₖ₊₁ = Auₖ: &nbsp; |λᵢ| &lt; 1 for every i.')+'''
<p>A scalar λ = −2 is in the continuous-time decay region because e⁻²ᵗ → 0, but its discrete powers (−2)ᵏ grow. A scalar λ = 1/2 does the reverse: its powers decay while e^{t/2} grows.</p>
<p>The imaginary axis and unit circle are boundary cases, not part of the strict decay regions. Purely imaginary exponential factors have constant magnitude; defective boundary cases can also produce polynomial growth.</p>
<aside class="reading-note"><strong>Boundary and scalar checks added.</strong> These examples make the lecture’s two drawn regions and their strict inequalities explicit.</aside>'''),
dict(id='reduce-a-second-order-equation',start=2851.79,title='A second-order scalar equation becomes a two-by-two first-order system',
 deck='For y″+by′+ky=0, choose u=(y′,y)ᵀ.',figure='17-second-order-system.svg',frame=17,frameTime=2999,kind='Blackboard second-order conversion',
 caption='With u=(y′,y)ᵀ, u′=[−b −k; 1 0]u. The first row is y″=−by′−ky; the second is the identity y′=y′. The characteristic polynomial is λ²+bλ+k. Board reference: 49:59.',
 notes='''<p>Start with</p>'''+eq('y″ + by′ + ky = 0.')+'''
<p>Define the state in the order used by the lecture:</p>'''+math('<mi>u</mi><mo>=</mo>'+mat([['y′'],['y']])+'<mo>,</mo><mspace width="1em"/><mi>u</mi><mo>′</mo><mo>=</mo>'+mat([['y″'],['y′']]),'u=[y prime;y], so u prime=[y double prime;y prime].')+math('<mi>u</mi><mo>′</mo><mo>=</mo>'+mat([['−b','−k'],[1,0]])+'<mi>u</mi>','u prime=[-b,-k;1,0]u.')+'''
<p>The first row encodes the differential equation; the second simply carries y′ forward as the derivative of y. The eigenvalue equation becomes</p>'''+eq('det(A − λI) = λ² + bλ + k = 0.')+'''
<p>For real b and k, the two-by-two criterion gives asymptotic decay exactly when b &gt; 0 and k &gt; 0. The same construction extends a scalar nth-order equation to an n-dimensional first-order system, using its coefficients in the top row and ones on the subdiagonal.</p>
<aside class="reading-note"><strong>Signs and consequence clarified.</strong> Starting from the written equation with +by′+ky requires −b and −k in the matrix. The characteristic polynomial and b,k stability conditions complete the connection to the earlier trace–determinant test.</aside>
<aside class="takeaway"><span>One algebraic framework</span><p>Eigenvectors separate exponential solutions, initial coordinates choose their coefficients, and the power series defines e^{At} even when diagonalization is unavailable.</p></aside>'''),
]

def prose_math(value):
    return re.sub(r'e\^\{([^{}]+)\}', r'e<sup>\1</sup>', value)

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-23-frames/frame-{ch["frame"]:02}.png')
    caption = prose_math(ch['caption'])
    alt = re.sub(r'e\^\{([^{}]+)\}', r'exp(\1)', ch['caption'])
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(alt, quote=True)}"><figcaption>{caption}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The worked differential system, eigenpairs, initial coefficients, stability criteria, and exponential series follow the lecture. The component chart, explicit exponential matrix, convergence justifications, and boundary qualifications are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{prose_math(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{prose_math(ch['title'])}</h2><p class="deck">{prose_math(ch['deck'])}</p></header><div class="study-text">{prose_math(ch['notes'])}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-23-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-23-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-23/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-23-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
