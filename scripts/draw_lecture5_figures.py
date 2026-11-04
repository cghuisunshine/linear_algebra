#!/usr/bin/env python3
"""Vector reconstructions of Lecture 5's matrix and subspace examples."""
from pathlib import Path
from math import pi, e
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1] / 'book/lecture-5/figures'
d.OUT.mkdir(parents=True, exist_ok=True)
text, matrix, line, dot, save = d.text, d.matrix, d.line, d.dot, d.save
GREEN, GOLD, BLUE, INK, MUTED = d.GREEN, d.GOLD, d.BLUE, d.INK, d.MUTED


def heading(value):
    return text(35, 40, value, 13, MUTED, cls='small')


def rule(y):
    return line(35, y, 765, y, MUTED, .7)


def permuted_lu():
    b = heading('RECORD THE ROW ORDER WITH A PERMUTATION MATRIX')
    b += text(400, 115, 'PA = LU', 43, GREEN, 'middle')
    b += text(400, 175, 'P reorders the rows of A.', 25, BLUE, 'middle') + rule(215)
    b += text(245, 280, 'L: lower triangular', 27, GREEN, 'middle')
    b += text(565, 280, 'U: upper triangular', 27, GOLD, 'middle')
    b += matrix(165, 315, [[1,0,0],['ℓ₂₁',1,0],['ℓ₃₁','ℓ₃₂',1]], cell=55, size=25, color=GREEN)
    b += matrix(485, 315, [['p₁','*','*'],[0,'p₂','*'],[0,0,'p₃']], cell=55, size=25, color=GOLD)
    b += text(400, 505, 'If no rows move, P = I and A = LU.', 26, INK, 'middle')
    b += text(400, 559, 'Every invertible square matrix permits PA = LU.', 21, MUTED, 'middle')
    save('01-permuted-lu.svg', 'Elimination with row exchanges', 'PA=LU. P permutes rows, L is unit lower triangular with multipliers below its diagonal, and U is upper triangular with nonzero pivots on its diagonal. When P is I, this is A=LU.', b, 600)


def permutation_review():
    b = heading('THE TRANSPOSE UNDOES A PERMUTATION')
    for x, label, values, color in [
        (65, 'P', [[0,1,0],[0,0,1],[1,0,0]], GREEN),
        (315, 'Pᵀ', [[0,0,1],[1,0,0],[0,1,0]], BLUE),
        (610, 'I', [[1,0,0],[0,1,0],[0,0,1]], GOLD),
    ]:
        b += text(x+65, 100, label, 27, color, 'middle')
        b += matrix(x, 130, values, cell=43, size=27, color=color)
    b += text(535, 201, '=', 32) + rule(310)
    b += text(400, 377, 'P⁻¹ = Pᵀ;    PᵀP = PPᵀ = I', 31, GREEN, 'middle')
    b += text(400, 448, 'n! row reorderings', 31, GOLD, 'middle')
    b += text(400, 508, '4! = 24    ·    5! = 120', 27, BLUE, 'middle')
    save('02-permutation-review.svg', 'Permutation inverse and count', 'A three-cycle permutation multiplied by its transpose is the identity. Every permutation has inverse equal to transpose. The number of n by n permutation matrices is n factorial, including the identity.', b, 555)


def rectangle_transpose():
    b = heading('TRANSPOSE: TURN EACH COLUMN INTO A ROW')
    b += text(180, 105, 'B: 3 × 2', 28, GREEN, 'middle')
    b += text(590, 105, 'Bᵀ: 2 × 3', 28, BLUE, 'middle')
    b += matrix(120, 145, [[1,3],[2,3],[4,1]], cell=54, size=32, color=GREEN)
    b += matrix(505, 165, [[1,2,4],[3,3,1]], cell=54, size=32, color=BLUE)
    b += line(300, 205, 450, 205, MUTED, 2, arrow=True)
    b += text(375, 181, 'transpose', 19, MUTED, 'middle') + rule(330)
    b += text(400, 397, '(Bᵀ)ᵢⱼ = Bⱼᵢ', 35, GREEN, 'middle')
    b += text(400, 463, 'm × n becomes n × m', 29, GOLD, 'middle')
    b += text(400, 523, '(Bᵀ)ᵀ = B', 29, BLUE, 'middle')
    save('03-rectangle-transpose.svg', 'Transpose of the lecture rectangle', 'The three by two B=[1,3;2,3;4,1] transposes to [1,2,4;3,3,1]. Row and column indices switch, and transposing twice returns B.', b, 565)


