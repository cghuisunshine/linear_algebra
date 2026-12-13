#!/usr/bin/env python3
"""Build Lecture 33's left-inverse, right-inverse, and pseudoinverse reading edition."""
from pathlib import Path
from html import escape
from fractions import Fraction as F
import json
from build_lecture1_book import image_uri,stamp
from build_lecture2_book import transcript
from build_lecture4_book import eq
from build_lecture27_book import typed,note

ROOT=Path(__file__).resolve().parents[1]
LECTURE=next(x for x in json.loads((ROOT/'course.json').read_text())['lectures'] if x['id']=='33')
FIGURES=ROOT/'book/lecture-33/figures'
TALL=[[1,0],[0,1],[1,1]]
LEFT=[[F(2,3),F(-1,3),F(1,3)],[F(-1,3),F(2,3),F(1,3)]]
WIDE=[[1,0,1],[0,1,1]]
RIGHT=[[F(2,3),F(-1,3)],[F(-1,3),F(2,3)],[F(1,3),F(1,3)]]
PROJECTOR=[[F(2,3),F(-1,3),F(1,3)],[F(-1,3),F(2,3),F(1,3)],[F(1,3),F(1,3),F(2,3)]]
RANK_ONE=[[1,1,0],[2,2,0],[0,0,0]]
PINV=[[F(1,10),F(1,5),0],[F(1,10),F(1,5),0],[0,0,0]]
SIGMA=[[4,0,0,0],[0,2,0,0],[0,0,0,0]]
SIGMA_PLUS=[[F(1,4),0,0],[0,F(1,2),0],[0,0,0],[0,0,0]]
CHAPTERS=[]
def matrix(label,rows):return typed('<mi>'+label+'</mi>',rows,label+' = '+str(rows))
def add(id,start,title,deck,figure,frameTime,caption,notes):
    CHAPTERS.append(dict(id=id,start=start,title=title,deck=deck,figure=figure,frame=len(CHAPTERS)+1,frameTime=frameTime,kind='Lecture mathematics · study reconstruction',caption=caption+' Reference: '+stamp(frameTime)+'.',notes=notes))

