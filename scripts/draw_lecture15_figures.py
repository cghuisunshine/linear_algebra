#!/usr/bin/env python3
"""Draw Lecture 15's projection geometry, formulas, and fitted-data example."""
from pathlib import Path
from math import hypot
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-15/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=29,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def polygon(points,color):return '<polygon points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in points)+f'" fill="{color}" fill-opacity=".09" stroke="{color}" stroke-width="1.6"/>'

def line_geometry():
    b=heading('PROJECTION ON A LINE · THE ERROR IS PERPENDICULAR')
    def p(x,y):return 145+120*x,560-120*y
    o,foot,tip=p(0,0),p(1,2),p(3,1)
    b+=line(*p(-.4,-.8),*p(1.8,3.6),GREEN,1.5,arrow=True)
    b+=line(*o,*foot,GREEN,3,arrow=True)+line(*o,*tip,GOLD,3,arrow=True)+line(*foot,*tip,BLUE,3,arrow=True)
    # Right-angle marker follows the two actual perpendicular leg directions.
    u=(-1/hypot(1,2),2/hypot(1,2));v=(2/hypot(2,1),1/hypot(2,1))
    q=lambda s,t:(foot[0]+18*(s*u[0]+t*v[0]),foot[1]+18*(s*u[1]+t*v[1]))
    b+=line(*q(1,0),*q(1,1),MUTED,1.4)+line(*q(1,1),*q(0,1),MUTED,1.4)
    b+=dot(*o,INK,4)+dot(*foot,GREEN,5)+dot(*tip,GOLD,5)
    b+=text(385,145,'line span{a}',27,GREEN)
    b+=text(foot[0]-20,foot[1]-23,'p = (1, 2)ᵀ',26,GREEN,'end')
    b+=text(tip[0]+20,tip[1]+5,'b = (3, 1)ᵀ',26,GOLD)
    b+=text(440,343,'e = (2, −1)ᵀ',25,BLUE)
    b+=text(o[0]-18,o[1]+25,'0',21,MUTED,'middle')
    b+=c(681,'aᵀe = 0; p is a multiple of a.',29)
    b+=c(747,'Illustrative coordinates added; formulas follow the board.',23,MUTED)
    save('01-line-geometry.svg','The closest point on the line has perpendicular error','The coordinate illustration uses a=(1,2), b=(3,1), projection p=(1,2), and error e=(2,-1). The displayed segments use one equal scale on both axes, so the projection leg and error are perpendicular. The formulas and right-angle construction follow the lecture.',b,795)

def line_formulas():
    b=heading('ONE COEFFICIENT · THE RIGHT ANGLE BECOMES ONE EQUATION')
    for y,s,color in [(120,'aᵀ(b − a x̂) = 0',GREEN),(220,'(aᵀa)x̂ = aᵀb',BLUE),(330,'x̂ = (aᵀb)/(aᵀa)',GOLD),(440,'p = a x̂',GREEN)]:b+=c(y,s,35,color)
    b+=rule(492)+c(568,'a ≠ 0 ⇒ aᵀa = ‖a‖² > 0',31)
    b+=c(639,'Example: a = (1, 2)ᵀ; b = (3, 1)ᵀ.',27,BLUE)
    b+=c(708,'aᵀb = aᵀa = 5 ⇒ x̂ = 1.',29)
    save('02-line-formulas.svg','The line projection coefficient and projected vector','Perpendicular error gives a transpose times b-a xhat equal to zero. Rearrangement yields xhat=(a transpose b)/(a transpose a), then p=a xhat. The denominator is positive for nonzero a. The added coordinate example has numerator and denominator both five.',b,760)

def scaling():
    b=heading('SCALE THE INPUT OR THE BASIS DIRECTION · DIFFERENT EFFECTS')
    b+=c(125,'b → 2b',39)
    b+=c(204,'x̂ → 2x̂; p → 2p',34,BLUE)
    b+=c(269,'Projection is linear in b.',27,MUTED)+rule(315)
    b+=c(402,'a → ca, c ≠ 0',35)
    b+=c(478,'x̂ → x̂/c; p stays fixed',33,GOLD)
    b+=c(559,'(ca)(x̂/c) = a x̂',33)
    b+=c(650,'The target line has not changed.',29,BLUE)
    b+=c(723,'Changing a’s coordinates changes the coefficient, not the point.',22,MUTED)
    save('03-scaling.svg','Input scaling and basis scaling have different effects','Doubling b doubles the projection. Replacing the nonzero direction a by c a divides the coefficient by c and leaves the projected point unchanged. Projection depends on the target line, not the chosen scale of its basis.',b,775)

