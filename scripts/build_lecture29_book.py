#!/usr/bin/env python3
"""Build Lecture 29's source-preserving singular value decomposition edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed,note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='29')
FIGURES=ROOT/'book/lecture-29/figures'
A=[[4,4],[-3,3]]
G=[[25,7],[7,25]]
H=[[32,0],[0,18]]
B=[[4,3],[8,6]]
GB=[[80,60],[60,45]]
HB=[[25,50],[50,100]]
V0=[[1,1],[1,-1]]
U=[[1,0],[0,-1]]
UB0=[[1,2],[2,-1]]
VB=[[F(4,5),F(3,5)],[F(3,5),F(-4,5)]]
def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
CHAPTERS=[]
def add(id,start,title,deck,figure,frameTime,caption,notes):
    CHAPTERS.append(dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes))

add('two-orthogonal-factors-and-one-diagonal',0,
 'Every real matrix has an SVD: A=UΣVᵀ',
 'Symmetric positive definite matrices provide the familiar special case.',
 '01-svd-and-spectral-theorem.svg',150,
 'The full SVD of real m-by-n A uses orthogonal U and V and rectangular diagonal Σ with nonnegative singular values. For symmetric positive definite A, an eigenbasis gives U=V=Q and Σ=Λ',
 eq('A=UΣVᵀ,<br>UᵀU=Iₘ, &nbsp; VᵀV=Iₙ,<br>σ₁≥σ₂≥⋯≥σᵣ>0.')+'''
<p>The singular value decomposition applies to every real matrix, including rectangular and rank-deficient matrices. It uses two orthonormal bases: one for inputs and one for outputs. The middle factor records the stretching along the corresponding directions.</p>
<p>For a real symmetric positive definite matrix, orthogonal diagonalization already gives A=QΛQᵀ with positive diagonal entries in Λ. That is an SVD after ordering the eigenvalues. A general matrix needs different factors U and V.</p>'''+note('<strong>Conventions.</strong> We use the full SVD: U is m×m, Σ is m×n, and V is n×n. The rank is r, and exactly r diagonal entries are positive. Remaining diagonal entries, where present, are zero. Orthogonal matrices may include reflections. Over complex scalars, replace transpose by conjugate transpose and orthogonal by unitary.'))
add('orthogonal-inputs-with-orthogonal-images',181.88,
 'Choose orthogonal input directions whose images stay orthogonal',
 'An arbitrary orthonormal basis usually loses orthogonality under A.',
 '02-circle-to-ellipse.svg',305,
 'The SVD selects special orthonormal input vectors vᵢ whose images Avᵢ are mutually orthogonal. The computed illustration previews A=[4 4;−3 3], which maps a unit circle to an ellipse',
 eq('vᵢᵀvⱼ=0 &nbsp; (i≠j)<br>does not generally imply (Avᵢ)ᵀ(Avⱼ)=0.')+'''
<p>Gram–Schmidt can produce an orthonormal basis for the row space. That alone does not arrange its images into perpendicular directions in the column space. The SVD asks for both properties at once.</p>
<p>For the right basis, the unit directions vᵢ map to perpendicular vectors of lengths σᵢ. In two dimensions an invertible matrix sends the unit circle to an ellipse; the left singular vectors give its axis directions, and the singular values give its semiaxis lengths.</p>'''+note('<strong>Computed illustration.</strong> The ellipse uses the lecture’s first numerical matrix, introduced shortly afterward. The diagram samples the actual map x↦Ax rather than assuming that the coordinate axes are singular directions.'))
add('the-paired-vector-equations',348.22,
 'The central relation is Avᵢ=σᵢuᵢ',
 'Separate the unit direction from its stretching factor.',
 '03-paired-vector-equations.svg',500,
 'For i=1,…,r, the orthonormal right and left singular vectors satisfy Avᵢ=σᵢuᵢ. Collecting those columns gives AVᵣ=UᵣΣᵣ',
 eq('Av₁=σ₁u₁, &nbsp; …, &nbsp; Avᵣ=σᵣuᵣ,<br>AVᵣ=UᵣΣᵣ,<br>Vᵣ=[v₁ ⋯ vᵣ], &nbsp; Uᵣ=[u₁ ⋯ uᵣ].')+'''
<p>The vectors v₁,…,vᵣ form an orthonormal basis for the row space, and u₁,…,uᵣ form one for the column space. The singular values are positive lengths: σᵢ=‖Avᵢ‖.</p>
<p>In these paired bases, A does not mix different directions. It takes the i-th input basis vector to a positive multiple of the i-th output basis vector. The factors need not be eigenvectors of A, which may not even be square.</p>'''+note('<strong>Reduced notation.</strong> Here Vᵣ is n×r, Uᵣ is m×r, and Σᵣ is r×r. Their columns are orthonormal, so VᵣᵀVᵣ=UᵣᵀUᵣ=Iᵣ, but these rectangular basis matrices do not generally have two-sided inverses.'))
add('complete-the-nullspace-bases',567.43,
 'Complete both bases with the nullspaces',
 'The first numerical example is invertible, but the general formula must allow zeros.',
 '04-full-svd-dimensions.svg',735,
 'For rank-r A in Rᵐˣⁿ, V=[Vᵣ V₀] adds an orthonormal basis of N(A), while U=[Uᵣ U₀] adds one of N(Aᵀ). The diagonal Σ is m-by-n',
 matrix('A',A)+'''
<p>The lecture introduces A=[4 4;−3 3]. Its determinant is 24, so its row and column spaces both equal R² and there are no null directions. Since A is not symmetric, an orthonormal eigenbasis of A is not available.</p>'''+eq('V=[v₁ ⋯ vᵣ | vᵣ₊₁ ⋯ vₙ],<br>U=[u₁ ⋯ uᵣ | uᵣ₊₁ ⋯ uₘ],<br>Avⱼ=0 &nbsp; (r<j≤n).')+'''
<p>For a general m×n matrix, the right nullspace has dimension n−r and the left nullspace has dimension m−r. Completing the bases makes V and U square orthogonal matrices. The zero portions of Σ account for directions that do not couple the two spaces.</p>'''+note('<strong>Index clarification.</strong> The recording briefly interchanges m and n while completing the bases. Input vectors vⱼ live in Rⁿ and run through vₙ; output vectors uᵢ live in Rᵐ and run through uₘ. A wide full-row-rank matrix can have a right nullspace even if every one of its min(m,n) diagonal positions in Σ is positive; its extra zero columns still annihilate those directions.'))
add('from-av-to-the-factorization',748.26,
 'AV=UΣ becomes A=UΣVᵀ',
 'Use the inverse of the complete orthogonal input basis.',
 '05-change-of-coordinates.svg',780,
 'With complete square orthogonal bases, AV=UΣ and V⁻¹=Vᵀ yield A=UΣVᵀ. Equivalently UᵀAV=Σ',
 eq('AV=UΣ,<br>A=UΣV⁻¹=UΣVᵀ,<br>UᵀAV=Σ.')+'''
<p>To apply A, first express an input x in the right singular basis: z=Vᵀx. Next apply the diagonal stretching Σz. Finally, U turns those output coordinates back into the original output space.</p>
<p>Both orthogonal changes preserve lengths. All changes in length, including the loss of null directions, occur in Σ. This is a change of input and output bases independently; it is not the similarity transformation M⁻¹AM from the previous lecture.</p>''')
add('ata-removes-the-left-factor',786.02,
 'AᵀA reveals V and the squares of the singular values',
 'The middle orthogonal factors cancel.',
 '06-gram-diagonalization.svg',950,
 'From A=UΣVᵀ, AᵀA=VΣᵀΣVᵀ. Thus the right singular vectors are orthonormal eigenvectors of the symmetric positive semidefinite Gram matrix',
 eq('AᵀA=(VΣᵀUᵀ)(UΣVᵀ)<br>=VΣᵀΣVᵀ,<br>AᵀAvᵢ=σᵢ²vᵢ.')+'''
<p>The matrix U disappears because UᵀU=Iₘ. The n×n diagonal matrix ΣᵀΣ has entries σ₁²,…,σᵣ² followed by n−r zeros. The spectral theorem therefore supplies an orthonormal eigenbasis V.</p>
<p>Its eigenvalues are nonnegative because xᵀAᵀAx=‖Ax‖²≥0. It is positive definite exactly when A has full column rank. The first example satisfies that condition; a general matrix need not.</p>'''+note('<strong>Existence argument completed.</strong> Choose orthonormal eigenvectors vᵢ for the positive eigenvalues λᵢ of AᵀA, set σᵢ=√λᵢ, and define uᵢ=Avᵢ/σᵢ. Then uᵢᵀuⱼ=vᵢᵀAᵀAvⱼ/(σᵢσⱼ)=δᵢⱼ. Complete these vectors to orthonormal bases to obtain the SVD. This proves existence rather than only deriving a necessary property of a proposed factorization.'))
add('aat-and-the-pairing-rule',967.31,
 'AAᵀ reveals U, with each positive pair linked by A',
 'Take positive square roots and coordinate the vector choices.',
 '07-left-and-right-gram-matrices.svg',1008,
 'AAᵀ=UΣΣᵀUᵀ. Positive singular values satisfy AᵀAvᵢ=σᵢ²vᵢ, AAᵀuᵢ=σᵢ²uᵢ, Avᵢ=σᵢuᵢ, and Aᵀuᵢ=σᵢvᵢ',
 eq('AAᵀ=UΣΣᵀUᵀ,<br>uᵢ=Avᵢ/σᵢ, &nbsp; Aᵀuᵢ=σᵢvᵢ &nbsp; (σᵢ>0).')+'''
<p>The positive eigenvalues of AᵀA and AAᵀ are the same squared singular values. Once a positive σᵢ and vᵢ are selected, applying A and normalizing gives the matching uᵢ.</p>
<p>Computing both eigensystems separately identifies the left and right subspaces, but their vectors must still be paired consistently. A sign choice on one side requires the same sign choice on the other. Within repeated positive singular values, the corresponding bases must undergo the same orthogonal change.</p>'''+note('<strong>Rectangular qualification.</strong> The two Gram matrices have sizes n×n and m×m. Their positive spectra agree with multiplicity, while their zero multiplicities are n−r and m−r. For example A=[1 0] gives AᵀA=diag(1,0) but AAᵀ=[1]. This refines the recording’s later informal statement about swapping product order.'))
add('first-example-right-singular-vectors',1022.52,
 'The first Gram matrix has eigenvalues 32 and 18',
 'Normalize (1,1) and (1,−1).',
 '08-first-gram-eigenpairs.svg',1180,
 'For A=[4 4;−3 3], AᵀA=[25 7;7 25]. The normalized eigenvectors (1,1)ᵀ/√2 and (1,−1)ᵀ/√2 have eigenvalues 32 and 18',
 matrix('AᵀA',G)+eq('AᵀA(1,1)ᵀ=32(1,1)ᵀ,<br>AᵀA(1,−1)ᵀ=18(1,−1)ᵀ,<br>v₁=(1,1)ᵀ/√2, &nbsp; v₂=(1,−1)ᵀ/√2.')+'''
<p>Multiplying AᵀA adds its row entries along (1,1), giving 25+7=32, and subtracts them along (1,−1), giving 25−7=18. These vectors are perpendicular and each has length √2.</p>
<p>Dividing by √2 makes them unit vectors without changing the eigenvalues. The singular values are the positive square roots, not 32 and 18 themselves.</p>''')
add('assemble-v-and-sigma',1188.50,
 'The singular values are 4√2 and 3√2',
 'Two factors are known; the left factor still needs compatible signs.',
 '09-first-v-and-sigma.svg',1265,
 'For the chosen right vectors, V=(1/√2)[1 1;1 −1] and Σ=diag(√32,√18)=diag(4√2,3√2). Here V happens to equal Vᵀ',
 matrix('√2 V',V0)+eq('V=(1/√2) [1 1;1 −1],<br>Σ=diag(√32,√18)=diag(4√2,3√2),<br>Vᵀ=V, &nbsp; VᵀV=I₂.')+'''
<p>The columns of V are v₁ and v₂ in that order. Since this particular V is symmetric, transposing it leaves its entries unchanged. That convenience is special to the example.</p>
<p>At this stage the target is A=UΣVᵀ. The positive diagonal entries in Σ are fixed, but they do not determine the signs of the columns in U without also using Avᵢ=σᵢuᵢ.</p>''')
add('first-example-left-gram-matrix',1285.78,
 'AAᵀ is diagonal, but its eigenvector signs are still free',
 'The same squared stretches appear in a different basis.',
 '10-first-left-gram.svg',1510,
 'The first example gives AAᵀ=diag(32,18). Its eigenlines are the coordinate axes, but either sign along each axis is an eigenvector; matching A requires the correct pairing',
 matrix('AAᵀ',H)+eq('AAᵀe₁=32e₁, &nbsp; AAᵀe₂=18e₂,<br>tr(AᵀA)=tr(AAᵀ)=50,<br>det(AᵀA)=det(AAᵀ)=576.')+'''
<p>The first and second rows of A are perpendicular: 4(−3)+4(3)=0. Their squared lengths are 32 and 18, so AAᵀ is diagonal.</p>
<p>The lecture initially chooses U=I from this eigensystem. That gives valid unit eigenvectors of AAᵀ, but the signs of those vectors have not yet been matched to the previously chosen columns of V. This is the source of the next calculation’s mismatch.</p>'''+note('<strong>What the Gram matrices forget.</strong> Both A and an output-reflected version can have the same Gram spectra. Squaring singular values removes sign information, so the two eigensystems alone do not select a compatible SVD.'))
add('resolve-the-sign-mismatch',1521.94,
 'The chosen v₂ requires u₂=−e₂',
 'Keep the singular values nonnegative and change the matching vector sign.',
 '11-corrected-first-svd.svg',1655,
 'With v₂=(1,−1)ᵀ/√2, Av₂=(0,−3√2)ᵀ, so u₂=−e₂. The corrected SVD uses U=diag(1,−1); equivalently choose v₂=(−1,1)ᵀ/√2 and U=I',
 eq('Av₁=(4√2,0)ᵀ=σ₁e₁,<br>Av₂=(0,−3√2)ᵀ=σ₂(−e₂).')+matrix('U',U)+eq('UΣVᵀ<br>=diag(1,−1) diag(4√2,3√2)<br>·(1/√2)[1 1;1 −1]<br>=[4 4;−3 3]=A.')+'''
<p>Using U=I with the earlier V gives [4 4;3 −3], which has the wrong second row. Choosing u₂=−e₂ fixes that row while leaving the positive σ₂=3√2 untouched.</p>
<p>Alternatively, keep U=I and reverse the second right vector: v₂=(−1,1)ᵀ/√2. Both choices are valid SVDs. One may reverse a matched pair uᵢ,vᵢ together without changing the product σᵢuᵢvᵢᵀ.</p>'''+note('<strong>Editorial correction of an unresolved example.</strong> The recording notices the opposite signs and leaves the example to revisit later. The calculation here supplies the resolution. Eigenvectors of the two Gram matrices cannot be chosen with independent signs; uᵢ=Avᵢ/σᵢ fixes the pairing. The original discussion, including the captions transcribing “sign” as “sine,” remains unchanged below.'))
add('rank-one-and-the-four-lines',1690.91,
 'The second example has rank one',
 'Its row and column spaces are lines, each with a perpendicular nullspace.',
 '12-rank-one-subspaces.svg',1836,
 'For B=[4 3;8 6]=(1,2)ᵀ(4,3), the row space is span(4,3), the column space is span(1,2), N(B)=span(3,−4), and N(Bᵀ)=span(2,−1)',
 matrix('B',B)+eq('B=(1,2)ᵀ(4,3), &nbsp; rank B=1,<br>C(Bᵀ)=span{(4,3)ᵀ},<br>N(B)=span{(3,−4)ᵀ},<br>C(B)=span{(1,2)ᵀ},<br>N(Bᵀ)=span{(2,−1)ᵀ}.')+'''
<p>The second row is twice the first, and every column is a multiple of (1,2)ᵀ. There is one independent row and one independent column.</p>
<p>The null directions follow from dot products: 4·3+3·(−4)=0 and 1·2+2·(−1)=0. The input null line maps to zero. Every output lies on the column line, so the left-null line is perpendicular to every possible output.</p>'''+note('<strong>Notation.</strong> The lecture reuses the letter A for this example. We call it B in the study text to distinguish it from the preceding full-rank matrix. The recording briefly calls the example rectangular before writing this two-by-two matrix; both worked examples are square.'))
add('normalize-the-rank-one-directions',1842.26,
 'Normalize the row and column directions separately',
 'The input direction has length 5; the output direction has length √5.',
 '13-rank-one-unit-vectors.svg',1950,
 'For the rank-one example, v₁=(4/5,3/5)ᵀ and u₁=(1,2)ᵀ/√5. The image Bv₁=(5,10)ᵀ has length 5√5',
 matrix('v₁',[[F(4,5)],[F(3,5)]])+matrix('√5 u₁',[[1],[2]])+eq('‖(4,3)ᵀ‖=5, &nbsp; ‖(1,2)ᵀ‖=√5,<br>Bv₁=(5,10)ᵀ=5√5 u₁,<br>σ₁=5√5=√125.')+'''
<p>In one-dimensional row and column spaces there is only one direction to normalize, up to sign. Choosing both displayed directions makes the stretching factor positive.</p>
<p>The outer product also gives the answer directly: B=(1,2)ᵀ(4,3)=(√5u₁)(5v₁ᵀ)=5√5u₁v₁ᵀ. This is the reduced rank-one SVD.</p>'''+note('<strong>Direct check supplied.</strong> The lecture obtains σ₁ through BᵀB next. Computing Bv₁ and normalizing the outer product gives an independent confirmation.'))
add('rank-one-gram-eigenvalues',1975.04,
 'The second Gram matrix has eigenvalues 125 and 0',
 'Rank one supplies the zero; the trace supplies the positive root.',
 '14-rank-one-gram.svg',2065,
 'BᵀB=[80 60;60 45] has rank 1, trace 125, determinant 0, and eigenvalues 125 and 0. Hence the singular values are √125 and 0',
 matrix('BᵀB',GB)+eq('tr(BᵀB)=80+45=125,<br>det(BᵀB)=80·45−60²=0,<br>BᵀB(4,3)ᵀ=125(4,3)ᵀ,<br>BᵀB(3,−4)ᵀ=0.')+'''
<p>The Gram matrix has the same rank and nullspace as B. There is one positive eigenvalue and one zero eigenvalue. Their sum is 125, so the positive one must be 125.</p>
<p>Taking the nonnegative square roots yields σ₁=√125=5√5 and σ₂=0. There is no need to divide by σ₂ to construct a null vector; choose its orthonormal direction directly.</p>''')
add('complete-and-check-the-rank-one-svd',2068.78,
 'Complete U and V, then multiply all three factors',
 'The null directions fill out the bases and contribute a zero term.',
 '15-complete-rank-one-svd.svg',2185,
 'B=UΣVᵀ with U=(1/√5)[1 2;2 −1], Σ=diag(5√5,0), and V=[4/5 3/5;3/5 −4/5]. Both U and V are orthogonal',
 matrix('√5 U',UB0)+matrix('V',VB)+eq('U=(1/√5)[1 2;2 −1],<br>Σ=diag(5√5,0),<br>V=[4/5 3/5;3/5 −4/5],<br>UᵀU=VᵀV=I₂,<br>UΣ=[5 0;10 0],<br>UΣVᵀ=[4 3;8 6]=B.')+'''
<p>The second right vector (3/5,−4/5)ᵀ lies in N(B), and the second left vector (2,−1)ᵀ/√5 lies in N(Bᵀ). Each is perpendicular to the first vector on its own side.</p>
<p>Only the first column of UΣ is nonzero. The product is therefore the single outer product σ₁u₁v₁ᵀ. The signs of the unused nullspace vectors can be changed independently because they multiply zero.</p>''')
add('orthonormal-bases-for-all-four-subspaces',2226.79,
 'The singular vectors give bases for all four fundamental subspaces',
 'Separate the positive-stretch columns from the remaining columns.',
 '16-four-subspace-bases.svg',2320,
 'The first r columns of V span C(Aᵀ), the first r columns of U span C(A), the remaining n−r columns of V span N(A), and the remaining m−r columns of U span N(Aᵀ)',
 '''<div class="table-scroll"><table class="case-table"><thead><tr><th>Subspace</th><th>Orthonormal basis</th><th>Dimension</th></tr></thead><tbody><tr><td>Row space C(Aᵀ)</td><td>v₁,…,vᵣ</td><td>r</td></tr><tr><td>Column space C(A)</td><td>u₁,…,uᵣ</td><td>r</td></tr><tr><td>Nullspace N(A)</td><td>vᵣ₊₁,…,vₙ</td><td>n−r</td></tr><tr><td>Left nullspace N(Aᵀ)</td><td>uᵣ₊₁,…,uₘ</td><td>m−r</td></tr></tbody></table></div>'''+'''
<p>The orthogonality of the full bases expresses the fundamental decompositions Rⁿ=C(Aᵀ)⊕N(A) and Rᵐ=C(A)⊕N(Aᵀ). Every input has a row-space part and an orthogonal nullspace part.</p>
<p>Only the row-space part contributes to Ax. The resulting output lies entirely in the column space; it has no component in the left nullspace.</p>'''+note('<strong>Projector identities supplied.</strong> The orthogonal projectors are VᵣVᵣᵀ onto the row space, UᵣUᵣᵀ onto the column space, Iₙ−VᵣVᵣᵀ onto N(A), and Iₘ−UᵣUᵣᵀ onto N(Aᵀ). These follow directly from the orthonormal bases.'))
add('diagonal-action-and-rank-one-pieces',2349.40,
 'In singular coordinates, each direction acts independently',
 'The full matrix is a sum of r matched rank-one pieces.',
 '17-independent-stretches.svg',2398,
 'For any input x, Ax=Σᵢ₌₁ʳ σᵢuᵢ(vᵢᵀx), so A=Σᵢ₌₁ʳ σᵢuᵢvᵢᵀ. Orthogonality removes coupling between the singular directions',
 eq('x=Σⱼ₌₁ⁿ (vⱼᵀx)vⱼ,<br>Ax=Σᵢ₌₁ʳ σᵢ(vᵢᵀx)uᵢ,<br>A=Σᵢ₌₁ʳ σᵢuᵢvᵢᵀ.')+'''
<p>The coefficient vᵢᵀx measures the input along a right singular vector. Multiplication by σᵢ changes its length, and uᵢ gives the output direction. Input coefficients in N(A) disappear.</p>
<p>Because the uᵢ are orthonormal, ‖Ax‖²=Σᵢ₌₁ʳ σᵢ²(vᵢᵀx)². For a nonzero matrix, the largest singular value is the maximum stretch of a unit vector, attained at v₁. The smallest positive singular value gives the minimum stretch restricted to unit vectors in the row space.</p>'''+note('<strong>Expansion and stretch bounds supplied.</strong> The lecture ends with independent action in the four-subspace bases. The sum of outer products and norm identity write that conclusion explicitly. If A has a nontrivial nullspace, its minimum stretch over the entire unit sphere is zero, even when all the row-space stretches are positive.')+'''
<aside class="takeaway"><span>The SVD</span><p>Choose the right orthonormal basis in each space. Then every matrix becomes independent nonnegative stretches, with zero action on its null directions.</p></aside>''')


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-29-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. The two numerical SVD examples and four-subspace discussion follow the lecture. The sign correction, constructive existence proof, rectangular qualifications, computed geometry, and completed checks are editorial additions identified in the text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-29-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-29-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-29/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-29-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