add('four-rank-cases-and-two-sided-inverses',0,
 'A two-sided inverse requires r=m=n',
 'The four subspaces explain what an inverse can and cannot recover.',
 '01-rank-cases.svg',228,
 'For A of size m×n and rank r, a two-sided inverse exists exactly when r=m=n. Left inverses require r=n, right inverses require r=m, and every matrix has a Moore–Penrose pseudoinverse',
 eq('A⁻¹A=Iₙ, &nbsp; AA⁻¹=Iₘ<br>⇔ m=n=r.')+'''
<p>A two-sided inverse recovers every input and reaches every output. That requires both nullspaces to contain only zero: there are no lost input directions and no missing output directions.</p>
<p>The lecture organizes the possibilities by comparing rank r with the number of columns n and rows m. Full column rank allows a left inverse; full row rank allows a right inverse. Both occur together only for an invertible square matrix.</p>
<p>The pseudoinverse will extend these ideas to every rank, reversing the map between its row and column spaces and handling the remaining directions by orthogonal projection.</p>'''+note('<strong>Historical exam scope.</strong> The comments about the original final exam belong to the recorded course. This reading edition includes the pseudoinverse as part of the mathematical development; the transcript preserves the lecturer’s original exam guidance. All spaces and transposes here are real.'))
add('full-column-rank-and-uniqueness',235.86,
 'Full column rank means an exact solution, if it exists, is unique',
 'There is no nonzero input null direction to add to a solution.',
 '02-full-column-rank.svg',480,
 'If rank A=n, then N(A)={0}, C(Aᵀ)=Rⁿ, and Ax=b has at most one solution. A tall full-column-rank matrix may fail to reach b outside its column space',
 eq('rank A=n ⇒ N(A)={0},<br>Ax₁=Ax₂ ⇒ A(x₁−x₂)=0 ⇒ x₁=x₂.')+'''
<p>Independent columns make A injective. No two different inputs can have the same output. The row space fills Rⁿ because its dimension is n.</p>
<p>When m&gt;n, the column space is an n-dimensional subspace of Rᵐ. Some right-hand sides lie outside it, so the exact equation may have no solution. For b inside the column space there is exactly one.</p>
<p>The full-column-rank condition includes the square invertible case. The genuinely one-sided situation has m&gt;n.</p>'''+note('<strong>Consistency clarified.</strong> A zero row in elimination produces a consistent equation 0=0 only when the corresponding transformed right-hand side is zero. Otherwise it produces an inconsistent equation such as 0=1. Independence of the columns guarantees uniqueness when a solution exists, not existence for every b.'))
add('the-canonical-left-inverse',483.38,
 'The standard left inverse is L=(AᵀA)⁻¹Aᵀ',
 'Full column rank makes the Gram matrix invertible.',
 '03-left-inverse-example.svg',618,
 'For full column rank, LA=Iₙ. The added example T=[1 0;0 1;1 1] has L=⅓[2 −1 1;−1 2 1], and direct multiplication gives LT=I₂',
 eq('xᵀAᵀAx=‖Ax‖²>0 &nbsp; (x≠0),<br>L=(AᵀA)⁻¹Aᵀ,<br>LA=(AᵀA)⁻¹(AᵀA)=Iₙ.')+matrix('T',TALL)+matrix('L',LEFT)+'''
<p>The dimensions are L:n×m and A:m×n, so LA is n×n. Associativity groups AᵀA next to its inverse, proving the identity immediately.</p>
<p>For b in the column space, Lb is the exact solution. For any b, Lb is the unique least-squares solution when A has full column rank.</p>'''+note('<strong>Numerical example supplied.</strong> The lecture develops the general formula rather than this particular matrix. Here TᵀT=[2 1;1 2] has determinant 3. This L is the canonical least-squares left inverse and equals T⁺. Other left inverses may exist in the strict tall case.'))
add('why-a-strictly-rectangular-matrix-has-no-two-sided-inverse',630.53,
 'Reversing the multiplication cannot produce both identities',
 'Rank prevents a strict rectangle from being invertible in both directions.',
 '04-rectangular-obstruction.svg',720,
 'For full column rank with m>n, LA=Iₙ but rank(AL)≤n&lt;m, so AL≠Iₘ. More generally a two-sided inverse would require both n≤m and m≤n',
 eq('m>n, &nbsp; LA=Iₙ,<br>rank(AL)≤n&lt;m ⇒ AL≠Iₘ.')+'''
<p>A tall full-column-rank matrix has no input nullspace, but its transpose has an (m−n)-dimensional nullspace. There are output directions that A cannot reach.</p>
<p>A wide full-row-rank matrix has the opposite obstruction: every output is reachable, but some nonzero inputs are annihilated. A two-sided inverse cannot reconstruct information that has been lost.</p>
<p>The sizes of the two identities matter. The n×n input identity and m×m output identity act on different spaces when m≠n.</p>''')
add('full-row-rank-and-many-solutions',729.38,
 'Full row rank means every right-hand side is reachable',
 'For a strict wide matrix, there are n−m free variables.',
 '05-full-row-rank.svg',872,
 'If rank A=m, then C(A)=Rᵐ and N(Aᵀ)={0}. For m<n, every Ax=b has infinitely many solutions forming a translate of the (n−m)-dimensional nullspace',
 eq('rank A=m ⇒ C(A)=Rᵐ,<br>dim N(A)=n−m,<br>Ax=b ⇒ all solutions are x=xₚ+z, &nbsp; z∈N(A).')+'''
<p>Independent rows give a pivot in every row, so no inconsistent zero-row equation can appear. Every output b has at least one input that reaches it.</p>
<p>When n&gt;m, there are free variables and a nontrivial input nullspace. Adding a null vector preserves the same output, producing infinitely many solutions over R.</p>'''+note('<strong>Square exception.</strong> Full row rank by itself also includes m=n. In that square case there are no free variables and each right-hand side has a unique solution. The infinite-solution conclusion concerns the strict wide case n&gt;m.'))
add('the-canonical-right-inverse',878.24,
 'The standard right inverse is R=Aᵀ(AAᵀ)⁻¹',
 'The transpose case reverses the order of the factors.',
 '06-right-inverse-example.svg',972,
 'For full row rank, AR=Iₘ. The added wide example W=[1 0 1;0 1 1] has R=⅓[2 −1;−1 2;1 1], and WR=I₂',
 eq('R=Aᵀ(AAᵀ)⁻¹,<br>AR=(AAᵀ)(AAᵀ)⁻¹=Iₘ.')+matrix('W',WIDE)+matrix('R',RIGHT)+'''
<p>The matrix AAᵀ is m×m and positive definite when the rows of A are independent. Its inverse exists, and R has the required n×m shape.</p>
<p>For any b, Rb is an exact solution. It lies in the row space, and among all exact solutions it has minimum Euclidean norm. The row-space interpretation will explain this choice later.</p>'''+note('<strong>Numerical example supplied.</strong> W is the transpose of the preceding tall example and R=Lᵀ. This is the canonical right inverse and equals W⁺. In the strict wide case, other right inverses can add nullspace components to the solutions they choose.'))
add('the-four-subspace-dimensions',980.96,
 'The two nullspaces identify which inverse conditions fail',
 'Rank r controls both useful subspaces and both missing parts.',
 '07-four-subspace-dimensions.svg',1048,
 'For any real m×n matrix of rank r, row and column spaces have dimension r; N(A) has dimension n−r and N(Aᵀ) has dimension m−r',
 '''<div class="table-scroll"><table class="case-table"><thead><tr><th>Subspace</th><th>Ambient space</th><th>Dimension</th></tr></thead><tbody><tr><td>Row space C(Aᵀ)</td><td>Rⁿ</td><td>r</td></tr><tr><td>Nullspace N(A)</td><td>Rⁿ</td><td>n−r</td></tr><tr><td>Column space C(A)</td><td>Rᵐ</td><td>r</td></tr><tr><td>Left nullspace N(Aᵀ)</td><td>Rᵐ</td><td>m−r</td></tr></tbody></table></div>'''+eq('Rⁿ=C(Aᵀ)⊕N(A),<br>Rᵐ=C(A)⊕N(Aᵀ).')+'''
<p>The sums are orthogonal direct sums. Every input splits uniquely into a row-space part and a nullspace part. Every output-space vector splits uniquely into a column-space part and a left-nullspace part.</p>
<p>If r&lt;min(m,n), both nullspaces are nontrivial. No left inverse or right inverse can exist, but the restricted map between the two r-dimensional useful spaces can still be reversed.</p>''')
add('reverse-the-left-inverse-to-get-a-projector',1058.94,
 'AL projects onto the column space',
 'The canonical left inverse gives the familiar least-squares projector.',
 '08-column-space-projector.svg',1130,
 'With L=(AᵀA)⁻¹Aᵀ, Pcol=AL=A(AᵀA)⁻¹Aᵀ is the orthogonal projector onto C(A). For the tall example, Pcol=⅓[2 −1 1;−1 2 1;1 1 2]',
 eq('LA=Iₙ,<br>Pcol=AL=A(AᵀA)⁻¹Aᵀ,<br>Pcol²=Pcol, &nbsp; Pcolᵀ=Pcol.')+matrix('Pcol',PROJECTOR)+'''
<p>On a vector Ax in the column space, AL(Ax)=Ax. On a vector in N(Aᵀ), the Aᵀ factor produces zero. The projector therefore keeps the column-space component and removes the perpendicular component.</p>
<p>For the tall example, the column space is the plane z=x+y. Its perpendicular line is span{(−1,−1,1)ᵀ}; the displayed matrix equals I−hhᵀ/3 for h=(−1,−1,1)ᵀ.</p>'''+note('<strong>Canonical matters.</strong> For any left inverse L̃, A L̃ is idempotent with range C(A), but it need not be symmetric. The particular least-squares inverse used here makes this an orthogonal projection. Other left inverses may give oblique projections.'))
add('reverse-the-right-inverse-to-get-a-projector',1174.19,
 'RA projects onto the row space',
 'The analogous identity acts on the input space.',
 '09-row-space-projector.svg',1238,
 'For the canonical right inverse R=Aᵀ(AAᵀ)⁻¹, Prow=RA is the orthogonal projector onto C(Aᵀ). In the wide example it is the same numerical 3×3 matrix as the tall example’s column projector',
 eq('AR=Iₘ,<br>Prow=RA=Aᵀ(AAᵀ)⁻¹A,<br>Prow²=Prow, &nbsp; Prowᵀ=Prow.')+'''
<p>The order determines the space. AR is the m×m identity on outputs for full row rank, while RA is an n×n projector on inputs. It keeps the component that can be recovered uniquely and removes N(A).</p>
<p>For W=[1 0 1;0 1 1], the row space is span{(1,0,1)ᵀ,(0,1,1)ᵀ}. Its perpendicular nullspace is span{(−1,−1,1)ᵀ}. Thus RW is the displayed projector from the preceding section.</p>'''+note('<strong>Order and labels clarified.</strong> The source’s brief closing reference to the column space belongs to the earlier AL product; the RA product acts on the row space. An arbitrary right inverse R̃ again gives an idempotent R̃A that may be oblique. Orthogonality here follows from the canonical formula.'))
add('the-useful-restriction-is-invertible',1338.16,
 'A is a bijection from its row space onto its column space',
 'Discard the input null component before asking for an inverse.',
 '10-restricted-bijection.svg',1502,
 'For any rank-r A, the restriction A:C(Aᵀ)→C(A) is a bijection between r-dimensional spaces. The input nullspace component is annihilated and does not affect the output',
 eq('x=xrow+xnull,<br>xrow∈C(Aᵀ), &nbsp; xnull∈N(A),<br>Ax=Axrow.')+'''
<p>Every vector in the column space has a preimage. If b=Az for some z, split z into row-space and nullspace parts. Then b=A zrow, so it also has a preimage lying in the row space.</p>
<p>The row-space preimage is unique: the next proof shows that two different row-space vectors cannot have the same image. Together these facts make the restricted map invertible.</p>
<p>This does not assert that the original m×n matrix has a two-sided inverse on its entire domain and codomain. It describes the invertible operation between its useful subspaces.</p>'''+note('<strong>Onto argument supplied.</strong> Equal dimensions alone would not prove bijectivity. The decomposition above proves surjectivity onto C(A), and the orthogonal-complement argument below proves injectivity.'))
add('extend-the-restricted-inverse-by-zero',1509.34,
 'A⁺ reverses the column-space part and kills the left-nullspace part',
 'This defines a linear map from all of Rᵐ back to Rⁿ.',
 '11-pseudoinverse-action.svg',1655,
 'The Moore–Penrose pseudoinverse A⁺ maps each b in C(A) to its unique preimage in C(Aᵀ), and maps every b in N(Aᵀ) to zero',
 eq('b=bcol+bleft,<br>bcol∈C(A), &nbsp; bleft∈N(Aᵀ),<br>A⁺b=(A restricted to C(Aᵀ))⁻¹bcol.')+'''
<p>On the column space, A⁺ is the inverse just described. The remaining output-space directions are orthogonal to every attainable output, so the canonical extension maps them to zero.</p>
<p>Thus A⁺b always lies in the row space. The two identities are A⁺Ax=x for x in the row space and AA⁺b=b for b in the column space.</p>'''+eq('range A⁺=C(Aᵀ), &nbsp; N(A⁺)=N(Aᵀ).')+note('<strong>Canonical extension.</strong> Inverting only the restricted map does not specify what to do on the left nullspace. Sending that orthogonal complement to zero completes the definition and uniquely selects the Moore–Penrose pseudoinverse. The plus sign is notation, not addition of a second matrix.'))
add('the-row-space-injectivity-proof',1664.96,
 'A difference in both the row space and nullspace must be zero',
 'Orthogonal complements intersect only at the origin.',
 '12-injectivity-proof.svg',1845,
 'If x,y∈C(Aᵀ) and Ax=Ay, then x−y lies in both C(Aᵀ) and N(A). Since those are orthogonal complements, x−y=0 and x=y',
 eq('x,y∈C(Aᵀ), &nbsp; Ax=Ay<br>⇒ A(x−y)=0<br>⇒ x−y∈N(A)∩C(Aᵀ)={0}<br>⇒ x=y.')+'''
<p>The difference stays in the row space because a subspace is closed under subtraction. The assumed equality of outputs puts that same difference in the nullspace.</p>
<p>A vector in two orthogonal complementary subspaces is orthogonal to itself. Its squared length is therefore zero, so the vector must be zero.</p>
<p>Equivalently, distinct row-space inputs have distinct column-space outputs. Along with surjectivity, this proves that the restricted inverse is well-defined.</p>'''+note('<strong>Quantifier clarified.</strong> The recording first states the idea without explicitly saying that the input vectors are different, and then supplies that qualifier. The correct injectivity statement is Ax=Ay implies x=y when both inputs lie in the row space.'))
add('minimum-norm-least-squares',1862.07,
 'A⁺b is the unique least-squares solution of minimum length',
 'Rank deficiency removes uniqueness, not the existence of least-squares minimizers.',
 '13-minimum-norm-example.svg',1955,
 'For A=[1 1 0;2 2 0;0 0 0], A⁺=⅒[1 2 0;1 2 0;0 0 0]. With b=(3,1,4)ᵀ, x⁺=(1/2,1/2,0)ᵀ and Ax⁺=(1,2,0)ᵀ, the projection of b onto C(A)',
 eq('x⁺=A⁺b,<br>Ax⁺=Proj C(A) b,<br>all least-squares minimizers: x=x⁺+z, &nbsp; z∈N(A),<br>‖x⁺+z‖²=‖x⁺‖²+‖z‖².')+'''
<p>The best fitted output is the orthogonal projection of b onto the column space. Its unique row-space preimage is x⁺. Other minimizers differ by nullspace vectors, which are perpendicular to x⁺ and can only increase its squared length.</p>'''+matrix('A',RANK_ONE)+matrix('A⁺',PINV)+eq('b=(3,1,4)ᵀ,<br>x⁺=(1/2,1/2,0)ᵀ,<br>Ax⁺=(1,2,0)ᵀ,<br>b−Ax⁺=(2,−1,4)ᵀ, &nbsp; ‖b−Ax⁺‖²=21.')+'''
<p>Here all minimizing inputs have the form (1/2+t,1/2−t,s)ᵀ, with squared norm 1/2+2t²+s². The shortest one has t=s=0.</p>'''+note('<strong>Completed example and rank qualification.</strong> The numerical matrices and minimum-norm calculation are additions. A singular AᵀA prevents the inverse formula (AᵀA)⁻¹Aᵀ, but the least-squares problem still has minimizers. Dependent columns cause this singularity; merely repeating a measurement row does not necessarily destroy full column rank.'))
add('the-svd-isolates-the-invertible-part',1966.34,
 'The SVD puts the useful directions in a diagonal block',
 'Only the r positive singular values need to be reversed.',
 '14-rectangular-sigma.svg',2065,
 'The full SVD A=UΣVᵀ has U of size m×m, V of size n×n, and Σ of size m×n. Its r positive diagonal entries correspond to the row-to-column-space bijection',
 eq('A=UΣVᵀ,<br>Avᵢ=σᵢuᵢ &nbsp; (1≤i≤r),<br>Avⱼ=0 &nbsp; (r&lt;j≤n).')+'''
<p>The first r columns of V span the row space. Their images are positive multiples of the first r columns of U, which span the column space. The remaining columns supply the nullspaces.</p>
<p>Orthogonal changes of coordinates introduce no inversion difficulty. All the lost directions appear as zeros in the rectangular diagonal matrix.</p>'''+matrix('Σexample',SIGMA)+note('<strong>Rectangular example supplied.</strong> This 3×4 matrix has rank 2, right nullity 2, and left nullity 1. The lecture uses a general m×n diagonal diagram rather than these particular singular values 4 and 2.'))
add('reciprocate-positive-singular-values',2071.70,
 'Σ⁺ reverses the shape and reciprocates the positive diagonal entries',
 'Leave the zero directions at zero.',
 '15-sigma-pseudoinverse.svg',2180,
 'If Σ is m×n with r positive singular values, Σ⁺ is n×m with entries 1/σ₁,…,1/σᵣ in the corresponding diagonal positions and zero elsewhere',
 eq('Σ: m×n, &nbsp; Σ⁺: n×m,<br>(Σ⁺)ᵢᵢ=1/σᵢ &nbsp; (1≤i≤r),<br>all remaining entries of Σ⁺ are zero.')+matrix('Σexample⁺',SIGMA_PLUS)+'''
<p>Each positive diagonal entry gives a reversible scalar multiplication. The pseudoinverse undoes that multiplication. A zero cannot be inverted, so the canonical inverse sends its corresponding direction to zero.</p>
<p>For the 3×4 example, Σ⁺ has four rows and three columns. The positive entries become 1/4 and 1/2, and the other entries stay zero.</p>'''+note('<strong>No division by zero.</strong> This is a definition on the nonzero singular directions, not a convention that assigns a reciprocal to zero. Very small positive singular values produce large reciprocal stretches; discarding such values instead would define a different, truncated operator.'))
add('the-two-products-are-orthogonal-projectors',2185.78,
 'AA⁺ and A⁺A project onto different spaces',
 'The product on outputs is m×m; the product on inputs is n×n.',
 '16-two-pseudoinverse-projectors.svg',2247,
 'AA⁺=UᵣUᵣᵀ is the m×m orthogonal projector onto C(A). A⁺A=VᵣVᵣᵀ is the n×n orthogonal projector onto C(Aᵀ)',
 eq('ΣΣ⁺=diag(Iᵣ,0) &nbsp; in Rᵐ,<br>Σ⁺Σ=diag(Iᵣ,0) &nbsp; in Rⁿ,<br>AA⁺=UᵣUᵣᵀ,<br>A⁺A=VᵣVᵣᵀ.')+'''
<p>Both diagonal products have r ones and then zeros, but their sizes can differ. They become the column-space and row-space projectors after the orthogonal changes of coordinates.</p>
<p>Thus A⁺Ax recovers the row-space part of any input x, while AA⁺b recovers the column-space part of any output-space vector b. These are full identities only when the corresponding space fills its ambient space.</p>'''+note('<strong>Dimension corrections.</strong> The recording briefly interchanges m and n while multiplying the rectangular factors. ΣΣ⁺ and AA⁺ are m×m; Σ⁺Σ and A⁺A are n×n. Their nullspaces are N(Aᵀ) and N(A), respectively.'))
add('assemble-the-moore-penrose-pseudoinverse',2277.80,
 'The full formula is A⁺=VΣ⁺Uᵀ',
 'Transpose the orthogonal factors, reverse their order, and use the diagonal pseudoinverse.',
 '17-full-pseudoinverse.svg',2318,
 'For any real A=UΣVᵀ, its Moore–Penrose pseudoinverse is A⁺=VΣ⁺Uᵀ. It equals the ordinary inverse in the square full-rank case and the canonical left or right inverse in the respective full-rank rectangular cases',
 eq('A⁺=VΣ⁺Uᵀ,<br>AA⁺A=A, &nbsp; A⁺AA⁺=A⁺,<br>(AA⁺)ᵀ=AA⁺, &nbsp; (A⁺A)ᵀ=A⁺A.')+'''
<p>The four displayed Moore–Penrose identities characterize a unique matrix. They express reconstruction on the useful subspaces and orthogonality of the two projector products.</p>
<p>If A is invertible, Σ⁺=Σ⁻¹ and the formula reduces to A⁻¹. For full column rank it equals (AᵀA)⁻¹Aᵀ; for full row rank it equals Aᵀ(AAᵀ)⁻¹. If A is the zero m×n matrix, its pseudoinverse is the zero n×m matrix.</p>'''+eq('Rank one: A=uvᵀ with u,v≠0<br>⇒ A⁺=vuᵀ/(‖u‖²‖v‖²).')+'''
<p>For the singular numerical example, u=(1,2,0)ᵀ and v=(1,1,0)ᵀ have squared lengths 5 and 2. The rank-one formula gives the factor 1/10 in A⁺ directly.</p>'''+note('<strong>Characterization supplied.</strong> The lecture constructs A⁺ from its subspace action and SVD. The four identities, rank-one formula, and explicit minimum-norm result make the construction precise. “Minimum” here refers to the Euclidean norm of A⁺b among least-squares minimizers; no entry-by-entry ordering of matrices is intended.')+'''
<aside class="takeaway"><span>Invert what can be recovered</span><p>A maps the row space bijectively to the column space. The pseudoinverse reverses that map, discards the perpendicular output component, and selects the shortest least-squares input.</p></aside>''')


