#!/usr/bin/env python3
"""Build Lecture 12's illustrated graph and network reading edition."""
from pathlib import Path
from html import escape
import json
from build_lecture1_book import image_uri, stamp, math
from build_lecture2_book import transcript
from build_lecture3_book import mat
from build_lecture4_book import eq

ROOT = Path(__file__).resolve().parents[1]
LECTURE = json.loads((ROOT/'course.json').read_text())['lectures'][11]
FIGURES = ROOT/'book/lecture-12/figures'
A = [[-1,1,0,0],[0,-1,1,0],[-1,0,1,0],[-1,0,0,1],[0,0,-1,1]]
AT = [list(col) for col in zip(*A)]
Z1 = [[1],[1],[-1],[0],[0]]
Z2 = [[0],[0],[1],[-1],[1]]
L = [[3,-1,-1,-1],[-1,2,-1,0],[-1,-1,3,-1],[-1,0,-1,2]]

def typed(label, values, alt):
    return math(label+'<mo>=</mo>'+mat(values), alt)

CHAPTERS = [
dict(id='matrices-from-networks', start=0, title='Let the network determine the matrix',
 deck='Four nodes and five directed edges supply a structured example.',
 figure='01-directed-network.svg', frame=1, frameTime=340, kind='Blackboard graph redrawn',
 caption='The graph has nodes 1–4 and edges 1: 1→2, 2: 2→3, 3: 1→3, 4: 1→4, and 5: 3→4. The connections and numbering match the lecture; the layout is redrawn. Board reference: 5:40.',
 notes='''<p>Many useful matrices come from an application. Their entries record a structure we can use, rather than an arbitrary list of numbers. Strang’s example is a network with four nodes and five edges.</p>
<p>Give each edge an arrow so that signed quantities have a reference direction. The lecture’s final edge numbering is</p>'''+eq('1: 1 → 2, &nbsp; 2: 2 → 3, &nbsp; 3: 1 → 3,<br>4: 1 → 4, &nbsp; 5: 3 → 4.')+'''
<p>The arrows can be chosen arbitrarily for this network model. A negative flow means flow against its reference arrow. Changing an arrow changes a sign convention; it does not remove the connection.</p>
<p>We will use electrical-network language: potentials at nodes, potential differences across edges, and currents on edges. The same matrix pattern appears in other equilibrium models.</p>
<aside class="reading-note"><strong>One convention throughout.</strong> Here n = 4 counts nodes and m = 5 counts edges. The incidence matrix has one row per edge and one column per node. Some books use its transpose instead.</aside>'''),
dict(id='incidence-matrix', start=343.39, title='Put −1 at the tail and +1 at the head',
 deck='Each incidence row records exactly one edge.',
 figure='02-incidence-matrix.svg', frame=2, frameTime=610, kind='Blackboard matrix',
 caption='The five-by-four incidence matrix has one −1 and one +1 in each row. There are ten nonzero entries in total. Board reference: 10:10.',
 notes='''<p>For an edge i → j, put −1 in column i, +1 in column j, and zeros in the other columns. In the agreed edge order, the matrix is</p>'''+typed('<mi>A</mi>',A,'A has rows [-1,1,0,0], [0,-1,1,0], [-1,0,1,0], [-1,0,0,1], [0,0,-1,1].')+'''
<p>Row 1 represents 1 → 2. Row 2 represents 2 → 3. Row 3 represents 1 → 3, and the remaining rows connect nodes 1 and 3 to node 4.</p>
<p>Every row sums to zero and has two nonzero entries. For a graph with m ordinary edges joining distinct nodes, there are exactly 2m nonzeros. Even a large network therefore produces a sparse matrix.</p>
<aside class="takeaway"><span>Read both indices</span><p>Rows are edges; columns are nodes. Keep this order when interpreting Ax and Aᵀy.</p></aside>'''),
dict(id='loops-give-dependence', start=481.94, title='A loop creates a dependence among edge rows',
 deck='The first two edge rows add to the third.',
 figure='03-loop-dependence.svg', frame=3, frameTime=540, kind='Blackboard row relation',
 caption='Rows a₁ and a₂ add to a₃: going from 1 to 2 and then 2 to 3 gives the same signed difference as the direct edge 1 to 3. Board reference: 9:00.',
 notes='''<p>The first three edges form a triangle. If aₖ denotes row k of A, then</p>'''+eq('a₁ + a₂ = a₃,<br>(−1, 1, 0, 0) + (0, −1, 1, 0) = (−1, 0, 1, 0).')+'''
<p>The intermediate contribution at node 2 cancels. Thus those three rows are dependent.</p>
<p>A traversal of a loop always gives a signed row dependence. Give an edge coefficient +1 when the traversal follows its arrow, −1 when it runs against the arrow, and 0 when it is unused. Every visited node has one entering and one leaving contribution, so the total row combination is zero.</p>
<p>The triangle is a cycle of the underlying undirected graph even though the arrows do not form a directed cycle. Signed coefficients allow traversal against an arrow.</p>'''),
dict(id='potential-differences', start=625.49, title='Multiplication by A takes differences across edges',
 deck='Four node values become five signed edge differences.',
 figure='04-potential-differences.svg', frame=4, frameTime=860, kind='Blackboard multiplication',
 caption='For node potentials x, Ax has components x₂−x₁, x₃−x₂, x₃−x₁, x₄−x₁, and x₄−x₃. Board reference: 14:20.',
 notes='''<p>Place a potential xᵢ at each node. Multiplying by the incidence matrix gives</p>'''+math('<mi>A</mi><mi>x</mi><mo>=</mo>'+mat([['x₂−x₁'],['x₃−x₂'],['x₃−x₁'],['x₄−x₁'],['x₄−x₃']]),'Ax consists of x2-x1, x3-x2, x3-x1, x4-x1, and x4-x3.')+'''
<p>Each component is the potential at the head minus the potential at the tail. The matrix acts like a discrete derivative: it measures change between connected nodes.</p>
<p>Writing e = Ax, the column space C(A) contains exactly the edge-difference vectors that can arise from node potentials. Such differences cannot be specified independently around loops. For example,</p>'''+eq('e₁ + e₂ − e₃ = 0,<br>e₃ − e₄ + e₅ = 0.')+'''
<p>The first equation says (x₂ − x₁) + (x₃ − x₂) = x₃ − x₁. The second describes the other triangle. These conditions will reappear as orthogonality to the two loop-current vectors.</p>
<aside class="reading-note"><strong>Column-space description added.</strong> The lecture computes Ax. The two displayed loop constraints make the set of possible edge differences explicit.</aside>'''),
dict(id='constant-potentials', start=866.81, title='Constant potentials form the nullspace',
 deck='Connectivity makes all node values equal when every edge difference is zero.',
 figure='05-constant-nullspace.svg', frame=5, frameTime=975, kind='Blackboard nullspace',
 caption='Ax = 0 forces x₁ = x₂ = x₃ = x₄. Hence N(A) = span{(1, 1, 1, 1)ᵀ}, and rank A = 4 − 1 = 3. Board reference: 16:15.',
 notes='''<p>To find N(A), require every edge difference to vanish. Edge 1 gives x₂ = x₁; edge 2 gives x₃ = x₂; edge 4 gives x₄ = x₁. Thus all four values are the same:</p>'''+typed('<mi>x</mi>',[['c'],['c'],['c'],['c']],'Every null vector has four equal components c.')+'''
<p>Conversely, any constant vector makes every row difference zero. Therefore</p>'''+eq('N(A) = span{(1, 1, 1, 1)ᵀ},<br>dim N(A) = 1, &nbsp; rank A = n − 1 = 3.')+'''
<p>Adding a constant to every potential leaves Ax unchanged. Only potential differences are detected by the network.</p>
<aside class="reading-note"><strong>Connectivity matters.</strong> The graph is connected when arrow directions are ignored. For c connected components, a null vector can have a separate constant on each component. Then dim N(A) = c and rank A = n − c. The lecture’s n − 1 formula uses its connected example.</aside>'''),
dict(id='ground-a-node', start=1078.03, title='Grounding one node removes the arbitrary constant',
 deck='Fix x₄ = 0 and keep three independent potential coordinates.',
 figure='06-grounding.svg', frame=6, frameTime=1180, kind='Blackboard grounding argument',
 caption='Ground node 4 at zero potential. Removing its column leaves a five-by-three matrix with independent columns. Board reference: 19:40.',
 notes='''<p>A reference value makes the potentials unique once their differences are known. Grounding node 4 means fixing x₄ = 0 and treating only x₁, x₂, and x₃ as unknown.</p>'''+typed('<msub><mi>A</mi><mi>g</mi></msub>',[row[:3] for row in A],'The grounded incidence matrix has rows [-1,1,0], [0,-1,1], [-1,0,1], [-1,0,0], [0,0,-1].')+'''
<p>The last column has disappeared because its unknown is fixed to zero. If A_g u = 0, append a zero fourth component to u. The resulting vector is in N(A), so it must be constant. Its last component is zero, forcing all its components to be zero. Hence A_g has full column rank 3.</p>
<p>In this connected graph, removing any one column works. For a disconnected graph, one reference per connected component would be needed.</p>
<aside class="reading-note"><strong>What grounding accomplishes.</strong> The reduced matrix is still rectangular. Grounding removes a nonuniqueness; it does not make every arbitrary five-component edge vector consistent with node potentials.</aside>'''),
dict(id='transpose-and-left-nullspace', start=1195.56, title='Transpose A to act on edge currents',
 deck='The left nullspace contains five-component vectors and has dimension two.',
 figure='07-transpose.svg', frame=7, frameTime=1410, kind='Blackboard transpose',
 caption='Aᵀ is four by five. Since rank Aᵀ = rank A = 3, dim N(Aᵀ) = m − r = 5 − 3 = 2. Board reference: 23:30.',
 notes='''<p>The transpose exchanges nodes and edges:</p>'''+typed('<msup><mi>A</mi><mi>T</mi></msup>',AT,'A transpose has rows [-1,0,-1,-1,0], [1,-1,0,0,0], [0,1,1,0,-1], [0,0,0,1,1].')+'''
<p>Its input y has five entries, one for each edge current. Its output has four entries, one for each node. In contrast, A takes four node potentials to five edge differences.</p>'''+eq('A: R⁴ → R⁵, &nbsp; Aᵀ: R⁵ → R⁴.<br>dim N(Aᵀ) = m − r = 5 − 3 = 2.')+'''
<p>The dimension tells us to look for two independent balanced current patterns. First we need to interpret the node equations Aᵀy = 0.</p>'''),
dict(id='ohms-law', start=1444.09, title='An edge law connects differences to currents',
 deck='The incidence matrix carries topology; C carries material coefficients.',
 figure='08-ohms-law.svg', frame=8, frameTime=1570, kind='Blackboard applied-math framework',
 caption='The lecture’s schematic has node potentials x, edge differences e = Ax, edge currents y = Ce, and the balance Aᵀy = 0. C contains the edge conductances. Board reference: 26:10.',
 notes='''<p>The graph tells us which nodes meet. A second matrix describes the physical response on each edge. With one independent conductance per edge, C is diagonal:</p>'''+eq('C = diag(c₁, c₂, c₃, c₄, c₅), &nbsp; cₖ = 1/Rₖ > 0.')+'''
<p>The lecture writes the schematic relation</p>'''+eq('e = Ax, &nbsp; y = Ce.')+'''
<p>Each current component is obtained from its corresponding edge difference using that edge’s coefficient. A final multiplication by Aᵀ collects the currents at nodes and imposes balance.</p>
<aside class="reading-note"><strong>Signed electrical quantities.</strong> Ax here is head potential minus tail potential. For ordinary electric voltage and passive current measured in the tail-to-head direction, the voltage drop is −Ax and Ohm’s law reads y = −CAx. The lecture’s schematic y = Ce is retained; the source sign must follow the same convention. The symmetric operator AᵀCA is the same in either formulation.</aside>'''),
dict(id='kirchhoff-current-law', start=1583.96, title='Aᵀy = 0 expresses current balance at every node',
 deck='Incoming current equals outgoing current.',
 figure='09-current-balance.svg', frame=9, frameTime=1800, kind='Blackboard conservation equations',
 caption='Each row of Aᵀy = 0 is a node balance. At node 2, for example, y₁ − y₂ = 0. Negative current values mean flow against an edge arrow. Board reference: 30:00.',
 notes='''<p>Give yₖ the sign determined by edge k’s arrow. The −1 at an edge’s tail counts current as outgoing; the +1 at its head counts it as incoming. Thus Aᵀy records net inflow at each node.</p>'''+eq('Node 1: −y₁ − y₃ − y₄ = 0,<br>Node 2: y₁ − y₂ = 0,<br>Node 3: y₂ + y₃ − y₅ = 0,<br>Node 4: y₄ + y₅ = 0.')+'''
<p>These are Kirchhoff’s Current Law: current does not accumulate at a node. Node 2 has one edge entering and one leaving, so y₁ = y₂.</p>
<p>All three arrows touching node 1 point outward. Their signed values can still balance: a negative value denotes current actually entering node 1.</p>
<p>The four balance equations add to zero identically because every edge contributes once with each sign. Only three of them are independent. Accordingly, reducing Aᵀ gives three pivots and one zero row.</p>'''),
dict(id='loop-current-basis', start=1807.03, title='Two loop currents form a basis for N(Aᵀ)',
 deck='A circulation around a loop automatically conserves current.',
 figure='10-loop-basis.svg', frame=10, frameTime=2065, kind='Blackboard loop-current solutions',
 caption='The two triangle circulations are z₁ = (1, 1, −1, 0, 0)ᵀ and z₂ = (0, 0, 1, −1, 1)ᵀ. Both satisfy Aᵀz = 0 and together form a basis. Board reference: 34:25.',
 notes='''<p>Send one unit from 1 to 2, then 2 to 3, then return from 3 to 1 against edge 3’s arrow. The current vector is z₁. A second circulation follows 1 → 3 → 4 → 1, using edge 4 in reverse:</p>'''+math('<msub><mi>z</mi><mn>1</mn></msub><mo>=</mo>'+mat(Z1)+'<mo>,</mo><mspace width="1em"/><msub><mi>z</mi><mn>2</mn></msub><mo>=</mo>'+mat(Z2),'Loop basis vectors are [1;1;-1;0;0] and [0;0;1;-1;1].')+'''
<p>Substitution into the four node balances gives zero for each vector. They are independent: the first component of αz₁ + βz₂ is α, and its fifth component is β. A zero combination forces both coefficients to vanish.</p>
<p>We already know dim N(Aᵀ) = 2, so two independent members form a basis. Every conserved current has the form</p>'''+eq('y = αz₁ + βz₂ = (α, α, −α + β, −β, β)ᵀ.')+'''
<aside class="reading-note"><strong>Conservation versus the edge law.</strong> A loop circulation solves Aᵀy = 0. A nonzero circulation also needs a driving source to satisfy a complete passive electrical model. KCL alone does not supply a battery.</aside>'''),
dict(id='outer-loop-is-dependent', start=2068.65, title='The outside loop adds no new independent direction',
 deck='The shared edge cancels when the triangle circulations are added.',
 figure='11-outer-loop.svg', frame=11, frameTime=2145, kind='Blackboard dependence of cycles',
 caption='Adding z₁ and z₂ produces the outer-loop current (1, 1, 0, −1, 1)ᵀ. The opposite contributions on edge 3 cancel. Board reference: 35:45.',
 notes='''<p>The route 1 → 2 → 3 → 4 → 1 is another loop. Its current vector is</p>'''+typed('<msub><mi>z</mi><mtext>outer</mtext></msub>',[[1],[1],[0],[-1],[1]],'The outside loop current is [1;1;0;-1;1].')+'''
<p>This vector satisfies the node equations, but it is already a combination of the two triangle currents:</p>'''+eq('z_outer = z₁ + z₂.')+'''
<p>The first circulation contributes −1 on edge 3 and the second contributes +1. Those currents cancel, leaving only the outside path.</p>
<p>The graph has more than two possible loops, yet its cycle space has only two independent directions. “Number of independent loops” means the dimension of this space, not the total number of distinct cycles one can trace.</p>'''),
dict(id='spanning-tree', start=2153.01, title='Independent edge rows select a spanning tree',
 deck='Edges 1, 2, and 4 connect all four nodes without a cycle.',
 figure='12-spanning-tree.svg', frame=12, frameTime=2350, kind='Blackboard pivot edges',
 caption='Pivot columns 1, 2, and 4 of Aᵀ correspond to independent rows 1, 2, and 4 of A. These edges form a spanning tree on the original four nodes. Board reference: 39:10.',
 notes='''<p>The row space of A has dimension 3. The first three rows are dependent because they trace the first triangle, so taking them in order does not give a basis.</p>
<p>Reduce Aᵀ to find its pivot columns. They are columns 1, 2, and 4, corresponding to edge rows 1, 2, and 4 in A. Written as row vectors, these are</p>'''+math(mat([A[i] for i in (0,1,3)]),'Independent rows are [-1,1,0,0], [0,-1,1,0], and [-1,0,0,1].')+'''
<p>The selected edges join all four nodes without making a cycle. They form a <em>spanning tree</em>. Adding either missing edge creates one of the independent cycles.</p>
<p>The rows all have component sum zero. Since there are three independent rows and the zero-sum subspace of R⁴ has dimension 3,</p>'''+eq('C(Aᵀ) = {v ∈ R⁴ : v₁ + v₂ + v₃ + v₄ = 0}.')+'''
<aside class="reading-note"><strong>Tree and forest.</strong> A connected graph with no cycles is a tree. An acyclic graph that may be disconnected is a forest. In an incidence matrix, an edge subset gives independent rows exactly when its underlying subgraph is a forest; a spanning tree supplies n − 1 independent rows in a connected graph.</aside>'''),
dict(id='euler-and-cycle-count', start=2357.29, title='Rank gives the number of independent loops',
 deck='For a connected graph, n − m + ℓ = 1.',
 figure='13-euler-count.svg', frame=13, frameTime=2600, kind='Blackboard Euler count with scope clarified',
 caption='The cycle-space dimension is ℓ = m − r. For a connected graph r = n − 1, so n − m + ℓ = 1. The main example gives 4 − 5 + 2 = 1; the lecture’s next example gives 5 − 7 + 3 = 1. Board reference: 43:20.',
 notes='''<p>Let ℓ denote the number of independent loop currents, namely dim N(Aᵀ). The dimension formula and connectedness give</p>'''+eq('ℓ = m − r = m − n + 1,<br>n − m + ℓ = 1.')+'''
<p>For the four-node, five-edge graph, ℓ = 2. The lecture then draws a graph with five nodes and seven edges, giving ℓ = 3. Both satisfy the displayed identity.</p>
<p>A spanning tree explains the count directly. It has n − 1 edges. Each of the m − (n − 1) remaining edges creates a fundamental cycle when added to the tree. Each cycle has a different added edge, making these cycles independent.</p>
<aside class="reading-note"><strong>Scope of Euler’s formula.</strong> Here ℓ counts independent cycles. For c connected components, the formula is ℓ = m − n + c, or n − m + ℓ = c. This cycle-space identity does not require a planar drawing. For a connected plane graph, ℓ equals the number of bounded faces, so including the unbounded face gives the familiar n − m + F = 2. A cycle is not itself a filled two-dimensional face unless an embedding and faces are specified.</aside>'''),
dict(id='network-equations', start=2615.97, title='Three equations connect potentials, currents, and balance',
 deck='The network combines topology, an edge law, and conservation.',
 figure='14-network-framework.svg', frame=14, frameTime=2680, kind='Blackboard applied-math structure',
 caption='The lecture closes the chain e = Ax, y = Ce, Aᵀy = 0, before adding source terms. The dimensions are 4 → 5 → 5 → 4. Board reference: 44:40.',
 notes='''<p>The three steps can now be read as one model:</p>'''+eq('Node values x → edge differences e = Ax,<br>edge differences e → edge currents y = Ce,<br>edge currents y → node balance Aᵀy.')+'''
<p>A and Aᵀ come from the graph. C contains the edge coefficients. The final equation is a conservation law. This structure is common in equilibrium problems.</p>
<div class="table-scroll"><table class="case-table"><thead><tr><th>Space</th><th>Network meaning</th><th>Dimension</th></tr></thead><tbody>
<tr data-space="column"><td>C(A) ⊂ R⁵</td><td>Edge differences satisfying the two loop constraints</td><td>3</td></tr>
<tr data-space="null"><td>N(A) ⊂ R⁴</td><td>Constant node potentials</td><td>1</td></tr>
<tr data-space="row"><td>C(Aᵀ) ⊂ R⁴</td><td>Zero-sum node vectors</td><td>3</td></tr>
<tr data-space="left"><td>N(Aᵀ) ⊂ R⁵</td><td>Conserved loop currents</td><td>2</td></tr>
</tbody></table></div>
<p>The complementary dimensions are 3 + 1 = 4 for node vectors and 3 + 2 = 5 for edge vectors. The columns and rows now have concrete meanings tied to one network.</p>
<aside class="reading-note"><strong>Four-space summary added.</strong> This table gathers the spaces computed through the lecture. Edge-difference vectors satisfy z₁ᵀe = z₂ᵀe = 0; the two independent constraints leave dimension 3, exactly C(A).</aside>'''),
dict(id='sources-and-grounding', start=2681.11, title='Sources produce AᵀCAx = f',
 deck='Balance the source vector, then choose a potential reference.',
 figure='15-source-equation.svg', frame=15, frameTime=2785, kind='Blackboard source equation with worked example',
 caption='Combining e = Ax, y = Ce, and Aᵀy = f gives AᵀCAx = f. The numerical unit-conductance example is an editorial check of dimensions, source balance, and grounding. Board reference: 46:25.',
 notes='''<p>Without a driving source, a passive network has no reason to sustain a nonzero steady current. The lecture introduces external currents at nodes, changing the balance equation to Aᵀy = f. Combining the three steps gives</p>'''+eq('AᵀCAx = f.')+'''
<p>In this algebraic convention, Aᵀy is net inflow along the network edges. Thus f is that net inflow, balanced by external extraction; a prescribed external injection has the opposite sign. The signed electrical convention described earlier determines the corresponding physical source sign.</p>
<p>A necessary condition is</p>'''+eq('f₁ + f₂ + f₃ + f₄ = 0.')+'''
<p>It follows by multiplying on the left by the all-ones row, because A times the all-ones column is zero. A steady network cannot create net current internally.</p>
<p>For a concrete algebraic check, take C = I and fix x₄ = 0. Then</p>'''+math('<mi>x</mi><mo>=</mo>'+mat([[5],[4],[3],[0]])+'<mo>,</mo><mspace width=".7em"/><mi>e</mi><mo>=</mo><mi>y</mi><mo>=</mo>'+mat([[-1],[-1],[-2],[-5],[-3]])+'<mo>,</mo><mspace width=".7em"/><mi>f</mi><mo>=</mo>'+mat([[8],[0],[0],[-8]]),'For unit conductances x=[5;4;3;0] gives e=y=[-1;-1;-2;-5;-3] and f=[8;0;0;-8].')+'''
<p>These values satisfy e = Ax and Aᵀy = f, and the source entries sum to zero. Adding a constant to x gives the same e, y, and f. Grounding removes precisely that freedom.</p>
<aside class="reading-note"><strong>Worked example added.</strong> The lecture derives the source equation without these numerical values. For positive conductances and a connected graph, the zero-sum condition is also sufficient; the grounded system has a unique solution.</aside>'''),
dict(id='symmetric-network-matrix', start=2829.19, title='AᵀCA is symmetric, with constants in its nullspace',
 deck='For unit conductances it is the graph Laplacian AᵀA.',
 figure='16-network-laplacian.svg', frame=16, frameTime=2850, kind='Blackboard closing question with explicit matrix',
 caption='The lecture ends by observing that AᵀA is symmetric. The displayed Laplacian and energy identity are editorial expansions for the same graph. Board reference: 47:30.',
 notes='''<p>Strang’s final question is what we know about AᵀCA, or even AᵀA. For diagonal C, Cᵀ = C, so</p>'''+eq('(AᵀCA)ᵀ = AᵀCᵀA = AᵀCA.')+'''
<p>With unit conductances, the matrix is</p>'''+typed('<mi>L</mi><mo>=</mo><msup><mi>A</mi><mi>T</mi></msup><mi>A</mi>',L,'L=A transpose A has rows [3,-1,-1,-1], [-1,2,-1,0], [-1,-1,3,-1], [-1,0,-1,2].')+'''
<p>The diagonal entry counts edges touching a node. An off-diagonal −1 records a connection between that pair of nodes. Every row sums to zero, so L is singular: L(1, 1, 1, 1)ᵀ = 0.</p>
<p>For positive conductances,</p>'''+eq('xᵀAᵀCAx = (Ax)ᵀC(Ax)<br>= ∑ₖ cₖ(x_head(k) − x_tail(k))² ≥ 0.')+'''
<p>This proves positive semidefiniteness. Equality requires every edge difference to be zero; connectedness then forces x to be constant. Grounding one node leaves a positive definite three-by-three system.</p>
<aside class="reading-note"><strong>Beyond the closing question.</strong> The lecture states symmetry. The explicit Laplacian, nullspace, and energy argument develop that observation and explain why grounding makes the final equilibrium problem uniquely solvable.</aside>'''),
]

