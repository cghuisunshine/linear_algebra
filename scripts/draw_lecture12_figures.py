#!/usr/bin/env python3
"""Recreate Lecture 12's incidence matrix, loop currents, and network model."""
from pathlib import Path
from math import hypot
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1]/'book/lecture-12/figures'
d.OUT.mkdir(parents=True, exist_ok=True)
text, matrix, line, save = d.text, d.matrix, d.line, d.save
GREEN, GOLD, BLUE, INK, MUTED = d.GREEN, d.GOLD, d.BLUE, d.INK, d.MUTED
A = [[-1,1,0,0],[0,-1,1,0],[-1,0,1,0],[-1,0,0,1],[0,0,-1,1]]
AT = [list(col) for col in zip(*A)]
EDGES = [(1,2),(2,3),(1,3),(1,4),(3,4)]

def heading(s): return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=29,color=GREEN): return text(400,y,s,size,color,'middle')
def rule(y): return line(35,y,765,y,MUTED,.7)

def network(cx=400,cy=350,scale=1,selected=None,values=None,potentials=None,tree=False):
    """Preserve the lecture's topology and reference arrows in every drawing."""
    base={1:(-240,0),2:(0,-240),3:(240,0),4:(0,240)}
    pts={i:(cx+scale*x,cy+scale*y) for i,(x,y) in base.items()}
    offsets={1:(-24,-10),2:(24,-10),3:(0,-22),4:(-24,22),5:(24,22)}
    body='<g data-network="lecture-12">'
    for k,(tail,head) in enumerate(EDGES,1):
        x1,y1=pts[tail];x2,y2=pts[head];length=hypot(x2-x1,y2-y1)
        radius=26*scale;ux=(x2-x1)/length;uy=(y2-y1)/length
        color=GREEN if selected is None or k in selected else '#c9cec3'
        if selected is not None and k in selected:color=BLUE if not tree else GREEN
        width=3.2 if selected is None or k in selected else 1.4
        edge=line(x1+radius*ux,y1+radius*uy,x2-radius*ux,y2-radius*uy,color,width*scale,arrow=True)
        # The shared helper defines markers only for the palette colors.
        if color=='#c9cec3':edge=edge.replace(' marker-end="url(#arrow-c9cec3)"','')
        body+=edge.replace('<line ',f'<line data-edge="{k}" data-tail="{tail}" data-head="{head}" ')
        dx,dy=offsets[k]
        label=f'e{k}' if values is None else f'y{k} = {values[k-1]}'
        body+=text((x1+x2)/2+dx*scale,(y1+y2)/2+dy*scale,label,23*scale,color,'middle')
    for i,(x,y) in pts.items():
        body+=f'<circle data-node="{i}" cx="{x}" cy="{y}" r="{24*scale}" fill="#fffef9" stroke="{GREEN}" stroke-width="{2.4*scale}"/>'
        body+=text(x,y+8*scale,str(i),25*scale,GREEN,'middle')
        if potentials is not None:
            dx=50*scale if i==3 else -50*scale if i==1 else 0
            dy=-38*scale if i==2 else 53*scale if i==4 else 7*scale
            body+=text(x+dx,y+dy,potentials[i-1],24*scale,GOLD,'middle')
    return body+'</g>'

def graph():
    b=heading('FOUR NODES, FIVE EDGES · FIX A REFERENCE DIRECTION')
    b+=network()
    b+=c(685,'m = 5 edges; n = 4 nodes',32)
    b+=c(748,'The arrows define signs; negative flow runs against an arrow.',23,MUTED)
    save('01-directed-network.svg','The lecture network with five numbered edges','The arrows are edge 1 from 1 to 2, edge 2 from 2 to 3, edge 3 from 1 to 3, edge 4 from 1 to 4, and edge 5 from 3 to 4. The connections and numbering follow the lecture, with a new diamond layout.',b,795)

