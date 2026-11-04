#!/usr/bin/env python3
"""Draw Lecture 11's matrix bases, outer products, and illustrative graphs."""
from pathlib import Path
from math import sin, cos, pi
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1]/'book/lecture-11/figures'
d.OUT.mkdir(parents=True, exist_ok=True)
text, matrix, line, dot, save = d.text, d.matrix, d.line, d.dot, d.save
GREEN, GOLD, BLUE, INK, MUTED = d.GREEN, d.GOLD, d.BLUE, d.INK, d.MUTED

def heading(s): return text(35, 40, s, 13, MUTED, cls='small')
def c(y, s, size=29, color=GREEN): return text(400, y, s, size, color, 'middle')
def rule(y): return line(35, y, 765, y, MUTED, .7)
def unit(i, j): return [[int(a == i and b == j) for b in range(3)] for a in range(3)]

def matrix_space():
    b = heading('MATRICES AS VECTORS · KEEP THE TWO LINEAR OPERATIONS')
    b += c(111, 'M = all real 3 × 3 matrices', 34)
    b += matrix(295, 160, [['a','b','c'],['d','e','f'],['g','h','i']], cell=65, size=32, color=GREEN)
    b += rule(342)
    for x, title, form, color in [(215,'Symmetric S','Pᵀ = P',BLUE),(585,'Upper triangular U','pᵢⱼ = 0 when i > j',GOLD)]:
        b += text(x, 412, title, 28, color, 'middle')+text(x, 472, form, 26, color, 'middle')
    b += c(563, 'Add: P + Q.    Scale: cP.', 30)
    b += c(623, 'The zero vector is the zero matrix.', 25, BLUE)
    b += c(680, 'A product PQ is not a vector-space requirement.', 24, MUTED)
    save('01-matrix-space.svg','Matrices can be vectors','All real three by three matrices form a vector space under entrywise addition and scalar multiplication. Symmetric matrices and upper triangular matrices are subspaces. A product of two matrices is additional structure.',b,725)

def coordinate_basis():
    b = heading('NINE SEPARATE ENTRY POSITIONS · NINE BASIS MATRICES')
    for i in range(3):
        for j in range(3):
            x=65+j*250; y=100+i*190
            b += text(x+80,y-12,f'E{str(i+1).translate(str.maketrans("123","₁₂₃"))}{str(j+1).translate(str.maketrans("123","₁₂₃"))}',25,GREEN,'middle')
            b += matrix(x,y,unit(i,j),cell=47,size=24,color=GREEN)
    b += c(718,'Every entry is one independent coefficient.',27,BLUE)
    b += c(778,'dim M = 3 × 3 = 9',33,GOLD)
    save('02-coordinate-basis.svg','The nine coordinate matrices Eij','Each of nine matrices has one 1 in its indicated row and column and zeros elsewhere. Multiplying each by the corresponding entry of P and adding reconstructs P uniquely, proving spanning and independence.',b,825)

