#!/usr/bin/env python3
"""Draw Lecture 14's orthogonality examples and Gram-matrix calculations."""
from pathlib import Path
from math import sqrt
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-14/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=29,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def polygon(points,color,opacity=.10):
    return '<polygon points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in points)+f'" fill="{color}" fill-opacity="{opacity}" stroke="{color}" stroke-width="1.6"/>'

def four_spaces():
    b=heading('THE FOUR FUNDAMENTAL SUBSPACES · TWO ORTHOGONAL PAIRS')
    for x,ambient,top,bottom,color in [(210,'Rⁿ',('Row space C(Aᵀ)','dimension r'),('Nullspace N(A)','dimension n − r'),GREEN),(590,'Rᵐ',('Column space C(A)','dimension r'),('Left nullspace N(Aᵀ)','dimension m − r'),BLUE)]:
        b+=text(x,110,ambient,39,color,'middle')
        for y,(label,dimension) in [(215,top),(480,bottom)]:
            b+=text(x,y,label,25,color,'middle')+text(x,y+57,dimension,28,GOLD,'middle')
        b+=text(x,387,'⊥',48,color,'middle')
    b+=rule(609)+c(677,'Dimensions + orthogonality = the full complement picture.',25)
    b+=c(740,'Schematic: the subspaces can have arbitrary dimensions.',23,MUTED)
    save('01-four-space-picture.svg','The two orthogonal pairs of fundamental subspaces','In Rn the row space of dimension r is perpendicular to the nullspace of dimension n-r. In Rm the column space of dimension r is perpendicular to the left nullspace of dimension m-r. This is a schematic organization, not a literal drawing of their dimensions.',b,790)

def dot_product():
    b=heading('ORTHOGONAL VECTORS · ONE SCALAR TEST IN ANY DIMENSION')
    b+=c(125,'xᵀy = x₁y₁ + ⋯ + xₙyₙ',36)
    b+=c(220,'x ⟂ y ⇔ xᵀy = 0',40,BLUE)+rule(278)
    b+=c(362,'For nonzero vectors:',27)
    b+=c(437,'xᵀy = ‖x‖ ‖y‖ cos θ',35,GOLD)
    b+=c(515,'θ = 90° ⇒ cos θ = 0',31,BLUE)
    b+=c(610,'The zero vector has zero dot product with every vector.',24)
    b+=c(683,'An angle requires two nonzero directions.',25,MUTED)
    save('02-dot-product.svg','The dot product tests orthogonality','Real vectors x and y are orthogonal exactly when x transpose y is zero. For nonzero vectors the dot product equals the product of their lengths and the cosine of the angle. Zero has no direction, but the algebraic definition makes it orthogonal to all vectors.',b,735)

def length_squared():
    b=heading('SELF-DOT-PRODUCT · THE LENGTH IS THE SQUARE ROOT')
    b+=text(165,190,'x =',33,GREEN)+matrix(320,115,[[1],[2],[3]],cell=65,size=34,color=GREEN)
    b+=c(375,'xᵀx = 1² + 2² + 3² = 14',36,BLUE)
    b+=c(461,'‖x‖² = 14; ‖x‖ = √14',35,GOLD)+rule(514)
    b+=c(591,'xᵀx = ∑ᵢ xᵢ² ≥ 0',32)
    b+=c(665,'Equality holds exactly when x = 0.',28,BLUE)
    b+=c(735,'The transcript’s brief “length fourteen” slip is clarified.',23,MUTED)
    save('03-length-squared.svg','Fourteen is the squared length, not the length','For x=(1,2,3), x transpose x is fourteen. Its Euclidean length is square root fourteen. In real space x transpose x is a sum of nonnegative squares and vanishes exactly for the zero vector.',b,785)