def incidence():
    b=heading('INCIDENCE MATRIX · ONE ROW PER EDGE, ONE COLUMN PER NODE')
    for j in range(4):b+=text(260+65*j,110,f'node {j+1}',20,GOLD,'middle')
    b+=matrix(220,144,A,cell=65,size=32,color=GREEN)
    for i,(u,v) in enumerate(EDGES,1):b+=text(154,176+41*(i-1),f'e{i}: {u} → {v}',22,BLUE,'end')
    b+=rule(407)+c(476,'Tail: −1       Head: +1',33)
    b+=c(547,'Every row has two nonzero entries.',27,BLUE)
    b+=c(617,'Every row sums to zero.',29,GOLD)
    b+=c(688,'2m = 10 nonzeros in this 5 × 4 matrix.',26)
    save('02-incidence-matrix.svg','The five by four incidence matrix','A has rows [-1,1,0,0], [0,-1,1,0], [-1,0,1,0], [-1,0,0,1], [0,0,-1,1]. Every edge row has minus one at its tail and plus one at its head. There are ten nonzeros and every row sums to zero.',b,740)

def dependence():
    b=heading('A LOOP GIVES A SIGNED ROW DEPENDENCE')
    b+=network(cy=310,scale=.72,selected={1,2,3})
    b+=c(550,'a₁ + a₂ − a₃ = 0',35)
    b+=c(615,'(−1, 1, 0, 0) + (0, −1, 1, 0)',27,BLUE)
    b+=c(666,'= (−1, 0, 1, 0)',29,BLUE)
    b+=c(735,'At the intermediate node, +1 and −1 cancel.',25,GOLD)
    save('03-loop-dependence.svg','A triangle gives a dependence among incidence rows','The first two rows add to the third. Following edges one and two takes node one to node three, as does edge three. Traversing the triangle gives signed coefficients one, one, minus one, zero, zero.',b,785)

def differences():
    b=heading('MULTIPLY BY A · A DISCRETE DIFFERENCE OPERATOR')
    b+=text(160,185,'Ax =',34,GREEN)
    b+=matrix(310,95,[['x₂ − x₁'],['x₃ − x₂'],['x₃ − x₁'],['x₄ − x₁'],['x₄ − x₃']],cell=210,size=32,color=GREEN)
    b+=c(396,'head potential − tail potential',31,BLUE)+rule(439)
    b+=c(507,'Not every e ∈ R⁵ can equal Ax.',29)
    b+=c(571,'e₁ + e₂ − e₃ = 0',30,GOLD)
    b+=c(630,'e₃ − e₄ + e₅ = 0',30,GOLD)
    b+=c(700,'Potential differences telescope around each loop.',25,MUTED)
    save('04-potential-differences.svg','Ax computes signed edge differences','For node potentials x1 through x4, Ax gives x2-x1, x3-x2, x3-x1, x4-x1, and x4-x3. The possible edge vectors obey e1+e2-e3=0 and e3-e4+e5=0, because differences cancel around loops.',b,750)

def constants():
    b=heading('ZERO DIFFERENCES · ONE CONSTANT ON A CONNECTED GRAPH')
    b+=network(cy=310,scale=.67,potentials=['c','c','c','c'])
    b+=c(550,'Ax = 0 ⇔ x = c(1, 1, 1, 1)ᵀ',33)
    b+=c(614,'dim N(A) = 1; rank A = 4 − 1 = 3',29,BLUE)
    b+=c(683,'Adding the same constant changes no edge difference.',25,GOLD)
    b+=c(745,'With c components: dim N(A) = c, rank A = n − c.',23,MUTED)
    save('05-constant-nullspace.svg','Constant node values form the nullspace','In the connected example Ax=0 forces all four potentials equal, so the nullspace has basis (1,1,1,1) and rank is three. For a graph with c connected components, each component has its own constant and rank is n-c.',b,795)

