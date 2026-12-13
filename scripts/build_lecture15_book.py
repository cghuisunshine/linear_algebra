#!/usr/bin/env python3
"""Build Lecture 15's illustrated projection and line-fit reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][14]
FIGURES=ROOT/'book/lecture-15/figures'
FIT_A=[[1,1],[1,2],[1,3]]
FIT_B=[[1],[2],[2]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)

CHAPTERS=[
dict(id='closest-point-on-a-line',start=0,title='The closest point on a line has a perpendicular error',
 deck='Separate the direction a, the projected vector p, and the projection matrix P.',
 figure='01-line-geometry.svg',frame=1,frameTime=190,kind='Blackboard projection triangle',
 caption='Project b onto the line span{a}, with a ≠ 0. The projection p lies on the line, while e = b − p is perpendicular to it. The reconstructed triangle uses an illustrative coordinate example. Board reference: 3:10.',
 notes='''<p>The opening problem is to find the point on the line through a that is closest to b. The line is a one-dimensional vector subspace, so a must be nonzero and every point on it is a scalar multiple of a.</p>'''+eq('p = a x̂, &nbsp; e = b − p = b − a x̂.')+'''
<p>The decisive geometric condition is that the error e is perpendicular to the line. Thus aᵀe = 0.</p>
<p>Why does that perpendicular foot minimize distance? For any other point a t on the line,</p>'''+eq('b − at = e + a(x̂ − t),<br>‖b − at‖² = ‖e‖² + ‖a(x̂ − t)‖².')+'''
<p>The two terms are perpendicular. The squared distance is therefore smallest at t = x̂, where the second term vanishes.</p>
<aside class="reading-note"><strong>Notation and proof.</strong> Lowercase p denotes the projected vector; uppercase P will denote the matrix mapping b to p. The hat marks the best-fit coefficient. The Pythagorean minimum-distance argument expands the lecture’s right-angle explanation.</aside>'''),
dict(id='line-projection-formula',start=194.51,title='Solve one perpendicularity equation for the coefficient',
 deck='x̂ = (aᵀb)/(aᵀa), and p = a x̂.',
 figure='02-line-formulas.svg',frame=2,frameTime=328,kind='Blackboard scalar formula',
 caption='Starting with aᵀ(b − a x̂) = 0 gives (aᵀa)x̂ = aᵀb. Since a ≠ 0, aᵀa is a positive scalar and can be divided out. Board reference: 5:28.',
 notes='''<p>Translate the right angle into a dot-product equation and collect the scalar coefficient:</p>'''+eq('aᵀ(b − a x̂) = 0,<br>(aᵀa)x̂ = aᵀb.')+'''
<p>Because a is nonzero, aᵀa = ‖a‖² is positive. Therefore</p>'''+eq('x̂ = (aᵀb)/(aᵀa),<br>p = a(aᵀb)/(aᵀa).')+'''
<p>The coefficient is a scalar. The projection p has the same number of components as a and b.</p>
<p>For an illustrative numerical check, take a = (1, 2)ᵀ and b = (3, 1)ᵀ. Then aᵀb = aᵀa = 5, so x̂ = 1, p = (1, 2)ᵀ, and e = (2, −1)ᵀ. Indeed, aᵀe = 2 − 2 = 0.</p>
<aside class="reading-note"><strong>Example added.</strong> The lecture develops this part using letters. The coordinate values supply the triangle used in the illustrations. The zero subspace has projection zero, but the displayed quotient requires a nonzero direction vector.</aside>'''),
dict(id='scaling-the-input-and-direction',start=334.87,title='Scaling b scales the answer; scaling a leaves the projected point fixed',
 deck='The projection depends on the line, not on the chosen length of its direction vector.',
 figure='03-scaling.svg',frame=3,frameTime=466,kind='Spoken scaling checks with formulas',
 caption='Replacing b by 2b doubles p. Replacing a by 2a halves x̂ and leaves p unchanged. More generally, any nonzero rescaling of a describes the same line. Video reference: 7:46.',
 notes='''<p>Double b while keeping a fixed. The numerator aᵀb doubles, so both x̂ and p double. This is one instance of the linearity of projection in its input.</p>
<p>Now replace a by c a, with c ≠ 0. The scalar coefficient changes to</p>'''+eq('x̂_new = ((ca)ᵀb)/((ca)ᵀ(ca)) = x̂/c.')+'''
<p>The projected point stays fixed:</p>'''+eq('(ca)x̂_new = (ca)(x̂/c) = a x̂ = p.')+'''
<p>In particular, doubling a or reversing its sign leaves the line and projection unchanged. The coefficient changes because it measures the multiple of the particular direction vector used.</p>'''),
dict(id='line-projection-matrix',start=466.35,title='Collect the factors multiplying b into a matrix',
 deck='The numerator aaᵀ is an outer product; the denominator aᵀa is a scalar.',
 figure='04-rank-one-projector.svg',frame=4,frameTime=580,kind='Blackboard projection matrix',
 caption='p = Pb with P = aaᵀ/(aᵀa). The numerator and denominator cannot cancel: one is a square matrix and the other is a scalar. The numerical matrix uses the editorial direction a = (1, 2)ᵀ. Board reference: 9:40.',
 notes='''<p>The line projection can be written as a linear map:</p>'''+eq('p = Pb, &nbsp; P = aaᵀ/(aᵀa).')+'''
<p>If a and b have m components, P has shape m × m. Its numerator is an m × 1 column times a 1 × m row. Its denominator is a 1 × m row times an m × 1 column, producing one number.</p>
<p>Order matters. The expressions aaᵀ and aᵀa have different shapes and cannot be canceled.</p>
<p>For the illustrative a = (1, 2)ᵀ,</p>'''+math('<mi>P</mi><mo>=</mo><mfrac><mn>1</mn><mn>5</mn></mfrac>'+mat([[1,2],[2,4]]),'P equals one fifth times [1,2;2,4].')+'''
<p>Multiplying this matrix by b = (3, 1)ᵀ produces p = (1, 2)ᵀ, as before. The same matrix works for every input b on this fixed target line.</p>'''),
dict(id='range-and-rank-of-the-projector',start=596.98,title='The projection matrix has column space span{a} and rank one',
 deck='Every output lands on the line, and vectors already on the line stay fixed.',
 figure='05-range-and-rank.svg',frame=5,frameTime=750,kind='Blackboard range argument',
 caption='For nonzero a, P = aaᵀ/(aᵀa) has range span{a} and rank 1. Its nullspace is the perpendicular space {b : aᵀb = 0}. The nullspace statement completes the range picture. Board reference: 12:30.',
 notes='''<p>Every output Pb is a multiple of a, so C(P) is contained in span{a}. Taking b = a gives Pa = a, proving that the full line is attained. Thus</p>'''+eq('C(P) = span{a}, &nbsp; rank P = 1.')+'''
<p>The outer-product formula also shows this directly: every column of P is a scalar multiple of a.</p>
<p>A vector is sent to zero precisely when its coefficient aᵀb/(aᵀa) is zero. Therefore</p>'''+eq('N(P) = {b : aᵀb = 0} = span{a}⊥.')+'''
<aside class="reading-note"><strong>Kernel added.</strong> The lecture identifies the range and rank. The nullspace formula completes the familiar line/perpendicular decomposition for this operator.</aside>'''),
dict(id='symmetric-and-idempotent',start=752.56,title='An orthogonal projector is symmetric and unchanged by squaring',
 deck='Pᵀ = P and P² = P encode the geometry.',
 figure='06-projector-properties.svg',frame=6,frameTime=918,kind='Blackboard symmetry and repeated projection',
 caption='The outer product is symmetric. A second projection leaves the first projected point fixed, so P² = P. Symmetry distinguishes orthogonal projection from a general idempotent map. Board reference: 15:18.',
 notes='''<p>Transposing aaᵀ leaves it unchanged, and the denominator is a scalar. Hence Pᵀ = P.</p>
<p>Project once and the result lies on the target line. Project again and that result stays where it is. Algebraically,</p>'''+eq('P² = a(aᵀa)aᵀ/(aᵀa)² = aaᵀ/(aᵀa) = P.')+'''
<p>The property P² = P is called <em>idempotence</em>. A real square matrix with both Pᵀ = P and P² = P is an orthogonal projector onto its column space.</p>
<p>For the converse, let p = Pb and e = (I − P)b. Then Pe = (P − P²)b = 0. If v = Pz is any vector in C(P), symmetry gives vᵀe = zᵀPᵀe = 0. Thus e is perpendicular to the whole range.</p>
<aside class="reading-note"><strong>Characterization explained.</strong> The lecture identifies symmetry and idempotence as the two key properties. The converse argument explains why both together characterize orthogonal projection; idempotence by itself does not guarantee perpendicular error.</aside>'''),
dict(id='why-project-an-inconsistent-system',start=920.40,title='Replace an unattainable b by the closest attainable right-hand side',
 deck='Solve A x̂ = p, where p is the projection of b onto C(A).',
 figure='07-closest-solvable-system.svg',frame=7,frameTime=1124,kind='Blackboard motivation',
 caption='When b is outside C(A), Ax = b is inconsistent. The projected vector p lies in C(A), so A x̂ = p is solvable and minimizes ‖b − Ax‖. Board reference: 18:44.',
 notes='''<p>The practical reason to project is that Ax = b may have no solution. Every Ax lies in C(A), while the given b may lie outside it.</p>
<p>Choose p to be the closest vector to b inside C(A), then solve</p>'''+eq('A x̂ = p, &nbsp; p = proj_C(A) b.')+'''
<p>This selects a coefficient vector whose attainable output is as close to b as possible. The objective is ordinary Euclidean least squares:</p>'''+eq('minimize ‖b − Ax‖².')+'''
<p>The fitted vector p is unique. If A has dependent columns, different coefficients can give the same fitted vector; the inverse formulas below assume independent columns.</p>'''),
dict(id='project-onto-a-column-space',start=1124.62,title='Describe the target plane with independent columns',
 deck='The basis vectors need not be perpendicular.',
 figure='08-column-plane.svg',frame=8,frameTime=1495,kind='Blackboard plane construction',
 caption='A plane with basis a₁ and a₂ is C(A) for A = [a₁ a₂]. Write its projected point as p = A x̂. The error e = b − p must be perpendicular to the entire plane. Board reference: 24:55.',
 notes='''<p>To describe a plane through the origin, choose two independent vectors a₁ and a₂ as its basis. They do not need to be orthogonal. Collect them as columns:</p>'''+eq('A = [ a₁ a₂ ], &nbsp; p = x̂₁a₁ + x̂₂a₂ = A x̂.')+'''
<p>The same setup works with n independent columns spanning a subspace of Rᵐ. A has shape m × n, the coefficient vector x̂ has n entries, and p and b have m entries.</p>
<p>As on a line, the residual e = b − A x̂ must be perpendicular to the target. Being perpendicular to all the basis columns makes it perpendicular to their entire span.</p>
<aside class="takeaway"><span>Two roles for vectors</span><p>x̂ lists coordinates in the chosen column basis. The projected vector p = A x̂ lives in the original ambient space.</p></aside>'''),
dict(id='derive-the-normal-equations',start=1498.49,title='Perpendicular error gives one equation per column',
 deck='Aᵀ(b − A x̂) = 0 combines the column tests.',
 figure='09-normal-equations.svg',frame=9,frameTime=1680,kind='Blackboard orthogonality equations',
 caption='For two basis columns, require a₁ᵀe = 0 and a₂ᵀe = 0. Stacking them gives Aᵀe = 0, or AᵀA x̂ = Aᵀb. The same derivation works for n columns. Board reference: 28:00.',
 notes='''<p>The error e = b − A x̂ is perpendicular to the plane exactly when it is perpendicular to both spanning columns. Thus</p>'''+eq('a₁ᵀ(b − A x̂) = 0,<br>a₂ᵀ(b − A x̂) = 0.')+'''
<p>The rows of Aᵀ are a₁ᵀ and a₂ᵀ. Putting the two equations together gives the matrix equation</p>'''+eq('Aᵀ(b − A x̂) = 0,<br>AᵀA x̂ = Aᵀb.')+'''
<p>For n independent columns, these are n equations for n coefficients. AᵀA is square, symmetric, and invertible by the theorem from Lecture 14.</p>
<p>The geometry also proves optimality. For any alternative x, the residual splits into perpendicular parts:</p>'''+eq('b − Ax = e + A(x̂ − x),<br>‖b − Ax‖² = ‖e‖² + ‖A(x̂ − x)‖² ≥ ‖e‖².')+'''
<aside class="reading-note"><strong>Minimum-distance proof completed.</strong> The lecture derives the equations from the perpendicular error. The final identity makes explicit why their solution is a Euclidean least-squares solution.</aside>'''),
dict(id='projection-and-left-nullspace',start=1680.29,title='The projected part and the error occupy complementary subspaces',
 deck='p is in C(A), while e is in N(Aᵀ).',
 figure='10-orthogonal-decomposition.svg',frame=10,frameTime=1880,kind='Blackboard four-space interpretation',
 caption='Aᵀe = 0 places the error in N(Aᵀ), the orthogonal complement of C(A). Thus b = p + e is the column-space/left-nullspace decomposition. Board reference: 31:20.',
 notes='''<p>The normal equations identify the error’s space:</p>'''+eq('Aᵀe = 0 ⇒ e ∈ N(Aᵀ).')+'''
<p>The fitted vector p = A x̂ belongs to C(A). Lecture 14 showed that these spaces are orthogonal complements in Rᵐ. Consequently every b splits uniquely as</p>'''+eq('b = p + e, &nbsp; p ∈ C(A), &nbsp; e ∈ N(Aᵀ).')+'''
<p>The geometry and the equation agree: e is perpendicular to the entire column space.</p>
<p>Once P is known, the two pieces are p = Pb and e = (I − P)b. The complementary matrix I − P projects onto N(Aᵀ).</p>
<aside class="reading-note"><strong>Complementary projector added.</strong> The lecture locates the error in N(Aᵀ). The expression I − P packages that component of the same decomposition as a second linear map.</aside>'''),
dict(id='solve-for-the-coefficients',start=1883.86,title='Solve the square system for the best-fit coefficients',
 deck='x̂ = (AᵀA)⁻¹Aᵀb when the columns are independent.',
 figure='11-best-fit-coefficients.svg',frame=11,frameTime=1988,kind='Blackboard coefficient formula',
 caption='The coefficient vector has n components. In the one-column case, the inverse of AᵀA reduces to division by the scalar aᵀa. Board reference: 33:08.',
 notes='''<p>With independent columns, the Gram matrix G = AᵀA is invertible. The normal equations therefore give</p>'''+eq('x̂ = (AᵀA)⁻¹Aᵀb.')+'''
<p>The dimensions are (n × n)(n × m)(m × 1), leaving an n-component coefficient vector.</p>
<p>For a single column A = a, the Gram matrix is just the number aᵀa. The formula becomes the earlier quotient x̂ = (aᵀb)/(aᵀa).</p>
<p>If the columns are dependent, the inverse in this expression does not exist. The orthogonal projection still exists; one can choose a basis of the same column space and apply the formula to that independent-column matrix.</p>
<aside class="reading-note"><strong>Scope of the inverse.</strong> Independence is assumed when the lecture describes a basis for the target. It is stated explicitly here so the inverse formula is used under its proper hypothesis.</aside>'''),
dict(id='projection-and-matrix-formulas',start=1988.89,title='Multiply by A to obtain the projected vector and its matrix',
 deck='p = A x̂ and P = A(AᵀA)⁻¹Aᵀ.',
 figure='12-three-formulas.svg',frame=12,frameTime=2140,kind='Blackboard three-formula summary',
 caption='The three answers are the coefficients x̂, the projected vector p = A x̂, and the matrix P = A(AᵀA)⁻¹Aᵀ with p = Pb. P acts in Rᵐ and has shape m × m. Board reference: 35:40.',
 notes='''<p>The coefficients specify a combination of columns. Multiply them by A to obtain the actual projected vector:</p>'''+eq('p = A x̂ = A(AᵀA)⁻¹Aᵀb.')+'''
<p>The factor multiplying b is the projection matrix:</p>'''+eq('P = A(AᵀA)⁻¹Aᵀ, &nbsp; p = Pb.')+'''
<p>For m × n A, P has shape (m × n)(n × n)(n × m) = m × m. Its range is C(A), whose dimension is n under the independent-column assumption.</p>
<p>This is the same construction as projection onto a line. The scalar denominator aᵀa has been replaced by the inverse of the Gram matrix AᵀA.</p>
<aside class="takeaway"><span>Keep the three objects distinct</span><p>x̂ is an n-component coordinate vector. p is an m-component vector in the target subspace. P is the m × m operator that produces p from any input b.</p></aside>'''),
dict(id='do-not-split-a-rectangular-inverse',start=2141.61,title='The inverse of AᵀA cannot generally be split into inverses of its factors',
 deck='AᵀA can be invertible even when rectangular A has no two-sided inverse.',
 figure='13-rectangular-inverse.svg',frame=13,frameTime=2367,kind='Blackboard false simplification and square case',
 caption='The cancellation to I is valid for square invertible A, whose column space is the whole ambient space. In the main rectangular case, A⁻¹ and (Aᵀ)⁻¹ do not exist as two-sided inverses. Board reference: 39:27.',
 notes='''<p>The lecturer deliberately tries an invalid simplification: replace (AᵀA)⁻¹ by A⁻¹(Aᵀ)⁻¹ and cancel everything in P.</p>
<p>The inverse-of-a-product rule requires square invertible factors. Here A is usually tall and rectangular, so the individual two-sided inverses do not exist. The invertible matrix AᵀA must remain intact.</p>
<p>For square invertible A, the simplification is legitimate and gives P = I. That is correct geometrically too: C(A) is the whole space, so every b projects to itself.</p>
<p>For tall full-column-rank A, define L = (AᵀA)⁻¹Aᵀ. Then LA = Iₙ, while AL = P. A left inverse need not be a two-sided inverse.</p>
<aside class="reading-note"><strong>Left-inverse distinction added.</strong> The lecture contrasts rectangular A with the square invertible case. The two products LA and AL explain precisely which cancellation remains valid in the rectangular case.</aside>'''),
dict(id='general-projector-properties',start=2370.04,title='The subspace projector is still symmetric and idempotent',
 deck='Regroup the product around AᵀA to verify P² = P.',
 figure='14-general-properties.svg',frame=14,frameTime=2500,kind='Blackboard transpose and square checks',
 caption='For G = AᵀA, Pᵀ = P and P² = A G⁻¹(AᵀA)G⁻¹Aᵀ = P. A second projection leaves every vector already in C(A) fixed. Board reference: 41:40.',
 notes='''<p>Write G = AᵀA. Since G is symmetric and invertible, G⁻¹ is symmetric too. Transposing P = A G⁻¹Aᵀ therefore returns the same matrix.</p>'''+eq('Pᵀ = P.')+'''
<p>For the square, keep the order and group the middle factors:</p>'''+eq('P² = A G⁻¹ Aᵀ A G⁻¹ Aᵀ<br>= A G⁻¹ G G⁻¹ Aᵀ = A G⁻¹ Aᵀ = P.')+'''
<p>Geometrically, projecting once lands in C(A); projecting again leaves that vector fixed. In particular, PA = A.</p>
<p>The result depends only on C(A), not on the particular basis used for it. Two independent-column matrices spanning the same subspace give the same orthogonal projector.</p>
<aside class="reading-note"><strong>Basis invariance stated.</strong> The lecture checks symmetry and repeated projection. The final observation follows because each b has a unique closest vector in the target subspace.</aside>'''),
dict(id='fit-three-data-points',start=2519.21,title='Fit a line to the three points (1, 1), (2, 2), and (3, 2)',
 deck='The model is b ≈ C + Dt, with intercept C and slope D.',
 figure='15-line-fit-data.svg',frame=15,frameTime=2693,kind='Blackboard data with an illustrative fitted line',
 caption='The corrected data are (1, 1), (2, 2), and (3, 2). The diagram uses the editorial completed fit C = 2/3, D = 1/2; the recording sets up the equations and leaves their numerical solution for Lecture 16. Board reference: 44:53.',
 notes='''<p>The application is fitting a straight line to data that are close to a line but not exactly on one. The lecture’s final, corrected points are</p>'''+eq('(t, b) = (1, 1), (2, 2), (3, 2).')+'''
<p>Use the model C + Dt. The unknown C is the intercept; D is the slope. Because the points are not collinear, no choice makes all three equations exact.</p>
<p>Ordinary least squares chooses C and D to minimize the sum of squared vertical discrepancies between the observed heights and the line.</p>
<aside class="reading-note"><strong>Data correction and preview.</strong> The lecturer briefly says the second height is 1, then corrects it to 2. The equations on the board confirm b = (1, 2, 2)ᵀ. The plotted fitted line uses the explicitly labeled numerical preview in the final section, while the original caption wording is preserved.</aside>'''),
dict(id='write-the-inconsistent-system',start=2694.78,title='Each data point contributes one row to the design matrix',
 deck='The three equations ask for an exact fit that cannot exist.',
 figure='16-design-matrix.svg',frame=16,frameTime=2800,kind='Blackboard line equations',
 caption='C + D = 1, C + 2D = 2, and C + 3D = 2 give A = [1 1; 1 2; 1 3], x = (C, D)ᵀ, and b = (1, 2, 2)ᵀ. Board reference: 46:40.',
 notes='''<p>Substitute t = 1, 2, and 3 into C + Dt and compare with the measured heights:</p>'''+eq('C + D = 1,<br>C + 2D = 2,<br>C + 3D = 2.')+'''
<p>The first two equations would force D = 1 and C = 0, which predicts height 3 at t = 3. The third observation is 2, so the system is inconsistent.</p>
<p>Writing the intended exact fit in matrix form gives</p>'''+math(mat(FIT_A)+mat([['C'],['D']])+'<mo>=</mo>'+mat(FIT_B),'[1,1;1,2;1,3] times [C;D] equals [1;2;2].')+'''
<p>Every row is (1, tᵢ). The constant column controls the intercept and the time column controls the slope. These two columns are independent, so the least-squares coefficient vector will be unique.</p>'''),
dict(id='normal-system-for-the-line-fit',start=2802.13,title='The line-fit problem is ready for the normal equations',
 deck='The recording ends with the setup; the numerical completion is an editorial preview.',
 figure='17-line-fit-normal-system.svg',frame=17,frameTime=2870,kind='Blackboard setup with completed arithmetic',
 caption='For the final A and b, AᵀA = [3 6; 6 14] and Aᵀb = (5, 11)ᵀ. Completing that system gives C = 2/3 and D = 1/2. These arithmetic steps preview the next lecture. Board reference: 47:50.',
 notes='''<p>The original system has no exact solution. The lecture closes by applying the projection framework: solve AᵀA x̂ = Aᵀb for the best-fit coefficients.</p>
<p>For a self-contained arithmetic preview, the two sides are</p>'''+math('<msup><mi>A</mi><mi>T</mi></msup><mi>A</mi><mo>=</mo>'+mat([[3,6],[6,14]])+'<mo>,</mo><mspace width="1em"/><msup><mi>A</mi><mi>T</mi></msup><mi>b</mi><mo>=</mo>'+mat([[5],[11]]),'The normal coefficient matrix is [3,6;6,14], and the right-hand side is [5;11].')+'''
<p>Thus 3C + 6D = 5 and 6C + 14D = 11. Subtract twice the first equation from the second to get 2D = 1, then back substitute:</p>'''+eq('C = 2/3, &nbsp; D = 1/2,<br>best-fit line: b̂(t) = 2/3 + t/2.')+'''
<p>The fitted heights are p = (7/6, 5/3, 13/6)ᵀ, and the residual is e = b − p = (−1/6, 1/3, −1/6)ᵀ. Its entries sum to zero, and their time-weighted sum is zero, exactly as Aᵀe = 0 requires.</p>
<p>The squared residual norm is 1/6. This is the sum of squared vertical errors for the displayed fitted line.</p>
<aside class="reading-note"><strong>Numerical completion added.</strong> The recording ends after identifying A, x, b, and the normal-equation method, saying the next lecture will complete an example. The Gram product, solution, fitted heights, residual, and error total above are editorial calculations using those exact data.</aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-15-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Projection formulas and the final data follow the board. Illustrative coordinates, completed proofs, and the final numerical fit are identified as editorial additions. The recording leaves the numerical fitting calculation for Lecture 16.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-15-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-15-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-15/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-15-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
