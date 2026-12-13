#!/usr/bin/env python3
"""Build Lecture 31's source-preserving change-of-basis and image-compression edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed,note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='31')
FIGURES=ROOT/'book/lecture-31/figures'
HAAR_COLUMNS=[
 [1,1,1,1,1,1,1,1],
 [1,1,1,1,-1,-1,-1,-1],
 [1,1,-1,-1,0,0,0,0],
 [0,0,0,0,1,1,-1,-1],
 [1,-1,0,0,0,0,0,0],
 [0,0,1,-1,0,0,0,0],
 [0,0,0,0,1,-1,0,0],
 [0,0,0,0,0,0,1,-1],
]
H=[list(r) for r in zip(*HAAR_COLUMNS)]
NORMS_SQUARED=[8,8,4,4,2,2,2,2]
PIXELS=[50,54,50,54,198,202,198,202]
COEFFICIENTS=[126,-74,0,0,-2,-2,-2,-2]
RECONSTRUCTED=[52,52,52,52,200,200,200,200]
A=[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
M=[[1,1],[1,-1]]
B=[[1,0],[0,0]]
def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
CHAPTERS=[]
def add(id,start,title,deck,figure,frameTime,caption,notes):
    CHAPTERS.append(dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes))

add('an-image-is-a-long-vector',0,
 'A 512×512 grayscale image contains 262,144 pixel values',
 'The lecture begins with the data that compression must represent.',
 '01-image-data-budget.svg',312,
 'An 8-bit 512×512 grayscale image has 262,144 samples and an uncompressed sample payload of 256 KiB. Three such color channels require 768 KiB, before metadata or coding',
 eq('n=512²=262,144,<br>8 bits/sample × n = 2,097,152 bits<br>=262,144 bytes=256 KiB.')+'''
<p>List the grayscale values of an image in a fixed order. This turns the image into a vector x in Rⁿ, with one coordinate per pixel. The lecture uses samples from 0 to 255, giving 256 possible values for each 8-bit sample.</p>
<p>Three channels at the same dimensions and bit depth contain three times as many samples: 786,432 bytes, or 768 KiB. This is a raw sample count, before file headers or any compression.</p>
<p>The vector-space model lets us use arbitrary real linear combinations. The original 8-bit image is a restricted set of integer-valued vectors inside that space.</p>'''+note('<strong>Counts and wording clarified.</strong> One pixel supplies a sample value; the whole image supplies the long vector. The recording briefly interchanges those descriptions and then corrects itself. KiB means 1,024 bytes. The color estimate assumes three full-resolution 8-bit channels and ignores subsampling.'))
add('correlation-makes-a-different-basis-useful',331.10,
 'A nearly constant image should not need a separate idea for every pixel',
 'Choose basis vectors that capture repeated structure.',
 '02-constant-image-basis.svg',555,
 'In the standard basis, a constant image α(1,…,1) has many repeated coordinates. A basis containing the all-ones vector represents that same image with one nonzero coefficient',
 eq('x=α(1,…,1)ᵀ<br>=αe₁+⋯+αeₙ.')+'''
<p>Neighboring pixels in a smooth region often have similar values. Reporting all of them independently does not expose that structure. An erased blackboard is the lecture’s example: most pixels have nearly the same shade.</p>
<p>If the basis includes the all-ones vector h₁, an exactly constant image is simply αh₁. All its other basis coefficients vanish. A nearly constant image can have one large constant component and a collection of smaller deviations.</p>
<p>The change of basis does not itself delete any information. It makes a different list of coordinates available, in which the image may be much easier to approximate using a few terms.</p>'''+note('<strong>Normalization matters.</strong> With the unit constant vector q₁=(1,…,1)ᵀ/√n, the constant coefficient is α√n rather than α. A coefficient’s numerical magnitude depends on the lengths used for the basis vectors.'))
add('block-transforms-and-frequency-patterns',573.26,
 'Blocks can be described by constant and varying patterns',
 'An 8×8 block has 64 samples and 64 transform coordinates.',
 '03-block-transform-patterns.svg',770,
 'A 512×512 image divides into 4,096 blocks of 8×8 samples. Each block is a vector in R⁶⁴. Baseline JPEG uses a two-dimensional discrete cosine transform on these blocks',
 eq('512/8=64 blocks per side,<br>64²=4,096 blocks,<br>8²=64 samples per block.')+'''
<p>The lecture contrasts the constant pattern with an alternating pattern and with one half brighter than the other. These examples illustrate low-frequency and high-frequency content: slow variation differs from rapid changes between neighboring samples.</p>
<p>Processing smaller blocks makes a large image manageable. An invertible transform replaces each block’s 64 pixel coordinates with 64 coefficients in a different basis.</p>'''+note('<strong>JPEG terminology refined.</strong> The recording uses “Fourier basis” broadly. Baseline JPEG specifically uses an 8×8 discrete cosine transform (DCT), with cosine products as the two-dimensional basis patterns. It then quantizes the transform coefficients and codes them; the process is more than simply deleting a fixed number of coefficients. See <a href="https://www.w3.org/Graphics/JPEG/itu-t81.pdf" target="_blank" rel="noopener noreferrer">ITU-T T.81, Annex A.3</a>. The raw pixel counts above are not a claim about a particular JPEG file’s size.'))
add('a-basis-change-is-invertible',780.64,
 'The transform step preserves the full information',
 'Sixty-four input numbers become sixty-four coefficients.',
 '04-transform-versus-loss.svg',875,
 'With an invertible basis matrix W, x=Wc and c=W⁻¹x describe exactly the same vector. Information is lost only when a later operation changes or discards coefficients',
 eq('x=Wc, &nbsp; c=W⁻¹x,<br>W(W⁻¹x)=x.')+'''
<p>A basis gives a unique coordinate column for every vector. Changing coordinates is therefore reversible: it changes how the signal is described, while preserving the signal itself.</p>
<p>There are still 64 coordinates after a block transform. The advantage is their distribution: the new representation can concentrate much of the signal in relatively few coefficients.</p>'''+note('<strong>Exact-arithmetic statement.</strong> The invertible linear change is lossless mathematically. A numerical implementation can introduce rounding, and real encoders can include other processing steps. The lecture separates the conceptual transform from the deliberately lossy step that follows it.'))
add('threshold-and-reconstruct',892.22,
 'Compression changes the coefficient vector before reconstruction',
 'Small terms can be removed when the resulting error is acceptable.',
 '05-thresholding-pipeline.svg',1028,
 'Hard thresholding sets coefficients of magnitude below τ to zero: ĉᵢ=0 for |cᵢ|<τ and ĉᵢ=cᵢ otherwise. The reconstructed signal is x̂=Wĉ, which generally differs from x',
 eq('c=W⁻¹x,<br>ĉᵢ=0 if |cᵢ|&lt;τ; &nbsp; ĉᵢ=cᵢ otherwise,<br>x̂=Wĉ=Σᵢ ĉᵢwᵢ.')+'''
<p>The retained coefficients reconstruct an approximation. Coefficients set to zero remove the corresponding basis contributions. This is where the simple model intentionally loses information.</p>
<p>The lecture’s example keeps about three terms from 64 and calls this roughly 21-to-1 compression. The arithmetic 64/3≈21.3 compares counts of retained numbers, rather than complete encoded bitstreams.</p>'''+note('<strong>Coding and error qualifications.</strong> A real file also needs values, locations or a coding convention, and metadata. Zeros save bits only when the representation encodes them efficiently. If W=Q is orthonormal, ‖x−x̂‖²=‖c−ĉ‖²; keeping the k largest coefficient magnitudes minimizes squared error among k-term approximations in that fixed basis. Hard thresholding is generally nonlinear because the retained positions depend on the input.'))
add('still-images-video-and-historical-context',1037.48,
 'Compression exploits redundancy across space and across time',
 'The lecture’s fingerprint and video examples describe the application setting.',
 '06-prediction-and-residual.svg',1285,
 'A video frame can be described by a prediction plus a correction. Similar successive frames can make the correction simpler than a complete independent frame description',
 eq('current frame = predicted frame + residual,<br>residual = current frame − prediction.')+'''
<p>Digitizing a collection of images makes electronic storage and processing possible, but does not automatically make each image compact. The lecture uses fingerprint archives as a motivation for choosing useful representations.</p>
<p>Video introduces a second source of redundancy. Successive frames often resemble each other, so a predicted frame plus a correction can be more economical than treating every frame as unrelated.</p>
<p>The useful principle is to encode the part that is difficult to predict. Motion, scene changes, and fine detail can make that correction larger, so the amount of compression depends on the content.</p>'''+note('<strong>Historical context.</strong> The recording is from 1999. Its remarks about fingerprint facilities, retrieval times, lecture-video infrastructure, and a forthcoming JPEG 2000 describe that period, not present-day operational guarantees. JPEG is a still-image coding standard; independent frame coding and prediction-based video coding are distinct ideas. JPEG 2000 later became a separate family of image standards supporting lossy and lossless coding; see the <a href="https://jpeg.org/jpeg2000/" target="_blank" rel="noopener noreferrer">JPEG committee’s overview</a>.'))
add('the-eight-haar-vectors',1296.24,
 'Eight simple wavelets form a basis for R⁸',
 'Start with a constant and add differences at progressively finer scales.',
 '07-haar-basis-strips.svg',1380,
 'The lecture’s eight vectors are the constant vector, a half-and-half difference, two quarter-scale differences, and four adjacent-pair differences. These are an unnormalized discrete Haar basis',
 '''<div class="table-scroll"><table class="case-table"><thead><tr><th>Vector</th><th>Entries</th><th>Squared length</th></tr></thead><tbody>'''+''.join(f'<tr><td>h{i+1}</td><td>({", ".join(str(v).replace("-","−") for v in col)})ᵀ</td><td>{NORMS_SQUARED[i]}</td></tr>' for i,col in enumerate(HAAR_COLUMNS))+'''</tbody></table></div>'''+'''
<p>The first vector carries the overall level. The second compares the first and second halves. The next two compare quarters within a half, and the last four compare the two entries inside each adjacent pair.</p>
<p>The finer vectors are localized: they are zero outside a short interval. This contrasts with oscillatory patterns that extend across the whole vector.</p>'''+note('<strong>Basis completed and named.</strong> The recording describes all eight vectors while writing only some of them. The table completes that description in a declared order and identifies the simple construction as Haar. It is an eight-sample one-dimensional example, not by itself the full 64-vector basis for an 8×8 image block.'))
add('alternation-and-coordinate-coefficients',1389.32,
 'The alternating vector is the sum of four fine-scale wavelets',
 'The same signal can have very different coordinate descriptions.',
 '08-alternating-vector.svg',1598,
 'In the unnormalized Haar basis, (1,−1,1,−1,1,−1,1,−1)ᵀ=h₅+h₆+h₇+h₈. For general pixel samples p, the task is to find coefficients c with p=Σⱼcⱼhⱼ',
 eq('(1,−1,1,−1,1,−1,1,−1)ᵀ<br>=h₅+h₆+h₇+h₈,<br>p=c₁h₁+⋯+c₈h₈.')+'''
<p>Each of the last four Haar vectors supplies one adjacent pair (1,−1). Their supports do not overlap, so their sum gives alternation across all eight samples.</p>
<p>For a general signal p=(p₁,…,p₈)ᵀ, the basis expansion contains eight coefficients. There is no loss in replacing eight sample values with eight Haar coordinates. The compression opportunity comes from approximating that expansion later.</p>'''+note('<strong>Convention kept explicit.</strong> This sum uses the displayed unnormalized hⱼ. For normalized qⱼ=hⱼ/√2 at the finest scale, the corresponding coefficients would be √2, not 1.'))
add('put-the-wavelets-in-columns',1609.46,
 'Put the basis vectors in columns and solve Hc=p',
 'A useful transform needs a fast synthesis and a fast inverse.',
 '09-haar-matrix.svg',1788,
 'With H=[h₁ ⋯ h₈], the vector equation p=Σcⱼhⱼ becomes p=Hc. The coordinate change is c=H⁻¹p, and multiplication by H reconstructs the original samples',
 matrix('H',H)+eq('p=Hc, &nbsp; c=H⁻¹p.')+'''
<p>The j-th coefficient multiplies the j-th column. This is the column interpretation of matrix multiplication applied directly to the wavelet expansion.</p>
<p>Writing a dense matrix is useful for understanding, but a practical transform exploits its structure. Pair sums and differences can be combined recursively, avoiding a general dense matrix calculation.</p>'''+note('<strong>Unnormalized notation.</strong> The lecture calls its wavelet matrix W and then normalizes its columns. Here H always means the raw integer matrix in the table, while Q below means its unit-column version. Keeping separate letters avoids treating the transpose of an unnormalized matrix as its inverse.'))
add('orthogonal-is-not-yet-orthonormal',1798.58,
 'Normalize the columns before replacing the inverse by the transpose',
 'The raw Haar vectors have unequal lengths.',
 '10-normalization-and-inverse.svg',1920,
 'HᵀH=D=diag(8,8,4,4,2,2,2,2). Therefore H⁻¹=D⁻¹Hᵀ. With Q=HD⁻¹ᐟ², QᵀQ=I and Q⁻¹=Qᵀ',
 eq('HᵀH=D=diag(8,8,4,4,2,2,2,2),<br>H⁻¹=D⁻¹Hᵀ,<br>qⱼ=hⱼ/√Dⱼⱼ, &nbsp; Q=HD⁻¹ᐟ²,<br>QᵀQ=I₈, &nbsp; a=Qᵀp, &nbsp; p=Qa.')+'''
<p>The dot product of distinct columns is zero. When their supports overlap, the positive and negative entries cancel; when their supports are disjoint, the dot product is already zero.</p>
<p>The squared lengths are 8 for the constant and half-difference vectors, 4 for the two quarter-scale vectors, and 2 for the four pair differences. Dividing each column by its own length gives an orthonormal basis.</p>'''+note('<strong>Coefficient formulas supplied.</strong> Raw coefficients are cⱼ=(hⱼᵀp)/‖hⱼ‖². Unit-basis coefficients are aⱼ=(hⱼᵀp)/‖hⱼ‖, so aⱼ=‖hⱼ‖cⱼ. Thresholds should be interpreted in the chosen normalization; raw coefficients with different column lengths are not directly comparable as energy contributions.'))
add('fast-and-sparse-a-worked-example',1941.25,
 'A good basis is fast and represents the signal with few important terms',
 'A completed eight-sample example makes the approximation measurable.',
 '11-numerical-compression.svg',2108,
 'For p=(50,54,50,54,198,202,198,202)ᵀ, raw Haar coefficients are (126,−74,0,0,−2,−2,−2,−2)ᵀ. Thresholding normalized coefficients at τ=3 retains two terms and gives p̂=(52,52,52,52,200,200,200,200)ᵀ',
 eq('p=(50,54,50,54,198,202,198,202)ᵀ,<br>c=(126,−74,0,0,−2,−2,−2,−2)ᵀ,<br>p=Hc.')+'''
<p>In the unit basis, a=(126√8,−74√8,0,0,−2√2,−2√2,−2√2,−2√2)ᵀ. The four fine-scale coefficients have magnitude 2√2≈2.828. A hard threshold τ=3 removes them and keeps the two large-scale components.</p>'''+eq('p̂=(52,52,52,52,200,200,200,200)ᵀ,<br>‖p−p̂‖²=8·2²=32,<br>mean squared error=4; &nbsp; root mean squared error=2.')+'''
<p>The reconstruction preserves the two broad brightness levels and discards small alternating variations. It retains two transform coefficients for eight samples, a four-to-one reduction in coefficient count before coding overhead.</p>'''+note('<strong>Numerical example added.</strong> These samples and calculations are supplied to complete the lecture’s qualitative argument. Compression quality depends on the signal; detailed textures or edges may require many coefficients. The recording’s JPEG 2000 discussion is historical, and the simple Haar basis shown here is not an assertion about the transform used in a particular codec.'))
add('old-and-new-coordinate-columns',2117.13,
 'A change-of-basis matrix converts coordinate descriptions',
 'Declare which way the columns point.',
 '12-coordinate-direction.svg',2245,
 'If the columns of W are new basis vectors expressed in old coordinates, then x_old=Wc_new and c_new=W⁻¹x_old. The underlying vector does not change',
 eq('W=[new basis vectors in old coordinates],<br>x_old=Wc_new,<br>c_new=W⁻¹x_old.')+'''
<p>The new coordinate vector c records the weights of the new basis vectors. Multiplying those weights by W reconstructs the old coordinate column.</p>
<p>This statement applies even when the old basis is not standard. In that case each column of W contains the old-basis coordinates of a new basis vector. Treating those columns as ordinary geometric vectors without specifying the old basis would obscure the direction of the conversion.</p>'''+note('<strong>Direction made explicit.</strong> W maps new coordinates to old coordinates; its inverse maps old coordinates to new coordinates. The same physical or abstract vector is being described twice. This coordinate change is not the lossy thresholding operation from the application.'))
add('one-map-two-similar-matrices',2248.65,
 'The same linear transformation has similar matrices in different bases',
 'Use one basis consistently for both inputs and outputs in each representation.',
 '13-similarity-commuting-square.svg',2460,
 'Let A be a linear map’s old-basis matrix and B its new-basis matrix. If x_old=Mc_new, then AM=MB and B=M⁻¹AM',
 eq('x_old=Mc_new,<br>A(Mc)=M(Bc) for every c,<br>AM=MB,<br>B=M⁻¹AM.')+'''
<p>The map T is fixed. Only the coordinates used for its inputs and outputs change. Applying the old matrix after converting the input must agree with applying the new matrix and then converting the output.</p>
<p>This gives a geometric meaning to similarity. The two matrices describe the same operation, so they have the same characteristic polynomial, eigenvalues, and rank.</p>'''+note('<strong>Scope of similarity.</strong> Here T maps a space to itself, and each matrix uses the same basis for both its input and output coordinates. With independent input and output basis changes, the general formula is B=N⁻¹AM, with potentially different M and N; it is not generally a similarity transformation.'))
add('an-averaging-map-in-two-bases',2472.67,
 'A two-pixel average becomes keep-one, discard-one in sum-and-difference coordinates',
 'A numerical similarity calculation connects the algebra to filtering.',
 '14-averaging-similarity.svg',2545,
 'For A=½[1 1;1 1] and M=[1 1;1 −1], the new-basis matrix is B=M⁻¹AM=diag(1,0). The constant component is retained and the difference component is removed',
 matrix('A',A)+matrix('M',M)+matrix('B',B)+eq('M⁻¹=Mᵀ/2,<br>AM=MB,<br>B=M⁻¹AM=diag(1,0).')+'''
<p>For old pixel coordinates x=(4,2)ᵀ, the new coordinates are c=M⁻¹x=(3,1)ᵀ. These mean three copies of (1,1)ᵀ plus one copy of (1,−1)ᵀ.</p>'''+eq('Bc=(3,0)ᵀ,<br>M(Bc)=(3,3)ᵀ=Ax.')+'''
<p>The averaging map discards the difference component while keeping the constant component. In standard coordinates it averages both entries; in the adapted basis it is diagonal.</p>'''+note('<strong>Worked example supplied.</strong> The lecture states the similarity relation without carrying out this numerical example. The average is a fixed linear projection. Adaptive hard thresholding, which chooses different retained entries for different signals, is not one fixed linear transformation.'))
add('a-basis-determines-a-linear-map',2553.93,
 'Knowing the outputs of basis vectors determines all other outputs',
 'The closing review returns to the defining linearity property.',
 '15-linearity-from-basis-data.svg',2690,
 'For x=Σⱼcⱼvⱼ, linearity gives T(x)=ΣⱼcⱼT(vⱼ). The unique basis expansion makes knowledge of T(v₁),…,T(vₙ) sufficient',
 eq('x=c₁v₁+⋯+cₙvₙ<br>⇒ T(x)=c₁T(v₁)+⋯+cₙT(vₙ).')+'''
<p>A basis spans the whole space and gives each vector a unique coordinate column. Thus one does not need to know the map separately at every input. Its action on the finite list of basis vectors supplies all the necessary information.</p>
<p>Once those outputs have been specified, linearity forces the same coefficients cⱼ to appear in the output combination. The original input and its output generally have different coordinate columns.</p>'''+note('<strong>Index correction in the study equation.</strong> The original captions briefly say “v2 times the output from v2.” The coefficient is c₂. The source transcript remains unchanged, while the equation here uses the consistent coefficient notation.'))
add('matrix-columns-are-output-coordinates',2702.00,
 'Column j contains the coordinates of T(vⱼ)',
 'Transform each input basis vector, then expand in the output basis.',
 '16-matrix-column-rule.svg',2808,
 'In a common basis (v₁,…,vₙ), T(vⱼ)=Σᵢaᵢⱼvᵢ. The coefficients aᵢⱼ form column j of A, and the output coordinate column is A times the input coordinate column',
 eq('T(vⱼ)=a₁ⱼv₁+⋯+aₙⱼvₙ,<br>A=[ [T(v₁)]_v ⋯ [T(vₙ)]_v ],<br>[T(x)]_v=A[x]_v.')+'''
<p>The column index j identifies the input basis vector. The row index i identifies the output basis vector whose coefficient is being recorded.</p>
<p>For the first input basis vector, the input coordinate column is e₁, so multiplying by A selects its first column. The construction makes that column exactly the correct output coordinates. The same reasoning applies to every other basis vector, and linearity extends the result to every input.</p>'''+note('<strong>Rows and columns clarified.</strong> The recording’s closing index recitation briefly reverses row and column labels. The consistent rule is that column j consists of a₁ⱼ,…,aₙⱼ. The coordinates must be expressed in the declared output basis, which here is the same basis used for the inputs.'))
add('an-eigenvector-basis-makes-the-matrix-diagonal',2815.90,
 'An eigenvector basis removes coupling between coordinates',
 'Diagonalization is a particularly useful change of basis when it is available.',
 '17-eigenvector-basis.svg',2980,
 'If (v₁,…,vₙ) is a basis and T(vⱼ)=λⱼvⱼ, then column j has λⱼ in row j and zero elsewhere. The matrix in this basis is diag(λ₁,…,λₙ)',
 eq('T(vⱼ)=λⱼvⱼ,<br>[T(vⱼ)]_v=λⱼeⱼ,<br>A=diag(λ₁,…,λₙ).')+'''
<p>Each basis vector maps into its own direction. Its output already has a basis expansion with only one nonzero coefficient, so the associated column is immediate. Repeating this for every column gives a diagonal matrix.</p>
<p>The similarity equation recovers the familiar diagonalization formula. If S contains the eigenvectors in old coordinates, then S⁻¹AS=Λ.</p>'''+note('<strong>Availability and compression qualification.</strong> An eigenvector basis exists only for a diagonalizable transformation over the field in use. It is ideal for diagonalizing that particular operator, but is not automatically the best basis for compressing every signal. A signal vector is not itself an operator with eigenvectors, and an eigenbasis need not be orthonormal. Transform speed, coefficient concentration, and reconstruction quality remain separate requirements.')+'''
<aside class="takeaway"><span>Change coordinates, then decide what to keep</span><p>An invertible basis change preserves the signal. Compression changes its representation further by approximation and coding. For a fixed linear map, a common basis change converts its matrix by similarity.</p></aside>''')


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-31-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. The image-coding discussion, eight-vector wavelet construction, coordinate changes, similarity, and matrix-column recipe follow the lecture. Completed Haar vectors, normalization factors, numerical compression and similarity examples, and standards and historical clarifications are editorial additions identified in the text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-31-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-31-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-31/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-31-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