def rank_one_matrix():
    b=heading('THE MATRIX OF THE LINE PROJECTION · OUTER PRODUCT OVER A SCALAR')
    b+=c(120,'p = Pb; P = aaᵀ/(aᵀa)',36)
    b+=c(205,'aaᵀ: m × m; aᵀa: one scalar',30,BLUE)+rule(258)
    b+=text(150,408,'P = 1/5',32,GREEN)+matrix(355,335,[[1,2],[2,4]],cell=75,size=36,color=GREEN)
    b+=c(535,'For the illustrative a = (1, 2)ᵀ.',28)
    b+=c(611,'Pb = (1, 2)ᵀ when b = (3, 1)ᵀ.',28,BLUE)
    b+=c(695,'A column-times-row matrix cannot cancel a row-times-column scalar.',21,MUTED)
    save('04-rank-one-projector.svg','The line projector is a rank-one matrix','P=aa transpose/(a transpose a). The numerator is an outer product matrix and the denominator is a scalar. For a=(1,2), P is one fifth of [1,2;2,4]. It maps b=(3,1) to (1,2).',b,745)

def range_rank():
    b=heading('THE RANGE AND KERNEL · KEEP THE PARALLEL PART, REMOVE THE REST')
    ox,oy=400,340
    b+=line(ox-105,oy+210,ox+105,oy-210,GREEN,3,arrow=True)
    b+=line(ox-210,oy-105,ox+210,oy+105,BLUE,3,arrow=True)
    b+=dot(ox,oy,INK,4)
    b+=text(520,145,'C(P) = span{a}',27,GREEN)
    b+=text(545,485,'N(P) = a⊥',27,BLUE)
    b+=c(618,'Pa = a ⇒ the whole target line is attained.',28)
    b+=c(686,'rank P = 1; nullity P = m − 1',31,GOLD)
    b+=c(752,'R² illustration; the kernel can have higher dimension.',23,MUTED)
    save('05-range-and-rank.svg','The line is the range and its perpendicular is the kernel','Every Pb is a multiple of a, and Pa=a, so range P is the full line and rank is one. Pb vanishes exactly when a transpose b vanishes, so the kernel is the perpendicular space of dimension m-1. The drawing illustrates the two-dimensional case.',b,800)

def properties():
    b=heading('PROJECT TWICE · THE SECOND APPLICATION CHANGES NOTHING')
    b+=c(116,'Pᵀ = P',40)
    b+=c(207,'P² = P',40,BLUE)+rule(262)
    for x,label,color in [(105,'b',GOLD),(400,'p = Pb',GREEN),(695,'p',GREEN)]:b+=text(x,380,label,32,color,'middle')
    for x in [165,465]:b+=line(x,369,x+165,369,BLUE,2,arrow=True)+text(x+82,335,'P',26,BLUE,'middle')
    b+=c(502,'P(Pb) = Pb',35)
    b+=c(586,'Symmetry + idempotence ⇒ orthogonal projection.',28,GOLD)
    b+=c(669,'Idempotence alone does not require perpendicular error.',24,MUTED)
    save('06-projector-properties.svg','Symmetry and idempotence characterize an orthogonal projector','The real orthogonal projection matrix is symmetric and idempotent. It maps b to p and a second application leaves p fixed. A symmetric idempotent matrix projects orthogonally onto its range; idempotence alone can describe an oblique projection.',b,720)

def closest_system():
    b=heading('WHY PROJECT? · FIND THE CLOSEST RIGHT-HAND SIDE IN C(A)')
    b+=c(117,'Ax = b may have no solution.',32)
    b+=c(205,'Choose p ∈ C(A) closest to b.',32,BLUE)
    b+=c(302,'Solve A x̂ = p.',37,GOLD)+rule(356)
    b+=c(443,'minimize ‖b − Ax‖²',37)
    b+=c(535,'The fitted vector p is unique.',29,BLUE)
    b+=c(609,'Unique coefficients require independent columns.',27)
    b+=c(685,'A dependent column list may describe the same fitted vector many ways.',21,MUTED)
    save('07-closest-solvable-system.svg','Projection replaces an unattainable right side by a closest attainable one','When b is not in C(A), the equation Ax=b is inconsistent. Project b to p in C(A) and solve A xhat=p. The fitted point is unique. Coefficient uniqueness requires independent columns.',b,735)