def grounding():
    b=heading('GROUND NODE 4 · REMOVE ONE POTENTIAL COORDINATE')
    b+=c(110,'Set x₄ = 0.',34)
    b+=text(145,269,'A_g =',32,GREEN)+matrix(300,163,[r[:3] for r in A],cell=70,size=32,color=GREEN)
    b+=c(461,'5 × 3, rank 3',35,BLUE)
    b+=c(528,'A_g u = 0 ⇒ (u₁, u₂, u₃, 0)ᵀ ∈ N(A)',26)
    b+=c(587,'Constant and zero at node 4 ⇒ zero everywhere.',26,GOLD)
    b+=c(662,'The three remaining columns are independent.',27)
    b+=c(725,'Ground one node per component if the graph is disconnected.',23,MUTED)
    save('06-grounding.svg','Grounding removes the constant ambiguity','Set potential x4 to zero and delete column four. The resulting matrix has rows [-1,1,0], [0,-1,1], [-1,0,1], [-1,0,0], [0,0,-1]. It has full column rank three because its null vector would extend to a constant vector with fourth entry zero.',b,775)

def transpose():
    b=heading('TRANSPOSE · FIVE EDGE CURRENTS BECOME FOUR NODE BALANCES')
    b+=c(109,'Aᵀ is 4 × 5',34)
    b+=matrix(180,161,AT,cell=82,size=32,color=GREEN)
    b+=c(425,'Aᵀ: R⁵ → R⁴',34,BLUE)+rule(469)
    b+=c(540,'rank Aᵀ = rank A = 3',33)
    b+=c(611,'dim N(Aᵀ) = 5 − 3 = 2',33,GOLD)
    b+=c(690,'Two independent balanced current patterns are needed.',25,MUTED)
    save('07-transpose.svg','The transpose of the incidence matrix','A transpose has rows [-1,0,-1,-1,0], [1,-1,0,0,0], [0,1,1,0,-1], [0,0,0,1,1]. It maps five currents to four node balances. Its rank is three and its nullspace dimension is two.',b,740)

def ohm():
    b=heading('TOPOLOGY AND MATERIAL COEFFICIENTS PLAY DIFFERENT ROLES')
    b+=c(115,'x: node potentials',31)
    b+=line(400,145,400,195,GREEN,2,arrow=True)+text(445,180,'A',28,GREEN)
    b+=c(254,'e = Ax: edge differences',31,BLUE)
    b+=line(400,285,400,335,BLUE,2,arrow=True)+text(445,320,'C',28,BLUE)
    b+=c(395,'y = Ce: edge currents',31,GOLD)
    b+=rule(447)+c(513,'C = diag(c₁, c₂, c₃, c₄, c₅)',30)
    b+=c(576,'cₖ = 1/Rₖ > 0',31,BLUE)
    b+=c(645,'A records connections; C records edge coefficients.',25)
    b+=c(712,'Lecture schematic; signed voltage/current conventions matter.',22,MUTED)
    save('08-ohms-law.svg','The lecture schematic links differences to currents','A maps four node values to five signed differences. The diagonal matrix C applies an edge conductance to each difference, producing the lecture schematic y=Ce. The study note distinguishes this from the passive tail-to-head current convention, where y=-CAx for ordinary voltage.',b,760)

def balance():
    b=heading('KIRCHHOFF’S CURRENT LAW · EACH NODE HAS ZERO NET INFLOW')
    for y,label,formula in [(125,'Node 1','−y₁ − y₃ − y₄ = 0'),(235,'Node 2','y₁ − y₂ = 0'),(345,'Node 3','y₂ + y₃ − y₅ = 0'),(455,'Node 4','y₄ + y₅ = 0')]:
        b+=text(105,y,label,27,BLUE)+text(330,y,formula,31,GREEN)
    b+=rule(507)+c(576,'Incoming = outgoing',34,GOLD)
    b+=c(645,'The four equations sum to zero.',28)
    b+=c(714,'Only three balances are independent.',27,BLUE)
    save('09-current-balance.svg','Four node balance equations','A transpose y=0 gives minus y1 minus y3 minus y4=0, y1-y2=0, y2+y3-y5=0, and y4+y5=0. Each edge contributes once with each sign, so the four equations have one dependence and rank three.',b,765)

