#!/usr/bin/env python3
"""Build the standalone Lecture 5 edition, preserving all official caption cues."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT / 'course.json').read_text())['lectures'][4]
FIGURES = ROOT / 'book/lecture-5/figures'
B = [[1, 3], [2, 3], [4, 1]]
R = [[1, 2, 4], [3, 3, 1]]
S = [[3, 1, 7], [1, 2, 9], [7, 9, 4]]
GRAM = [[10, 11, 7], [11, 13, 11], [7, 11, 17]]

CHAPTERS = [
dict(id='permuted-lu', start=0, title='Allow row exchanges: PA = LU',
 deck='The permutation matrix records the ordering needed for elimination.',
 figure='01-permuted-lu.svg', frame=1, frameTime=375,
 kind='Blackboard formula with factor diagram',
 caption='The lecture’s general factorization PA = LU, with L unit lower triangular and U upper triangular. Board reference: 6:15.',
 notes='''<p>Lecture 4 obtained A = LU when elimination needed no row exchanges. Lecture 5 completes the picture: even an invertible matrix can have zero in a pivot position, requiring a different row to be brought into that position.</p>
<p>A permutation matrix P records the row reordering. The factorization becomes</p>'''+eq('PA = LU.')+'''
<p>Here L is lower triangular with ones on the diagonal, while U is upper triangular with the pivots on its diagonal. Left multiplication by P rearranges A’s rows. If the original row order already works, P = I and the formula reduces to A = LU.</p>
<p>Strang states this factorization for every invertible square A. The permutation puts the rows in an order that allows elimination to finish with nonzero pivots.</p>
<aside class="reading-note"><strong>Algebra and numerical accuracy.</strong> The lecture distinguishes exchanges needed to avoid a zero pivot from exchanges used to avoid very small pivots in computer arithmetic. This edition follows its algebraic discussion. The MATLAB remarks are retained as part of the historical lecture.</aside>'''),
dict(id='permutation-review', start=386.48, title='Count and undo row reorderings',
 deck='P is the identity with its rows rearranged, and P⁻¹ = Pᵀ.',
 figure='02-permutation-review.svg', frame=2, frameTime=610,
 kind='Blackboard summary with cycle example',
 caption='The count n! and inverse rule P⁻¹ = Pᵀ are on the board at 10:10. The three-cycle makes the inverse rule concrete.',
 notes='''<p>Start with the n × n identity matrix and rearrange its rows. The result has one 1 in each row and each column and zeros elsewhere. Applied on the left, it performs the same rearrangement on any matrix with n rows.</p>
<p>There are n choices for the first row, n − 1 for the second, and so on. Therefore</p>'''+eq('Number of n × n permutation matrices = n! = n(n − 1) ··· 2 · 1.')+'''
<p>This gives 24 permutations for four rows and 120 for five rows. Keeping the rows in their original order counts too: it gives the identity permutation.</p>
<p>Every reordering can be undone. The inverse permutation matrix is its transpose:</p>'''+eq('P⁻¹ = Pᵀ, &nbsp; PᵀP = PPᵀ = I.')+'''
<p>The reason is visible in the dot products of its columns. Each column is a different standard basis vector; it has dot product 1 with itself and 0 with every other column. Thus PᵀP is I. Strang points out that other matrices also have transpose equal to inverse; permutations are one special family.</p>'''),
dict(id='transpose-a-rectangle', start=615.32, title='Transpose a rectangular matrix',
 deck='Rows become columns, and the dimensions switch.',
 figure='03-rectangle-transpose.svg', frame=3, frameTime=705,
 kind='Blackboard redraw',
 caption='The displayed three-by-two matrix becomes a two-by-three matrix. The row and column indices reverse. Numerical board reference: 11:45; the index rule is developed at 11:37–12:44.',
 notes='''<p>For the first transpose example, call the displayed three-by-two matrix B. Its columns become the rows of Bᵀ:</p>'''+math('<mi>B</mi><mo>=</mo>'+mat(B)+'<mo>,</mo><mspace width="1em"/><msup><mi>B</mi><mi>T</mi></msup><mo>=</mo>'+mat(R), 'B equals [1,3;2,3;4,1]. B transpose equals [1,2,4;3,3,1].')+'''
<p>B has three rows and two columns. Bᵀ has two rows and three columns. In general, transposition sends an m × n matrix to an n × m matrix.</p>'''+eq('(Bᵀ)ᵢⱼ = Bⱼᵢ.')+'''
<p>The entry in row i, column j of the transpose comes from row j, column i of the original. Transposing twice restores every entry to its original position: (Bᵀ)ᵀ = B.</p>
<aside class="reading-note"><strong>Consistent labels.</strong> The lecture adjusts its matrix labels while developing the next product. Here B always denotes this three-by-two matrix, and R = Bᵀ denotes the two-by-three matrix. All original spoken labels remain in the transcript.</aside>'''),
dict(id='symmetric-matrices', start=766.26, title='Recognize a symmetric matrix',
 deck='A square matrix is symmetric when transposing leaves it unchanged.',
 figure='04-symmetry.svg', frame=4, frameTime=890,
 kind='Blackboard redraw',
 caption='Strang’s symmetric example has matching off-diagonal pairs 1, 7, and 9. Board reference: 14:50.',
 notes='''<p>A symmetric matrix satisfies Sᵀ = S. Since transposition switches the matrix dimensions, this equality requires S to be square.</p>
<p>The lecture’s example is</p>'''+math('<mi>S</mi><mo>=</mo>'+mat(S), 'S equals [3,1,7;1,2,9;7,9,4].')+'''
<p>The 1 above the diagonal matches the 1 below it. So do the two 7s and the two 9s. The diagonal entries stay where they are under transposition.</p>'''+eq('Sᵢⱼ = Sⱼᵢ for every pair of indices.')+'''
<p>Symmetry concerns these matching entries. It does not require positive entries, even though Strang happens to choose positive numbers here. Nor is it the same property as a transpose giving the inverse: Sᵀ = S and Pᵀ = P⁻¹ are different conditions.</p>'''),
dict(id='a-symmetric-product', start=906.58, title='Multiply RᵀR to create symmetry',
 deck='Paired dot products produce equal entries across the diagonal.',
 figure='05-symmetric-product.svg', frame=5, frameTime=1032,
 kind='Blackboard calculation with completed entries',
 caption='The lecture develops the 10, 11, and 7 entries of RᵀR and their symmetric partners. The remaining entries complete the same multiplication. Board reference: 17:12.',
 notes='''<p>Take the two-by-three matrix R = Bᵀ. The product RᵀR has dimensions (3 × 2)(2 × 3), so its result is three-by-three:</p>'''+math(mat(B)+mat(R)+'<mo>=</mo>'+mat(GRAM), '[1,3;2,3;4,1] times [1,2,4;3,3,1] equals [10,11,7;11,13,11;7,11,17].')+'''
<p>Its (1, 1) entry is 1² + 3² = 10. The (1, 2) entry is 1·2 + 3·3 = 11, while the (2, 1) entry is 2·1 + 3·3 = 11. Reversing those two column vectors does not change their dot product.</p>
<p>Likewise, the (1, 3) and (3, 1) entries are both 7. Completing the remaining products gives 13 at (2, 2), 11 at both (2, 3) and (3, 2), and 17 at (3, 3).</p>
<p>More generally, entry (i, j) of RᵀR is column i of R dotted with column j of R. Swapping i and j gives the same scalar. That explains the symmetry entry by entry.</p>
<aside class="reading-note"><strong>Completed calculation.</strong> The full matrix is shown here for study. Entries left implicit during the board explanation have been evaluated with its dot-product rule.</aside>'''),
dict(id='transpose-proof', start=1036.03, title='Prove the symmetry without numbers',
 deck='Reverse the product order when taking its transpose.',
 figure='06-transpose-proof.svg', frame=6, frameTime=1200,
 kind='Blackboard proof',
 caption='The board argument transposes RᵀR and uses (Rᵀ)ᵀ = R to recover the same product. Board reference: 20:00.',
 notes='''<p>The numerical example suggests a general fact. For any real rectangular matrix R, the square matrix RᵀR is symmetric.</p>
<p>Use the transpose rule for a product and remember that it reverses the factors:</p>'''+eq('(AB)ᵀ = BᵀAᵀ.')+'''
<p>Apply that rule with A = Rᵀ and B = R:</p>'''+eq('(RᵀR)ᵀ = Rᵀ(Rᵀ)ᵀ = RᵀR.')+'''
<p>Transposing the product returns the original product, which is precisely the condition for symmetry. The key second step is that a double transpose gives back R.</p>
<p>No special values from the example are needed. If R has m rows and n columns, RᵀR is always an n × n symmetric matrix. This argument establishes symmetry; it makes no claim here that the product is invertible.</p>'''),
dict(id='vectors-in-the-plane', start=1217.29, title='A vector space allows linear combinations',
 deck='Start with R²: all real two-component vectors.',
 figure='07-plane-vectors.svg', frame=7, frameTime=1590,
 kind='Reconstruction of the board geometry',
 caption='The vectors (3, 2), (π, e), zero, and the opposite of (3, 2) illustrate the plane R² and why zero must be included. Board reference: 26:30.',
 notes='''<p>The lecture now shifts from individual matrix operations to whole spaces of vectors. Its two basic operations are vector addition and multiplication by a scalar. Combining them gives linear combinations, such as cv + dw.</p>
<p>The first example is R², the set of all column vectors with two real entries. Strang lists (3, 2)ᵀ, (0, 0)ᵀ, and (π, e)ᵀ. Addition and scalar multiplication operate on their components.</p>'''+eq('(3, 2)ᵀ + (π, e)ᵀ = (3 + π, 2 + e)ᵀ.')+'''
<p>Every such result is still in R². Geometrically, R² is the entire coordinate plane: a vector’s first component gives its horizontal coordinate, and its second gives its vertical coordinate.</p>
<h3>The origin cannot be removed</h3>
<p>Multiplying any vector by zero gives the zero vector. Adding a vector to its opposite also gives zero. If the plane were punctured by removing the origin, these operations would leave the set.</p>'''+eq('0(3, 2)ᵀ = (0, 0)ᵀ,<br>(3, 2)ᵀ + (−3, −2)ᵀ = (0, 0)ᵀ.')+'''
<p>Every vector space contains its zero vector. More generally, vector-space operations must satisfy the usual algebraic axioms. In Rⁿ those rules already hold; when considering a subset with the inherited operations, the central question is whether the results stay inside it.</p>'''),
dict(id='ambient-space', start=1603.84, title='Count components to identify Rⁿ',
 deck='A zero component still counts as a component.',
 figure='08-ambient-space.svg', frame=8, frameTime=1695,
 kind='Board definition with component diagram',
 caption='Rⁿ consists of all real column vectors with n components. The vector (3, 2, 0) belongs to R³. Board reference: 28:15.',
 notes='''<p>R³ contains all vectors with three real components. In particular, (3, 2, 0)ᵀ belongs to R³. The last component being zero does not turn it into a two-component vector.</p>
<p>In general,</p>'''+eq('Rⁿ = { (x₁, x₂, …, xₙ)ᵀ : every xᵢ is real }.')+'''
<p>The lecture uses column vectors throughout this discussion. Addition combines corresponding entries; multiplying by a real scalar multiplies every entry. Both operations keep the number of components fixed.</p>
<p>The ambient space tells us what kind of vectors we are using. A line inside R² contains two-component vectors even though only one parameter is needed to move along it. Similarly, a plane inside R³ contains three-component vectors.</p>
<aside class="takeaway"><span>Keep two questions separate</span><p>How many components does each vector have? How many independent directions does the space contain? A one-dimensional line can sit inside R², R³, or a higher-dimensional space.</p></aside>
<p>Strang notes that vector addition and scalar multiplication must obey the usual algebraic rules. For these real coordinate vectors they do. The next examples ask whether restricting the set preserves the required operations.</p>'''),
dict(id='quadrant-counterexample', start=1791.25, title='Why one quadrant is not a vector space',
 deck='Closure under addition alone is not enough.',
 figure='09-quadrant.svg', frame=9, frameTime=1845,
 kind='Reconstruction of the board counterexample',
 caption='The nonnegative quadrant is closed under addition but fails scalar multiplication by a negative number. The drawn vectors illustrate Strang’s spoken (3, 2) and −5 example. Board reference: 30:45.',
 notes='''<p>Take only vectors whose two components are nonnegative:</p>'''+eq('Q = { (x, y)ᵀ : x ≥ 0 and y ≥ 0 }.')+'''
<p>Adding two vectors in Q stays in Q. For example, (3, 2)ᵀ + (5, 6)ᵀ = (8, 8)ᵀ. Each new component is still nonnegative.</p>
<p>Multiplication by every real scalar fails. As Strang points out, multiplying (3, 2)ᵀ by −5 sends it to the opposite quadrant:</p>'''+eq('−5(3, 2)ᵀ = (−15, −10)ᵀ ∉ Q.')+'''
<p>The term <em>closed</em> means that performing an operation on elements of the set produces another element of that set. Q is closed under addition, but is not closed under multiplication by all real scalars. It is therefore not a real vector space with the usual operations.</p>
<p>Notice that Q does contain zero. Having zero is necessary for a subspace, but by itself it does not guarantee that the other closure requirements hold.</p>'''),
dict(id='lines-through-zero', start=1891.68, title='A subspace must keep every linear combination',
 deck='A whole line through the origin works; a shifted line fails.',
 figure='10-subspace-line.svg', frame=10, frameTime=2140,
 kind='Reconstruction of the board geometry',
 caption='The solid line through zero is a subspace of R². The shifted dashed line is not. The plotted equations are illustrative choices matching the lecture’s argument. Board reference: 35:40.',
 notes='''<p>A subspace is itself a vector space inside another vector space, using the same addition and scalar multiplication. For a nonempty subset of Rⁿ, this can be tested by checking that sums and all real scalar multiples remain inside it.</p>
<p>Suppose a subspace contains a nonzero vector v. It must then contain every multiple tv, including negative multiples and the zero multiple. Those multiples fill an entire line through the origin.</p>'''+eq('L = { tv : t ∈ R }.')+'''
<p>This line also passes the addition test: sv + tv = (s + t)v stays on the line. Multiplying tv by another scalar c gives (ct)v, again on the line. So all multiples of v form a subspace.</p>
<p>A line that does not pass through the origin fails immediately. Multiplying any of its vectors by zero reaches the origin, which is missing from that shifted line.</p>
<aside class="takeaway"><span>The subspace test</span><p>For a nonempty subset S of Rⁿ, require cv + dw ∈ S whenever v, w ∈ S and c, d are real. This combines addition and scalar multiplication in one condition.</p></aside>'''),
dict(id='subspaces-of-r2-and-r3', start=2148.02, title='List the possible subspaces in R² and R³',
 deck='Include the zero subspace and the entire ambient space.',
 figure='11-subspace-families.svg', frame=11, frameTime=2355,
 kind='Board classification with geometric schematics',
 caption='The complete list in R² is zero, any line through zero, or the whole plane. In R³, planes through zero are another possibility. Board reference: 39:15.',
 notes='''<p>The lecture lists every kind of subspace of R²:</p>
<ul><li>The zero subspace {0}, containing only (0, 0)ᵀ.</li><li>Any whole line through the origin.</li><li>All of R².</li></ul>
<p>The zero subspace is valid: 0 + 0 = 0, and every scalar times 0 is 0. The whole space is always a subspace of itself.</p>
<p>A line inside R² resembles R¹, but its vectors still have two components. It is a one-dimensional subspace of R², rather than literally the set of one-component vectors R¹.</p>
<p>Why are there no other possibilities in R²? If a subspace contains a nonzero vector, it contains the whole line through it. If it also contains a vector off that line, combinations of the two directions fill the entire plane.</p>
<p>In R³ the corresponding list is {0}, any line through the origin, any plane through the origin, or all of R³. A shifted plane, like a shifted line, fails because it does not contain zero.</p>
<aside class="reading-note"><strong>Expanded explanation.</strong> The two-direction argument explains why the lecture’s R² list is complete. The figures show schematic representatives of each type, rather than specific extra board examples.</aside>'''),
dict(id='column-space', start=2387.47, title='Create a subspace from a matrix’s columns',
 deck='Include all their linear combinations, not only the columns themselves.',
 figure='12-column-space.svg', frame=12, frameTime=2615,
 kind='Blackboard example with combination diagram',
 caption='The matrix A has columns (1, 2, 4) and (3, 3, 1). Their sum is (4, 5, 5); all their combinations form C(A). Board reference: 43:35.',
 notes='''<p>Strang returns to the three-by-two matrix and calls it A:</p>'''+math('<mi>A</mi><mo>=</mo>'+mat(B), 'A equals [1,3;2,3;4,1].')+'''
<p>Its columns a₁ = (1, 2, 4)ᵀ and a₂ = (3, 3, 1)ᵀ are vectors in R³. A set containing only those two vectors is not a subspace. It also needs their sum, their multiples, zero, and every combination obtained by those operations.</p>'''+math(mat([[1],[2],[4]])+'<mo>+</mo>'+mat([[3],[3],[1]])+'<mo>=</mo>'+mat([[4],[5],[5]]), 'The first column [1;2;4] plus the second [3;3;1] equals [4;5;5].')+'''
<p>Include all real linear combinations of the columns to obtain the <em>column space</em>:</p>'''+eq('C(A) = { ca₁ + da₂ : c, d ∈ R }.')+'''
<p>This really is a subspace. For example, adding ca₁ + da₂ to ea₁ + fa₂ gives (c + e)a₁ + (d + f)a₂, another combination. Multiplying by t gives (tc)a₁ + (td)a₂, another combination too. Setting both coefficients to zero includes the zero vector.</p>
<aside class="takeaway"><span>The central construction</span><p>Take the columns of a matrix and all their linear combinations. That set is its column space.</p></aside>
<aside class="reading-note"><strong>Closure written out.</strong> The algebra above expands the lecture’s statement that including all combinations guarantees a subspace.</aside>'''),
dict(id='a-plane-in-r3', start=2622.40, title='See the column space as a plane',
 deck='The number of components and the number of spanning directions differ.',
 figure='13-column-plane.svg', frame=13, frameTime=2715,
 kind='Reconstruction of the board geometry',
 caption='The two nonparallel columns span a plane through the origin in R³. The shaded patch represents an infinite plane; the algebraic plane equation is an editorial check. Board reference: 45:15.',
 notes='''<p>Each nonzero column generates a line of multiples. Adding vectors from those two lines fills a plane because the two columns are not parallel. The plane passes through the origin and is the column space C(A).</p>
<p>For these particular columns, a multiple of (1, 2, 4)ᵀ cannot equal (3, 3, 1)ᵀ: the first coordinates would require a factor 3, while the second would then be 6 instead of 3. So the column space is larger than a line.</p>
<p>It remains a set of three-component vectors. It is a two-dimensional plane inside R³; it is not all of R³ and is not literally R².</p>
<aside class="reading-note"><strong>Algebraic check of the drawing.</strong> Every combination has coordinates x = c + 3d, y = 2c + 3d, z = 4c + d. Substitution gives −10x + 11y − 3z = 0. This equation describes the same plane and is an editorial verification of the lecture’s geometric claim.</aside>
<h3>The same idea works beyond three dimensions</h3>
<p>Five vectors in R¹⁰ still have ten components apiece. Their linear combinations form a subspace of R¹⁰. There may be five independent directions, or fewer: if all five vectors lie on one line, their combinations stay on that line.</p>
<p>The number of supplied vectors alone does not determine the dimension. Their directions and dependencies matter. Strang closes by pointing toward the next lecture: understand Ax = b using column spaces, and discover other subspaces associated with a matrix.</p>'''),
]


def figure(ch, number):
    uri = image_uri(FIGURES / ch['figure'])
    ref = image_uri(ROOT / f'sources/lecture-5-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate its mathematics and geometry; completed calculations and expanded explanations are identified in the study text.</p></details></figure>'''


def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT / 'web/lecture-5-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT / 'lecture-5-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT / 'book/lecture-5/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-5-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__ == '__main__':
    main()
