#!/usr/bin/env python3
"""Build Lecture 19's permutation-formula and cofactor reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq
from build_lecture18_book import dmat

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][18]
FIGURES=ROOT/'book/lecture-19/figures'
SPARSE=[[0,0,1,1],[0,1,1,0],[1,1,0,0],[1,0,0,1]]
REVERSE4=[[0,0,0,1],[0,0,1,0],[0,1,0,0],[1,0,0,0]]
SYMBOLIC=[['a₁₁','a₁₂','a₁₃'],['a₂₁','a₂₂','a₂₃'],['a₃₁','a₃₂','a₃₃']]
SIGNS=[[1,-1,1],[-1,1,-1],[1,-1,1]]
TERMS3=[([1,2,3],1),([1,3,2],-1),([2,1,3],-1),([2,3,1],1),([3,1,2],1),([3,2,1],-1)]
def tridiagonal(n):return [[int(abs(i-j)<=1) for j in range(n)] for i in range(n)]
def typed(label,rows,alt):return math(label+'<mo>=</mo>'+mat(rows),alt)
def deteq(rows,value,alt):return math(dmat(rows)+'<mo>=</mo><mn>'+str(value).replace('-','−')+'</mn>',alt)
BIG_FORMULA=math('<mi>det</mi><mi>A</mi><mo>=</mo><munder><mo>∑</mo><mrow><mi>σ</mi><mo>∈</mo><msub><mi>S</mi><mi>n</mi></msub></mrow></munder><mi>sgn</mi><mo>(</mo><mi>σ</mi><mo>)</mo><munderover><mo>∏</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>a</mi><mrow><mi>i</mi><mi>σ</mi><mo>(</mo><mi>i</mi><mo>)</mo></mrow></msub>', 'det A is the sum over permutations sigma of sign(sigma) times the product from i=1 to n of a sub i,sigma(i).')

CHAPTERS=[
dict(id='from-properties-to-formulas',start=0,title='Use the three defining properties to find explicit formulas',
 deck='The permutation formula and cofactor expansion describe the same determinant.',figure='01-properties-to-formulas.svg',frame=1,frameTime=157,kind='Blackboard opening and two-by-two setup',
 caption='Starting from det I = 1, sign reversal under row exchanges, and linearity in one row at a time, the lecture derives determinant formulas. Board reference: 2:37.',
 notes='''<p>This is the second lecture on determinants. The goal is to express det A directly in terms of the entries, then reorganize that expression using signed smaller determinants called cofactors.</p>
<p>The three starting properties are the same as in Lecture 18: det I = 1; exchanging two rows reverses the sign; and the determinant is linear in each row separately while all other rows stay fixed.</p>
<p>First apply those properties to a two-by-two matrix. The method, rather than just the familiar answer ad − bc, will extend to every size.</p>
<aside class="takeaway"><span>One determinant, several formulas</span><p>Elimination packages the calculation into pivots. The permutation formula lists the signed products. Cofactor expansion groups those products into smaller determinants.</p></aside>'''),
dict(id='split-the-two-by-two',start=161.5,title='Split each row into coordinate pieces',
 deck='Four sparse determinants reduce to ad − bc.',figure='02-two-by-two-splitting.svg',frame=2,frameTime=344,kind='Blackboard multilinear expansion',
 caption='Split (a,b) into (a,0)+(0,b), then split (c,d). Two resulting determinants have a zero column; the two surviving patterns contribute ad and −bc. Board reference: 5:44.',
 notes='''<p>Hold the second row fixed and split the first:</p>'''+math(dmat([['a','b'],['c','d']])+'<mo>=</mo>'+dmat([['a',0],['c','d']])+'<mo>+</mo>'+dmat([[0,'b'],['c','d']]),'Split the first row into [a,0] and [0,b], keeping the second row [c,d].')+'''
<p>Next split the second row in each term:</p>'''+math(dmat([['a',0],['c','d']])+'<mo>=</mo>'+dmat([['a',0],['c',0]])+'<mo>+</mo>'+dmat([['a',0],[0,'d']]),'The first term splits into [a,0;c,0] and [a,0;0,d].')+math(dmat([[0,'b'],['c','d']])+'<mo>=</mo>'+dmat([[0,'b'],['c',0]])+'<mo>+</mo>'+dmat([[0,'b'],[0,'d']]),'The second term splits into [0,b;c,0] and [0,b;0,d].')+'''
<p>The first and last sparse matrices have a zero column, so their determinants vanish. The diagonal term contributes ad. The other term needs one row exchange to become diagonal, so it contributes −bc.</p>'''+eq('det A = 0 + ad − bc + 0 = ad − bc.')+'''
<p>This is repeated one-row linearity. It does not use additivity in whole matrices.</p>'''),
dict(id='many-pieces-few-survivors',start=365.47,title='Splitting all n rows produces nⁿ pieces before the zero terms disappear',
 deck='For three-by-three matrices, the count grows from 1 to 3 to 9 to 27.',figure='03-expansion-counts.svg',frame=3,frameTime=538,kind='Blackboard three-by-three expansion',
 caption='Each row can contribute one of n coordinate pieces. The initial expansion has nⁿ choices; any choice missing a column produces determinant zero. Video reference: 8:58.',
 notes='''<p>For a three-by-three matrix, split row one into three pieces: one containing only its first entry, one only its second, and one only its third. Split the other rows the same way.</p>'''+eq('1 → 3 → 9 → 27 = 3³ pieces.')+'''
<p>In size n, this procedure gives nⁿ sparse matrices. Each has at most one possibly nonzero entry in every row.</p>
<p>If two rows choose the same column, some column is unused. That column is zero, and its determinant vanishes. Only choices using every column exactly once can contribute.</p>
<aside class="reading-note"><strong>“Surviving” means a permitted pattern.</strong> A product using distinct columns can still be zero if one of its selected entries is zero. The n! count below describes all permutation patterns, not a guarantee that their numerical products are nonzero.</aside>'''),
dict(id='one-from-each-row-and-column',start=538.56,title='Each surviving pattern chooses one entry from every row and column',
 deck='The column choices form a permutation; its parity gives the sign.',figure='04-permutation-patterns.svg',frame=4,frameTime=864,kind='Blackboard six surviving patterns',
 caption='The choices (1,2,3) give +a₁₁a₂₂a₃₃, while (1,3,2) give −a₁₁a₂₃a₃₂. Factoring out selected entries leaves a permutation matrix. Board reference: 14:24.',
 notes='''<p>After choosing an entry in each row, list the selected column numbers. The permitted lists are precisely permutations of 1, …, n.</p>
<p>Factor each chosen entry out of its row. What remains is a permutation matrix, whose determinant is +1 or −1 according to the number of exchanges required to put it in identity order.</p>'''+eq('(1,2,3): +a₁₁a₂₂a₃₃,<br>(1,3,2): −a₁₁a₂₃a₃₂,<br>(2,3,1): +a₁₂a₂₃a₃₁.')+'''
<p>The first pattern is already diagonal. The second needs one exchange. The third needs two, so its sign is positive.</p>
<p>Every product uses one entry per row and column. The sign comes from permutation parity, not from the signs of the entries themselves.</p>'''),
dict(id='the-six-term-formula',start=869.23,title='A three-by-three determinant has six signed products',
 deck='There are three positive permutation signs and three negative ones.',figure='05-six-terms.svg',frame=5,frameTime=965,kind='Blackboard three-by-three formula and warning',
 caption='The six terms enumerate all permutations of three columns. The lecture warns that the diagonal shortcut for size three does not extend to size four; the four-by-four reversal matrix has determinant +1. Video reference: 16:05.',
 notes='''<p>Writing all six permitted products gives</p>'''+eq('det A = a₁₁a₂₂a₃₃ − a₁₁a₂₃a₃₂<br>− a₁₂a₂₁a₃₃ + a₁₂a₂₃a₃₁<br>+ a₁₃a₂₁a₃₂ − a₁₃a₂₂a₃₁.')+'''
<p>The three-by-three diagonal mnemonic is a convenient way to remember these six terms. It is specific to size three.</p>'''+deteq(REVERSE4,1,'The four-by-four reversal permutation matrix has determinant +1.')+'''
<p>This counterdiagonal matrix becomes I after exchanging rows 1 and 4 and then rows 2 and 3. Two exchanges give a positive sign, demonstrating why a rule that labels every “backward diagonal” negative would fail.</p>'''),
dict(id='the-permutation-formula',start=979.51,title='Sum over all n! permutations to obtain the general formula',
 deck='There are n choices for row one, then n − 1 for row two, and so on.',figure='06-general-formula.svg',frame=6,frameTime=1229,kind='Blackboard general formula',
 caption='det A = Σσ sgn(σ)∏ᵢaᵢ,σ(i), with σ a permutation of the n columns. There are n! terms; for n ≥ 2, half carry each permutation sign. Board reference: 20:29.',
 notes='''<p>Choose a column for the first row in n ways. The next row must use an unused column, giving n − 1 choices. Continue until the last row has one choice.</p>'''+eq('n(n − 1)···2·1 = n! permutation patterns.')+BIG_FORMULA+'''
<p>Here Sₙ is the set of permutations of {1, …, n}. The sign sgn(σ) is +1 for even permutations and −1 for odd permutations. For n ≥ 2, pairing each permutation with one fixed exchange shows that half have each sign.</p>
<p>For I, every term except the identity permutation contains a zero entry. The diagonal term is 1 and has positive sign, so the formula gives det I = 1 as required.</p>
<aside class="reading-note"><strong>Notation.</strong> The board lists selected columns as α, β, γ, …, ω. The symbol σ(i) expresses the same selection compactly. The displayed n ≥ 2 qualification excludes the one-by-one exception to the half-and-half sign count.</aside>'''),
dict(id='a-sparse-four-by-four',start=1350.46,title='Zeros reduce a four-by-four example to just two nonzero products',
 deck='One positive and one negative contribution cancel.',figure='07-sparse-example.svg',frame=7,frameTime=1621,kind='Blackboard improvised zero-one example',
 caption='For the lecture’s sparse zero-one matrix, the only nonzero permutation products use columns (4,3,2,1) and (3,2,1,4). They contribute +1 and −1, so the determinant is zero. Board reference: 27:01.',
 notes='''<p>Strang creates the zero-one matrix</p>'''+typed('<mi>A</mi>',SPARSE,'A=[0,0,1,1;0,1,1,0;1,1,0,0;1,0,0,1].')+'''
<p>Although the general formula has 4! = 24 terms, only two choices avoid a zero entry. If row one uses column 4, the later choices are forced to columns 3, 2, 1. If row one uses column 3, they are forced to columns 2, 1, 4.</p>'''+eq('(4,3,2,1): +1,<br>(3,2,1,4): −1,<br>det A = 1 − 1 = 0.')+'''
<p>The first permutation takes two row exchanges to become the identity; the second takes one. The remaining 22 terms have zero products.</p>'''),
dict(id='see-the-dependence-directly',start=1653.26,title='The same zero determinant appears as an explicit row dependence',
 deck='Rows one and three sum to the same vector as rows two and four.',figure='08-row-dependence.svg',frame=8,frameTime=1712,kind='Blackboard singularity check',
 caption='r₁ + r₃ = r₂ + r₄ = (1,1,1,1). Thus r₁ − r₂ + r₃ − r₄ = 0. The displayed right-null vector and rank calculation complete the lecture’s suggested nullspace check. Video reference: 28:32.',
 notes='''<p>The cancellation in the permutation formula means the matrix is singular. Its rows show the reason directly:</p>'''+eq('r₁ + r₃ = (1,1,1,1) = r₂ + r₄,<br>r₁ − r₂ + r₃ − r₄ = 0.')+'''
<p>Equivalently, y = (1, −1, 1, −1)ᵀ satisfies Aᵀy = 0. There is also a nonzero right-null vector:</p>'''+math('<mi>A</mi>'+mat([[1],[-1],[1],[-1]])+'<mo>=</mo>'+mat([[0],[0],[0],[0]]),'A times [1;-1;1;-1] equals zero.')+'''
<p>The matrix has rank 3: it is singular, while its leading three-by-three submatrix has determinant −1.</p>
<aside class="reading-note"><strong>Nullspace check completed.</strong> The lecture gives the row relation and suggests checking the nullspace similarly. The right-null vector and exact rank calculation make that suggestion explicit. A left-null vector need not generally be a right-null vector; both checks work here.</aside>'''),
dict(id='group-terms-by-the-first-row',start=1725.83,title='Group the six products according to their first-row entry',
 deck='The terms multiplying a₁₁ form a smaller determinant.',figure='09-grouping-cofactors.svg',frame=9,frameTime=2010,kind='Blackboard first cofactor',
 caption='The terms containing a₁₁ combine as a₁₁(a₂₂a₃₃ − a₂₃a₃₂). The parenthesized factor is the determinant obtained by deleting row 1 and column 1. Board reference: 33:30.',
 notes='''<p>Cofactor expansion reorganizes the permutation formula. In size three, group the terms using the same first-row entry:</p>'''+eq('det A = a₁₁(a₂₂a₃₃ − a₂₃a₃₂)<br>+ a₁₂(−a₂₁a₃₃ + a₂₃a₃₁)<br>+ a₁₃(a₂₁a₃₂ − a₂₂a₃₁).')+'''
<p>After choosing a₁₁, row one and column one are no longer available. All remaining choices use the bottom-right two-by-two submatrix:</p>'''+math('<msub><mi>C</mi><mn>11</mn></msub><mo>=</mo>'+dmat([['a₂₂','a₂₃'],['a₃₂','a₃₃']]),'C11 is the determinant of [a22,a23;a32,a33].')+'''
<p>The cofactor is what goes with the selected entry. It collects every signed product containing that entry, with that entry itself removed.</p>'''),
dict(id='the-cofactor-includes-its-sign',start=2013.71,title='The cofactor of a₁₂ includes a minus sign',
 deck='Deleting row 1 and column 2 leaves a smaller determinant, but its sign must be adjusted.',figure='10-signed-cofactor.svg',frame=10,frameTime=2155,kind='Blackboard sign correction',
 caption='C₁₂ = −|a₂₁ a₂₃; a₃₁ a₃₃|. The minus sign makes the a₁₂a₂₁a₃₃ term negative, matching the permutation formula. Board reference: 35:55.',
 notes='''<p>Choosing a₁₂ removes row one and column two. The remaining submatrix uses rows 2,3 and columns 1,3.</p>'''+math('<msub><mi>C</mi><mn>12</mn></msub><mo>=</mo><mo>−</mo>'+dmat([['a₂₁','a₂₃'],['a₃₁','a₃₃']]),'C12 is minus the determinant of [a21,a23;a31,a33].')+'''
<p>Without the leading minus, the product a₁₂a₂₁a₃₃ would have the wrong sign. This pattern requires one exchange, so it must be negative.</p>
<p>The coefficient of a₁₃ has positive minor sign. Thus the first row’s cofactor signs are +, −, +. Once the sign is built into C₁₂, the expansion is written with +a₁₂C₁₂; there is no second sign correction.</p>'''),
dict(id='minors-cofactors-and-the-checkerboard',start=2157.99,title='A cofactor is a signed minor: Cᵢⱼ = (−1)ⁱ⁺ʲ det Bᵢⱼ',
 deck='Delete row i and column j, then apply the checkerboard sign.',figure='11-cofactor-checkerboard.svg',frame=11,frameTime=2374,kind='Blackboard general definition',
 caption='Bᵢⱼ is the (n−1)-by-(n−1) submatrix obtained by deleting row i and column j. Its determinant is the minor; multiplying by (−1)ⁱ⁺ʲ gives the cofactor. Board reference: 39:34.',
 notes='''<p>Let Bᵢⱼ be the submatrix left after deleting row i and column j. Its determinant is called the minor of aᵢⱼ. The cofactor includes an additional sign:</p>'''+math('<msub><mi>C</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub><mo>=</mo><msup><mrow><mo>(</mo><mo>−</mo><mn>1</mn><mo>)</mo></mrow><mrow><mi>i</mi><mo>+</mo><mi>j</mi></mrow></msup><mi>det</mi><msub><mi>B</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub>','Cij=(-1)^(i+j) det Bij, where Bij is the submatrix with row i and column j deleted.')+'''
<p>If i + j is even, use +det Bᵢⱼ; if it is odd, use −det Bᵢⱼ. The signs form a checkerboard beginning with + in position (1,1).</p>
<p>The checkerboard gives the multiplier of the minor, not necessarily the numerical sign of the resulting cofactor. The minor itself can be negative or zero.</p>
<aside class="reading-note"><strong>Sign explanation added.</strong> Move row i to the top in i − 1 adjacent exchanges and column j to the left in j − 1. The resulting sign is (−1)ⁱ⁺ʲ⁻² = (−1)ⁱ⁺ʲ, explaining the checkerboard rule.</aside>'''),
dict(id='expand-along-any-row-or-column',start=2379.7,title='Expand along any one row, or any one column',
 deck='Multiply each entry by its own cofactor and add.',figure='12-cofactor-expansion.svg',frame=12,frameTime=2554,kind='Blackboard expansion formula and two-by-two check',
 caption='Along row i, det A = ΣⱼaᵢⱼCᵢⱼ. Along column j, det A = ΣᵢaᵢⱼCᵢⱼ. The two-by-two first row gives ad + b(−c) = ad − bc. Video reference: 42:34.',
 notes='''<p>Along the first row, the grouped permutation formula is</p>'''+eq('det A = a₁₁C₁₁ + a₁₂C₁₂ + ··· + a₁ₙC₁ₙ.')+'''
<p>Any chosen row works. By the transpose rule, any chosen column works too:</p>'''+math('<mi>det</mi><mi>A</mi><mo>=</mo><munderover><mo>∑</mo><mrow><mi>j</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>a</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub><msub><mi>C</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub>', 'For a fixed row i, det A is the sum over j of aij Cij.')+math('<mi>det</mi><mi>A</mi><mo>=</mo><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>a</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub><msub><mi>C</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub>', 'For a fixed column j, det A is the sum over i of aij Cij.')+'''
<p>For [a b; c d], the first-row cofactors are d and −c, so the expansion gives ad + b(−c) = ad − bc.</p>
<p>Choose one row or one column for a single expansion. A zero entry contributes zero, so its cofactor need not be computed. Rows or columns with many zeros are especially convenient.</p>'''),
dict(id='compare-the-three-formulas',start=2558.56,title='The pivot, permutation, and cofactor formulas organize the same calculation',
 deck='Cofactors connect an n-by-n determinant with determinants one size smaller.',figure='13-three-formulas.svg',frame=13,frameTime=2622,kind='Spoken comparison of methods',
 caption='The pivot formula packages the algebra through elimination. The n! formula spreads out every signed product. Cofactor expansion groups products by one selected row or column. Video reference: 43:42.',
 notes='''<p>Elimination computes pivots, whose product gives the determinant after accounting for row-exchange signs. The permutation formula lists all n! signed products explicitly.</p>
<p>Cofactor expansion sits between them: an entry multiplies a determinant one size smaller. Repeating the process eventually reaches one-by-one determinants.</p>
<p>The formulas agree, but their usefulness depends on the matrix. In the example that follows, a sparse band of nonzero entries makes cofactor expansion reveal a recurrence across matrix sizes.</p>
<aside class="reading-note"><strong>Pivot sign recalled.</strong> If elimination uses s row exchanges and row replacements without scaling rows, det A = (−1)ˢ times the product of the pivots. This keeps the qualification from Lecture 18 explicit when comparing formulas.</aside>'''),
dict(id='the-tridiagonal-family',start=2625.29,title='Consider the tridiagonal matrix of ones in every size',
 deck='Only the main diagonal and its two neighboring diagonals are nonzero.',figure='14-tridiagonal-family.svg',frame=14,frameTime=2774,kind='Blackboard tridiagonal example',
 caption='A₄ = [1 1 0 0; 1 1 1 0; 0 1 1 1; 0 0 1 1]. Write Dₙ = det Aₙ. The first values are D₁ = 1, D₂ = 0, D₃ = −1. Board reference: 46:14.',
 notes='''<p>The final example is the family Aₙ having ones on the main diagonal and immediately above and below it, with zeros elsewhere. For size four,</p>'''+typed('<msub><mi>A</mi><mn>4</mn></msub>',tridiagonal(4),'A4=[1,1,0,0;1,1,1,0;0,1,1,1;0,0,1,1].')+'''
<p>Write Dₙ = det Aₙ so the matrices and their determinant values remain distinct.</p>'''+deteq(tridiagonal(1),1,'D1=det[1]=1.')+deteq(tridiagonal(2),0,'D2=det[1,1;1,1]=0.')+deteq(tridiagonal(3),-1,'D3=det[1,1,0;1,1,1;0,1,1]=-1.')+'''
<p>For A₃, the six-term formula gives 1 − 1 − 1 = −1; the other three products are zero. The next section checks the same answer using a sparse row.</p>'''),
dict(id='make-a-sparse-row-before-expanding',start=2774.22,title='One row replacement makes the three-by-three cofactor calculation immediate',
 deck='Subtract row three from row two, then expand along the changed row.',figure='15-sparse-row-expansion.svg',frame=15,frameTime=2848,kind='Blackboard row operation and cofactor check',
 caption='R₂ ← R₂ − R₃ changes A₃ to [1 1 0; 1 0 0; 0 1 1] without changing its determinant. Expanding along row two gives −|1 0; 1 1| = −1. Board reference: 47:28.',
 notes='''<p>Apply the determinant-preserving replacement R₂ ← R₂ − R₃:</p>'''+math(mat(tridiagonal(3))+'<mo>→</mo>'+mat([[1,1,0],[1,0,0],[0,1,1]]),'Subtract row three from row two to obtain [1,1,0;1,0,0;0,1,1].')+'''
<p>Only the first entry of row two is nonzero. Its cofactor has sign (−1)²⁺¹ = −1, so</p>'''+math('<msub><mi>D</mi><mn>3</mn></msub><mo>=</mo><mn>1</mn><mo>·</mo><mrow><mo>(</mo><mo>−</mo>'+dmat([[1,0],[1,1]])+'<mo>)</mo></mrow><mo>=</mo><mo>−</mo><mn>1</mn>','D3 is 1 times minus det[1,0;1,1], which equals -1.')+'''
<p>The smaller determinant is +1; its cofactor is −1. Keeping those two quantities distinct prevents a sign error.</p>'''),
dict(id='derive-the-tridiagonal-recurrence',start=2852.91,title='First-row cofactors give Dₙ = Dₙ₋₁ − Dₙ₋₂',
 deck='The first minor is Aₙ₋₁; a second expansion reduces the other minor to Aₙ₋₂.',figure='16-tridiagonal-recurrence.svg',frame=16,frameTime=3086,kind='Blackboard nested cofactor expansion',
 caption='For A₄, delete row 1 and column 1 to get A₃. Deleting row 1 and column 2 gives [1 1 0; 0 1 1; 0 1 1], whose first-column expansion is det A₂. The outer cofactor sign is negative. Board reference: 51:26.',
 notes='''<p>Expand A₄ along its first row (1,1,0,0). The first minor is A₃. The second minor is</p>'''+typed('<msub><mi>B</mi><mn>12</mn></msub>',[[1,1,0],[0,1,1],[0,1,1]],'The submatrix B12 is [1,1,0;0,1,1;0,1,1].')+'''
<p>Its first column is (1,0,0)ᵀ. Expand along that column: the entry is in position (1,1) of this smaller matrix, with positive sign, and what remains is A₂.</p>'''+eq('D₄ = D₃ − D₂ = −1 − 0 = −1.')+'''
<p>The same structure persists in every size n ≥ 3. The first term is Dₙ₋₁. The second carries the negative sign of the original (1,2) position; its smaller determinant reduces to Dₙ₋₂. Therefore</p>'''+math('<msub><mi>D</mi><mi>n</mi></msub><mo>=</mo><msub><mi>D</mi><mrow><mi>n</mi><mo>−</mo><mn>1</mn></mrow></msub><mo>−</mo><msub><mi>D</mi><mrow><mi>n</mi><mo>−</mo><mn>2</mn></mrow></msub><mo>,</mo><mspace width="1em"/><mi>n</mi><mo>≥</mo><mn>3</mn>', 'Dn=Dn-1 minus Dn-2 for n at least 3.')+'''
<p>The zero entries in the first row contribute nothing, so their cofactors can be skipped. In the second expansion, use the local positions inside the smaller matrix when assigning signs.</p>'''),
dict(id='a-period-six-determinant-sequence',start=3086.98,title='The determinant sequence repeats with period six',
 deck='Starting from D₁ = 1 and D₂ = 0 gives 1, 0, −1, −1, 0, 1, then repeats.',figure='17-period-six.svg',frame=17,frameTime=3178,kind='Blackboard closing sequence',
 caption='The recurrence gives D₁,…,D₇ = 1,0,−1,−1,0,1,1 and Dₙ₊₆ = Dₙ. In particular, det A₆₁ = D₁ = 1. The short periodicity proof is added. Board reference: 52:58.',
 notes='''<p>Use Dₙ = Dₙ₋₁ − Dₙ₋₂ to continue the initial values:</p>'''+eq('D₁,…,D₇ = 1, 0, −1, −1, 0, 1, 1.')+'''
<p>The initial pair (1,0) returns at (D₇,D₈), so the recurrence repeats. One short algebraic check explains the period:</p>'''+eq('Dₙ₊₃ = Dₙ₊₂ − Dₙ₊₁<br>= (Dₙ₊₁ − Dₙ) − Dₙ₊₁ = −Dₙ,<br>therefore Dₙ₊₆ = Dₙ.')+'''
<p>Since 61 = 1 + 10·6, the lecture’s large example follows immediately: det A₆₁ = D₆₁ = D₁ = 1.</p>
<p>The zero terms occur for n ≡ 2 or 5 modulo 6, equivalently n ≡ 2 modulo 3. These are precisely the singular members of this family.</p>
<aside class="reading-note"><strong>Consequences added.</strong> The lecture identifies period six and D₆₁ = 1. The displayed proof and singular-size classification follow from its recurrence.</aside>
<aside class="takeaway"><span>Use the structure of the matrix</span><p>The general formula explains which products exist. Zeros remove most of them. Cofactors can turn that sparse structure into a relation between determinants of different sizes.</p></aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-19-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Permutation patterns, the sparse zero-one example, cofactor signs, and the tridiagonal recurrence follow the lecture. Nullspace and rank checks, notation clarifications, and the short periodicity proof are identified as editorial additions.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-19-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-19-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-19/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-19-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