def column_plane():
    b=heading('A COLUMN BASIS DESCRIBES THE PLANE · IT NEED NOT BE ORTHOGONAL')
    o=(385,435);u=(150,25);v=(-65,75)
    point=lambda s,t:(o[0]+s*u[0]+t*v[0],o[1]+s*u[1]+t*v[1])
    b+=polygon([point(-1,-1),point(1,-1),point(1,1),point(-1,1)],GREEN)
    b+=line(*o,*point(.9,0),GREEN,2.8,arrow=True)+line(*o,*point(0,.9),BLUE,2.8,arrow=True)
    p=point(.5,.15);tip=(p[0],p[1]-230)
    b+=line(*o,*tip,GOLD,3,arrow=True)+line(*p,*tip,BLUE,3,arrow=True)+line(*o,*p,GREEN,2.8,arrow=True)
    b+=dot(*o,INK,4)+dot(*p,GREEN,5)+dot(*tip,GOLD,5)
    b+=text(550,457,'a₁',28,GREEN)+text(275,530,'a₂',28,BLUE)
    b+=text(tip[0]+20,tip[1],'b',32,GOLD)+text(p[0]+20,p[1]-12,'p',30,GREEN)
    b+=text(tip[0]+22,tip[1]+118,'e = b − p',25,BLUE)
    b+=c(119,'A = [a₁ a₂]; p = A x̂',33)
    b+=c(624,'e is perpendicular to every vector in C(A).',28)
    b+=c(698,'Projected illustration; the two basis columns are independent.',23,MUTED)
    save('08-column-plane.svg','Projecting onto a plane described by a column basis','Independent columns a1 and a2 span the target plane C(A) and need not be orthogonal. The projected point p is a combination A xhat. The residual from p to b is perpendicular in the ambient space. The diagram is a parallel projection, so displayed angles are schematic.',b,750)

def normal_equations():
    b=heading('PERPENDICULAR TO EVERY COLUMN · STACK THE EQUATIONS')
    b+=c(117,'e = b − A x̂',35)
    b+=c(203,'a₁ᵀe = 0; a₂ᵀe = 0',33,BLUE)
    b+=c(296,'Aᵀe = 0',37,GOLD)+rule(347)
    b+=c(431,'Aᵀ(b − A x̂) = 0',35)
    b+=c(519,'AᵀA x̂ = Aᵀb',39,BLUE)
    b+=c(623,'‖b − Ax‖² = ‖e‖² + ‖A(x̂ − x)‖²',29)
    b+=c(700,'The orthogonal residual gives the minimum distance.',25,MUTED)
    save('09-normal-equations.svg','Stacking column-dot-product equations gives the normal equations','The residual e=b-A xhat must have zero dot product with each column of A. Stacking the equations gives A transpose e=0, or A transpose A xhat=A transpose b. Pythagoras then proves that any other residual has at least the same squared norm.',b,750)

def decomposition():
    b=heading('THE FOUR-SPACE INTERPRETATION · SPLIT b INTO TWO PERPENDICULAR PARTS')
    b+=c(125,'b = p + e',42)
    for x,label,space,formula,color in [(210,'Projected part','p ∈ C(A)','p = Pb',GREEN),(590,'Error part','e ∈ N(Aᵀ)','e = (I − P)b',BLUE)]:
        b+=text(x,265,label,29,color,'middle')+text(x,350,space,32,color,'middle')+text(x,436,formula,29,color,'middle')
    b+=c(536,'pᵀe = 0',35,GOLD)
    b+=c(622,'I − P projects onto the orthogonal complement.',27)
    b+=c(695,'Both pieces live in the same Rᵐ.',26,MUTED)
    save('10-orthogonal-decomposition.svg','The projected and residual parts are complementary','Every b in Rm splits uniquely into p in C(A) and e in N(A transpose). These parts are perpendicular. P produces p and I-P produces e; the latter is the complementary orthogonal projector.',b,745)

