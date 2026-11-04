#!/usr/bin/env python3
"""Recreate Lecture 10's four spaces, elimination record, and matrix spaces."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-10/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def rule(y):return line(35,y,765,y,MUTED,.7)
def c(y,s,size=29,color=GREEN):return text(400,y,s,size,color,'middle')
A=[[1,2,3,1],[1,1,2,1],[1,2,3,1]]
R=[[1,0,1,1],[0,1,1,0],[0,0,0,0]]
E=[[-1,2,0],[1,-1,0],[-1,0,1]]

def correction():
    b=heading('THE LECTURE CORRECTS ITS PROPOSED R³ BASIS')
    b+=matrix(280,100,[[1,2,3],[1,2,3],[2,5,8]],cell=70,size=33,color=GREEN)
    b+=c(323,'The first two rows are equal.',30,BLUE)
    b+=c(390,'Two independent rows → rank 2.',30,GOLD)+rule(440)
    b+=c(505,'u = (1, 1, 2)ᵀ;  v = (2, 2, 5)ᵀ',29)
    b+=c(568,'w = (3, 3, 8)ᵀ = −u + 2v',30,BLUE)
    b+=c(635,'The columns do not form a basis for R³.',27,GOLD)
    save('01-basis-correction.svg','Row dependence corrects the proposed basis','The matrix [1,2,3;1,2,3;2,5,8] has equal first two rows and rank two. The third column is minus the first plus twice the second, so the proposed three columns are dependent. Lecture 10 explicitly corrects this Lecture 9 example.',b,685)


def definitions():
    b=heading('FOUR SPACES ASSOCIATED WITH AN m × n MATRIX')
    cards=[(45,90,'Column space','C(A) = {Ax : x ∈ Rⁿ}','All column combinations',GREEN),(415,90,'Nullspace','N(A) = {x : Ax = 0}','Zero-producing column weights',BLUE),(45,350,'Row space','C(Aᵀ) = {Aᵀy : y ∈ Rᵐ}','All row combinations',GOLD),(415,350,'Left nullspace','N(Aᵀ) = {y : Aᵀy = 0}','Zero-producing row weights',GREEN)]
    for x,y,title,formula,desc,color in cards:
        b+=f'<rect x="{x}" y="{y}" width="340" height="215" rx="4" fill="{color}" fill-opacity=".07"/>'
        b+=text(x+170,y+53,title,29,color,'middle')+text(x+170,y+116,formula,23,color,'middle')+text(x+170,y+172,desc,19,MUTED,'middle')
    b+=c(635,'Rows are written as columns by transposing them.',25,BLUE)
    save('02-four-definitions.svg','The four fundamental subspaces','Column space is the set of all Ax; nullspace is all x with Ax=0; row space is C(A transpose); left nullspace is N(A transpose). Left-null vectors are row-combination coefficients, written as columns.',b,680)


def ambient_spaces():
    b=heading('TWO SPACES OF INPUT-SIZE VECTORS; TWO OF OUTPUT-SIZE VECTORS')
    for x,title,items,color in [(210,'Rⁿ',[('Row space','C(Aᵀ)'),('Nullspace','N(A)')],GREEN),(590,'Rᵐ',[('Column space','C(A)'),('Left nullspace','N(Aᵀ)')],BLUE)]:
        b+=f'<rect x="{x-165}" y="85" width="330" height="465" rx="8" fill="{color}" fill-opacity=".05" stroke="{color}"/>'
        b+=text(x,150,title,43,color,'middle')
        for i,(label,symbol) in enumerate(items):
            b+=text(x,245+180*i,label,27,color,'middle')+text(x,300+180*i,symbol,32,color,'middle')
    b+=line(385,175,415,175,GOLD,2,arrow=True)+c(605,'A maps Rⁿ to Rᵐ.',31,GOLD)
    b+=c(667,'This diagram organizes component counts, not angles.',21,MUTED)
    save('03-ambient-spaces.svg','Where the four subspaces live','The row space and nullspace lie in R to the n; the column space and left nullspace lie in R to the m. The ambient input and output spaces are connected by A. Boxes organize names and component counts schematically, without specifying geometric angles.',b,710)


def column_basis():
    b=heading('PIVOT INDICES COME FROM R; BASIS VECTORS COME FROM A')
    b+=c(110,'Reduce A to locate its r pivot columns.',30)
    b+=matrix(255,155,A,cell=67,size=31,color=GREEN)
    b+=text(299,341,'1',23,GOLD,'middle')+text(366,341,'2',23,GOLD,'middle')
    b+=c(407,'Here the pivot indices are 1 and 2.',28,BLUE)+rule(452)
    b+=c(519,'Take (1, 1, 1)ᵀ and (2, 1, 2)ᵀ from A.',28)
    b+=c(583,'They are independent and span C(A).',28,BLUE)
    b+=c(648,'dim C(A) = r = 2',32,GOLD)
    save('04-column-space-basis.svg','The original pivot columns give a column-space basis','For the example A, the first and second columns are pivot columns. The original vectors (1,1,1) and (2,1,2) form a basis for C(A), which has dimension r=2. Using pivot indices does not permit replacing the original columns by the reduced columns.',b,695)


def equal_rank():
    b=heading('ROW RANK AND COLUMN RANK ALWAYS AGREE')
    b+=c(120,'rank(Aᵀ) = rank(A) = r',36)
    b+=c(210,'dim C(Aᵀ) = dim C(A) = r',33,BLUE)+rule(265)
    b+=text(210,350,'Independent rows',28,GREEN,'middle')+text(590,350,'Independent columns',28,GOLD,'middle')
    b+=text(210,435,'r',64,GREEN,'middle')+text(590,435,'r',64,GOLD,'middle')
    b+=c(525,'The same number; possibly different ambient spaces.',26,BLUE)
    b+=c(602,'Equal dimensions do not make the spaces equal.',27)
    save('05-equal-rank.svg','The equality of row and column rank','Rank A transpose equals rank A. Equivalently, the row and column spaces have the same dimension r. They may consist of different-length vectors in different ambient spaces; equality of dimensions does not assert equality of the spaces.',b,655)


def dimensions():
    b=heading('THE FOUR DIMENSIONS FOR AN m × n MATRIX OF RANK r')
    for x,ambient,entries,color in [(210,'Inside Rⁿ',[('C(Aᵀ)','r'),('N(A)','n − r')],GREEN),(590,'Inside Rᵐ',[('C(A)','r'),('N(Aᵀ)','m − r')],BLUE)]:
        b+=text(x,115,ambient,32,color,'middle')
        for i,(name,dim) in enumerate(entries):
            y=195+195*i
            b+=text(x,y,name,31,color,'middle')+text(x,y+65,'dimension '+dim,28,color,'middle')
        b+=text(x,600,'r + (n − r) = n' if x==210 else 'r + (m − r) = m',28,GOLD,'middle')
    b+=rule(660)+c(722,'Each nullspace has one basis vector per free variable.',25)
    save('06-four-dimensions.svg','The four dimension formulas','The row space has dimension r and N(A) dimension n-r, summing to n. The column space has dimension r and N(A transpose) dimension m-r, summing to m. A transpose has m columns and rank r, so its nullity is m-r.',b,770)


def row_reduction():
    b=heading('REDUCE A AND KEEP TRACK OF THE CHANGING ROWS')
    b+=text(90,105,'A',30,GREEN)+matrix(255,75,A,cell=65,size=30,color=GREEN)
    b+=c(281,'R₂ ← R₂ − R₁;  R₃ ← R₃ − R₁',27,BLUE)
    b+=matrix(255,322,[[1,2,3,1],[0,-1,-1,0],[0,0,0,0]],cell=65,size=30,color=BLUE)
    b+=c(525,'R₂ ← −R₂;  R₁ ← R₁ − 2R₂',27,GOLD)
    b+=text(90,632,'R',30,GREEN)+matrix(255,573,R,cell=65,size=30,color=GREEN)
    b+=c(775,'Two pivot rows; two free columns.',26)
    save('07-row-reduction.svg','The worked reduction from A to R','Subtract row one from rows two and three, giving [1,2,3,1;0,-1,-1,0;0,0,0,0]. Negate row two, then subtract twice it from row one. The result is [1,0,1,1;0,1,1,0;0,0,0,0].',b,825)


def preserved_spaces():
    b=heading('ROW OPERATIONS PRESERVE SOME SPACES AND MOVE OTHERS')
    b+=c(112,'Same row space',33)
    b+=c(177,'C(Aᵀ) = C(Rᵀ)',32)
    b+=c(262,'Same homogeneous solutions',30,BLUE)
    b+=c(324,'N(A) = N(R)',32,BLUE)+rule(377)
    b+=c(439,'Different column spaces in this example',28,GOLD)
    b+=c(505,'C(A): (t, s, t)ᵀ, the plane x = z',28)
    b+=c(567,'C(R): (t, s, 0)ᵀ, the plane z = 0',28,BLUE)
    b+=c(645,'(1, 1, 1)ᵀ belongs to C(A), but not C(R).',26,GOLD)
    save('08-preserved-spaces.svg','What elimination preserves','Invertible row operations preserve the row space and nullspace, but may change the column space. Here C(A) is x=z and C(R) is z=0. The vector (1,1,1) is in the first but not the second. Both spaces still have dimension two.',b,695)


def row_basis():
    b=heading('NONZERO ROWS OF R, TRANSPOSED, GIVE A ROW-SPACE BASIS')
    b+=text(210,105,'q₁',31,GREEN,'middle')+matrix(170,145,[[1],[0],[1],[1]],cell=60,size=31,color=GREEN)
    b+=text(590,105,'q₂',31,BLUE,'middle')+matrix(550,145,[[0],[1],[1],[0]],cell=60,size=31,color=BLUE)
    b+=c(394,'αq₁ + βq₂ = (α, β, α + β, α)ᵀ',31)+rule(437)
    b+=c(498,'Independent: the first two entries force α = β = 0.',25,BLUE)
    b+=c(561,'Spanning: reverse the row operations to recover A.',25,GOLD)
    b+=c(632,'dim C(Aᵀ) = r = 2',32)
    b+=c(698,'Use nonzero rows of R, not automatically the first r rows of A.',20,MUTED)
    save('09-row-space-basis.svg','The explicit row-space basis','The transposed nonzero reduced rows q1=(1,0,1,1) and q2=(0,1,1,0) are independent and span the original row space. Their combinations are (alpha,beta,alpha+beta,alpha). Reversing elementary operations proves that all original rows are in their span.',b,745)


def left_nullspace():
    b=heading('TRANSPOSING REVERSES THE PRODUCT ORDER')
    b+=c(123,'Aᵀy = 0',40)
    b+=c(213,'Transpose both sides',25,MUTED)
    b+=c(301,'(Aᵀy)ᵀ = yᵀ(Aᵀ)ᵀ = yᵀA',32,BLUE)
    b+=c(390,'yᵀA = 0ᵀ',40,GOLD)+rule(444)
    b+=c(511,'y has m entries and weights the m rows of A.',26)
    b+=c(578,'The result is a zero row with n entries.',26,BLUE)
    b+=c(646,'The usual column-vector form remains Aᵀy = 0.',25)
    save('10-left-nullspace.svg','Why the fourth space is called the left nullspace','A transpose y=0 is equivalent on transposition to y transpose A=0 transpose. Thus y supplies coefficients of a zero row combination and multiplies A from the left when written as a row. It is kept as a column in N(A transpose).',b,695)


def track_elimination():
    b=heading('APPLY THE SAME ROW OPERATIONS TO BOTH BLOCKS')
    b+=c(125,'[ A | Iₘ ]',43)
    b+=c(221,'↓  reduce the A block',29,BLUE)
    b+=c(317,'[ R | E ]',43,GOLD)
    b+=c(416,'E[ A | Iₘ ] = [ EA | E ]',34)+rule(465)
    b+=c(529,'EA = R;  E is invertible and m × m.',29,BLUE)
    b+=c(598,'If A is square and invertible: E = A⁻¹.',28,GOLD)
    b+=c(665,'Stop after reducing A; keep the matching record E.',23,MUTED)
    save('11-track-elimination.svg','The identity block records the elimination matrix','Append I_m to A and apply the row operations that reduce A to R. They turn I into E, giving EA=R. E is an invertible m by m matrix. It equals A inverse only in the square invertible case. Do not require the entire augmented array to be reduced.',b,715)


def left_null_basis():
    b=heading('A ZERO ROW OF R SELECTS A LEFT-NULL ROW OF E')
    b+=text(215,111,'E',32,GREEN,'middle')+matrix(110,155,E,cell=65,size=30,color=GREEN)
    b+=text(585,111,'R = EA',32,BLUE,'middle')+matrix(455,155,R,cell=60,size=30,color=BLUE)
    b+=rule(340)+c(404,'Last row of E: (−1, 0, 1)',31,GOLD)
    b+=c(469,'−row₁(A) + row₃(A) = 0',31)
    b+=text(200,560,'y =',32,GREEN)+matrix(280,520,[['−1'],[0],[1]],cell=60,size=32,color=GREEN)
    b+=text(570,554,'Aᵀy = 0',32,BLUE,'middle')+text(570,617,'dim N(Aᵀ) = 3 − 2 = 1',25,GOLD,'middle')
    b+=c(723,'The selected m − r rows of E give a basis after transposing.',23)
    save('12-left-null-basis.svg','Extracting a left-null basis from E','E=[-1,2,0;1,-1,0;-1,0,1] satisfies EA=R. The last row of R is zero, so the last row of E annihilates A. Its transpose y=(-1,0,1) is a basis of the one-dimensional left nullspace. In general choose every E row corresponding to a zero R row.',b,775)


def matrix_vectors():
    b=heading('A NEW VECTOR SPACE: ALL REAL THREE-BY-THREE MATRICES')
    b+=c(124,'M = {all real 3 × 3 matrices}',33)
    b+=matrix(195,185,[['a','b','c'],['d','e','f'],['g','h','i']],cell=55,size=31,color=GREEN)
    b+=text(550,235,'Add: P + Q',31,BLUE,'middle')+text(550,305,'Scale: cP',31,GOLD,'middle')
    b+=rule(395)+c(463,'The zero vector is the zero matrix.',29)
    b+=c(533,'Linear combinations stay in M.',29,BLUE)
    b+=c(603,'Matrix multiplication is extra structure.',28,GOLD)
    b+=c(673,'Independence, bases, and dimension still use combinations.',23,MUTED)
    save('13-matrix-vector-space.svg','Matrices as vectors in a vector space','The set M of real 3 by 3 matrices is a vector space under matrix addition and scalar multiplication. Its zero vector is the zero matrix. The separate operation of multiplying two matrices is irrelevant to the vector-space definition.',b,720)


def matrix_subspaces():
    b=heading('THE INTERSECTION OF TWO MATRIX SUBSPACES')
    b+=text(215,112,'Upper triangular U',27,GREEN,'middle')+matrix(115,155,[['a','b','c'],[0,'d','e'],[0,0,'f']],cell=60,size=30,color=GREEN)
    b+=text(590,112,'Symmetric S',27,BLUE,'middle')+matrix(490,155,[['a','b','c'],['b','d','e'],['c','e','f']],cell=60,size=30,color=BLUE)
    b+=c(378,'Both upper triangular and symmetric → diagonal',26,GOLD)
    b+=matrix(300,430,[['a',0,0],[0,'b',0],[0,0,'c']],cell=60,size=31,color=GOLD)
    b+=c(641,'U ∩ S = D',35)
    b+=c(708,'Zeros below force matching zeros above.',26,BLUE)
    save('14-matrix-subspaces.svg','Upper triangular and symmetric intersect in diagonal matrices','Upper triangular matrices have zeros below the diagonal. Symmetric matrices have mirrored entries. If both conditions hold, every off-diagonal entry must vanish, so the intersection is exactly the diagonal subspace D. All three are subspaces under addition and scalar multiplication.',b,755)


def diagonal_basis():
    b=heading('THREE MATRICES FORM A BASIS OF THE DIAGONAL SUBSPACE')
    for x,label,vals,color in [(55,'D₁',[[1,0,0],[0,0,0],[0,0,0]],GREEN),(305,'D₂',[[0,0,0],[0,3,0],[0,0,0]],BLUE),(555,'D₃',[[0,0,0],[0,0,0],[0,0,7]],GOLD)]:
        b+=text(x+95,110,label,32,color,'middle')+matrix(x,155,vals,cell=55,size=30,color=color)
    b+=rule(346)+c(411,'diag(a, b, c) = aD₁ + (b/3)D₂ + (c/7)D₃',28)
    b+=c(482,'Every diagonal matrix is a combination.',27,BLUE)
    b+=c(550,'A zero combination forces every coefficient to vanish.',25,GOLD)
    b+=c(631,'dim D = 3',38)
    b+=c(699,'The basis vectors are matrices; their coefficients are scalars.',22,MUTED)
    save('15-diagonal-basis.svg','A basis of diagonal three by three matrices','The displayed matrices have diagonal entries (1,0,0), (0,3,0), and (0,0,7). They are independent because their three supported entries are separate and nonzero. Any diag(a,b,c) equals aD1+(b/3)D2+(c/7)D3, proving spanning and dimension three.',b,745)


if __name__=='__main__':
    for f in [correction,definitions,ambient_spaces,column_basis,equal_rank,dimensions,row_reduction,preserved_spaces,row_basis,left_nullspace,track_elimination,left_null_basis,matrix_vectors,matrix_subspaces,diagonal_basis]:f()
    print(f'Redrew 15 Lecture 10 figures in {d.OUT}')
