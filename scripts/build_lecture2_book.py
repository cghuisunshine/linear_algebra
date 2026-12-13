#!/usr/bin/env python3
"""Build Lecture 2's self-contained reading edition from verified source material."""
from html import escape
from pathlib import Path
import json
import re
from build_lecture1_book import matrix as mat, math, image_uri, stamp

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][1]
FIGURES=ROOT/'book/lecture-2/figures'
A=mat([[1,2,1],[3,8,1],[0,4,1]])
A1=mat([[1,2,1],[0,2,-2],[0,4,1]])
U=mat([[1,2,1],[0,2,-2],[0,0,5]])
E21=mat([[1,0,0],[-3,1,0],[0,0,1]])
E32=mat([[1,0,0],[0,1,0],[0,-2,1]])
EINV=mat([[1,0,0],[3,1,0],[0,0,1]])

CHAPTERS=[
dict(id='the-system',start=0,title='The system and the plan',deck='Solve Ax = b by elimination, then back substitution.',figure='01-system.svg',frame=1,frameTime=180,kind='Blackboard redraw',caption='The original system and coefficient matrix, checked against the board at 3:00.',notes='''
<p>Lecture 1 showed what a solution means geometrically. Lecture 2 develops a systematic way to find it. Strang’s example is</p>
<div class="equation plain-equation">x + 2y + z = 2<br>3x + 8y + z = 12<br>4y + z = 2.</div>
<p>The matrix notation is</p>'''+math(A+mat([['x'],['y'],['z']])+'<mo>=</mo>'+mat([[2],[12],[2]]),'[1,2,1;3,8,1;0,4,1] times [x;y;z] equals [2;12;2].')+'''
<p><em>Elimination</em> replaces equations by combinations that remove unknowns one at a time. The aim is an upper triangular system: first remove x from the lower equations, then remove y from the last equation.</p>
<p>Once that triangular system is available, <em>back substitution</em> solves the last equation first and works upward. The second part of the lecture writes the elimination steps themselves as matrix multiplications.</p>'''),
dict(id='first-pivot',start=194.82,title='Use the first pivot to remove x',deck='The multiplier is the entry to eliminate divided by the pivot.',figure='02-first-pivot.svg',frame=2,frameTime=325,kind='Blackboard redraw',caption='The first pivot is 1. Subtracting 3 times row 1 from row 2 produces the row (0, 2, −2). Board reference: 5:25.',notes='''
<p>The first pivot is the 1 in the top-left corner of A. The first row is the pivot row and stays unchanged. To remove the 3 below that pivot, subtract three copies of row 1 from row 2:</p>
<div class="equation plain-equation">R₂ ← R₂ − 3R₁.</div>
<p>The multiplier is 3/1 = 3. Work through the entire row, not just its first entry:</p>
<div class="equation plain-equation">3 − 3·1 = 0<br>8 − 3·2 = 2<br>1 − 3·1 = −2.</div>
<p>After this operation, the coefficient matrix is</p>'''+math(A1,'After the first step: [1,2,1;0,2,-2;0,4,1].')+'''
<p>The position (3, 1), meaning row 3 and column 1, is already zero. Its multiplier is therefore zero, and no change to row 3 is needed. The first column is now cleared below the pivot.</p>
<aside class="takeaway"><span>The row-operation convention</span><p>Strang subtracts the multiplier times the pivot row. This convention explains the negative signs in the elimination matrices introduced later.</p></aside>'''),
dict(id='upper-triangular',start=414.59000000000003,title='Use the second pivot to reach U',deck='A second elimination step reveals the third pivot.',figure='03-upper-triangular.svg',frame=5,frameTime=850,kind='Blackboard redraw',caption='The final corrected upper triangular matrix has diagonal pivots 1, 2, and 5. Board reference: 14:10.',notes='''
<p>The next pivot is the 2 in the updated second row. The entry beneath it is 4, so the next multiplier is 4/2 = 2. Use the <em>updated</em> row 2:</p>
<div class="equation plain-equation">R₃ ← R₃ − 2R₂.</div>
<p>The new last row is (0, 4, 1) − 2(0, 2, −2) = (0, 0, 5). In particular, the last entry is 1 − 2(−2) = 5. Thus elimination transforms A into</p>'''+math('<mi>U</mi><mo>=</mo>'+U,'U equals [1,2,1;0,2,-2;0,0,5].')+'''
<p>U is <em>upper triangular</em>: every entry below its diagonal is zero. Its pivots are 1, 2, and 5, all nonzero. This example therefore completes elimination without any row exchanges.</p>
<p>Strang briefly anticipates determinants: for this example, which required no row exchanges, the determinant is the product of the pivots, 1·2·5 = 10.</p>
<aside class="reading-note"><strong>Board correction retained in context.</strong> During the lecture Strang briefly copies −2 as −1 and then corrects it. The study equations and redraw use the corrected −2; the transcript retains the original spoken sequence.</aside>'''),
dict(id='zero-pivot-position',start=634.96,title='When a pivot position contains zero',deck='Distinguish a repairable row ordering from genuine singularity.',figure='04-zero-pivot.svg',frame=4,frameTime=745,kind='Reconstruction of the failure examples',caption='The two hypothetical changes Strang discusses at 10:34–14:28, worked through with the same elimination rules. The displayed altered states are reconstructed from that discussion.',notes='''
<p>A pivot used for elimination must be nonzero. A zero in the next pivot position does not automatically mean the whole system is hopeless: a nonzero entry lower in that column may be brought up by exchanging rows.</p>
<h3>A temporary difficulty</h3>
<p>Suppose the original 8 in row 2 were 6. Subtracting three copies of row 1 would then produce (0, 0, −2). There would be zero in the second pivot position, but the next row would still be (0, 4, 1). Exchange rows 2 and 3 and use the 4 as the next pivot.</p>
<h3>A singular case</h3>
<p>Instead, restore the original 8 and change the original bottom-right entry from 1 to −4. The last row would begin as (0, 4, −4). The final elimination step would give</p>
<div class="equation plain-equation">(0, 4, −4) − 2(0, 2, −2) = (0, 0, 0).</div>
<p>No third pivot remains, and there is no lower row available for an exchange. This altered square matrix is singular, or not invertible.</p>
<p>The important distinction is between a zero that a row exchange can repair and a genuine shortage of pivots. A singular matrix does not provide a unique solution for every right-hand side.</p>'''),
dict(id='back-substitution',start=874.38,title='Carry b along, then substitute backward',deck='The same row operations turn b into c.',figure='05-back-substitution.svg',frame=6,frameTime=1070,kind='Blackboard redraw',caption='The augmented calculation gives c = (2, 6, −10)ᵀ. The triangular equations and the back-substitution solution are reconstructed from the board at 17:50.',notes='''
<p>So far we have focused on the coefficient matrix. To solve the equations, the right-hand side must undergo exactly the same row operations. Appending b as an extra column gives the <em>augmented matrix</em>, written [A | b].</p>
<p>Initially b = (2, 12, 2)<sup>T</sup>. The first operation leaves the first and third entries fixed and changes the second to 12 − 3·2 = 6. The second operation changes the third to 2 − 2·6 = −10:</p>'''+math(mat([[2],[12],[2]])+'<mo>→</mo>'+mat([[2],[6],[2]])+'<mo>→</mo>'+mat([[2],[6],[-10]]),'The right-hand side changes from [2;12;2] to [2;6;2] to [2;6;-10].')+'''
<p>Call the final right-hand side c. The original system Ax = b has become Ux = c:</p>
<div class="equation plain-equation">x + 2y + z = 2<br>2y − 2z = 6<br>5z = −10.</div>
<p>Start at the bottom. The last equation gives z = −2. Substitute that into the second: 2y + 4 = 6, so y = 1. Finally substitute both values into the first: x + 2 − 2 = 2, so x = 2.</p>
<div class="answer">x = 2, &nbsp; y = 1, &nbsp; z = −2.</div>
<p>The order is reversed because the system is triangular. Checking the original three equations gives 2, 12, and 2 on their left-hand sides, exactly the original b.</p>'''),
dict(id='rows-and-columns',start=1148.78,title='Multiplication combines columns or rows',deck='The side of multiplication determines which vectors are combined.',figure='06-rows-and-columns.svg',frame=7,frameTime=1440,kind='Blackboard redraw',caption='The right-column weights (3, 4, 5) and left-row weights (1, 2, 7) come from Strang’s two multiplication examples at 20:42–24:24. Board reference: 24:00.',notes='''
<p>Strang now shifts from writing matrix entries to writing the operations as matrices. He first recalls the column interpretation from Lecture 1.</p>
<p>If a matrix A is multiplied on the right by the column (3, 4, 5)<sup>T</sup>, the result is a column vector: three times column 1 plus four times column 2 plus five times column 3.</p>
<p>The parallel row interpretation is equally important. Multiply A on the left by the row (1, 2, 7). The result is a row vector: one times row 1 plus two times row 2 plus seven times row 3.</p>
<div class="three-ideas"><div><span>RIGHT</span><h3>A times a column</h3><p>A linear combination of the columns of A.</p></div><div><span>LEFT</span><h3>A row times A</h3><p>A linear combination of the rows of A.</p></div><div><span>ELIMINATION</span><h3>Combine rows</h3><p>Place the operation matrix on the left.</p></div></div>
<p>This is the reason an elimination matrix multiplies A from the left: elimination changes rows by taking combinations of rows.</p>'''),
dict(id='elimination-matrices',start=1473.16,title='Build the elimination matrices',deck='Start with the identity and insert the negative multiplier.',figure='07-elimination-matrices.svg',frame=9,frameTime=1925,kind='Blackboard redraw',caption='E₂₁ and E₃₂ encode the two row operations. Their constructions appear at 24:33–32:07; the second matrix is visible in the reference frame at 32:05.',notes='''
<p>What matrix subtracts three times row 1 from row 2 while leaving the other rows unchanged? Its first row must be (1, 0, 0), so it selects row 1. Its third row must be (0, 0, 1), so it selects row 3. Its second row is (−3, 1, 0), giving −3 times row 1 plus row 2.</p>'''+math('<msub><mi>E</mi><mn>21</mn></msub><mo>=</mo>'+E21,'E21 equals [1,0,0;-3,1,0;0,0,1].')+'''
<p>This differs from the identity matrix only in position (2, 1), where −3 has been inserted. The subscript records the position being cleared. Multiplying on the left gives the first elimination step:</p>'''+math('<msub><mi>E</mi><mn>21</mn></msub><mi>A</mi><mo>=</mo>'+A1,'E21 A equals [1,2,1;0,2,-2;0,4,1].')+'''
<p>For the second step, keep rows 1 and 2 and replace row 3 by row 3 minus two copies of row 2. The required matrix is</p>'''+math('<msub><mi>E</mi><mn>32</mn></msub><mo>=</mo>'+E32,'E32 equals [1,0,0;0,1,0;0,-2,1].')+'''
<p>Again, the negative multiplier sits in the position being cleared, (3, 2). Applying E₃₂ to the updated matrix gives U.</p>
<h3>Check one product entry</h3>
<p>The (2, 3) entry of E₂₁A is the dot product of row 2 of E₂₁ and column 3 of A: (−3)·1 + 1·1 + 0·1 = −2. This agrees with the row-operation calculation.</p>'''),
dict(id='associativity',start=1941.51,title='Combine the steps without changing their order',deck='Associativity moves the parentheses; it does not reverse the factors.',figure='08-associativity.svg',frame=10,frameTime=2110,kind='Blackboard redraw with worked product',caption='The associative identity is written on the board at 33:00–35:40. The explicit matrix product below it is worked out here from the two matrices displayed in the lecture.',notes='''
<p>We start with A, apply E₂₁, and then apply E₃₂. The whole elimination process is</p>
<div class="equation plain-equation">E₃₂(E₂₁A) = U.</div>
<p>The associative law allows the parentheses to move:</p>
<div class="equation plain-equation">E₃₂(E₂₁A) = (E₃₂E₂₁)A = U.</div>
<p>The factors remain in the same order. We may either do two successive operations on A or first multiply the elimination matrices to obtain one matrix that does the whole job.</p>
<p>Working out the product of the matrices already on the board gives</p>'''+math('<msub><mi>E</mi><mn>32</mn></msub><msub><mi>E</mi><mn>21</mn></msub><mo>=</mo>'+mat([[1,0,0],[-3,1,0],[6,-2,1]]),'E32 E21 equals [1,0,0;-3,1,0;6,-2,1].')+'''
<p>The 6 in the lower-left corner records the interaction between the two operations. The product acts on A to give U, and on b to give c.</p>
<aside class="reading-note"><strong>Worked expansion.</strong> Strang gives the associative expression and discusses combining the steps. The numerical product shown here is an editorial expansion of those same matrices.</aside>
<p>Keep the order: the factor immediately next to A acts first. Moving parentheses is permitted; swapping matrix factors generally is not.</p>'''),
dict(id='permutation-matrices',start=2194.55,title='Exchange rows or columns with P',deck='Left multiplication changes rows; right multiplication changes columns.',figure='09-permutations.svg',frame=12,frameTime=2450,kind='Blackboard redraw',caption='The two-by-two permutation example at 37:19–41:07. The redraw writes out both resulting matrices explicitly.',notes='''
<p>A row exchange is also a matrix operation. To exchange two rows, perform that exchange on the identity matrix. In two dimensions, the resulting permutation matrix is</p>'''+math('<mi>P</mi><mo>=</mo>'+mat([[0,1],[1,0]]),'P equals [0,1;1,0].')+'''
<p>For a general matrix A with first row (a, b) and second row (c, d), PA has first row (c, d) and second row (a, b). The permutation matrix is on the <em>left</em> because it combines rows.</p>
<p>To exchange the columns instead, put P on the <em>right</em>. Then AP has first row (b, a) and second row (d, c). Its first column selects the old second column; its second selects the old first.</p>
<aside class="takeaway"><span>Which side?</span><p>Row operations multiply on the left. Column operations multiply on the right.</p></aside>
<p>This also shows why matrix multiplication is generally not commutative: PA and AP perform different operations and usually give different results. The associative law remains valid even though the commutative law fails.</p>'''),
dict(id='undoing-elimination',start=2526.69,title='Undo an elimination step with an inverse',deck='Add back the multiple that was subtracted.',figure='10-inverse.svg',frame=14,frameTime=2805,kind='Blackboard redraw',caption='The final inverse calculation, checked against the board at 46:45: the −3 in E₂₁ becomes +3 in its inverse, and the product is I.',notes='''
<p>In the final part of the lecture, Strang looks ahead to inverses. Rather than only asking how to go from A to U, ask how to undo an elimination step.</p>
<p>E₂₁ subtracted three times row 1 from row 2. Its inverse must add those three copies back. Rows 1 and 3 still stay fixed:</p>'''+math('<msubsup><mi>E</mi><mn>21</mn><mrow><mo>−</mo><mn>1</mn></mrow></msubsup><mo>=</mo>'+EINV,'The inverse of E21 is [1,0,0;3,1,0;0,0,1].')+'''
<p>For example, E₂₁ changed b = (2, 12, 2)<sup>T</sup> into (2, 6, 2)<sup>T</sup>. The inverse changes the second entry back to 3·2 + 6 = 12.</p>
<p>Applying an operation and then undoing it leaves everything unchanged. In matrix notation, that means</p>
<div class="equation plain-equation">E₂₁⁻¹E₂₁ = I.</div>
<p>The cancellation can be checked in the second row of the product: three times the first row of E₂₁ plus its second row gives (0, 1, 0), the second row of the identity.</p>
<p>The lecture stops after this first example of an inverse. The next lecture develops matrix multiplication and inverse matrices further.</p>'''),
]