def symmetry():
    b = heading('MATCH ENTRIES ACROSS THE DIAGONAL')
    values = [[3,1,7],[1,2,9],[7,9,4]]
    for x, label in [(100, 'S'), (525, 'Sᵀ')]:
        b += text(x+90, 105, label, 29, GREEN, 'middle')
        b += matrix(x, 140, values, cell=55, size=30)
        for (i,j), color in [((0,1),GREEN),((1,0),GREEN),((0,2),BLUE),((2,0),BLUE),((1,2),GOLD),((2,1),GOLD)]:
            b += f'<circle cx="{x+7+55*(j+.5)}" cy="{161+i*41}" r="19" fill="none" stroke="{color}" stroke-width="1.3"/>'
    b += text(385, 210, '=', 36, GREEN) + rule(325)
    b += text(400, 397, 'Sᵀ = S', 38, GREEN, 'middle')
    b += text(400, 463, '1 matches 1   ·   7 matches 7   ·   9 matches 9', 25, BLUE, 'middle')
    b += text(400, 522, 'The diagonal entries keep their positions.', 21, MUTED, 'middle')
    save('04-symmetry.svg', 'The symmetric matrix on the lecture board', 'S=[3,1,7;1,2,9;7,9,4] equals its transpose. The paired off-diagonal entries 1, 7, and 9 are circled in matching colors.', b, 565)


def symmetric_product():
    b = heading('RᵀR IS SYMMETRIC: COMPLETE THE DOT PRODUCTS')
    for x, y, label, values, color in [
        (45,130,'Rᵀ',[[1,3],[2,3],[4,1]],GREEN),
        (265,150,'R',[[1,2,4],[3,3,1]],BLUE),
        (585,130,'RᵀR',[[10,11,7],[11,13,11],[7,11,17]],GOLD),
    ]:
        b += text(x+65, 100, label, 26, color, 'middle')
        b += matrix(x, y, values, cell=43, size=27, color=color)
    b += text(505, 200, '=', 32) + rule(305)
    b += text(400, 365, '(1, 3) · (1, 3) = 10', 28, GREEN, 'middle')
    b += text(400, 424, '(1, 3) · (2, 3) = (2, 3) · (1, 3) = 11', 26, BLUE, 'middle')
    b += text(400, 483, '(1, 3) · (4, 1) = (4, 1) · (1, 3) = 7', 26, GOLD, 'middle')
    b += text(400, 543, 'The full matrix completes the board calculation.', 20, MUTED, 'middle')
    save('05-symmetric-product.svg', 'Completed symmetric product', 'The product [1,3;2,3;4,1] times [1,2,4;3,3,1] is [10,11,7;11,13,11;7,11,17]. Off-diagonal pairs match because exchanging the vectors does not change a real dot product.', b, 585)


def transpose_proof():
    b = heading('TAKE THE TRANSPOSE AND RECOVER THE SAME PRODUCT')
    for y, value, color in [(120,'(AB)ᵀ = BᵀAᵀ',BLUE),(230,'(RᵀR)ᵀ = Rᵀ(Rᵀ)ᵀ',GREEN),(330,'= RᵀR',GOLD)]:
        b += text(400, y, value, 35, color, 'middle')
    b += rule(390)
    b += text(400, 451, 'Double transposition gives (Rᵀ)ᵀ = R.', 25, GREEN, 'middle')
    b += text(400, 511, 'For real m × n R, RᵀR is n × n and symmetric.', 23, MUTED, 'middle')
    save('06-transpose-proof.svg', 'General symmetry proof for R transpose R', 'Transposing a product reverses its factors. Therefore (R transpose R) transpose equals R transpose times (R transpose) transpose, which equals R transpose R. This proves symmetry for any real rectangular R.', b, 555)