def coefficients():
    b=heading('BEST-FIT COEFFICIENTS · INDEPENDENCE MAKES THE GRAM MATRIX INVERTIBLE')
    b+=c(124,'G = AᵀA',35)
    b+=c(226,'G x̂ = Aᵀb',36,BLUE)
    b+=c(334,'x̂ = (AᵀA)⁻¹Aᵀb',39,GOLD)+rule(391)
    b+=c(474,'(n × n)(n × m)(m × 1) = n × 1',29)
    b+=c(554,'x̂ has n entries; p = A x̂ has m.',30,BLUE)
    b+=c(636,'One column: x̂ = (aᵀb)/(aᵀa).',29)
    b+=c(710,'If columns are redundant, choose a basis of the same target space.',22,MUTED)
    save('11-best-fit-coefficients.svg','The coefficient formula has n entries','With n independent columns, the Gram matrix A transpose A is invertible and xhat=(A transpose A) inverse A transpose b. The coefficient vector has n entries, while its fitted vector A xhat has m. For a single column the inverse reduces to scalar division.',b,760)

def three_formulas():
    b=heading('THREE OBJECTS · COEFFICIENTS, FITTED VECTOR, AND LINEAR OPERATOR')
    for y,label,formula,color in [(125,'Coefficients · n entries','x̂ = (AᵀA)⁻¹Aᵀb',GREEN),(335,'Projection · m entries','p = A x̂ = A(AᵀA)⁻¹Aᵀb',BLUE),(545,'Matrix · m × m','P = A(AᵀA)⁻¹Aᵀ',GOLD)]:
        b+=c(y,label,24,MUTED)+c(y+77,formula,32,color)
    b+=c(724,'p = Pb; range P = C(A).',31)
    save('12-three-formulas.svg','The three projection formulas in distinct dimensions','The coefficients xhat=(A transpose A) inverse A transpose b have n entries. The projected vector p=A xhat has m entries. The matrix P=A(A transpose A) inverse A transpose is m by m and maps b to p. The independent-column hypothesis is used throughout.',b,775)

def inverse_warning():
    b=heading('RECTANGULAR FACTORS · AᵀA CAN BE INVERTIBLE WHILE A HAS NO INVERSE')
    b+=c(122,'P = A(AᵀA)⁻¹Aᵀ',36)
    b+=c(212,'Do not split the inverse for rectangular A.',28,BLUE)+rule(261)
    b+=c(344,'Square invertible A: C(A) = Rᵐ ⇒ P = I.',29,GOLD)
    b+=c(430,'Tall full-column-rank A:',27)
    b+=c(502,'L = (AᵀA)⁻¹Aᵀ',33,BLUE)
    b+=c(576,'LA = Iₙ, but AL = P.',34)
    b+=c(679,'A left inverse need not be a two-sided inverse.',26,MUTED)
    save('13-rectangular-inverse.svg','The invalid cancellation and the valid square case','The inverse of A transpose A cannot be split into inverses of rectangular A and its transpose. A square invertible A does give P=I because the target is the whole space. For tall full-column-rank A, L=(A transpose A) inverse A transpose is a left inverse: LA=In, while AL is the projector P.',b,735)

def general_properties():
    b=heading('SYMMETRY AND IDEMPOTENCE · THE SAME TWO FACTS HOLD IN ANY TARGET DIMENSION')
    b+=c(119,'G = AᵀA; G⁻ᵀ = G⁻¹',31)
    b+=c(207,'Pᵀ = P',39,BLUE)+rule(258)
    b+=c(343,'P² = A G⁻¹(AᵀA)G⁻¹Aᵀ',31)
    b+=c(422,'= A G⁻¹G G⁻¹Aᵀ = P',31,BLUE)
    b+=c(513,'PA = A',37,GOLD)
    b+=c(605,'A second projection fixes every fitted vector.',28)
    b+=c(690,'Changing the column basis leaves P unchanged.',26,MUTED)
    save('14-general-properties.svg','The full-column-rank projector is symmetric and idempotent','The inverse Gram matrix is symmetric. Consequently P transpose equals P. Regrouping the middle A transpose A in P squared cancels its inverse and leaves P again. PA=A, and another independent basis for the same column space gives the same projector.',b,745)

