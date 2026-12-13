#!/usr/bin/env python3
"""Build Lecture 22's diagonalization, matrix powers, and Fibonacci reading edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq
from build_lecture18_book import dmat,fraction_matrix

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][21]
FIGURES=ROOT/'book/lecture-22/figures'
A=[[3,1],[1,3]]
S=[[1,-1],[1,1]]
LAMBDA=[[4,0],[0,2]]
SINV_NUM=[[1,1],[-1,1]]
DEFECTIVE=[[2,1],[0,2]]
FIB=[[1,1],[1,0]]
U0=[[1],[0]]
F100=354224848179261915075

def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def radical(sign):return '<mfrac><mrow><mn>1</mn><mo>'+sign+'</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac>'
def cmatrix():
 return '<mrow><mo fence="true" stretchy="true">[</mo><mtable><mtr><mtd><mfrac><mn>1</mn><msqrt><mn>5</mn></msqrt></mfrac></mtd></mtr><mtr><mtd><mfrac><mn>−1</mn><msqrt><mn>5</mn></msqrt></mfrac></mtd></mtr></mtable><mo fence="true" stretchy="true">]</mo></mrow>'

CHAPTERS=[
dict(id='put-eigenvectors-in-columns',start=0,title='Put a full eigenvector basis into the columns of S',
 deck='Diagonalization starts with n independent eigenvectors.',figure='01-eigenvector-matrix.svg',frame=1,frameTime=135,kind='Blackboard setup and hypothesis',
 caption='Let S = [x₁ ··· xₙ], where Axᵢ = λᵢxᵢ and the n eigenvectors are independent. This independence makes S invertible. Board reference: 2:15.',
 notes='''<p>Lecture 21 found eigenvalues and eigenvectors. This lecture puts them to work: collect n independent eigenvectors of an n × n matrix A into</p>'''+eq('S = [x₁ x₂ ··· xₙ], &nbsp; Axᵢ = λᵢxᵢ.')+'''
<p>The columns form a basis, so S is invertible. This hypothesis is what will allow S⁻¹AS to become diagonal.</p>
<p>The eigenvalues need not all be distinct; what matters is having enough independent eigenvectors. Their order in S will determine the matching order of entries in the diagonal eigenvalue matrix.</p>
<aside class="reading-note"><strong>Field and normalization.</strong> Complex eigenvectors are allowed when working over C. A real diagonalization requires a real eigenvector basis. Unit normalization is optional; any nonzero scaling of a chosen column is valid.</aside>'''),
dict(id='read-as-column-by-column',start=138.73,title='Multiplying AS scales each eigenvector column separately',
 deck='AS = SΛ, with matching eigenvalues on the diagonal of Λ.',figure='02-as-equals-s-lambda.svg',frame=2,frameTime=375,kind='Blackboard column multiplication',
 caption='AS = [Ax₁ ··· Axₙ] = [λ₁x₁ ··· λₙxₙ] = SΛ. Right multiplication by a diagonal matrix scales the columns of S. Board reference: 6:15.',
 notes='''<p>Multiply A by S one column at a time. Since each column is an eigenvector,</p>'''+eq('AS = [Ax₁ Ax₂ ··· Axₙ]<br>= [λ₁x₁ λ₂x₂ ··· λₙxₙ].')+'''
<p>Scaling columns is right multiplication by a diagonal matrix:</p>'''+math('<mi>Λ</mi><mo>=</mo>'+mat([['λ₁',0,0],[0,'λ₂',0],[0,0,'λ₃']]),'For three eigenvectors, Lambda is diagonal with lambda1, lambda2, lambda3.')+eq('AS = SΛ.')+'''
<p>The same identity works in size n. Place λᵢ in diagonal position i to match eigenvector column xᵢ.</p>
<p>AS = SΛ itself holds for any collection of eigenvector columns. Independence becomes essential when taking the inverse of S in the next step.</p>'''),
dict(id='the-diagonalization-factorization',start=383.72,title='S⁻¹AS = Λ is equivalent to A = SΛS⁻¹',
 deck='The eigenvector basis turns A into independent scalar multiplications.',figure='03-diagonalization.svg',frame=3,frameTime=545,kind='Blackboard factorization with added numerical example',
 caption='With invertible S, multiply AS = SΛ on the left by S⁻¹ to get S⁻¹AS = Λ, or on the right by S⁻¹ to get A = SΛS⁻¹. The numerical example reuses the symmetric matrix from Lecture 21. Board reference: 9:05.',
 notes='''<p>Since S is invertible, AS = SΛ gives the equivalent formulas</p>'''+eq('S⁻¹AS = Λ, &nbsp; A = SΛS⁻¹.')+'''
<p>This is diagonalization. In eigenvector coordinates, the action is just multiplication by Λ. The factors S⁻¹ and S convert into and out of those coordinates.</p>
<p>For a numerical example from Lecture 21, take</p>'''+typed('<mi>A</mi>',A,'A=[3,1;1,3].')+typed('<mi>S</mi>',S,'S=[1,-1;1,1], with eigenvectors in its columns.')+typed('<mi>Λ</mi>',LAMBDA,'Lambda=[4,0;0,2].')+math('<msup><mi>S</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac>'+mat(SINV_NUM),'S inverse is one half of [1,1;-1,1].')+'''
<aside class="reading-note"><strong>Numerical factorization added.</strong> The lecture derives the general identity before its Fibonacci application. These matrices make the cancellation and powers concrete using an already established example.</aside>'''),
dict(id='what-squaring-does-to-an-eigenpair',start=550.25,title='Squaring A squares each eigenvalue and keeps each original eigenvector',
 deck='Ax = λx implies A²x = λ²x.',figure='04-squaring-eigenpairs.svg',frame=4,frameTime=649,kind='Blackboard eigenpair calculation',
 caption='A²x = A(λx) = λAx = λ²x. Every eigenvector of A remains an eigenvector of A²; the full eigenspaces of A² may be larger if different eigenvalues become equal when squared. Video reference: 10:49.',
 notes='''<p>Start with one eigenpair, without assuming diagonalizability:</p>'''+eq('Ax = λx ⇒ A²x = A(λx) = λAx = λ²x.')+'''
<p>Every original eigenvector is retained, with its multiplier squared. Repeating the argument gives Aᵏx = λᵏx for positive integer k.</p>
<aside class="reading-note"><strong>“The same eigenvectors” qualified.</strong> Squaring can merge eigenvalues and create additional eigendirections. For D = diag(1,−1), the eigenspaces of D are the two coordinate lines, but D² = I, whose eigenvectors are every nonzero vector. The implication from an eigenvector of A to one of A² is always valid; equality of their complete eigenvector sets is not asserted.</aside>'''+typed('<mi>D</mi>',[[1,0],[0,-1]],'D=[1,0;0,-1].')+eq('D² = I.')+'''
'''),
dict(id='powers-cancel-the-inner-factors',start=654.09,title='The inner S⁻¹S factors cancel in every power',
 deck='Aᵏ = SΛᵏS⁻¹ makes large powers manageable.',figure='05-powers-of-a.svg',frame=5,frameTime=845,kind='Blackboard power formula',
 caption='A² = (SΛS⁻¹)(SΛS⁻¹) = SΛ²S⁻¹, and in general Aᵏ = SΛᵏS⁻¹. The outer coordinate changes stay fixed while diagonal entries are raised to the kth power. Board reference: 14:05.',
 notes='''<p>Multiply the factorization by itself:</p>'''+eq('A² = SΛ(S⁻¹S)ΛS⁻¹ = SΛ²S⁻¹,<br>Aᵏ = SΛᵏS⁻¹, &nbsp; k ≥ 1.')+'''
<p>Only the diagonal entries change: Λᵏ has entries λ₁ᵏ, …, λₙᵏ. The two outside factors remain S and S⁻¹. Also A⁰ = I, with the corresponding matrix convention Λ⁰ = I.</p>
<p>For the added symmetric example, multiplication gives the explicit formula</p>'''+math('<msup><mi>A</mi><mi>k</mi></msup><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac>'+mat([['4ᵏ+2ᵏ','4ᵏ−2ᵏ'],['4ᵏ−2ᵏ','4ᵏ+2ᵏ']]),'A to k is one half of [4^k+2^k,4^k-2^k;4^k-2^k,4^k+2^k].')+'''
<p>For example, A² = [10 6; 6 10]. The same expression gives the hundredth power by replacing k with 100, without a chain of repeated full matrix products.</p>
<aside class="reading-note"><strong>Closed matrix formula added.</strong> The displayed entries evaluate the lecture’s power formula for the numerical diagonalization in the previous section.</aside>'''),
dict(id='when-powers-go-to-zero',start=856.29,title='All eigenvalue magnitudes below one make the powers decay',
 deck='For diagonalizable A, Λᵏ → 0 exactly when every |λᵢ| < 1.',figure='06-decay-condition.svg',frame=6,frameTime=970,kind='Blackboard stability criterion and proof scope',
 caption='With a full eigenvector basis, Aᵏ = SΛᵏS⁻¹ → 0 exactly when all |λᵢ| < 1. Absolute values include negative and complex eigenvalues. The scaled numerical example is editorial. Board reference: 16:10.',
 notes='''<p>In the diagonalization formula, S and S⁻¹ are fixed. Thus the powers approach zero precisely when every diagonal entry λᵢᵏ does:</p>'''+eq('For diagonalizable A:<br>Aᵏ → 0 ⇔ |λᵢ| &lt; 1 for every i.')+'''
<p>The magnitude matters, not whether a real eigenvalue is numerically less than 1. For instance, −2 is less than 1 but its powers grow in magnitude. A complex eigenvalue is treated by its modulus.</p>
<p>Scale the numerical example to B = A/8:</p>'''+math('<mi>B</mi><mo>=</mo><mfrac><mn>1</mn><mn>8</mn></mfrac>'+mat(A),'B is one eighth of [3,1;1,3].')+'''
<p>Its eigenvalues are 1/2 and 1/4, so Bᵏ → 0.</p>
<aside class="reading-note"><strong>Hypothesis and scope.</strong> The recording repeatedly keeps the independent-eigenvector hypothesis visible in this proof. The same spectral condition also characterizes decay for general finite square matrices, including defective ones, but extending the proof needs an argument beyond this diagonalization. The scaled example is added.</aside>'''),
dict(id='distinct-eigenvalues-are-enough',start=1019.08,title='Distinct eigenvalues guarantee independent eigenvectors',
 deck='n distinct eigenvalues are sufficient for diagonalization.',figure='07-distinct-eigenvalues.svg',frame=7,frameTime=1196,kind='Blackboard sufficient condition',
 caption='Eigenvectors belonging to distinct eigenvalues are linearly independent. Therefore n distinct eigenvalues provide an invertible eigenvector matrix. This is sufficient, not necessary. Board reference: 19:56.',
 notes='''<p>If all n eigenvalues are distinct, choose one eigenvector for each. These n eigenvectors are automatically independent, so A is diagonalizable.</p>
<p>Over C, the condition gives a complex diagonalization. A real diagonalization follows when all eigenvalues and chosen eigenvectors are real.</p>
<p>Repeated eigenvalues require closer inspection, rather than an automatic negative answer.</p>
<aside class="reading-note"><strong>Proof added.</strong> Suppose a shortest nontrivial dependence Σᵢ₌₁ʳcᵢxᵢ = 0 existed among eigenvectors with distinct eigenvalues. All its coefficients are nonzero and r ≥ 2. Applying A−λᵣI removes its last term and gives a shorter nontrivial dependence, since each remaining coefficient is cᵢ(λᵢ−λᵣ) ≠ 0. This contradiction proves independence. The recording refers the proof to the text.</aside>'''),
dict(id='repeated-eigenvalues-can-be-harmless',start=1202.03,title='The identity has repeated eigenvalues and plenty of eigenvectors',
 deck='Repetition alone does not prevent diagonalization.',figure='08-identity-with-repeats.svg',frame=8,frameTime=1316,kind='Blackboard identity example',
 caption='For Iₙ, the eigenvalue 1 is repeated n times, yet every nonzero vector is an eigenvector. Any basis forms an invertible S, and S⁻¹IₙS = Iₙ. Video reference: 21:56.',
 notes='''<p>The identity matrix is the simplest repeated-eigenvalue example. Its only eigenvalue is 1, with algebraic multiplicity n, but every nonzero vector is an eigenvector.</p>'''+eq('S⁻¹IₙS = Iₙ for every invertible S.')+'''
<p>Any basis can supply the columns of S. The eigenspace is all of the ambient space and has dimension n.</p>
<p>The lecture uses I₁₀ to emphasize the point: ten repeated roots can still come with ten independent eigenvectors. A diagonal matrix is already in the desired diagonal form.</p>
<aside class="reading-note"><strong>Zero excluded.</strong> The recording says “every vector.” The eigenspace includes zero, while eigenvectors are its nonzero members.</aside>'''),
dict(id='a-defective-matrix-blocks-diagonalization',start=1324.82,title='A repeated root can have too few independent eigenvectors',
 deck='For J = [2 1; 0 2], algebraic multiplicity is two and geometric multiplicity is one.',figure='09-defective-example.svg',frame=9,frameTime=1506,kind='Blackboard triangular counterexample',
 caption='det(J−λI) = (2−λ)², but J−2I = [0 1; 0 0] has only the nullspace line span{(1,0)ᵀ}. Repeating that vector would make S singular. Board reference: 25:06.',
 notes='''<p>The triangular matrix</p>'''+typed('<mi>J</mi>',DEFECTIVE,'J=[2,1;0,2].')+eq('det(J − λI) = (2 − λ)²')+'''
<p>has the eigenvalue 2 twice. To find its eigenspace, subtract 2I:</p>'''+typed('<mi>J</mi><mo>−</mo><mn>2</mn><mi>I</mi>',[[0,1],[0,0]],'J-2I=[0,1;0,0].')+'''
<p>The equation forces x₂ = 0, leaving one eigenvector direction, (1,0)ᵀ. The root occurs twice, so its <em>algebraic multiplicity</em> is two. The eigenspace dimension, its <em>geometric multiplicity</em>, is one.</p>
<p>No two independent eigenvectors exist. Using the same direction twice would make S singular, so this J is not diagonalizable.</p>
<aside class="reading-note"><strong>Count dimensions.</strong> “One eigenvector” here means one independent direction, not literally one nonzero vector. The entire line supplies nonzero eigenvectors. In general, diagonalization requires the eigenspace dimensions to sum to n.</aside>'''),
dict(id='a-first-order-difference-system',start=1581.69,title='Repeated multiplication solves uₖ₊₁ = Auₖ',
 deck='After k steps, uₖ = Aᵏu₀.',figure='10-difference-system.svg',frame=10,frameTime=1746,kind='Blackboard evolution equation',
 caption='Given u₀, the first-order vector recurrence uₖ₊₁ = Auₖ gives u₁ = Au₀, u₂ = A²u₀, and uₖ = Aᵏu₀. Video reference: 29:06.',
 notes='''<p>Return to the diagonalizable case. Start with a given vector u₀ and repeatedly multiply by A:</p>'''+eq('uₖ₊₁ = Auₖ,<br>u₁ = Au₀, &nbsp; u₂ = A²u₀,<br>uₖ = Aᵏu₀.')+'''
<p>This is a first-order system of difference equations: “first order” because it relates neighboring steps, and “system” because the unknowns are vector components.</p>
<p>The formula is compact, but diagonalization will reveal exactly how each part of the initial vector evolves. The next lecture will make the analogous connection with differential equations.</p>'''),
dict(id='expand-the-initial-vector',start=1751.52,title='Express u₀ as a combination of eigenvectors, then evolve each part',
 deck='c = S⁻¹u₀ gives the initial eigenvector coordinates.',figure='11-eigenvector-coordinates.svg',frame=11,frameTime=2045,kind='Blackboard solution by independent components',
 caption='If u₀ = Σᵢcᵢxᵢ = Sc, then uₖ = Σᵢcᵢλᵢᵏxᵢ = SΛᵏc = SΛᵏS⁻¹u₀. Each original coefficient acquires the corresponding kth power. Board reference: 34:05.',
 notes='''<p>Because the eigenvectors form a basis, the initial vector has unique coordinates c:</p>'''+eq('u₀ = c₁x₁ + ··· + cₙxₙ = Sc,<br>c = S⁻¹u₀.')+'''
<p>Each eigenvector direction evolves separately. Applying A k times multiplies its contribution by λᵢᵏ:</p>'''+math('<msub><mi>u</mi><mi>k</mi></msub><mo>=</mo><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>c</mi><mi>i</mi></msub><msubsup><mi>λ</mi><mi>i</mi><mi>k</mi></msubsup><msub><mi>x</mi><mi>i</mi></msub>','u_k is the sum from i=1 to n of c_i lambda_i^k x_i.')+eq('uₖ = SΛᵏc = SΛᵏS⁻¹u₀.')+'''
<p>For u₁₀₀, use the hundredth powers of the eigenvalues while retaining the same eigenvectors and the same initial coefficients.</p>
<aside class="reading-note"><strong>Coordinates and normalization.</strong> Unit normalization is not needed. In general c is found using S⁻¹, not by taking separate dot products with unit vectors. The shortcut S⁻¹ = Sᵀ requires an orthonormal eigenvector basis.</aside>'''),
dict(id='the-fibonacci-question',start=2056.03,title='Fibonacci numbers provide a concrete evolution problem',
 deck='F₀ = 0, F₁ = 1, and Fₖ₊₂ = Fₖ₊₁ + Fₖ.',figure='12-fibonacci-sequence.svg',frame=12,frameTime=2185,kind='Blackboard Fibonacci setup',
 caption='The sequence begins 0,1,1,2,3,5,8,13. The question is how fast it grows and how to find F₁₀₀ without performing a hundred separate additions. Board reference: 36:25.',
 notes='''<p>Use the final initial-value convention in the recording:</p>'''+eq('F₀ = 0, &nbsp; F₁ = 1,<br>Fₖ₊₂ = Fₖ₊₁ + Fₖ.')+'''
<p>The sequence begins 0, 1, 1, 2, 3, 5, 8, 13, … . Strang asks for the hundredth Fibonacci number and, more generally, its growth rate.</p>
<p>The scalar recurrence connects three neighboring values, making it second order. Introduce a vector state to turn it into a first-order matrix system.</p>
<aside class="reading-note"><strong>Indexing.</strong> The recording briefly considers starting with 1,1 before fixing F₀ = 0 and F₁ = 1. All formulas and the added exact value below use this final convention.</aside>'''),
dict(id='turn-the-recurrence-into-a-matrix',start=2209.2,title='Store two consecutive Fibonacci numbers in one state vector',
 deck='uₖ = (Fₖ₊₁,Fₖ)ᵀ turns the scalar recurrence into a two-by-two system.',figure='13-fibonacci-state.svg',frame=13,frameTime=2344,kind='Blackboard first-order matrix formulation',
 caption='uₖ₊₁ = [1 1; 1 0]uₖ, with u₀ = (1,0)ᵀ. The first row computes the next sum; the second carries the previous first component into the new second component. Board reference: 39:04.',
 notes='''<p>Define</p>'''+math('<msub><mi>u</mi><mi>k</mi></msub><mo>=</mo>'+mat([['Fₖ₊₁'],['Fₖ']]),'u_k=[F_(k+1);F_k].')+'''
<p>The recurrence and the carry-forward identity give</p>'''+math(mat([['Fₖ₊₂'],['Fₖ₊₁']])+'<mo>=</mo>'+mat(FIB)+mat([['Fₖ₊₁'],['Fₖ']]),'[F_(k+2);F_(k+1)]=[1,1;1,0][F_(k+1);F_k].')+typed('<mi>A</mi>',FIB,'The Fibonacci matrix is A=[1,1;1,0].')+typed('<msub><mi>u</mi><mn>0</mn></msub>',U0,'u0=[F1;F0]=[1;0].')+'''
<p>Thus uₖ = Aᵏu₀. Its second component is Fₖ; its first is Fₖ₊₁. In particular, u₁₀₀ contains F₁₀₁ above F₁₀₀.</p>'''),
dict(id='the-fibonacci-eigenvalues',start=2350.04,title='The characteristic equation is λ² − λ − 1 = 0',
 deck='Its roots are φ = (1+√5)/2 and ψ = (1−√5)/2.',figure='14-fibonacci-eigenvalues.svg',frame=14,frameTime=2584,kind='Blackboard quadratic and roots',
 caption='det(A−λI) = (1−λ)(−λ)−1 = λ²−λ−1. The roots sum to 1 = tr A and multiply to −1 = det A. The notation φ,ψ denotes the lecture’s λ₁,λ₂. Board reference: 43:04.',
 notes='''<p>For the Fibonacci matrix,</p>'''+math(dmat([['1−λ',1],[1,'−λ']])+'<mo>=</mo><msup><mi>λ</mi><mn>2</mn></msup><mo>−</mo><mi>λ</mi><mo>−</mo><mn>1</mn>','det(A-lambda I)=lambda^2-lambda-1.')+'''
<p>Set it to zero and use the quadratic formula:</p>'''+math('<mi>φ</mi><mo>=</mo>'+radical('+')+'<mo>,</mo><mspace width="1em"/><mi>ψ</mi><mo>=</mo>'+radical('−'),'phi=(1+sqrt5)/2, psi=(1-sqrt5)/2.')+eq('φ + ψ = 1, &nbsp; φψ = −1.')+'''
<p>The trace and determinant check both relations. The roots are real and distinct, so the matrix is diagonalizable.</p>
<p>The same polynomial also appears in the original recurrence: substituting a trial sequence Fₖ = λᵏ produces λ² − λ − 1 = 0.</p>
<aside class="reading-note"><strong>Names.</strong> φ, the positive root, is the golden ratio. The recording calls the two roots λ₁ and λ₂. The shorter notation keeps the power formulas readable.</aside>'''),
dict(id='one-component-grows-one-decays',start=2587.39,title='The φ component grows while the ψ component shrinks',
 deck='φ ≈ 1.618 and ψ ≈ −0.618.',figure='15-fibonacci-growth.svg',frame=15,frameTime=2843,kind='Blackboard growth interpretation',
 caption='φ > 1 while |ψ| < 1. Thus the φᵏ contribution grows, whereas the ψᵏ contribution alternates sign and decays. For the stated Fibonacci initial data, the growing coefficient is nonzero. Video reference: 47:23.',
 notes='''<p>The roots have very different magnitudes:</p>'''+eq('φ ≈ 1.618 > 1,<br>ψ ≈ −0.618, &nbsp; |ψ| &lt; 1.')+'''
<p>In an eigenvector expansion, the φ term gains a factor about 1.618 per step, while the ψ term alternates sign and decreases in magnitude.</p>
<p>For the Fibonacci initial values, the growing coefficient is nonzero, so the positive root controls the long-term growth. The exact coefficient will be determined below.</p>
<aside class="reading-note"><strong>Initial-data qualification.</strong> A large eigenvalue controls a particular solution only if the initial vector has a nonzero component in its eigendirection. An initial vector entirely in the ψ eigenspace would decay instead. This distinction is explicit here when interpreting the lecture’s growth discussion.</aside>'''),
dict(id='the-fibonacci-eigenvectors',start=2865.64,title='Each Fibonacci eigenvector can be chosen as (λ,1)ᵀ',
 deck='The eigenvalue equation λ² = λ + 1 checks both components.',figure='16-fibonacci-eigenvectors.svg',frame=16,frameTime=2947,kind='Blackboard eigenvector calculation',
 caption='A(λ,1)ᵀ = (λ+1,λ)ᵀ = λ(λ,1)ᵀ when λ²−λ−1 = 0. Thus S = [φ ψ; 1 1] and Λ = diag(φ,ψ). Their column dot product is φψ+1 = 0. Board reference: 49:07.',
 notes='''<p>The lecture spots a convenient vector for either root:</p>'''+math(mat(FIB)+mat([['λ'],[1]])+'<mo>=</mo>'+mat([['λ+1'],['λ']])+'<mo>=</mo><mi>λ</mi>'+mat([['λ'],[1]]),'A times [lambda;1] equals [lambda+1;lambda], which equals lambda[lambda;1] for a root.')+'''
<p>The equality in the first component is λ + 1 = λ², exactly the characteristic equation. Therefore choose</p>'''+math('<msub><mi>x</mi><mn>1</mn></msub><mo>=</mo>'+mat([['φ'],[1]])+'<mo>,</mo><mspace width="1em"/><msub><mi>x</mi><mn>2</mn></msub><mo>=</mo>'+mat([['ψ'],[1]]),'x1=[phi;1], x2=[psi;1].')+typed('<mi>S</mi>',[['φ','ψ'],[1,1]],'S=[phi,psi;1,1].')+typed('<mi>Λ</mi>',[['φ',0],[0,'ψ']],'Lambda=diag(phi,psi).')+'''
<p>det S = φ − ψ = √5, so S is invertible. The two columns are perpendicular because φψ + 1 = 0, consistent with the symmetry of A. They have not been normalized to unit length.</p>'''),
dict(id='complete-the-fibonacci-formula',start=2954.13,title='The initial vector determines the coefficients and an exact formula',
 deck='c₁ = 1/√5, c₂ = −1/√5 gives Fₖ = (φᵏ−ψᵏ)/√5.',figure='17-fibonacci-completion.svg',frame=17,frameTime=3004,kind='Blackboard coefficient setup with editorial completion',
 caption='The recording sets u₀=(1,0)ᵀ = c₁(φ,1)ᵀ+c₂(ψ,1)ᵀ and leaves the coefficient arithmetic unfinished. Solving gives c₁=1/√5, c₂=−1/√5 and F₁₀₀=354224848179261915075. Board reference: 50:04.',
 notes='''<p>Complete the system set up at the end of the recording:</p>'''+math(mat(U0)+'<mo>=</mo><msub><mi>c</mi><mn>1</mn></msub>'+mat([['φ'],[1]])+'<mo>+</mo><msub><mi>c</mi><mn>2</mn></msub>'+mat([['ψ'],[1]]),'[1;0]=c1[phi;1]+c2[psi;1].')+'''
<p>The second component gives c₁ + c₂ = 0. The first then gives c₁(φ−ψ) = 1. Since φ−ψ = √5,</p>'''+math('<mi>c</mi><mo>=</mo>'+cmatrix(),'The coefficient vector is [1/sqrt5;-1/sqrt5].')+eq('uₖ = [φᵏ(φ,1)ᵀ − ψᵏ(ψ,1)ᵀ]/√5.')+'''
<p>Read the second component to obtain the Fibonacci number:</p>'''+math('<msub><mi>F</mi><mi>k</mi></msub><mo>=</mo><mfrac><mrow><msup><mi>φ</mi><mi>k</mi></msup><mo>−</mo><msup><mi>ψ</mi><mi>k</mi></msup></mrow><msqrt><mn>5</mn></msqrt></mfrac>','F_k=(phi^k-psi^k)/sqrt5.')+eq('F₁₀₀ = 354224848179261915075.')+'''
<p>The shrinking term tends to zero, so Fₖ is asymptotic to φᵏ/√5 and the ratio Fₖ₊₁/Fₖ tends to φ as k increases.</p>
<aside class="reading-note"><strong>Algebra completed.</strong> The recording explicitly stops before finding c₁ and c₂. The coefficient solution, exact Fibonacci formula, integer F₁₀₀, and limiting ratio complete its application. The integer was checked by exact recurrence and exact arithmetic in Q(√5), not by rounding a floating-point power.</aside>
<aside class="takeaway"><span>Diagonalize once, evolve each coordinate</span><p>Find an eigenvector basis, expand the initial vector, and multiply each coefficient by its eigenvalue at every step. Aᵏ = SΛᵏS⁻¹ records that entire process.</p></aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-22-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The diagonalization identities, defective example, difference system, and Fibonacci matrix and eigenvectors follow the lecture. Numerical illustrations, proof qualifications, and the completed coefficients and exact Fibonacci formula are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-22-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-22-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-22/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-22-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