def figure(ch,number):
    uri=image_uri(FIGURES/ch['figure'])
    ref=image_uri(ROOT/f'sources/lecture-33-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'],quote=True)}"><figcaption>{escape(ch['caption'])}</figcaption><details class="source-reference"><summary>Compare with the original lecture · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from MIT OpenCourseWare. The rank cases, one-sided inverse formulas, subspace proof, and SVD construction follow the lecture. Numerical examples, explicit projectors, minimum-norm least-squares calculations, and the Moore–Penrose identities are editorial additions identified in the text.</p></details></figure>'''

def main():
    nav,sections,count=[],[],0
    for i,ch in enumerate(CHAPTERS):
        end=CHAPTERS[i+1]['start'] if i+1<len(CHAPTERS) else LECTURE['duration']+.001
        cues=[c for c in LECTURE['cues'] if ch['start']<=c['start']<end];count+=len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{escape(ch["title"])}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{escape(ch['title'])}</h2><p class="deck">{escape(ch['deck'])}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch,i+1)}{transcript(ch,cues,end)}</section>''')
    assert count==len(LECTURE['cues'])
    page=(ROOT/'web/lecture-33-book.html').read_text().replace('__CHAPTER_NAV__','\n'.join(nav)).replace('__BOOK_CHAPTERS__','\n'.join(sections)).replace('__CAPTION_HASH__',LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-33-book.html').write_text(page)
    manifest=dict(title=LECTURE['title'],source=LECTURE['url'],video=LECTURE['videoUrl'],captionSource=LECTURE['captionUrl'],captionSha256=LECTURE['captionSha256'],cueCount=count,chapters=[{k:v for k,v in ch.items() if k!='notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-33/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'Built lecture-33-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')
if __name__=='__main__':main()