def line_fit():
    b=heading('FITTING A LINE · USE ALL THREE VERTICAL ERRORS')
    def p(t,y):return 100+175*t,520-150*y
    b+=line(*p(0,0),*p(3.55,0),MUTED,1.5,arrow=True)+line(*p(0,0),*p(0,2.75),MUTED,1.5,arrow=True)
    b+=line(*p(.35,2/3+.35/2),*p(3.4,2/3+3.4/2),GREEN,2.8)
    for t,height in [(1,1),(2,2),(3,2)]:
        fit=2/3+t/2
        b+=line(*p(t,height),*p(t,fit),BLUE,2,'4 3')+dot(*p(t,height),GOLD,6)
        b+=text(p(t,height)[0]+12,p(t,height)[1]-16,f'({t}, {height})',22,GOLD)
        b+=text(p(t,0)[0],p(t,0)[1]+31,str(t),20,MUTED,'middle')
    b+=text(735,545,'t',25,MUTED)+text(80,111,'b',25,MUTED)
    b+=c(120,'Model: C + Dt',31)
    b+=c(623,'Completed fit: C = 2/3; D = 1/2',30,GREEN)
    b+=c(692,'The fitted line is an editorial preview of Lecture 16.',24,MUTED)
    save('15-line-fit-data.svg','The three data points and an editorial completed fit','The corrected points are (1,1), (2,2), and (3,2). The illustrated least-squares line is height two thirds plus t over two. Dashed vertical segments join each observation to its fitted height. The lecture sets up this problem and leaves the numerical solution for the next lecture; the plotted coefficients are an editorial preview.',b,745)

def design_matrix():
    b=heading('THE DESIGN MATRIX · EACH MEASUREMENT CONTRIBUTES A ROW (1, tᵢ)')
    for y,s,color in [(115,'C + D = 1',GREEN),(187,'C + 2D = 2',BLUE),(259,'C + 3D = 2',GOLD)]:b+=c(y,s,34,color)
    b+=rule(309)
    b+=matrix(110,370,[[1,1],[1,2],[1,3]],cell=65,size=32,color=GREEN)
    b+=matrix(335,370,[['C'],['D']],cell=65,size=32,color=BLUE)
    b+=text(450,438,'=',35,MUTED)+matrix(525,370,[[1],[2],[2]],cell=65,size=32,color=GOLD)
    b+=c(591,'Three equations; two unknowns; no exact fit.',29)
    b+=c(665,'Columns: constant height and time.',28,BLUE)
    b+=c(732,'The first two equations predict height 3 at t = 3, not 2.',24,MUTED)
    save('16-design-matrix.svg','The final three by two system from the board','The desired equations C+D=1, C+2D=2, C+3D=2 form A=[1,1;1,2;1,3], coefficient vector (C,D), and b=(1,2,2). The first two equations force C=0,D=1, contradicting the third. The design columns are independent, so the least-squares coefficients are unique.',b,785)

def line_fit_normal():
    b=heading('EDITORIAL NUMERICAL PREVIEW · COMPLETE THE NORMAL SYSTEM')
    b+=text(245,117,'AᵀA',31,GREEN,'middle')+matrix(155,160,[[3,6],[6,14]],cell=75,size=34,color=GREEN)
    b+=text(570,117,'Aᵀb',31,BLUE,'middle')+matrix(535,160,[[5],[11]],cell=65,size=34,color=BLUE)
    b+=c(344,'3C + 6D = 5; 6C + 14D = 11',30)
    b+=c(425,'C = 2/3; D = 1/2',36,GOLD)+rule(478)
    b+=c(553,'p = (7/6, 5/3, 13/6)ᵀ',30)
    b+=c(622,'e = (−1/6, 1/3, −1/6)ᵀ',30,BLUE)
    b+=c(692,'Aᵀe = 0; ‖e‖² = 1/6',31)
    b+=c(756,'The recording leaves this numerical completion for Lecture 16.',23,MUTED)
    save('17-line-fit-normal-system.svg','An editorial completion of the line-fit normal equations','For the board data the Gram matrix is [3,6;6,14] and A transpose b=(5,11). Solving gives intercept two thirds and slope one half. Fitted heights are (7/6,5/3,13/6); residual is (-1/6,1/3,-1/6), orthogonal to both columns and with squared norm one sixth. The arithmetic is an editorial preview.',b,805)

if __name__=='__main__':
    for f in [line_geometry,line_formulas,scaling,rank_one_matrix,range_rank,properties,closest_system,column_plane,normal_equations,decomposition,coefficients,three_formulas,inverse_warning,general_properties,line_fit,design_matrix,line_fit_normal]:f()
    print(f'Redrew 17 Lecture 15 figures in {d.OUT}')