def loops():
    b=heading('TWO TRIANGLE CIRCULATIONS · A BASIS FOR THE CYCLE SPACE')
    b+=text(205,110,'z₁',32,GREEN,'middle')+text(595,110,'z₂',32,BLUE,'middle')
    b+=network(cx=205,cy=300,scale=.55,selected={1,2,3},values=['1','1','−1','0','0'])
    b+=network(cx=595,cy=300,scale=.55,selected={3,4,5},values=['0','0','1','−1','1'])
    b+=matrix(155,505,[[1],[1],[-1],[0],[0]],cell=70,size=29,color=GREEN)
    b+=matrix(545,505,[[0],[0],[1],[-1],[1]],cell=70,size=29,color=BLUE)
    b+=c(770,'Aᵀz₁ = Aᵀz₂ = 0; the two vectors are independent.',25)
    b+=c(829,'Arrows are reference directions; negative values reverse flow.',22,MUTED)
    save('10-loop-basis.svg','Two independent triangle current vectors','The first loop has edge currents (1,1,-1,0,0); the second has (0,0,1,-1,1). The displayed arrows retain the network reference directions, while negative currents run against them. Both vectors have zero node balance and form the two-dimensional cycle-space basis.',b,875)

def outer_loop():
    b=heading('THE OUTSIDE LOOP · ADD TWO CURRENTS AND CANCEL THE SHARED EDGE')
    b+=network(cy=300,scale=.77,selected={1,2,4,5},values=['1','1','0','−1','1'])
    b+=c(566,'(1, 1, −1, 0, 0)ᵀ + (0, 0, 1, −1, 1)ᵀ',28)
    b+=c(628,'= (1, 1, 0, −1, 1)ᵀ',32,BLUE)
    b+=c(696,'Edge 3 carries −1 + 1 = 0.',29,GOLD)
    b+=c(758,'A third loop exists, but it adds no independent direction.',24,MUTED)
    save('11-outer-loop.svg','The outside loop is the sum of the triangle loops','The outside circulation follows edges one and two, then five, then edge four in reverse. It equals z1+z2=(1,1,0,-1,1). Contributions on the shared third edge cancel. A third distinct cycle does not increase the cycle-space dimension.',b,805)

def tree():
    b=heading('PIVOT EDGES 1, 2, 4 · THREE INDEPENDENT INCIDENCE ROWS')
    b+=network(cy=300,scale=.76,selected={1,2,4},tree=True)
    b+=c(563,'A spanning tree: connected and acyclic.',30)
    b+=c(628,'4 nodes; 3 independent edges',30,BLUE)
    b+=c(695,'Adding edge 3 or edge 5 creates a fundamental cycle.',24,GOLD)
    b+=c(761,'An acyclic graph may be a forest; a tree is also connected.',23,MUTED)
    save('12-spanning-tree.svg','A spanning tree uses edges one two and four','The selected edges connect all four nodes without a cycle. They correspond to pivot columns one, two, and four of A transpose. The omitted edges are faint context. Every additional edge gives a fundamental cycle. A disconnected acyclic graph is a forest.',b,810)

def euler():
    b=heading('INDEPENDENT CYCLE COUNT · RANK–NULLITY MEETS THE GRAPH')
    b+=c(122,'ℓ = dim N(Aᵀ) = m − r',35)
    b+=c(194,'Connected: r = n − 1',31,BLUE)
    b+=c(281,'n − m + ℓ = 1',43,GOLD)+rule(332)
    b+=c(402,'4 − 5 + 2 = 1',36)
    b+=c(475,'5 − 7 + 3 = 1',36,BLUE)+rule(523)
    b+=c(592,'c connected components: n − m + ℓ = c',28)
    b+=c(656,'ℓ counts independent cycles, not all distinct loops.',25,GOLD)
    b+=c(720,'No planar drawing is needed for this cycle-space identity.',23,MUTED)
    save('13-euler-count.svg','Euler count in terms of independent cycles','The cycle dimension is m-r. A connected incidence matrix has rank n-1, giving n-m+ell=1. The lecture examples give 4-5+2=1 and 5-7+3=1. With c components the right side is c. The count concerns independent cycles and needs no planar embedding.',b,770)

