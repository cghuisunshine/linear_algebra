#!/usr/bin/env python3
"""Recreate Lecture 9 definitions, geometry, and checked basis examples."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-9/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def rule(y):return line(35,y,765,y,MUTED,.7)
def centered(y,s,size=29,color=GREEN):return text(400,y,s,size,color,'middle')


def wide_system():
    b=heading('MORE COLUMNS THAN ROWS FORCE A FREE VARIABLE')
    b+=centered(113,'A is m × n, with n > m.',32)
    b+=centered(190,'r ≤ m < n',39,BLUE)
    for i in range(6):
        color=GREEN if i<3 else GOLD
        b+=f'<rect x="{145+i*85}" y="250" width="65" height="160" rx="3" fill="{color}" fill-opacity=".10" stroke="{color}"/>'
        b+=text(177+i*85,286+48*i if i<3 else 340,'●' if i<3 else 'free',24,color,'middle')
    b+=centered(457,'A possible 3 × 6 pivot pattern',21,MUTED)+rule(490)
    b+=centered(550,'n − r ≥ n − m > 0',33,GOLD)
    b+=centered(615,'Choose a free value 1, then solve for the pivots.',24,BLUE)
    b+=centered(678,'Ax = 0 has a nonzero solution.',31)
    save('01-wide-system.svg','A wide homogeneous system has nonzero solutions','For an m by n matrix with n greater than m, r is at most m, so n-r is positive. The illustrative 3 by 6 pattern shows at most three pivot columns and at least three free columns. A nonzero free coordinate gives a nonzero nullspace solution.',b,725)


def independence():
    b=heading('INDEPENDENCE TESTS THE COEFFICIENTS OF A ZERO COMBINATION')
    b+=centered(125,'c₁v₁ + ··· + cₙvₙ = 0',35)
    for y,label,conclusion,color in [(220,'Independent','Only c₁ = ··· = cₙ = 0 works.',GREEN),(420,'Dependent','Some nonzero coefficient list works.',GOLD)]:
        b+=f'<rect x="60" y="{y}" width="680" height="155" rx="4" fill="{color}" fill-opacity=".07"/>'
        b+=centered(y+55,label,32,color)+centered(y+113,conclusion,27,color)
    b+=centered(650,'The zero coefficient list always works.',24,BLUE)
    save('02-independence.svg','The definition of linear independence','A list is independent when a linear combination equaling zero forces every coefficient to vanish. It is dependent when a coefficient list with at least one nonzero entry produces zero. The all-zero coefficient choice is always available.',b,700)


def dependent_examples():
    b=heading('EXPLICIT NONTRIVIAL RELATIONS PROVE DEPENDENCE')
    b+=text(200,110,'v₂ = 2v₁',30,GREEN,'middle')
    b+=line(95,293,230,218,GREEN,3,arrow=True)+line(95,293,365,143,BLUE,2,arrow=True)
    b+=text(232,247,'v₁',25,GREEN)+text(370,139,'v₂',25,BLUE)
    b+=text(580,190,'2v₁ − v₂ = 0',32,GOLD,'middle')+text(580,250,'coefficients (2, −1)',22,MUTED,'middle')+rule(350)
    b+=text(150,420,'v₁',29,GREEN,'middle')+matrix(115,450,[[2],[1]],cell=55,size=30,color=GREEN)
    b+=text(350,420,'v₂',29,BLUE,'middle')+matrix(315,450,[[0],[0]],cell=55,size=30,color=BLUE)
    b+=text(600,465,'0v₁ + 6v₂ = 0',30,GOLD,'middle')
    b+=text(600,525,'coefficients (0, 6)',22,MUTED,'middle')
    b+=centered(622,'A list containing zero is always dependent.',27)
    save('03-dependent-examples.svg','Two immediate examples of dependence','When v2 is twice v1, 2v1-v2 is zero. When v1=(2,1) and v2=(0,0), zero v1 plus six v2 is zero. Both relations have at least one nonzero coefficient.',b,670)


def three_plane_vectors():
    def p(x,y):return 255+100*x,360-100*y
    b=heading('THREE VECTORS IN R²: A TWO-BY-THREE COEFFICIENT SYSTEM')
    b+=line(*p(-1.5,0),*p(3.1,0),MUTED,1.2,arrow=True)+line(*p(0,-1.5),*p(0,2.5),MUTED,1.2,arrow=True)
    for v,label,color,dx,dy in [((2,1),'v₁ = (2, 1)',GREEN,8,15),((1,2),'v₂ = (1, 2)',BLUE,-30,-15),((2.5,-1),'v₃ = (5/2, −1)',GOLD,-75,34)]:
        x,y=p(*v);b+=line(*p(0,0),x,y,color,3,arrow=True)+text(x+dx,y+dy,label,22,color)
    b+=dot(*p(0,0),MUTED,4)+text(230,386,'0',20,MUTED)
    b+=rule(537)+centered(598,'−4v₁ + 3v₂ + 2v₃ = 0',33)
    b+=centered(660,'v₃ = 2v₁ − (3/2)v₂',30,BLUE)
    b+=centered(719,'Exact relation for the lecture’s suggested coordinates.',21,MUTED)
    save('04-three-plane-vectors.svg','Three vectors in the plane are dependent','Arrows from zero represent (2,1), (1,2), and (5/2,-1) with equal axis scaling. Their exact dependence is -4v1+3v2+2v3=0. Any two by three column matrix has a free variable, so the conclusion is general.',b,765)


def matrix_test():
    b=heading('A = [ v₁ ··· vₙ ] CONVERTS COMBINATIONS INTO Ac')
    b+=centered(113,'Independent columns',35)
    for y,s,color in [(190,'⇕',MUTED),(260,'N(A) = {0}',GREEN),(330,'⇕',MUTED),(400,'rank(A) = n',BLUE),(470,'⇕',MUTED),(540,'No free variables',GOLD)]:b+=centered(y,s,34,color)
    b+=rule(590)+centered(652,'If r < n, a special solution gives a dependence.',25,BLUE)
    save('05-matrix-test.svg','Equivalent tests for column independence','The columns of A are independent exactly when N(A)={0}, rank(A)=n, and the homogeneous system has no free variables. If rank is smaller than n, a special solution supplies nonzero dependence coefficients.',b,700)


def span():
    b=heading('SPAN MEANS ALL LINEAR COMBINATIONS')
    b+=centered(110,'span{v₁, …, vₖ}',34)
    b+=centered(178,'= {c₁v₁ + ··· + cₖvₖ : cᵢ ∈ R}',30,BLUE)
    for x,label,sub,color in [(215,'One nonzero vector','A line through zero',GREEN),(590,'Two independent vectors','A plane through zero',GOLD)]:
        b+=text(x,288,label,23,color,'middle')
        if x==215:
            b+=line(95,475,330,345,GREEN,2,arrow=True)+line(330,345,95,475,GREEN,2,arrow=True)+dot(215,409,GREEN,5)
        else:
            b+='<polygon points="440,438 625,341 735,390 550,487" fill="#f2ead6" stroke="'+GOLD+'"/>'
            b+=dot(587,414,GOLD,5)
        b+=text(x,550,sub,22,color,'middle')
    b+=rule(595)+centered(653,'The smallest subspace containing the list.',28)
    b+=centered(710,'Columns of A always span C(A).',27,BLUE)
    save('06-span.svg','The span is the smallest containing subspace','The span consists of all linear combinations. A nonzero vector spans its line through zero; two independent vectors span a plane. The finite patch schematically represents an infinite plane. Columns of any matrix span its column space, whether dependent or independent.',b,755)


def standard_basis():
    b=heading('A BASIS IS INDEPENDENT AND SPANS THE SPECIFIED SPACE')
    for x,label,vals,color in [(155,'e₁',[[1],[0],[0]],GREEN),(395,'e₂',[[0],[1],[0]],BLUE),(635,'e₃',[[0],[0],[1]],GOLD)]:
        b+=text(x,111,label,32,color,'middle')+matrix(x-35,150,vals,cell=55,size=31,color=color)
    b+=rule(332)+centered(396,'c₁e₁ + c₂e₂ + c₃e₃ = (c₁, c₂, c₃)ᵀ',30)
    b+=centered(474,'Zero output forces every coefficient to be zero.',26,BLUE)
    b+=centered(540,'Any output is reached by its own components.',26,GOLD)
    b+=centered(622,'[e₁  e₂  e₃] = I₃',32)
    save('07-standard-basis.svg','The standard basis of R cubed','The vectors e1=(1,0,0), e2=(0,1,0), e3=(0,0,1) form an independent spanning list for R cubed. A combination gives (c1,c2,c3), so the coordinates are unique. Their column matrix is the identity.',b,675)


def basis_correction():
    b=heading('CHECKING THE LECTURE’S PROPOSED THIRD VECTOR')
    b+=centered(111,'u = (1, 1, 2)ᵀ;  v = (2, 2, 5)ᵀ',31)
    b+=centered(191,'w = (3, 3, 8)ᵀ = −u + 2v',31,GOLD)
    b+=centered(252,'Still dependent: u − 2v + w = 0.',28,GOLD)
    b+=centered(309,'All three remain in the plane x = y.',25,MUTED)+rule(350)
    b+=centered(416,'Use z = (5, 7, −14)ᵀ instead.',31,BLUE)
    b+=matrix(130,460,[[1,2,5],[1,2,7],[2,5,'−14']],cell=63,size=28,color=GREEN)
    b+=text(405,535,'→',40,GOLD)+matrix(490,460,[[1,0,0],[0,1,0],[0,0,1]],cell=50,size=28,color=BLUE)
    b+=centered(665,'Three pivots: {u, v, z} is a basis for R³.',29)
    b+=centered(724,'Correction is editorial; the original transcript is preserved.',20,MUTED)
    save('08-basis-correction.svg','Correcting the proposed R cubed basis','The proposed w=(3,3,8) is -u+2v, so the three vectors are dependent and remain in x=y. The lecture also mentions z=(5,7,-14); with u and v its matrix reduces to I, giving a valid basis for R cubed. The correction is explicitly editorial.',b,770)


def plane_basis():
    def p(a,c):return 320+150*a+65*c,405-35*a-130*c
    b=heading('A BASIS FOR ITS PLANE, EVEN THOUGH IT DOES NOT SPAN R³')
    corners=[p(a,c) for a,c in [(-1.1,-1.1),(1.4,-1.1),(1.4,1.4),(-1.1,1.4)]]
    b+='<polygon points="'+' '.join(f'{x},{y}' for x,y in corners)+'" fill="#e4ebde" stroke="'+GREEN+'"/>'
    for a in [0,.5,1]:b+=line(*p(a,-1.1),*p(a,1.4),GREEN,.5)
    for c in [0,.5,1]:b+=line(*p(-1.1,c),*p(1.4,c),GREEN,.5)
    b+=line(*p(0,0),*p(1,0),GREEN,3,arrow=True)+line(*p(0,0),*p(0,1),BLUE,3,arrow=True)
    b+=line(*p(0,0),*p(1,1),GOLD,3,arrow=True)+dot(*p(0,0),INK,4)
    b+=text(300,432,'0',22,INK)+text(490,385,'u',29,GREEN)+text(380,255,'v',29,BLUE)+text(550,239,'u + v',28,GOLD)
    b+=centered(585,'S = {(t, t, s)ᵀ : t, s ∈ R}',29)
    b+=centered(647,'{u, v} is a basis; {u, v, u + v} is redundant.',26,BLUE)
    b+=centered(706,'Schematic projection of the infinite plane x = y.',20,MUTED)
    save('09-plane-basis.svg','A basis for the plane x equals y','The independent pair u=(1,1,2), v=(2,2,5) spans exactly x=y. A projected grid shows u, v, and their sum on the same infinite plane. The pair is a basis; adding the sum preserves the span but adds dependence.',b,755)


def dimension():
    b=heading('MANY DIFFERENT BASES; ONE COMMON SIZE')
    b+=centered(115,'Every basis for S has the same number of vectors.',28)
    b+=centered(191,'That number is dim S.',35,GOLD)
    for y,label,count,color in [(290,'R³','3 vectors in every basis',GREEN),(390,'The plane x = y','2 vectors in every basis',BLUE)]:
        b+=text(70,y,label,28,color)+text(730,y,count,25,color,'end')
    b+=rule(454)+centered(520,'For a space of dimension d:',28)
    b+=centered(584,'More than d vectors → dependent.',28,GOLD)
    b+=centered(644,'Fewer than d vectors → cannot span.',28,BLUE)
    b+=centered(708,'Exactly d vectors in S: one test implies the other.',24)
    save('10-dimension.svg','Dimension is the common basis size','Every basis for a finite-dimensional space has the same size, called dimension. R cubed has dimension three and the example plane has dimension two. In a d-dimensional space, more than d vectors are dependent and fewer cannot span. Exactly d vectors in the space form a basis if independent or if spanning.',b,755)


def column_basis():
    b=heading('KEEP THE PIVOT COLUMNS FROM THE ORIGINAL MATRIX')
    b+=centered(104,'A',32)
    b+=matrix(255,140,[[1,2,3,1],[1,1,2,1],[1,2,3,1]],cell=66,size=31,color=GREEN)
    for x,label,color in [(295,'a₁',GREEN),(361,'a₂',GREEN),(427,'a₃',GOLD),(493,'a₄',GOLD)]:b+=text(x,321,label,25,color,'middle')
    b+=centered(403,'a₃ = a₁ + a₂;  a₄ = a₁',32,BLUE)+rule(452)
    b+=centered(514,'All four columns span C(A).',29)
    b+=centered(577,'A pivot-column basis is {a₁, a₂}.',28,BLUE)
    b+=centered(641,'The other two columns add no new direction.',25,GOLD)
    save('11-column-basis.svg','The main matrix and its pivot-column basis','A=[1,2,3,1;1,1,2,1;1,2,3,1]. Column three is column one plus column two, and column four repeats column one. The first two original columns are independent and span the column space. All four span but are dependent.',b,690)


def rank_dimension():
    b=heading('RANK OF A MATRIX = DIMENSION OF ITS COLUMN SPACE')
    b+=centered(119,'rank(A) = r = dim C(A)',35)
    b+=text(195,227,'Original pivot columns',25,GREEN,'middle')
    b+=matrix(120,265,[[1,2],[1,1],[1,2]],cell=65,size=30,color=GREEN)
    b+=text(590,227,'Reduced form R',25,BLUE,'middle')
    b+=matrix(465,265,[[1,0,1,1],[0,1,1,0],[0,0,0,0]],cell=55,size=29,color=BLUE)+rule(464)
    b+=centered(528,'Two pivots → a two-vector basis.',29)
    b+=centered(590,'C(A) is the plane x = z inside R³.',28,BLUE)
    b+=centered(653,'The matrix has shape 3 × 4 and rank 2.',26,GOLD)
    save('12-rank-and-dimension.svg','Rank equals column-space dimension','The first two columns of A form a basis for C(A). The reduced matrix is [1,0,1,1;0,1,1,0;0,0,0,0], confirming two pivots. Thus rank A and dimension C(A) are two. The original column space is x=z in R cubed; row reduction need not preserve this space.',b,700)


def alternative_bases():
    b=heading('A BASIS MAY USE VECTORS THAT ARE NOT COLUMNS OF A')
    b+=text(205,110,'p',32,GREEN,'middle')+matrix(165,150,[[2],[2],[2]],cell=60,size=32,color=GREEN)
    b+=text(585,110,'q',32,BLUE,'middle')+matrix(545,150,[[7],[5],[7]],cell=60,size=32,color=BLUE)
    b+=text(205,357,'p = 2a₁',30,GREEN,'middle')+text(585,357,'q = 3a₁ + 2a₂',30,BLUE,'middle')+rule(405)
    b+=centered(468,'Both vectors belong to C(A).',29)
    b+=centered(531,'They are independent; dim C(A) = 2.',28,BLUE)
    b+=centered(594,'Therefore {p, q} is a basis for C(A).',29,GOLD)
    b+=centered(660,'a₁ = p/2;  a₂ = q/2 − 3p/4',29)
    save('13-alternative-bases.svg','An alternative column-space basis','The vectors p=(2,2,2) and q=(7,5,7) lie in C(A) because p=2a1 and q=3a1+2a2. They are independent and the space has dimension two, so they form a basis. The inverse formulas a1=p/2 and a2=q/2-3p/4 confirm the same span.',b,710)


def nullspace_basis():
    b=heading('ONE SPECIAL SOLUTION FOR EACH FREE VARIABLE')
    b+=text(220,110,'s₁',32,GREEN,'middle')+matrix(180,150,[['−1'],['−1'],[1],[0]],cell=60,size=30,color=GREEN)
    b+=text(580,110,'s₂',32,BLUE,'middle')+matrix(540,150,[['−1'],[0],[0],[1]],cell=60,size=30,color=BLUE)
    b+=centered(397,'As₁ = As₂ = 0',30)+rule(443)
    b+=centered(501,'x = cs₁ + ds₂ = (−c − d, −c, c, d)ᵀ',29,BLUE)
    b+=centered(564,'Free-coordinate pairs: (1, 0) and (0, 1)',26,GOLD)
    b+=centered(627,'dim N(A) = n − r = 4 − 2 = 2',31)
    b+=centered(693,'C(A) ⊆ R³;  N(A) ⊆ R⁴',29,BLUE)
    b+=centered(753,'Their dimensions add to the number of columns n.',22,MUTED)
    save('14-nullspace-basis.svg','A basis and dimension for the nullspace','The two special solutions s1=(-1,-1,1,0) and s2=(-1,0,0,1) satisfy As=0. Every nullspace vector is c s1+d s2=(-c-d,-c,c,d). The independent free-coordinate pairs prove independence, so nullity is n-r=2. Nullspace vectors have four entries; column-space vectors have three.',b,800)


if __name__=='__main__':
    for f in [wide_system,independence,dependent_examples,three_plane_vectors,matrix_test,span,standard_basis,basis_correction,plane_basis,dimension,column_basis,rank_dimension,alternative_bases,nullspace_basis]:f()
    print(f'Redrew 14 Lecture 9 figures in {d.OUT}')