def figure(ch, number):
    uri = image_uri(FIGURES/ch['figure'])
    ref = image_uri(ROOT/f'sources/lecture-12-frames/frame-{ch["frame"]:02}.png')
    return f'''<figure class="board-figure"><div class="figure-heading"><span>FIGURE {number:02} · {ch['kind']}</span><a href="{uri}" download="{ch['figure']}" aria-label="Download figure {number} as SVG">SVG ↓</a></div><img class="redraw" src="{uri}" alt="{escape(ch['caption'], quote=True)}"><figcaption>{ch['caption']}</figcaption><details class="source-reference"><summary>Compare with the original board · {stamp(ch['frameTime'])}</summary><img src="{ref}" alt="Original lecture board at {stamp(ch['frameTime'])}" loading="lazy"><p>Unaltered frame from the original MIT OpenCourseWare lecture. Network connections, edge numbering, and matrix entries follow the board. Added proofs, component-count qualifications, sign conventions, and worked calculations are identified in the study text.</p></details></figure>'''

def main():
    nav, sections, count = [], [], 0
    for i, ch in enumerate(CHAPTERS):
        end = CHAPTERS[i+1]['start'] if i+1 < len(CHAPTERS) else LECTURE['duration']+.001
        cues = [c for c in LECTURE['cues'] if ch['start'] <= c['start'] < end]
        count += len(cues)
        nav.append(f'<a href="#{ch["id"]}"><span>{i+1:02}</span>{ch["title"]}</a>')
        sections.append(f'''<section class="chapter" id="{ch['id']}" aria-labelledby="heading-{ch['id']}"><header class="chapter-header"><div class="chapter-meta">SECTION {i+1:02}<span>{stamp(ch['start'])}–{stamp(end)}</span></div><h2 id="heading-{ch['id']}">{ch['title']}</h2><p class="deck">{ch['deck']}</p></header><div class="study-text">{ch['notes']}</div>{figure(ch, i+1)}{transcript(ch, cues, end)}</section>''')
    assert count == len(LECTURE['cues'])
    page = (ROOT/'web/lecture-12-book.html').read_text()
    page = page.replace('__CHAPTER_NAV__', '\n'.join(nav)).replace('__BOOK_CHAPTERS__', '\n'.join(sections)).replace('__CAPTION_HASH__', LECTURE['captionSha256'])
    from book_video import add_section_video
    page = add_section_video(page, LECTURE)
    (ROOT/'lecture-12-book.html').write_text(page)
    manifest = dict(title=LECTURE['title'], source=LECTURE['url'], video=LECTURE['videoUrl'], captionSource=LECTURE['captionUrl'], captionSha256=LECTURE['captionSha256'], cueCount=count, chapters=[{k:v for k,v in ch.items() if k != 'notes'} for ch in CHAPTERS])
    (ROOT/'book/lecture-12/manifest.json').write_text(json.dumps(manifest, indent=2))
    print(f'Built lecture-12-book.html: {len(page.encode()):,} bytes; {len(CHAPTERS)} sections, {count} verbatim cues.')

if __name__ == '__main__':
    main()
