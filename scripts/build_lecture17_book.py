#!/usr/bin/env python3
"""Build Lecture 17's orthogonal-matrix and Gram–Schmidt reading edition."""
from pathlib import Path
from html import escape
import json,re
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][16]
FIGURES=ROOT/'book/lecture-17/figures'
PERM=[[0,0,1],[1,0,0],[0,1,0]]
H2=[[1,1],[1,-1]]
H4=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
RECT=[[1,-2],[2,-1],[2,2]]
COMPLETE=[[1,-2,2],[2,-1,-2],[2,2,1]]
EXAMPLE=[[1,1],[1,0],[1,2]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)
def radmat(rows):
    def entry(v):
        s=str(v).replace('-','−')
        if '/√' in s:
            numerator,rad=s.split('/√');return f'<mfrac><mn>{numerator}</mn><msqrt><mn>{rad}</mn></msqrt></mfrac>'
        if s.startswith('√'):return '<msqrt><mn>'+s[1:]+'</mn></msqrt>'
        return '<mn>'+s+'</mn>'
    return '<mrow><mo fence="true" stretchy="true">[</mo><mtable>'+''.join('<mtr>'+''.join('<mtd>'+entry(v)+'</mtd>' for v in row)+'</mtr>' for row in rows)+'</mtable><mo fence="true" stretchy="true">]</mo></mrow>'

