#!/usr/bin/env python3
"""Build Lecture 18's source-checked determinant reading edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][17]
FIGURES=ROOT/'book/lecture-18/figures'
SWAP=[[0,1],[1,0]]
SCALE=[[1,2],[3,4]]
ADD1=[[1,2],[2,3]]
ADD2=[[3,-1],[2,3]]
ADDSUM=[[4,1],[2,3]]
ELIM=[[2,1],[6,5]]
ELIM_U=[[2,1],[0,2]]
PIVOT=[[0,2,1],[1,3,4],[2,1,0]]
PIVOT_U=[[1,3,4],[0,2,1],[0,0,F(-11,2)]]
SINGULAR=[[1,2,3],[2,4,6],[0,1,1]]
PROD_A=[[1,2],[0,3]]
PROD_B=[[2,0],[1,4]]
PROD_AB=[[4,8],[3,12]]

def dmat(rows):return mat(rows).replace('>[</mo>','>|</mo>').replace('>]</mo>','>|</mo>')
def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def determinant(rows,value,alt):return math(dmat(rows)+'<mo>=</mo><mn>'+str(value).replace('-','−')+'</mn>',alt)
def fraction_matrix(rows):
    def entry(v):
        v=F(v);n=str(v.numerator).replace('-','−')
        return f'<mn>{n}</mn>' if v.denominator==1 else f'<mfrac><mn>{n}</mn><mn>{v.denominator}</mn></mfrac>'
    return '<mrow><mo fence="true" stretchy="true">[</mo><mtable>'+''.join('<mtr>'+''.join('<mtd>'+entry(v)+'</mtd>' for v in row)+'</mtr>' for row in rows)+'</mtable><mo fence="true" stretchy="true">]</mo></mrow>'

CHAPTERS=[
dict(id='a-number-for-a-square-matrix',start=0,title='The determinant associates one number with a square matrix',
 deck='Its zero or nonzero value will detect singularity.',figure='01-square-matrix.svg',frame=1,frameTime=147,kind='Blackboard opening definitions',
 caption='For a square matrix A, det A or |A| denotes its determinant, a scalar. The lecture develops properties that will show det A ≠ 0 exactly when A is invertible. Video reference: 2:27.',
 notes='''<p>The course now concentrates on square matrices. The determinant is a single number associated with an n × n matrix, written det A or |A|.</p>
<p>One number cannot recover all the entries of a matrix. It can, however, answer an important structural question:</p>'''+eq('det A ≠ 0 ⇔ A is invertible,<br>det A = 0 ⇔ A is singular.')+'''
<p>These statements will follow from elimination. The lecture begins with three defining properties, then derives the useful rules from them. Determinants will also prepare the way for eigenvalues.</p>
<aside class="reading-note"><strong>Notation.</strong> Vertical bars around a matrix mean its determinant, not an entrywise absolute value. Determinants here apply to square matrices over the real numbers.</aside>'''),
dict(id='identity-exchanges-and-permutations',start=151.15,title='Start with det I = 1, then track the sign of row exchanges',
 deck='Properties 1 and 2 determine every permutation matrix’s sign.',figure='02-identity-and-exchange.svg',frame=2,frameTime=380,kind='Blackboard first two properties',
 caption='Property 1: det I = 1. Property 2: exchanging two rows reverses the sign. Thus det P = (−1)ˢ for a permutation matrix obtained with s row exchanges. Board reference: 6:20.',
 notes='''<p>The first property fixes the scale:</p>'''+eq('1. det Iₙ = 1.')+'''
<p>The second fixes what happens under a row exchange:</p>'''+eq('2. Exchange two rows ⇒ the determinant changes sign.')+determinant([[1,0],[0,1]],1,'The two-by-two identity has determinant 1.')+determinant(SWAP,-1,'The two-by-two exchange matrix has determinant -1.')+'''
<p>A permutation matrix comes from reordering the rows of I. After s row exchanges, det P = (−1)ˢ: +1 for an even number and −1 for an odd number.</p>
<p>The number of exchanges is not unique. The lecture returns at the end to why its parity must be consistent.</p>'''),
dict(id='scale-one-row',start=446.61,title='A factor in one row comes out once',
 deck='Property 3A scales one row while holding all other rows fixed.',figure='03-one-row-scaling.svg',frame=3,frameTime=503,kind='Blackboard scaling property',
 caption='For one scaled row, |ta tb; c d| = t|a b; c d|. Scaling all n rows would instead contribute tⁿ. Board reference: 8:23.',
 notes='''<p>Multiply a single row by a scalar t. The determinant is multiplied by t, with every other row unchanged:</p>'''+math(dmat([['ta','tb'],['c','d']])+'<mo>=</mo><mi>t</mi>'+dmat([['a','b'],['c','d']]),'Scaling the first row by t scales the determinant by t.')+'''
<p>This is the scaling part of linearity in one row. The statement includes t = 0 and negative t.</p>
<p>For a numerical illustration,</p>'''+determinant(SCALE,-2,'[1,2;3,4] has determinant -2.')+determinant([[5,10],[3,4]],-10,'Scaling only its first row by 5 gives determinant -10.')+'''
<aside class="reading-note"><strong>Numerical illustration added.</strong> The lecture states the symbolic rule. The small numerical example isolates its effect on one row; multiplying every entry of the matrix is a different operation.</aside>'''),
dict(id='add-within-one-row',start=505.56,title='A sum in one row splits into two determinants',
 deck='Property 3B is linearity in each row separately.',figure='04-one-row-addition.svg',frame=4,frameTime=683,kind='Blackboard additivity and warning',
 caption='Hold all but one row fixed: |a+a′ b+b′; c d| = |a b; c d| + |a′ b′; c d|. This does not assert det(A+B) = det A + det B. Board reference: 11:23.',
 notes='''<p>When a row is r + s, split the determinant into two terms. In both terms, copy all the other rows unchanged.</p>'''+math(dmat([['a+a′','b+b′'],['c','d']])+'<mo>=</mo>'+dmat([['a','b'],['c','d']])+'<mo>+</mo>'+dmat([['a′','b′'],['c','d']]),'Additivity holds in one row with the other row unchanged.')+'''
<p>For example, the shared second row (2, 3) gives</p>'''+math(dmat(ADDSUM)+'<mo>=</mo>'+dmat(ADD1)+'<mo>+</mo>'+dmat(ADD2),'[4,1;2,3] has determinant equal to the sum for [1,2;2,3] and [3,-1;2,3].')+eq('10 = −1 + 11.')+'''
<p>Combining scaling and addition makes the determinant linear in each row separately. Row exchanges let the rule apply to any row, not only the first.</p>
<aside class="takeaway"><span>Separate linearity is essential</span><p>Determinants are not additive as functions of whole matrices. Already for two-by-two identities, det(I₂ + I₂) = 4, while det I₂ + det I₂ = 2.</p></aside>
<aside class="reading-note"><strong>Examples added.</strong> The numerical row sum and the identity counterexample illustrate the lecture’s explicit warning.</aside>'''),
dict(id='equal-rows-force-zero',start=696.49,title='Two equal rows force the determinant to vanish',
 deck='Property 4 follows by exchanging those equal rows.',figure='05-equal-rows.svg',frame=5,frameTime=842,kind='Blackboard equal-row argument',
 caption='An exchange of equal rows leaves the matrix unchanged but reverses the determinant’s sign. Thus D = −D, so D = 0. Board reference: 14:02.',
 notes='''<p>Suppose two rows are identical, in any positions of an n × n matrix. Exchange them.</p>
<p>The matrix has not changed, so its determinant is still D. Property 2 says the new determinant is −D. Therefore</p>'''+eq('D = −D ⇒ 2D = 0 ⇒ D = 0.')+'''
<p>The conclusion matches the earlier rank picture: repeated rows are dependent and prevent invertibility.</p>
<p>More generally, if one row is a multiple of another, factor out that multiple and apply the equal-row rule.</p>
<aside class="reading-note"><strong>Consequence added.</strong> Proportional rows are covered by the same argument together with scaling. The zero-row case will also follow directly from Property 3A.</aside>'''),
dict(id='elimination-preserves-the-determinant',start=871.19,title='Subtracting a multiple of another row preserves the determinant',
 deck='Property 5 follows from one-row linearity and the equal-row rule.',figure='06-row-replacement.svg',frame=6,frameTime=1138,kind='Blackboard elimination proof',
 caption='Replacing row k by row k − ℓ row i, with i ≠ k, adds a term −ℓ times a determinant with two equal rows. That term is zero. Board reference: 18:58.',
 notes='''<p>In elimination, replace row k by row k − ℓ row i, where i and k are distinct. By linearity in the changed row,</p>'''+math(dmat([['a','b'],['c−ℓa','d−ℓb']])+'<mo>=</mo>'+dmat([['a','b'],['c','d']])+'<mo>−</mo><mi>ℓ</mi>'+dmat([['a','b'],['a','b']]),'The row replacement changes the determinant by minus ell times a repeated-row determinant.')+'''
<p>The last determinant is zero. Thus the replacement preserves the original determinant. The same proof works in any dimension.</p>
<p>For an added numerical illustration, subtract three times the first row:</p>'''+typed('<mi>A</mi>',ELIM,'A=[2,1;6,5].')+typed('<mi>U</mi>',ELIM_U,'U=[2,1;0,2].')+eq('R₂ ← R₂ − 3R₁; &nbsp; det A = det U = 4.')+'''
<aside class="reading-note"><strong>Track the operation.</strong> Row replacement preserves the determinant. Exchanging rows reverses its sign; scaling a row multiplies it by that scale. The numerical matrices are editorial.</aside>'''),
dict(id='a-zero-row',start=1140.31,title='A zero row gives determinant zero',
 deck='Property 6 uses the scaling rule with t = 0.',figure='07-zero-row.svg',frame=7,frameTime=1282,kind='Blackboard zero-row argument',
 caption='Replace any one row by zero times itself. Property 3A gives a zero determinant. Multiplying an already zero row by 5 also gives D = 5D and hence D = 0. Board reference: 21:22.',
 notes='''<p>Take any matrix whose other rows agree with the ones in question, and multiply the chosen row by zero. Property 3A gives</p>'''+eq('det(…, 0·r, …) = 0·det(…, r, …) = 0.')+'''
<p>This proves the zero-row rule directly. Strang also observes that scaling an already zero row by 5 leaves the matrix unchanged, so D = 5D forces D = 0.</p>
<p>This is the bridge from elimination to singularity: if elimination produces a zero row, the determinant is zero.</p>
<aside class="reading-note"><strong>Rule number clarified.</strong> The recording briefly refers to 3B while returning to t = 0. Scaling a row is Property 3A. The original caption wording is retained.</aside>'''),
dict(id='triangular-determinants',start=1328.71,title='A triangular matrix’s determinant is the product of its diagonal entries',
 deck='Property 7 reduces the remaining calculation to the diagonal.',figure='08-triangular-product.svg',frame=8,frameTime=1442,kind='Blackboard triangular formula',
 caption='For upper triangular U with diagonal d₁, …, dₙ, det U = d₁d₂···dₙ. Entries above the diagonal do not affect this product. Board reference: 24:02.',
 notes='''<p>Elimination reduces the matrix to upper triangular form. The determinant then depends only on the diagonal:</p>'''+math(dmat([['d₁','u₁₂','u₁₃'],[0,'d₂','u₂₃'],[0,0,'d₃']])+'<mo>=</mo><msub><mi>d</mi><mn>1</mn></msub><msub><mi>d</mi><mn>2</mn></msub><msub><mi>d</mi><mn>3</mn></msub>','An upper triangular three-by-three matrix has determinant d1 d2 d3.')+'''
<p>When the diagonal entries are nonzero, row replacements can clear the entries above them, working from the last row upward. The resulting diagonal matrix has the same determinant.</p>
<p>Factor dᵢ out of row i of the diagonal matrix. What remains is I, whose determinant is 1. Thus det U = ∏ᵢdᵢ.</p>
<p>The rule also applies to lower triangular matrices. If a diagonal entry is zero, triangular back substitution has fewer than n pivots; row reduction produces a zero row, giving determinant zero as the product requires.</p>'''),
dict(id='pivots-and-row-exchange-signs',start=1444.77,title='Multiply the pivots and account for every row exchange',
 deck='Elimination computes the determinant without a large expansion.',figure='09-pivots-and-sign.svg',frame=9,frameTime=1672,kind='Blackboard computation rule with added example',
 caption='If elimination uses s row exchanges and row replacements but no row scaling, det A = (−1)ˢ∏ᵢdᵢ. The numerical three-by-three example is added to illustrate the sign. Board reference: 27:52.',
 notes='''<p>Row replacements leave the determinant fixed; each exchange reverses its sign. If PA = LU with L unit lower triangular and U having pivots d₁, …, dₙ, then</p>'''+eq('det A = (−1)ˢ d₁d₂···dₙ,')+'''
<p>where s counts row exchanges. This version assumes no scaling of rows during the elimination.</p>
<p>For a concrete example,</p>'''+typed('<mi>A</mi>',PIVOT,'A=[0,2,1;1,3,4;2,1,0].')+'''
<p>Exchange rows 1 and 2, replace R₃ by R₃ − 2R₁, then replace R₃ by R₃ + (5/2)R₂. This gives</p>'''+math('<mi>U</mi><mo>=</mo>'+fraction_matrix(PIVOT_U),'U=[1,3,4;0,2,1;0,0,-11/2].')+eq('det U = 1·2·(−11/2) = −11,<br>one exchange ⇒ det A = −det U = 11.')+'''
<aside class="reading-note"><strong>Worked computation added.</strong> These numerical matrices illustrate the lecture’s pivot-product rule and its sign correction. If rows are also rescaled, their factors must be tracked separately.</aside>'''),
dict(id='singularity-and-determinants',start=1676.94,title='Zero determinant is exactly the singular case',
 deck='Property 8 follows from the two possible outcomes of elimination.',figure='10-singular-or-invertible.svg',frame=10,frameTime=1868,kind='Blackboard invertibility criterion',
 caption='A singular square matrix reduces to a zero row, hence det A = 0. An invertible matrix has a full set of nonzero pivots, whose signed product is nonzero. Board reference: 31:08.',
 notes='''<p>For a singular square matrix, row reduction yields fewer than n pivots and therefore at least one zero row. Row replacements and exchanges preserve whether the determinant is zero. The zero-row rule gives det A = 0.</p>
<p>For an invertible matrix, elimination with row exchanges produces n nonzero pivots. Their product is nonzero, and changing its sign cannot make it zero.</p>'''+eq('det A = 0 ⇔ rank A &lt; n ⇔ A is singular.<br>det A ≠ 0 ⇔ rank A = n ⇔ A is invertible.')+'''
<p>For example,</p>'''+determinant(SINGULAR,0,'The matrix [1,2,3;2,4,6;0,1,1] has determinant zero.')+'''
<p>The second row is twice the first, so elimination removes it. This numerical example is added to connect the criterion with row dependence.</p>'''),
dict(id='recover-ad-minus-bc',start=1872.1,title='Elimination recovers the familiar formula ad − bc',
 deck='When a ≠ 0, the pivots are a and d − cb/a.',figure='11-two-by-two-formula.svg',frame=11,frameTime=1977,kind='Blackboard two-by-two derivation',
 caption='Subtract (c/a) times the first row from the second. The pivot product is a(d − cb/a) = ad − bc. If a = 0, use a row exchange when c ≠ 0. Board reference: 32:57.',
 notes='''<p>Start with a general two-by-two matrix. If a ≠ 0, elimination gives</p>'''+math(mat([['a','b'],['c','d']])+'<mo>→</mo>'+mat([['a','b'],[0,'d−cb/a']]),'Elimination transforms [a,b;c,d] into [a,b;0,d-cb/a] when a is nonzero.')+eq('det A = a(d − cb/a) = ad − bc.')+'''
<p>This derives the formula from the properties. It does not use the formula to justify the properties.</p>
<p>If a = 0 and c ≠ 0, exchange the rows. The exchanged matrix has determinant cb, so the original has determinant −cb = ad − bc. If a = c = 0, elimination produces a zero row and the determinant is zero, again matching the formula.</p>
<aside class="reading-note"><strong>Zero-pivot cases completed.</strong> The lecture points out the need for an exchange when a = 0. The two remaining cases make explicit why the formula holds without dividing by zero.</aside>'''),
dict(id='determinant-of-a-product',start=1983.13,title='The determinant of a product is the product of determinants',
 deck='Property 9 is multiplicative: det(AB) = (det A)(det B).',figure='12-product-rule.svg',frame=12,frameTime=2100,kind='Blackboard product property',
 caption='For square A and B of the same size, det(AB) = det A · det B. A numerical product is added to illustrate the rule. Board reference: 35:00.',
 notes='''<p>The next property concerns multiplication of two square matrices of the same size:</p>'''+eq('det(AB) = (det A)(det B).')+'''
<p>For an added numerical example,</p>'''+typed('<mi>A</mi>',PROD_A,'A=[1,2;0,3].')+typed('<mi>B</mi>',PROD_B,'B=[2,0;1,4].')+typed('<mi>AB</mi>',PROD_AB,'AB=[4,8;3,12].')+eq('det A = 3, &nbsp; det B = 8,<br>det(AB) = 48 − 24 = 24 = 3·8.')+'''
<aside class="reading-note"><strong>Proof outline added.</strong> The lecture states this rule without a full proof. If A is invertible, reduce A to I using elementary row operations and apply those same operations to AB, which becomes B. Each operation changes both determinants by the same nonzero factor, giving the rule. If A is singular, rank(AB) ≤ rank A &lt; n, so both sides are zero.</aside>'''),
dict(id='determinant-of-the-inverse',start=2101.22,title='Taking an inverse takes the reciprocal determinant',
 deck='Apply the product rule to A⁻¹A = I.',figure='13-inverse-rule.svg',frame=13,frameTime=2249,kind='Blackboard inverse consequence',
 caption='For invertible A, det(A⁻¹) det A = det I = 1, so det(A⁻¹) = 1/det A. The lecture checks A = diag(2,3), with determinant 6 and inverse determinant 1/6. Board reference: 37:29.',
 notes='''<p>When A is invertible, take determinants of A⁻¹A = I:</p>'''+eq('det(A⁻¹) det A = 1,<br>det(A⁻¹) = 1/det A.')+'''
<p>Strang checks the rule on a diagonal example:</p>'''+typed('<mi>A</mi>',[[2,0],[0,3]],'A is diagonal with entries 2 and 3.')+math('<msup><mi>A</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo>'+fraction_matrix([[F(1,2),0],[0,F(1,3)]]),'A inverse is diagonal with entries 1/2 and 1/3.')+eq('det A = 6, &nbsp; det(A⁻¹) = (1/2)(1/3) = 1/6.')+'''
<p>The invertibility condition matters: when det A = 0, A⁻¹ does not exist, and the reciprocal formula cannot be applied.</p>'''),
dict(id='powers-and-whole-matrix-scaling',start=2292.98,title='Squaring A and doubling A affect its determinant differently',
 deck='Products use Property 9; scaling all rows uses Property 3A n times.',figure='14-scaling-and-powers.svg',frame=14,frameTime=2485,kind='Blackboard powers, scaling, and volume analogy',
 caption='det(A²) = (det A)², but det(2A) = 2ⁿdet A for an n-by-n matrix. Doubling all three sides of a box multiplies its volume by 8. Board reference: 41:25.',
 notes='''<p>The product rule immediately gives</p>'''+eq('det(A²) = (det A)².')+'''
<p>Doubling the entire matrix is different. Each of its n rows contains a factor 2, and each factor comes out once:</p>'''+eq('det(2A) = 2ⁿ det A.<br>More generally, det(tA) = tⁿ det A.')+'''
<p>This is why whole-matrix additivity fails: 2A = A + A, but its determinant is generally not twice det A.</p>
<p>The scaling law agrees with volume. Doubling all sides of a three-dimensional box multiplies its volume by 2³ = 8; in n dimensions, the factor is 2ⁿ.</p>
<aside class="reading-note"><strong>General scalar stated.</strong> The lecture works with doubling. The same row argument proves the displayed rule for every real t. Volume is an unsigned magnitude; a determinant can also carry an orientation sign.</aside>'''),
dict(id='transpose-and-column-rules',start=2491.3,title='Transposing preserves the determinant and transfers the rules to columns',
 deck='Property 10: det(Aᵀ) = det A.',figure='15-transpose-and-columns.svg',frame=15,frameTime=2606,kind='Blackboard transpose property and column consequences',
 caption='The transpose has the same determinant. Therefore exchanging columns changes its sign, scaling one column scales it once, column replacement preserves it, and a zero column forces zero. Board reference: 43:26.',
 notes='''<p>The tenth property is</p>'''+eq('det(Aᵀ) = det A.')+'''
<p>For two-by-two matrices, both determinants are ad − bc. In general, the equality means every row rule has a matching column rule: transpose, perform the row operation, and transpose back.</p>
<p>Consequently, exchanging two columns reverses the sign; a factor in one column comes out once; adding a multiple of another column preserves the determinant; and equal columns or a zero column force determinant zero.</p>
<p>Linearity also holds in one column at a time, with all other columns fixed. It remains separate linearity, not additivity in a whole matrix.</p>'''),
dict(id='transpose-proof-with-elimination',start=2613.82,title='Use triangular factors to explain the transpose identity',
 deck='A = LU becomes Aᵀ = UᵀLᵀ, with the same diagonal products.',figure='16-transpose-proof.svg',frame=16,frameTime=2795,kind='Blackboard factorization proof extended',
 caption='In the no-exchange case, det L = det Lᵀ = 1 and det U = det Uᵀ = ∏ᵢdᵢ, so A and Aᵀ have equal determinants. The text also handles row exchanges and singular matrices. Board reference: 46:35.',
 notes='''<p>First suppose elimination needs no row exchanges, so A = LU with L unit lower triangular. Taking the transpose reverses the factors:</p>'''+eq('A = LU, &nbsp; Aᵀ = UᵀLᵀ.')+'''
<p>By the product rule, det A = det L · det U and det Aᵀ = det Uᵀ · det Lᵀ. Both L and Lᵀ have diagonal entries 1; U and Uᵀ have the same diagonal entries. The triangular determinant rule gives equality.</p>
<p>For an invertible matrix requiring row exchanges, PA = LU and A = PᵀLU. Hence</p>'''+eq('Aᵀ = UᵀLᵀP,<br>det A = det Pᵀ · ∏ᵢdᵢ,<br>det Aᵀ = ∏ᵢdᵢ · det P.')+'''
<p>The inverse permutation reverses the same exchanges, so det Pᵀ = det P = (−1)ˢ. If A is singular, Aᵀ has the same rank and both determinants are zero.</p>
<aside class="reading-note"><strong>Cases completed.</strong> The lecture proves the transpose rule using LU while explicitly setting aside some cases. The pivoted and singular arguments complete those cases using earlier rank and permutation facts, without assuming the transpose identity itself.</aside>'''),
dict(id='permutation-parity-and-consistency',start=2819.05,title='A permutation has a definite parity, however it is produced',
 deck='Different exchange sequences must assign the same determinant sign.',figure='17-permutation-parity.svg',frame=17,frameTime=2924,kind='Closing discussion with added parity explanation',
 caption='An odd permutation cannot be obtained by an even number of row exchanges, or conversely. This consistency is necessary for the determinant rules to be well-defined. The inversion-count explanation is added. Video reference: 48:44.',
 notes='''<p>Could seven exchanges and ten exchanges produce the same permutation matrix? If so, Property 2 would assign it both −1 and +1. Strang closes by identifying the hidden fact that prevents this contradiction: a permutation is either odd or even.</p>
<p>One way to see the consistency is to count inversions: pairs of positions i &lt; j whose labels satisfy pᵢ &gt; pⱼ. An adjacent exchange changes that count by one. Exchanging positions i and j can be written as 2(j − i) − 1 adjacent exchanges, an odd number, so every exchange reverses inversion parity.</p>'''+math('<mi>det</mi><mi>P</mi><mo>=</mo><msup><mrow><mo>(</mo><mo>−</mo><mn>1</mn><mo>)</mo></mrow><mi>s</mi></msup><mo>=</mo><msup><mrow><mo>(</mo><mo>−</mo><mn>1</mn><mo>)</mo></mrow><mrow><mi>inv</mi><mo>(</mo><mi>p</mi><mo>)</mo></mrow></msup>','The determinant of P equals (-1) to the number of exchanges, which equals (-1) to the inversion count.')+'''
<p>For example, the order (3, 1, 2) has two inversions, hence positive sign. Every sequence producing it from (1, 2, 3) uses an even number of exchanges.</p>
<aside class="reading-note"><strong>Parity explanation added.</strong> The lecture states that a further algebraic argument is needed. The inversion count supplies a short explanation of why the sign is independent of the chosen exchange sequence.</aside>
<aside class="takeaway"><span>Three defining properties, many consequences</span><p>Normalize at I, reverse sign under an exchange, and use linearity in one row at a time. Elimination then gives the determinant, the singularity test, and the correct pivot-product sign.</p></aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-18-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The three defining properties, elimination rules, diagonal inverse example, and transpose argument follow the lecture. Numerical illustrations, proof completions, and the inversion-count parity explanation are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-18-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-18-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-18/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-18-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
