#!/usr/bin/env python3
"""Build Lecture 32's complete quiz-review reading edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed,note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='32')
FIGURES=ROOT/'book/lecture-32/figures'
K=[[0,-1,0],[1,0,-1],[0,1,0]]
S=[[1,1,1],[1,-1,1],[1,0,-2]]
X0=[[1],[1],[1]]
XC=[[1],[-1],[0]]
X2=[[1],[1],[-2]]
A_BASE=[[F(1,3),F(1,3),F(-2,3)],[F(1,3),F(1,3),F(-2,3)],[F(-2,3),F(-2,3),F(4,3)]]
A_COEFF=[[F(1,2),F(-1,2),0],[F(-1,2),F(1,2),0],[0,0,0]]
A29=[[4,4],[-3,3]]
V29_NUM=[[1,1],[1,-1]]
U29=[[1,0],[0,-1]]
RANK_ONE=[[F(9,5),F(12,5)],[0,0]]
REFLECTION=[[1,0],[0,-1]]
CHAPTERS=[]
def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
def add(id,start,title,deck,figure,frameTime,caption,notes):
    CHAPTERS.append(dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes))

add('the-review-roadmap',0,
 'Use the matrix’s structure before starting a long calculation',
 'The review connects eigenvalues, differential equations, special matrix classes, and the SVD.',
 '01-review-roadmap.svg',275,
 'The lecture reviews the spectral theorem A=QΛQᵀ for real symmetric matrices, positivity tests, similarity B=M⁻¹AM, matrix differential equations, and the singular value decomposition',
 eq('Real symmetric: A=QΛQᵀ,<br>Similar: B=M⁻¹AM ⇒ Bᵏ=M⁻¹AᵏM,<br>SVD: A=UΣVᵀ.')+'''
<p>A useful first question is what the matrix’s structure already tells us. Symmetry gives real eigenvalues and an orthonormal eigenbasis. Skew symmetry constrains eigenvalues to the imaginary axis. An SVD reveals rank and the four subspaces.</p>
<p>For a real symmetric matrix, positive definiteness means that every eigenvalue is strictly positive. Similarity preserves eigenvalues and transports powers by the same invertible change of basis.</p>
<p>The worked questions below illustrate how to combine these facts rather than repeatedly expanding determinants from scratch.</p>'''+note('<strong>Historical quiz scope.</strong> The recording’s Friday quiz and chapter references describe the original course. They are retained in the transcript, rather than presented as instructions for a current exam. Repeated eigenvalues do not prevent a symmetric matrix from having a complete orthonormal eigenbasis.'))
add('the-skew-symmetric-system',283.36,
 'The differential-equation matrix is singular and skew-symmetric',
 'A dependent row pair supplies the first eigenvalue immediately.',
 '02-skew-system.svg',440,
 'For K=[0 −1 0;1 0 −1;0 1 0], Kᵀ=−K and K(1,0,1)ᵀ=0. The first and third rows are negatives, so zero is an eigenvalue',
 matrix('K',K)+eq('u′(t)=Ku(t),<br>Kᵀ=−K, &nbsp; K(1,0,1)ᵀ=0.')+'''
<p>The first and third rows are dependent, so the matrix is singular. The same observation appears in its first and third columns. The nullspace is the line through (1,0,1)ᵀ.</p>
<p>Because K has three independent eigenvectors over C, the general complex solution will have three exponential modes. Their coefficients can later be chosen to fit an initial condition.</p>'''+eq('u(t)=c₀x₀+c₊e^(λ₊t)x₊+c₋e^(λ₋t)x₋.')+note('<strong>Notation.</strong> The lecture calls this matrix A. We call it K so that the later parameterized matrix and SVD examples remain distinct. Complex conjugate modes will combine into real solutions when the initial data are real.'))
add('imaginary-eigenvalues-and-eigenvectors',446.85,
 'The remaining eigenvalues are ±i√2',
 'The characteristic polynomial is t(t²+2).',
 '03-imaginary-eigenvalues.svg',614,
 'det(tI−K)=t(t²+2), so the eigenvalues are 0,i√2,−i√2. Added eigenvectors (1,0,1)ᵀ and (1,∓i√2,−1)ᵀ verify the roots directly',
 eq('det(tI−K)=t³+2t=t(t²+2),<br>λ₀=0, &nbsp; λ₊=i√2, &nbsp; λ₋=−i√2,<br>x₀=(1,0,1)ᵀ,<br>x₊=(1,−i√2,−1)ᵀ, &nbsp; x₋=x̄₊.')+'''
<p>The determinant convention matters only for an overall sign: the recording expands det(K−λI)=−λ(λ²+2), which has the same roots as det(λI−K).</p>
<p>Direct multiplication gives Kx₊=i√2x₊ and Kx₋=−i√2x₋. The zero eigenvector and the conjugate pair are independent, so they supply the three modes.</p>'''+note('<strong>Eigenvectors and a proof supplied.</strong> The lecture does not finish the eigenvectors. For any real skew-symmetric matrix and complex eigenpair Kz=λz, the scalar z* Kz is purely imaginary because K*=−K. Thus λ‖z‖² is purely imaginary and Re λ=0. The star denotes conjugate transpose.'))
add('periodic-motion-with-constant-length',618.28,
 'Every solution preserves length and returns after T=π√2',
 'There is a fixed axis and a rotating perpendicular plane.',
 '04-periodic-motion.svg',750,
 'For the real skew-symmetric system, d‖u‖²/dt=0. The oscillation frequency is √2, so nonstationary real solutions have period 2π/√2=π√2; nullspace solutions are constant',
 eq('d(uᵀu)/dt=uᵀ(Kᵀ+K)u=0,<br>ω=√2, &nbsp; T=2π/ω=π√2.')+'''
<p>The exponential factors e^(±i√2t) have magnitude one. The stronger real statement follows directly from skew symmetry: the complete solution’s Euclidean length stays constant.</p>'''+eq('n=(1,0,1)ᵀ/√2,<br>a=(1,0,−1)ᵀ/√2, &nbsp; b=(0,1,0)ᵀ,<br>Ka=√2 b, &nbsp; Kb=−√2 a, &nbsp; Kn=0.')+'''
<p>Write the initial value as αn+βa+γb. Its real solution is</p>'''+eq('u(t)=αn+(β cosωt−γ sinωt)a<br>+(β sinωt+γ cosωt)b.')+note('<strong>Real solution and period qualification supplied.</strong> The rotating-plane formula completes the lecture’s exponential argument. Every solution returns after T. A nonstationary solution has fundamental period T; a solution on the null axis is constant and therefore has no least positive period. The system is norm-preserving, rather than asymptotically decaying.'))
add('normality-and-complex-orthogonality',770.38,
 'Normal matrices have an orthonormal eigenbasis over C',
 'For a real matrix, normality means AAᵀ=AᵀA.',
 '05-normal-matrix-classes.svg',940,
 'Symmetric, skew-symmetric, and square orthogonal real matrices are normal. They admit orthonormal complex eigenbases; distinct eigenvalues have Hermitian-orthogonal eigenspaces',
 eq('AA*=A*A ⇔ A has an orthonormal eigenbasis over C,<br>real A: A*=Aᵀ.')+'''
<p>Symmetric matrices satisfy AAᵀ=A²=AᵀA. Skew-symmetric matrices give −A² on both sides. Square orthogonal matrices give the identity on both sides.</p>
<p>For the complex eigenvectors of K, orthogonality uses x* y, not xᵀy. Here * denotes conjugate transpose. For example, x₊*x₋=0 and x₊*x₊=4. Normalizing x₀ by √2 and x₊,x₋ by 2 produces a unitary eigenvector matrix.</p>'''+note('<strong>Field and multiplicity qualifications.</strong> The recording says “orthogonal eigenvectors.” The precise statement is existence of an orthonormal eigenbasis over C. A real skew-symmetric or orthogonal matrix need not have real eigenvectors: a quarter-turn has eigenvalues ±i. Within a repeated eigenspace, arbitrary eigenvectors need not be perpendicular, though an orthonormal basis can be chosen. A real orthogonal diagonalization with a real diagonal is specific to real symmetric matrices.'))
add('the-matrix-exponential',954.87,
 'Diagonalization computes e^(Kt), and a short polynomial gives it explicitly',
 'The initial vector is multiplied by the fundamental solution matrix.',
 '06-matrix-exponential.svg',1094,
 'For a diagonalizable matrix A=SΛS⁻¹, e^(At)=S diag(e^(λᵢt))S⁻¹. In this example K³=−2K, giving e^(Kt)=I+(sin√2t/√2)K+((1−cos√2t)/2)K²',
 eq('u(t)=e^(Kt)u(0),<br>e^(At)=S diag(e^(λ₁t),…,e^(λₙt))S⁻¹<br>when A=SΛS⁻¹.')+'''
<p>The matrix exponential exists for every square matrix through its convergent power series. The displayed diagonalization formula requires enough independent eigenvectors, as the lecture emphasizes.</p>'''+eq('K³=−2K,<br>e^(Kt)=I+(sin(√2t)/√2)K<br>+((1−cos(√2t))/2)K².')+'''
<p>Collecting the odd and even powers in the series gives this explicit expression. It equals I at t=0, its derivative is K times itself, and it is orthogonal for every real t. At t=π√2 it returns to I.</p>'''+note('<strong>Closed form supplied.</strong> The lecture reviews the diagonalization formula without completing this polynomial expression. It is specific to the matrix K and its identity K³=−2K. Imaginary eigenvalues alone do not guarantee bounded motion for a general defective matrix; skew symmetry gives the stronger orthogonality and constant-norm conclusions here.'))
add('the-parameterized-eigenbasis',1100.77,
 'The given eigenvectors form a basis for every value of c',
 'The eigenvalues are 0, c, and 2.',
 '07-parameterized-eigenbasis.svg',1225,
 'The board gives x₁=(1,1,1)ᵀ, x₂=(1,−1,0)ᵀ, x₃=(1,1,−2)ᵀ with eigenvalues 0,c,2. Their squared lengths are 3,2,6 and they are mutually orthogonal',
 matrix('x₁',X0)+matrix('x₂',XC)+matrix('x₃',X2)+eq('λ₁=0, &nbsp; λ₂=c, &nbsp; λ₃=2,<br>xᵢᵀxⱼ=0 &nbsp; (i≠j),<br>‖x₁‖²=3, &nbsp; ‖x₂‖²=2, &nbsp; ‖x₃‖²=6.')+'''
<p>Nonzero orthogonal vectors are independent. Consequently S=[x₁ x₂ x₃] is invertible and A(c)=S diag(0,c,2)S⁻¹ is diagonalizable for every c.</p>
<p>In particular, c=0 and c=2 cause repeated eigenvalues but do not remove any of the supplied independent eigenvectors.</p>'''+note('<strong>Completed reconstruction.</strong> With qⱼ=xⱼ/‖xⱼ‖, the same matrix is A(c)=c q₂q₂ᵀ+2q₃q₃ᵀ. Its rank is one when c=0 and two otherwise. These explicit formulas complete the data given on the board.'))
add('symmetry-and-positive-semidefiniteness',1233.93,
 'For real c the matrix is symmetric, but it is never positive definite',
 'The fixed zero eigenvalue rules out strict positivity.',
 '08-symmetry-and-positivity.svg',1352,
 'A(c)=c x₂x₂ᵀ/2+x₃x₃ᵀ/3 is real symmetric for real c. It is positive semidefinite exactly when c≥0 and is never positive definite because A(c)x₁=0',
 eq('A(c)=c q₂q₂ᵀ+2q₃q₃ᵀ,<br>z=αq₁+βq₂+γq₃<br>⇒ zᵀA(c)z=cβ²+2γ² &nbsp; (c real).')+matrix('A₀',A_BASE)+matrix('A₁',A_COEFF)+eq('Added explicit reconstruction: A(c)=A₀+cA₁.')+'''
<p>The three cases are immediate. For c&lt;0, the form has both positive and negative directions, so the matrix is indefinite. For c=0 or c&gt;0, it is nonnegative in every direction.</p>
<p>It is never strictly positive in every nonzero direction, because q₁ always has quadratic-form value zero. Thus the positive semidefinite condition is c≥0, while no c gives positive definiteness.</p>'''+note('<strong>Real symmetry versus Hermitian symmetry.</strong> The review’s symmetry question means real symmetric matrices, so its answer is real c. If complex c is admitted, the constructed matrix still satisfies A(c)ᵀ=A(c), but it is Hermitian only when c is real. This distinguishes transpose symmetry from the real spectral-theorem setting intended in the recording.'))
add('why-it-cannot-be-markov',1357.22,
 'The eigenvalue 2 excludes every value of c from the Markov class',
 'A nonnegative column-stochastic matrix has no eigenvalue outside the unit disk.',
 '09-markov-unit-disk.svg',1399,
 'A Markov matrix in the course’s convention has nonnegative entries and columns summing to one. Its eigenvalues satisfy |λ|≤1, so the fixed eigenvalue 2 is impossible for every c',
 eq('M≥0 entrywise, &nbsp; 1ᵀM=1ᵀ<br>⇒ ‖M‖₁=1 ⇒ |λ|≤1.')+'''
<p>One eigenvalue of a square column-stochastic matrix is 1. Every other eigenvalue has magnitude at most 1, so the fixed eigenvalue 2 already settles the question.</p>
<p>For this particular family there is also a direct check. Since A(c) is transpose-symmetric and A(c)(1,1,1)ᵀ=0, its columns sum to zero rather than one.</p>'''+note('<strong>Boundary qualification.</strong> The remaining eigenvalues need not all have magnitude strictly less than one. The two-state swap matrix [0 1;1 0] is a nonnegative Markov matrix with eigenvalues 1 and −1. Strict decay of nonstationary modes needs additional assumptions; the exclusion of eigenvalue 2 needs none of them.'))
add('when-half-the-matrix-is-a-projection',1402.75,
 'A(c)/2 is an orthogonal projection exactly when c=0 or c=2',
 'The scaled eigenvalues must be 0 or 1.',
 '10-scaled-projections.svg',1540,
 'The eigenvalues of P=A(c)/2 are 0,c/2,1. Since an orthogonal eigenbasis is already given, P is an orthogonal projection exactly for c∈{0,2}',
 eq('P=A(c)/2,<br>eigenvalues of P: 0,c/2,1,<br>P²=P ⇔ (c/2)²=c/2 ⇔ c=0 or c=2.')+'''
<p>For c=0, the projection keeps only the q₃ direction: P=q₃q₃ᵀ. Its image is the line through (1,1,−2)ᵀ and its rank is one.</p>
<p>For c=2, it keeps both q₂ and q₃: P=q₂q₂ᵀ+q₃q₃ᵀ=I−q₁q₁ᵀ. Its image is the plane perpendicular to (1,1,1)ᵀ and its rank is two.</p>'''+note('<strong>Projection qualification.</strong> An idempotent matrix is a projection in the algebraic sense; an orthogonal projection also satisfies Pᵀ=P. Both conditions hold here because the supplied eigenbasis is orthonormal after normalization. Having only eigenvalues 0 and 1 is not sufficient by itself without a diagonalizability condition: [0 1;0 0] has only zero eigenvalues but is not idempotent.'))
add('svd-and-the-gram-eigenvectors',1550.79,
 'AᵀA supplies the right singular vectors and squared singular values',
 'The SVD applies to every real matrix, including rectangular matrices.',
 '11-svd-and-gram-matrices.svg',1723,
 'For A=UΣVᵀ, AᵀA=VΣᵀΣVᵀ and AAᵀ=UΣΣᵀUᵀ. Their positive eigenvalues are σᵢ²; their zero multiplicities depend on the dimensions and rank',
 eq('A=UΣVᵀ,<br>AᵀA=V(ΣᵀΣ)Vᵀ,<br>AAᵀ=U(ΣΣᵀ)Uᵀ.')+'''
<p>For A of size m×n, the full factors have sizes U:m×m, Σ:m×n, and V:n×n. The orthogonal factors cancel in the middle of the two Gram products.</p>
<p>The columns of V are eigenvectors of AᵀA, while the columns of U are eigenvectors of AAᵀ. The positive singular values are the positive square roots of their common positive eigenvalues. Zero eigenvalues occur with multiplicities n−r and m−r respectively.</p>'''+note('<strong>Symmetric versus positive semidefinite.</strong> The Gram matrices are symmetric positive semidefinite, so their spectral factorization can use the same orthogonal basis on both sides. A general symmetric matrix with negative eigenvalues does not have an SVD with U=V. For example diag(1,−1) has singular values 1 and 1, requiring the negative sign in a singular-vector factor.'))
add('the-svd-sign-correction',1730.49,
 'After choosing vᵢ, compute uᵢ=Avᵢ/σᵢ',
 'The two Gram eigensystems cannot choose their signs independently.',
 '12-svd-sign-pairing.svg',2018,
 'The review resolves Lecture 29’s sign mismatch by pairing vectors through Avᵢ=σᵢuᵢ. For its A=[4 4;−3 3] and v₂=(1,−1)ᵀ/√2, the matching left vector is u₂=−e₂',
 eq('AᵀAvᵢ=σᵢ²vᵢ, &nbsp; σᵢ>0,<br>uᵢ=Avᵢ/σᵢ,<br>Avᵢ=σᵢuᵢ, &nbsp; Aᵀuᵢ=σᵢvᵢ.')+'''
<p>Changing the sign of an eigenvector preserves its eigenvector equation. As a result, independently computed eigensystems of AᵀA and AAᵀ do not determine compatible signs for an SVD. Applying A to an already chosen vᵢ removes this ambiguity.</p>'''+matrix('A',A29)+matrix('√2 V',V29_NUM)+matrix('U',U29)+eq('Σ=diag(4√2,3√2),<br>Av₂=(0,−3√2)ᵀ=3√2(−e₂),<br>UΣVᵀ=A.')+note('<strong>Numerical example recalled.</strong> The review explains the correction in general. These numbers recall the worked example from <a href="lecture-29-book.html#resolve-the-sign-mismatch">Lecture 29</a>. Reversing both members of a matched pair leaves the SVD unchanged. Repeated positive singular values allow matched orthogonal changes within their singular subspaces; zero singular values require nullspace bases rather than division by zero.'))
add('what-singular-values-three-and-two-tell-us',2034.04,
 'Two positive singular values make a 2×2 matrix invertible',
 'A negative entry in Σ violates the SVD convention.',
 '13-singular-values-and-invertibility.svg',2190,
 'For a 2×2 SVD with Σ=diag(3,2), rank A=2 and |det A|=6. Singular values are nonnegative; replacing 2 by −5 does not give an SVD in the usual convention',
 eq('Σ=diag(3,2) ⇒ rank A=2,<br>A⁻¹=V diag(1/3,1/2)Uᵀ,<br>|det A|=3·2=6.')+'''
<p>The singular values are both nonzero, so no input direction is annihilated. The matrix is invertible regardless of which orthogonal U and V occur.</p>
<p>These are singular values, not necessarily eigenvalues. Without the other factors, we cannot conclude that the eigenvalues of A are 3 and 2 or even that they are real.</p>'''+note('<strong>Extra checks supplied.</strong> The maximum and minimum stretches are 3 and 2; the spectral condition number is 3/2 and the squared Frobenius norm is 3²+2²=13. A signed diagonal such as diag(3,−5) can still occur in a factorization, but it is not a singular-value diagonal. Absorbing its minus sign into the corresponding column of U makes the diagonal nonnegative; reorder matched columns if descending order is desired.'))
add('a-zero-singular-value-exposes-the-nullspaces',2196.51,
 'With Σ=diag(3,0), the rank and nullity are both one',
 'The unused right and left singular vectors give the two null lines.',
 '14-rank-one-four-subspaces.svg',2310,
 'For a 2×2 rank-one SVD, Av₂=0, Aᵀu₂=0, C(A)=span(u₁), and C(Aᵀ)=span(v₁). The positive singular value is 3',
 eq('A=3u₁v₁ᵀ,<br>N(A)=span{v₂}, &nbsp; N(Aᵀ)=span{u₂},<br>C(A)=span{u₁}, &nbsp; C(Aᵀ)=span{v₁}.')+'''
<p>Multiplying v₂ by Vᵀ gives e₂; Σ then annihilates it, so Av₂=0. Multiplying v₁ instead gives 3u₁. Transposing the factorization gives the matching left-nullspace statement.</p>'''+matrix('Aexample',RANK_ONE)+eq('u₁=e₁, &nbsp; u₂=e₂,<br>v₁=(3,4)ᵀ/5, &nbsp; v₂=(−4,3)ᵀ/5,<br>Av₁=3u₁, &nbsp; Av₂=0.')+note('<strong>Concrete factorization supplied.</strong> The board uses symbolic U and V while changing the middle diagonal to rank one. This rational matrix supplies one explicit instance of those data. Its null vector is (−4,3)ᵀ and its left-null vector is e₂.'))
add('symmetric-and-orthogonal-means-plus-or-minus-one',2319.68,
 'A real symmetric orthogonal matrix has only eigenvalues ±1',
 'Real eigenvalues meet the unit circle at two points.',
 '15-symmetric-orthogonal-spectrum.svg',2520,
 'Real symmetry gives real eigenvalues; orthogonality gives |λ|=1. Together they imply λ∈{−1,1} and R²=I',
 eq('Rᵀ=R, &nbsp; RᵀR=I ⇒ R²=I,<br>Rx=λx ⇒ ‖x‖=‖Rx‖=|λ|‖x‖,<br>λ real and |λ|=1 ⇒ λ=±1.')+'''
<p>Orthogonality preserves lengths, so any complex eigenvalue has magnitude one. Symmetry additionally forces the eigenvalues to be real. These two restrictions leave only +1 and −1.</p>
<p>Since R is symmetric, an orthonormal real eigenbasis always exists. In that basis, R keeps the +1 coordinates and reverses the −1 coordinates.</p>'''+note('<strong>Magnitude clarified.</strong> The recording briefly says that an orthogonal matrix’s eigenvalues “are one.” The correct restriction is magnitude one. Orthogonal matrices can have −1 or nonreal unit-modulus eigenvalues; the real-symmetry assumption is what restricts this question to ±1.'))
add('true-or-false-for-symmetric-orthogonal-matrices',2524.73,
 'Repeated eigenvalues do not spoil diagonalizability',
 'The only positive definite matrix in this class is the identity.',
 '16-true-false-summary.svg',2606,
 'A real symmetric orthogonal matrix is invertible and orthogonally diagonalizable, but need not be positive definite or have distinct eigenvalues. For dimension at least three, at least one of ±1 repeats',
 '''<div class="table-scroll"><table class="case-table"><thead><tr><th>Claim</th><th>Answer</th><th>Reason</th></tr></thead><tbody><tr><td>Always positive definite</td><td>False</td><td>−1 may be an eigenvalue.</td></tr><tr><td>Always has distinct eigenvalues</td><td>False</td><td>Only ±1 are available; repetition is forced for n≥3.</td></tr><tr><td>Always diagonalizable</td><td>True</td><td>The real symmetric spectral theorem applies.</td></tr><tr><td>Always nonsingular</td><td>True</td><td>R⁻¹=R; zero is not an eigenvalue.</td></tr></tbody></table></div>'''+matrix('Rexample',REFLECTION)+'''
<p>The example diag(1,−1) is symmetric and orthogonal but fails positive definiteness. The identity supplies any number of repeated eigenvalues while remaining diagonalizable.</p>
<p>If such an R is positive definite, every eigenvalue must be positive. They must therefore all be +1, and the spectral theorem gives R=I.</p>'''+note('<strong>Field qualification repeated.</strong> Every real orthogonal matrix diagonalizes over C because it is normal, but it need not diagonalize over R. The real diagonalization here follows from the additional symmetry.'))
add('a-reflection-determines-a-projection',2611.31,
 'P=(R+I)/2 is the orthogonal projector onto the +1 eigenspace',
 'Prove it by squaring, or by transforming the eigenvalues.',
 '17-reflection-to-projection.svg',2758,
 'If Rᵀ=R and RᵀR=I, then P=(R+I)/2 satisfies Pᵀ=P and P²=P. It keeps the +1 eigenspace of R and annihilates the −1 eigenspace',
 eq('P=(R+I)/2, &nbsp; Pᵀ=P,<br>P²=(R²+2R+I)/4<br>=(2I+2R)/4=P.')+'''
<p>Alternatively, if Rx=λx then Px=((λ+1)/2)x. An eigenvalue +1 of R becomes 1, while −1 becomes 0. The symmetric matrix P therefore projects orthogonally onto the +1 eigenspace.</p>'''+eq('P₊=(I+R)/2, &nbsp; P₋=(I−R)/2,<br>P₊+P₋=I, &nbsp; P₊P₋=0,<br>R=P₊−P₋=2P₊−I.')+'''
<p>For diag(1,−1), P₊=diag(1,0), the projection onto the first coordinate axis. The complementary projection P₋ keeps the second axis.</p>'''+note('<strong>Parentheses and complement supplied.</strong> The expression is ½(R+I), not ½R+I. The complementary projector identities complete the geometry of the argument. Conversely, any real orthogonal projection P produces a symmetric orthogonal involution R=2P−I.')+'''
<aside class="takeaway"><span>Structure first</span><p>Use eigenvectors to solve the dynamics, singular vectors to expose rank and nullspaces, and the spectral restrictions of each matrix class to settle the remaining questions.</p></aside>''')


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-32-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. The skew-symmetric system, parameterized eigenvalue question, SVD review, and symmetric-orthogonal matrix questions follow the lecture. Completed eigenvectors, real solutions, exponential formulas, exact matrices, SVD examples, and field and projection qualifications are editorial additions identified in the text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-32-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-32-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-32/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-32-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