def right_triangle():
    b=heading('THE NUMERICAL EXAMPLE · A RIGHT TRIANGLE IN span{x, y}')
    ox,oy,scale=150,495,90
    dx,dy=scale*sqrt(14),scale*sqrt(5)
    b+=line(ox,oy,ox+dx,oy,GREEN,3,arrow=True)
    b+=line(ox+dx,oy,ox+dx,oy-dy,BLUE,3,arrow=True)
    b+=line(ox,oy,ox+dx,oy-dy,GOLD,3,arrow=True)
    b+=line(ox+dx-20,oy,ox+dx-20,oy-20,MUTED,1.5)+line(ox+dx-20,oy-20,ox+dx,oy-20,MUTED,1.5)
    b+=text(ox+dx/2,oy+45,'x = (1, 2, 3)ᵀ',26,GREEN,'middle')
    b+=text(ox+dx+25,oy-dy/2,'y',31,BLUE)
    b+=text(ox+dx+25,oy-dy/2+40,'(2, −1, 0)ᵀ',22,BLUE)
    b+=text(ox+dx/2-10,oy-dy/2-38,'x + y = (3, 1, 3)ᵀ',25,GOLD,'middle')
    b+=text(ox-22,oy+26,'0',21,MUTED,'middle')
    b+=c(150,'xᵀy = 2 − 2 + 0 = 0',32)
    b+=c(633,'14 + 5 = 19',41,BLUE)
    b+=c(705,'The triangle is drawn inside the two-vector span.',24,MUTED)
    save('04-right-triangle.svg','The orthogonal three-component vectors give a right triangle','x=(1,2,3), y=(2,-1,0), and x+y=(3,1,3). The dot product is zero. Squared lengths fourteen and five add to nineteen. The right triangle is placed in orthogonal coordinates within their two-dimensional span, with its leg lengths proportional to square roots fourteen and five.',b,755)

def pythagoras():
    b=heading('EXPAND THE SQUARED NORM · THE CROSS TERM CARRIES THE ANGLE')
    b+=c(123,'‖x + y‖² = (x + y)ᵀ(x + y)',32)
    b+=c(218,'= xᵀx + xᵀy + yᵀx + yᵀy',32,BLUE)
    b+=c(312,'= ‖x‖² + 2xᵀy + ‖y‖²',34,GOLD)+rule(365)
    b+=c(449,'‖x + y‖² = ‖x‖² + ‖y‖²',33)
    b+=c(517,'⇔ xᵀy = 0',34,BLUE)
    b+=c(611,'0ᵀy = 0: zero is orthogonal to every vector.',27)
    b+=c(685,'Do not remove the cross term without orthogonality.',24,MUTED)
    save('05-pythagoras-proof.svg','Pythagoras is equivalent to zero dot product for real vectors','Expanding the squared norm of x+y produces x transpose x plus x transpose y plus y transpose x plus y transpose y. The middle real scalars agree, so the cross term is twice x transpose y. The Pythagorean equality holds exactly when the dot product is zero.',b,735)

def subspace_definition():
    b=heading('ORTHOGONAL SUBSPACES · EVERY VECTOR AGAINST EVERY VECTOR')
    b+=c(120,'S ⟂ T ⇔ sᵀt = 0 for every s ∈ S, t ∈ T',29)
    b+=c(204,'A basis test: UᵀV = 0',33,BLUE)+rule(248)
    b+=text(200,325,'U',29,GREEN,'middle')+matrix(160,370,[[1],[0],[0]],cell=65,size=31,color=GREEN)
    b+=text(560,325,'V',29,BLUE,'middle')+matrix(490,370,[[0,0],[1,0],[0,1]],cell=65,size=31,color=BLUE)
    b+=c(585,'span{e₁} ⟂ span{e₂, e₃}',31,GOLD)
    b+=c(655,'Check all cross-pairs of basis vectors.',28)
    b+=c(723,'Bilinearity then gives every pair of linear combinations.',23,MUTED)
    save('06-subspace-definition.svg','A cross-basis test for orthogonal subspaces','Subspaces S and T are orthogonal when every s in S is perpendicular to every t in T. With basis columns U and V this means U transpose V is zero. The coordinate example U=e1 and V=[e2,e3] in R3 has all cross-products zero.',b,775)

def wall_floor():
    b=heading('WALL AND FLOOR · A RIGHT DIHEDRAL ANGLE IS A DIFFERENT TEST')
    def p(x,y,z):return 400+125*x-90*y,355+35*x+60*y-115*z
    b+=polygon([p(-1,-1,0),p(1,-1,0),p(1,1,0),p(-1,1,0)],GREEN)
    b+=polygon([p(-1,0,-1),p(1,0,-1),p(1,0,1),p(-1,0,1)],BLUE)
    b+=line(*p(-1.3,0,0),*p(1.3,0,0),GOLD,4,arrow=True)
    b+=dot(*p(0,0,0),INK,4)
    b+=text(185,180,'Wall: span{e₁, e₃}',25,BLUE)
    b+=text(535,489,'Floor',25,GREEN)
    b+=text(585,355,'Shared e₁',25,GOLD)
    b+=c(591,'e₁ belongs to both planes, but e₁ᵀe₁ = 1.',29)
    b+=c(660,'These two vector subspaces are not orthogonal.',28,BLUE)
    b+=c(731,'Projected illustration: displayed angles are schematic.',23,MUTED)
    save('07-wall-floor.svg','The two coordinate planes share a nonzero line','The floor span(e1,e2) and wall span(e1,e3) share the line span(e1). The common nonzero vector e1 has self-dot-product one, violating the every-pair condition. The illustration is a parallel projection of the coordinate planes.',b,780)

