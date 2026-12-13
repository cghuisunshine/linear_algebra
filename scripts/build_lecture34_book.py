#!/usr/bin/env python3
"""Build the final course review, preserving every official caption in order."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed,note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='34')
FIGURES=ROOT/'book/lecture-34/figures'
A_TALL=[[0,0],[1,0],[0,1]]
MARKOV=[[F(1,5),F(2,5),F(3,10)],[F(2,5),F(1,5),F(3,10)],[F(2,5),F(2,5),F(2,5)]]
P_LINE=[[F(16,25),F(-12,25)],[F(-12,25),F(9,25)]]
S=[[1,2],[2,1]]
RECONSTRUCTED=[[4,-2],[2,-1]]
FIT_A=[[1,0],[1,1],[1,2]]
FIT_B=[[3],[4],[1]]
FIT_X=[[F(11,3)],[-1]]
FIT_P=[[F(11,3)],[F(8,3)],[F(5,3)]]
FIT_E=[[F(-2,3)],[F(4,3)],[F(-2,3)]]
CHAPTERS=[]
def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
def add(id,start,title,deck,figure,frameTime,caption,notes):
    CHAPTERS.append(dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes))

add('infer-rank-from-solvability',0,
 'Read rank and nullspace information from two equations',
 'One inconsistent system and one unique solution determine the possible shapes of A.',
 '01-rank-from-solutions.svg',285,
 'For a 3×n matrix, Ax=e₁ has no solution and Ax=e₂ has exactly one. Therefore m=3, r=n<3, and e₂≠0 gives 1≤n=r≤2',
 eq('Ax=e₁: no solution ⇒ r&lt;m=3.<br>Ax=e₂: exactly one solution ⇒ N(A)={0} ⇒ r=n.<br>Therefore m=3, &nbsp; n=r∈{1,2}.')+'''
<p>The first right-hand side is outside the column space. A pivot in every row would make every right-hand side reachable, so some row pivot must be missing.</p>
<p>The second right-hand side is inside the column space. If the nullspace contained a nonzero vector z, adding tz to its solution would give infinitely many solutions. Uniqueness therefore forces independent columns.</p>
<p>These statements concern the same matrix but different right-hand sides. Existence is controlled by the column space; uniqueness of an existing solution is controlled by the nullspace.</p>'''+note('<strong>Scope and endpoint supplied.</strong> The exam dates and arrangements in the recording describe the original course. The bound n≥1 follows because the nonzero vector e₂ is in C(A). The lecture emphasizes r=n&lt;m; spelling out n=1 or 2 completes the possibilities. All matrices are real unless the complex eigenvector section says otherwise.'))

add('construct-both-rank-examples',301.83,
 'Build examples by choosing the column space',
 'Include e₂, exclude e₁, and keep the columns independent.',
 '02-column-space-examples.svg',401,
 'Both A₁=[0;1;0] and A₂=[0 0;1 0;0 1] satisfy the hypotheses. Their column spaces are the e₂ line and the e₂,e₃ plane',
 matrix('A₁',[[0],[1],[0]])+matrix('A₂',A_TALL)+'''
<p>For A₁, the equation A₁x=e₂ has the unique scalar solution x=1. No multiple of e₂ equals e₁, so A₁x=e₁ is inconsistent.</p>
<p>For A₂, multiplication produces (0,x₁,x₂)ᵀ. Thus A₂x=e₂ has the unique solution (1,0)ᵀ, while A₂x=e₁ would require 0=1 in the first row.</p>
<p>The two examples realize both allowable ranks. Adding a dependent column would destroy uniqueness; adding e₁ as an independent third column would make the previously impossible right-hand side solvable.</p>''')

add('the-column-gram-matrix',435.34,
 'Independent columns make AᵀA positive definite',
 'The nullspace identity answers the invertibility question without multiplying.',
 '03-column-gram.svg',645,
 'N(AᵀA)=N(A), since xᵀAᵀAx=‖Ax‖². Here r=n, so AᵀA is invertible; for the two-column example it is I₂',
 eq('xᵀ(AᵀA)x=‖Ax‖²,<br>N(AᵀA)=N(A),<br>r=n ⇒ AᵀA is positive definite and invertible.')+matrix('A₂ᵀA₂',[[1,0],[0,1]])+'''
<p>If AᵀAx=0, then taking the dot product with x gives ‖Ax‖²=0, hence Ax=0. The reverse inclusion is immediate. This proves the nullspace equality.</p>
<p>Because the columns are independent, every nonzero x gives Ax≠0. The quadratic form is strictly positive, so all n eigenvalues of the n×n Gram matrix are positive.</p>
<p>For the lecture’s example, the columns are unit coordinate vectors and perpendicular, so their pairwise dot products form the identity. A general independent-column matrix need not have AᵀA=I.</p>''')

add('the-row-gram-matrix',651.08,
 'AAᵀ is positive semidefinite but singular here',
 'Its size is three, while its rank is only n<3.',
 '04-row-gram.svg',767,
 'AAᵀ has rank r=n<3 and is positive semidefinite, not positive definite. For A₂, A₂A₂ᵀ=diag(0,1,1), the projector onto the e₂,e₃ plane',
 eq('yᵀAAᵀy=‖Aᵀy‖²≥0,<br>rank(AAᵀ)=rank(A)=n&lt;3.')+matrix('A₂A₂ᵀ',[[0,0,0],[0,1,0],[0,0,1]])+'''
<p>The left nullspace N(Aᵀ) has dimension 3−n>0. Any nonzero vector there makes the quadratic form zero, disproving positive definiteness.</p>
<p>In the two-column example, e₁ is that perpendicular direction. The matrix kills e₁ and keeps e₂ and e₃, so it is the orthogonal projector onto the column plane.</p>'''+note('<strong>Completed board arithmetic.</strong> The lecture briefly sketches entries of AAᵀ and then withdraws the unchecked calculation. The displayed diagonal matrix is the completed product for A₂. Its projector interpretation uses A₂’s orthonormal columns; an arbitrary AAᵀ is generally not idempotent. The alternative one-column example has rank 1, so the general conclusion is rank n, rather than always rank 2.'))

add('determinants-and-rectangular-products',773.55,
 'The determinants of AᵀA and AAᵀ need not agree',
 'Determinant multiplicativity cannot be split across rectangular factors.',
 '05-determinant-trap.svg',849,
 'Here det(AᵀA)>0 but det(AAᵀ)=0. For A₂ they are 1 and 0. The rule det(BC)=det B det C requires square factors of the same size',
 eq('det(AᵀA)>0, &nbsp; det(AAᵀ)=0.<br>For A₂: det(I₂)=1 ≠ det(diag(0,1,1))=0.')+'''
<p>Both products are square, so both determinants exist. Their factors A and Aᵀ are rectangular, so those individual determinants are not defined. Applying det(BC)=det B det C to split these products would be invalid.</p>
<p>For square A, both products instead have determinant (det A)². The shape condition is exactly what changes the answer.</p>
<p>The two Gram matrices still share their positive eigenvalues, the squares of the positive singular values. AAᵀ has 3−n additional zero eigenvalues, which force its determinant to vanish.</p>'''+note('<strong>Spectral connection supplied.</strong> The shared nonzero spectrum connects this true/false question with the SVD. Under the original hypotheses, the three statements are: equal determinants, false; AᵀA invertible, true; AAᵀ positive definite, false.'))

add('transpose-system-and-free-variables',865.47,
 'Aᵀy=c has infinitely many solutions for every c',
 'Transposing exchanges the roles of full column rank and full row rank.',
 '06-transpose-solutions.svg',1078,
 'Aᵀ is n×3 with full row rank n, so every c∈Rⁿ is reached. Its nullspace has dimension 3−n>0; the general solution is y=A(AᵀA)⁻¹c+z with z∈N(Aᵀ)',
 eq('rank(Aᵀ)=n ⇒ C(Aᵀ)=Rⁿ,<br>dim N(Aᵀ)=3−n>0,<br>y=A(AᵀA)⁻¹c+z, &nbsp; z∈N(Aᵀ).')+'''
<p>The rows of Aᵀ are the independent columns of A. A pivot in every row ensures existence for every c; the missing pivots among its three columns leave 3−n free variables.</p>
<p>For A₂, the equation is simply (y₂,y₃)ᵀ=(c₁,c₂)ᵀ. Every solution has the form y=(t,c₁,c₂)ᵀ with arbitrary real t.</p>
<p>The solution set is an affine translate of the left nullspace of A. When n=1 it is a plane; when n=2 it is a line.</p>'''+note('<strong>Particular solution supplied.</strong> Multiplying A(AᵀA)⁻¹c by Aᵀ verifies the displayed formula. It is the minimum-norm solution, because it lies in C(A), perpendicular to the added vector z. The lecture proves existence and infinitely many solutions through rank and nullity.'))

add('multiplication-as-column-combination',1093.63,
 'Read a solution directly from the column coefficients',
 'For A=[v₁ v₂ v₃], multiplying by x combines its columns.',
 '07-column-combination.svg',1162,
 'A(1,−1,1)ᵀ=v₁−v₂+v₃. This supplies a solution without elimination; uniqueness requires an additional independent-column hypothesis',
 eq('A=[v₁ v₂ v₃],<br>Ax=x₁v₁+x₂v₂+x₃v₃,<br>Ax=v₁−v₂+v₃ ⇒ one solution is x=(1,−1,1)ᵀ.')+'''
<p>The coefficients of the requested linear combination are already the input vector. No assumption about the independence of the columns is needed to verify this solution.</p>
<p>If the columns are independent, this is the unique solution. If the nullspace is nontrivial, there are other coefficient vectors giving the same combination.</p>'''+note('<strong>New problem.</strong> The three-column matrix in this section is separate from the earlier matrix with n&lt;3. Each exam problem introduces its own hypotheses.'))

add('a-column-relation-destroys-uniqueness',1163.55,
 'A nontrivial column relation gives a null vector',
 'Once one solution exists, an entire nullspace translate exists.',
 '08-nullspace-family.svg',1276,
 'If v₁−v₂+v₃=0, then z=(1,−1,1)ᵀ is a nonzero null vector. Every consistent Ax=b has the distinct solutions xₚ+tz',
 eq('v₁−v₂+v₃=0 ⇒ Az=0, &nbsp; z=(1,−1,1)ᵀ≠0.<br>Axₚ=b ⇒ A(xₚ+tz)=b for every t∈R.')+'''
<p>The coefficients form a nonzero vector even if one or more columns happen to be zero. This proves dependence and shows that rank A≤2.</p>
<p>For the homogeneous right-hand side, both x=0 and x=z are solutions. For a general consistent right-hand side, adding any multiple of z leaves the output unchanged.</p>'''+note('<strong>Consistency qualification.</strong> A nonzero nullspace rules out a unique solution. It does not make every right-hand side solvable. A system can still have no solutions; when it has one, it has infinitely many. The displayed line is a family within the solution set, and equals the whole set only if N(A)=span{z}.'))

add('orthonormal-columns-and-nearest-point',1293.62,
 'The closest combination of v₁,v₂ to v₃ is zero',
 'This independent part of the question assumes the three vectors are orthonormal.',
 '09-perpendicular-projection.svg',1409,
 'If v₁,v₂,v₃ are orthonormal, then ‖v₃−av₁−bv₂‖²=1+a²+b², minimized uniquely at a=b=0. The projection onto span{v₁,v₂} is zero',
 eq('vᵢᵀvⱼ=δᵢⱼ,<br>‖v₃−av₁−bv₂‖²=1+a²+b²≥1.<br>Closest vector: 0v₁+0v₂=0.')+'''
<p>The vector v₃ is perpendicular to the entire plane generated by v₁ and v₂. Its perpendicular foot on that plane is the origin.</p>
<p>Writing Q=[v₁ v₂], the projection formula gives QQᵀv₃=Q(0,0)ᵀ=0. The distance from v₃ to the plane is 1.</p>'''+note('<strong>Independent hypotheses.</strong> Orthonormal columns cannot satisfy the nontrivial relation from the preceding part. The lecture explicitly discards that part before introducing orthonormality. The norm expansion supplies a direct proof of the closest-point claim.'))

add('markov-eigenvalues-from-structure',1425.11,
 'Find the Markov eigenvalues from dependence, column sums, and trace',
 'Three structural observations replace a cubic determinant.',
 '10-markov-eigenvalues.svg',1540,
 'The column-stochastic matrix A=[.2 .4 .3;.4 .2 .3;.4 .4 .4] has c₁+c₂=2c₃, column sums 1, and trace .8. Its eigenvalues are 0, 1, and −.2',
 matrix('A',MARKOV)+eq('c₁+c₂−2c₃=0 ⇒ λ=0.<br>1ᵀA=1ᵀ ⇒ λ=1.<br>tr A=0.8 ⇒ remaining λ=−0.2.')+'''
<p>The column relation gives the right null vector (1,1,−2)ᵀ. Since the columns sum to one, the all-ones vector is a right eigenvector of Aᵀ, or equivalently a left eigenvector of A. A and Aᵀ have the same characteristic polynomial, so 1 is also an eigenvalue of A.</p>
<p>The sum of the three eigenvalues, counted with algebraic multiplicity, is the trace 0.2+0.2+0.4=0.8. The remaining value must therefore be −0.2.</p>'''+note('<strong>Convention clarified.</strong> This lecture uses column-stochastic matrices and column population vectors, uₖ₊₁=Auₖ. Column sums of one identify a left eigenvector; they do not imply that the all-ones vector is a right eigenvector of A.'))

add('powers-and-decaying-modes',1546.27,
 'Only the eigenvalue-one component survives',
 'Distinct eigenvalues give an eigenbasis and an explicit power formula.',
 '11-markov-modes.svg',1708,
 'For u₀=(0,10,0)ᵀ, an added complete decomposition is u₀=2(1,1,−2)ᵀ+(3,3,4)ᵀ−5(1,−1,0)ᵀ. For k≥1, uₖ=(3,3,4)ᵀ−5(−1/5)ᵏ(1,−1,0)ᵀ',
 eq('x₀=(1,1,−2)ᵀ, &nbsp; Ax₀=0,<br>x₁=(3,3,4)ᵀ, &nbsp; Ax₁=x₁,<br>x₋=(1,−1,0)ᵀ, &nbsp; Ax₋=−x₋/5.')+eq('u₀=2x₀+x₁−5x₋,<br>uₖ=x₁−5(−1/5)ᵏx₋ &nbsp; (k≥1).')+'''
<p>The zero eigenvalue removes its component after the first step. The −1/5 component changes sign at each step while its magnitude shrinks by a factor of five. The eigenvalue-one component remains fixed.</p>
<p>The first few populations are u₁=(4,2,4)ᵀ, u₂=(2.8,3.2,4)ᵀ, and u₃=(3.04,2.96,4)ᵀ. They approach the same steady state from alternating sides.</p>'''+note('<strong>Finite-step calculation supplied.</strong> The lecture asks primarily for the limit and leaves the other eigenvectors and coefficients unspecified. The explicit decomposition and early iterates complete that optional calculation. Stating k≥1 avoids any 0⁰ convention at the initial step. Convergence here follows from these eigenvalues and their distinctness; a general Markov matrix can have other unit-modulus modes and need not converge.'))

add('steady-state-and-conserved-total',1725.24,
 'Solve the steady-state equation, then use the conserved total',
 'The right eigenvector gives the proportions; the initial population fixes the scale.',
 '12-markov-steady-state.svg',1900,
 'Solving (A−I)x=0 gives span{(3,3,4)ᵀ}. Column sums preserve the total 10, so the limiting population is (3,3,4)ᵀ and the stationary probability vector is (.3,.3,.4)ᵀ',
 eq('(A−I)x=0,<br>−8x+4y+3z=0,<br>4x−8y+3z=0,<br>4x+4y−6z=0.')+'''
<p>The equations have been multiplied by 10. Subtracting the first two gives x=y. Substitution gives 3z=4x, so the eigenvector can be chosen as (3,3,4)ᵀ.</p>'''+eq('1ᵀuₖ₊₁=1ᵀAuₖ=1ᵀuₖ=10,<br>u∞=c(3,3,4)ᵀ, &nbsp; 10c=10 ⇒ c=1.')+'''
<p>Eigenvectors may be rescaled, but the physical population cannot: its entries must still sum to ten. The normalized stationary vector is π=(3/10,3/10,4/10)ᵀ.</p>
<p>For any initial vector with total M, the same decaying-mode argument gives the limit Mπ. In matrix form, Aᵏ approaches π1ᵀ, a rank-one matrix whose columns are all π.</p>'''+note('<strong>Elimination and limit matrix supplied.</strong> The lecture finds (3,3,4)ᵀ after trying a preliminary guess. The short elimination proves the corrected value. The total fixes its coefficient without requiring an orthogonal projection onto this nonsymmetric matrix’s eigenvectors.'))

add('projection-onto-a-line',1919.09,
 'Project onto the line through (4,−3)',
 'An outer product turns the line direction into a two-by-two matrix.',
 '13-line-projector.svg',2007,
 'For a=(4,−3)ᵀ, P=aaᵀ/(aᵀa)=(1/25)[16 −12;−12 9]. It keeps a and kills the perpendicular vector (3,4)ᵀ',
 eq('a=(4,−3)ᵀ, &nbsp; aᵀa=25,<br>P=aaᵀ/(aᵀa).')+matrix('P',P_LINE)+'''
<p>The numerator aaᵀ is a 2×2 outer product. The denominator is the scalar 4²+(−3)²=25. This is the one-column version of A(AᵀA)⁻¹Aᵀ.</p>
<p>Direct checks give Pa=a and P(3,4)ᵀ=0. Hence its eigenvalues are 1 along the line and 0 perpendicular to it; Pᵀ=P and P²=P.</p>'''+note('<strong>Arithmetic completed.</strong> The lecture supplies the formula and leaves the numerical substitution to the class. The displayed matrix and the two vector checks complete it.'))

add('reconstruct-a-matrix-from-eigenpairs',2012.37,
 'Given the eigenpairs, reconstruct A=SΛS⁻¹',
 'The order of the columns of S must match the diagonal of Λ.',
 '14-matrix-from-eigenpairs.svg',2099,
 'With eigenvalue 0 for (1,2)ᵀ and eigenvalue 3 for (2,1)ᵀ, S=[1 2;2 1], Λ=diag(0,3), and A=[4 −2;2 −1]',
 matrix('S',S)+matrix('Λ',[[0,0],[0,3]])+eq('det S=−3≠0,<br>S⁻¹=(1/3)[−1 &nbsp; 2; &nbsp; 2 &nbsp; −1],<br>A=SΛS⁻¹.')+matrix('A',RECONSTRUCTED)+'''
<p>The eigenvectors are independent, so S is invertible. Each column of AS is the corresponding eigenvalue times that column, which is the identity AS=SΛ. Multiplying on the right by S⁻¹ recovers A.</p>
<p>Indeed A(1,2)ᵀ=0 and A(2,1)ᵀ=(6,3)ᵀ=3(2,1)ᵀ. Its trace is 3 and determinant is zero, agreeing with its eigenvalues.</p>'''+note('<strong>Product completed.</strong> Strang leaves the answer in factored form. The explicit inverse and product are supplied here. S⁻¹ is not Sᵀ: these eigenvectors are not orthogonal, and the reconstructed A is not symmetric.'))

add('which-matrices-are-gram-matrices',2103.20,
 'A real BᵀB must be symmetric and positive semidefinite',
 'A nonsymmetric example immediately answers the requested counterexample.',
 '15-gram-obstruction.svg',2155,
 'The nonsymmetric matrix [0 1;0 0] cannot be BᵀB for real B. Symmetry and positive semidefiniteness are both necessary, and together they are sufficient',
 eq('(BᵀB)ᵀ=BᵀB,<br>xᵀBᵀBx=‖Bx‖²≥0.')+matrix('C',[[0,1],[0,0]])+'''
<p>The displayed C is not symmetric, so it cannot have the requested factorization, regardless of the number of rows of the real matrix B with two columns.</p>
<p>Symmetry by itself is not sufficient: diag(1,−1) is symmetric but has a negative quadratic form in the second coordinate direction, so it cannot be BᵀB either.</p>
<p>Conversely, if a real symmetric C has a spectral decomposition C=QΛQᵀ with λᵢ≥0, choose B=Λ¹ᐟ²Qᵀ. Then BᵀB=QΛQᵀ=C. Zero eigenvalues are allowed.</p>'''+note('<strong>Characterization supplied.</strong> The lecture uses failure of symmetry as the quick counterexample. The positivity test and converse explain the full class of real Gram matrices.'))

add('orthogonal-eigenvectors-over-the-complex-numbers',2159.16,
 'A nonsymmetric rotation has orthogonal complex eigenvectors',
 'For complex vectors, orthogonality uses conjugate transpose.',
 '16-complex-eigenvectors.svg',2249,
 'J=[0 −1;1 0] is real, skew-symmetric, and orthogonal. It has eigenvectors z₊=(1,−i)ᵀ and z₋=(1,i)ᵀ for eigenvalues i and −i; z₊ᴴz₋=0',
 matrix('J',[[0,-1],[1,0]])+eq('Jᵀ=−J, &nbsp; JᵀJ=I, &nbsp; J≠Jᵀ,<br>z₊=(1,−i)ᵀ, &nbsp; Jz₊=iz₊,<br>z₋=(1,i)ᵀ, &nbsp; Jz₋=−iz₋,<br>z₊ᴴz₋=1+i²=0; &nbsp; ‖z₊‖²=‖z₋‖²=2.')+'''
<p>Dividing each vector by √2 gives a complex orthonormal eigenbasis. A real skew-symmetric matrix and a real orthogonal matrix are both normal over the complex numbers, so each admits such a basis.</p>
<p>The field matters. If a real 2×2 matrix had a full real orthonormal eigenbasis Q, then A=QΛQᵀ with real diagonal Λ would be symmetric. Thus a nonsymmetric example requires complex eigenvectors in this two-dimensional question.</p>'''+note('<strong>Complex convention made explicit.</strong> Here H means conjugate transpose. The ordinary bilinear product z₊ᵀz₋ equals 2, not zero. J is an explicit choice from the skew-symmetric and rotation families suggested in the lecture. “Has an orthonormal eigenbasis” does not mean that arbitrary choices within a repeated eigenspace are automatically orthogonal.'))

add('least-squares-coefficients-and-normal-equations',2256.27,
 'Recover the line fit from the given least-squares answer',
 'The columns 1 and t encode an intercept and slope.',
 '17-least-squares-system.svg',2349,
 'For A=[1 0;1 1;1 2] and b=(3,4,1)ᵀ, the normal equations [3 3;3 5](ĉ,d̂)ᵀ=(8,6)ᵀ give ĉ=11/3 and d̂=−1',
 matrix('A',FIT_A)+matrix('b',FIT_B)+eq('AᵀA=[3 &nbsp; 3; &nbsp; 3 &nbsp; 5], &nbsp; Aᵀb=(8,6)ᵀ,<br>3ĉ+3d̂=8, &nbsp; 3ĉ+5d̂=6,<br>ĉ=11/3, &nbsp; d̂=−1.')+'''
<p>The rows correspond to t=0,1,2. An exact solution would put all three measured points on the line c+dt. The first two equations would force c=3 and d=1, predicting 5 instead of the third observed value 1, so the exact system is inconsistent.</p>
<p>The independent columns make AᵀA invertible, with determinant 6. The normal equations therefore give the unique coefficient pair minimizing the sum of squared vertical residuals.</p>'''+note('<strong>Normal-equation calculation supplied.</strong> The lecture gives (11/3,−1) as the answer and asks what it means geometrically. The derivation here verifies that given answer. These coefficients are distinct from the three-dimensional fitted vector A x̂.'))

add('fitted-vector-residual-and-line',2354.24,
 'The projected vector contains the three fitted heights',
 'Coefficients, projection, and residual live in different spaces.',
 '18-line-fit.svg',2484,
 'The line is y=11/3−t. Its fitted heights are p=(11/3,8/3,5/3)ᵀ, and e=b−p=(−2/3,4/3,−2/3)ᵀ is perpendicular to both columns. The minimum squared error is 8/3',
 matrix('p',FIT_P)+matrix('e',FIT_E)+eq('p=A x̂, &nbsp; e=b−p,<br>Aᵀe=0, &nbsp; ‖e‖²=8/3,<br>Best line: y=11/3−t.')+'''
<p>The intercept is 11/3 and the slope is −1. At t=0,1,2 the fitted heights are exactly the entries of p. The residuals are vertical differences between the measured heights and that line.</p>
<p>The entries of e sum to zero, and their t-weighted sum is also zero: 4/3+2(−2/3)=0. These are the two normal-equation orthogonality conditions.</p>
<p>For any other coefficient vector x, the residual splits as b−Ax=e+(p−Ax). The two summands are perpendicular, so ‖b−Ax‖²=‖e‖²+‖p−Ax‖². This proves the least-squares minimum geometrically.</p>'''+note('<strong>Residual and error supplied.</strong> The lecture identifies the projection and draws the fitted line. The explicit residual, its squared norm, and the Pythagorean proof complete the calculation. Lowercase p denotes the projected vector; uppercase P=A(AᵀA)⁻¹Aᵀ would denote the 3×3 projection matrix.'))

add('zero-fit-and-the-left-nullspace',2489.93,
 'A nonzero data vector can have the zero least-squares fit',
 'The course closes where the four subspaces meet projection.',
 '19-zero-fit.svg',2558,
 'Every nonzero b̃=t(1,−2,1)ᵀ is perpendicular to both columns of the line-fit matrix. It gives x̂=0 and p=0. The previous residual equals −(2/3)(1,−2,1)ᵀ',
 eq('Aᵀb̃=0 ⇔ b̃∈N(Aᵀ),<br>b̃=t(1,−2,1)ᵀ, &nbsp; t≠0,<br>x̂=(AᵀA)⁻¹Aᵀb̃=0, &nbsp; p=0.')+'''
<p>The two orthogonality equations are b̃₀+b̃₁+b̃₂=0 and b̃₁+2b̃₂=0. Solving gives precisely the one-dimensional space span{(1,−2,1)ᵀ}.</p>
<p>For any line-generated vector Ax, perpendicularity gives ‖b̃−Ax‖²=‖b̃‖²+‖Ax‖². The zero line is therefore the best fit even though the data vector is nonzero. Independent columns ensure its coefficients are uniquely (0,0)ᵀ.</p>
<p>The earlier residual is already a vector in this same left nullspace: e=−(2/3)(1,−2,1)ᵀ. Fitting that residual alone would produce zero. Every data vector separates into its reachable fitted part and its perpendicular residual.</p>'''+note('<strong>Complete family supplied.</strong> The lecture gives the representative (1,−2,1)ᵀ. The solved equations identify every possible nonzero answer and connect it to the previous residual. The remaining original captions preserve Strang’s closing remarks and thanks.')+'''
<aside class="takeaway"><span>The final connection</span><p>Rank tells us what can be reached. Nullspaces explain what can change without changing an output. Orthogonality separates a data vector into its best attainable fit and the error that remains.</p></aside>''')


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-34-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. Recreated mathematics follows the lecture’s exam problems. Completed arithmetic, explicit eigenmode coefficients, proofs, and qualifications are editorial additions identified in the study text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-34-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-34-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-34/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-34-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__=='__main__':main()