CHAPTERS=[
dict(id='orthonormal-basis',start=0,title='Orthonormal vectors combine perpendicular directions with unit lengths',
 deck='Zero cross-products and unit self-products define the best-behaved basis.',
 figure='01-orthonormal-definition.svg',frame=1,frameTime=163,kind='Blackboard definition',
 caption='The basis vectors qᵢ satisfy qᵢᵀqⱼ = 0 for distinct indices and qᵢᵀqᵢ = 1. Orthogonality concerns the directions; normalization fixes the lengths. Board reference: 2:43.',
 notes='''<p>The lecture moves from orthogonal vectors and subspaces to bases whose vectors are mutually perpendicular and have length one. Write these vectors q₁, …, qₙ.</p>'''+eq('qᵢᵀqⱼ = 0 for i ≠ j, &nbsp; qᵢᵀqᵢ = 1.')+'''
<p>Such a list is <em>orthonormal</em>. The unit-length condition excludes zero vectors, and the perpendicular directions make the list independent.</p>
<p>There are two tasks today: use an orthonormal basis to simplify calculations, then construct one from an arbitrary independent list by Gram–Schmidt.</p>
<aside class="reading-note"><strong>Real inner products.</strong> The lecture works with real vectors. The analogous complex formulas use conjugate transpose.</aside>'''),
dict(id='the-gram-matrix-is-identity',start=163.41,title='Putting the basis into columns gives QᵀQ = I',
 deck='The Gram matrix collects every pairwise dot product.',
 figure='02-identity-gram.svg',frame=2,frameTime=333,kind='Blackboard matrix multiplication',
 caption='The (i, j) entry of QᵀQ is qᵢᵀqⱼ. Thus an m × n matrix with orthonormal columns satisfies QᵀQ = Iₙ, even when it is rectangular. Board reference: 5:33.',
 notes='''<p>Place q₁, …, qₙ into the columns of an m × n matrix Q. The rows of Qᵀ are their transposes, so</p>'''+eq('(QᵀQ)ᵢⱼ = qᵢᵀqⱼ,<br>QᵀQ = Iₙ.')+'''
<p>The diagonal entries are 1 and the off-diagonal entries are zero. This is the simplest possible Gram matrix.</p>
<p>The columns are automatically independent: if Qc = 0, multiply by Qᵀ to obtain c = 0. In particular, n cannot exceed m.</p>
<p>The same identity shows that Q preserves the length of coefficient vectors: ‖Qc‖² = cᵀQᵀQc = ‖c‖².</p>
<aside class="reading-note"><strong>Length identity added.</strong> The lecture derives QᵀQ = I and emphasizes its computational advantages. The two short consequences explain independence and length preservation.</aside>'''),
dict(id='square-orthogonal-matrices',start=333.33,title='A square Q is called an orthogonal matrix',
 deck='For the square case, Qᵀ is the two-sided inverse.',
 figure='03-square-versus-rectangular.svg',frame=3,frameTime=477,kind='Blackboard terminology and inverse',
 caption='If Q is square with orthonormal columns, QᵀQ = I implies Q⁻¹ = Qᵀ and QQᵀ = I. A rectangular matrix with orthonormal columns has a left inverse but no ordinary two-sided inverse. Board reference: 7:57.',
 notes='''<p>The conventional name <em>orthogonal matrix</em> is reserved for a square real matrix with orthonormal columns. Its inverse is especially simple:</p>'''+eq('Q⁻¹ = Qᵀ, &nbsp; QᵀQ = QQᵀ = I.')+'''
<p>Its rows are therefore orthonormal too. A rectangular Q still satisfies QᵀQ = Iₙ, but QQᵀ is an m × m projection onto its column space.</p>
<p>This distinction determines whether transpose undoes the map in both directions or only on the column-space coordinates.</p>'''),
dict(id='permutation-example',start=477.44,title='Permutation matrices provide immediate orthogonal examples',
 deck='Reordering coordinate vectors preserves their pairwise dot products.',
 figure='04-permutation.svg',frame=4,frameTime=583,kind='Blackboard three-by-three example',
 caption='The lecture’s permutation matrix has columns e₂, e₃, and e₁. Its transpose reverses the permutation, and both products give I₃. Board reference: 9:43.',
 notes='''<p>The first concrete example is</p>'''+typed('<mi>Q</mi>',PERM,'Q=[0,0,1;1,0,0;0,1,0].')+'''
<p>Each column is a different coordinate vector, so each has length one and distinct columns have dot product zero.</p>
<p>Transposition gives the inverse permutation. Direct multiplication yields QᵀQ = QQᵀ = I₃. Any permutation of the coordinate columns gives another orthogonal matrix.</p>'''),
dict(id='planar-examples-and-normalization',start=583.03,title='Perpendicular columns still need normalization',
 deck='Columns (1, 1)ᵀ and (1, −1)ᵀ have length √2.',
 figure='05-two-dimensional-examples.svg',frame=5,frameTime=686,kind='Blackboard planar examples',
 caption='The sign matrix H₂ = [1 1; 1 −1] has H₂ᵀH₂ = 2I₂. Divide by √2 to obtain an orthogonal matrix. A trigonometric example gives unit perpendicular columns directly. Board reference: 11:26.',
 notes='''<p>The lecture first uses sine and cosine to form perpendicular unit columns. It then considers the sign pattern</p>'''+typed('<msub><mi>H</mi><mn>2</mn></msub>',H2,'H2=[1,1;1,-1].')+'''
<p>The columns are perpendicular, but their squared lengths are 2. Therefore</p>'''+eq('H₂ᵀH₂ = 2I₂, &nbsp; Q = H₂/√2, &nbsp; QᵀQ = I₂.')+'''
<p>In trigonometric form, the columns (cos θ, sin θ)ᵀ and (−sin θ, cos θ)ᵀ are an orthonormal pair for every real θ.</p>
<aside class="reading-note"><strong>Signs distinguish the transformation.</strong> The normalized symmetric H₂ has determinant −1 and is a reflection. The stated sine/cosine pair forms a rotation with determinant +1. Both are orthogonal; the sign patterns should not be conflated when comparing the lecture’s examples.</aside>'''),
dict(id='four-by-four-sign-pattern',start=686.76,title='Repeat the two-by-two pattern to build a four-by-four orthogonal matrix',
 deck='The block pattern [H₂ H₂; H₂ −H₂] gives mutually perpendicular sign columns.',
 figure='06-four-by-four-pattern.svg',frame=6,frameTime=823,kind='Blackboard block construction',
 caption='The four-by-four sign matrix H₄ has H₄ᵀH₄ = 4I₄, so H₄/2 is orthogonal. These are normalized Hadamard-type sign constructions. Board reference: 13:43.',
 notes='''<p>Repeat H₂ in the four blocks, reversing its signs in the lower-right block:</p>'''+typed('<msub><mi>H</mi><mn>4</mn></msub>',H4,'H4=[1,1,1,1;1,-1,1,-1;1,1,-1,-1;1,-1,-1,1].')+'''
<p>Different columns have dot product zero: their four sign products balance two pluses and two minuses. Each column has squared length 4, so divide by 2.</p>'''+eq('H₄ᵀH₄ = 4I₄, &nbsp; Q = H₄/2.')+'''
<p>A Hadamard matrix is an unnormalized ±1 matrix satisfying HᵀH = nI. The factor 1/√n makes its columns orthonormal.</p>
<aside class="reading-note"><strong>Name and scope.</strong> The caption transcription renders the name imperfectly; the standard name is Hadamard. The recording’s remarks about known sizes are historical. This edition uses the explicitly displayed and verified two-by-two and four-by-four constructions.</aside>'''),
dict(id='rectangular-orthonormal-columns',start=823.16,title='Orthonormal columns also fit inside a rectangular matrix',
 deck='Two perpendicular unit vectors in R³ describe a plane.',
 figure='07-rectangular-example.svg',frame=7,frameTime=1062,kind='Blackboard rectangular example and completion',
 caption='The first two columns of (1/3)[1 −2 2; 2 −1 −2; 2 2 1] form a three-by-two Q with QᵀQ = I₂. Including the third column gives a square orthogonal matrix. Board reference: 17:42.',
 notes='''<p>The lecture’s rectangular example is</p>'''+math('<mi>Q</mi><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+mat(RECT),'Q is one third of [1,-2;2,-1;2,2].')+'''
<p>Each numerator column has squared length 9, and their dot product is −2 − 2 + 4 = 0. Division by 3 makes both lengths one.</p>
<p>The third perpendicular unit column is (2, −2, 1)ᵀ/3. Appending it completes an orthonormal basis of R³:</p>'''+math('<mover><mi>Q</mi><mo>~</mo></mover><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>'+mat(COMPLETE),'Completed square Q is one third of [1,-2,2;2,-1,-2;2,2,1].')+'''
<p>The rectangular Q spans only a plane; the completed square matrix spans all of R³. Both have orthonormal columns, with identity Gram matrices of different sizes.</p>'''),
dict(id='projection-with-orthonormal-columns',start=1062.11,title='Projection simplifies to P = QQᵀ',
 deck='The inverse Gram matrix disappears because QᵀQ = I.',
 figure='08-orthonormal-projector.svg',frame=8,frameTime=1384,kind='Blackboard projection formula',
 caption='P = Q(QᵀQ)⁻¹Qᵀ = QQᵀ. For the rectangular example, P is one ninth of [5 4 −2; 4 5 2; −2 2 8], an editorial evaluation of the lecture’s formula. Board reference: 23:04.',
 notes='''<p>Substitute an orthonormal column basis into the projection formula:</p>'''+eq('P = Q(QᵀQ)⁻¹Qᵀ = QQᵀ.')+'''
<p>The matrix is symmetric and idempotent: Pᵀ = P and P² = Q(QᵀQ)Qᵀ = QQᵀ = P. It fixes each column of Q.</p>
<p>For the preceding three-by-two example, multiplication gives</p>'''+math('<mi>P</mi><mo>=</mo><mfrac><mn>1</mn><mn>9</mn></mfrac>'+mat([[5,4,-2],[4,5,2],[-2,2,8]]),'P is one ninth of [5,4,-2;4,5,2;-2,2,8].')+'''
<p>This is not I₃: it removes the direction (2, −2, 1)ᵀ perpendicular to the plane. If Q is square, its columns span the whole space and QQᵀ = I instead.</p>
<aside class="reading-note"><strong>Matrix product added.</strong> The lecture derives QQᵀ and distinguishes the square case. The explicit three-by-three projector evaluates that formula for its preceding example.</aside>'''),
dict(id='coefficients-are-dot-products',start=1384.63,title='Each projection coefficient is one dot product',
 deck='With orthonormal columns, x̂ = Qᵀb.',
 figure='09-coordinates-and-projection.svg',frame=9,frameTime=1504,kind='Blackboard coefficient simplification',
 caption='The normal equations become x̂ = Qᵀb. The projected vector is p = Σᵢqᵢ(qᵢᵀb); each scalar qᵢᵀb is the coordinate along qᵢ. Board reference: 25:04.',
 notes='''<p>For a general independent basis, the coefficients solve a coupled system involving AᵀA. For an orthonormal basis, the normal equations reduce to</p>'''+eq('QᵀQ x̂ = Qᵀb ⇒ x̂ = Qᵀb.<br>x̂ᵢ = qᵢᵀb, &nbsp; p = Q x̂ = Σᵢ qᵢ(qᵢᵀb).')+'''
<p>The scalar qᵢᵀb is a coordinate. Multiplying it by qᵢ gives the vector component in that direction. Add the perpendicular components to obtain p.</p>
<p>If b lies in the column space, these coordinates reconstruct b exactly. Otherwise, the reconstruction is its closest point in that space, and Qᵀ(b − p) = 0.</p>'''),
dict(id='gram-schmidt-start',start=1504.05,title='Gram–Schmidt starts by keeping the first direction',
 deck='Transform independent a, b, c into perpendicular A, B, C, then normalize.',
 figure='10-gram-schmidt-start.svg',frame=10,frameTime=1749,kind='Blackboard construction and vector picture',
 caption='The first orthogonal vector is A = a. Normalizing gives q₁ = A/‖A‖. The next direction comes from subtracting the projection of b onto A. Board reference: 29:09.',
 notes='''<p>How can an arbitrary independent column list become an orthonormal one? Gram–Schmidt preserves its span while successively removing components in earlier directions.</p>
<p>Strang writes the given vectors as a, b, c and the orthogonal outputs as A, B, C. We also call these outputs u₁, u₂, u₃ to distinguish them from a matrix named A.</p>'''+eq('u₁ = a, &nbsp; q₁ = u₁/‖u₁‖.')+'''
<p>The first input is nonzero because the original list is independent. Keeping its direction changes no span; normalization only changes its length.</p>
<p>Simply normalizing all the original columns would not make their nonzero cross-products vanish. Orthogonalization is the essential extra step.</p>'''),
dict(id='remove-the-first-projection',start=1749.62,title='Subtract b’s component along the first direction',
 deck='The remaining vector is perpendicular to a.',
 figure='11-remove-projection.svg',frame=11,frameTime=2038,kind='Blackboard formula and perpendicularity check',
 caption='B = b − A(Aᵀb)/(AᵀA). Taking Aᵀ times B gives Aᵀb − Aᵀb = 0. The preceding vector picture uses illustrative planar coordinates. Board reference: 33:58.',
 notes='''<p>The second orthogonal vector is the error left after projecting b onto u₁:</p>'''+eq('u₂ = b − u₁(u₁ᵀb)/(u₁ᵀu₁)<br>= b − q₁(q₁ᵀb).')+'''
<p>Check the dot product explicitly:</p>'''+eq('u₁ᵀu₂ = u₁ᵀb − (u₁ᵀu₁)(u₁ᵀb)/(u₁ᵀu₁) = 0.')+'''
<p>If u₂ were zero, b would be a multiple of a, contradicting independence. We may therefore normalize it to q₂ = u₂/‖u₂‖.</p>
<p>We can recover b as its removed component plus u₂, so the first two output directions span exactly the same plane as a and b.</p>'''),
dict(id='remove-two-projections',start=2038.36,title='For the third vector, subtract two perpendicular components',
 deck='Use the orthogonal outputs, rather than the original nonorthogonal inputs.',
 figure='12-third-direction.svg',frame=12,frameTime=2290,kind='Blackboard three-vector construction',
 caption='C = c − A(Aᵀc)/(AᵀA) − B(Bᵀc)/(BᵀB). Since AᵀB = 0, the result is perpendicular to both A and B. Board reference: 38:10.',
 notes='''<p>To make the third vector perpendicular to the first two, subtract its projections onto u₁ and u₂:</p>'''+eq('u₃ = c − u₁(u₁ᵀc)/(u₁ᵀu₁)<br>− u₂(u₂ᵀc)/(u₂ᵀu₂).')+'''
<p>Taking the dot product with u₁ cancels the first projection and kills the second because u₁ᵀu₂ = 0. Taking the dot product with u₂ gives the matching cancellation.</p>
<p>The projection terms work independently because their directions are perpendicular. Replacing u₁ and u₂ by the original nonorthogonal a and b would not give this cancellation.</p>'''+eq('uⱼ = aⱼ − Σᵢ₌₁ʲ⁻¹ qᵢ(qᵢᵀaⱼ),<br>qⱼ = uⱼ/‖uⱼ‖.')+'''
<aside class="reading-note"><strong>General step added.</strong> The sum extends the lecture’s three-vector construction. Independent inputs make every residual nonzero. A zero residual signals dependence and cannot be normalized.</aside>'''),
dict(id='numerical-orthogonalization',start=2290.39,title='Work the example a = (1, 1, 1) and b = (1, 0, 2)',
 deck='The first projection coefficient is 3/3 = 1.',
 figure='13-numerical-example.svg',frame=13,frameTime=2467,kind='Blackboard worked example',
 caption='For a = (1, 1, 1)ᵀ and b = (1, 0, 2)ᵀ, aᵀb = aᵀa = 3. Hence A = a and B = b − a = (0, −1, 1)ᵀ. Board reference: 41:07.',
 notes='''<p>The two input columns form the matrix</p>'''+typed('<mi>A</mi>',EXAMPLE,'A=[1,1;1,0;1,2].')+'''
<p>The first numerator and denominator are both 3:</p>'''+eq('aᵀb = 1 + 0 + 2 = 3,<br>aᵀa = 1 + 1 + 1 = 3.')+math('<msub><mi>u</mi><mn>1</mn></msub><mo>=</mo>'+mat([[1],[1],[1]])+'<mo>,</mo><mspace width="1em"/><msub><mi>u</mi><mn>2</mn></msub><mo>=</mo>'+mat([[0],[-1],[1]]),'u1=[1;1;1], u2=[0;-1;1].')+'''
<p>Indeed u₁ᵀu₂ = 0 − 1 + 1 = 0. The new columns are perpendicular but not yet unit length.</p>'''),
dict(id='normalize-the-example',start=2467.18,title='Divide by √3 and √2 to obtain Q',
 deck='Normalization finishes the construction.',
 figure='14-normalized-example.svg',frame=14,frameTime=2553,kind='Blackboard unit-vector calculation',
 caption='The orthogonal outputs have lengths √3 and √2. Thus q₁ = (1, 1, 1)ᵀ/√3 and q₂ = (0, −1, 1)ᵀ/√2, giving QᵀQ = I₂. Board reference: 42:33.',
 notes='''<p>The squared lengths are ‖u₁‖² = 3 and ‖u₂‖² = 2. Divide each column by its own length:</p>'''+math('<mi>Q</mi><mo>=</mo>'+radmat([['1/√3',0],['1/√3','-1/√2'],['1/√3','1/√2']]),'Q=[1/sqrt3,0;1/sqrt3,-1/sqrt2;1/sqrt3,1/sqrt2].')+'''
<p>The diagonal Gram entries are 3/3 = 1 and 2/2 = 1. The off-diagonal entry is (0 − 1 + 1)/√6 = 0.</p>'''+eq('QᵀQ = I₂.')+'''
<p>The square roots belong in the denominators; dividing by the squared lengths would not create unit vectors.</p>'''),
dict(id='preserve-the-column-space',start=2553.49,title='The basis changes while the column space stays the same',
 deck='The original and orthonormal columns span the same plane in R³.',
 figure='15-same-plane.svg',frame=15,frameTime=2649,kind='Blackboard comparison of A and Q',
 caption='In the numerical example, a = u₁ and b = u₁ + u₂. Rescaling the nonzero outputs does not change their span. The explicit common projector is an editorial computation. Board reference: 44:09.',
 notes='''<p>The new basis is better for calculations, but it describes the same column space:</p>'''+eq('C(A) = span{a,b} = span{u₁,u₂} = C(Q).')+'''
<p>One direction follows from u₁ = a and u₂ = b − a. The reverse direction follows from a = u₁ and b = u₁ + u₂. Nonzero normalization factors leave the span unchanged.</p>
<p>Consequently, the two formulas produce the same projection operator:</p>'''+eq('A(AᵀA)⁻¹Aᵀ = QQᵀ.')+math('<mi>P</mi><mo>=</mo><mfrac><mn>1</mn><mn>6</mn></mfrac>'+mat([[2,2,2],[2,5,-1],[2,-1,5]]),'The common projector is one sixth of [2,2,2;2,5,-1;2,-1,5].')+'''
<aside class="reading-note"><strong>Common projector added.</strong> Both bases have normal vector (−2, 1, 1)ᵀ. Evaluating I − nnᵀ/(nᵀn) gives the displayed matrix and checks that the plane is unchanged.</aside>'''),
dict(id='gram-schmidt-as-qr',start=2649.57,title='Write the whole construction as A = QR',
 deck='The original columns are combinations of the orthonormal columns.',
 figure='16-numerical-qr.svg',frame=16,frameTime=2816,kind='Blackboard factorization with numerical completion',
 caption='For A = [1 1; 1 0; 1 2], Gram–Schmidt gives Q from the preceding example and R = [√3 √3; 0 √2]. The numerical R completes the lecture’s symbolic factorization. Board reference: 46:56.',
 notes='''<p>The first original column is a = √3 q₁. The second is b = √3 q₁ + √2 q₂. Collect these coefficients into a matrix:</p>'''+math('<mi>A</mi><mo>=</mo><mi>Q</mi><mi>R</mi><mo>,</mo><mspace width="1em"/><mi>R</mi><mo>=</mo>'+radmat([['√3','√3'],[0,'√2']]),'A=QR, where R=[sqrt3,sqrt3;0,sqrt2].')+'''
<p>The first column of R reconstructs a; the second reconstructs b. For this thin factorization, A and Q are three-by-two and R is two-by-two.</p>'''+eq('R = QᵀA.')+'''
<aside class="reading-note"><strong>Numerical factor completed.</strong> The recording introduces A = QR and its inner-product entries. The displayed square-root entries evaluate those inner products for the same example.</aside>'''),
dict(id='why-r-is-triangular',start=2816.44,title='R is upper triangular because later directions are unnecessary',
 deck='The jth original column uses only q₁ through qⱼ.',
 figure='17-triangular-factor.svg',frame=17,frameTime=2899,kind='Blackboard closing factorization',
 caption='The entries of R = QᵀA are rᵢⱼ = qᵢᵀaⱼ. When i > j they vanish, since qᵢ is perpendicular to the span of the first j original columns. Board reference: 48:19.',
 notes='''<p>Gram–Schmidt preserves every initial span: span{a₁, …, aⱼ} = span{q₁, …, qⱼ}. Thus the jth input column has the expansion</p>'''+eq('aⱼ = Σᵢ₌₁ʲ qᵢ rᵢⱼ, &nbsp; rᵢⱼ = qᵢᵀaⱼ.')+'''
<p>For i &gt; j, qᵢ is perpendicular to the whole earlier span, so rᵢⱼ = 0. These are exactly the entries below the diagonal.</p>
<p>Choosing qⱼ = uⱼ/‖uⱼ‖ makes rⱼⱼ = ‖uⱼ‖ &gt; 0 for independent input columns. Therefore R is invertible and the factorization preserves the column space.</p>
<aside class="takeaway"><span>Two products with different roles</span><p>QᵀQ = I provides simple coordinates. QQᵀ projects onto the column space. A = QR records how Gram–Schmidt changed the original basis.</p></aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-17-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Definitions, sign patterns, rectangular examples, and Gram–Schmidt vectors follow the lecture. Explicit projectors, the numerical R factor, and general-step consequences are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-17-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-17-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-17/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-17-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