def framework():
    b=heading('THE THREE STEPS · CONNECTIONS, EDGE RESPONSE, AND BALANCE')
    rows=[(120,'x ∈ R⁴','node potentials',GREEN),(285,'e = Ax ∈ R⁵','edge differences',BLUE),(450,'y = Ce ∈ R⁵','edge currents',GOLD),(615,'Aᵀy ∈ R⁴','net node inflow',GREEN)]
    for i,(y,formula,label,color) in enumerate(rows):
        b+=text(300,y,formula,32,color,'middle')+text(630,y,label,23,color,'middle')
        if i<3:
            b+=line(300,y+25,300,y+95,color,2,arrow=True)+text(345,y+70,['A','C','Aᵀ'][i],26,color)
    b+=c(730,'Topology A → material law C → conservation Aᵀ',27)
    save('14-network-framework.svg','The complete network framework','The incidence map A takes four potentials to five differences; the diagonal law C takes differences to five currents; the transpose A transpose takes currents to four node balances. Topology, material response, and conservation supply the three steps.',b,780)

def sources():
    b=heading('ADD SOURCES · COMBINE THE THREE STEPS INTO ONE EQUATION')
    b+=c(116,'e = Ax;    y = Ce;    Aᵀy = f',31)
    b+=c(203,'AᵀCAx = f',43,BLUE)+c(280,'Necessarily ∑ᵢ fᵢ = 0.',29,GOLD)+rule(325)
    for x,label,values,color in [(80,'x',[[5],[4],[3],[0]],GREEN),(340,'e = y',[[-1],[-1],[-2],[-5],[-3]],BLUE),(600,'f',[[8],[0],[0],[-8]],GOLD)]:
        b+=text(x+37,391,label,29,color,'middle')+matrix(x,430,values,cell=60,size=30,color=color)
    b+=c(706,'C = I; ground x₄ = 0. The source entries sum to zero.',25)
    b+=c(765,'Numerical algebraic example added to the lecture.',23,MUTED)
    save('15-source-equation.svg','A source equation and a checked grounded example','Combining e=Ax, y=Ce, and A transpose y=f gives A transpose C A x=f. With C=I and x=(5,4,3,0), the edge vector is (-1,-1,-2,-5,-3) and the node balance is f=(8,0,0,-8). The source balances and the fourth potential is grounded. These values are editorial.',b,815)

def laplacian():
    L=[[3,-1,-1,-1],[-1,2,-1,0],[-1,-1,3,-1],[-1,0,-1,2]]
    b=heading('THE CLOSING QUESTION · AᵀA IS A SYMMETRIC GRAPH LAPLACIAN')
    b+=c(113,'L = AᵀA',36)
    b+=matrix(215,165,L,cell=90,size=34,color=GREEN)
    b+=c(420,'Lᵀ = L;    L(1, 1, 1, 1)ᵀ = 0',31,BLUE)+rule(465)
    b+=c(535,'xᵀAᵀCAx = (Ax)ᵀC(Ax) ≥ 0',31)
    b+=c(600,'Positive conductances → positive semidefinite.',25,GOLD)
    b+=c(665,'Connected + grounded → positive definite.',27,BLUE)
    b+=c(731,'The explicit matrix and energy argument expand the lecture.',23,MUTED)
    save('16-network-laplacian.svg','The explicit Laplacian and its energy identity','A transpose A is [3,-1,-1,-1;-1,2,-1,0;-1,-1,3,-1;-1,0,-1,2]. It is symmetric with every row sum zero. For positive diagonal C, x transpose A transpose C A x is a sum of nonnegative weighted squared edge differences. In a connected graph only constants have zero energy; grounding leaves positive definiteness.',b,780)

if __name__ == '__main__':
    for f in [graph,incidence,dependence,differences,constants,grounding,transpose,ohm,balance,loops,outer_loop,tree,euler,framework,sources,laplacian]:
        f()
    print(f'Redrew 16 Lecture 12 figures in {d.OUT}')