def plane_vectors():
    b = heading('R² CONTAINS EVERY REAL TWO-COMPONENT VECTOR')
    def p(x,y): return 325+51*x, 325-51*y
    b += line(85,325,680,325,MUTED,1.3,arrow=True)+line(325,500,325,65,MUTED,1.3,arrow=True)
    b += text(687,351,'x₁',19,MUTED)+text(337,77,'x₂',19,MUTED)
    for x,y,color in [(3,2,GREEN),(pi,e,BLUE),(-3,-2,GOLD)]:
        b += line(*p(0,0),*p(x,y),color,3,arrow=True)
    b += text(495,246,'(3, 2)',24,GREEN)
    b += text(505,171,'(π, e)',24,BLUE)
    b += text(83,462,'(−3, −2)',24,GOLD)
    b += dot(*p(0,0),INK,5)+text(341,353,'(0, 0)',21,INK)
    b += rule(525)
    b += text(400,580,'v + (−v) = 0     ·     0v = 0',28,GREEN,'middle')
    b += text(400,630,'Removing the origin destroys closure.',22,MUTED,'middle')
    save('07-plane-vectors.svg','Vectors in the real plane','The vectors (3,2), (pi,e), and (-3,-2) are drawn to the same coordinate scale in R squared. The origin is also in the space: v plus its opposite and zero times v both give zero.',b,675)


def ambient_space():
    b = heading('COMPONENT COUNT IDENTIFIES THE AMBIENT SPACE')
    for x, label, values, color in [(175,'R²',[[3],[2]],GREEN),(545,'R³',[[3],[2],[0]],BLUE)]:
        b += text(x+30,105,label,34,color,'middle')
        b += matrix(x,145,values,cell=60,size=33,color=color)
    b += text(205,335,'Two components',24,GREEN,'middle')
    b += text(575,335,'Three components',24,BLUE,'middle')
    b += rule(385)
    b += text(400,445,'A zero entry still counts as an entry.',27,GOLD,'middle')
    b += text(400,509,'Rⁿ: all columns with n real components',28,GREEN,'middle')
    b += text(400,570,'A line in R² is one-dimensional, with two-component vectors.',19,MUTED,'middle')
    save('08-ambient-space.svg','Components and ambient space','The column [3;2] belongs to R squared; [3;2;0] belongs to R cubed. A zero third component does not make the latter a two-component vector. A line can have one independent direction while its vectors have two components.',b,615)


def quadrant():
    b = heading('ONE QUADRANT FAILS MULTIPLICATION BY NEGATIVE SCALARS')
    def p(x,y):return 420+18*x,250-18*y
    b += '<rect x="420" y="70" width="310" height="180" fill="#e1eadb"/>'
    b += line(80,250,750,250,MUTED,1.3,arrow=True)+line(420,485,420,60,MUTED,1.3,arrow=True)
    b += text(737,279,'x',20,MUTED)+text(434,73,'y',20,MUTED)
    b += text(570,119,'Q: x ≥ 0, y ≥ 0',23,GREEN,'middle')
    b += line(*p(0,0),*p(3,2),GREEN,3.2,arrow=True)
    b += text(500,214,'v = (3, 2)',23,GREEN)
    b += line(*p(0,0),*p(-15,-10),GOLD,3.2,arrow=True)
    b += text(78,474,'−5v = (−15, −10)',24,GOLD)
    b += dot(*p(0,0),INK,4)+text(432,278,'0',18,MUTED)
    b += rule(525)
    b += text(400,581,'Closed under addition, but not all scalar multiplication.',22,BLUE,'middle')
    b += text(400,634,'Containing zero alone is not enough.',23,GOLD,'middle')
    save('09-quadrant.svg','Why the nonnegative quadrant is not a subspace','Q consists of vectors with x and y both nonnegative. The positive vector (3,2) is in Q, while minus five times it, (-15,-10), is outside Q. Vectors are drawn to one coordinate scale.',b,675)


