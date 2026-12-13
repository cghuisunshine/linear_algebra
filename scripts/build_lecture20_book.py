#!/usr/bin/env python3
"""Build Lecture 20's inverse, Cramer, and signed-volume reading edition."""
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
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][19]
FIGURES=ROOT/'book/lecture-20/figures'
A=[[2,1],[3,4]]
COFACTORS=[[4,-3],[-1,2]]
ADJUGATE=[[4,-1],[-3,2]]
RHS=[[1],[2]]
B1=[[1,1],[2,4]]
B2=[[2,1],[3,2]]
BOX=[[2,0,0],[1,2,0],[0,1,3]]
U=[3,1]
V=[1,2]
TRIANGLE=[[2,1],[5,2],[3,3]]
AUGMENTED=[[2,1,1],[5,2,1],[3,3,1]]

def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def inverse2(label,rows,denominator,alt):
 return math(label+'<mo>=</mo><mfrac><mn>1</mn><mn>'+str(denominator)+'</mn></mfrac>'+mat(rows),alt)

CHAPTERS=[
dict(id='recognize-the-two-by-two-inverse',start=0,title='Recognize cofactors inside the familiar two-by-two inverse',
 deck='The determinant is the denominator; cofactors build the numerator.',figure='01-two-by-two-inverse.svg',frame=1,frameTime=195,kind='Blackboard opening inverse formula',
 caption='For A = [a b; c d], A⁻¹ = (ad−bc)⁻¹[d −b; −c a], provided ad−bc ≠ 0. The numerator entries are cofactors in transposed positions. Board reference: 3:15.',
 notes='''<p>The final determinant lecture applies the earlier formulas to inverses, linear systems, and geometry. Start with the inverse already known for two-by-two matrices:</p>'''+math('<msup>'+mat([['a','b'],['c','d']])+'<mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo><mfrac><mn>1</mn><mrow><mi>ad</mi><mo>−</mo><mi>bc</mi></mrow></mfrac>'+mat([['d','−b'],['−c','a']]),'The inverse of [a,b;c,d] is 1/(ad-bc) times [d,-b;-c,a].')+'''
<p>The denominator is det A. It is nonzero exactly when the inverse exists.</p>
<p>The entry d is the (1,1) cofactor: delete row one and column one. The entry −b is the (2,1) cofactor: delete row two and column one, then include the negative checkerboard sign. The remaining entries follow the same pattern.</p>
<p>The placement of −b already reveals a transpose: the (2,1) cofactor appears in inverse position (1,2).</p>'''),
dict(id='transpose-the-cofactor-matrix',start=197.78,title='The inverse is the transposed cofactor matrix divided by det A',
 deck='With Cᵢⱼ defined as the cofactor of aᵢⱼ, A⁻¹ = Cᵀ/det A.',figure='02-cofactor-transpose.svg',frame=2,frameTime=288,kind='Blackboard general inverse formula',
 caption='C is the matrix of signed cofactors in their original positions. Transpose C to obtain the adjugate, then divide by det A. For [a b; c d], C = [d −c; −b a]. Board reference: 4:48.',
 notes='''<p>Let C = (Cᵢⱼ) be the cofactor matrix, with each signed minor placed in its original position. Then</p>'''+eq('A⁻¹ = Cᵀ/det A, &nbsp; det A ≠ 0.')+math('<mi>C</mi><mo>=</mo>'+mat([['d','−c'],['−b','a']])+'<mo>,</mo><mspace width="1em"/><msup><mi>C</mi><mi>T</mi></msup><mo>=</mo>'+mat([['d','−b'],['−c','a']]),'C=[d,-c;-b,a], and C transpose=[d,-b;-c,a].')+'''
<p>In general, the inverse entry (i,j) is Cⱼᵢ/det A. Transposing is essential; the untransposed cofactor matrix need not give an inverse.</p>
<p>The standard name for Cᵀ is the <em>adjugate</em>, written adj A. Thus A⁻¹ = adj A/det A.</p>
<aside class="reading-note"><strong>Terminology added.</strong> The lecture calls C the cofactor matrix and explicitly transposes it. “Adjugate” names that transposed matrix, keeping the convention unambiguous.</aside>'''),
dict(id='the-algebra-behind-the-inverse',start=309.53,title='Each inverse entry is a degree-(n−1) cofactor over a degree-n determinant',
 deck='The formula exposes the algebra that elimination computes implicitly.',figure='03-degrees-and-cofactors.svg',frame=3,frameTime=447,kind='Blackboard three-by-three discussion',
 caption='For [a b c; d e f; g h i], the (1,1) cofactor is ei−fh. Determinant terms contain n factors, while cofactor terms contain n−1. Video reference: 7:27.',
 notes='''<p>For a three-by-three matrix,</p>'''+typed('<mi>A</mi>',[['a','b','c'],['d','e','f'],['g','h','i']],'A has rows [a,b,c], [d,e,f], [g,h,i].')+eq('C₁₁ = ei − fh, &nbsp; (A⁻¹)₁₁ = (ei − fh)/det A.')+'''
<p>The determinant is a sum of products containing three entries. The cofactor is a sum of products containing two. For size n, these degrees are n and n − 1.</p>
<p>Gauss–Jordan elimination computes the inverse by reducing [A | I] to [I | A⁻¹]. The cofactor formula describes the result directly in terms of the entries.</p>
<aside class="reading-note"><strong>Scaling consequence added.</strong> Replacing A by tA multiplies its cofactors by tⁿ⁻¹ and its determinant by tⁿ. For t ≠ 0 and invertible A, the quotient scales by 1/t, agreeing with (tA)⁻¹ = A⁻¹/t.</aside>'''),
dict(id='the-diagonal-products',start=449.53,title='The diagonal entries of ACᵀ are cofactor expansions of det A',
 deck='A row dotted with its own cofactor row gives the determinant.',figure='04-diagonal-identity.svg',frame=4,frameTime=708,kind='Blackboard diagonal part of the proof',
 caption='The (i,j) entry of ACᵀ is ΣₖaᵢₖCⱼₖ. For i = j, this is the cofactor expansion along row i, so every diagonal entry is det A. Board reference: 11:48.',
 notes='''<p>To prove the inverse formula, first prove</p>'''+eq('ACᵀ = (det A)I.')+'''
<p>The transpose puts the cofactors of row j into column j of Cᵀ. Matrix multiplication therefore gives</p>'''+math('<msub><mrow><mo>(</mo><mi>A</mi><msup><mi>C</mi><mi>T</mi></msup><mo>)</mo></mrow><mrow><mi>i</mi><mi>j</mi></mrow></msub><mo>=</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>a</mi><mrow><mi>i</mi><mi>k</mi></mrow></msub><msub><mi>C</mi><mrow><mi>j</mi><mi>k</mi></mrow></msub>','The ij entry of A C transpose is the sum over k of a ik C jk.')+'''
<p>For i = j, this is row i of A multiplied by its own cofactors. The cofactor expansion from Lecture 19 says that sum is det A. Thus every diagonal entry of ACᵀ is det A.</p>
<p>It remains to prove that every off-diagonal entry is zero.</p>'''),
dict(id='the-off-diagonal-products',start=717.87,title='A row dotted with another row’s cofactors gives zero',
 deck='Interpret the sum as a determinant with two identical rows.',figure='05-off-diagonal-identity.svg',frame=5,frameTime=1059,kind='Blackboard repeated-row argument completed',
 caption='For i ≠ j, replace row j by row i. The cofactors of row j are unchanged because computing them deletes row j. Expanding along the replaced row gives ΣₖaᵢₖCⱼₖ = 0. Board reference: 17:39.',
 notes='''<p>Fix i ≠ j, and form a matrix by replacing row j of A with a copy of row i. It has two equal rows, so its determinant is zero.</p>
<p>The cofactors in row j are unchanged: deleting that row removes the only modified entries. Expanding the new determinant along row j gives</p>'''+eq('Σₖ aᵢₖCⱼₖ = 0 for i ≠ j.')+'''
<p>In size two, the repeated-row matrix illustrates the same fact:</p>'''+math(dmat([['a','b'],['a','b']])+'<mo>=</mo><mi>a</mi><mo>(</mo><mo>−</mo><mi>b</mi><mo>)</mo><mo>+</mo><mi>b</mi><mi>a</mi><mo>=</mo><mn>0</mn>','Expanding [a,b;a,b] along row two gives a(-b)+ba=0.')+'''
<p>Together with the diagonal calculation, this proves ACᵀ = (det A)I. If det A ≠ 0, dividing gives A(Cᵀ/det A) = I, proving the inverse formula.</p>
<aside class="reading-note"><strong>Proof made explicit.</strong> The lecture identifies the repeated-row idea and notes that the book pins down the indices more carefully. The argument above specifies the replaced row and its unchanged cofactors. The identity ACᵀ = (det A)I itself remains valid for singular A; the inverse formula requires a nonzero determinant.</aside>'''),
dict(id='changing-one-entry',start=1073.8,title='Changing one entry can change the whole inverse',
 deck='The denominator and several cofactors may change together.',figure='06-entry-perturbation.svg',frame=6,frameTime=1129,kind='Spoken question with added worked example',
 caption='The lecture asks what happens when a₁₁ changes. The added example A(t) = [2+t 1; 3 4] has det A(t) = 5+4t and inverse (5+4t)⁻¹[4 −1; −3 2+t]. Video reference: 18:49.',
 notes='''<p>Strang asks what happens to the inverse if the (1,1) entry is increased. The cofactor formula shows what to inspect: both the determinant and the matrix of cofactors.</p>
<p>For a concrete illustration, take</p>'''+typed('<mi>A</mi><mo>(</mo><mi>t</mi><mo>)</mo>',[['2+t',1],[3,4]],'A(t)=[2+t,1;3,4].')+eq('det A(t) = 4(2 + t) − 3 = 5 + 4t.')+'''
<p>Its inverse is</p>'''+math('<msup><mrow><mi>A</mi><mo>(</mo><mi>t</mi><mo>)</mo></mrow><mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo><mfrac><mn>1</mn><mrow><mn>5</mn><mo>+</mo><mn>4</mn><mi>t</mi></mrow></mfrac>'+mat([[4,-1],[-3,'2+t']]),'A(t) inverse is 1/(5+4t) times [4,-1;-3,2+t], for 5+4t nonzero.')+'''
<p>Increasing the entry by one changes the denominator from 5 to 9. Although three numerator entries stay fixed, all four inverse entries change. At t = −5/4, the determinant is zero and the inverse no longer exists.</p>
<aside class="reading-note"><strong>Numerical family added.</strong> The lecture poses the perturbation question without choosing a matrix. This family makes its algebra visible.</aside>'''),
dict(id='solve-ax-equals-b',start=1132.33,title='Apply the inverse formula to Ax = b',
 deck='The solution is x = Cᵀb/det A when A is invertible.',figure='07-solution-vector.svg',frame=7,frameTime=1294,kind='Blackboard solution formula with added example',
 caption='For A = [2 1; 3 4] and b = (1,2)ᵀ, the cofactor transpose is [4 −1; −3 2]. Multiplication gives Cᵀb = (2,1)ᵀ, hence x = (2/5,1/5)ᵀ. These numerical values are editorial. Board reference: 21:34.',
 notes='''<p>For a square invertible matrix, Ax = b has the unique solution</p>'''+eq('x = A⁻¹b = Cᵀb/det A.')+'''
<p>Take the added example</p>'''+typed('<mi>A</mi>',A,'A=[2,1;3,4].')+typed('<mi>b</mi>',RHS,'b=[1;2].')+'''
<p>Here det A = 5 and Cᵀ = [4 −1; −3 2]. Therefore</p>'''+math('<mi>x</mi><mo>=</mo><mfrac><mn>1</mn><mn>5</mn></mfrac>'+mat(ADJUGATE)+mat(RHS)+'<mo>=</mo>'+fraction_matrix([[F(2,5)],[F(1,5)]]),'x is one fifth of [4,-1;-3,2] times [1;2], giving [2/5;1/5].')+'''
<p>Direct substitution gives 2(2/5) + 1/5 = 1 and 3(2/5) + 4(1/5) = 2.</p>
<aside class="reading-note"><strong>Worked values added.</strong> The lecture derives the symbolic vector formula. This example will also illustrate the determinant ratios in Cramer’s rule.</aside>'''),
dict(id='cramers-rule-replaces-a-column',start=1296.98,title='Cramer’s rule replaces column j with the right-hand side',
 deck='If Bⱼ is A with column j replaced by b, then xⱼ = det Bⱼ/det A.',figure='08-cramers-rule.svg',frame=8,frameTime=1522,kind='Blackboard column-replacement rule',
 caption='The cofactors in the replaced column are unchanged. Expanding det Bⱼ along that column gives ΣᵢbᵢCᵢⱼ, exactly the jth entry of Cᵀb. For the added example, det B₁ = 2 and det B₂ = 1. Board reference: 25:22.',
 notes='''<p>The jth entry of Cᵀb is ΣᵢCᵢⱼbᵢ. Replace column j of A by b to create Bⱼ. When expanding det Bⱼ along that column, its cofactors are unchanged because deleting column j removes the replacements.</p>'''+eq('det Bⱼ = Σᵢ bᵢCᵢⱼ,<br>xⱼ = det Bⱼ/det A, &nbsp; det A ≠ 0.')+'''
<p>In the numerical example,</p>'''+typed('<msub><mi>B</mi><mn>1</mn></msub>',B1,'B1=[1,1;2,4], replacing column one by b.')+typed('<msub><mi>B</mi><mn>2</mn></msub>',B2,'B2=[2,1;3,2], replacing column two by b.')+eq('det B₁ = 2, &nbsp; det B₂ = 1,<br>x₁ = 2/5, &nbsp; x₂ = 1/5.')+'''
<p>Replace a column to find a solution component. The index j names both that column and the unknown xⱼ.</p>
<aside class="reading-note"><strong>Notation.</strong> Bⱼ is a full n × n matrix with a replaced column. It is not a smaller deleted-row-and-column matrix used to form a minor.</aside>'''),
dict(id='formulas-and-numerical-computation',start=1530.16,title='The formula explains the algebra; elimination carries out the calculation',
 deck='Cramer’s rule asks for n + 1 determinants if evaluated separately.',figure='09-formula-and-computation.svg',frame=9,frameTime=1684,kind='Spoken discussion of computational use',
 caption='Strang contrasts explicit determinant formulas with elimination for solving systems. Computing det A and n replacement determinants separately repeats work; the formulas are valuable for algebraic understanding. Video reference: 28:04.',
 notes='''<p>The determinant ratios provide an explicit expression for every component of x. They expose how the entries of A and b influence the answer.</p>
<p>For a large numerical system, computing det A and all n replacement determinants separately is an inefficient route. Expanding each determinant into permutation terms is particularly expensive.</p>
<p>The lecture recommends elimination for numerical calculations. It solves the system directly, without first forming the full inverse or evaluating separate determinant ratios.</p>
<aside class="reading-note"><strong>Scope of the comparison.</strong> The operation count depends on how determinants are evaluated. The point is that the explicit formula need not be the best numerical algorithm; its algebraic meaning remains useful.</aside>'''),
dict(id='a-box-from-the-rows',start=1686.72,title='The rows of A form the edges of a parallelepiped',
 deck='Its ordinary volume is |det A|; the sign records orientation.',figure='10-row-edge-box.svg',frame=10,frameTime=1960,kind='Blackboard geometric construction with added coordinates',
 caption='The three row vectors, drawn from a common origin, determine the box. Exchanging two edge labels reverses determinant sign while leaving ordinary volume fixed. The added triangular example has determinant and volume 12. Board reference: 32:40.',
 notes='''<p>In three dimensions, use the rows r₁, r₂, r₃ as edges from the origin. Complete the parallelepiped by taking all sums of subsets of these edges.</p>'''+eq('Ordinary volume V = |det A|.')+'''
<p>The determinant can be negative; volume cannot. Reordering two edges reverses the orientation and the determinant’s sign while preserving the same geometric box.</p>
<p>For the illustrated coordinate example,</p>'''+typed('<mi>A</mi>',BOX,'A=[2,0,0;1,2,0;0,1,3].')+eq('det A = 2·2·3 = 12, &nbsp; V = 12.')+'''
<p>The row vectors need not be perpendicular. Dependent edges flatten the box into a lower-dimensional set, giving determinant and three-dimensional volume zero.</p>
<aside class="reading-note"><strong>Coordinates added.</strong> The lecture draws general row edges. The numerical triangular matrix supplies a concrete skew box. The illustration is a projection onto the page, so its displayed angles are schematic.</aside>'''),
dict(id='the-identity-gives-a-unit-cube',start=1962.9,title='The identity matrix gives the unit cube',
 deck='The three coordinate vectors form perpendicular unit edges.',figure='11-unit-cube.svg',frame=11,frameTime=2043,kind='Blackboard first geometric check',
 caption='For A = I₃, the edge vectors are e₁, e₂, e₃. The box is the unit cube, with volume 1 = det I₃. Video reference: 34:03.',
 notes='''<p>The first geometric check is A = I₃. Its rows are the coordinate unit vectors:</p>'''+typed('<msub><mi>I</mi><mn>3</mn></msub>',[[1,0,0],[0,1,0],[0,0,1]],'I3 has rows [1,0,0], [0,1,0], [0,0,1].')+'''
<p>They form a unit cube. Its volume is 1, agreeing with det I₃ = 1.</p>
<p>This is the geometric counterpart of the determinant’s normalization property. The lecture then checks orthogonal matrices and edge scaling before discussing non-right angles.</p>'''),
dict(id='orthogonal-matrices-have-unit-volume',start=2047.18,title='A square orthogonal matrix has determinant +1 or −1',
 deck='Its perpendicular unit edges again form a unit-volume cube.',figure='12-orthogonal-volume.svg',frame=12,frameTime=2315,kind='Blackboard orthogonality and determinant proof',
 caption='For square real Q, QᵀQ = I implies det(Qᵀ)det Q = (det Q)² = 1. Hence det Q = ±1 and the associated cube has ordinary volume 1. Board reference: 38:35.',
 notes='''<p>A square orthogonal matrix Q has orthonormal columns and rows. Its edge vectors are perpendicular and have length one, so they form another unit cube.</p>
<p>Take determinants of the defining matrix identity:</p>'''+eq('QᵀQ = I ⇒ det(Qᵀ)det Q = 1,<br>det(Qᵀ) = det Q ⇒ (det Q)² = 1,<br>det Q = +1 or −1, &nbsp; |det Q| = 1.')+'''
<p>The two signs distinguish orientation: +1 preserves it and −1 reverses it. Ordinary volume is unchanged in either case.</p>
<aside class="reading-note"><strong>Shape and orientation.</strong> The lecture describes the unit cube as turned in space. An orthogonal transformation can also include a reflection. The argument here is for square Q, since the determinant is defined for square matrices.</aside>'''),
dict(id='stretch-one-edge',start=2328.65,title='Stretching one edge scales the volume once',
 deck='Doubling one row doubles the determinant and the ordinary volume.',figure='13-edge-scaling.svg',frame=13,frameTime=2450,kind='Blackboard scaling argument',
 caption='Doubling one edge while keeping the other edges fixed doubles the box volume and the determinant. More generally, a real scale t multiplies signed volume by t and ordinary volume by |t|. Video reference: 40:50.',
 notes='''<p>Keep the right angles of a unit cube and double just one edge. The new rectangular box contains two copies of the old cube, so its volume doubles.</p>
<p>Doubling the corresponding row multiplies det A by 2, exactly as Property 3A predicts.</p>'''+eq('One row multiplied by t:<br>det A → t det A, &nbsp; V → |t|V.')+'''
<p>For t &gt; 0, the edge stretches without changing orientation. A negative t also reverses its direction, while ordinary volume still scales by the positive factor |t|.</p>
<aside class="reading-note"><strong>General scale clarified.</strong> The lecture illustrates doubling. The signed and unsigned factors above extend that example to all real t, including the flattened case t = 0.</aside>'''),
dict(id='signed-linearity-and-ordinary-area',start=2453.14,title='Signed area is linear in one edge; ordinary area takes an absolute value',
 deck='The sign matters when adding edge vectors on opposite sides of a fixed base.',figure='14-signed-linearity.svg',frame=14,frameTime=2606,kind='Blackboard linearity setup with geometric clarification',
 caption='With a fixed second edge v, signed area satisfies D(u+u′,v) = D(u,v)+D(u′,v). The added example v=(0,2), u=(2,1), u′=(−1,1) gives 2=4+(−2); unsigned areas do not obey the same unrestricted identity. Video reference: 43:26.',
 notes='''<p>The remaining defining property is additivity in one row, with the other rows fixed. In two dimensions it reads</p>'''+math(dmat([['a+a′','b+b′'],['c','d']])+'<mo>=</mo>'+dmat([['a','b'],['c','d']])+'<mo>+</mo>'+dmat([['a′','b′'],['c','d']]),'The determinant is additive in its first row with the second row fixed.')+'''
<p>This is an identity for <em>signed</em> area. With a fixed nonzero base, the oriented height of the other edge is a linear function of that edge. Multiplying by the fixed base length proves signed additivity. The zero-base case has area zero throughout.</p>
<p>Taking absolute values afterward gives ordinary area. It does not give unrestricted additivity of ordinary areas: for v = (0,2), u = (2,1), and u′ = (−1,1),</p>'''+eq('D(u,v) = 4, &nbsp; D(u′,v) = −2,<br>D(u + u′,v) = 2 = 4 − 2,<br>but |2| ≠ |4| + |−2|.')+'''
<aside class="reading-note"><strong>Proof status and sign clarification.</strong> The lecturer starts the geometric argument for 3B and later says it was not completed in the recording. The oriented-height explanation and numerical diagram fill in the two-dimensional sign issue. Ordinary volume is an absolute value, rather than an alternating linear function of its edges.</aside>'''),
dict(id='area-of-a-parallelogram',start=2608.92,title='Coordinates give parallelogram area without lengths or angles',
 deck='Edges (a,b) and (c,d) enclose area |ad − bc|.',figure='15-parallelogram-area.svg',frame=15,frameTime=2752,kind='Blackboard coordinate-area formula',
 caption='The vertices are (0,0), (a,b), (c,d), and (a+c,b+d). The ordinary area is |ad−bc|. The added edges (3,1) and (1,2) give area 5. Board reference: 45:52.',
 notes='''<p>Use row vectors u = (a,b) and v = (c,d) as adjacent edges from the origin. The fourth vertex is u + v = (a+c,b+d).</p>'''+eq('Area of parallelogram = |det [a b; c d]| = |ad − bc|.')+'''
<p>The lecture emphasizes the advantage: the coordinates give area directly, without first computing a base length, height, or angle.</p>
<p>For the added numerical picture, u = (3,1) and v = (1,2):</p>'''+math('<mi>A</mi><mo>=</mo>'+mat([U,V]),'The edge-row matrix is [3,1;1,2].')+eq('det A = 3·2 − 1·1 = 5,<br>Area = 5.')+'''
<p>Reversing the two edge labels gives determinant −5 and the same ordinary area.</p>
<aside class="reading-note"><strong>Absolute value retained.</strong> The lecture establishes |det A| for ordinary volume before writing ad − bc in its area discussion. The absolute value is kept explicit here; the numerical coordinates are editorial.</aside>'''),
dict(id='area-of-an-origin-triangle',start=2797.85,title='The triangle with vertices 0, u, v has half the parallelogram’s area',
 deck='The same determinant gives its area after division by two.',figure='16-origin-triangle.svg',frame=16,frameTime=2884,kind='Blackboard triangle consequence',
 caption='For vertices (0,0), (a,b), (c,d), ordinary triangle area is |ad−bc|/2. The added example with u=(3,1) and v=(1,2) has area 5/2. Board reference: 48:04.',
 notes='''<p>The diagonal connecting u and v divides the parallelogram into two congruent triangles. The one whose third vertex is the origin therefore has area</p>'''+eq('Area of triangle (0,u,v) = ½ |ad − bc|.')+'''
<p>For u = (3,1) and v = (1,2), the parallelogram area is 5, so the triangle area is 5/2.</p>
<p>If the two edge vectors are dependent, the determinant is zero and all three vertices lie on one line. The formula then gives area zero, as it should.</p>'''),
dict(id='three-arbitrary-triangle-vertices',start=2895.76,title='Any three vertices give a three-by-three determinant formula',
 deck='Translate one vertex to the origin by subtracting its row.',figure='17-translated-triangle.svg',frame=17,frameTime=3005,kind='Blackboard final triangle formula completed',
 caption='For pᵢ=(xᵢ,yᵢ), form M with rows (xᵢ,yᵢ,1). The ordinary triangle area is |det M|/2. Subtracting row one from rows two and three reduces the determinant to the two edge differences. Board reference: 50:05.',
 notes='''<p>Let the vertices be p₁ = (x₁,y₁), p₂ = (x₂,y₂), and p₃ = (x₃,y₃). Form</p>'''+typed('<mi>M</mi>',[['x₁','y₁',1],['x₂','y₂',1],['x₃','y₃',1]],'M has rows [x1,y1,1], [x2,y2,1], [x3,y3,1].')+eq('Area = ½ |det M|.')+'''
<p>Subtract row one from rows two and three. These replacements preserve the determinant, and the last column becomes (1,0,0)ᵀ. Expand along that column: its (1,3) sign is positive, leaving</p>'''+math('<mi>det</mi><mi>M</mi><mo>=</mo>'+dmat([['x₂−x₁','y₂−y₁'],['x₃−x₁','y₃−y₁']]),'det M is the determinant of the two edge differences p2-p1 and p3-p1.')+'''
<p>This is translation to p₁ as the origin. For the added vertices (2,1), (5,2), and (3,3),</p>'''+typed('<mi>M</mi>',AUGMENTED,'M=[2,1,1;5,2,1;3,3,1].')+eq('p₂ − p₁ = (3,1), &nbsp; p₃ − p₁ = (1,2),<br>det M = 5, &nbsp; Area = 5/2.')+'''
<aside class="reading-note"><strong>Derivation completed.</strong> Strang gives the three-by-three formula and sketches row subtraction. The row indices, positive expansion sign, absolute value, and numerical translated example make those steps explicit.</aside>
<aside class="takeaway"><span>The geometric payoff</span><p>Coordinates alone determine signed area or volume through a determinant. Take the absolute value for ordinary measure, and divide by two for a triangle in the plane.</p></aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-20-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Inverse and Cramer formulas, the cofactor-product proof, and coordinate geometry follow the lecture. Numerical examples, proof details, and the distinction between signed measure and ordinary area or volume are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-20-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-20-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-20/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-20-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
