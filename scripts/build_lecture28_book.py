#!/usr/bin/env python3
"""Build the standalone reading edition of Lecture 28 from retained sources."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed, note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='28')
FIGURES=ROOT/'book/lecture-28/figures'
A=[[2,1],[1,2]]
M=[[1,4],[0,1]]
MI=[[1,-4],[0,1]]
B=[[-2,-15],[1,6]]
S=[[1,1],[1,-1]]
J=[[4,1],[0,4]]
C=[[5,1],[-1,3]]
P=[[1,1],[-1,0]]
J22=[[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]
J31=[[0,1,0,0],[0,0,1,0],[0,0,0,0],[0,0,0,0]]

def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
def chapter(id,start,title,deck,figure,frameTime,caption,notes):
    return dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes)
CHAPTERS=[]
def add(*args):CHAPTERS.append(chapter(*args))

add('inverse-preserves-positive-definiteness',0,
 'The inverse of a positive definite matrix is positive definite',
 'Begin by choosing the test that makes the question easy.',
 '01-positive-inverse.svg',160,
 'A real symmetric positive definite matrix has positive eigenvalues; its inverse is symmetric with reciprocal, still positive, eigenvalues',
 eq('A=Aᵀ, &nbsp; Axᵢ=λᵢxᵢ, &nbsp; λᵢ>0<br>⇒ A⁻¹xᵢ=(1/λᵢ)xᵢ, &nbsp; 1/λᵢ>0.')+'''
<p>The lecture opens by extending the previous discussion of positive definiteness. Throughout this opening, positive definite means real symmetric with xᵀAx>0 for every nonzero x.</p>
<p>Positive eigenvalues make A invertible. Its inverse is symmetric because (A⁻¹)ᵀ=(Aᵀ)⁻¹=A⁻¹. The reciprocal eigenvalues are positive, so the eigenvalue test settles the question immediately.</p>'''+note('<strong>Alternative proof supplied.</strong> For x≠0, put y=A⁻¹x≠0. Then xᵀA⁻¹x=yᵀAy>0. The expression in the opening captions transcribed as “x transpose I x” refers to the defining quadratic form xᵀAx; all original caption wording remains below.'))
add('sum-of-positive-definite-matrices',167.56,
 'The sum is positive definite even when its eigenvalues are unknown',
 'Quadratic forms add directly.',
 '02-positive-sum.svg',250,
 'For symmetric positive definite A and B of the same size, xᵀ(A+B)x=xᵀAx+xᵀBx>0 for every nonzero x',
 eq('xᵀ(A+B)x=xᵀAx+xᵀBx>0 &nbsp; (x≠0).')+'''
<p>The sum A+B is symmetric. Each summand on the right is strictly positive for the same nonzero vector, proving positivity of the sum.</p>
<p>We do not need the individual eigenvalues of A+B. In general, adding matrices does not add their eigenvalues pair by pair, because their eigenvector bases can differ. The quadratic-form definition avoids that difficulty.</p>'''+note('<strong>Extension supplied.</strong> Any positive weighted sum αA+βB with α,β>0 is positive definite by the same argument. This argument concerns addition; it does not assert that the product AB is symmetric or positive definite.'))
add('gram-matrix-is-nonnegative',271.26,
 'AᵀA is always positive semidefinite',
 'Reassociate the product to reveal a squared length.',
 '03-gram-length.svg',520,
 'For real m-by-n A and x in Rⁿ, xᵀAᵀAx=(Ax)ᵀ(Ax)=‖Ax‖²≥0. The Gram matrix AᵀA is n-by-n and symmetric',
 eq('A: m×n, &nbsp; AᵀA: n×n,<br>(AᵀA)ᵀ=AᵀA,<br>xᵀ(AᵀA)x=(Ax)ᵀ(Ax)=‖Ax‖²≥0.')+'''
<p>Here A is rectangular; the positive-definiteness question concerns the square matrix AᵀA. Associativity lets us group the two copies of Ax together. Their inner product is the sum of the squares of the m entries of Ax.</p>
<p>That sum can never be negative. It can be zero when Ax=0, so positive semidefiniteness holds without any rank assumption. Strict positive definiteness needs a further condition.</p>''')
add('full-column-rank-and-least-squares',531.31,
 'AᵀA is positive definite exactly when the columns of A are independent',
 'The only zero-length output must come from the zero input.',
 '04-full-column-rank.svg',620,
 'N(AᵀA)=N(A); thus AᵀA is positive definite exactly when rank A=n. Full column rank also makes the least-squares minimizer unique',
 eq('xᵀAᵀAx=0 ⇔ Ax=0,<br>AᵀA positive definite ⇔ N(A)={0} ⇔ rank A=n.')+'''
<p>For an 11-by-5 matrix, the required rank is 5. Five independent columns ensure that every nonzero coefficient vector produces a nonzero linear combination Ax. In particular, full column rank requires m≥n.</p>
<p>The normal equations AᵀA x̂=Aᵀb then have a unique solution, giving the unique least-squares minimizer. With dependent columns, there is a nonzero null direction, and adding any multiple of it leaves Ax̂ unchanged.</p>'''+note('<strong>Numerical qualification.</strong> A positive definite matrix permits elimination without row exchanges in exact arithmetic, but its pivots can be arbitrarily small. For example diag(1,ε) is positive definite for every ε>0 and becomes poorly conditioned as ε approaches zero. Forming AᵀA squares the spectral condition number of a full-column-rank A; QR or SVD can be preferable in numerical least squares. These qualifications refine the recording’s informal numerical remarks.'))
add('similarity-means-change-of-basis',731.49,
 'Similar matrices are related by B=M⁻¹AM',
 'M must be invertible; A and B are square of the same size.',
 '05-similarity-definition.svg',890,
 'Similarity represents the same linear map in different bases. With x=My, the coordinate matrix in y coordinates is B=M⁻¹AM',
 eq('B=M⁻¹AM &nbsp; ⇔ &nbsp; AM=MB,<br>x=My ⇒ Ax=AMy=MBy.')+'''
<p>The columns of M give the new basis vectors in old coordinates. To act on a new-coordinate vector y, first form My, then apply A, then translate the result back with M⁻¹. This explains the order of the three factors.</p>
<p>Diagonalization is the familiar special case: if S consists of a full basis of eigenvectors, S⁻¹AS=Λ is diagonal. Other choices of M usually give a nondiagonal matrix in the same similarity family.</p>'''+note('<strong>Coordinate interpretation supplied.</strong> Similarity does not require symmetry or an orthogonal M. It differs from the congruence MᵀAM used to change variables in a quadratic form. General similarity can lose symmetry; orthogonal similarity preserves it.'))
add('a-worked-similarity-transformation',970.52,
 'A shear turns a symmetric matrix into [−2 −15;1 6]',
 'The entries can change dramatically while the eigenvalues stay fixed.',
 '06-worked-shear.svg',1080,
 'For A=[2 1;1 2] and M=[1 4;0 1], AM=[2 9;1 6] and M⁻¹AM=[−2 −15;1 6]',
 matrix('A',A)+matrix('M',M)+matrix('M⁻¹',MI)+matrix('AM',[[2,9],[1,6]])+matrix('B',B)+'''
<p>The inverse shear subtracts four times the second row of AM from the first. This gives 2−4=−2 and 9−24=−15 in the top row. The bottom row remains (1,6).</p>
<p>A is symmetric; B is not. In particular, a positive definite symmetric matrix can have a nonsymmetric similar representative. Positive eigenvalues alone are not the symmetric positive-definiteness definition used here.</p>''')
add('the-family-with-distinct-eigenvalues',1137.57,
 'The example’s eigenvalues are 3 and 1 in every basis',
 'For two-by-two matrices, trace and determinant determine the characteristic polynomial.',
 '07-distinct-family.svg',1320,
 'A and B both have trace 4 and determinant 3, so det(tI−A)=det(tI−B)=t²−4t+3. Any two-by-two matrix with distinct eigenvalues 3 and 1 is similar to diag(3,1)',
 eq('tr A=tr B=4,<br>det A=4−1=3, &nbsp; det B=−12+15=3,<br>p(t)=t²−4t+3=(t−3)(t−1).')+'''
<p>Every two-by-two matrix with these two distinct real eigenvalues has two independent eigenvectors. It is therefore similar to diag(3,1), and all such matrices belong to one similarity family.</p>
<p>Triangular examples include [3 1;0 1] and [3 0;1 1]. Their diagonal entries reveal the same two eigenvalues, so they belong to this family too.</p>'''+note('<strong>Scope clarified.</strong> The distinct eigenvalues are essential to this converse. Repeated eigenvalues can split matrices into different families. In dimensions greater than two, trace and determinant alone do not even determine the characteristic polynomial.'))
add('proof-and-transformed-eigenvectors',1334.32,
 'An eigenvector x of A becomes M⁻¹x for B',
 'Invertibility guarantees that the new eigenvector is nonzero.',
 '08-eigenvector-proof.svg',1490,
 'If Ax=λx and B=M⁻¹AM, then B(M⁻¹x)=λ(M⁻¹x). The characteristic-polynomial identity also preserves algebraic multiplicities',
 eq('Ax=λx<br>⇒ M⁻¹AM(M⁻¹x)=λM⁻¹x<br>⇒ By=λy, &nbsp; y=M⁻¹x≠0.')+'''
<p>Similarity preserves the eigenvalue and changes the eigenvector’s coordinates. Applying the inverse change of basis gives a bijection between the eigenspaces, so their dimensions are equal.</p>'''+eq('tI−B=M⁻¹(tI−A)M,<br>det(tI−B)=det(tI−A).')+note('<strong>Multiplicity proof supplied.</strong> The lecture’s vector proof identifies the eigenvalues and transports their eigenvectors. The determinant identity additionally proves that every eigenvalue has the same algebraic multiplicity, including repeated roots.'))
add('diagonalization-makes-the-vectors-simple',1505.07,
 'An eigenvector basis makes the matrix diagonal',
 'The eigenvectors become coordinate axes.',
 '09-eigenvector-coordinates.svg',1550,
 'For S=[1 1;1 −1], AS=S diag(3,1). The original eigenvectors become e₁ and e₂ in S coordinates; in the shear coordinates they become (−3,1)ᵀ and (5,−1)ᵀ',
 matrix('S',S)+eq('AS=SΛ, &nbsp; Λ=diag(3,1),<br>S⁻¹(1,1)ᵀ=e₁, &nbsp; S⁻¹(1,−1)ᵀ=e₂,<br>M⁻¹(1,1)ᵀ=(−3,1)ᵀ,<br>M⁻¹(1,−1)ᵀ=(5,−1)ᵀ.')+'''
<p>The two columns of S are eigenvectors of A for 3 and 1. Its inverse is S/2. In this basis, applying A simply multiplies the two coordinates separately by 3 and 1.</p>
<p>The shear basis also works as a basis, but it is not an eigenvector basis. B therefore keeps off-diagonal entries. Direct multiplication verifies B(−3,1)ᵀ=3(−3,1)ᵀ and B(5,−1)ᵀ=(5,−1)ᵀ.</p>'''+note('<strong>Coordinates completed.</strong> The explicit transformed eigenvectors are added calculations for the lecture’s example.'))
add('repeated-eigenvalues-split-the-family',1606.08,
 'Eigenvalues 4 and 4 give two similarity families',
 'The scalar matrix 4I stands alone.',
 '10-repeated-root-families.svg',1780,
 'The matrices 4I and J=[4 1;0 4] share eigenvalues 4,4 but are not similar: their eigenspace dimensions are two and one respectively',
 matrix('4I',[[4,0],[0,4]])+matrix('J',J)+eq('M⁻¹(4I)M=4I,<br>N(4I−4I)=R²,<br>N(J−4I)=span{e₁}.')+'''
<p>A scalar matrix remains exactly itself under every similarity transformation. It cannot be similar to J. For J, the eigenvector equation says y=0, leaving only the line through e₁.</p>
<p>There are infinitely many eigenvectors on that line, but just one independent eigendirection. Statements in the recording about “one eigenvector” mean an eigenspace of dimension one.</p>'''+note('<strong>Two-by-two classification.</strong> Every real two-by-two matrix with characteristic polynomial (t−4)² is either 4I or is similar to J. The next sections complete the argument for the nonscalar family. This two-family statement is specific to size two.'))
add('a-jordan-chain-replaces-a-missing-eigenvector',1804.11,
 'The Jordan block is as close to diagonal as this family can get',
 'A generalized eigenvector completes the basis.',
 '11-jordan-chain.svg',1900,
 'For J=[4 1;0 4], (J−4I)e₁=0 and (J−4I)e₂=e₁. The superdiagonal 1 records the link in this length-two chain',
 eq('Je₁=4e₁,<br>Je₂=e₁+4e₂,<br>(J−4I)e₂=e₁, &nbsp; (J−4I)e₁=0.')+'''
<p>A diagonal matrix with both eigenvalues equal to 4 would have to be 4I. Since J is not similar to 4I, no basis can diagonalize it. The superdiagonal entry records the obstruction.</p>
<p>For a nonscalar two-by-two A with these eigenvalues, put N=A−4I. Cayley–Hamilton gives N²=0, while N≠0. Choose v with u=Nv≠0. Then Nu=0, and u,v are independent: if v were a multiple of u, Nv would vanish.</p>'''+eq('P=[u v] ⇒ AP=PJ ⇒ P⁻¹AP=J.')+note('<strong>Jordan-chain construction supplied.</strong> The lecture introduces the canonical block without computing a general basis. The short nilpotent argument above proves why every nonscalar two-by-two example with repeated root 4 belongs to this family. A generalized eigenvector v satisfies (A−4I)v=u, rather than the ordinary eigenvector equation.'))
add('more-members-of-the-defective-family',2032.66,
 'Trace 8 and determinant 16 identify more repeated-root examples',
 'Exclude 4I before placing them in the defective family.',
 '12-defective-examples.svg',2170,
 'C=[5 1;−1 3] is similar to J via P=[1 1;−1 0]. Matrices [4 a;0 4] with a≠0 and [4 0;17 4] are also in this family',
 matrix('C',C)+matrix('P',P)+eq('tr C=8, &nbsp; det C=15+1=16,<br>CP=PJ, &nbsp; det P=1,<br>C(1,−1)ᵀ=4(1,−1)ᵀ,<br>(C−4I)(1,0)ᵀ=(1,−1)ᵀ.')+'''
<p>The lecture builds examples by fixing the trace and determinant. For a matrix [a b;c 8−a], the determinant condition is bc=−(a−4)². This forces the repeated roots 4 and 4.</p>
<p>The single exception to the defective family is the scalar matrix itself. For [4 a;0 4] with a≠0, the basis matrix D=diag(a,1) gives D⁻¹AD=J. For [4 0;17 4], the chain u=(0,17)ᵀ, v=(1,0)ᵀ gives the same block.</p>'''+note('<strong>Similarity matrices completed.</strong> The explicit chain basis P and scaling D supply transformations that the lecture states exist.'))
add('a-jordan-block-of-size-three',2207.05,
 'Four zero eigenvalues can have two independent eigenvectors',
 'The first example has a block of size three and a block of size one.',
 '13-three-plus-one.svg',2334,
 'J₃(0)⊕J₁(0) has four zero eigenvalues, rank 2, and two independent eigenvectors. Its square is nonzero but its cube is zero',
 matrix('J₃₁',J31)+eq('J₃₁e₃=e₂, &nbsp; J₃₁e₂=e₁, &nbsp; J₃₁e₄=0,<br>N(J₃₁)=span{e₁,e₄},<br>J₃₁²e₃=e₁≠0, &nbsp; J₃₁³=0.')+"""
