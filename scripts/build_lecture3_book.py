#!/usr/bin/env python3
"""Build the source-checked, standalone reading edition for Lecture 3."""
from pathlib import Path
from html import escape
import json
import re
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][2]
FIGURES=ROOT/'book/lecture-3/figures'


def mat(rows):
    def entry(v):
        s=str(v).replace('-','−')
        tag='mn' if re.fullmatch(r'[−+]?\d+(?:\.\d+)?',s) else 'mi'
        return f'<{tag}>{escape(s)}</{tag}>'
    return '<mrow><mo fence="true" stretchy="true">[</mo><mtable>'+''.join('<mtr>'+''.join('<mtd>'+entry(v)+'</mtd>' for v in row)+'</mtr>' for row in rows)+'</mtable><mo fence="true" stretchy="true">]</mo></mrow>'


OUTER=mat([[2,12],[3,18],[4,24]])
SINGULAR=mat([[1,3],[2,6]])
A=mat([[1,3],[2,7]])
INV=mat([[7,-3],[-2,1]])
I=mat([[1,0],[0,1]])

CHAPTERS=[
dict(id='entries-and-shapes',start=0,title='The entry rule and the shapes',deck='The familiar dot-product rule is the first of five views.',figure='01-entry-rule.svg',frame=1,frameTime=350,kind='Blackboard redraw',caption='The (3, 4) entry and the compatible matrix dimensions, reconstructed from the board at 5:50.',notes='''
<p>Strang begins by making the rules of matrix multiplication explicit. Write C = AB. The entry c<sub>ij</sub> comes from row i of A and column j of B: multiply corresponding entries and add.</p>
<p>The lecture uses c<sub>34</sub> as a concrete index example:</p>
<div class="equation plain-equation">c₃₄ = a₃₁b₁₄ + a₃₂b₂₄ + ··· + a₃ₙbₙ₄.</div>
<p>In general,</p>'''+math('<msub><mi>c</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub><mo>=</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>a</mi><mrow><mi>i</mi><mi>k</mi></mrow></msub><msub><mi>b</mi><mrow><mi>k</mi><mi>j</mi></mrow></msub>','c sub i j equals the sum from k equals 1 to n of a sub i k times b sub k j.')+'''
<p>The index k moves across the row of A and down the column of B. Those two vectors must have the same length. If A is m × n and B is n × p, multiplication is defined and C has shape m × p.</p>
<aside class="takeaway"><span>Check the dimensions first</span><p>(m × n)(n × p) gives m × p. The two inner dimensions must match.</p></aside>
<p>This entry-by-entry calculation is familiar, but the lecture’s central point is that the same product can be understood in several larger pieces.</p>'''),
dict(id='multiplication-by-columns',start=377.81,title='Build the product one column at a time',deck='Each column of C is A times the corresponding column of B.',figure='02-columns.svg',frame=2,frameTime=560,kind='Blackboard redraw',caption='The column interpretation and the statement that columns of C are combinations of columns of A. Board reference: 9:20.',notes='''
<p>Think of B as a collection of p columns sitting side by side. Multiply A by its first column to get the first column of C. Multiply A by its second column to get the second column of C, and continue.</p>
<div class="equation plain-equation">B = [ b₁ &nbsp; b₂ &nbsp; ··· &nbsp; bₚ ]<br>AB = [ Ab₁ &nbsp; Ab₂ &nbsp; ··· &nbsp; Abₚ ].</div>
<p>This uses the matrix–vector product from Lecture 1. Multiplying A by a vector makes a linear combination of the columns of A. Therefore every column of C is a combination of the columns of A.</p>
<p>Which combination? Column j of B provides the coefficients for column j of C. The other columns of B do not enter that particular output column.</p>
<p>The shapes support this interpretation: columns of both A and C have m entries, while each coefficient vector from B has n entries, one for each column of A.</p>'''),
dict(id='multiplication-by-rows',start=604.74,title='Build the product one row at a time',deck='The output rows are combinations of the rows of B.',figure='03-rows.svg',frame=13,frameTime=900,kind='Blackboard redraw',caption='The row and column combination statements remain visible on the board at 15:00; this redraw isolates the row rule introduced at 10:04–11:39.',notes='''
<p>There is a parallel row interpretation. Take row i of A and multiply it by B. That produces row i of C.</p>
<div class="equation plain-equation">row i of C = (row i of A) B.</div>
<p>A row vector multiplying B takes a combination of B’s rows. Thus row i of C is a<sub>i1</sub> times row 1 of B, plus a<sub>i2</sub> times row 2 of B, and so on.</p>
<p>Keep the two statements straight: <em>columns of the answer come from columns of A; rows of the answer come from rows of B</em>. The intervening matrix supplies the coefficients.</p>
<p>These are not different definitions of multiplication. They organize the same entry products into whole columns or whole rows.</p>'''),
dict(id='column-times-row',start=699.92,title='A column times a row gives a matrix',deck='Reverse the small shapes and the output becomes full-sized.',figure='04-outer-product.svg',frame=15,frameTime=1080,kind='Blackboard redraw',caption='The column (2, 3, 4)ᵀ times the row (1, 6), and the resulting matrix. The completed calculation is clearly visible at 18:00.',notes='''
<p>A row times a column gives a single number. What happens in the opposite order, a column times a row? The dimensions are (m × 1)(1 × p), so the output is an entire m × p matrix.</p>
<p>Strang uses the example</p>'''+math(mat([[2],[3],[4]])+mat([[1,6]])+'<mo>=</mo>'+OUTER,'Column [2;3;4] times row [1,6] equals [2,12;3,18;4,24].')+'''
<p>Each output row is a multiple of (1, 6): the multipliers are 2, 3, and 4. Each output column is a multiple of (2, 3, 4)<sup>T</sup>: the multipliers are 1 and 6.</p>
<p>This is therefore a very special matrix. The multiplication creates a full-sized rectangle of entries, but all its columns have the same direction, and all its rows have the same direction.</p>'''),
dict(id='sum-of-column-row-products',start=906.97,title='Add column–row products to obtain AB',deck='Pair column k of A with row k of B, then sum.',figure='05-sum-of-products.svg',frame=14,frameTime=1005,kind='Blackboard redraw',caption='The fourth multiplication rule and its two-term numerical example, checked against the unobstructed board at 16:45.',notes='''
<p>The fourth view of multiplication pairs each column of A with the corresponding row of B. Every pair produces an m × p matrix, so those matrices can be added:</p>
<div class="equation plain-equation">AB = ∑ₖ (column k of A)(row k of B).</div>
<p>For the lecture’s example,</p>'''+math(mat([[2,7],[3,8],[4,9]])+mat([[1,6],[0,0]])+'<mo>=</mo>'+OUTER,'[2,7;3,8;4,9] times [1,6;0,0] equals [2,12;3,18;4,24].')+'''
<p>The first term is the column (2, 3, 4)<sup>T</sup> times the row (1, 6), which we just calculated. The second term is the column (7, 8, 9)<sup>T</sup> times the zero row (0, 0), so it contributes the zero matrix.</p>
<p>Strang then describes the resulting matrix’s row space and column space. All combinations of its rows stay on the line through (1, 6). All combinations of its columns stay on the line through (2, 3, 4)<sup>T</sup>. Both spaces are lines, even though the matrix has six entries.</p>'''),
dict(id='block-multiplication',start=1098.58,title='Multiply compatible blocks',deck='The same rule works when the entries are submatrices.',figure='06-blocks.svg',frame=7,frameTime=1440,kind='Blackboard redraw with completed pattern',caption='The board’s block partition and top-left formula A₁B₁ + A₂B₃. The remaining three formulas complete the same pattern. Board reference: 24:00.',notes='''
<p>The fifth view cuts the matrices into blocks. For example, divide each square matrix into four square blocks, as Strang does on the board:</p>
<div class="equation plain-equation">A = [ A₁ &nbsp; A₂ ; &nbsp; A₃ &nbsp; A₄ ]<br>B = [ B₁ &nbsp; B₂ ; &nbsp; B₃ &nbsp; B₄ ].</div>
<p>The top-left block of AB is A₁B₁ + A₂B₃: the first block row of A times the first block column of B. The factors are themselves matrices, so their dimensions must match and their order matters.</p>
<p>Completing the same rule gives the other blocks: A₁B₂ + A₂B₄ at top right, A₃B₁ + A₄B₃ at bottom left, and A₃B₂ + A₄B₄ at bottom right.</p>
<p>The lecture suggests two 20 × 20 matrices partitioned into 10 × 10 blocks as an easy size example. Equal-sized square blocks are convenient, but the essential condition is compatible block dimensions.</p>
<aside class="reading-note"><strong>Completed pattern.</strong> The top-left formula is explicitly developed in the lecture. The other three formulas here are editorial expansions of that same block rule.</aside>
<p>All five views—entries, columns, rows, column–row products, and blocks—perform the same underlying scalar multiplications.</p>'''),
dict(id='what-an-inverse-means',start=1282.74,title='What an inverse means',deck='For a square matrix, multiplication by the inverse produces I.',figure='07-inverse-definition.svg',frame=7,frameTime=1440,kind='Blackboard redraw and operation diagram',caption='The two inverse identities are written on the board at 24:00. The operation diagram illustrates their meaning.',notes='''
<p>Now turn to square matrices. A may or may not have an inverse. If it does, the inverse A<sup>−1</sup> satisfies</p>
<div class="equation plain-equation">A⁻¹A = I &nbsp; and &nbsp; AA⁻¹ = I.</div>
<p>The identity matrix leaves every vector unchanged. Thus applying A and then A<sup>−1</sup> returns the original vector. The two matrices undo each other.</p>
<p>For square matrices, a left inverse is also a right inverse. Strang emphasizes that this fact is not immediate, even though the dimensions allow both products. For rectangular matrices the situation can differ; this lecture concentrates on square matrices.</p>
<p>A square matrix with an inverse is called <em>invertible</em> or <em>nonsingular</em>. The next two sections investigate a matrix for which an inverse cannot exist.</p>'''),
dict(id='singular-columns',start=1454.011,title='Why columns on one line prevent an inverse',deck='The product cannot manufacture directions missing from A.',figure='08-singular-columns.svg',frame=16,frameTime=1555,kind='Board example with geometric reconstruction',caption='The singular matrix (1, 3; 2, 6) is introduced at 25:22. The line diagram redraws the column geometry described at 26:15–27:34.',notes='''
<p>Strang’s singular example is</p>'''+math('<mi>A</mi><mo>=</mo>'+SINGULAR,'A equals [1,3;2,6].')+'''
<p>The second column is three times the first. Therefore every combination of its columns lies on the line through (1, 2)<sup>T</sup>.</p>
<p>Suppose some matrix B could satisfy AB = I. The column rule says that every column of AB must be a combination of A’s columns. In particular, the first column of AB would have to stay on that one line.</p>
<p>But the first column of I is (1, 0)<sup>T</sup>, which is not on the line. There is no choice of B that makes AB equal to I. This is a geometric reason the inverse cannot exist.</p>
<p>Strang also notes that the determinant is zero. The column argument gives the failure a picture: multiplication cannot produce the independent directions required by the identity.</p>'''),
dict(id='nonzero-vector-to-zero',start=1654.75,title='A nonzero vector sent to zero',deck='A contradiction that rules out an inverse.',figure='09-nonzero-null-vector.svg',frame=9,frameTime=1885,kind='Blackboard redraw with proof layout',caption='The nonzero vector (3, −1)ᵀ solves Ax = 0 for the singular matrix. The proof is developed at 27:34–31:47; reference frame at 31:25.',notes='''
<p>A second reason is even more useful. For the same matrix, a nonzero vector is taken to zero:</p>'''+math(SINGULAR+mat([[3],[-1]])+'<mo>=</mo>'+mat([[0],[0]]),'[1,3;2,6] times [3;-1] equals [0;0].')+'''
<p>The first entry is 3 − 3 = 0, and the second is 6 − 6 = 0. The coefficients 3 and −1 give a nontrivial combination of the columns that cancels completely.</p>
<p>Why does that prevent an inverse? Assume an inverse exists and multiply Ax = 0 on the left by A<sup>−1</sup>:</p>
<div class="equation plain-equation">x = (A⁻¹A)x = A⁻¹0 = 0.</div>
<p>This contradicts x = (3, −1)<sup>T</sup>, which is not zero. Once multiplication by A has sent this nonzero vector to zero, another matrix cannot recover it by multiplying zero.</p>
<aside class="takeaway"><span>The crucial condition</span><p>Finding a <em>nonzero</em> x with Ax = 0 rules out an inverse. The zero vector itself proves nothing, because A0 = 0 for every matrix.</p></aside>'''),
dict(id='inverse-columns',start=1912.2,title='Find the inverse one column at a time',deck='The identity supplies the right-hand sides.',figure='10-inverse-columns.svg',frame=18,frameTime=2290,kind='Blackboard redraw',caption='The invertible example and the two column systems. The upper board at 38:10 shows A, the unknown inverse entries, and the identity.',notes='''
<p>Return to a matrix that does have an inverse:</p>'''+math('<mi>A</mi><mo>=</mo>'+A,'A equals [1,3;2,7].')+'''
<p>The two columns now point in different directions. To find A<sup>−1</sup>, start with four unknown entries:</p>'''+math(A+mat([['a','c'],['b','d']])+'<mo>=</mo>'+I,'[1,3;2,7] times [a,c;b,d] equals the two-by-two identity.')+'''
<p>Read this product by columns. The first inverse column (a, b)<sup>T</sup> must solve A(a, b)<sup>T</sup> = (1, 0)<sup>T</sup>. The second inverse column (c, d)<sup>T</sup> must solve A(c, d)<sup>T</sup> = (0, 1)<sup>T</sup>.</p>
<p>Finding the inverse is therefore solving two systems with the same coefficient matrix and different right-hand sides. In general, column j of A<sup>−1</sup> solves Ax = column j of I.</p>
<p>Gauss–Jordan elimination solves these systems together by carrying both right-hand sides through the same row operations.</p>'''),
dict(id='gauss-jordan',start=2199.96,title='Gauss–Jordan: reduce [A | I]',deck='Eliminate downward and upward to turn A into I.',figure='11-gauss-jordan.svg',frame=20,frameTime=2480,kind='Blackboard redraw',caption='The corrected augmented calculation ends with the inverse (7, −3; −2, 1). The completed inverse is clearly visible at 41:20.',notes='''
<p>Append the two columns of I to A, producing the augmented matrix [A | I]. Apply every row operation to the entire augmented row, including both right-hand sides.</p>
<h3>1. Clear the entry below the first pivot</h3>
<p>Subtract twice row 1 from row 2:</p>
<div class="equation plain-equation">R₂ ← R₂ − 2R₁.</div>
<p>The left block becomes (1, 3; 0, 1). On the right, the second row changes from (0, 1) to (−2, 1). Ordinary forward elimination has reached an upper triangular matrix.</p>
<h3>2. Continue upward</h3>
<p>Use the second pivot to clear the 3 above it:</p>
<div class="equation plain-equation">R₁ ← R₁ − 3R₂.</div>
<p>On the right, the first row becomes (1, 0) − 3(−2, 1) = (7, −3). The left block is now I. The right block is</p>'''+math('<msup><mi>A</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mo>=</mo>'+INV,'A inverse equals [7,-3;-2,1].')+'''
<h3>3. Check the result</h3>
<p>Multiply the proposed inverse by A. The four entries are 7 − 6 = 1; 21 − 21 = 0; −2 + 2 = 0; and −6 + 7 = 1. The result is I.</p>
<aside class="reading-note"><strong>Corrected board order.</strong> A student catches a temporary swap of 2 and 3 in the augmented matrix during the lecture. This reconstruction uses the corrected matrix, with 3 in the top-right and 2 in the bottom-left. The original exchange remains in the transcript.</aside>'''),
dict(id='why-gauss-jordan-works',start=2563.69,title='Why the other block becomes A⁻¹',deck='The same elimination matrix acts on both halves.',figure='12-why-it-works.svg',frame=12,frameTime=2760,kind='Blackboard proof with worked matrix product',caption='The final board proof uses EA = I to identify E as A⁻¹. The numerical product of the two row-operation matrices is worked out here from the displayed elimination steps. Reference: 46:00.',notes='''
<p>The mechanics work, but why must the right-hand block be the inverse? Strang answers using the elimination matrices from Lecture 2.</p>
<p>Each row operation is left multiplication by an elementary matrix. Combine all of them, in their original order, into a single matrix E. Since the entire augmented matrix undergoes the same operations,</p>
<div class="equation plain-equation">E[A | I] = [EA | EI].</div>
<p>The left block was reduced to I, so EA = I. For this square matrix, that identifies E as A<sup>−1</sup>. On the right, EI is simply E, and therefore equals A<sup>−1</sup>.</p>
<p>For this particular calculation, the two operation matrices are</p>'''+math(mat([[1,-3],[0,1]])+mat([[1,0],[-2,1]])+'<mo>=</mo>'+INV,'The upward elimination matrix [1,-3;0,1] times the forward elimination matrix [1,0;-2,1] equals [7,-3;-2,1].')+'''
<p>The matrix on the right of the product acts first: it subtracts twice row 1 from row 2. The next matrix subtracts three times the updated row 2 from row 1. Their product is exactly the inverse found by augmentation.</p>
<aside class="reading-note"><strong>Worked expansion.</strong> The proof EA = I ⇒ E = A<sup>−1</sup> is Strang’s board argument. The explicit two-matrix product is an editorial calculation using his two row operations.</aside>
<p>The general procedure is the same: solve n systems together by appending the n columns of the identity. If elimination turns the left half into I, the right half contains the n columns of A<sup>−1</sup>.</p>'''),
]


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-3-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Recreated figures isolate the mathematics; indicated illustrations and completed calculations are editorial.</p></details></figure>'''


def main():
    nav=[];sections=[];count=0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-3-book.html').read_text()
    page=page.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-3-book.html').write_text(page)
    (ROOT/'book/lecture-3/manifest.json').write_text(json.dumps({'title':LECTURE['title'],'source':LECTURE['url'],'video':LECTURE['videoUrl'],'captionSource':LECTURE['captionUrl'],'captionSha256':LECTURE['captionSha256'],'cueCount':count,'chapters':[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS]},indent=2))
    print(f'Built lecture-3-book.html: {len(page.encode()):,} bytes; 12 sections, 12 redraws, {count} verbatim cues.')


if __name__=='__main__':main()
