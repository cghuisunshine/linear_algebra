#!/usr/bin/env python3
"""Build Lecture 4's standalone reading edition from the archived MIT sources."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT / 'course.json').read_text())['lectures'][3]
FIGURES = ROOT / 'book/lecture-4/figures'


def eq(value):
    return f'<div class="equation plain-equation">{value}</div>'


def meq(value, label):
    return math(value, label)


A = [[2, 1], [8, 7]]
U = [[2, 1], [0, 3]]
L = [[1, 0], [4, 1]]
E = [[1, 0], [-4, 1]]
E21 = [[1, 0, 0], [-2, 1, 0], [0, 0, 1]]
E32 = [[1, 0, 0], [0, 1, 0], [0, -5, 1]]
COMBINED = [[1, 0, 0], [-2, 1, 0], [10, -5, 1]]
L3 = [[1, 0, 0], [2, 1, 0], [0, 5, 1]]

CHAPTERS = [
dict(id='inverse-of-a-product', start=0,
 title='Undo a product in reverse order',
 deck='Associativity lets inverse pairs meet; factor order still matters.',
 figure='01-product-inverse.svg', frame=1, frameTime=235,
 kind='Blackboard proof with operation diagram',
 caption='The inverse-of-a-product identity, checked against the board at 3:55. The operation diagram explains which action is undone first.',
 notes='''<p>Lecture 4 turns the steps of elimination into a factorization of the original matrix. First, Strang establishes the algebra needed to move a product of elimination matrices to the other side of an equation.</p>
<p>Suppose A and B are invertible square matrices of the same size. Their product is invertible, and</p>'''+eq('(AB)⁻¹ = B⁻¹A⁻¹.')+'''
<p>Check this on the right by bringing the middle inverse pair together:</p>'''+eq('(AB)(B⁻¹A⁻¹) = A(BB⁻¹)A⁻¹ = AIA⁻¹ = I.')+'''
<p>Check the other side as well:</p>'''+eq('(B⁻¹A⁻¹)(AB) = B⁻¹(A⁻¹A)B = B⁻¹IB = I.')+'''
<p>The parentheses can move because multiplication is associative. The factors themselves stay in order. Acting on a vector, AB applies B first and A second. To undo that sequence, apply A⁻¹ first and B⁻¹ second; written as a matrix product, that is B⁻¹A⁻¹.</p>
<aside class="takeaway"><span>Extend the same rule</span><p>(ABC)⁻¹ = C⁻¹B⁻¹A⁻¹. Reverse the order and invert every factor.</p></aside>'''),
dict(id='transpose-and-inverse', start=241.70,
 title='Transpose and inverse can be taken in either order',
 deck='A transpose reverses a product, too.',
 figure='02-transpose-inverse.svg', frame=2, frameTime=390,
 kind='Blackboard proof',
 caption='The identities obtained by transposing AA⁻¹ = I, and the resulting inverse of Aᵀ. Board reference: 6:30.',
 notes='''<p>Transposing exchanges a matrix’s rows and columns. It also reverses the order of multiplication:</p>'''+eq('(AB)ᵀ = BᵀAᵀ.')+'''
<p>Start with AA⁻¹ = I and transpose both sides. The identity is unchanged by transposition, so</p>'''+eq('(A⁻¹)ᵀAᵀ = I.')+'''
<p>Transposing A⁻¹A = I also gives Aᵀ(A⁻¹)ᵀ = I. Thus (A⁻¹)ᵀ is the inverse of Aᵀ:</p>'''+eq('(Aᵀ)⁻¹ = (A⁻¹)ᵀ.')+'''
<p>For a single invertible matrix, either sequence works: invert and then transpose, or transpose and then invert. This does not say that arbitrary matrix factors can be interchanged. The order reversal in the transpose rule is exactly what makes the argument work.</p>
<p>These identities will be used repeatedly as the course moves from row operations to the structure of matrices.</p>'''),
dict(id='two-by-two-elimination', start=404.92,
 title='Eliminate a two-by-two matrix',
 deck='One multiplier turns A into U.',
 figure='03-elimination.svg', frame=3, frameTime=610,
 kind='Blackboard redraw',
 caption='The lecture’s matrix A = (2, 1; 8, 7), elimination matrix E₂₁, and upper triangular result U. Board reference: 10:10.',
 notes='''<p>For now, assume elimination can proceed with nonzero pivots and no row exchanges. Strang begins with</p>'''+meq('<mi>A</mi><mo>=</mo>'+mat(A), 'A equals [2,1;8,7].')+'''
<p>The first pivot is 2. To remove the 8 below it, use the multiplier 8/2 = 4:</p>'''+eq('R₂ ← R₂ − 4R₁.')+'''
<p>The second row becomes (8, 7) − 4(2, 1) = (0, 3). Writing the row operation as left multiplication gives</p>'''+meq(mat(E)+mat(A)+'<mo>=</mo>'+mat(U), '[1,0;-4,1] times [2,1;8,7] equals [2,1;0,3].')+'''
<p>This gives E₂₁A = U. The subscript identifies the entry being removed: row 2, column 1. The minus sign in E₂₁ records subtraction of the multiplier times the first row.</p>
<p>The resulting matrix U is upper triangular. Its diagonal entries, 2 and 3, are the pivots. If the original bottom-right entry had been 4 instead of 7, the last row would have become zero and the matrix would have been singular. Strang chooses 7 to keep both pivots nonzero.</p>'''),
dict(id='lu-and-ldu', start=622.99,
 title='Put A on its own: A = LU',
 deck='L restores the eliminated entry; D can store the pivots separately.',
 figure='04-lu-ldu.svg', frame=4, frameTime=805,
 kind='Blackboard redraw',
 caption='Both factorizations of the two-by-two example: LU and LDU with a unit upper triangular final factor. Board reference: 13:25.',
 notes='''<p>Multiply E₂₁A = U by E₂₁⁻¹ on the left. The original matrix is now written as a product:</p>'''+meq(mat(A)+'<mo>=</mo>'+mat(L)+mat(U), '[2,1;8,7] equals [1,0;4,1] times [2,1;0,3].')+'''
<p>The new factor L = E₂₁⁻¹ is lower triangular. It has ones on its diagonal and the positive multiplier 4 below the diagonal. It adds back four copies of the first row, recovering (8, 7) from (0, 3).</p>
<p>Check the product by rows: row 1 stays (2, 1), while row 2 becomes 4(2, 1) + (0, 3) = (8, 7). Thus A = LU records the same elimination in a different form.</p>
<h3>Pull the pivots into a diagonal matrix</h3>
<p>The pivots in U can be separated into D = diag(2, 3). Divide each row of U by its pivot to obtain a unit upper triangular factor, here called U₀:</p>'''+meq(mat(U)+'<mo>=</mo>'+mat([[2,0],[0,3]])+mat([[1,'1/2'],[0,1]]), '[2,1;0,3] equals diag(2,3) times [1,1/2;0,1].')+eq('A = LDU₀. Both L and U₀ have diagonal entries equal to 1.')+'''
<p>In the LU convention, U contains the pivots. In the LDU convention, D contains them. These are two ways to store the same calculation; the lecture mainly uses LU.</p>'''),
dict(id='order-of-elimination-matrices', start=812.86,
 title='Track the order in a three-by-three elimination',
 deck='The first row operation appears at the right of the product.',
 figure='05-factor-order.svg', frame=5, frameTime=1010,
 kind='Blackboard redraw',
 caption='E₃₂E₃₁E₂₁A = U becomes A = E₂₁⁻¹E₃₁⁻¹E₃₂⁻¹U. Board reference: 16:50.',
 notes='''<p>For a three-by-three matrix, ordinary elimination first removes entry (2, 1), then entry (3, 1), and finally entry (3, 2). Each operation uses the matrix produced by the previous one.</p>'''+eq('A → E₂₁A → E₃₁E₂₁A → E₃₂E₃₁E₂₁A = U.')+'''
<p>The rightmost elementary matrix acts first. To solve this matrix equation for A, invert the whole product. The inverse-of-a-product rule from the opening section gives</p>'''+eq('A = E₂₁⁻¹E₃₁⁻¹E₃₂⁻¹U.<br>L = E₂₁⁻¹E₃₁⁻¹E₃₂⁻¹.')+'''
<p>Every inverse is easy: change the sign of the single elimination multiplier. The order of these inverses is essential. It is the reversal of the written product that acted on A.</p>
<p>Why prefer L to the product E = E₃₂E₃₁E₂₁? Both describe elimination, but L has a simpler relationship to the multipliers. The next example shows why.</p>'''),
dict(id='the-extra-ten', start=1030.38,
 title='Why the combined elimination matrix contains a 10',
 deck='A later row operation carries an earlier row change along with it.',
 figure='06-extra-ten.svg', frame=6, frameTime=1210,
 kind='Blackboard redraw with dependency diagram',
 caption='The lecture’s multipliers 2 and 5 create the entry 10 in E₃₂E₂₁. E₃₁ is taken to be I. Board reference: 20:10.',
 notes='''<p>Strang uses two elementary matrices, taking E₃₁ = I because no operation in position (3, 1) is needed:</p>'''+meq(mat(E32)+mat(E21)+'<mo>=</mo>'+mat(COMBINED), '[1,0,0;0,1,0;0,-5,1] times [1,0,0;-2,1,0;0,0,1] equals [1,0,0;-2,1,0;10,-5,1].')+'''
<p>The entry 10 in the bottom-left corner is correct, even though neither individual matrix has a 10. The first operation replaces row 2 by R₂ − 2R₁. The second subtracts five copies of that <em>updated</em> row from row 3:</p>'''+eq('R₃ − 5(R₂ − 2R₁) = R₃ − 5R₂ + 10R₁.')+'''
<p>The product therefore records a combined effect on the original rows. Its bottom row is (10, −5, 1). That 10 is the product of the two linked multipliers, with a positive sign from two subtractions.</p>
<p>The elimination matrix E remains lower triangular with ones on its diagonal, but its entries need not simply be the negatives of the original multipliers. This is the inconvenience that the L factor avoids.</p>'''),
dict(id='multipliers-go-into-l', start=1217.80,
 title='The multipliers go directly into L',
 deck='Inverting the product removes the unwanted interaction.',
 figure='07-multipliers.svg', frame=7, frameTime=1460,
 kind='Blackboard redraw',
 caption='Reversing the factors and changing signs gives L = (1, 0, 0; 2, 1, 0; 0, 5, 1). The multipliers occupy their own elimination positions. Board reference: 24:20.',
 notes='''<p>Now invert the combined operation, reversing the order:</p>'''+meq(mat([[1,0,0],[2,1,0],[0,0,1]])+mat([[1,0,0],[0,1,0],[0,5,1]])+'<mo>=</mo>'+mat(L3), '[1,0,0;2,1,0;0,0,1] times [1,0,0;0,1,0;0,5,1] equals [1,0,0;2,1,0;0,5,1].')+'''
<p>This product is L. Its (3, 1) entry is zero; no extra 10 appears. The multipliers 2 and 5 sit at positions (2, 1) and (3, 2), exactly where elimination used them.</p>
<p>More generally, when elimination finishes without row exchanges, L has ones on the diagonal and the elimination multiplier ℓ<sub>ij</sub> in each position below it. Each multiplier is the current entry being eliminated divided by its pivot.</p>
<aside class="takeaway"><span>Two descriptions of the same work</span><p>EA = U describes the operations that remove entries. A = LU stores the multipliers in L and the resulting rows in U.</p></aside>
<p>This also explains the practical storage idea in the lecture. As elimination proceeds, save the multipliers and the rows of U. The original entries of A no longer need to be kept separately: its information is preserved by the two factors.</p>
<p>The “no row exchanges” assumption matters. Once rows are exchanged, their ordering must also be recorded. Permutation matrices, introduced at the end of the lecture, provide that record.</p>'''),
dict(id='cost-of-one-stage', start=1566.21,
 title='Count the work in one elimination stage',
 deck='A dense trailing square is updated at each pivot.',
 figure='08-trailing-square.svg', frame=8, frameTime=2025,
 kind='Board argument with schematic reconstruction',
 caption='The shrinking active submatrix explains the sequence of roughly square stage costs. The shaded matrix diagram is a schematic reconstruction of the board argument at 33:45.',
 notes='''<p>How much more work does a larger system require? Strang considers a dense n × n matrix, so there are no useful zeros that let us skip most of the updates.</p>
<p>The typical update multiplies a pivot-row entry by a multiplier and subtracts it from another entry:</p>'''+eq('aᵢⱼ ← aᵢⱼ − ℓᵢₖaₖⱼ.')+'''
<p>The lecture counts a multiplication followed by a subtraction together as one update. Counting the arithmetic operations separately doubles the leading count.</p>
<p>For a 100 × 100 matrix, the first stage fixes the first column and updates the remaining entries. The next stage works on a smaller problem. The rough costs are 100², then 99², then 98², and so on.</p>
<aside class="reading-note"><strong>More precise indexing.</strong> If we count only trailing-entry multiply–subtract updates, stage k changes an (n − k) × (n − k) block. For n = 100, the first such block has 99² entries. Computing the multipliers also takes divisions. These details change lower-order terms, while preserving the lecture’s leading cubic estimate.</aside>'''),
dict(id='cubic-cost', start=2033.75,
 title='Why the leading cost is one-third n cubed',
 deck='Adding shrinking squares produces a cubic total.',
 figure='09-cubic-cost.svg', frame=9, frameTime=2310,
 kind='Blackboard estimate with sum diagram',
 caption='The sum of square stage costs has leading term n³/3 in multiply–subtract pairs. The diagram illustrates the lecture’s integral comparison. Board reference: 38:30.',
 notes='''<p>Adding the rough stage counts gives</p>'''+eq('n² + (n − 1)² + ··· + 2² + 1² ≈ n³/3.')+'''
<p>There are n terms, each at most n², so the total is at most n³. The smaller terms account for the factor one-third. Strang connects that coefficient with the integral of x², whose antiderivative is x³/3.</p>
<p>Consequently, doubling n costs about eight times as much factorization work for large dense matrices. The lecture’s count is a leading-term estimate, rather than an exact count of every division and subtraction.</p>
<h3>Keep the counting convention visible</h3>'''+eq('About n³/3 multiply–subtract pairs<br>or about 2n³/3 separate arithmetic operations.')+'''
<aside class="reading-note"><strong>Exact update count.</strong> Counting only the trailing-entry updates described in the previous section gives ∑<sub>r=1</sub><sup>n−1</sup> r² = n(n − 1)(2n − 1)/6. Its leading term is n³/3. For n = 100 this is 328,350 pairs, before divisions and other work. This exact formula is an editorial refinement of the lecture’s estimate.</aside>
<p>Strang contrasts elimination with a factorial-cost determinant approach. That comparison concerns direct expansion of determinants; determinants can also be computed by elimination. The cubic estimate here concerns dense Gaussian elimination.</p>'''),
dict(id='reuse-the-factors', start=2315.01,
 title='Reuse the factors for each right-hand side',
 deck='Pay for the factorization once, then solve triangular systems.',
 figure='10-reuse-factors.svg', frame=10, frameTime=2410,
 kind='Board cost statement with solve diagram',
 caption='The lecture assigns an order-n² cost to each right-hand side after factorization. The two triangular solves make that reuse explicit. Board reference: 40:10.',
 notes='''<p>All the expensive work so far was on the coefficient matrix A. Carrying a single right-hand-side vector b through elimination costs much less because it has just one column.</p>
<p>Once A = LU is available, rewrite Ax = b as LUx = b. Set c = Ux and solve in two stages:</p>'''+eq('Lc = b &nbsp; → &nbsp; Ux = c.')+'''
<p>The first is forward substitution through a lower triangular matrix with diagonal entries 1. The second is back substitution through U. Together they require roughly n² multiply–subtract pairs, plus lower-order work.</p>
<p>If the same matrix is used with several different right-hand sides, keep L and U. Each new b needs those triangular solves, rather than a new factorization.</p>'''+eq('One factorization: about n³/3 pairs.<br>Each right-hand side: about n² pairs.')+'''
<aside class="reading-note"><strong>Explicit solve interpretation.</strong> The lecture states the lower cost for b and describes reuse of LU. The notation Lc = b followed by Ux = c spells out that procedure. Counting multiply and subtract separately gives leading costs 2n³/3 and 2n², respectively.</aside>'''),
dict(id='six-permutation-matrices', start=2419.70,
 title='Row exchanges are permutation matrices',
 deck='Rearrange the identity’s rows to describe a rearrangement of any matrix.',
 figure='11-six-permutations.svg', frame=11, frameTime=2730,
 kind='Blackboard redraw',
 caption='All six three-by-three permutation matrices: the identity, three single swaps, and two three-cycles. Board reference: 45:30.',
 notes='''<p>A zero in a pivot position can require exchanging rows. This need not mean the matrix is singular; a useful nonzero pivot may be available in a lower row. To record row reordering, use a permutation matrix P.</p>
<p>Construct P by rearranging the rows of the identity. Left multiplication by P applies the same rearrangement to the rows of A. For example,</p>'''+meq('<msub><mi>P</mi><mn>12</mn></msub><mo>=</mo>'+mat([[0,1,0],[1,0,0],[0,0,1]]), 'P12 equals [0,1,0;1,0,0;0,0,1], which interchanges rows 1 and 2.')+'''
<p>For three rows, there are six possible permutations. One keeps every row fixed. Three exchange a pair of rows. The remaining two move all three rows in opposite cycles.</p>
<p>For example, the matrix with rows (0, 1, 0), (0, 0, 1), and (1, 0, 0) produces the row order (R₂, R₃, R₁). The figure displays the full list, following Strang’s enumeration.</p>
<p>Every permutation matrix has exactly one 1 in each row and each column, with all other entries zero. This guarantees that every input row appears once in the output.</p>'''),
dict(id='permutation-inverses', start=2717.98,
 title='Invert permutations by transposing',
 deck='Composing or undoing row reorderings stays within the same family.',
 figure='12-permutation-inverses.svg', frame=12, frameTime=2855,
 kind='Blackboard conclusion with inverse check',
 caption='Single swaps are their own inverses; the two cycles invert each other. In every case P⁻¹ = Pᵀ. The lecture closes by counting 24 permutations of four rows. Board reference: 47:35.',
 notes='''<p>Multiplying two permutation matrices composes two row reorderings, so the result is another permutation matrix. Undoing a row reordering also gives a permutation matrix. Together with the identity, these operations form the permutation group discussed at the end of the lecture.</p>
<p>A single swap is its own inverse: swapping rows 1 and 2 twice restores the starting order. A three-cycle is different. Its inverse is the cycle in the opposite direction.</p>'''+eq('P⁻¹ = Pᵀ, &nbsp; so &nbsp; PᵀP = PPᵀ = I.')+'''
<p>To see why transposition works, note that the columns of P are the standard basis vectors in some order. Each has dot product 1 with itself and 0 with the others. Those dot products are precisely the entries of PᵀP.</p>
<p>There are 3! = 6 ways to order three rows and 4! = 24 ways to order four rows. In general, n rows have n! permutations: n choices for the first row, then n − 1 for the next, continuing down to 1.</p>
<aside class="reading-note"><strong>Explanation and next step.</strong> The dot-product proof and general n! count expand the lecture’s stated inverse rule and counts for three and four rows. Strang leaves the use of permutations in elimination for the next lecture. The A = LU discussion above assumes no row exchanges.</aside>'''),
]


def figure(ch, number):
    uri = image_uri(FIGURES / ch['figure'])
    ref = image_uri(ROOT / f'sources/lecture-4-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate the board mathematics; operation diagrams, counting refinements, and expanded proofs are editorial explanations.</p></details></figure>'''


def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT / 'web/lecture-4-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT / 'lecture-4-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT / 'book/lecture-4/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-4-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__ == '__main__':
    main()