def line_examples():
    b=heading('ZERO INTERSECTION IS NECESSARY · IT IS NOT SUFFICIENT')
    for cx,orth in [(210,True),(590,False)]:
        cy=315
        b+=line(cx-135,cy,cx+135,cy,GREEN,3,arrow=True)
        if orth:b+=line(cx,cy+135,cx,cy-135,BLUE,3,arrow=True)
        else:b+=line(cx-105,cy+105,cx+105,cy-105,GOLD,3,arrow=True)
        b+=dot(cx,cy,INK,3)
        b+=text(cx,120,'Orthogonal' if orth else 'Oblique',30,BLUE if orth else GOLD,'middle')
        b+=text(cx,505,'e₁ᵀe₂ = 0' if orth else 'e₁ᵀ(1, 1)ᵀ = 1',26,BLUE if orth else GOLD,'middle')
    b+=rule(550)+c(617,'Both pairs of lines meet only at zero.',29)
    b+=c(687,'A line is always orthogonal to {0}, never to all of R².',24,MUTED)
    save('08-line-examples.svg','Orthogonal and oblique lines have the same zero intersection','The left pair consists of the two coordinate axes with perpendicular directions e1 and e2. The right pair consists of span e1 and span(1,1), whose directions have dot product one. Both pairs intersect only at zero, showing that zero intersection does not imply orthogonality.',b,740)

def row_proof():
    b=heading('THE HOMOGENEOUS EQUATIONS ALREADY CONTAIN THE DOT PRODUCTS')
    b+=c(121,'x ∈ N(A) ⇒ Ax = 0',35)
    b+=matrix(100,200,[['a₁ᵀ'],['a₂ᵀ'],['⋮'],['aₘᵀ']],cell=100,size=30,color=GREEN)
    b+=text(275,295,'x =',33,GREEN)
    b+=matrix(360,200,[[0],[0],['⋮'],[0]],cell=60,size=30,color=BLUE)
    b+=text(530,239,'a₁ᵀx = 0',29,BLUE)+text(530,309,'a₂ᵀx = 0',29,BLUE)+text(530,379,'aₘᵀx = 0',29,BLUE)
    b+=rule(457)+c(538,'Every row is perpendicular to x.',32)
    b+=c(614,'Now check every combination of the rows.',28,GOLD)
    b+=c(691,'The row space includes more than the displayed row list.',23,MUTED)
    save('09-row-null-proof.svg','Ax zero is a list of zero row-dot-products','Writing A as rows a1 transpose through am transpose, Ax=0 says a_i transpose x=0 for each row. Thus a nullspace vector is perpendicular to every row. The next step extends the statement to their full span.',b,740)

def pairs():
    b=heading('ONE PROOF GIVES BOTH ORTHOGONAL PAIRS')
    b+=c(119,'r = c₁a₁ + ⋯ + cₘaₘ',32)
    b+=c(211,'rᵀx = c₁(a₁ᵀx) + ⋯ + cₘ(aₘᵀx) = 0',28,BLUE)+rule(267)
    b+=c(351,'In Rⁿ: C(Aᵀ) ⟂ N(A)',35)
    b+=c(429,'Apply the same statement to Aᵀ.',27,MUTED)
    b+=c(513,'In Rᵐ: C(A) ⟂ N(Aᵀ)',35,BLUE)
    b+=c(627,'Every row combination; every null vector.',29,GOLD)
    b+=c(700,'Each pair lives in one common ambient space.',24,MUTED)
    save('10-two-orthogonal-pairs.svg','Linear combinations and transposition establish the two pairs','For a null vector x, every row-dot-product is zero. A row combination r has r transpose x equal to the same linear combination of zeros. Hence row space is perpendicular to nullspace in Rn. Applying the proof to A transpose gives column space perpendicular to left nullspace in Rm.',b,750)

