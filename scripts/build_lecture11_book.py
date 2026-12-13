#!/usr/bin/env python3
"""Build the illustrated Lecture 11 reading edition from retained sources."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT/'course.json').read_text())['lectures'][10]
FIGURES = ROOT/'book/lecture-11/figures'

def typed(label, values, alt):
    return math(label+'<mo>=</mo>'+mat(values), alt)

CHAPTERS = [
dict(id='matrices-as-vectors', start=0, title='A vector can be a matrix',
 deck='Addition and scalar multiplication determine the vector-space structure.',
 figure='01-matrix-space.svg', frame=1, frameTime=175, kind='Blackboard definitions',
 caption='M is the space of all real three-by-three matrices. Symmetric matrices S and upper triangular matrices U are subspaces under addition and scalar multiplication. Board reference: 2:55.',
 notes='''<p>Lecture 11 continues where Lecture 10 ended: the objects in a vector space need not look like arrows or columns. Let M be the set of all real three-by-three matrices. Add matrices entry by entry and multiply every entry by a real number. These operations keep us inside M.</p>
<p>The zero vector is the zero matrix. A linear combination such as 2P − 3Q is another matrix of the same size. Independence, spanning, bases, and dimension use these combinations exactly as they do for column vectors.</p>
<p>Two important subspaces are S, the symmetric matrices, and U, the upper triangular matrices. Symmetry is preserved because (P + Q)ᵀ = Pᵀ + Qᵀ and (cP)ᵀ = cPᵀ. Zeros below a diagonal are also preserved by addition and scaling.</p>
<aside class="takeaway"><span>Which operations matter?</span><p>Matrix multiplication is extra structure. A vector subspace needs closure under addition and scalar multiplication, so the product of symmetric matrices need not be symmetric.</p></aside>'''),
dict(id='nine-coordinate-matrices', start=180.90, title='Nine coordinate matrices form a basis for M',
 deck='Each basis matrix controls one entry independently.',
 figure='02-coordinate-basis.svg', frame=2, frameTime=290, kind='Blackboard basis completed',
 caption='Eᵢⱼ has one 1 at position (i, j) and zeros elsewhere. The nine Eᵢⱼ form the standard basis of M, giving dim M = 9. The full grid completes the board’s indicated list. Board reference: 4:50.',
 notes='''<p>Write Eᵢⱼ for the three-by-three matrix with a single 1 in row i, column j, and zeros everywhere else. There are nine choices of position.</p>'''+eq('P = ∑ᵢ₌₁³ ∑ⱼ₌₁³ pᵢⱼEᵢⱼ.')+'''
<p>This formula proves spanning: the coefficient of Eᵢⱼ sets exactly entry (i, j). It also proves independence: if the sum is zero, looking at each entry forces its coefficient to be zero.</p>
<p>Thus the nine coordinate matrices form a basis, and dim M = 9. Listing a matrix’s nine entries in a fixed order identifies M with R⁹ while preserving addition and scalar multiplication.</p>
<aside class="reading-note"><strong>Basis completed.</strong> The lecture draws representative coordinate matrices and indicates the remaining ones. The figure shows all nine, and the entrywise argument makes the independence and spanning checks explicit.</aside>'''),
dict(id='symmetric-basis', start=301.28, title='Symmetric matrices have six independent entries',
 deck='The entries on opposite sides of the diagonal must move together.',
 figure='03-symmetric-basis.svg', frame=3, frameTime=417, kind='Blackboard parameter count with explicit basis',
 caption='Three diagonal choices and three mirrored off-diagonal choices give dim S = 6. Only the three diagonal Eᵢᵢ from the ambient standard basis are symmetric. Board reference: 6:57.',
 notes='''<p>A symmetric three-by-three matrix has the form</p>'''+math(mat([['a','b','c'],['b','d','e'],['c','e','f']]),'A symmetric matrix has rows a,b,c; b,d,e; c,e,f.')+'''
<p>Choose its three diagonal entries and its three entries above the diagonal. The entries below are then fixed. Six parameters can be chosen independently.</p>'''+eq('Basis for S:<br>E₁₁, E₂₂, E₃₃, E₁₂ + E₂₁, E₁₃ + E₃₁, E₂₃ + E₃₂.<br>dim S = 6.')+'''
<p>Each off-diagonal basis matrix places a 1 in two mirrored positions. Those two entries share one coefficient; they do not count as two independent choices.</p>
<p>Only three members of M’s nine-matrix standard basis belong to S: E₁₁, E₂₂, and E₃₃. They span only the diagonal matrices. A basis of a large space need not contain a basis of a particular subspace.</p>
<aside class="reading-note"><strong>Basis supplied.</strong> Strang counts six parameters and emphasizes the limitation of the ambient basis. The six matrices above explicitly realize that parameter count.</aside>'''),
dict(id='upper-triangular-basis', start=418.55, title='Upper triangular matrices also have dimension six',
 deck='The same dimension can describe a different subspace.',
 figure='04-triangular-basis.svg', frame=4, frameTime=480, kind='Blackboard basis selection',
 caption='The six Eᵢⱼ with i ≤ j form a basis for U. In this case a subset of the ambient standard basis does span the subspace. Board reference: 8:00.',
 notes='''<p>An upper triangular matrix has zeros below its diagonal:</p>'''+math(mat([['a','b','c'],[0,'d','e'],[0,0,'f']]),'An upper triangular matrix has rows a,b,c; 0,d,e; 0,0,f.')+'''
<p>The six remaining entries are free. The coordinate matrices supported at those positions are independent and span U:</p>'''+eq('Basis for U:<br>E₁₁, E₁₂, E₁₃, E₂₂, E₂₃, E₃₃.<br>dim U = 6.')+'''
<p>Here the ambient standard basis does contain a basis for the subspace. This works because U is defined by requiring selected coordinates to be zero. Symmetry instead couples pairs of coordinates.</p>
<p>Although S and U both have dimension 6, they are different sets of matrices. For example, E₁₂ is upper triangular but not symmetric, while E₁₂ + E₂₁ is symmetric but not upper triangular.</p>'''),
dict(id='intersection-is-diagonal', start=483.02, title='The intersection is the diagonal subspace',
 deck='An intersection imposes both sets of conditions.',
 figure='05-intersection.svg', frame=5, frameTime=560, kind='Blackboard intersection',
 caption='A matrix in both S and U must have zero entries on both sides of the diagonal. Therefore S ∩ U = D and dim D = 3. Board reference: 9:20.',
 notes='''<p>The intersection S ∩ U consists of matrices that are symmetric <em>and</em> upper triangular. Upper triangularity puts zeros below the diagonal. Symmetry reflects those zeros above it.</p>'''+eq('S ∩ U = D = {diag(a, b, c) : a, b, c ∈ R}.')+'''
<p>Conversely, every diagonal matrix satisfies both conditions. This proves equality in both directions. A basis is {E₁₁, E₂₂, E₃₃}, so dim D = 3.</p>
<p>The intersection of any two vector subspaces is a subspace: adding or scaling vectors that belong to both spaces keeps the result in both spaces.</p>'''),
dict(id='union-and-sum', start=564.88, title='A union can fail closure; a sum fills it in',
 deck='S + U contains every s + u with s in S and u in U.',
 figure='06-union-and-sum.svg', frame=6, frameTime=727, kind='Blackboard distinction with counterexample',
 caption='The union allows membership in either subspace. The sum allows addition across them and is a subspace. The displayed matrices supply an editorial counterexample to union closure. Board reference: 12:07.',
 notes='''<p>The union S ∪ U contains matrices belonging to S or U, including those in both. It can fail the addition test. Take</p>'''+math('<mi>P</mi><mo>=</mo>'+mat([[0,1,0],[1,0,0],[0,0,0]])+'<mo>,</mo><mspace width="1em"/><mi>Q</mi><mo>=</mo>'+mat([[0,1,0],[0,0,0],[0,0,0]])+'<mo>,</mo><mspace width="1em"/><mi>P</mi><mo>+</mo><mi>Q</mi><mo>=</mo>'+mat([[0,2,0],[1,0,0],[0,0,0]]),'P is symmetric with ones at (1,2) and (2,1); Q has one at (1,2); their sum has entries 2 and 1 in those positions.')+'''
<p>P belongs to S and Q belongs to U. Their sum is neither symmetric nor upper triangular, so it is outside S ∪ U.</p>
<p>The sum of subspaces includes all such cross-space additions:</p>'''+eq('S + U = {s + u : s ∈ S, u ∈ U}.')+'''
<p>This set is a subspace: (s₁ + u₁) + (s₂ + u₂) = (s₁ + s₂) + (u₁ + u₂), and c(s + u) = cs + cu. Each grouped term remains in its own subspace. The sum is the smallest subspace containing S and U.</p>
<aside class="reading-note"><strong>Closure check added.</strong> The lecture explains why a union is insufficient and defines the sum. The numerical counterexample and grouped calculations make those statements concrete.</aside>'''),
dict(id='sum-is-all-matrices', start=729.05, title='Every matrix is symmetric plus upper triangular',
 deck='Match the lower triangle with a symmetric matrix, then subtract.',
 figure='07-sum-decomposition.svg', frame=7, frameTime=800, kind='Blackboard conclusion with constructive proof',
 caption='For any P, choose a symmetric s matching its entries below the diagonal and put u = P − s. Then u is upper triangular, proving S + U = M. This displayed decomposition expands the spoken conclusion. Board reference: 13:20.',
 notes='''<p>Strang asks what matrices can be obtained by adding a symmetric matrix and an upper triangular matrix. The answer is every three-by-three matrix.</p>
<p>For a general P, copy its lower-triangle entries into a symmetric matrix s. Choose s’s diagonal to be zero. Subtracting s from P clears every entry below the diagonal:</p>'''+math(mat([['a','b','c'],['d','e','f'],['g','h','i']])+'<mo>=</mo>'+mat([[0,'d','g'],['d',0,'h'],['g','h',0]])+'<mo>+</mo>'+mat([['a','b−d','c−g'],[0,'e','f−h'],[0,0,'i']]),'Any matrix [a,b,c;d,e,f;g,h,i] is [0,d,g;d,0,h;g,h,0] plus [a,b-d,c-g;0,e,f-h;0,0,i].')+'''
<p>The first summand is symmetric and the second is upper triangular. Hence M ⊆ S + U. The reverse inclusion holds because both summands are three-by-three matrices. Therefore S + U = M.</p>
<p>The decomposition is not unique. For any diagonal matrix d, replacing s by s + d and u by u − d leaves P unchanged. Their intersection supplies exactly this freedom.</p>
<aside class="reading-note"><strong>Construction added.</strong> The lecture states S + U = M and invites the viewer to think through it. The formula proves the claim and explains why this sum is not a direct sum.</aside>'''),
dict(id='dimension-of-a-sum', start=787.11, title='Subtract the overlap when counting dimensions',
 deck='The intersection accounts for the repeated directions.',
 figure='08-dimension-formula.svg', frame=8, frameTime=850, kind='Blackboard dimension identity',
 caption='dim S + dim U = dim(S ∩ U) + dim(S + U), so 6 + 6 = 3 + 9. The shared diagonal directions are counted twice on the left. Board reference: 14:10.',
 notes='''<p>The dimensions fit one general formula for finite-dimensional subspaces:</p>'''+eq('dim(S + U) = dim S + dim U − dim(S ∩ U).')+'''
<p>In this example the count is 9 = 6 + 6 − 3. Counting six directions from each subspace repeats the three independent diagonal directions in their intersection.</p>
<p>One way to justify the formula is to start with a basis for S ∩ U, extend it to a basis for S, and separately extend it to a basis for U. Keep the shared basis only once. The combined list spans S + U and is independent.</p>
<p>For independence, suppose a combination of the combined list is zero. The terms using the extra U vectors then also lie in S, hence in S ∩ U. Independence of the extended U basis forces their coefficients to vanish. Independence of the S basis forces the remaining coefficients to vanish.</p>
<aside class="reading-note"><strong>General argument added.</strong> Strang writes the dimension identity and checks 6 + 6 = 3 + 9. The basis-extension explanation supplies a proof of the general formula.</aside>'''),
dict(id='functions-as-vectors', start=877.64, title='Solutions of a differential equation form a vector space',
 deck='The solution space of y″ + y = 0 has basis cos x and sin x.',
 figure='09-function-space.svg', frame=9, frameTime=1140, kind='Blackboard equation with illustrative curves',
 caption='Every real solution is y(x) = a cos x + b sin x. The two independent functions form a basis of this two-dimensional solution space. Curves illustrate the formula. Board reference: 19:00.',
 notes='''<p>Functions provide another kind of vector. Consider the real solutions on R of the homogeneous differential equation</p>'''+eq('y″ + y = 0.')+'''
<p>Cosine and sine both satisfy the equation. Every real solution has the form</p>'''+eq('y(x) = a cos x + b sin x, &nbsp; a, b ∈ R.')+'''
<p>They span the solution space. They are also independent: if a cos x + b sin x is identically zero, evaluation at x = 0 gives a = 0 and evaluation at x = π/2 gives b = 0. Thus {cos x, sin x} is a basis and the dimension is 2.</p>
<p>The differential operator L(y) = y″ + y is linear. Its solution space is its nullspace, because L(ay₁ + by₂) = aL(y₁) + bL(y₂). This is the function-space counterpart of Ax = 0.</p>
<p>If complex-valued functions and complex coefficients are allowed, {eⁱˣ, e⁻ⁱˣ} is another basis: Euler’s formulas express these functions using sine and cosine and conversely. This changes the scalar field; these exponential functions are not members of the real-valued solution space.</p>
<aside class="reading-note"><strong>Scope of the dimension claim.</strong> The independence check and real/complex distinction clarify the lecture. For this equation the solution space has dimension 2; the analogous statement for a general homogeneous second-order equation assumes the usual regularity and a nonzero leading coefficient on the interval.</aside>'''),
dict(id='rank-one-outer-product', start=1197.52, title='A rank-one matrix is a column times a row',
 deck='All columns share one direction; all rows share another.',
 figure='10-rank-one.svg', frame=10, frameTime=1400, kind='Blackboard outer product',
 caption='A = (1, 2)ᵀ(1, 4, 5) has rank 1. Its row-space basis is (1, 4, 5)ᵀ and its column-space basis is (1, 2)ᵀ. Board reference: 23:20.',
 notes='''<p>Rank counts independent columns and independent rows. A nonzero rank-one matrix has only one independent column direction and one independent row direction. Strang’s example is</p>'''+math('<mi>A</mi><mo>=</mo>'+mat([[1,4,5],[2,8,10]])+'<mo>=</mo>'+mat([[1],[2]])+mat([[1,4,5]]),'A=[1,4,5;2,8,10] equals column [1;2] times row [1,4,5].')+'''
<p>The second row is twice the first. The columns are 1, 4, and 5 times (1, 2)ᵀ. A row-space basis is {(1, 4, 5)ᵀ}; a column-space basis is {(1, 2)ᵀ}.</p>'''+eq('A = uvᵀ, &nbsp; Aᵢⱼ = uᵢvⱼ.')+'''
<p>Here u is an m-component column and v is an n-component column. The product has shape (m × 1)(1 × n) = m × n. This is an <em>outer product</em>.</p>
<p>Every rank-one matrix admits such a factorization: choose a nonzero column u. Every other column is a scalar multiple of u; put those multipliers into vᵀ. Conversely, if both u and v are nonzero, uvᵀ has rank exactly 1. If either is zero, its rank is 0.</p>
<aside class="reading-note"><strong>Nonzero condition made explicit.</strong> The lecture gives the general column-times-row form. The last paragraph explains the construction and separates rank 1 from the zero matrix.</aside>'''),
dict(id='rank-one-building-blocks', start=1467.41, title='Rank-one matrices are building blocks',
 deck='A matrix of rank r can be written as a sum of r outer products.',
 figure='11-rank-decomposition.svg', frame=11, frameTime=1525, kind='Blackboard statement with rank factorization',
 caption='A five-by-seventeen matrix of rank 4 can be built from four rank-one matrices. The factorization A = CB and expansion into outer products explain the claim. Board reference: 25:25.',
 notes='''<p>Suppose A is five by seventeen and has rank 4. Strang predicts that four rank-one matrices suffice to build it. More generally, a matrix of rank r can be written as a sum of r rank-one matrices.</p>
<p>Choose r independent columns of A and collect them in C. Every column of A is a combination of those basis columns. Put its coefficients in the corresponding column of B:</p>'''+eq('A = CB, &nbsp; C is m × r, &nbsp; B is r × n.<br>A = c₁b₁ᵀ + c₂b₂ᵀ + ⋯ + cᵣbᵣᵀ.')+'''
<p>Here cₖ is column k of C and bₖᵀ is row k of B. Each outer product has the same m × n shape as A and rank 1. Independence of C’s columns gives rank B = r, so no row bₖᵀ is zero.</p>
<p>Fewer than r rank-one summands cannot suffice: the columns of a sum of k outer products all lie in the span of its k column factors, so its rank is at most k.</p>
<aside class="reading-note"><strong>Factorization supplied.</strong> The lecture states the rank-four example and the building-block principle. The construction using a column basis, and the minimality argument, explain why exactly r blocks suffice.</aside>'''),
dict(id='rank-constraints-not-subspaces', start=1529.07, title='Fixing the rank usually does not give a subspace',
 deck='The zero-matrix test and the addition test catch different failures.',
 figure='12-rank-not-subspace.svg', frame=12, frameTime=1710, kind='Blackboard conclusion with counterexamples',
 caption='Exact rank 1 excludes zero; allowing rank at most 1 still fails addition because diag(1, 0) + diag(0, 1) = I₂ has rank 2. Zero-padding embeds the example in larger matrix spaces. Board reference: 28:30.',
 notes='''<p>In the space of five-by-seventeen matrices, consider the matrices of rank exactly 4. They cannot be a vector subspace because they exclude the zero matrix. Multiplication by the scalar zero immediately fails closure.</p>
<p>Allowing rank 4 <em>or less</em> admits zero, but addition still fails. In five-by-seventeen coordinate notation, take</p>'''+eq('P = E₁₁ + E₂₂ + E₃₃ + E₄₄,<br>Q = E₂₂ + E₃₃ + E₄₄ + E₅₅.')+'''
<p>Both have rank 4, while P + Q has five nonzero diagonal entries and rank 5.</p>
<p>The smaller rank-one example makes the same point:</p>'''+math(mat([[1,0],[0,0]])+'<mo>+</mo>'+mat([[0,0],[0,1]])+'<mo>=</mo>'+mat([[1,0],[0,1]]),'The rank-one diagonal matrices [1,0;0,0] and [0,0;0,1] sum to the rank-two identity.')+'''
<p>Thus rank at most 1 also fails closure under addition. Cancellation can lower rank too: P + (−P) = 0. The useful general bound is</p>'''+eq('rank(P + Q) ≤ rank P + rank Q,<br>rank(P + Q) ≤ min(m, n).')+'''
<p>Rank constraints can define useful sets without defining vector subspaces.</p>
<aside class="reading-note"><strong>Counterexamples added.</strong> The lecture distinguishes exact rank from a rank bound and gives the rank inequality. The two diagonal constructions verify its addition objections explicitly.</aside>'''),
dict(id='zero-sum-nullspace', start=1722.53, title='A zero-sum condition defines a nullspace in R⁴',
 deck='One independent equation leaves three free variables.',
 figure='13-zero-sum-basis.svg', frame=13, frameTime=2145, kind='Blackboard nullspace and special solutions',
 caption='For A = [1 1 1 1], the space S of vectors whose entries sum to zero is N(A). Free variables v₂, v₃, v₄ give three special solutions and dim S = 3. Board reference: 35:45.',
 notes='''<p>Now return to ordinary four-component vectors. Let S contain all v ∈ R⁴ whose entries add to zero. This S is a new example; it no longer denotes the symmetric matrix space.</p>'''+eq('S = {v ∈ R⁴ : v₁ + v₂ + v₃ + v₄ = 0}.')+'''
<p>Adding two zero-sum vectors or scaling one preserves the condition. More systematically, S is the nullspace of</p>'''+typed('<mi>A</mi>',[[1,1,1,1]],'A is the one-by-four row [1,1,1,1].')+'''
<p>The rank is 1. The first column is the pivot column; v₂, v₃, and v₄ are free. Setting them one at a time to 1 gives</p>'''+math('<msub><mi>s</mi><mn>1</mn></msub><mo>=</mo>'+mat([[-1],[1],[0],[0]])+'<mo>,</mo><mspace width=".7em"/><msub><mi>s</mi><mn>2</mn></msub><mo>=</mo>'+mat([[-1],[0],[1],[0]])+'<mo>,</mo><mspace width=".7em"/><msub><mi>s</mi><mn>3</mn></msub><mo>=</mo>'+mat([[-1],[0],[0],[1]]),'A nullspace basis is (-1,1,0,0), (-1,0,1,0), and (-1,0,0,1), written as columns.')+'''
<p>Their free-coordinate patterns prove independence. They span because every zero-sum vector can be written</p>'''+eq('v = (−a − b − c, a, b, c)ᵀ = as₁ + bs₂ + cs₃.<br>dim S = n − r = 4 − 1 = 3.')+'''
<p>The word “three-dimensional” describes the number of independent directions in S. Its vectors still have four components.</p>'''),
dict(id='four-spaces-of-a-row', start=2155.24, title='Complete all four spaces of the one-row matrix',
 deck='The zero space has dimension zero and an empty basis.',
 figure='14-four-spaces.svg', frame=14, frameTime=2280, kind='Blackboard four-space summary',
 caption='For A = [1 1 1 1], the row space has dimension 1, the nullspace 3, the column space 1, and the left nullspace 0. The two ambient dimension sums are 4 and 1. Board reference: 38:00.',
 notes='''<p>For A = [1 1 1 1], m = 1, n = 4, and r = 1. The row space is the line through (1, 1, 1, 1)ᵀ in R⁴. Its nullspace is the three-dimensional zero-sum space just computed.</p>
<p>The columns are one-component vectors, each equal to (1). Their combinations give all of R¹. The left nullspace asks for a scalar y such that Aᵀy = (y, y, y, y)ᵀ = 0. Only y = 0 works.</p>
<div class="table-scroll"><table class="case-table"><thead><tr><th>Space</th><th>Where it lives</th><th>A basis</th><th>Dimension</th></tr></thead><tbody>
<tr data-space="row"><td>C(Aᵀ)</td><td>R⁴</td><td>{(1, 1, 1, 1)ᵀ}</td><td>1</td></tr>
<tr data-space="null"><td>N(A)</td><td>R⁴</td><td>{s₁, s₂, s₃}</td><td>3</td></tr>
<tr data-space="column"><td>C(A)</td><td>R¹</td><td>{(1)}</td><td>1</td></tr>
<tr data-space="left"><td>N(Aᵀ)</td><td>R¹</td><td>∅</td><td>0</td></tr>
</tbody></table></div>
<p>The familiar sums hold: 1 + 3 = 4 in R⁴, and 1 + 0 = 1 in R¹.</p>
<p>The zero space {0} is a subspace containing one vector. Its basis is the empty set, which contains no vectors. The set {0} cannot itself be a basis because a list containing the zero vector is dependent. The empty linear combination gives zero, so the empty set spans {0} and its basis size is 0.</p>'''),
dict(id='graphs-nodes-and-edges', start=2344.04, title='A graph records nodes and their connections',
 deck='Here a graph is a network, rather than the plot of a function.',
 figure='15-nodes-edges.svg', frame=15, frameTime=2440, kind='Illustration of the blackboard graph definition',
 caption='The lecture introduces a graph with five nodes and six edges. This editorial example has those counts and illustrates paths; its layout and connections do not reproduce the board. Board reference: 40:40.',
 notes='''<p>The final topic introduces the graph language used in the next lecture. A graph consists of nodes and edges joining pairs of nodes. This meaning differs from a graph such as y = sin x.</p>
<p>Strang draws a graph with five nodes and six edges and says a matrix can record its structure. The incidence-matrix construction is left for Lecture 12.</p>
<p>A path travels along edges from one node to another. For an unweighted graph, its length is the number of edges used. The distance between connected nodes is the length of a shortest path.</p>
<aside class="reading-note"><strong>Illustrative network.</strong> The five-node network below supplies explicit paths for the definitions. Its connections are editorial. A node-by-edge incidence matrix would have shape 5 × 6; using the transpose convention reverses that shape. The next lecture develops the matrix connection.</aside>'''),
dict(id='small-world-shortcuts', start=2446.35, title='A few shortcuts can greatly reduce graph distances',
 deck='Friendship networks give an intuitive example of the small-world question.',
 figure='16-small-world.svg', frame=16, frameTime=2735, kind='Editorial illustration of the closing question',
 caption='In this eight-node example, adding one shortcut changes the distance from node 1 to node 5 from four edges to one. The drawing illustrates the lecture’s question, rather than reporting measured social-network distances. Board reference: 45:35.',
 notes='''<p>Imagine one node for each person, with an edge between two people who are friends. The length of a shortest friendship chain measures their graph distance. It counts connections, rather than geographic separation.</p>
<p>Strang uses acquaintances in the room to illustrate short chains, then asks how far apart people in a large network could be. “Six degrees of separation” motivates the question; it is not proved here as a universal bound on real friendship networks.</p>
<p>The mathematical observation motivating the next lecture is that a few shortcuts can reduce distances substantially. In the illustrated eight-node ring, reaching node 5 from node 1 takes four edges. Adding the edge {1, 5} reduces that distance to one.</p>
<p>Adding an edge cannot increase shortest-path distances: every old path remains available. Other pairs may also gain shorter routes by using the new connection.</p>
<p>The lecture ends by mentioning the web as another graph, with websites as nodes and links as edges. Its matrix structure, and the linear algebra of graphs, continue in Lecture 12.</p>
<aside class="reading-note"><strong>Scope of the illustration.</strong> The ring and its numbered shortcut are editorial. A friendship graph is usually modeled as undirected; web links naturally have directions. The recording’s population counts and named acquaintances are historical examples from 1999, retained in the transcript.</aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-11-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Recreated definitions and calculations follow the board. Completed bases, proofs, counterexamples, curves, and illustrative networks are identified as editorial in the study text.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-11-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-11-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-11/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-11-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