def subspace_line():
    b = heading('A SUBSPACE LINE MUST PASS THROUGH THE ORIGIN')
    def p(x,y):return 270+51*x,390-51*y
    b += line(85,390,700,390,MUTED,1.3,arrow=True)+line(270,490,270,75,MUTED,1.3,arrow=True)
    b += line(*p(-3,-1.5),*p(6,3),GREEN,3)
    b += line(*p(-3,.5),*p(6,5),BLUE,2,'7 5')
    b += text(594,242,'y = x/2',23,GREEN)
    b += text(564,109,'y = x/2 + 2',22,BLUE)
    b += dot(*p(0,0),GREEN,5)+text(284,418,'0 belongs to L',20,GREEN)
    b += dot(*p(2,3),BLUE,5)+text(390,217,'v',24,BLUE)
    b += line(*p(2,3),*p(.08,.08),GOLD,1.8,'5 5',True)
    b += text(379,336,'0v = 0',22,GOLD)
    b += rule(530)
    b += text(400,588,'L = { tv : t ∈ R } is closed under every linear combination.',22,GREEN,'middle')
    b += text(400,642,'The shifted dashed line misses zero.',23,BLUE,'middle')
    save('10-subspace-line.svg','A line through zero and a shifted line','The solid line y=x/2 through zero is a subspace. The dashed line y=x/2+2 is not: scalar multiplication by zero takes its vectors to the missing origin. These line equations are illustrative choices for the board argument.',b,685)


def subspace_families():
    b = heading('THE COMPLETE FAMILIES OF SUBSPACES')
    b += text(205,100,'Inside R²',31,GREEN,'middle')+text(595,100,'Inside R³',31,BLUE,'middle')
    b += line(400,125,400,655,MUTED,.7)
    for col, labels in [(0,['Zero only','Line through zero','All of R²']),(1,['Zero only','Line through zero','Plane through zero','All of R³'])]:
        x = 65+390*col
        color=GREEN if col==0 else BLUE
        for dim,label in enumerate(labels):
            y=170+135*dim
            if dim==0:
                b+=dot(x+35,y,color,5)
            elif dim==1:
                b+=line(x,y+23,x+70,y-23,color,2.2)+dot(x+35,y,color,4)
            elif dim==2:
                b+=f'<polygon points="{x},{y+17} {x+46},{y+34} {x+85},{y-17} {x+39},{y-34}" fill="#e1eadb" stroke="{color}"/>'+dot(x+42,y,color,4)
            else:
                pts=[(x+5,y-20),(x+54,y-20),(x+54,y+29),(x+5,y+29),(x+25,y-40),(x+74,y-40),(x+74,y+9),(x+25,y+9)]
                for i,j in [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]:
                    b+=line(*pts[i],*pts[j],color,1.4)
            b+=text(x+105,y-4,label,22,color)
            b+=text(x+105,y+30,f'Dimension {dim}',16,MUTED)
    b += text(400,746,'Every line and plane listed must contain the zero vector.',21,MUTED,'middle')
    save('11-subspace-families.svg','Subspaces of R squared and R cubed','R squared has the zero subspace, lines through zero, and the entire plane. R cubed also has planes through zero, as well as zero, lines, and the whole three-dimensional space. Schematic icons indicate dimensions zero through three.',b,790)


