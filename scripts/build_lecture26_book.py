#!/usr/bin/env python3
"""Build the self-contained complex-matrix and FFT reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT = Path(__file__).resolve().parents[1]
LECTURE = next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='26')
FIGURES = ROOT/'book/lecture-26/figures'
H = [[2, '3+i'], ['3−i', 5]]
F4 = [[1,1,1,1],[1,'i',-1,'−i'],[1,-1,1,-1],[1,'−i',-1,'i']]
F2 = [[1,1],[1,-1]]
def typed(label, rows, alt): return math(label+'<mo>=</mo>'+mat(rows), alt)
def note(s): return '<aside class="reading-note">'+s+'</aside>'
def chapter(id, start, title, deck, figure, frame, frameTime, kind, caption, notes):
    return dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=frame,frameTime=frameTime,kind=kind,caption=caption,notes=notes)

CHAPTERS = [
chapter('complex-numbers-and-the-fft',0,
 'Complex arithmetic leads to a fast factorization of the Fourier matrix',
 'The lecture connects a new inner product with a structured matrix multiplication.',
 '01-complex-to-fourier.svg',1,205,'Lecture roadmap',
 'The lecture first develops complex lengths, Hermitian matrices, and unitary matrices, then factors the Fourier matrix recursively. The FFT reduces the arithmetic order from n² to n log₂n for power-of-two sizes. Video reference: 3:25.',
 '''<p>A real matrix can have complex eigenvalues and eigenvectors. To work with them, the familiar notions of length, perpendicularity, symmetry, and orthogonal matrices need complex counterparts.</p>
<p>The main example is the Fourier matrix. It is dense: none of its entries is zero. Yet its powers-of-roots-of-unity structure lets us multiply by it through sparse factors.</p>'''+eq('Dense multiplication: O(n²).<br>Radix-two FFT: O(n log₂n), &nbsp; n=2ᵖ.')+'''
<p>The two parts support different conclusions. Conjugate orthogonality makes the inverse easy. The special pattern of Fourier entries makes the multiplication fast.</p>'''+note('<strong>Scope of the complexity claim.</strong> The lecture develops the recursive split for even sizes and repeats it down to size one when n is a power of two. The FFT computes the same transform as direct matrix multiplication; it does not approximate a different matrix.')),
chapter('complex-length-needs-conjugation',208.94,
 'Use zᴴz to measure the squared length of a complex vector',
 'The ordinary transpose can give zero for a nonzero vector.',
 '02-complex-length.svg',2,462,'Blackboard complex length',
 'For z=(1,i)ᵀ, zᵀz=1+i²=0, while zᴴz=1+(−i)i=2. Its length is √2. In general zᴴz=Σⱼ|zⱼ|². Board reference: 7:42.',
 typed('<mi>z</mi>',[[1],['i']],'z=[1;i].')+eq('zᵀz = 1+i² = 0,<br>zᴴz = 1+(−i)i = 2,<br>‖z‖ = √2.')+'''
<p>The vector is not zero, so a squared length of zero would be wrong. Conjugating the transposed factor fixes this: if zⱼ=aⱼ+ibⱼ, then z̄ⱼzⱼ=aⱼ²+bⱼ².</p>'''+eq('zᴴz = Σⱼ z̄ⱼzⱼ = Σⱼ|zⱼ|²,<br>z≠0 ⇒ zᴴz>0.')+'''
<p>A vector in ℂⁿ has n complex components. The same sum of nonnegative component magnitudes gives its Euclidean squared norm; the norm itself is the square root.</p>'''),
chapter('adjoint-and-inner-product',466.21,
 'The conjugate transpose combines two operations in one symbol',
 'Write Aᴴ=Āᵀ; the symbol A* used in Lecture 25 means the same thing.',
 '03-adjoint-inner-product.svg',3,599,'Blackboard Hermitian-transpose notation',
 'The lecture writes H as a superscript for conjugate transpose. Its complex inner product is yᴴx, which can be complex; the self-product zᴴz is real and nonnegative. Board reference: 9:59.',
 eq('Aᴴ = Āᵀ = A*,<br>⟨y,x⟩ = yᴴx = Σⱼ ȳⱼxⱼ.')+'''
<p>First transpose the array, then conjugate every entry. For z=(1,i)ᵀ, the row zᴴ is (1,−i). For real arrays, conjugation changes nothing and the operation reduces to the ordinary transpose.</p>
<p>We use the lecture’s ordering: the first argument y is conjugated. This inner product is linear in x and conjugate-linear in y. Swapping the arguments conjugates the scalar:</p>'''+eq('xᴴy = overline(yᴴx),<br>(AB)ᴴ = BᴴAᴴ, &nbsp; (αA)ᴴ = ᾱAᴴ.')+'''
<p>For an added example, let x=(1,i)ᵀ and y=(1,1)ᵀ. Then yᴴx=1+i, whereas xᴴy=1−i. Inner products between different vectors need not be real.</p>'''+note('<strong>Notation and algebra supplied.</strong> H is an operation in a superscript, not a claim that the original matrix is Hermitian. The product rule, conjugate-linearity, and numerical cross-product are editorial completions. In formulas below an overline means complex conjugation.')),
chapter('hermitian-matrices',600.56,
 'Hermitian matrices satisfy Aᴴ=A',
 'Their diagonal entries are real; opposite off-diagonal entries are conjugates.',
 '04-hermitian-example.svg',4,735,'Blackboard complex version of symmetry',
 'The lecture example has diagonal entries 2 and 5 and off-diagonal entries 3+i and 3−i. It equals its conjugate transpose. Board reference: 12:15.',
 typed('<mi>A</mi>',H,'A=[2,3+i;3-i,5].')+eq('Aᴴ=A ⇔ aᵢⱼ=overline(aⱼᵢ).')+'''
<p>On the diagonal, this condition reads aᵢᵢ=āᵢᵢ, which forces a real entry. Away from the diagonal, flipping the entries and conjugating returns the same matrix.</p>
<p>As in Lecture 25, a Hermitian matrix has real eigenvalues and admits an orthonormal eigenbasis for the complex inner product. Eigenvectors for distinct eigenvalues are automatically orthogonal; within a repeated eigenspace they can be chosen orthonormal.</p>'''+eq('Ax=λx, &nbsp; Aᴴ=A<br>⇒ xᴴAx=λxᴴx=λ̄xᴴx ⇒ λ is real.')+'''
<p>For this particular example, det A=2·5−(3+i)(3−i)=0 and tr A=7, so the eigenvalues are 0 and 7. It is positive semidefinite, rather than positive definite.</p>'''+note('<strong>Eigenvalues added.</strong> The lecture uses this array to illustrate conjugate symmetry. The determinant, eigenvalues, and semidefinite classification are completed here. Ordinary complex symmetry Aᵀ=A alone does not imply real eigenvalues.')),
chapter('unitary-matrices',748.18,
 'Orthonormal complex columns form a unitary matrix',
 'For a square Q, the inverse is its conjugate transpose.',
 '05-unitary-dictionary.svg',5,984,'Blackboard real-to-complex dictionary',
 'The column identities qᵢᴴqⱼ=δᵢⱼ assemble into QᴴQ=I. A square complex matrix with this property is unitary, the complex counterpart of a real orthogonal matrix. Board reference: 16:24.',
 eq('qᵢᴴqⱼ = 0 if i≠j; &nbsp; qᵢᴴqᵢ=1,<br>Q=[q₁ ··· qₙ], &nbsp; QᴴQ=I,<br>Q⁻¹=Qᴴ, &nbsp; QQᴴ=I.')+'''
<p>Each column has unit length, and different columns have zero complex inner product. A square matrix with these columns is unitary. Every real orthogonal matrix is also unitary when viewed over ℂ.</p>'''+eq('‖Qx‖² = xᴴQᴴQx = xᴴx = ‖x‖².')+'''
<p>Thus a unitary change of coordinates preserves lengths and inner products. This is the complex version of the geometry of orthogonal matrices.</p>'''+note('<strong>Square-matrix qualification.</strong> A tall matrix can have QᴴQ=I, but it has no two-sided inverse and QQᴴ is generally a projection. Here “unitary” refers to a square matrix. Length preservation is an added algebraic check.')),
chapter('the-fourier-matrix',988.52,
 'The Fourier matrix has entries w⁽ʲᵏ⁾ with indices starting at zero',
 'One primitive root of unity generates every entry.',
 '06-fourier-entries.svg',6,1253,'Blackboard general Fourier matrix',
 'For rows and columns j,k=0,…,n−1, (Fₙ)ⱼₖ=wₙʲᵏ with wₙ=e^(2πi/n). The first row and column are all ones; the last entry is wₙ^((n−1)²). Board reference: 20:53.',
 eq('wₙ = e<sup>2πi/n</sup>,<br>(Fₙ)ⱼₖ = wₙʲᵏ, &nbsp; j,k=0,…,n−1.')+typed('<msub><mi>F</mi><mi>n</mi></msub>',[
 [1,1,1,'…',1], [1,'w','w²','…','wⁿ⁻¹'],
 [1,'w²','w⁴','…','w²⁽ⁿ⁻¹⁾'], ['⋮','⋮','⋮','⋱','⋮'],
 [1,'wⁿ⁻¹','w²⁽ⁿ⁻¹⁾','…','w⁽ⁿ⁻¹⁾²']
 ],'The Fourier matrix has entry w to the row index times the column index, with zero-based indices.')+'''
<p>The zero row and zero column have exponent zero, so they consist of ones. Increasing the row index by one multiplies entries in column k by wᵏ.</p>
<p>Because jk=kj, Fₙᵀ=Fₙ. This is ordinary complex symmetry. In general Fₙ is not Hermitian, and the unnormalized matrix is not unitary.</p>'''+note('<strong>Convention fixed.</strong> We retain the lecture’s positive exponential and use Fₙ for the unnormalized matrix throughout. Some transform conventions put the negative sign in the forward transform; exchanging signs exchanges the forward and inverse roles, with the corresponding normalization.')),
chapter('roots-on-the-unit-circle',1256.6,
 'Powers of wₙ step around the unit circle',
 'Multiplication adds angles, and wₙⁿ returns to one.',
 '07-roots-of-unity.svg',7,1450,'Blackboard sixth roots of one',
 'For n=6, w=e^(2πi/6) is a 60° step. Its powers 1,w,…,w⁵ are the six sixth roots of one, and w⁶=1. Board reference: 24:10.',
 eq('wₙ = cos(2π/n)+i sin(2π/n),<br>wₙʳ = e<sup>2πir/n</sup>, &nbsp; |wₙʳ|=1,<br>wₙⁿ=1.')+'''
<p>The exponential form is especially useful for powers: the angle multiplies by r. With n=6, the powers occur at 0°,60°,120°,180°,240°,300°, followed by 360°=0°.</p>
<p>The chosen wₙ is primitive: its first positive power that returns to one is n. Merely choosing a number whose nth power equals one is insufficient; choosing w=1 would make every Fourier column identical when n&gt;1.</p>'''+eq('wₙʳ=1 ⇔ r is a multiple of n,<br>overline(wₙʳ)=wₙ⁻ʳ.')+note('<strong>Primitive-root qualification.</strong> The lecture selects the first 2π/n step. The return-time condition explains why that choice supplies all n distinct roots and ultimately gives orthogonal columns.')),
chapter('the-four-point-matrix',1454.56,
 'For n=4, w=i and the Fourier matrix is explicit',
 'Reduce exponents modulo four to fill the sixteen entries.',
 '08-fourier-four.svg',8,1696,'Blackboard four-point Fourier matrix',
 'With w₄=i, the powers repeat 1,i,−1,−i. The matrix F₄ has rows (1,1,1,1), (1,i,−1,−i), (1,−1,1,−1), and (1,−i,−1,i). Board reference: 28:16.',
 eq('w₄=e<sup>iπ/2</sup>=i,<br>i⁰=1, &nbsp; i¹=i, &nbsp; i²=−1, &nbsp; i³=−i, &nbsp; i⁴=1.')+typed('<msub><mi>F</mi><mn>4</mn></msub>',F4,'F4=[1,1,1,1;1,i,-1,-i;1,-1,1,-1;1,-i,-1,i].')+'''
<p>For example, the entry at j=2,k=3 is i⁶=−1, and the bottom-right entry is i⁹=i. The row and column labels run from zero to three.</p>'''+eq('y=F₄x, &nbsp; yⱼ=Σₖ₌₀³ iʲᵏxₖ.')+'''
<p>This is a four-point discrete Fourier transform under our positive-exponent convention. The inverse will undo it using the conjugate transpose and a scale factor. Fast multiplication will come from breaking F₄ and larger Fourier matrices into smaller pieces.</p>'''),
chapter('fourier-column-orthogonality',1699.74,
 'Conjugating one column makes the Fourier cross-products vanish',
 'The lecture’s apparent sum of four becomes zero with the correct inner product.',
 '09-column-orthogonality.svg',9,1848,'Blackboard conjugation in the column test',
 'For zero-based columns f₁=(1,i,−1,−i)ᵀ and f₃=(1,−i,−1,i)ᵀ, f₁ᵀf₃=4 but f₁ᴴf₃=0. Board reference: 30:48.',
 typed('<msub><mi>f</mi><mn>1</mn></msub>',[[1],['i'],[-1],['−i']],'Fourier column f1=[1;i;-1;-i].')+typed('<msub><mi>f</mi><mn>3</mn></msub>',[[1],['−i'],[-1],['i']],'Fourier column f3=[1;-i;-1;i].')+eq('f₁ᵀf₃=1+1+1+1=4,<br>f₁ᴴf₃=1−1+1−1=0.')+'''
<p>The ordinary transpose tests a different bilinear product. Orthogonality in ℂⁿ uses the conjugate transpose.</p>
<p>For the general Fourier columns, the inner product becomes a geometric sum:</p>'''+eq('f<sub>a</sub>ᴴf<sub>b</sub> = Σⱼ₌₀ⁿ⁻¹ wₙ<sup>j(b−a)</sup>.<br>a=b ⇒ sum=n.<br>a≠b ⇒ sum=(1−rⁿ)/(1−r)=0,<br>where r=wₙ<sup>b−a</sup>≠1.')+note('<strong>General proof added.</strong> The lecture checks the four-point columns. The geometric-series proof explains all sizes. Here a,b∈{0,…,n−1}, so a≠b ensures that b−a is not a multiple of n.')),
chapter('normalization-and-inverse',1851.78,
 'Divide Fₙ by √n to obtain a unitary matrix',
 'Keep the raw transform and its unitary normalization distinct.',
 '10-normalization-and-inverse.svg',10,1953,'Blackboard normalization and inverse clarified',
 'Each Fourier column has squared length n. Therefore FₙᴴFₙ=nI, Uₙ=Fₙ/√n is unitary, and Fₙ⁻¹=Fₙᴴ/n. For n=4, U₄=F₄/2. Board reference: 32:33.',
 eq('FₙᴴFₙ=nI,<br>Uₙ=Fₙ/√n ⇒ UₙᴴUₙ=I,<br>Uₙ⁻¹=Uₙᴴ, &nbsp; Fₙ⁻¹=(1/n)Fₙᴴ.')+'''
<p>There are n entries of magnitude one in each Fourier column, so its length is √n. Dividing every column by √n gives orthonormal columns.</p>'''+eq('U₄=F₄/2,<br>F₄⁻¹=F₄ᴴ/4,<br>xₖ=(1/n)Σⱼ₌₀ⁿ⁻¹ wₙ⁻ʲᵏyⱼ when y=Fₙx.')+'''
<p>Changing to the conjugate transpose reverses the exponential’s sign. For the raw Fourier matrix, the factor 1/n is also necessary. For the unitary version, the scale is already shared between the forward and inverse transforms.</p>'''+note('<strong>Normalization tracked explicitly.</strong> The lecture temporarily includes a factor of 1/2 in its four-point matrix before discussing an inverse equal to the conjugate transpose. That statement applies to U₄. We reserve F₄ for the raw matrix, whose inverse includes 1/4.')),
chapter('connecting-half-size-transforms',1956.67,
 'The square of w₂ₘ is wₘ',
 'An even-indexed power in a large transform is a power in a half-size transform.',
 '11-half-size-roots.svg',11,2084,'Blackboard connection between 64 and 32',
 'For n=2m, wₙ²=e^(2πi/m)=wₘ. In particular w₆₄²=w₃₂. This root identity connects the entries of F₆₄ with two copies of F₃₂. Board reference: 34:44.',
 eq('n=2m,<br>wₙ²=e<sup>4πi/n</sup>=e<sup>2πi/m</sup>=wₘ,<br>wₙᵐ=e<sup>πi</sup>=−1.')+'''
<p>Squaring the n-th primitive root doubles its angle. It does not square the Fourier matrix: this is an identity between scalar roots.</p>
<p>As j runs over the first m output indices, the even input powers satisfy wₙʲ⁽²ʳ⁾=wₘʲʳ. The odd input powers have one extra factor wₙʲ. This is the algebra behind the two smaller transforms.</p>'''+eq('w₆₄²=w₃₂; &nbsp; w₈²=w₄=i; &nbsp; w₄²=w₂=−1.')+note('<strong>Two root identities made explicit.</strong> The lecture emphasizes the squared-root connection. The identity wₙᵐ=−1 also explains the minus sign when the upper and lower output halves are combined.')),
chapter('the-sparse-fourier-factorization',2086.44,
 'Factor F₂ₘ into a permutation, two smaller transforms, and a sparse combination',
 'Read the factors from right to left in the order they act on a vector.',
 '12-sparse-factorization.svg',12,2205,'Blackboard factorization with dimensions supplied',
 'F₂ₘ=[I D; I −D] diag(Fₘ,Fₘ) P, where P puts even input indices before odd indices and D=diag(1,w₂ₘ,…,w₂ₘ^(m−1)). All three factors are 2m by 2m. Board reference: 36:45.',
 math('<msub><mi>F</mi><mrow><mn>2</mn><mi>m</mi></mrow></msub><mo>=</mo>'+mat([['I','D'],['I','−D']])+mat([['Fₘ','0'],['0','Fₘ']])+'<mi>P</mi>',
 'F2m equals [I,D;I,-D] times block diagonal [Fm,0;0,Fm] times P.')+eq('D=diag(1,w₂ₘ,…,w₂ₘ<sup>m−1</sup>).')+'''
<p>Each displayed block is m by m. First P rearranges the input, next the block diagonal matrix performs two independent m-point transforms, and finally the left factor combines their results.</p>
<p>The central block has two zero blocks, so applying it costs two m-point transforms. The outside factors have only O(n) nonzero entries. They do not require dense n-by-n multiplication.</p>'''+eq('For n=64: one F₆₄ becomes two F₃₂ transforms<br>plus a permutation and sparse combination.')+note('<strong>Factorization completed.</strong> The lecture introduces the two F₃₂ blocks and then fills in the outside factors. The full formula here includes both factors from the outset; the next two sections explain them.')),
chapter('separate-even-and-odd-inputs',2207.57,
 'The permutation collects x₀,x₂,… before x₁,x₃,…',
 'Zero-based even and odd labels determine the two transform inputs.',
 '13-even-odd-permutation.svg',13,2293,'Blackboard input permutation',
 'P(x₀,x₁,…,xₙ₋₁)ᵀ=(x₀,x₂,…,xₙ₋₂,x₁,x₃,…,xₙ₋₁)ᵀ. For n=8 the index order is 0,2,4,6,1,3,5,7. Board reference: 38:13.',
 eq('x_even=(x₀,x₂,…,x₂ₘ₋₂)ᵀ,<br>x_odd=(x₁,x₃,…,x₂ₘ₋₁)ᵀ,<br>Px=(x_even; x_odd).')+'''
<p>The permutation changes storage order, without adding or scaling entries. Its upper m rows select the even indices; its lower m rows select the odd indices.</p>'''+typed('<msub><mi>P</mi><mn>4</mn></msub>',[[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]],'P4 has rows selecting input indices 0,2,1,3.')+'''
<p>For n=4, P₄x=(x₀,x₂,x₁,x₃)ᵀ. The two F₂ blocks then act on (x₀,x₂)ᵀ and (x₁,x₃)ᵀ separately.</p>'''+note('<strong>Indexing clarified.</strong> The lecture corrects itself while naming “odd” and “even” components. With indices beginning at zero, the first group is 0,2,4,… . The small permutation matrix is an added explicit example. A permutation can be implemented by indexing or data movement; its wall-clock cost is not literally zero.')),
chapter('twiddle-factors-and-the-butterfly',2297.42,
 'A diagonal twiddle matrix combines the two half transforms',
 'The same product is added in one output and subtracted in the paired output.',
 '14-twiddle-butterfly.svg',14,2388,'Blackboard diagonal factor with worked transform added',
 'Let E=Fₘx_even and O=Fₘx_odd. Then yⱼ=Eⱼ+wₙʲOⱼ and yⱼ₊ₘ=Eⱼ−wₙʲOⱼ for 0≤j<m. Each product wₙʲOⱼ is reused. Board reference: 39:48.',
 eq('E=Fₘx_even, &nbsp; O=Fₘx_odd,<br>yⱼ=Eⱼ+wₙʲOⱼ,<br>yⱼ₊ₘ=Eⱼ−wₙʲOⱼ, &nbsp; j=0,…,m−1.')+'''
<p>The entries of D are called twiddle factors. Multiplying DO takes m scalar multiplications in the lecture’s nominal count. Once DO is known, the two output blocks are E+DO and E−DO.</p>
<p>To verify the formula, split the defining sum into even and odd input indices:</p>'''+eq('yⱼ=Σᵣ₌₀ᵐ⁻¹ wₙʲ⁽²ʳ⁾x₂ᵣ + Σᵣ₌₀ᵐ⁻¹ wₙʲ⁽²ʳ⁺¹⁾x₂ᵣ₊₁<br>=Eⱼ+wₙʲOⱼ.<br>wₙᵐ=−1 ⇒ yⱼ₊ₘ=Eⱼ−wₙʲOⱼ.')+'''
<p>For an added complete example, take n=4 and x=(1,2,3,4)ᵀ. Since w₄=i, the two two-point transforms and diagonal product are</p>'''+typed('<mi>E</mi>',[[4],[-2]],'E=F2[1;3]=[4;-2].')+typed('<mi>O</mi>',[[6],[-2]],'O=F2[2;4]=[6;-2].')+typed('<mi>D</mi><mi>O</mi>',[[6],['−2i']],'DO=diag(1,i)O=[6;-2i].')+typed('<mi>y</mi>',[[10],['−2−2i'],[-2],['−2+2i']],'F4[1;2;3;4]=[10;-2-2i;-2;-2+2i].')+note('<strong>Algebra and numerical example added.</strong> The lecture states the diagonal and its cost, leaving the sum check to the audience. The derivation and four-point calculation verify the signs and the output order. No additional factor of 1/√n is used in these raw transforms.')),
chapter('repeat-the-split-recursively',2390.58,
 'Split each half transform again until size one',
 'Each stage repeats the same even/odd split and combination.',
 '15-recursion-and-bit-reversal.svg',15,2534,'Blackboard recursive factorization',
 'F₆₄ splits into two F₃₂ transforms, then four F₁₆ transforms, and continues to size one. Recursive input separation leads to bit-reversed leaf order for power-of-two sizes. Board reference: 42:14.',
 eq('64 → 2×32 → 4×16 → 8×8<br>→ 16×4 → 32×2 → 64×1.')+'''
<p>The first split separates even from odd indices. Splitting again sorts the evens into indices congruent to 0 or 2 modulo four, and the odds into indices congruent to 1 or 3 modulo four.</p>
<p>For n=8, fully expanding this recursive input ordering gives</p>'''+eq('0,4,2,6,1,5,3,7.')+'''
<p>Write each original index in three binary digits and reverse those digits: 001 becomes 100, so index 1 goes to position 4. This explains the bit-reversal pattern.</p>
<p>A recursive implementation can perform these selections as it descends. An iterative implementation may arrange the permutation in advance. The completed transform still returns y₀,…,yₙ₋₁ in ordinary order when the stated combinations are followed.</p>'''+note('<strong>Permutation pattern completed.</strong> The lecture describes repeated even/odd separation. The n=8 list, binary interpretation, and implementation distinction are added. For n=64, indices congruent to 0 modulo four begin 0,4,8,12,16,… .')),
chapter('why-the-count-is-n-log-n',2535.68,
 'There are log₂n stages, each with n/2 twiddle products',
 'The multiplication count follows a recurrence; additions have their own count.',
 '16-operation-count.svg',16,2718,'Blackboard multiplication count with arithmetic model specified',
 'For n=2ᵖ, M(n)=2M(n/2)+n/2 with M(1)=0 gives M(n)=(n/2)log₂n. This counts nominal complex twiddle multiplications. The two output combinations also require n additions/subtractions per stage. Board reference: 45:18.',
 eq('M(n)=2M(n/2)+n/2, &nbsp; M(1)=0,<br>M(n)=(n/2)log₂n, &nbsp; n=2ᵖ.')+'''
<p>At the top stage there are n/2 twiddle products. At the next stage there are two transforms, each using n/4 products, so the total is still n/2. This repeats for log₂n stages, until every transform has size one.</p>'''+eq('Level ℓ: 2ˡ transforms × n/2ˡ⁺¹ products = n/2.<br>Total: (n/2) × log₂n.')+'''
<p>There are also two additions/subtractions per paired output: n at each stage. Counting them separately gives</p>'''+eq('A(n)=2A(n/2)+n, &nbsp; A(1)=0,<br>A(n)=n log₂n.')+note('<strong>Cost model specified.</strong> The lecture’s ½n log₂n is a nominal count of complex multiplications, including multiplication by trivial twiddle factors such as 1. It is not the total number of real-machine operations. Implementations can skip or simplify trivial products; memory traffic, additions, and hardware also affect elapsed time. The overall arithmetic order is O(n log n).')),
chapter('a-thousand-point-transform',2719.10,
 'For n=1024, the nominal product count falls from 1,048,576 to 5,120',
 'The savings come from the structured factors of this particular matrix.',
 '17-fft-savings.svg',17,2825,'Blackboard final count and synthesis',
 'At n=2¹⁰=1024, the dense n² product count is 1,048,576, while (n/2)log₂n is 5,120, a ratio of 204.8. The lecture describes an approximately 200-fold arithmetic reduction. Board reference: 47:05.',
 eq('n=1024=2¹⁰,<br>n²=1,048,576,<br>(n/2)log₂n=512×10=5,120,<br>1,048,576 / 5,120 = 204.8.')+'''
<p>The lecture rounds this to a factor of about 200. This compares nominal scalar multiplication counts, rather than guaranteeing a 200-fold wall-clock speedup.</p>
<p>Unitary normalization makes the inverse a conjugate transpose and preserves lengths. The FFT’s speed comes from something more specific: the Fourier roots satisfy the half-size identities that produce sparse recursive factors. An arbitrary unitary matrix need not admit this FFT factorization.</p>
<p>The inverse transform uses conjugated roots and the appropriate overall normalization, so the same factorization idea gives a fast inverse. The next lecture returns to real matrices and positive definiteness.</p>'''+note('<strong>Final connection qualified.</strong> The recording closes by linking the transform to orthonormal columns. Orthogonality explains the simple inverse; the special Fourier entry pattern explains the fast algorithm. Exact counts and this distinction are made explicit here.')+'''
<aside class="takeaway"><span>Complex geometry meets computation</span><p>Conjugate transpose gives the right inner product. Fourier columns become unitary after normalization. Even/odd splitting and roots of unity turn the dense transform into O(n log n) arithmetic.</p></aside>'''),
]

def figure(ch, number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-26-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Complex norms, the Hermitian example, the Fourier matrices, and the recursive factorization follow the lecture. Added proof steps, numerical transform, normalization distinctions, indexing details, and operation-count qualifications are identified in the study text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-26-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-26-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-26/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-26-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__=='__main__':main()
