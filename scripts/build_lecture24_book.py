#!/usr/bin/env python3
"""Build Lecture 24's Markov-matrix and Fourier-series reading edition."""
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
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][23]
FIGURES=ROOT/'book/lecture-24/figures'
A=[[F('0.1'),F('0.01'),F('0.3')],[F('0.2'),F('0.99'),F('0.3')],[F('0.7'),0,F('0.4')]]
B=[[F('0.9'),F('0.2')],[F('0.1'),F('0.8')]]
X=[[2],[1]]
Y=[[-1],[1]]
U0=[[0],[1000]]
S=[[2,-1],[1,1]]
SINUM=[[1,1],[-1,2]]
SWAP=[[0,1],[1,0]]
Q=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
def typed(label,rows,alt):return math(label+'<mo>=</mo>'+fraction_matrix(rows),alt)
def integral(body):return '<msubsup><mo>∫</mo><mn>0</mn><mrow><mn>2</mn><mi>π</mi></mrow></msubsup>'+body+'<mi>d</mi><mi>x</mi>'
def note(s):return '<aside class="reading-note">'+s+'</aside>'
def chapter(id,start,title,deck,figure,frame,frameTime,kind,caption,notes):return dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=frame,frameTime=frameTime,kind=kind,caption=caption,notes=notes)
CHAPTERS=[
chapter('nonnegative-columns-sum-to-one',0,'A Markov matrix has nonnegative entries and columns that sum to one',
 'Use column vectors: entry aᵢⱼ is the fraction moving from state j to state i.',
 '01-markov-definition.svg',1,151,'Blackboard definition',
 'The invented three-state matrix has columns (0.1,0.2,0.7)ᵀ, (0.01,0.99,0)ᵀ, and (0.3,0.3,0.4)ᵀ. Every entry is nonnegative and every column sums to one. Board reference: 2:31.',
 '<p>The lecture uses the column-stochastic convention. The two defining properties are</p>'+eq('aᵢⱼ ≥ 0, &nbsp; Σᵢ aᵢⱼ = 1 for each column j.')+typed('<mi>A</mi>',A,'A=[1/10,1/100,3/10;1/5,99/100,3/10;7/10,0,2/5].')+'''
<p>Each column describes what happens to one starting state. Its entries distribute that state’s population or probability among the possible destinations, accounting for all of it.</p>
<p>For a column vector uₖ, one step is uₖ₊₁ = Auₖ. The matrix stays fixed at every step; this is the time-homogeneous model used throughout the example.</p>'''),
chapter('powers-preserve-probabilities',170.78,'Powers stay Markov, and λ = 1 gives a discrete steady state',
 'The total is conserved; every eigenvalue has modulus at most one.',
 '02-powers-and-spectrum.svg',2,314,'Blackboard spectral properties with proof added',
 'In discrete time, Ax=x means Aᵏx=x: the steady eigenvalue is 1. In continuous time u′=Au, a steady state instead uses Ax=0. Eigenvalues of a Markov matrix satisfy |λ|≤1. Board reference: 5:14.',
 '''<p>Let 𝟙 denote the column of ones. Column sums give 𝟙ᵀA = 𝟙ᵀ. Consequently</p>'''+eq('𝟙ᵀAu = 𝟙ᵀu, &nbsp; 𝟙ᵀAᵏ = 𝟙ᵀ.')+'''
<p>Products of nonnegative matrices remain nonnegative, so Aᵏ is again Markov. Nonnegative population vectors remain nonnegative and keep the same total.</p>
<p>The steady-state eigenvalue is 1 because 1ᵏ stays equal to one. This differs from the zero eigenvalue that gave a constant exponential in Lecture 23.</p>'''+eq('Ax = x ⇒ Aᵏx = x, &nbsp; |λ| ≤ 1 for every eigenvalue.')+note('''<strong>Eigenvalue bound proved.</strong> The induced column-sum norm is ‖A‖₁ = 1. For a nonzero complex eigenvector, |λ|‖x‖₁ = ‖Ax‖₁ ≤ ‖x‖₁, so |λ|≤1. The nonnegativity assumption is essential to this norm argument. The lecture allows exceptional eigenvalues on the unit circle.''')),
chapter('when-the-transient-disappears',332.6,'The steady contribution remains when all other modes decay',
 'An eigenvector expansion separates the fixed part from the transient part.',
 '03-steady-and-transient.svg',3,486,'Blackboard eigenvector expansion with hypotheses clarified',
 'With a complete eigenvector basis, uₖ=Σᵢcᵢλᵢᵏxᵢ. If λ₁=1 and every other |λᵢ|<1, then uₖ→c₁x₁. General Markov matrices can have more than one steady state or fail to converge. Board reference: 8:06.',
 eq('uₖ = c₁1ᵏx₁ + c₂λ₂ᵏx₂ + ··· + cₙλₙᵏxₙ.')+'''
<p>As Strang emphasizes, this expansion requires a full eigenvector basis. If λ₁=1 and every other eigenvalue has modulus strictly below one, the transient terms tend to zero and only c₁x₁ remains.</p>
<p>A Markov matrix always has a stationary probability vector: a nonnegative x with Ax=x and 𝟙ᵀx=1. It need not be strictly positive or unique.</p>'''+note('''<strong>Convergence conditions added.</strong> A sufficient condition for a unique positive stationary distribution and convergence from every probability vector is that some power Aᵐ has all entries strictly positive. This condition does not require diagonalizability. It is stronger than the two defining Markov properties.''')+typed('<mi>P</mi>',SWAP,'P=[0,1;1,0].')+'''
<p>The added swap example is Markov but has eigenvalues 1 and −1: Pᵏ(1,0)ᵀ alternates forever. The identity matrix is also Markov, but every probability vector is stationary. These illustrate the lecture’s exceptional cases.</p>'''),
chapter('the-left-nullspace-proves-one',548.47,'The rows of A−I add to zero, so 1 is an eigenvalue',
 'Column sums reveal a left null vector; singularity supplies a right null vector.',
 '04-left-nullspace.svg',4,856,'Blackboard singularity argument',
 'Subtracting I makes every column sum zero. Therefore 𝟙ᵀ(A−I)=0: the sum of the rows is zero, so A−I is singular. Board reference: 14:16.',
 typed('<mi>A</mi><mo>−</mo><mi>I</mi>',[[A[i][j]-(i==j) for j in range(3)] for i in range(3)],'A-I=[-9/10,1/100,3/10;1/5,-1/100,3/10;7/10,0,-3/5].')+eq('𝟙ᵀ(A − I) = 0, &nbsp; 𝟙 = (1,1,1)ᵀ.')+'''
<p>The entries in each column now sum to zero. Equivalently, adding all the rows gives the zero row. This is a nontrivial row dependence, proving that A−I is singular without calculating a determinant.</p>
<p>Because A−I is square and singular, its right nullspace also contains a nonzero vector x. Then (A−I)x=0, or Ax=x, which proves λ=1 is an eigenvalue.</p>'''+note('''<strong>Two nullspaces kept distinct.</strong> The ones vector is immediately visible in N((A−I)ᵀ). The stationary vector belongs to N(A−I), and generally is a different vector. References in the spoken discussion to the nullspace of “A” at this point concern the shifted matrix A−I.''')),
chapter('transpose-preserves-eigenvalues',992.56,'A and Aᵀ share eigenvalues, usually with different eigenvectors',
 'Transposing the characteristic determinant leaves it unchanged.',
 '05-transpose-eigenvalues.svg',5,1159,'Blackboard transpose argument',
 'det(A−λI)=det((A−λI)ᵀ)=det(Aᵀ−λI). Thus A and Aᵀ have the same characteristic polynomial, including multiplicities. Board reference: 19:19.',
 eq('det(A − λI) = det((A − λI)ᵀ)<br>= det(Aᵀ − λI).')+'''
<p>The roots of the two characteristic polynomials are identical. For a Markov matrix, Aᵀ𝟙=𝟙 immediately identifies an eigenpair of Aᵀ, so A also has eigenvalue 1.</p>
<p>This does not transfer the same eigenvector to A. The right eigenvector x solves Ax=x and describes a stationary population, while the left eigenvector 𝟙 records conservation of the total.</p>'''+eq('Left: 𝟙ᵀA = 𝟙ᵀ. &nbsp; Right: Ax = x.')+note('<strong>Multiplicity stated explicitly.</strong> Equality of characteristic polynomials gives the same roots with algebraic multiplicity. It does not assert that the matrices have the same eigenspaces.')),
chapter('normalize-the-three-state-equilibrium',1162.46,'The three-state stationary vector is proportional to (0.6,33,0.7)ᵀ',
 'Solve (A−I)x=0, then normalize the entries to sum to one.',
 '06-three-state-stationary.svg',6,1252,'Blackboard stationary vector with normalization added',
 'The last row gives 0.7x₁−0.6x₃=0. Choosing x₁=0.6 and x₃=0.7 makes the first row require x₂=33. The normalized vector is (6,330,7)ᵀ/343. Board reference: 20:52.',
 eq('0.7x₁ − 0.6x₃ = 0,<br>−0.9x₁ + 0.01x₂ + 0.3x₃ = 0.')+'''
<p>Choose x₁=0.6 and x₃=0.7 to satisfy the last row. The first row becomes −0.54+0.01x₂+0.21=0, so x₂=33. The middle row then vanishes as well.</p>'''+typed('<mi>x</mi>',[[F('0.6')],[33],[F('0.7')]],'x=[3/5;33;7/10].')+typed('<mi>π</mi>',[[F(6,343)],[F(330,343)],[F(7,343)]],'pi=[6/343;330/343;7/343].')+'''
<p>The entries of x sum to 34.3; dividing by that total gives the stationary probability vector π. For a population total M, the stationary population is Mπ.</p>'''+note('''<strong>Calculation and conditions completed.</strong> The lecture corrects its trial value to 33. Normalization is added here. Although A contains a zero, A² has every entry positive, so this particular matrix has a unique positive stationary distribution and its powers converge to π𝟙ᵀ.''')),
chapter('migration-columns-mean-origins',1253.42,'A two-state migration model gives A = [0.9 0.2; 0.1 0.8]',
 'Columns identify origins; rows identify destinations.',
 '07-migration-model.svg',7,1524,'Blackboard California–Massachusetts example',
 'Each year, 90% of California’s population stays and 10% moves to Massachusetts; 80% of Massachusetts’s population stays and 20% moves to California. Board reference: 25:24.',
 typed('<mi>A</mi>',B,'A=[9/10,1/5;1/10,4/5], with state order California, Massachusetts.')+eq('uₖ = (Cₖ,Mₖ)ᵀ,<br>Cₖ₊₁ = 0.9Cₖ + 0.2Mₖ,<br>Mₖ₊₁ = 0.1Cₖ + 0.8Mₖ.')+'''
<p>The first column accounts for everyone initially in California, and the second for everyone initially in Massachusetts. Nonnegative fractions describe staying or moving; each column sums to one because nobody is gained or lost.</p>
<p>This is an illustrative closed-population model with unchanged annual fractions. It is not a demographic forecast. Its mathematical question is how a conserved total is redistributed over repeated steps.</p>'''),
chapter('a-thousand-people-remain-a-thousand',1528.4,'Starting from (0,1000)ᵀ, the first step is (200,800)ᵀ',
 'The first few multiplications show the redistribution while the total stays fixed.',
 '08-first-steps.svg',8,1690,'Blackboard initial step with second step added',
 'u₀=(0,1000)ᵀ and u₁=(200,800)ᵀ. The added next multiplication gives u₂=(340,660)ᵀ: 20 people move back to Massachusetts and 160 move to California. Board reference: 28:10.',
 typed('<msub><mi>u</mi><mn>0</mn></msub>',U0,'u0=[0;1000].')+typed('<msub><mi>u</mi><mn>1</mn></msub>',[[200],[800]],'u1=[200;800].')+'''
<p>Multiplying by the initial vector takes 1000 times the second column. Thus 200 people are in California and 800 in Massachusetts after one step.</p>'''+eq('C₂ = 0.9(200)+0.2(800) = 340,<br>M₂ = 0.1(200)+0.8(800) = 660.')+'''
<p>At every step, Cₖ+Mₖ=1000. A finite-time answer such as u₁₀₀ can be obtained by many multiplications, but eigenvectors will give one formula for every k.</p>'''+note('<strong>Second step evaluated.</strong> The recording describes the return flow of 20 people and the continuing redistribution; the explicit (340,660)ᵀ calculation completes that step.')),
chapter('migration-eigenpairs',1712.23,'The migration eigenvalues are 1 and 0.7',
 'The corresponding directions are x₁=(2,1)ᵀ and x₂=(−1,1)ᵀ.',
 '09-migration-eigenpairs.svg',9,1885,'Blackboard eigenvalue and eigenvector calculations',
 'Column sums give λ₁=1; trace 1.7 gives λ₂=0.7. Solving the two shifted nullspaces gives (2,1)ᵀ and (−1,1)ᵀ. The stationary population is (2000/3,1000/3)ᵀ. Board reference: 31:25.',
 eq('tr A = 1.7, &nbsp; det A = 0.7,<br>λ₁ = 1, &nbsp; λ₂ = 0.7.')+typed('<mi>A</mi><mo>−</mo><mi>I</mi>',[[F('-0.1'),F('0.2')],[F('0.1'),F('-0.2')]],'A-I=[-1/10,1/5;1/10,-1/5].')+typed('<msub><mi>x</mi><mn>1</mn></msub>',X,'x1=[2;1].')+typed('<mi>A</mi><mo>−</mo><mn>0.7</mn><mi>I</mi>',[[F('0.2'),F('0.2')],[F('0.1'),F('0.1')]],'A-0.7I=[1/5,1/5;1/10,1/10].')+typed('<msub><mi>x</mi><mn>2</mn></msub>',Y,'x2=[-1;1].')+'''
<p>The sign of an eigenvector is arbitrary: (1,−1)ᵀ is the same eigendirection as (−1,1)ᵀ. We use the latter to match the lecture’s final coefficient calculation.</p>
<p>The steady vector has ratio C:M=2:1. Its total must be 1000, so the limiting population is (2000/3,1000/3)ᵀ. The eigenvector for 0.7 sums to zero and describes redistribution without changing that total.</p>'''),
chapter('the-complete-migration-solution',1886.24,'The transient shrinks by a factor of 0.7 each step',
 'The initial vector fixes c₁=1000/3 and c₂=2000/3.',
 '10-migration-solution.svg',10,2025,'Lecture solution evaluated as a discrete component chart',
 'uₖ=(1000/3)(2,1)ᵀ+(2000/3)(0.7)ᵏ(−1,1)ᵀ. The chart plots integer steps 0–20 and the two steady levels; plotting is an editorial addition. Board reference: 33:45.',
 math('<msub><mi>u</mi><mi>k</mi></msub><mo>=</mo><msub><mi>c</mi><mn>1</mn></msub>'+mat(X)+'<mo>+</mo><msub><mi>c</mi><mn>2</mn></msub><msup><mn>0.7</mn><mi>k</mi></msup>'+mat(Y),'uk=c1[2;1]+c2(0.7)^k[-1;1].')+eq('2c₁ − c₂ = 0, &nbsp; c₁ + c₂ = 1000,<br>c₁ = 1000/3, &nbsp; c₂ = 2000/3.')+eq('Cₖ = (2000/3)[1 − (0.7)ᵏ],<br>Mₖ = 1000/3 + (2000/3)(0.7)ᵏ.')+'''
<p>At k=0 these give (0,1000)ᵀ; at k=1 they give (200,800)ᵀ. Since 0.7ᵏ→0, the steady part remains while the zero-total transient disappears.</p>
<p>For an arbitrary starting vector, the same eigenbasis gives the whole power matrix. Set r=(0.7)ᵏ:</p>'''+math('<msup><mi>A</mi><mi>k</mi></msup><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+mat([['2+r','2−2r'],['1−r','1+2r']]),'A^k=one third [2+r,2-2r;1-r,1+2r], r=(0.7)^k.')+'''
<p>At k=100 the residual factor is about 3.23×10⁻¹⁶, so the population is extremely close to (2000/3,1000/3)ᵀ, though the transient is not exactly zero.</p>'''+note('<strong>Power matrix and chart added.</strong> The coefficient solution follows the lecture. The explicit Aᵏ, plotted values, and numerical size of 0.7¹⁰⁰ complete its finite-time question. Fractional population values are the model’s mathematical outputs.')),
chapter('row-vector-conventions',2044.44,'Row-vector conventions use the transpose',
 'The same chain can be written pₖ₊₁=pₖAᵀ.',
 '11-row-column-conventions.svg',11,2110,'Lecture convention comparison',
 'For column vectors, uₖ₊₁=Auₖ and the columns of A sum to one. Transpose both sides to obtain the equivalent row-vector evolution uₖ₊₁ᵀ=uₖᵀAᵀ; the rows of Aᵀ sum to one. Video reference: 35:10.',
 eq('Column convention: uₖ₊₁ = Auₖ.<br>Row convention: pₖ₊₁ = pₖP, &nbsp; P=Aᵀ, pₖ=uₖᵀ.')+typed('<mi>P</mi>',[[F('0.9'),F('0.1')],[F('0.2'),F('0.8')]],'P=A transpose=[9/10,1/10;1/5,4/5].')+'''
<p>The row sums of P are one. Its stationary probability row is (2/3,1/3), satisfying πᵀP=πᵀ. Nothing about the movement model changes; the multiplication convention changes.</p>
<p>Check the convention before interpreting a transition matrix: where the state vector appears determines whether origins are columns or rows.</p>'''),
chapter('orthonormal-coordinates',2110.41,'An orthonormal basis extracts each coefficient with one dot product',
 'For v=Σᵢxᵢqᵢ, take the inner product with qⱼ.',
 '12-orthonormal-coefficients.svg',12,2340,'Blackboard orthonormal expansion',
 'If qᵢᵀqⱼ=δᵢⱼ, then qⱼᵀv=Σᵢxᵢqⱼᵀqᵢ=xⱼ. All unwanted terms vanish and the surviving squared length is one. Board reference: 39:00.',
 eq('v = x₁q₁ + x₂q₂ + ··· + xₙqₙ,<br>qⱼᵀv = x₁qⱼᵀq₁ + ··· + xₙqⱼᵀqₙ = xⱼ.')+'''
<p>Orthogonality eliminates all other directions. Unit length makes the remaining factor qⱼᵀqⱼ equal to one. Therefore the coordinate of v along qⱼ is simply xⱼ=qⱼᵀv.</p>
<p>If vectors bⱼ are orthogonal but have arbitrary nonzero lengths, the same reasoning gives</p>'''+eq('coefficient along bⱼ = (bⱼᵀv)/(bⱼᵀbⱼ).')+note('<strong>Normalization bridge added.</strong> This denominator will matter for Fourier series: the raw sine and cosine functions are orthogonal, but their squared lengths in the lecture’s inner product are π, not one.')),
chapter('q-transpose-gives-the-coordinates',2340.07,'In matrix form, Qx=v gives x=Qᵀv',
 'A square matrix with orthonormal columns has Q⁻¹=Qᵀ.',
 '13-q-transpose-coordinates.svg',13,2448,'Blackboard matrix form with numerical example added',
 'For a complete orthonormal basis, Q=[q₁ ··· qₙ], QᵀQ=I, and x=Qᵀv. The two-dimensional rational rotation and v=(5,0)ᵀ are added illustrations. Board reference: 40:48.',
 eq('Q = [q₁ ··· qₙ], &nbsp; Qx=v,<br>QᵀQ=I ⇒ x=Qᵀv.')+'''
<p>Because Q is square, its left inverse Qᵀ is also its inverse. The first row of Qᵀ is q₁ᵀ, so the first component of Qᵀv is exactly the dot product found above.</p>'''+typed('<mi>Q</mi>',Q,'Q=[3/5,-4/5;4/5,3/5].')+typed('<mi>v</mi>',[[5],[0]],'v=[5;0].')+typed('<mi>x</mi>',[[3],[-4]],'x=Q transpose v=[3;-4].')+'''
<p>The added example checks 3q₁−4q₂=(5,0)ᵀ. For a rectangular Q with orthonormal columns, Qᵀv still gives projection coordinates, while QQᵀv is the projection onto its column space. It equals v only when v is in that space.</p>'''+note('<strong>Example and rectangular distinction added.</strong> The lecture’s Q is square and represents a complete basis. The extension connects the same coefficient rule back to projections.')),
chapter('functions-as-vectors',2461.46,'Fourier series expand a function in orthogonal functions',
 'Replace a finite list of vector directions by 1, cos x, sin x, cos 2x, sin 2x, …',
 '14-functions-as-vectors.svg',14,2528,'Blackboard Fourier expansion',
 'The lecture writes f(x)=a₀+a₁cos x+b₁sin x+a₂cos 2x+b₂sin 2x+···. It uses a₀ as the constant term, without a factor 1/2. Board reference: 42:08.',
 eq('f(x) ~ a₀ + a₁ cos x + b₁ sin x<br>+ a₂ cos 2x + b₂ sin 2x + ···.')+'''
<p>A function plays the role of a vector; the harmonic functions play the role of basis vectors. Infinitely many directions are needed because the function space is infinite dimensional.</p>
<p>Finite Fourier sums are projections onto finite spans of these harmonics. Their coefficients can be extracted by inner products just as coordinates were extracted by dot products.</p>'''+note('''<strong>Meaning of the expansion.</strong> For square-integrable 2π-periodic functions, the trigonometric system is complete and its partial sums converge in mean square (L²). The symbol ~ indicates the Fourier expansion; pointwise equality needs further hypotheses and can require care at discontinuities. The lecture introduces the expansion without pursuing those convergence questions.''')),
chapter('integrals-are-inner-products',2615.76,'The function inner product is an integral over one period',
 'Replace the sum Σᵢvᵢwᵢ by ∫₀²πf(x)g(x)dx.',
 '15-function-inner-product.svg',15,2785,'Blackboard sum-to-integral analogy',
 'For real functions, ⟨f,g⟩=∫₀²πf(x)g(x)dx. Every basis function is 2π-periodic; the interval [0,2π] supplies one full period. Board reference: 46:25.',
 eq('vᵀw = Σᵢ vᵢwᵢ,')+math('<mo>⟨</mo><mi>f</mi><mo>,</mo><mi>g</mi><mo>⟩</mo><mo>=</mo>'+integral('<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mi>g</mi><mo>(</mo><mi>x</mi><mo>)</mo>'),'Inner product f,g is integral from zero to 2 pi of f(x)g(x) dx.')+'''
<p>Multiply corresponding values at every x, then integrate instead of summing finitely many components. The result is still a number. The squared norm is ⟨f,f⟩=∫₀²πf(x)²dx.</p>
<p>The lecture uses real functions. In complex function spaces, conjugate one factor, just as a complex vector inner product uses a conjugate transpose.</p>
<p>The harmonic series represents a 2π-periodic function. One may also start with a function on [0,2π] and interpret its Fourier expansion as the periodic extension, with endpoint values immaterial for L².</p>'''+note('<strong>Function-space scope added.</strong> In L², functions that differ only on a set of measure zero represent the same element. This makes zero norm mean the zero element and supports the inner-product analogy precisely.')),
chapter('orthogonal-is-not-yet-normalized',2835.86,'Sines and cosines are orthogonal, with squared length π',
 'The constant function has squared length 2π; divide by the square roots to normalize.',
 '16-fourier-gram-matrix.svg',16,2872,'Blackboard orthogonality check with norms completed',
 '∫₀²πsin x cos x dx=[sin²x/2]₀²π=0. Distinct harmonics are orthogonal. Under this unscaled inner product, ‖1‖²=2π and ‖cos nx‖²=‖sin nx‖²=π for n≥1. Board reference: 47:52.',
 math(integral('<mi>sin</mi><mi>x</mi><mi>cos</mi><mi>x</mi>')+'<mo>=</mo><mn>0</mn>','Integral sin x cos x from zero to 2 pi equals zero.')+'''
<p>The antiderivative is sin²x/2 and both endpoint values vanish. Product-to-sum identities give the other orthogonality relations. For positive integers m,n,</p>'''+eq('⟨cos mx, cos nx⟩ = πδₘₙ,<br>⟨sin mx, sin nx⟩ = πδₘₙ,<br>⟨sin mx, cos nx⟩ = 0.')+eq('⟨1,1⟩ = 2π, &nbsp; ⟨1,cos nx⟩ = ⟨1,sin nx⟩ = 0.')+'''
<p>An orthonormal system is therefore 1/√(2π), cos(nx)/√π, sin(nx)/√π, for n≥1.</p>'''+note('''<strong>Terminology clarified.</strong> The recording calls the displayed raw functions “orthonormal.” They are orthogonal under the stated integral; the factors above make them unit length. The lecture’s final denominator π agrees with these unnormalized lengths.''')),
chapter('fourier-coefficients-are-projections',2894.09,'Multiply by a harmonic and integrate to extract its coefficient',
 'Divide the inner product by the squared length of that harmonic.',
 '17-fourier-coefficients.svg',17,3030,'Blackboard a₁ formula with full coefficient family added',
 'Multiplying by cos x and integrating kills every other harmonic. The surviving term is a₁π, giving a₁=(1/π)∫₀²πf(x)cos x dx. The aₙ, bₙ, and a₀ formulas complete the same projection rule. Board reference: 50:30.',
 math(integral('<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mi>cos</mi><mi>x</mi>')+'<mo>=</mo><msub><mi>a</mi><mn>1</mn></msub><mi>π</mi>','Integral f(x)cos x from zero to 2 pi equals a1 pi.')+'''
<p>All cross terms disappear by orthogonality. The cos²x term contributes its squared length π, so division by π extracts a₁. Repeating the argument yields, for n≥1,</p>'''+math('<msub><mi>a</mi><mi>n</mi></msub><mo>=</mo><mfrac><mn>1</mn><mi>π</mi></mfrac>'+integral('<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mi>cos</mi><mo>(</mo><mi>n</mi><mi>x</mi><mo>)</mo>'),'an=one over pi times integral f(x)cos(nx) dx from zero to 2 pi.')+math('<msub><mi>b</mi><mi>n</mi></msub><mo>=</mo><mfrac><mn>1</mn><mi>π</mi></mfrac>'+integral('<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mi>sin</mi><mo>(</mo><mi>n</mi><mi>x</mi><mo>)</mo>'),'bn=one over pi times integral f(x)sin(nx) dx from zero to 2 pi.')+math('<msub><mi>a</mi><mn>0</mn></msub><mo>=</mo><mfrac><mn>1</mn><mrow><mn>2</mn><mi>π</mi></mrow></mfrac>'+integral('<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo>'),'a0=one over 2 pi times integral f(x) dx from zero to 2 pi.')+'''
<p>The constant term a₀ is the average value, as Strang observes. The factor 2π reflects the squared length of the constant function. This convention writes a₀ itself in the series; texts that write a₀/2 use a different a₀ formula.</p>
<p>For the added exact check f(x)=2+3cos x−2sin 2x, these integrals return a₀=2, a₁=3, b₂=−2, and all other coefficients zero.</p>'''+note('''<strong>Coefficient family and scope completed.</strong> The lecture derives a₁ and identifies a₀ as the average. The aₙ and bₙ formulas and the finite example apply the same rule. More formally, define finite projections by these integrals; their L² convergence avoids assuming an arbitrary infinite series can be integrated term by term.''')+'''
<aside class="takeaway"><span>Coordinates become coefficients</span><p>Eigenvectors describe the steady and transient parts of a Markov chain. Orthogonal directions make coordinates easy to extract, and the same projection rule produces Fourier coefficients in function space.</p></aside>'''),
]

def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-24-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The Markov matrices, stationary vectors, migration coefficients, orthonormal-coordinate argument, and Fourier inner product follow the lecture. Completed proofs, normalization and convergence qualifications, numerical illustrations, the component chart, and the full coefficient family are identified as editorial additions.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-24-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-24-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-24/manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Built lecture-24-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