def column_space():
    b = heading('THE COLUMN SPACE CONTAINS ALL COMBINATIONS')
    b += text(124,100,'A',29,GREEN,'middle')+matrix(70,130,[[1,3],[2,3],[4,1]],cell=48,size=29,color=GREEN)
    b += text(300,160,'a₁ = (1, 2, 4)ᵀ',29,GREEN)
    b += text(300,220,'a₂ = (3, 3, 1)ᵀ',29,BLUE)+rule(300)
    for x,values,color in [(115,[[1],[2],[4]],GREEN),(335,[[3],[3],[1]],BLUE),(590,[[4],[5],[5]],GOLD)]:
        b+=matrix(x,350,values,cell=55,size=30,color=color)
    b+=text(255,421,'+',33)+text(485,421,'=',33)
    b+=text(145,530,'a₁',24,GREEN,'middle')+text(365,530,'a₂',24,BLUE,'middle')+text(620,530,'a₁ + a₂',24,GOLD,'middle')
    b+=rule(574)
    b+=text(400,640,'C(A) = { ca₁ + da₂ : c, d ∈ R }',30,GREEN,'middle')
    b+=text(400,699,'Two columns alone are not a subspace. Include all combinations.',19,MUTED,'middle')
    save('12-column-space.svg','Columns generate the column space','A=[1,3;2,3;4,1] has columns a1=[1;2;4] and a2=[3;3;1]. Their sum is [4;5;5]. All real combinations c a1+d a2, rather than just these three examples, form C(A).',b,745)


def column_plane():
    b = heading('TWO NONPARALLEL COLUMNS SPAN A PLANE IN R³')
    def p(c,d):return 345+70*c+135*d,345-120*c+25*d
    corners=[p(-.8,-1.4),p(1.5,-1.4),p(1.5,1.6),p(-.8,1.6)]
    points=' '.join(f'{x},{y}' for x,y in corners)
    b+=f'<polygon points="{points}" fill="#e1eadb" stroke="#b7c7ab" stroke-width="1.4"/>'
    for c in [-.5,0,.5,1]:b+=line(*p(c,-1.4),*p(c,1.6),'#c5d2bb',1)
    for q in [-1,-.5,0,.5,1,1.5]:b+=line(*p(-.8,q),*p(1.5,q),'#c5d2bb',1)
    b+=line(*p(0,0),*p(1,0),GREEN,3.5,arrow=True)
    b+=line(*p(0,0),*p(0,1),BLUE,3.5,arrow=True)
    b+=line(*p(1,0),*p(1,1),BLUE,1.7,'5 4')+line(*p(0,1),*p(1,1),GREEN,1.7,'5 4')
    b+=line(*p(0,0),*p(1,1),GOLD,3,arrow=True)
    b+=dot(*p(0,0),INK,5)+text(316,375,'0',23,INK)
    b+=text(364,190,'a₁ = (1, 2, 4)',22,GREEN)
    b+=text(510,397,'a₂ = (3, 3, 1)',22,BLUE)
    b+=text(575,249,'a₁ + a₂',22,GOLD)
    b+=text(138,455,'C(A)',29,GREEN)
    b+=rule(510)
    b+=text(400,568,'−10x + 11y − 3z = 0',31,GREEN,'middle')
    b+=text(400,623,'Three components per vector; two independent directions.',22,BLUE,'middle')
    b+=text(400,673,'Schematic projection. The plane extends beyond the shaded patch.',18,MUTED,'middle')
    save('13-column-plane.svg','The column space is a plane through zero','A schematic linear projection of the plane spanned by (1,2,4) and (3,3,1). The sum (4,5,5) lies on the same plane. The exact plane equation is -10x+11y-3z=0. The finite shaded patch represents the infinite plane.',b,715)


DRAWINGS = [permuted_lu, permutation_review, rectangle_transpose, symmetry,
            symmetric_product, transpose_proof, plane_vectors, ambient_space,
            quadrant, subspace_line, subspace_families, column_space, column_plane]


if __name__ == '__main__':
    for draw in DRAWINGS:
        draw()
    print(f'Redrew {len(DRAWINGS)} Lecture 5 figures in', d.OUT)
