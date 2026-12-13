#!/usr/bin/env python3
"""Build Lecture 30's reading edition on linear maps and their coordinate matrices."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed,note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='30')
FIGURES=ROOT/'book/lecture-30/figures'
P=[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
LAMBDA=[[1,0],[0,0]]
Q0=[[1,1],[1,-1]]
REFLECTION=[[1,0],[0,-1]]
S=[[1,1,0],[0,1,0],[0,0,1]]
V=[[1,1],[1,0]]
W=[[1,0],[1,1]]
C=[[1,F(1,2)],[0,0]]
D=[[0,1,0],[0,0,2]]
def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
CHAPTERS=[]
def add(id,start,title,deck,figure,frameTime,caption,notes):
    CHAPTERS.append(dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes))

add('a-linear-map-before-its-matrix',0,
 'A transformation sends each input vector to an output vector',
 'Projection can be described before coordinates are introduced.',
 '01-projection-without-axes.svg',230,
 'Orthogonal projection onto a line through the origin sends every vector to its perpendicular foot on that line. The map is defined geometrically, without choosing coordinate axes',
 eq('T: R²→R², &nbsp; v↦T(v).')+'''
<p>A transformation, map, or mapping is a rule assigning one output to each input. A projection onto a fixed line through the origin is an example: drop a perpendicular from the tip of the input vector to the line.</p>
<p>The output remains a vector in the plane, even though every output lies on one line. Thus the codomain is the plane and the image is the line. The rule makes sense without attaching a list of numbers to either vector.</p>
<p>A matrix enters once we choose bases and describe vectors by their coordinates. The map is the underlying operation; its matrix is the numerical representation relative to those choices.</p>'''+note('<strong>Scope.</strong> The projection in this lecture is orthogonal projection onto a linear subspace, here a line through zero. Projecting onto a line that does not pass through zero generally gives an affine map rather than a linear map. The diagram’s particular vector positions are illustrative.'))
add('the-two-linearity-laws',237.58,
 'Linearity preserves sums and scalar multiples',
 'The same coefficients appear before and after applying T.',
 '02-linearity-laws.svg',326,
 'A map is linear when T(v+w)=T(v)+T(w) and T(cv)=cT(v) for all admissible vectors and scalars. Equivalently T(av+bw)=aT(v)+bT(w)',
 eq('T(v+w)=T(v)+T(w),<br>T(cv)=cT(v),<br>T(av+bw)=aT(v)+bT(w).')+'''
<p>These conditions must hold for every pair of input vectors and every real scalar. For projection, doubling a vector doubles its projected vector, and reversing a vector reverses its projection.</p>
<p>Adding two vectors before projecting gives the same result as adding their projections. That property makes projection linear even though it loses the part perpendicular to the line.</p>
<p>The combined formula expresses both laws at once. Setting a=b=1 gives additivity, and setting b=0 gives preservation of scalar multiplication.</p>'''+note('<strong>Zero follows automatically.</strong> Set c=0 in the scalar law to obtain T(0)=0. This is a useful necessary test for linearity, but passing it is not sufficient, as the length example will show.'))
add('translation-is-affine-not-linear',331.09,
 'A nonzero translation fails the linearity tests',
 'Adding a fixed vector moves zero away from zero.',
 '03-translation-counterexample.svg',505,
 'For fixed v₀≠0, the translation T(v)=v+v₀ has T(0)=v₀≠0. Also T(2v)=2v+v₀ differs from 2T(v)=2v+2v₀',
 eq('T(v)=v+v₀,<br>T(0)=v₀,<br>T(2v)=2v+v₀,<br>2T(v)=2v+2v₀.')+'''
<p>A translation is geometrically simple, but it adds the same fixed vector once regardless of the input. Doubling the input therefore does not double the complete output when v₀≠0.</p>
<p>It also fails additivity: T(v+w)=v+w+v₀, whereas T(v)+T(w)=v+w+2v₀. The exception is v₀=0, which gives the identity transformation.</p>'''+note('<strong>Affine terminology supplied.</strong> A map of the form v↦Av+b is affine. It is linear exactly when b=0. A translated picture may look as orderly as a rotated one, but linearity specifically concerns vector addition and scaling about the origin.'))
add('length-preserves-zero-but-is-not-linear',522.52,
 'Taking a vector’s length is not a linear transformation',
 'Negative scalars expose the failure.',
 '04-length-counterexample.svg',610,
 'The map L(v)=‖v‖ from R³ to R preserves zero and positive scaling, but L(−v)=‖v‖ differs from −L(v) for every nonzero v',
 eq('L: R³→R, &nbsp; L(v)=‖v‖,<br>L(0)=0,<br>L(cv)=|c|‖v‖,<br>L(−v)=‖v‖≠−‖v‖ &nbsp; (v≠0).')+'''
<p>A length is nonnegative. Multiplying a vector by −2 doubles its length, while linearity would require multiplying the output by −2. The two outputs have opposite signs whenever the original vector is nonzero.</p>
<p>Additivity can fail too. For a nonzero v, L(v+(−v))=0, but L(v)+L(−v)=2‖v‖>0. This also shows why sending zero to zero alone does not establish linearity.</p>'''+note('<strong>Other nonlinear examples.</strong> Squaring a real coordinate has the same kind of problem: f(0)=0 but f(2t)=4t², whereas 2f(t)=2t². The extra additivity witness and this explicit square calculation complete the lecture’s examples.'))
add('rotation-is-linear',620.63,
 'Rotation about the origin is linear',
 'Rotating a sum agrees with adding the rotated vectors.',
 '05-rotation-and-addition.svg',700,
 'A fixed counterclockwise rotation through 45° preserves vector addition and scalar multiplication. In standard coordinates its matrix is (1/√2)[1 −1;1 1]',
 eq('Rθ(v+w)=Rθv+Rθw,<br>Rθ(cv)=cRθv,<br>Rθ=[cosθ −sinθ; sinθ cosθ].')+matrix('√2 R₄₅',[[1,-1],[1,1]])+'''
<p>A rotation carries a parallelogram to a rotated parallelogram. Its diagonal is still the sum of the two side vectors, proving the addition law geometrically. Rotating a scalar multiple keeps the same scalar relation, including reversal for negative scalars.</p>
<p>The standard-coordinate formula follows by rotating the two coordinate unit vectors. The first becomes (cosθ,sinθ)ᵀ, and the second becomes (−sinθ,cosθ)ᵀ.</p>'''+note('<strong>Matrix supplied.</strong> The lecture describes the rotation before choosing coordinates. The explicit formula here fixes the counterclockwise convention and previews the rule that the images of basis vectors become matrix columns. A rotation about a different center is generally affine.'))
add('rotate-a-whole-house',724.08,
 'Apply the map to a whole figure at once',
 'Every point of the house represents an input position vector.',
 '06-house-rotation.svg',805,
 'Applying the 45° rotation to every vertex and edge rotates the whole house about the origin. The particular house coordinates are an editorial illustration of the lecture sketch',
 eq('Rθ((1−t)p+tq)=(1−t)Rθp+tRθq,<br>0≤t≤1.')+'''
<p>The lecture uses a small house to show the action of a transformation on many vectors at once. Treat every point of the outline as the tip of a vector from the same origin and apply the rule to all of them.</p>
<p>A point on an edge is a weighted combination of its endpoints. Linearity therefore sends the entire edge to the segment joining the transformed endpoints. Computing the vertices suffices to reconstruct the outline.</p>
<p>For a rotation, lengths and angles are preserved, so the house keeps its shape while turning. The origin stays fixed; this is different from moving the house by a translation.</p>'''+note('<strong>Geometry supplied.</strong> The diagram applies the exact 45° matrix to one declared set of vertices. Its roof and door are transformed by the same rule as its walls. The coordinates are illustrative rather than measurements of the original chalk sketch.'))
add('matrix-multiplication-and-reflection',816.15,
 'Every matrix defines a linear transformation',
 'The diagonal matrix diag(1,−1) reflects the house across the horizontal axis.',
 '07-house-reflection.svg',1005,
 'The map T(v)=Av is linear for every real matrix of compatible size. For A=diag(1,−1), (x,y) maps to (x,−y), reflecting the whole house across the x-axis',
 eq('A(v+w)=Av+Aw,<br>A(cv)=cAv.')+matrix('F',REFLECTION)+eq('F(x,y)ᵀ=(x,−y)ᵀ.')+'''
<p>The distributive and scalar rules for matrix multiplication prove linearity immediately. A matrix acts on every vector in its domain, so it transforms the whole plane or space, not merely the few arrows we draw.</p>
<p>In this example the horizontal coordinate stays fixed and the vertical coordinate changes sign. The roof and door move below the axis along with the rest of the house.</p>'''+note('<strong>Reflection distinguished from rotation.</strong> This matrix has determinant −1, reverses orientation, and satisfies F²=I. It reflects across the horizontal axis. A half-turn would instead use −I and reverse both coordinates. The determinant and repeated-action checks are added.'))
add('matrix-shape-follows-domain-and-codomain',1014.12,
 'A map from R³ to R² is represented by a 2×3 matrix',
 'Output coordinates count rows; input coordinates count columns.',
 '08-domain-and-codomain.svg',1220,
 'After choosing bases, a linear map T:Rⁿ→Rᵐ has an m-by-n matrix. Thus T:R³→R² requires two rows and three columns',
 eq('T: Rⁿ→Rᵐ,<br>A: m×n, &nbsp; [v]: n×1, &nbsp; [T(v)]: m×1,<br>[T(v)]=A[v].')+'''
<p>Each column tells us the output produced by one input basis vector. There are n input basis vectors, so there are n columns. Each output needs m coordinates, so every column has m entries.</p>
<p>A two-by-three matrix can therefore multiply a three-component coordinate column to produce a two-component column. The rank cannot exceed two; in particular such a map cannot be injective on all of R³.</p>
<p>Every matrix of this shape defines a linear map. The next argument proves the converse: every linear map between these finite-dimensional spaces has such a matrix once bases are chosen.</p>'''+note('<strong>Coordinate notation.</strong> Brackets indicate coordinate columns relative to a chosen basis, not a new vector in the original geometric picture. The notation will become explicit when both input and output bases are named.'))
add('basis-images-determine-the-map',1234.54,
 'Knowing T on an input basis determines T everywhere',
 'Linearity extends the basis data to every linear combination.',
 '09-basis-data.svg',1539,
 'If (v₁,…,vₙ) is an input basis and v=c₁v₁+⋯+cₙvₙ, then T(v)=c₁T(v₁)+⋯+cₙT(vₙ). Basis outputs can be assigned arbitrarily and determine one linear map',
 eq('v=c₁v₁+⋯+cₙvₙ<br>⇒ T(v)=c₁T(v₁)+⋯+cₙT(vₙ).')+'''
<p>Once T(v₁),…,T(vₙ) are known, the output of any input is forced by its unique basis expansion. A finite list of n outputs replaces the impossible task of listing the output for every vector.</p>
<p>Dependent input vectors do not supply independent information. If v₂=6v₁, linearity already requires T(v₂)=6T(v₁). Giving any other output for v₂ would contradict linearity.</p>'''+note('<strong>Existence and uniqueness completed.</strong> Conversely, assign any vectors y₁,…,yₙ in the output space and define T(Σcⱼvⱼ)=Σcⱼyⱼ. Unique input coordinates make this well-defined, and the formula is linear. The output vectors need not be independent; dependence among them is allowed and can create a nontrivial kernel.'))
add('coordinates-come-from-a-basis',1546.42,
 'Coordinates are the coefficients in a chosen basis',
 'The geometric vector stays fixed when the coordinate column changes.',
 '10-same-vector-two-coordinates.svg',1745,
 'The lecture’s vector (3,2,4)ᵀ has standard coordinates (3,2,4)ᵀ. In the added basis with columns S=[1 1 0;0 1 0;0 0 1], its coordinate column is (1,2,4)ᵀ',
 eq('v=Σⱼ cⱼvⱼ, &nbsp; [v]𝒱=(c₁,…,cₙ)ᵀ,<br>V=[v₁ ⋯ vₙ] ⇒ v=V[v]𝒱.')+matrix('S',S)+matrix('[v]standard',[[3],[2],[4]])+matrix('[v]𝒮',[[1],[2],[4]])+'''
<p>In the standard basis, the coordinate column and the familiar written vector look identical. The lecture’s example (3,2,4) means 3e₁+2e₂+4e₃ under that convention.</p>
<p>In the displayed nonstandard basis, s₁=(1,0,0)ᵀ, s₂=(1,1,0)ᵀ, and s₃=(0,0,1)ᵀ. The same vector is s₁+2s₂+4s₃. Its new coordinates are therefore (1,2,4)ᵀ.</p>'''+note('<strong>Numerical basis change supplied.</strong> The recording contrasts standard coordinates with another possible basis without giving this particular one. Since det S=1, these columns are a basis and the expansion is unique. For a general nonorthonormal basis, the coordinates come from solving Vc=v; they are not generally the dot products vⱼᵀv.'))
add('two-bases-one-coordinate-matrix',1751.11,
 'Choose an input basis and an output basis',
 'The matrix turns input coordinates into output coordinates.',
 '11-coordinate-commuting-square.svg',1945,
 'Given input basis 𝒱 and output basis 𝒲, the matrix A=[T]𝒲←𝒱 is defined by [T(v)]𝒲=A[v]𝒱. If B is the standard-coordinate matrix, then A=W⁻¹BV',
 eq('𝒱=(v₁,…,vₙ), &nbsp; 𝒲=(w₁,…,wₘ),<br>[T(v)]𝒲=A[v]𝒱,<br>BV=WA ⇔ A=W⁻¹BV.')+'''
<p>Here V and W have the basis vectors as columns in standard coordinates. Starting with an input coordinate column c, Vc gives the actual input. Applying the standard matrix B gives BVc. Converting that output to its chosen basis gives W⁻¹BVc.</p>
<p>The coordinate matrix has m rows and n columns regardless of which bases are chosen. The map stays the same when its coordinate description changes.</p>'''+note('<strong>Formula and indexing clarified.</strong> The change-of-basis formula is an added compact expression of the lecture’s construction. The output basis has m vectors w₁,…,wₘ, correcting a brief spoken n/m interchange. If domain and codomain agree and the same basis is used on both sides, the formula becomes V⁻¹BV, the similarity transformation from Lecture 28.'))
add('projection-in-an-eigenvector-basis',1957.79,
 'Along the projection line, keep the coefficient; perpendicular to it, discard it',
 'The adapted input and output bases are the same.',
 '12-projection-in-adapted-basis.svg',2285,
 'Choose unit q₁ along the projection line and unit q₂ perpendicular to it. Then T(q₁)=q₁, T(q₂)=0, and the coordinate matrix in this basis is diag(1,0)',
 eq('v=c₁q₁+c₂q₂,<br>T(v)=c₁q₁,<br>[T(v)]𝒬=(c₁,0)ᵀ.')+matrix('Λ',LAMBDA)+'''
<p>The first basis direction is unchanged, so its eigenvalue is 1. The perpendicular direction is annihilated, so its eigenvalue is 0. Those two actions become the two diagonal entries.</p>
<p>Because we use the same basis for inputs and outputs, the coordinate column (c₁,c₂)ᵀ becomes (c₁,0)ᵀ. Repeating this operation changes nothing further: Λ²=Λ.</p>
<p>The nullspace is span{q₂}, and the image is span{q₁}. The map is not invertible, since the discarded coefficient cannot be recovered from the output.</p>''')
add('the-same-projection-in-standard-coordinates',2307.24,
 'Projection onto the 45° line has matrix ½[1 1;1 1]',
 'The underlying map has not changed; only its coordinates have.',
 '13-standard-projection.svg',2440,
 'For the line span(1,1), P=½[1 1;1 1]. Both standard basis vectors project to (1/2,1/2)ᵀ. With Q=(1/√2)[1 1;1 −1], QᵀPQ=diag(1,0)',
 matrix('P',P)+eq('Pe₁=Pe₂=(1/2,1/2)ᵀ,<br>P(x,y)ᵀ=((x+y)/2,(x+y)/2)ᵀ,<br>P²=P, &nbsp; Pᵀ=P.')+matrix('√2 Q',Q0)+eq('QᵀPQ=Λ=diag(1,0),<br>P=QΛQᵀ.')+'''
<p>For a=(1,1)ᵀ, the earlier projection formula gives P=aaᵀ/(aᵀa). Since aᵀa=2, every entry is 1/2.</p>
<p>The columns of Q are the unit vectors along and perpendicular to the 45° line. In those coordinates the same projection is diagonal; in standard coordinates it averages the two components.</p>'''+note('<strong>Orthonormal basis qualification.</strong> The standard and adapted bases here are orthonormal, so the orthogonal projection has symmetric matrices in both. In a general nonorthonormal basis, a matrix representing the same orthogonal projection need not be symmetric. Idempotence P²=P survives a common change of basis, while ordinary matrix symmetry need not.'))
add('the-first-column-is-an-output-coordinate-column',2488.91,
 'To find column j, transform input basis vector j',
 'Then express the result in the output basis.',
 '14-column-construction.svg',2610,
 'If T(vⱼ)=a₁ⱼw₁+⋯+aₘⱼwₘ, the j-th column of A is (a₁ⱼ,…,aₘⱼ)ᵀ. These are output coordinates, not necessarily standard-coordinate entries',
 eq('T(vⱼ)=Σᵢ₌₁ᵐ aᵢⱼwᵢ,<br>column j of A=[T(vⱼ)]𝒲.')+'''
<p>Take the first input basis vector v₁. Apply T to obtain a vector in the output space. Express that vector as a combination of w₁,…,wₘ and place the coefficients into the first column.</p>
<p>The row index identifies an output basis vector. The column index identifies an input basis vector. Repeating the procedure for all n input basis vectors fills the matrix.</p>'''+note('<strong>Coordinate distinction.</strong> Simply placing the standard-coordinate entries of T(vⱼ) into a column is correct only when the output basis is standard. With a different output basis, one must first solve W aⱼ=T(vⱼ).'))
add('why-the-column-rule-works',2618.92,
 'Correct action on a basis guarantees correct action everywhere',
 'A numerical example checks two different bases.',
 '15-column-rule-worked-example.svg',2740,
 'For standard projection matrix P, input basis V=[1 1;1 0], and output basis W=[1 0;1 1], the coordinate matrix is C=[1 1/2;0 0]. The identity PV=WC checks both columns',
 eq('v=Vc ⇒ T(v)=Σⱼ cⱼT(vⱼ)<br>=Σᵢ (Σⱼ aᵢⱼcⱼ)wᵢ<br>⇒ [T(v)]𝒲=Ac.')+matrix('V',V)+matrix('W',W)+matrix('C',C)+'''
<p>In this added numerical example, v₁=(1,1)ᵀ projects to itself, which is w₁. Its output coordinates are (1,0)ᵀ. The second input vector v₂=(1,0)ᵀ projects to ½w₁, so its output coordinates are (1/2,0)ᵀ. These give the two columns of C.</p>'''+eq('Input coordinates c=(2,3)ᵀ,<br>v=Vc=(5,2)ᵀ,<br>Pv=(7/2,7/2)ᵀ,<br>Cc=(7/2,0)ᵀ, &nbsp; W(Cc)=Pv.')+note('<strong>Completed example.</strong> The lecture proves the column rule by testing basis vectors and invoking linearity. The explicit V,W,C calculation here supplies a check with different input and output bases. An output coordinate column such as (7/2,0)ᵀ can represent the geometric vector (7/2,7/2)ᵀ.'))
add('differentiation-is-a-linear-map',2757.71,
 'Differentiation maps quadratic polynomials to linear polynomials',
 'Vectors can be functions rather than arrows in a plane.',
 '16-polynomial-derivative.svg',2852,
 'D:P₂→P₁ sends c₁+c₂x+c₃x² to c₂+2c₃x. The input basis (1,x,x²) has three vectors, and the output basis (1,x) has two',
 eq('P₂=span{1,x,x²}, &nbsp; P₁=span{1,x},<br>D(c₁+c₂x+c₃x²)=c₂+2c₃x,<br>D(af+bg)=aDf+bDg.')+'''
<p>The input space consists of all polynomials of degree at most two, including lower-degree polynomials and zero. Its dimension is three. The output space consists of polynomials of degree at most one, with dimension two.</p>
<p>Knowing D(1)=0, D(x)=1, and D(x²)=2x determines the derivative of every input by linearity. The coefficients of the input and output are their coordinates in the displayed ordered bases.</p>'''+note('<strong>Finite-dimensional setting.</strong> These spaces contain infinitely many functions, but each function is determined by a finite list of coefficients. The letters x here denote the polynomial’s variable, while a polynomial itself is a vector in P₂ or P₁.'))
add('the-derivative-matrix-and-composition',2860.32,
 'The derivative matrix is [0 1 0;0 0 2]',
 'Composition becomes matrix multiplication when the intermediate bases agree.',
 '17-derivative-matrix.svg',2914,
 'In input basis (1,x,x²) and output basis (1,x), D has matrix [0 1 0;0 0 2]. Its kernel is the constants and its image is all P₁; it has no two-sided inverse',
 matrix('D',D)+eq('D(c₁,c₂,c₃)ᵀ=(c₂,2c₃)ᵀ,<br>D(3+2x+4x²)=2+8x.')+'''
<p>The columns are the output coordinates of the three basis derivatives: (0,0)ᵀ for D(1), (1,0)ᵀ for D(x), and (0,2)ᵀ for D(x²). This is exactly the column-construction rule.</p>
<p>The kernel is span{1}, represented by coordinate columns (c₁,0,0)ᵀ. The map is onto P₁: any a+bx is the derivative of ax+(b/2)x², with an arbitrary constant added.</p>'''+eq('P₂ ─D→ P₁ ─D→ P₀,<br>[0 1] [0 1 0;0 0 2]=[0 0 2].')+'''
<p>Thus differentiating twice takes c₁+c₂x+c₃x² to the constant 2c₃. More generally, the matrix of S∘T is the product of the two matrices, with the matrix of T on the right, provided the same intermediate basis is used.</p>'''+note('<strong>Inverse and composition qualifications.</strong> The recording closes with the general connection to inverses and products. An inverse matrix represents an inverse transformation only for a bijective map between equal-dimensional spaces. This derivative is not injective and its 2×3 matrix has no two-sided inverse. Fixing an integration constant can define a right inverse, but cannot recover the discarded constant of every input. The second-derivative product is an added worked completion.')+'''
<aside class="takeaway"><span>From a map to a matrix</span><p>Choose input and output bases. Transform each input basis vector, and put its output coordinates in one column. Linearity then determines every other output.</p></aside>''')


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-30-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. The projections, linearity tests, rotations, reflected house, basis construction, and derivative example follow the lecture. Explicit coordinates, completed matrix checks, change-of-basis examples, and the qualifications about inverses and composition are editorial additions identified in the text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-30-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-30-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-30/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-30-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
