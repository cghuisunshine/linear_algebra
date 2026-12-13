#!/usr/bin/env python3
"""Build the illustrated Lecture 9 reading edition with every original cue."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri,stamp,math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT=Path(__file__).resolve().parents[1]
LECTURE=json.loads((ROOT/'course.json').read_text())['lectures'][8]
FIGURES=ROOT/'book/lecture-9/figures'
A=[[1,2,3,1],[1,1,2,1],[1,2,3,1]]
B=[[1,2],[1,2],[2,5]]
BAD=[[1,2,3],[1,2,3],[2,5,8]]
GOOD=[[1,2,5],[1,2,7],[2,5,-14]]
R=[[1,0,1,1],[0,1,1,0],[0,0,0,0]]
S1=[[-1],[-1],[1],[0]]
S2=[[-1],[0],[0],[1]]

def typed(label,values,alt):return math(label+'<mo>=</mo>'+mat(values),alt)

CHAPTERS=[
dict(id='more-columns-than-rows',start=0,title='More unknowns than equations force a nonzero nullspace',
 deck='A wide homogeneous system always has a free variable.',
 figure='01-wide-system.svg',frame=1,frameTime=245,kind='Blackboard fact with pivot count',
 caption='For an m × n matrix with n > m, at most m columns can have pivots. At least n − m variables are free, so Ax = 0 has a nonzero solution. Board reference: 4:05.',
 notes='''<p>This lecture gives precise meanings to four connected ideas: <em>linear independence</em>, <em>span</em>, <em>basis</em>, and <em>dimension</em>. Strang starts with a fact supplied by elimination.</p>
<p>Let A have m rows and n columns, with more unknowns than equations: n &gt; m. If its rank is r, there are at most m pivots, so</p>'''+eq('r ≤ m &lt; n, &nbsp; n − r ≥ n − m &gt; 0.')+'''
<p>There is at least one free variable. Give one free variable the value 1, set the other free variables to 0, and solve the pivot equations. This produces a special solution of Ax = 0 that is nonzero, because its chosen free coordinate is 1.</p>
<p>The homogeneous system is always consistent. Its zero solution is guaranteed, and the free variable guarantees additional solutions. This counting argument will explain why too many vectors in a space must be dependent.</p>
<aside class="takeaway"><span>The opening fact</span><p>More columns than rows guarantees a nonzero solution of Ax = 0. There are at least n − m free variables.</p></aside>'''),
dict(id='independence-definition',start=266.35,title='Independence means only the zero combination gives zero',
 deck='The coefficients must all vanish, not merely their sum.',
 figure='02-independence.svg',frame=2,frameTime=410,kind='Blackboard definition',
 caption='The definition tests whether c₁v₁ + ··· + cₙvₙ = 0 forces every cᵢ to be zero. A nonzero coefficient vector producing zero proves dependence. Board reference: 6:50.',
 notes='''<p>A list of vectors v₁, …, vₙ is <em>linearly independent</em> when the equation</p>'''+eq('c₁v₁ + c₂v₂ + ··· + cₙvₙ = 0')+'''
<p>has only the coefficient choice c₁ = ··· = cₙ = 0. This is the <em>zero combination</em>. It always gives the zero vector; independence says it is the only combination that does.</p>
<p>The vectors are <em>dependent</em> if some coefficient choice, with at least one coefficient nonzero, also produces the zero vector. Some coefficients may still be zero. “Nonzero combination” refers to the coefficient list, even though its resulting vector is zero.</p>
<p>A dependence relation can be rearranged to express one vector as a combination of the others: solve for any vector whose coefficient is nonzero. Such a vector adds no new direction to the span.</p>
<aside class="reading-note"><strong>Equivalent interpretation.</strong> Rearranging a nontrivial relation makes the lecture’s direct meaning of dependence explicit. Independence is a property of the listed vectors; a matrix provides a way to test its columns.</aside>'''),
dict(id='easy-dependent-lists',start=425.51,title='Multiples and the zero vector give immediate dependence',
 deck='One nontrivial zero combination is enough to settle the question.',
 figure='03-dependent-examples.svg',frame=3,frameTime=590,kind='Blackboard examples',
 caption='The lecture tests v₂ = 2v₁, then v₁ = (2, 1) with v₂ = (0, 0). Both lists have explicit nontrivial zero combinations. Board reference: 9:50.',
 notes='''<p>If v₂ = 2v₁, the two vectors are dependent. Their relation is</p>'''+eq('2v₁ − v₂ = 0.')+'''
<p>The coefficients (2, −1) are not both zero. Geometrically the two arrows lie along the same line, so the second adds no new direction.</p>
<p>Now take v₁ = (2, 1)ᵀ and v₂ = (0, 0)ᵀ. A relation is even easier:</p>'''+math('<mn>0</mn>'+mat([[2],[1]])+'<mo>+</mo><mn>6</mn>'+mat([[0],[0]])+'<mo>=</mo>'+mat([[0],[0]]),'Zero times [2;1] plus six times [0;0] equals [0;0].')+'''
<p>The first coefficient is zero, but the second is 6. This is a nontrivial relation, so the list is dependent.</p>
<p>Any list containing the zero vector is dependent: put coefficient 1 on that vector and 0 on every other vector. No information about the remaining vectors is needed.</p>'''),
dict(id='three-vectors-in-a-plane',start=600.23,title='Three vectors in the plane must be dependent',
 deck='Put the vectors into a two-by-three matrix and apply the opening fact.',
 figure='04-three-plane-vectors.svg',frame=4,frameTime=750,kind='Blackboard sketch with exact relation',
 caption='Strang assigns approximate coordinates v₁ = (2, 1), v₂ = (1, 2), and v₃ = (5/2, −1) to his sketch. The displayed relation is an exact check for those entries. Board reference: 12:30.',
 notes='''<p>Two nonparallel nonzero vectors in R² are independent. Adding a third vector creates dependence, regardless of how its arrow is drawn. Put the three vectors into the columns of a matrix:</p>'''+typed('<mi>P</mi>',[[2,1,'5/2'],[1,2,-1]],'P equals [2,1,5/2;1,2,-1].')+'''
<p>The coefficient equation Pc = 0 has two equations and three unknowns. The opening pivot-count argument guarantees a nonzero coefficient vector, so the columns are dependent.</p>
<p>For the coordinates Strang suggests, one exact relation is</p>'''+eq('−4v₁ + 3v₂ + 2v₃ = 0,<br>equivalently v₃ = 2v₁ − (3/2)v₂.')+'''
<p>Check the two components: −8 + 3 + 5 = 0 and −4 + 6 − 2 = 0. The relation identifies how the third arrow is built from the first two.</p>
<aside class="reading-note"><strong>Sketch versus calculation.</strong> The lecture chooses these coordinates informally from the drawing. The numerical relation is completed here; the general conclusion holds for any three vectors in R².</aside>'''),
dict(id='matrix-test-for-independence',start=799.85,title='Test column independence through the nullspace',
 deck='Independent columns mean every column is a pivot column.',
 figure='05-matrix-test.svg',frame=5,frameTime=1020,kind='Blackboard equivalences',
 caption='For A = [v₁ ··· vₙ], column independence is equivalent to N(A) = {0}, rank(A) = n, and no free variables. Board reference: 17:00.',
 notes='''<p>For vectors v₁, …, vₙ in Rᵐ, form A = [v₁ ··· vₙ]. Multiplying by a coefficient vector packages the linear combination:</p>'''+eq('Ac = c₁v₁ + ··· + cₙvₙ.')+'''
<p>The vectors are independent precisely when Ac = 0 has only c = 0. In the language developed in the last two lectures, the following statements are equivalent:</p>
<div class="three-ideas"><div><span>NULLSPACE</span><h3>N(A) = {0}</h3><p>No nonzero coefficient vector gives zero.</p></div><div><span>PIVOTS</span><h3>r = n</h3><p>Every column has a pivot.</p></div><div><span>VARIABLES</span><h3>No free variables</h3><p>The homogeneous solution has no freedom.</p></div></div>
<p>If r &lt; n, a free variable produces a nonzero special solution. Its entries are the coefficients of a dependence relation among A’s columns.</p>
<p>The nullspace always contains the zero vector. When the lecture asks whether there is “something in the null space,” the relevant test is whether there is anything <em>other than zero</em>.</p>
<p>Elimination preserves the solutions of Ac = 0. It therefore detects dependencies among the original columns, even though the row operations change the actual column vectors.</p>'''),
dict(id='spanning-a-space',start=1086.41,title='The span contains all linear combinations',
 deck='A spanning list reaches every vector in the specified space.',
 figure='06-span.svg',frame=6,frameTime=1265,kind='Blackboard definition with geometry',
 caption='The span of a list is its complete set of linear combinations, the smallest subspace containing the list. Matrix columns always span their column space. Board reference: 21:05.',
 notes='''<p>The <em>span</em> of v₁, …, vₖ is the set of all their linear combinations:</p>'''+eq('span{v₁, …, vₖ} = {c₁v₁ + ··· + cₖvₖ : c₁, …, cₖ ∈ R}.')+'''
<p>The vectors <em>span a space S</em> when this set equals S. Every vector of S must be obtainable. The target matters: a list may span a plane inside R³ without spanning all of R³.</p>
<p>The span is the smallest subspace containing the given vectors. Any subspace containing them must contain all their combinations. Conversely, the combinations themselves form a subspace: they contain zero and remain combinations after addition or scalar multiplication.</p>
<p>The columns of A always span C(A), by the definition of column space. They may be dependent or independent; spanning alone does not decide that question.</p>
<aside class="takeaway"><span>Two separate tests</span><p>Independence asks whether a nontrivial combination gives zero. Spanning asks whether all vectors in the target space can be reached.</p></aside>'''),
dict(id='basis-and-standard-example',start=1312.45,title='A basis is independent and spans the space',
 deck='The coordinate vectors give the standard basis for R³.',
 figure='07-standard-basis.svg',frame=7,frameTime=1565,kind='Blackboard definition and example',
 caption='The three coordinate vectors are independent and span R³. Their column matrix is I, whose nullspace is {0}. Board reference: 26:05.',
 notes='''<p>A <em>basis for a vector space S</em> is a list of vectors in S with two properties: the vectors are linearly independent, and they span S.</p>
<p>Spanning guarantees enough vectors to describe the whole space. Independence removes redundancy. The list is “just right” in both senses.</p>
<p>The standard example for R³ is</p>'''+math('<msub><mi>e</mi><mn>1</mn></msub><mo>=</mo>'+mat([[1],[0],[0]])+'<mo>,</mo><mspace width=".7em"/><msub><mi>e</mi><mn>2</mn></msub><mo>=</mo>'+mat([[0],[1],[0]])+'<mo>,</mo><mspace width=".7em"/><msub><mi>e</mi><mn>3</mn></msub><mo>=</mo>'+mat([[0],[0],[1]]),'The standard basis vectors are [1;0;0], [0;1;0], [0;0;1].')+'''
<p>A combination c₁e₁ + c₂e₂ + c₃e₃ is the vector (c₁, c₂, c₃)ᵀ. It equals zero only if all three coefficients vanish, and it reaches every vector in R³ by choosing its three components as coefficients.</p>
<p>Putting these vectors into columns gives I₃. The identity has three pivots and no nonzero nullspace vectors.</p>
<aside class="reading-note"><strong>Unique coordinates.</strong> A basis represents every vector in exactly one way. Spanning gives existence. If two coefficient lists represented the same vector, subtracting them would give a zero combination; independence forces their difference to be zero.</aside>'''),
dict(id='checking-a-proposed-basis',start=1601.98,title='Check a proposed basis instead of trusting its appearance',
 deck='For n vectors in Rⁿ, the column matrix must be invertible.',
 figure='08-basis-correction.svg',frame=8,frameTime=1730,kind='Checked correction of the board example',
 caption='The proposed third vector (3, 3, 8) is still in the plane spanned by (1, 1, 2) and (2, 2, 5). The lecture’s alternative (5, 7, −14) does complete a basis. Board reference: 28:50.',
 notes='''<p>Strang starts another example with u = (1, 1, 2)ᵀ and v = (2, 2, 5)ᵀ. They are independent: v is not twice u, because 5 is not 4. But two vectors do not span R³.</p>
<p>Adding (3, 3, 7)ᵀ does not help, because that vector is u + v. The lecture then proposes w = (3, 3, 8)ᵀ and suggests the three might be a basis.</p>
<aside class="reading-note"><strong>Correction to the proposed basis.</strong> The vector (3, 3, 8) is not u + v, but it is still a combination: w = −u + 2v. All three have equal first and second components, so they remain in the plane x = y. The original spoken claim and board entries are retained in the transcript and reference image; the study calculation corrects the claim.</aside>'''+typed('<mi>M</mi>',BAD,'The proposed matrix M equals [1,2,3;1,2,3;2,5,8].')+'''
<p>The first two rows coincide. Row reduction gives only two pivots, and the relation u − 2v + w = 0 proves dependence directly.</p>
<p>The lecture also mentions z = (5, 7, −14)ᵀ as another candidate. This one lies outside x = y and really does extend u and v to a basis:</p>'''+typed('<mi>G</mi>',GOOD,'A corrected basis matrix G equals [1,2,5;1,2,7;2,5,-14].')+'''
<p>Its reduced form is I₃. To see the third pivot directly, subtract row 1 from row 2 and twice row 1 from row 3. The lower rows become (0, 0, 2) and (0, 1, −24); swap them to see three nonzero pivots.</p>
<p>In general, n vectors form a basis for Rⁿ exactly when the n × n matrix with those columns is invertible. Merely being different vectors, or avoiding one particular sum, is not enough.</p>'''),
dict(id='a-basis-for-the-plane',start=1846.14,title='The same two vectors are a basis for their plane',
 deck='Always name the space whose basis is being requested.',
 figure='09-plane-basis.svg',frame=9,frameTime=1940,kind='Blackboard geometry with explicit plane equation',
 caption='The independent pair u = (1, 1, 2), v = (2, 2, 5) spans the plane x = y inside R³. Adding u + v preserves the span but destroys independence. Board reference: 32:20.',
 notes='''<p>The pair u, v fails to be a basis for R³, but it is a basis for the subspace it spans. Its combinations are</p>'''+eq('αu + βv = (α + 2β, α + 2β, 2α + 5β)ᵀ.')+'''
<p>These vectors have equal first and second components. Conversely, any (t, t, s)ᵀ is obtained by taking</p>'''+eq('β = s − 2t, &nbsp; α = 5t − 2s.')+'''
<p>Thus the span is exactly the plane S = {(t, t, s)ᵀ : t, s ∈ R}, or x = y. Since u and v are independent, they form a basis for S.</p>
<p>Adding u + v gives three vectors that still span S. They are no longer a basis, because the extra vector is redundant.</p>
<aside class="reading-note"><strong>Plane identified explicitly.</strong> The lecture describes the span as a plane. Its equation and the coefficient formulas above are editorial checks for the displayed entries. The drawing is a projection of that infinite plane.</aside>'''),
dict(id='dimension-is-the-basis-size',start=1956.52,title='Every basis has the same number of vectors',
 deck='That common number is the dimension of the space.',
 figure='10-dimension.svg',frame=10,frameTime=2220,kind='Blackboard theorem and definition',
 caption='For a finite-dimensional space, every basis has the same size. R³ has dimension 3, and the plane from the example has dimension 2. Board reference: 37:00.',
 notes='''<p>A space usually has many different bases. The standard coordinate vectors form one basis of R³, and the columns of any invertible three-by-three matrix form another.</p>
<p>The central theorem is that every basis for a given finite-dimensional space contains the same number of vectors. This common number is the <em>dimension</em>:</p>'''+eq('dim S = number of vectors in any basis for S.')+'''
<p>So dim R³ = 3 and dim Rⁿ = n. The plane x = y has dimension 2, even though its vectors each have three components.</p>
<p>Why cannot a second basis have more vectors? Suppose a basis has d vectors. Express k other vectors in its coordinates, making a d × k coefficient matrix. If k &gt; d, the opening wide-system fact gives a nontrivial zero combination of those coefficient columns, hence a dependence among the k vectors. An independent list therefore has at most d vectors. Applying this to two bases in both directions forces their sizes to agree.</p>
<aside class="reading-note"><strong>The theorem’s reason.</strong> The lecture states the equal-size theorem. The coordinate-matrix argument above supplies a short justification using its opening fact.</aside>
<p>In a space of dimension d, more than d vectors cannot be independent, and fewer than d cannot span the space. With exactly d vectors in S, independence or spanning alone is enough to establish a basis.</p>'''),
dict(id='column-space-example',start=2264.58,title='Choose the original pivot columns as a column-space basis',
 deck='Four spanning columns can reduce to a basis of two.',
 figure='11-column-basis.svg',frame=11,frameTime=2450,kind='Blackboard matrix and column relations',
 caption='The displayed matrix has a₃ = a₁ + a₂ and a₄ = a₁. Its first two columns are independent and span all four. Board reference: 40:50.',
 notes='''<p>Strang’s main matrix example is</p>'''+typed('<mi>A</mi>',A,'A equals [1,2,3,1;1,1,2,1;1,2,3,1].')+'''
<p>Its four columns span C(A), as matrix columns always do. They are dependent because</p>'''+eq('a₃ = a₁ + a₂, &nbsp; a₄ = a₁.')+'''
<p>For example, the first relation gives A(−1, −1, 1, 0)ᵀ = 0. A basis must remove this redundancy.</p>
<p>The natural choice is columns 1 and 2: a₁ = (1, 1, 1)ᵀ and a₂ = (2, 1, 2)ᵀ. They are not multiples, and columns 3 and 4 are combinations of them. Thus {a₁, a₂} is a basis for C(A).</p>
<p>As an explicit elimination check,</p>'''+typed('<mi>R</mi>',R,'The reduced form R equals [1,0,1,1;0,1,1,0;0,0,0,0].')+'''
<p>The pivot indices are 1 and 2. Select those columns from the <em>original A</em> when giving a basis for C(A). Row operations preserve the dependency coefficients, but can change the column space as a set.</p>
<aside class="reading-note"><strong>Reduced form added.</strong> The lecture identifies the pivot columns by inspection. The complete numerical R is included here to verify those indices and the dependence relations.</aside>'''),
dict(id='rank-is-column-dimension',start=2466.61,title='Rank is the dimension of the column space',
 deck='A matrix has a rank; a vector space has a dimension.',
 figure='12-rank-and-dimension.svg',frame=12,frameTime=2520,kind='Blackboard theorem',
 caption='The number of pivot columns is the number of vectors in the resulting column-space basis. Hence rank(A) = dim C(A) = 2 here. Board reference: 42:00.',
 notes='''<p>The pivot columns are independent, and the free columns are combinations of pivot columns. The original pivot columns therefore form a basis for the original column space.</p>
<p>There are r pivot columns, so the basis contains r vectors:</p>'''+eq('rank(A) = r = dim C(A).')+'''
<p>For this three-by-four example, rank(A) = 2 and dim C(A) = 2. All its columns have first and third components equal. Since the first two independent columns span a plane,</p>'''+eq('C(A) = {(t, s, t)ᵀ : t, s ∈ R}.')+'''
<p>This plane is x = z. It differs from the earlier plane x = y; the examples use different vector lists.</p>
<p>The matrix has three rows and four columns. Those describe its shape. Its column space is a two-dimensional subspace of R³. Strang emphasizes this language because it keeps the object and its associated space distinct.</p>'''),
dict(id='many-bases-for-one-space',start=2605.45,title='A column-space basis need not use the original columns',
 deck='Two independent vectors in this two-dimensional space are enough.',
 figure='13-alternative-bases.svg',frame=13,frameTime=2698,kind='Blackboard alternatives with coordinate check',
 caption='Columns (1, 3), (2, 3), or (2, 4) also give bases. The lecture then selects (2, 2, 2) and the sum of all four columns, (7, 5, 7). Board reference: 44:58.',
 notes='''<p>The pivot columns give a convenient basis, but many others work. For the displayed A, the pairs {a₁, a₃}, {a₂, a₃}, and {a₂, a₄} are also independent and span C(A).</p>
<p>A basis can even use vectors that are not columns of A. The lecture proposes</p>'''+math('<mi>p</mi><mo>=</mo>'+mat([[2],[2],[2]])+'<mo>,</mo><mspace width="1em"/><mi>q</mi><mo>=</mo>'+mat([[7],[5],[7]]),'An alternative basis is p=[2;2;2], q=[7;5;7].')+'''
<p>Both lie in C(A): p = 2a₁, while q is the sum of all four columns, so q = 3a₁ + 2a₂. They are independent; q is not a multiple of p.</p>
<p>Because C(A) has dimension 2, these two independent vectors in C(A) automatically form a basis. Their coordinates relative to {a₁, a₂} make the reversible change explicit:</p>'''+eq('p = 2a₁, &nbsp; q = 3a₁ + 2a₂,<br>a₁ = p/2, &nbsp; a₂ = q/2 − 3p/4.')+'''
<p>The membership condition matters. Two arbitrary independent vectors in R³ need not be a basis for this particular plane. The dimension shortcut applies to two vectors already in C(A).</p>
<aside class="reading-note"><strong>Final choice and coordinate check.</strong> The lecture briefly considers (6, 4, 6), then chooses (7, 5, 7). The inverse coefficient formulas here verify that the final pair spans the same space.</aside>'''),
dict(id='nullspace-basis-and-dimension',start=2769.47,title='Special solutions form a nullspace basis',
 deck='The number of free variables is the nullspace dimension.',
 figure='14-nullspace-basis.svg',frame=14,frameTime=2990,kind='Blackboard conclusion with complete parameterization',
 caption='The two special solutions (−1, −1, 1, 0) and (−1, 0, 0, 1) form a basis for N(A). Its dimension is n − r = 4 − 2 = 2. Board reference: 49:50.',
 notes='''<p>The column relations already gave one nullspace vector. The duplicate fourth column gives another. With the free coordinates x₃ and x₄ chosen as (1, 0) and (0, 1), the special solutions are</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat(S1)+'<mo>,</mo><mspace width="1em"/><msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat(S2),'The nullspace basis is s1=[-1;-1;1;0], s2=[-1;0;0;1].')+'''
<p>Both satisfy As = 0. They are independent because their free-coordinate pairs are (1, 0) and (0, 1): a zero combination must give coefficient zero on each.</p>
<p>They also span the entire nullspace. The reduced equations are x₁ + x₃ + x₄ = 0 and x₂ + x₃ = 0. Letting x₃ = c and x₄ = d gives every homogeneous solution:</p>'''+eq('x = (−c − d, −c, c, d)ᵀ = cs₁ + ds₂.')+'''
<p>Thus {s₁, s₂} is a basis for N(A), and dim N(A) = 2. These vectors live in R⁴, while the column-space basis vectors live in R³. The two spaces happen to have the same dimension in this example.</p>
<p>For a general m × n matrix of rank r, each of the n − r free variables supplies one independent special solution. Their combinations give every homogeneous solution, so</p>'''+eq('dim C(A) = r, &nbsp; dim N(A) = n − r,<br>dim C(A) + dim N(A) = n.')+'''
<aside class="takeaway"><span>Four words, one computation</span><p>Elimination identifies the pivot columns and free variables. They provide bases for the column space and nullspace, whose sizes give their dimensions.</p></aside>
<aside class="reading-note"><strong>Spanning made explicit.</strong> The lecture states that the two special solutions are a nullspace basis. The full parameterization above verifies that they span every solution.</aside>'''),
]


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-9-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Figures recreate its definitions, matrix calculations, and arguments. Completed calculations, schematic geometry, and the correction to the proposed basis are identified in the study text.</p></details></figure>'''


def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end]
        count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-9-book.html').read_text()
    page=page.replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-9-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-9/manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Built lecture-9-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')


if __name__=='__main__':main()