def figure(chapter,number):
    uri=image_uri(FIGURES/chapter['figure'])
    reference=image_uri(ROOT/f'sources/lecture-2-frames/frame-{chapter["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {chapter['kind']}</span><a href="{uri}" download="{chapter['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(chapter['caption'],quote=True)}"><figcaption>{chapter['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(chapter['frameTime'])}</summary><img src="{reference}" alt="Original lecture board at {stamp(chapter['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. The figure redraws its mathematical content or the indicated spoken example.</p></details></figure>'''


def transcript(chapter,cues,end):
    groups=[];acc=[]
    for cue in cues:
        acc.append(cue)
        if sum(len(c['text'].split()) for c in acc)>=65 and re.search(r'[.!?]["\')\]]?\s*$',cue['text']):groups.append(acc);acc=[]
    if acc:groups.append(acc)
    body=''
    for group in groups:
        spans=' '.join(f'<span class="caption-cue" data-start="{c["start"]}">{escape(c["text"])}</span>' for c in group)
        body+=f'<div class="transcript-paragraph"><time>{stamp(group[0]["start"])}</time><p>{spans}</p></div>'
    return f'''<details class="original-transcript" id="transcript-{chapter['id']}"><summary><span>Strang’s original transcript</span><span class="transcript-range">{stamp(cues[0]['start'])}–{stamp(end)} · {len(cues)} cues</span></summary><div class="transcript-intro">Official MIT English captions. Wording retained; line breaks reflowed.</div><div class="transcript-body">{body}</div></details>'''


def main():
    sections=[];nav=[];count=0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    template=(ROOT/'web/lecture-2-book.html').read_text()
    page=template.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-2-book.html').write_text(page)
    (ROOT/'book/lecture-2/manifest.json').write_text(json.dumps({'title':LECTURE['title'],'source':LECTURE['url'],'video':LECTURE['videoUrl'],'captionSource':LECTURE['captionUrl'],'captionSha256':LECTURE['captionSha256'],'cueCount':count,'chapters':[{k:v for k,v in c.items() if k!='notes'} for c in CHAPTERS]},indent=2))
    print(f'Built lecture-2-book.html: {len(page.encode()):,} bytes; 10 sections, 10 redraws, {count} original cues.')


if __name__=='__main__':main()
