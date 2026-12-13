#!/usr/bin/env python3
"""Build Lecture 25's symmetric-matrix and positive-definiteness reading edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq
from build_lecture18_book import fraction_matrix,dmat
ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='25')
FIGURES=ROOT/'book/lecture-25/figures'
A=[[5,2],[2,3]]
C=[[3,1],[1,3]]
H=[[2,'i'],['−i',2]]
PPLUS=[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
PMINUS=[[F(1,2),F(-1,2)],[F(-1,2),F(1,2)]]
INDEFINITE=[[1,2],[2,1]]
SWAP=[[0,1],[1,0]]
NEG=[[-1,0],[0,-3]]
OFFNEG=[[2,-1],[-1,2]]
def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def ftyped(label,rows,alt):return math(label+'<mo>=</mo>'+fraction_matrix(rows),alt)
def note(s):return '<aside class="reading-note">'+s+'</aside>'
def chapter(id,start,title,deck,figure,frame,frameTime,kind,caption,notes):return dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=frame,frameTime=frameTime,kind=kind,caption=caption,notes=notes)
CHAPTERS=[
chapter('real-symmetric-matrices',0,'Real symmetric matrices have real eigenvalues and an orthonormal eigenbasis',
 'The defining equation A=Aᵀ has strong consequences for eigenvalues and eigenvectors.',
 '01-symmetric-matrix.svg',1,115,'Blackboard main facts',
 'For a real symmetric matrix A=Aᵀ, all eigenvalues are real and a complete set of eigenvectors can be chosen orthonormal. Board reference: 1:55.',
 typed('<mi>A</mi>',[['a','b'],['b','d']],'A=[a,b;b,d] is a real symmetric two-by-two matrix.')+eq('A=Aᵀ ⇒ λᵢ are real,<br>and the eigenvectors can be chosen as an orthonormal basis.')+'''
<p>Symmetry means aᵢⱼ=aⱼᵢ. The entries on opposite sides of the diagonal match. The lecture’s main result is stronger than diagonalizability alone: the change of coordinates can preserve lengths and angles.</p>
<p>There are two claims to keep together: the eigenvalues are real, and there are enough eigenvectors to form a full orthonormal basis. Even a repeated eigenvalue does not prevent this for a real symmetric matrix.</p>'''),
chapter('orthogonality-and-repeated-eigenvalues',136.33,'Eigenvectors for distinct eigenvalues are orthogonal; repeated ones allow a choice',
 'The identity matrix explains why “can be chosen” is essential.',
 '02-repeated-eigenvalues.svg',2,249,'Blackboard repeated-root qualification with proof added',
 'Every nonzero vector is an eigenvector of I, so arbitrary choices need not be perpendicular. Within a repeated eigenspace one can choose an orthonormal basis; different eigenspaces are already orthogonal. Board reference: 4:09.',
 typed('<mi>I</mi>',[[1,0],[0,1]],'The two-by-two identity matrix has the repeated eigenvalue 1.')+'''
<p>For I, the vectors (1,0)ᵀ and (1,1)ᵀ are both eigenvectors but are not perpendicular. This does not contradict the theorem: we may instead choose (1,0)ᵀ and (0,1)ᵀ.</p>
<p>For distinct real eigenvalues, orthogonality is automatic. If Ax=λx and Ay=μy, symmetry gives</p>'''+eq('λxᵀy = (Ax)ᵀy = xᵀAy = μxᵀy,<br>(λ−μ)xᵀy=0 ⇒ xᵀy=0 when λ≠μ.')+'''
<p>Within a repeated eigenspace, Gram–Schmidt chooses perpendicular unit vectors. It stays inside that eigenspace because linear combinations of eigenvectors for the same eigenvalue remain eigenvectors.</p>'''+note('<strong>Orthogonality proof completed.</strong> The lecture states the distinct-eigenvalue fact and explains the freedom for repeated eigenvalues. The short calculation and Gram–Schmidt connection make those statements explicit.')),
chapter('replace-s-by-an-orthogonal-q',250.16,'Normalize the eigenvectors and replace S by an orthogonal matrix Q',
 'The inverse becomes the transpose: Q⁻¹=Qᵀ.',
 '03-orthogonal-diagonalization.svg',3,411,'Blackboard orthonormal eigenvector matrix',
 'Ordinary diagonalization is A=SΛS⁻¹. A real symmetric matrix admits orthonormal eigenvectors as columns of Q, giving QᵀQ=I and A=QΛQᵀ. Board reference: 6:51.',
 eq('A=SΛS⁻¹,<br>Q=[q₁ ··· qₙ], &nbsp; qᵢᵀqⱼ=δᵢⱼ,<br>Q⁻¹=Qᵀ ⇒ A=QΛQᵀ.')+'''
<p>Scaling an eigenvector to unit length does not change its eigenvalue. Put the chosen perpendicular unit vectors into Q, and put their eigenvalues in the same order in Λ.</p>
<p>Because the eigenbasis is complete, Q is square. Its orthonormal columns give QᵀQ=I, and its transpose is its inverse. Equivalently, AQ=QΛ or QᵀAQ=Λ.</p>
<p>The ordering matters only for bookkeeping: reordering the columns of Q requires the same reordering of Λ’s diagonal.</p>'''),
chapter('the-spectral-theorem',412.01,'The spectral theorem writes A=QΛQᵀ',
 'In principal-axis coordinates, the matrix acts by independent real scalings.',
 '04-spectral-theorem.svg',4,535,'Blackboard spectral theorem with numerical illustration added',
 'QΛQᵀ is visibly symmetric because its transpose is the same product. The added example C=[3 1;1 3] uses eigenvalues 4 and 2 and orthonormal directions (1,1)ᵀ/√2 and (1,−1)ᵀ/√2. Board reference: 8:55.',
 eq('(QΛQᵀ)ᵀ = QΛᵀQᵀ = QΛQᵀ.')+'''
<p>The spectrum is the collection of eigenvalues. The spectral theorem displays both the spectrum and a compatible orthonormal eigenbasis. In mechanics this is also the principal-axis viewpoint: first use Qᵀ to express a vector in the special directions, scale by Λ, then use Q to return.</p>'''+typed('<mi>C</mi>',C,'Added example C=[3,1;1,3].')+math('<mi>Q</mi><mo>=</mo><mfrac><mn>1</mn><msqrt><mn>2</mn></msqrt></mfrac>'+mat([[1,1],[1,-1]]),'Q=one over square root two times [1,1;1,-1].')+typed('<mi>Λ</mi>',[[4,0],[0,2]],'Lambda=diag(4,2).')+'''
<p>Direct multiplication gives C=QΛQᵀ. Thus the theorem is a characterization: a real matrix is symmetric exactly when it admits an orthogonal diagonalization with real diagonal Λ.</p>'''+note('<strong>Numerical illustration added.</strong> The lecture develops this factorization in letters. C is an added example that makes the two principal directions and scalings concrete.')),
chapter('conjugates-preserve-eigenpairs',540.77,'Conjugating an eigenpair gives another eigenpair for a real matrix',
 'Allow λ and x to be complex while proving that symmetry forces λ to be real.',
 '05-conjugate-eigenpairs.svg',5,703,'Blackboard conjugation step',
 'Conjugate Ax=λx to obtain Āx̄=λ̄x̄. For real A, Ā=A, so a nonreal eigenvalue comes with its conjugate and conjugate eigenvector. Board reference: 11:43.',
 eq('Ax=λx ⇒ Āx̄=λ̄x̄,<br>A real ⇒ Ax̄=λ̄x̄.')+'''
<p>A complex conjugate changes a+ib into a−ib. It respects sums and products, so conjugating the whole eigenvector equation conjugates every factor.</p>
<p>This observation does not yet use symmetry. Any nonreal eigenvalues of a real matrix occur in conjugate pairs. For instance, the added rotation matrix</p>'''+typed('<mi>R</mi>',[[0,-1],[1,0]],'R=[0,-1;1,0] is real but not symmetric.')+'''
<p>has eigenvalues i and −i with eigenvectors (1,−i)ᵀ and (1,i)ᵀ. The next step uses symmetry to rule out such nonreal eigenvalues.</p>'''+note('<strong>Rotation check added.</strong> This small example separates the consequences of real entries from the stronger consequences of real symmetry.')),
chapter('symmetry-forces-real-eigenvalues',704.19,'Symmetry makes λx*x and λ̄x*x equal',
 'Use x*=x̄ᵀ, the conjugate transpose of the eigenvector.',
 '06-real-eigenvalue-proof.svg',6,1006,'Blackboard proof with intermediate steps arranged',
 'From Ax=λx, x*Ax=λx*x. Taking the conjugate transpose first gives x*A=λ̄x* when A is real symmetric, hence x*Ax=λ̄x*x. The common positive factor implies λ=λ̄. Board reference: 16:46.',
 eq('Ax=λx ⇒ x*Ax=λx*x,<br>(Ax)*=x*A*=λ̄x*,<br>A*=A ⇒ x*Ax=λ̄x*x.')+'''
<p>The two expressions have the same scalar on the left. Therefore</p>'''+eq('(λ−λ̄)x*x=0.')+'''
<p>An eigenvector is nonzero, and x*x is strictly positive. Cancel that factor to obtain λ=λ̄, so the imaginary part of λ is zero.</p>
<p>For a real symmetric matrix, A*=Āᵀ=Aᵀ=A. This is precisely where the assumptions enter. Conjugating the original equation alone would only produce a conjugate pair.</p>'''+note('<strong>Proof arranged without the false starts.</strong> The recording adjusts which side to multiply and where conjugates belong. These lines give the completed comparison. The original spoken attempts remain unchanged in the transcript.')),
chapter('the-complex-squared-norm',1011.74,'The positive quantity is x*x=Σⱼ|xⱼ|²',
 'Conjugation makes the complex squared norm real and positive for every nonzero vector.',
 '07-complex-norm.svg',7,1269,'Blackboard complex length calculation',
 'For xⱼ=aⱼ+ibⱼ, x̄ⱼxⱼ=aⱼ²+bⱼ². Hence x*x=Σⱼ(aⱼ²+bⱼ²)>0 when x≠0. This is the factor canceled in the real-eigenvalue proof. Board reference: 21:09.',
 eq('(a−ib)(a+ib)=a²+b²,<br>x*x=Σⱼx̄ⱼxⱼ=Σⱼ|xⱼ|²,<br>x≠0 ⇒ x*x>0.')+'''
<p>This is the complex version of Pythagoras. For real vectors, conjugation makes no difference and x*x=xᵀx. For complex vectors, using the ordinary transpose alone can fail badly.</p>'''+typed('<mi>x</mi>',[[1],['i']],'Added example x=[1;i].')+eq('xᵀx = 1+i²=0,<br>x*x = 1+(−i)i=2.')+'''
<p>The nonzero vector (1,i)ᵀ shows why xᵀx cannot be used as the complex squared norm. The conjugate transpose supplies both positivity and the correct eigenvalue argument.</p>'''+note('<strong>Counterexample added.</strong> The lecture derives Σⱼ(aⱼ²+bⱼ²). The vector (1,i)ᵀ demonstrates explicitly why omitting conjugation would invalidate the cancellation.')),
chapter('hermitian-is-the-complex-analogue',1272.07,'For complex matrices, replace symmetry by A*=A',
 'Conjugate symmetry is the Hermitian condition.',
 '08-hermitian-matrices.svg',8,1477,'Blackboard complex analogue with example added',
 'The real-eigenvalue proof works whenever A*=Āᵀ=A. Such matrices are Hermitian. The added H=[2 i;−i 2] is Hermitian with eigenvalues 1 and 3. Board reference: 24:37.',
 eq('A*=Āᵀ, &nbsp; A*=A ⇔ A is Hermitian.')+typed('<mi>H</mi>',H,'H=[2,i;-i,2] is Hermitian.')+'''
<p>The diagonal of a Hermitian matrix is real, and opposite off-diagonal entries are complex conjugates. H*=H, while Hᵀ alone differs from H.</p>
<p>The same proof gives real eigenvalues; the full complex spectral theorem gives an orthonormal eigenbasis in the complex inner product. Its matrix U satisfies U*U=I, and the factorization is A=UΛU*.</p>'''+eq('H(1,i)ᵀ=(1,i)ᵀ,<br>H(1,−i)ᵀ=3(1,−i)ᵀ.')+note('<strong>Name and example supplied.</strong> The lecture identifies Āᵀ=A as the right complex condition. The Hermitian terminology, the two-by-two example, and the unitary factorization state its standard continuation. Complex symmetry Aᵀ=A by itself is not enough.')),
chapter('multiply-columns-by-rows',1480.95,'Expand the spectral factorization into rank-one pieces',
 'Multiplying columns by rows gives A=Σᵢλᵢqᵢqᵢᵀ.',
 '09-rank-one-decomposition.svg',9,1620,'Blackboard column-times-row expansion',
 'In QΛQᵀ, each eigenvector column pairs with its transposed row and eigenvalue: A=λ₁q₁q₁ᵀ+···+λₙqₙqₙᵀ. The numeric pieces for C are added. Board reference: 27:00.',
 eq('A = QΛQᵀ = Σᵢ λᵢqᵢqᵢᵀ.')+'''
<p>The ith column of QΛ is λᵢqᵢ, while the ith row of Qᵀ is qᵢᵀ. Column-times-row multiplication therefore splits A into n matrices, each of rank at most one. The projector qᵢqᵢᵀ always has rank one; its weighted term λᵢqᵢqᵢᵀ has rank one when λᵢ≠0 and is the zero matrix when λᵢ=0.</p>
<p>For the added C=[3 1;1 3] example, define</p>'''+ftyped('<msub><mi>P</mi><mn>1</mn></msub>',PPLUS,'P1=one half [1,1;1,1].')+ftyped('<msub><mi>P</mi><mn>2</mn></msub>',PMINUS,'P2=one half [1,-1;-1,1].')+typed('<mi>C</mi>',C,'C=4P1+2P2=[3,1;1,3].')+eq('C = 4P₁ + 2P₂.')+note('<strong>Pieces evaluated.</strong> These numerical rank-one matrices illustrate the lecture’s symbolic decomposition. Individual eigenvectors within a repeated eigenspace are not unique; grouping their projectors gives the projector onto that eigenspace.')),
chapter('orthogonal-eigenprojectors',1620.49,'Each qᵢqᵢᵀ is an orthogonal projector',
 'The projectors are symmetric, idempotent, and mutually annihilating.',
 '10-eigenprojectors.svg',10,1712,'Blackboard projection interpretation with identities completed',
 'For a unit vector qᵢ, Pᵢ=qᵢqᵢᵀ satisfies Pᵢ²=Pᵢ and Pᵢᵀ=Pᵢ. For i≠j, PᵢPⱼ=0 because qᵢᵀqⱼ=0. The complete basis gives ΣᵢPᵢ=I. Board reference: 28:32.',
 eq('Pᵢ = qᵢqᵢᵀ,<br>Pᵢ² = qᵢ(qᵢᵀqᵢ)qᵢᵀ = Pᵢ,<br>Pᵢᵀ=Pᵢ, &nbsp; PᵢPⱼ=0 for i≠j,<br>ΣᵢPᵢ=QQᵀ=I.')+'''
<p>Pᵢv=qᵢ(qᵢᵀv) extracts the component of v along the ith eigenvector. The spectral decomposition says to project into each perpendicular direction, multiply that component by λᵢ, then add.</p>'''+typed('<mi>v</mi>',[[3],[1]],'Added vector v=[3;1].')+typed('<msub><mi>P</mi><mn>1</mn></msub><mi>v</mi>',[[2],[2]],'P1v=[2;2].')+typed('<msub><mi>P</mi><mn>2</mn></msub><mi>v</mi>',[[1],[-1]],'P2v=[1;-1].')+'''
<p>The added projections sum to v and have zero dot product. For C, their scaled sum is Cv=4(2,2)ᵀ+2(1,−1)ᵀ=(10,6)ᵀ.</p>'''+note('<strong>Identities and vector check completed.</strong> The lecture proves idempotence and describes perpendicular projection pieces. The cross-product, completeness identities, and numerical vector check spell out that description.')),
chapter('why-signs-can-be-easier-than-eigenvalues',1715.22,'Eigenvalue signs can be found without solving a characteristic polynomial',
 'Elimination can answer a sign question even when the eigenvalues are hard to compute.',
 '11-signs-before-values.svg',11,1910,'Lecture numerical-method discussion',
 'The lecture warns against finding a large matrix’s eigenvalues by forming a high-degree characteristic polynomial and computing its roots. Its next step uses symmetric elimination to count eigenvalue signs. Video reference: 31:50.',
 '''<p>Once eigenvalues are known to be real, the next question is whether they are positive, negative, or zero. Often their signs are all an application needs.</p>
<p>The characteristic equation det(A−λI)=0 is a useful exact tool for small examples. The lecture warns that forming a large characteristic polynomial and finding its roots is a poor numerical route: the intermediate polynomial and roots can be sensitive to error.</p>
<p>Elimination, by contrast, can reveal sign counts through a symmetric factorization. This does not mean pivots equal eigenvalues. It means the numbers of positive and negative directions agree.</p>'''+eq('Question: how many λᵢ>0, λᵢ<0, or λᵢ=0?')+note('<strong>Scope.</strong> This is the lecture’s conceptual numerical comparison. The exact-arithmetic sign tests below explain the connection; practical floating-point implementations must also handle pivot selection and near-zero values.')),
chapter('inertia-matches-pivot-sign-counts',1910.27,'Symmetric elimination preserves the counts of positive and negative eigenvalues',
 'For A=LDLᵀ with scalar nonzero pivots, the inertia of A equals the sign counts in D.',
 '12-inertia-and-pivots.svg',12,2017,'Blackboard inertia statement with elimination qualification',
 'The same number of positive pivots and positive eigenvalues occurs for symmetric elimination, and likewise for negative ones. The added [1 2;2 1] has pivots 1,−3 and eigenvalues 3,−1. Board reference: 33:37.',
 eq('A=LDLᵀ, &nbsp; L invertible,<br>xᵀAx = (Lᵀx)ᵀD(Lᵀx).')+'''
<p>The invertible change of variables y=Lᵀx preserves how many independent positive and negative directions the quadratic form has. This is the law of inertia: congruence preserves the counts of positive, negative, and zero eigenvalues.</p>'''+typed('<mi>B</mi>',INDEFINITE,'Added symmetric B=[1,2;2,1].')+typed('<mi>L</mi>',[[1,0],[2,1]],'L=[1,0;2,1].')+typed('<mi>D</mi>',[[1,0],[0,-3]],'D=diag(1,-3).')+eq('Pivots: 1,−3. &nbsp; Eigenvalues: 3,−1.')+'''
<p>There is one positive and one negative value in each list. The lists are not the same, and the claim is about sign counts rather than a term-by-term pairing.</p>'''+note('''<strong>Elimination qualification.</strong> The scalar-pivot statement assumes symmetric elimination can proceed with nonzero pivots and no row exchanges. A nonsingular symmetric matrix such as [0 1;1 0] has a zero first pivot, so this form of the algorithm can break down. Symmetric permutations and a block LDLᵀ factorization handle the general case; count the inertia of the 1×1 and 2×2 blocks of D. An arbitrary row-only swap does not preserve the quadratic form.''')),
chapter('shift-to-count-eigenvalues',2017.49,'Shifting A−tI counts eigenvalues above and below t',
 'The eigenvalues shift to λᵢ−t; the determinant alone only records their product.',
 '13-shift-and-count.svg',13,2098,'Blackboard shifted-inertia idea with numerical checks added',
 'Counting signs for A−tI counts λᵢ>t and λᵢ<t for the original A. For the later lecture matrix [5 2;2 3], the added tests at t=1,4,7 give positive counts 2,1,0. Board reference: 34:58.',
 eq('Ax=λx ⇒ (A−tI)x=(λ−t)x.')+'''
<p>Apply inertia to the shifted symmetric matrix. Its positive count is the number of eigenvalues of A above t; its negative count is the number below t; zero values indicate equality.</p>
<p>Using the lecture’s later A=[5 2;2 3] gives these exact scalar pivots:</p>'''+'''<div class="table-scroll"><table class="case-table"><thead><tr><th>t</th><th>Pivots of A−tI</th><th>Conclusion</th></tr></thead><tbody><tr><td>1</td><td>4, 1</td><td>Both eigenvalues exceed 1.</td></tr><tr><td>4</td><td>1, −5</td><td>One eigenvalue is above 4; one is below.</td></tr><tr><td>7</td><td>−2, −2</td><td>Both eigenvalues are below 7.</td></tr></tbody></table></div>'''+eq('det A = ∏ᵢλᵢ = ∏ᵢdᵢ<br>for elimination without row exchanges.')+'''
<p>The common product does not determine the individual signs. Inertia supplies the stronger counting statement.</p>'''+note('<strong>Shift direction and example made explicit.</strong> The lecture mentions a shift by seven times the identity. Writing A−tI fixes the sign convention: positive eigenvalues of the shifted matrix correspond to original eigenvalues above t. The small table is added.')),
chapter('positive-definite-means-all-positive',2100.93,'A positive definite matrix is symmetric with every eigenvalue positive',
 'Equivalently, xᵀAx>0 for every nonzero real vector x.',
 '14-positive-definiteness.svg',14,2226,'Blackboard definition with quadratic-form equivalence added',
 'The lecture’s positive definite matrices are real symmetric matrices with all λᵢ>0, equivalently all scalar LDLᵀ pivots positive. The quadratic-form criterion follows from the spectral theorem. Video reference: 37:06.',
 eq('A=Aᵀ and λᵢ>0 for every i<br>⇔ xᵀAx>0 for every x≠0.')+'''
<p>To see the equivalence, let y=Qᵀx. Orthogonality makes x≠0 equivalent to y≠0, and</p>'''+eq('xᵀAx = yᵀΛy = Σᵢλᵢyᵢ².')+'''
<p>If every λᵢ is positive, every nonzero y gives a positive sum. Conversely, choose x=qⱼ: then xᵀAx=λⱼ, so positivity for every nonzero vector forces every eigenvalue to be positive.</p>
<p>These strict inequalities exclude zero eigenvalues. Replacing >0 by ≥0 gives positive semidefiniteness for a symmetric matrix, but the strict pivot and leading-minor tests stated here are for positive definiteness.</p>'''+note('<strong>Quadratic-form bridge added.</strong> The lecture introduces the definition through positive eigenvalues and pivots. The formula above explains the meaning of “positive” for all vector directions and links spectral coordinates to elimination.')),
chapter('the-five-two-two-three-example',2226.79,'The lecture example has pivots 5 and 11/5',
 'For A=[5 2;2 3], both pivots are positive, so both eigenvalues are positive.',
 '15-positive-pivots.svg',15,2331,'Blackboard positive-definite example with factorization completed',
 'Eliminate the lower-left 2 using multiplier 2/5: the second pivot is 3−(2/5)2=11/5. Their product is det A=11. Board reference: 38:51.',
 typed('<mi>A</mi>',A,'A=[5,2;2,3].')+eq('d₁=5,<br>d₂=3−(2/5)2=11/5>0,<br>det A=5(11/5)=11.')+ftyped('<mi>L</mi>',[[1,0],[F(2,5),1]],'L=[1,0;2/5,1].')+ftyped('<mi>D</mi>',[[5,0],[0,F(11,5)]],'D=diag(5,11/5).')+eq('A=LDLᵀ.')+'''
<p>Thus A is positive definite without first solving for its eigenvalues. Completing the square checks the same positive directions:</p>'''+eq('xᵀAx = 5x₁²+4x₁x₂+3x₂²<br>=5(x₁+(2/5)x₂)²+(11/5)x₂².')+note('<strong>Factorization and square completion added.</strong> The lecture computes the two positive pivots and their determinant product. The explicit L,D and quadratic form verify why those pivots certify positivity.')),
chapter('the-eigenvalues-are-four-plus-or-minus-root-five',2331.82,'The eigenvalues are 4±√5, with the same positive sign count',
 'Pivots and eigenvalues share their product and sign counts, but not their values.',
 '16-eigenvalues-and-pivots.svg',16,2398,'Blackboard characteristic polynomial and roots',
 'det(A−λI)=λ²−8λ+11, so λ=4±√5. Both roots are positive. Their product 11 agrees with the pivot product 5(11/5), while their values differ. Board reference: 39:58.',
 math(dmat([['5−λ',2],[2,'3−λ']])+'<mo>=</mo><msup><mi>λ</mi><mn>2</mn></msup><mo>−</mo><mn>8</mn><mi>λ</mi><mo>+</mo><mn>11</mn>','det(A-lambda I)=lambda squared minus eight lambda plus eleven.')+math('<msub><mi>λ</mi><mrow><mo>±</mo></mrow></msub><mo>=</mo><mn>4</mn><mo>±</mo><msqrt><mn>5</mn></msqrt>','The eigenvalues are four plus or minus square root five.')+eq('λ₊+λ₋=8=tr A,<br>λ₊λ₋=16−5=11=det A.')+'''
<p>Since √5&lt;4, both eigenvalues are positive. The pivots were 5 and 11/5; the eigenvalues are approximately 6.236 and 1.764. Their products agree, but their sums need not: the trace is the sum of eigenvalues, not generally the sum of elimination pivots.</p>'''+note('''<strong>Differential-equation sign clarified.</strong> Positive definiteness gives growth for u′=Au along every nonzero eigendirection. The decaying system is u′=−Au, whose eigenvalues are −4±√5, both negative. Knowing the signs determines stability only after the sign in the evolution equation is fixed.''')),
chapter('leading-principal-minors-complete-the-test',2399.34,'Test every leading principal determinant, not just det A',
 'For real symmetric A, positive definiteness is equivalent to Δ₁,…,Δₙ all being positive.',
 '17-leading-principal-minors.svg',17,2613,'Blackboard determinant test with terminology clarified',
 'For [5 2;2 3], Δ₁=5 and Δ₂=11 pass. For diag(−1,−3), Δ₁=−1 fails even though det A=3>0. The test uses upper-left leading principal minors, not arbitrary subdeterminants. Board reference: 43:33.',
 eq('Δₖ = det A[1:k,1:k], &nbsp; Δ₀=1,<br>A positive definite ⇔ Δₖ>0 for k=1,…,n.')+'''
<p>This is Sylvester’s criterion for a real symmetric matrix. When the leading minors are nonzero, ordinary elimination without row exchanges gives</p>'''+eq('Δₖ=d₁d₂···dₖ, &nbsp; dₖ=Δₖ/Δₖ₋₁.')+'''
<p>Thus positive leading minors give positive pivots, and positive pivots give positive leading minors. For the lecture example, Δ₁=5 and Δ₂=11, so d₂=11/5.</p>'''+typed('<mi>N</mi>',NEG,'N=diag(-1,-3).')+'''
<p>The lecture’s counterexample has determinant 3, but its first leading minor is −1 and both eigenvalues are negative. A positive determinant alone is not enough.</p>'''+typed('<mi>K</mi>',OFFNEG,'Added positive definite K=[2,-1;-1,2].')+'''
<p>For the added K, the leading minors are 2 and 3, so K is positive definite despite its negative off-diagonal entries. Arbitrary subdeterminants need not be positive: the one-by-one off-diagonal minor here is −1.</p>'''+note('''<strong>“Subdeterminants” specified.</strong> The recording describes determinants “coming down from the left” and tests the first 1×1 and 2×2 blocks. These are the leading principal minors. All principal minors of a positive definite matrix are positive, but the n leading ones already suffice. The statement does not require all arbitrary minors or all entries to be positive.''')+'''
<aside class="takeaway"><span>Three parts of the course meet</span><p>For a real symmetric matrix, positive eigenvalues, positive elimination pivots, positive leading principal minors, and a positive quadratic form are equivalent ways to recognize positive definiteness.</p></aside>'''),
]

def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-25-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The spectral theorem, real-eigenvalue argument, projection decomposition, inertia discussion, and positive-definite example follow the lecture. Added proof steps, numerical illustrations, elimination qualifications, and quadratic-form calculations are identified in the study text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-25-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-25-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-25/manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Built lecture-25-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