<p>All diagonal entries are zero and the matrix is triangular, so its characteristic polynomial is t⁴. Two independent nonzero columns give rank 2 and nullity 2.</p>
<p>The chains are e₃→e₂→e₁→0 and e₄→0, with lengths three and one. Each chain supplies one independent eigenvector.</p>"""+note('<strong>Changed entry explained.</strong> The recording next inserts a 7 in the upper-right corner. In that variant K, Ke₄=7e₁. The chain basis [e₁,e₂,e₃,e₄−7e₂] restores the displayed Jordan form. This explicit basis is added.'))
add('same-eigenvector-count-different-blocks',2393.86,
 'Two blocks of size two give a different similarity family',
 'Counting eigenvectors does not determine similarity.',
 '14-two-by-two-blocks.svg',2457,
 'J₂(0)⊕J₂(0) also has four zero eigenvalues, rank 2, and two independent eigenvectors, but its square is zero. It is not similar to J₃(0)⊕J₁(0)',
 matrix('J₂₂',J22)+eq('J₂₂e₂=e₁, &nbsp; J₂₂e₄=e₃,<br>N(J₂₂)=span{e₁,e₃},<br>rank J₂₂=2, &nbsp; J₂₂²=0.')+"""
<p>There are again two chains and two independent eigenvectors. This time the chains are e₂→e₁→0 and e₄→e₃→0, both of length two.</p>"""+eq('If B=M⁻¹AM, then B²=M⁻¹A²M.<br>A²=0 ⇒ B²=0.')+note('<strong>Nonsimilarity proof supplied.</strong> The lecture identifies different block sizes. Comparing squares proves the claim directly: the preceding matrix has nonzero square, while this one has square zero. Their nullities of successive powers are (2,3,4) and (2,4,4), respectively.'))
add('what-a-jordan-block-records',2463.08,
 'One Jordan block has one independent eigenvector',
 'The diagonal gives the eigenvalue; the superdiagonal links the chain.',
 '15-jordan-block.svg',2530,
 'Jₖ(λ) has λ on the diagonal, 1 immediately above it, and zero elsewhere. Its eigenspace has dimension one; ker(Jₖ(λ)−λI)ʳ has dimension min(r,k)',
 matrix('J₄(λ)',[['λ',1,0,0],[0,'λ',1,0],[0,0,'λ',1],[0,0,0,'λ']])+eq('(Jₖ(λ)−λI)e₁=0,<br>(Jₖ(λ)−λI)eⱼ=eⱼ₋₁ &nbsp; (2≤j≤k).')+'''
<p>In the eigenvector equation (Jₖ(λ)−λI)x=0, every coordinate except the first must be zero. That leaves one independent eigenvector, regardless of the block’s size.</p>
<p>The block’s size is the eigenvalue’s algebraic multiplicity within that block. A size-k block has k−1 superdiagonal ones, corresponding to k−1 missing independent eigenvectors.</p>'''+note('<strong>Recovering block sizes.</strong> For N=A−λI, let νᵣ=dim ker Nʳ and ν₀=0. Then νᵣ−νᵣ₋₁ counts the λ-blocks of size at least r. This added observation explains why the two nullity sequences in the preceding section distinguish the block arrangements.'))
add('jordans-theorem-and-the-field',2545.78,
 'Every complex square matrix has a Jordan form',
 'The blocks form a diagonal of square blocks.',
 '16-jordan-theorem.svg',2615,
 'Over C, every square matrix is similar to a direct sum of Jordan blocks. The same statement holds over any field in which its characteristic polynomial splits',
 eq('P⁻¹AP=J=diag(Jₖ₁(λ₁),…,Jₖd(λd)),<br>k₁+⋯+k_d=n.')+'''
<p>The eigenvalues occupy the diagonal. Each block contributes one independent eigenvector, so the total number of blocks is the sum of the eigenspace dimensions over the distinct eigenvalues. The block sizes and eigenvalues determine the similarity class, up to reordering the blocks.</p>
<p>The columns of P are chains of eigenvectors and generalized eigenvectors. In that chain basis, the matrix has exactly the displayed diagonal entries and superdiagonal ones.</p>'''+note('<strong>Field qualification.</strong> The lecture’s statement “every square matrix” is understood over the complex numbers, or a field where the characteristic polynomial factors into linear terms. A real matrix with nonreal eigenvalues need not have this Jordan form using only real basis vectors. A quarter-turn, for example, has eigenvalues i and −i and diagonalizes over C.'))
add('diagonalizable-case-and-numerical-sensitivity',2622.51,
 'Diagonalization is Jordan form with every block of size one',
 'Repeated eigenvalues allow larger blocks, but do not force them.',
 '17-diagonalization-and-sensitivity.svg',2685,
 'Distinct eigenvalues guarantee diagonalizability; repeated eigenvalues also allow diagonalizability when there are enough independent eigenvectors. Small perturbations can change Jordan block sizes',
 eq('A diagonalizable ⇔ every Jordan block has size 1<br>⇔ the eigenspaces together supply n independent eigenvectors.')+'''
<p>With n distinct eigenvalues there are automatically n independent eigenvectors, so J=Λ. With repeated eigenvalues, one must check the eigenspaces. The matrix 4I is diagonalizable even though both eigenvalues are 4; J₂(4) is not.</p>
<p>Jordan form gives an exact algebraic classification. Its block structure depends on exact equalities, which makes it sensitive to small perturbations. For example, the added family</p>'''+matrix('Aε',[[4,1],['ε',4]])+eq('det(tI−Aε)=(t−4)²−ε.')+'''
<p>At ε=0 this is a single size-two Jordan block. For every ε>0 the eigenvalues 4±√ε are distinct and the matrix is diagonalizable, however small ε is. The lecture closes by turning toward the singular value decomposition.</p>'''+note('<strong>Perturbation example supplied.</strong> This exact calculation illustrates the lecture’s numerical caution. Jordan form is an algebraic description; small changes in entries can change its block sizes.')+'''
<aside class="takeaway"><span>Same map, new coordinates</span><p>Similarity preserves eigenvalues and the complete Jordan block structure. An eigenvector basis makes the matrix diagonal; generalized eigenvector chains supply a basis when ordinary eigenvectors do not.</p></aside>''')

def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-28-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. The Gram-matrix argument, similarity examples, and Jordan blocks follow the lecture. Completed change-of-basis matrices, generalized eigenvector chains, proofs using powers, field qualifications, and numerical examples are editorial additions identified in the text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-28-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-28-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-28/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-28-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