def normal_plane():
    b=heading('RANK ONE IN THREE COLUMNS · A NORMAL LINE AND A NULL PLANE')
    b+=text(70,158,'A =',31,GREEN)+matrix(190,100,[[1,2,5],[2,4,10]],cell=65,size=31,color=GREEN)
    b+=text(590,144,'rank 1',30,GOLD,'middle')
    # Coordinates are resolved in two orthonormal null directions and the unit normal.
    # This parallel projection displays the actual line-plane incidence, not 3D angles.
    def p(u,v,w):return 400+130*u-75*v,405+35*u+55*v-120*w
    b+=polygon([p(-1,-1,0),p(1,-1,0),p(1,1,0),p(-1,1,0)],BLUE)
    b+=line(*p(0,0,-1.25),*p(0,0,1.4),GREEN,3,arrow=True)+dot(*p(0,0,0),INK,4)
    b+=text(430,260,'span{(1, 2, 5)ᵀ}',25,GREEN)
    b+=text(80,533,'N(A): x₁ + 2x₂ + 5x₃ = 0',27,BLUE)
    b+=c(623,'Basis: (−2, 1, 0)ᵀ and (−5, 0, 1)ᵀ',29)
    b+=c(691,'1 + 2 = 3: the dimensions fill R³.',29,GOLD)
    b+=c(754,'Parallel projection; the plane is perpendicular in R³.',23,MUTED)
    save('11-normal-and-plane.svg','A rank-one row space and its perpendicular null plane','A=[1,2,5;2,4,10] has row-space line span(1,2,5). The nullspace is the plane x1+2x2+5x3=0, with basis (-2,1,0) and (-5,0,1). The illustration uses a parallel projection in an orthonormal frame adapted to this actual plane and normal. Dimensions one and two fill R3.',b,805)

def complements():
    b=heading('ORTHOGONAL COMPLEMENT · ALL THE PERPENDICULAR DIRECTIONS')
    b+=c(124,'N(A) = C(Aᵀ)⊥',37)
    b+=c(208,'N(Aᵀ) = C(A)⊥',37,BLUE)+rule(261)
    b+=c(345,'Rⁿ = C(Aᵀ) ⊕ N(A)',35)
    b+=c(430,'Rᵐ = C(A) ⊕ N(Aᵀ)',35,BLUE)
    b+=c(533,'Every vector has a unique sum decomposition.',28,GOLD)
    b+=c(609,'Orthogonality alone need not fill the ambient space.',25)
    b+=c(682,'Two orthogonal lines in R³ leave a direction missing.',24,MUTED)
    save('12-complements.svg','Orthogonal complement identities and unique decompositions','Nullspace equals the full orthogonal complement of row space, and left nullspace equals the full orthogonal complement of column space. Their dimensions add to the ambient dimensions, giving direct sums Rn and Rm. Orthogonal lines in R3 alone need not be complements.',b,735)

def inconsistent():
    b=heading('THE COMING PROBLEM · CHOOSE A CLOSEST ATTAINABLE VECTOR')
    o=(160,430);p=(540,430);q=(540,170)
    b+=line(80,430,735,430,GREEN,2,arrow=True)
    b+=line(*o,*p,GREEN,3,arrow=True)+line(*o,*q,GOLD,3,arrow=True)+line(*p,*q,BLUE,3,arrow=True)
    b+=line(520,430,520,410,MUTED,1.5)+line(520,410,540,410,MUTED,1.5)
    b+=dot(*o,INK,4)+dot(*p,GREEN,5)+dot(*q,GOLD,5)
    b+=text(690,475,'C(A)',28,GREEN,'middle')+text(568,165,'b',33,GOLD)
    b+=text(340,470,'p = Ax̂',29,GREEN,'middle')+text(565,310,'e = b − p',26,BLUE)
    b+=c(567,'b outside C(A): no exact solution.',30)
    b+=c(640,'Least squares minimizes ‖b − Ax̂‖².',31,BLUE)
    b+=c(714,'Schematic preview of projection, developed in Lecture 15.',23,MUTED)
    save('13-inconsistent-systems.svg','Least squares is a closest-point problem','A schematic column-space line contains the fitted vector p=A xhat. The vector b lies outside it; the residual e=b-p is perpendicular to the line at the closest point. The next lecture develops projection. Ordinary least squares minimizes the squared norm of this residual.',b,765)

def normal_equations():
    b=heading('THE NORMAL EQUATIONS · A SQUARE SYMMETRIC MATRIX APPEARS')
    b+=c(124,'A: m × n; AᵀA: n × n',33)
    b+=c(213,'(AᵀA)ᵀ = AᵀA',35,BLUE)+rule(269)
    b+=c(366,'AᵀA x̂ = Aᵀb',43)
    b+=c(465,'e = b − Ax̂ ⇒ Aᵀe = 0',33,BLUE)
    b+=c(555,'The residual is perpendicular to every column.',27,GOLD)
    b+=c(640,'Exact algebra: the geometric justification comes next.',24,MUTED)
    save('14-normal-equations.svg','Normal equations impose perpendicular residual','For m by n A the Gram matrix A transpose A is n by n and symmetric. The normal equations are A transpose A xhat=A transpose b. Rearrangement says A transpose times residual b-A xhat is zero, so the residual is perpendicular to every column.',b,700)