def symmetric_basis():
    b = heading('SYMMETRIC BASIS · THREE SINGLE ENTRIES AND THREE PAIRS')
    basis=[unit(0,0),unit(1,1),unit(2,2)]
    names=['E₁₁','E₂₂','E₃₃','E₁₂ + E₂₁','E₁₃ + E₃₁','E₂₃ + E₃₂']
    for i,j in [(0,1),(0,2),(1,2)]:
        a=unit(i,j);a[j][i]=1;basis.append(a)
    for k,(name,values) in enumerate(zip(names,basis)):
        x=65+(k%3)*250;y=110+(k//3)*230;color=GREEN if k<3 else BLUE
        b+=text(x+80,y-20,name,25,color,'middle')+matrix(x,y,values,cell=47,size=25,color=color)
    b+=rule(533)+c(600,'Each mirrored pair uses one coefficient.',28,BLUE)
    b+=c(669,'dim S = 3 + 3 = 6',35,GOLD)
    b+=c(733,'Three ambient basis members alone cannot span S.',23,MUTED)
    save('03-symmetric-basis.svg','Six basis matrices for symmetric matrices','The basis contains E11, E22, E33, and the three mirrored pairs E12+E21, E13+E31, E23+E32. The three diagonal entries and three off-diagonal pairs can be chosen independently. Only the diagonal coordinate matrices belong to the ambient standard basis.',b,780)

def triangular_basis():
    b=heading('UPPER TRIANGULAR · SIX FREE POSITIONS, THREE FIXED ZEROS')
    b+=matrix(280,100,[['a','b','c'],[0,'d','e'],[0,0,'f']],cell=75,size=36,color=GREEN)
    b+=c(303,'a, b, c, d, e, f are independent choices.',27,BLUE)+rule(350)
    b+=c(415,'E₁₁, E₁₂, E₁₃, E₂₂, E₂₃, E₃₃',30)
    b+=c(484,'Each basis matrix controls one allowed entry.',26,BLUE)
    b+=c(566,'dim U = 6',38,GOLD)
    b+=c(640,'Equal dimensions do not imply S = U.',28)
    save('04-triangular-basis.svg','Six coordinate matrices span the upper triangular subspace','Upper triangular matrices have three zeros below the diagonal and six freely chosen remaining entries. E11, E12, E13, E22, E23, E33 form a basis. Both U and S have dimension six but they are different subspaces.',b,690)

def intersection():
    b=heading('INTERSECTION · IMPOSE BOTH CONDITIONS')
    b+=text(205,110,'Symmetric',29,BLUE,'middle')+text(595,110,'Upper triangular',29,GREEN,'middle')
    b+=matrix(95,155,[['a','b','c'],['b','d','e'],['c','e','f']],cell=65,size=31,color=BLUE)
    b+=matrix(485,155,[['a','b','c'],[0,'d','e'],[0,0,'f']],cell=65,size=31,color=GREEN)
    b+=line(235,305,345,375,MUTED,2,arrow=True)+line(565,305,455,375,MUTED,2,arrow=True)
    b+=c(418,'Both conditions force b = c = e = 0.',27,GOLD)
    b+=matrix(300,460,[['a',0,0],[0,'d',0],[0,0,'f']],cell=60,size=31,color=GOLD)
    b+=c(663,'S ∩ U = D;     dim D = 3',33)
    save('05-intersection.svg','Symmetric and upper triangular means diagonal','A symmetric matrix has matching off-diagonal pairs. Requiring zeros below the diagonal forces the matching entries above to zero. Their intersection is the diagonal subspace, with three independent diagonal entries.',b,710)

def union_sum():
    b=heading('UNION VERSUS SUM · CHECK ADDITION ACROSS THE TWO SPACES')
    for x,label,values,color in [(65,'P ∈ S',[[0,1,0],[1,0,0],[0,0,0]],BLUE),(305,'Q ∈ U',[[0,1,0],[0,0,0],[0,0,0]],GREEN),(545,'P + Q',[[0,2,0],[1,0,0],[0,0,0]],GOLD)]:
        b+=text(x+80,110,label,28,color,'middle')+matrix(x,150,values,cell=48,size=28,color=color)
    b+=text(270,220,'+',28,MUTED)+text(510,220,'=',28,MUTED)
    b+=c(366,'P + Q is neither symmetric nor upper triangular.',26,GOLD)
    b+=c(425,'S ∪ U fails closure under addition.',29)+rule(469)
    b+=c(533,'S + U = {s + u : s ∈ S, u ∈ U}',30,BLUE)
    b+=c(600,'(s₁ + u₁) + (s₂ + u₂) = (s₁ + s₂) + (u₁ + u₂)',25)
    b+=c(660,'The sum includes every cross-space addition.',25,MUTED)
    save('06-union-and-sum.svg','An explicit failure of union closure','P has symmetric off-diagonal ones; Q has only the upper off-diagonal one. P+Q has upper entry two and lower entry one, so lies in neither S nor U. The sum S+U includes these results and is closed under addition and scalar multiplication.',b,710)

def decomposition():
    b=heading('A CONSTRUCTIVE DECOMPOSITION · S + U IS ALL OF M')
    b+=text(100,155,'P =',31,GREEN)+matrix(280,95,[['a','b','c'],['d','e','f'],['g','h','i']],cell=75,size=33,color=GREEN)
    b+=c(297,'Match the lower triangle with a symmetric matrix.',25,BLUE)
    b+=text(205,371,'s ∈ S',30,BLUE,'middle')+matrix(105,410,[[0,'d','g'],['d',0,'h'],['g','h',0]],cell=60,size=31,color=BLUE)
    b+=text(411,480,'+',35,MUTED,'middle')
    b+=text(600,371,'u ∈ U',30,GOLD,'middle')+matrix(465,410,[['a','b−d','c−g'],[0,'e','f−h'],[0,0,'i']],cell=85,size=27,color=GOLD)
    b+=c(621,'P = s + u',34)+c(688,'Move any diagonal matrix from one summand to the other.',23,MUTED)
    save('07-sum-decomposition.svg','Every matrix is symmetric plus upper triangular','For P=[a,b,c;d,e,f;g,h,i], let s=[0,d,g;d,0,h;g,h,0] and u=[a,b-d,c-g;0,e,f-h;0,0,i]. Then P=s+u. The symmetric part copies the lower triangle. Diagonal matrices may be transferred between summands, so the decomposition is not unique.',b,740)

def dimensions():
    b=heading('DIMENSION OF A SUM · COUNT SHARED DIRECTIONS ONLY ONCE')
    b+=c(135,'dim S + dim U',38)
    b+=c(202,'=',35,MUTED)
    b+=c(271,'dim(S ∩ U) + dim(S + U)',36,BLUE)
    b+=rule(327)+c(422,'6 + 6 = 3 + 9',49,GOLD)
    for x,title,caption,color in [(200,'3 shared','Diagonal directions',GOLD),(600,'9 in the sum','All matrix directions',GREEN)]:
        b+=text(x,530,title,31,color,'middle')+text(x,579,caption,23,MUTED,'middle')
    b+=c(673,'The shared diagonal basis would otherwise be counted twice.',23,BLUE)
    save('08-dimension-formula.svg','The dimension formula for sum and intersection','For finite-dimensional subspaces, dim S plus dim U equals dim their intersection plus dim their sum. Here six plus six equals three plus nine. Subtract the three shared diagonal directions from the twelve-direction count.',b,725)

def functions():
    b=heading('FUNCTIONS AS VECTORS · THE NULLSPACE OF L(y) = y″ + y')
    b+=c(112,'y″ + y = 0',35)+c(178,'y(x) = a cos x + b sin x',33,BLUE)
    def pt(x,y):return 85+x*95,390-y*95
    b+=line(65,390,735,390,MUTED,1.5,arrow=True)+line(85,515,85,260,MUTED,1.5,arrow=True)
    for label,f,color in [('cos x',cos,GREEN),('sin x',sin,BLUE)]:
        coords=[pt(2*pi*i/180,f(2*pi*i/180)) for i in range(181)]
        b+='<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in coords)+f'" fill="none" stroke="{color}" stroke-width="3"/>'
    for x,label in [(0,'0'),(pi,'π'),(2*pi,'2π')]:
        px,py=pt(x,0);b+=text(px,py+27,label,19,MUTED,'middle')
    b+=text(745,416,'x',21,MUTED)+text(70,302,'1',19,MUTED,'end')+text(70,492,'−1',19,MUTED,'end')
    b+=text(260,558,'cos x',27,GREEN,'middle')+text(540,558,'sin x',27,BLUE,'middle')
    b+=c(630,'Two independent functions span the solution space.',25)
    b+=c(694,'Dimension 2, even though each vector is a function.',25,GOLD)
    save('09-function-space.svg','Sine and cosine form a function-space basis','Curves show cosine and sine over zero to two pi. Each solves y double prime plus y equals zero; all real solutions are a cosine plus b sine. The functions are independent, giving dimension two. The curves are editorial illustrations.',b,745)

def rank_one():
    b=heading('OUTER PRODUCT · A TWO-BY-THREE RANK-ONE MATRIX')
    b+=matrix(260,95,[[1,4,5],[2,8,10]],cell=85,size=37,color=GREEN)
    b+=c(265,'A = uvᵀ',38)
    b+=text(165,390,'u =',31,BLUE)+matrix(235,325,[[1],[2]],cell=60,size=35,color=BLUE)
    b+=text(450,390,'vᵀ =',31,GOLD)+matrix(540,335,[[1,4,5]],cell=60,size=33,color=GOLD)
    b+=c(490,'(2 × 1)(1 × 3) = 2 × 3',31)+rule(530)
    b+=c(596,'Column j is vⱼu.    Row i is uᵢvᵀ.',29,BLUE)
    b+=c(666,'Nonzero u and v give rank exactly 1.',27,GOLD)
    save('10-rank-one.svg','A column times a row gives rank one','A=[1,4,5;2,8,10] is the outer product of u=(1,2) and v=(1,4,5). Its columns are u, four u, and five u. Its second row is twice its first. Both factors are nonzero, so rank is one.',b,715)

def building_blocks():
    b=heading('RANK FACTORIZATION · EXPAND COLUMN TIMES ROW BLOCKS')
    b+=c(116,'A = C B',42)
    b+=c(185,'(m × n) = (m × r)(r × n)',29,BLUE)
    b+=c(278,'C: r independent columns of A',29)
    b+=c(335,'B: coefficients for every column of A',28,GOLD)+rule(380)
    b+=c(456,'A = c₁b₁ᵀ + c₂b₂ᵀ + ⋯ + cᵣbᵣᵀ',33)
    b+=c(526,'Each summand has rank 1.',29,BLUE)
    b+=c(610,'5 × 17, rank 4 → four rank-one blocks',29,GOLD)
    b+=c(680,'k outer products can span at most k column directions.',24,MUTED)
    save('11-rank-decomposition.svg','Rank r means r rank-one building blocks','Choose r independent columns of A as C and write every column using their coefficients in B. Expanding CB gives r outer products of a C column and a B row. A five by seventeen rank-four matrix needs exactly four such blocks. Fewer would span fewer than four column directions.',b,730)

def not_subspace():
    b=heading('RANK CONSTRAINTS · ZERO ALONE DOES NOT ENSURE A SUBSPACE')
    b+=c(117,'Exact rank 1: zero is missing.',30)
    b+=c(182,'Rank at most 1: addition can leave the set.',29,BLUE)+rule(225)
    for x,label,values,color in [(95,'rank 1',[[1,0],[0,0]],GREEN),(345,'rank 1',[[0,0],[0,1]],BLUE),(595,'rank 2',[[1,0],[0,1]],GOLD)]:
        b+=matrix(x,290,values,cell=50,size=34,color=color)+text(x+55,429,label,27,color,'middle')
    b+=text(280,345,'+',34,MUTED)+text(530,345,'=',34,MUTED)
    b+=c(523,'rank(P + Q) ≤ rank P + rank Q',31)
    b+=c(595,'rank(P + Q) ≤ min(m, n)',29,BLUE)
    b+=c(665,'Cancellation can also lower rank: P + (−P) = 0.',25,MUTED)
    save('12-rank-not-subspace.svg','Rank at most one fails the addition test','The diagonal matrices diag(1,0) and diag(0,1) have rank one but sum to the rank-two identity. Exact positive rank also excludes zero. The rank of a sum is at most the sum of ranks, and at most the smaller matrix dimension.',b,715)

def zero_sum():
    b=heading('A ZERO-SUM SUBSPACE IN R⁴ · THREE SPECIAL SOLUTIONS')
    b+=c(108,'v₁ + v₂ + v₃ + v₄ = 0',33)
    b+=text(165,204,'A =',30,GREEN)+matrix(265,164,[[1,1,1,1]],cell=65,size=34,color=GREEN)
    for x,label,vals,color in [(105,'s₁',[[-1],[1],[0],[0]],GREEN),(355,'s₂',[[-1],[0],[1],[0]],BLUE),(605,'s₃',[[-1],[0],[0],[1]],GOLD)]:
        b+=text(x+35,303,label,30,color,'middle')+matrix(x,340,vals,cell=55,size=31,color=color)
    b+=c(590,'v = (−a − b − c, a, b, c)ᵀ',31)
    b+=c(659,'dim N(A) = 4 − 1 = 3',33,BLUE)
    b+=c(723,'Three free coordinates; four components in each vector.',24,MUTED)
    save('13-zero-sum-basis.svg','Three independent zero-sum special solutions','A is the one by four matrix of ones. Its nullspace contains all four-component vectors whose entries sum to zero. The free variables in positions two, three, and four give special solutions (-1,1,0,0), (-1,0,1,0), (-1,0,0,1). Their combinations are (-a-b-c,a,b,c), and nullity is three.',b,770)

def four_spaces():
    b=heading('ALL FOUR SPACES · A = [1 1 1 1], m = 1, n = 4, r = 1')
    for x,ambient,entries,color in [(210,'Inside R⁴',[('Row space','span{(1, 1, 1, 1)ᵀ}','dimension 1'),('Nullspace','v₁ + v₂ + v₃ + v₄ = 0','dimension 3')],GREEN),(590,'Inside R¹',[('Column space','all of R¹','dimension 1'),('Left nullspace','{0}; basis ∅','dimension 0')],BLUE)]:
        b+=text(x,114,ambient,34,color,'middle')
        for i,(label,desc,dim) in enumerate(entries):
            y=198+i*220
            b+=text(x,y,label,29,color,'middle')+text(x,y+55,desc,22,color,'middle')+text(x,y+107,dim,26,GOLD,'middle')
        b+=text(x,668,'1 + 3 = 4' if x==210 else '1 + 0 = 1',35,color,'middle')
    b+=line(400,80,400,700,MUTED,.7)+c(752,'The zero space has one vector and an empty basis.',26)
    save('14-four-spaces.svg','The four subspaces of a one-row matrix','For A=[1,1,1,1], the row space is the line spanned by the four-component vector of ones, and the nullspace is its zero-sum three-dimensional solution set. The column space is all R1 and the left nullspace is the zero space with empty basis. Dimension sums are one plus three equals four and one plus zero equals one.',b,800)

def node(x,y,label,color=GREEN):
    return f'<circle cx="{x}" cy="{y}" r="22" fill="#fffef9" stroke="{color}" stroke-width="2.5"/>'+text(x,y+7,label,23,color,'middle')

def graph():
    b=heading('A GRAPH · NODES, EDGES, PATHS, AND DISTANCE')
    pts=[(170,150),(400,110),(630,210),(520,430),(220,430)]
    edges=[(0,1),(1,2),(2,3),(3,4),(4,0),(1,3)]
    for i,j in edges:b+=line(*pts[i],*pts[j],GOLD if (i,j) in [(0,1),(1,2)] else MUTED,4 if (i,j) in [(0,1),(1,2)] else 2)
    for i,(x,y) in enumerate(pts):b+=node(x,y,str(i+1))
    b+=c(535,'5 nodes; 6 edges',33)
    b+=c(597,'A shortest path: 1 → 2 → 3',29,GOLD)
    b+=c(657,'d(1, 3) = 2 edges',29,BLUE)
    b+=c(718,'Illustrative connections; not a tracing of the board.',22,MUTED)
    save('15-nodes-edges.svg','An illustrative five-node six-edge graph','The editorial graph has edges 1-2, 2-3, 3-4, 4-5, 5-1, and 2-4. There is no direct edge 1-3, and the path 1-2-3 has length two, so their distance is two. The layout illustrates the lecture definition rather than reproducing its graph.',b,765)

def small_world():
    b=heading('SHORTCUTS · A NEW EDGE CAN SHORTEN MANY PATHS')
    for cx,title,shortcut in [(210,'Before: d(1, 5) = 4',False),(590,'After: d(1, 5) = 1',True)]:
        b+=text(cx,113,title,25,BLUE if shortcut else GREEN,'middle')
        pts=[(cx+140*cos(-pi/2+2*pi*k/8),340+140*sin(-pi/2+2*pi*k/8)) for k in range(8)]
        for k in range(8):b+=line(*pts[k],*pts[(k+1)%8],MUTED,2)
        if shortcut:b+=line(*pts[0],*pts[4],GOLD,4)
        else:
            for k in range(4):b+=line(*pts[k],*pts[k+1],GREEN,4)
        for k,(x,y) in enumerate(pts):b+=node(round(x,2),round(y,2),str(k+1),GOLD if shortcut and k in (0,4) else GREEN)
    b+=c(570,'Add the edge {1, 5}.',31,GOLD)
    b+=c(637,'Every old path is still available.',28,BLUE)
    b+=c(697,'No shortest-path distance can increase.',28)
    b+=c(755,'An illustrative ring, not a measured social network.',22,MUTED)
    save('16-small-world.svg','A shortcut in an eight-node ring','Before a shortcut, the shortest path between opposite nodes one and five on an eight-node ring has four edges. Adding the edge one-five reduces that distance to one. All old paths remain, so adding an edge cannot increase distances. This is an editorial illustration, not a universal six-step claim.',b,800)

if __name__ == '__main__':
    for f in [matrix_space,coordinate_basis,symmetric_basis,triangular_basis,intersection,union_sum,decomposition,dimensions,functions,rank_one,building_blocks,not_subspace,zero_sum,four_spaces,graph,small_world]:
        f()
    print(f'Redrew 16 Lecture 11 figures in {d.OUT}')