def full_gram():
    b=heading('INDEPENDENT COLUMNS · THE GRAM MATRIX STORES COLUMN DOT PRODUCTS')
    b+=text(190,110,'A',32,GREEN,'middle')+matrix(110,155,[[1,1],[1,2],[1,5]],cell=70,size=33,color=GREEN)
    b+=text(570,110,'AᵀA',32,BLUE,'middle')+matrix(480,175,[[3,8],[8,30]],cell=85,size=33,color=BLUE)
    b+=c(399,'3 = 1 + 1 + 1; 8 = 1 + 2 + 5',29)
    b+=c(470,'30 = 1 + 4 + 25',30,BLUE)+rule(515)
    b+=c(593,'det(AᵀA) = 90 − 64 = 26',34,GOLD)
    b+=c(666,'rank A = rank(AᵀA) = 2',30)
    b+=c(733,'The column space is a plane in R³; the Gram matrix is invertible.',22,MUTED)
    save('15-full-rank-gram.svg','The full-rank Gram matrix is invertible','A=[1,1;1,2;1,5] has independent columns. Their Gram matrix is [3,8;8,30]. The entries are pairwise dot products and the determinant is 26. Both A and its Gram matrix have rank two.',b,785)

def rank_one_gram():
    b=heading('DEPENDENT COLUMNS · THE SAME DEPENDENCE SURVIVES IN AᵀA')
    b+=text(190,110,'A',32,GREEN,'middle')+matrix(110,155,[[1,3],[1,3],[1,3]],cell=70,size=33,color=GREEN)
    b+=text(570,110,'AᵀA',32,BLUE,'middle')+matrix(480,175,[[3,9],[9,27]],cell=85,size=33,color=BLUE)
    b+=c(392,'Column 2 = 3 × column 1',30)
    b+=c(466,'det(AᵀA) = 81 − 81 = 0',33,GOLD)+rule(513)
    b+=text(175,634,'z =',31,GREEN)+matrix(275,566,[[-3],[1]],cell=65,size=32,color=GREEN)
    b+=text(520,600,'Az = 0',31,BLUE,'middle')+text(520,666,'AᵀAz = 0',31,BLUE,'middle')
    b+=c(750,'Both ranks are 1; both nullspaces have dimension 1.',25,MUTED)
    save('16-rank-one-gram.svg','The rank-one matrix and its singular Gram product','A=[1,3;1,3;1,3] has column two three times column one. Its Gram matrix is [3,9;9,27] and has determinant zero. The vector (-3,1) is annihilated by both matrices; both ranks are one.',b,800)

def gram_kernel():
    b=heading('THE KEY THEOREM · A SQUARED NORM PROVES THE REVERSE INCLUSION')
    b+=c(117,'Ax = 0 ⇒ AᵀAx = 0',32)
    b+=c(204,'AᵀAx = 0 ⇒',32,BLUE)
    b+=c(281,'0 = xᵀAᵀAx = ‖Ax‖² ⇒ Ax = 0',31,GOLD)+rule(335)
    b+=c(417,'N(AᵀA) = N(A)',37)
    b+=c(496,'rank(AᵀA) = rank A',33,BLUE)
    b+=c(584,'AᵀA invertible ⇔ columns of A independent',29)
    b+=c(660,'Positive semidefinite always; positive definite in that case.',24,GOLD)
    b+=c(732,'The proof completes the theorem stated in the lecture.',23,MUTED)
    save('17-gram-nullspace.svg','Equality of Gram and original nullspaces','Ax zero implies A transpose A x zero. Conversely, A transpose A x zero gives x transpose A transpose A x=norm Ax squared=zero, hence Ax zero. Since both have n columns, equal nullity gives equal rank. The Gram matrix is invertible and positive definite exactly for independent columns.',b,785)

if __name__=='__main__':
    for f in [four_spaces,dot_product,length_squared,right_triangle,pythagoras,subspace_definition,wall_floor,line_examples,row_proof,pairs,normal_plane,complements,inconsistent,normal_equations,full_gram,rank_one_gram,gram_kernel]:f()
    print(f'Redrew 17 Lecture 14 figures in {d.OUT}')
