#!/usr/bin/env python3
"""Recreate Lecture 6's column-space, nullspace, and geometric arguments."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1] / 'book/lecture-6/figures'
d.OUT.mkdir(parents=True, exist_ok=True)
text, matrix, line, dot, save = d.text, d.matrix, d.line, d.dot, d.save
GREEN, GOLD, BLUE, INK, MUTED = d.GREEN, d.GOLD, d.BLUE, d.INK, d.MUTED


def heading(value):
    return text(35, 40, value, 13, MUTED, cls='small')


def rule(y):
    return line(35, y, 765, y, MUTED, .7)


def projection(x, y, z):
    return 350+85*x+45*y, 320+25*x-40*y-105*z


def plane_patch():
    pts = [projection(x,y,0) for x,y in [(-1.35,-1),(1.35,-1),(1.35,1),(-1.35,1)]]
    b = '<polygon points="'+' '.join(f'{x},{y}' for x,y in pts)+'" fill="#e1eadb" stroke="#b8c9ad" stroke-width="1.4"/>'
    for x in [-1,-.5,0,.5,1]:
        b += line(*projection(x,-1,0),*projection(x,1,0),'#c8d4bf',.9)
    for y in [-.5,0,.5]:
        b += line(*projection(-1.35,y,0),*projection(1.35,y,0),'#c8d4bf',.9)
    return b


def subspace_geometry():
    b = heading('A PLANE AND A LINE THROUGH ZERO IN R³')
    b += plane_patch()
    b += line(*projection(0,0,-1.7),*projection(0,0,2),BLUE,2.2)
    b += line(*projection(0,0,0),*projection(1,.5,0),GREEN,3,arrow=True)
    b += line(*projection(0,0,0),*projection(-.75,.75,0),GREEN,3,arrow=True)
    b += dot(*projection(0,0,0),INK,5)+text(365,344,'0',23,INK)
    b += text(180,390,'P',30,GREEN)+text(367,111,'L',30,BLUE)
    b += text(540,274,'P is a plane',24,GREEN)
    b += text(540,321,'L is a line',24,BLUE)
    b += rule(545)
    b += text(400,603,'v, w in a subspace ⇒ cv + dw stays inside.',26,GREEN,'middle')
    b += text(400,660,'Schematic projection; both sets extend indefinitely.',20,MUTED,'middle')
    save('01-subspace-geometry.svg','Subspaces through the origin','A plane P and a line L in R cubed pass through the zero vector. The line is not contained in the plane. Each separately is closed under all linear combinations. A finite shaded patch represents an infinite plane.',b,705)


def union_counterexample():
    b = heading('A UNION NEED NOT CONTAIN SUMS FROM DIFFERENT SUBSPACES')
    b += plane_patch()
    b += line(*projection(0,0,-1.2),*projection(0,0,2),BLUE,1.5)
    o,v,w,s = projection(0,0,0),projection(1,0,0),projection(0,0,1),projection(1,0,1)
    b += line(*o,*v,GREEN,3,arrow=True)+line(*o,*w,BLUE,3,arrow=True)
    b += line(*v,*s,BLUE,1.6,'5 4')+line(*w,*s,GREEN,1.6,'5 4')
    b += line(*o,*s,GOLD,3,arrow=True)
    b += text(475,365,'v = (1, 0, 0)',23,GREEN)
    b += text(177,185,'w = (0, 0, 1)',23,BLUE)
    b += text(455,225,'v + w = (1, 0, 1)',23,GOLD)
    b += text(158,370,'P: z = 0',21,GREEN)+text(369,110,'L: vertical axis',21,BLUE)
    b += dot(*o,INK,5)+text(364,345,'0',21,INK)+rule(515)
    b += text(400,574,'v + w lies in neither P nor L.',28,GOLD,'middle')
    b += text(400,632,'P ∪ L fails closure under addition.',27,GREEN,'middle')
    b += text(400,685,'Coordinates make the lecture’s geometric counterexample explicit.',18,MUTED,'middle')
    save('02-union-counterexample.svg','Failure of closure in the union','For P the plane z=0 and L the vertical axis, v=(1,0,0) lies in P and w=(0,0,1) lies in L. Their sum (1,0,1) is in neither. The plane is a finite schematic patch of an infinite set.',b,730)


def intersection():
    b = heading('INTERSECTIONS PRESERVE BOTH REQUIREMENTS')
    b += text(400,110,'v, w ∈ S ∩ T',33,GREEN,'middle')
    for x,label,color in [(220,'S',GREEN),(585,'T',BLUE)]:
        b += f'<rect x="{x-145}" y="165" width="290" height="210" rx="4" fill="#eef1e7"/>'
        b += text(x,213,label,30,color,'middle')
        b += text(x,273,'v, w are inside',23,color,'middle')
        b += text(x,335,'cv + dw is inside',23,color,'middle')
    b += line(220,395,330,452,GREEN,1.6,arrow=True)+line(585,395,475,452,BLUE,1.6,arrow=True)
    b += text(400,500,'cv + dw ∈ S ∩ T',32,GOLD,'middle')+rule(546)
    b += text(400,601,'Zero belongs to both, so the intersection is nonempty.',22,MUTED,'middle')
    b += text(400,657,'In the pictured plane–line example: P ∩ L = {0}.',23,GREEN,'middle')
    save('03-intersection.svg','Intersection of two subspaces is a subspace','If v and w belong to both S and T, every linear combination belongs to S by its closure and belongs to T by its closure. Zero is in both. Thus their intersection is a subspace; for the pictured transverse line and plane it is just zero.',b,705)


def matrix_columns():
    b = heading('FOUR ENTRIES IN EVERY COLUMN: C(A) IS INSIDE R⁴')
    b += text(150,108,'A: 4 × 3',29,GREEN,'middle')
    b += matrix(60,145,[[1,1,2],[2,1,3],[3,1,4],[4,1,5]],cell=55,size=29,color=GREEN)
    for x,label,values,color in [(375,'a₁',[[1],[2],[3],[4]],GREEN),(520,'a₂',[[1],[1],[1],[1]],BLUE),(665,'a₃',[[2],[3],[4],[5]],GOLD)]:
        b += text(x+28,108,label,27,color,'middle')
        b += matrix(x,145,values,cell=48,size=29,color=color)
    b += rule(375)
    b += text(400,440,'C(A) = all combinations of a₁, a₂, a₃',29,GREEN,'middle')
    b += text(400,506,'C(A) = { x₁a₁ + x₂a₂ + x₃a₃ }',29,BLUE,'middle')
    b += text(400,572,'Three isolated vectors are not the whole subspace.',22,MUTED,'middle')
    save('04-matrix-columns.svg','The lecture four-by-three matrix and its columns','A=[1,1,2;2,1,3;3,1,4;4,1,5] has columns a1=(1,2,3,4), a2=(1,1,1,1), a3=(2,3,4,5). Their real linear combinations form C(A), a subspace of R to the fourth.',b,615)


def reachable_outputs():
    b = heading('WHICH FOUR-COMPONENT RIGHT-HAND SIDES CAN BE PRODUCED?')
    b += text(130,110,'Input x ∈ R³',27,GREEN,'middle')
    b += matrix(95,155,[['x₁'],['x₂'],['x₃']],cell=55,size=30,color=GREEN)
    b += f'<rect x="330" y="187" width="115" height="80" rx="5" fill="#eef1e7"/>'+text(387,240,'A',37,INK,'middle')
    b += line(210,225,305,225,GREEN,1.8,arrow=True)+line(470,225,565,225,BLUE,1.8,arrow=True)
    b += text(650,110,'Output b ∈ R⁴',27,BLUE,'middle')
    b += matrix(615,135,[['b₁'],['b₂'],['b₃'],['b₄']],cell=55,size=30,color=BLUE)+rule(365)
    b += text(400,432,'Ax = x₁a₁ + x₂a₂ + x₃a₃',31,GREEN,'middle')
    b += text(400,500,'Four equations; three unknowns.',28,INK,'middle')
    b += text(400,565,'Every attainable b is in the column space.',25,GOLD,'middle')
    save('05-reachable-right-hand-sides.svg','Inputs and attainable right-hand sides','A maps a three-component x to a four-component b. The input supplies the weights on the three columns. The system has four equations and three unknowns; its attainable right-hand sides form C(A).',b,610)


def easy_solutions():
    b = heading('CHOOSE AN INPUT; ITS OUTPUT IS AUTOMATICALLY SOLVABLE')
    b += text(200,105,'Input x',28,GREEN,'middle')+text(605,105,'Output Ax',28,BLUE,'middle')
    for y,xvalue,bvalue,label in [(180,'(0, 0, 0)ᵀ','(0, 0, 0, 0)ᵀ','zero'),(335,'(1, 0, 0)ᵀ','(1, 2, 3, 4)ᵀ','a₁'),(490,'(0, 1, 0)ᵀ','(1, 1, 1, 1)ᵀ','a₂')]:
        b += text(200,y,xvalue,28,GREEN,'middle')
        b += line(345,y-9,448,y-9,MUTED,1.8,arrow=True)
        b += text(605,y,bvalue,27,BLUE,'middle')+text(605,y+44,label,22,GOLD,'middle')
    b += rule(585)
    b += text(400,648,'A standard basis vector selects the corresponding column.',22,MUTED,'middle')
    save('06-easy-solutions.svg','Three guaranteed solvable right-hand sides','The zero input gives zero output. Input (1,0,0) selects the first column (1,2,3,4), and input (0,1,0) selects the second column (1,1,1,1).',b,695)


def solvability_criterion():
    b = heading('THE COLUMN SPACE IS THE SET OF ALL POSSIBLE OUTPUTS')
    b += text(400,113,'Ax = b is solvable ⇔ b ∈ C(A)',34,GREEN,'middle')
    b += text(210,260,'b =',33,BLUE)+matrix(325,168,[['s + t'],['2s + t'],['3s + t'],['4s + t']],cell=160,size=29,color=BLUE)
    b += text(585,248,'s, t ∈ R',26,GOLD)+rule(395)
    b += text(400,456,'b₁ − 2b₂ + b₃ = 0',30,GREEN,'middle')
    b += text(400,516,'b₂ − 2b₃ + b₄ = 0',30,GREEN,'middle')
    b += text(400,579,'Consecutive differences must be equal.',24,GOLD,'middle')
    b += text(400,634,'The explicit test is an editorial expansion for this A.',19,MUTED,'middle')
    save('07-column-space-criterion.svg','Solvability and the equal-difference test','Ax=b is solvable exactly when b lies in C(A). For this A, b=(s+t,2s+t,3s+t,4s+t). Equivalently b1-2b2+b3=0 and b2-2b3+b4=0. The explicit test expands the lecture criterion.',b,680)


def column_dependence():
    b = heading('THE THIRD COLUMN ADDS NO NEW DIRECTION')
    for x,label,values,color in [(85,'a₁',[[1],[2],[3],[4]],GREEN),(345,'a₂',[[1],[1],[1],[1]],BLUE),(620,'a₃',[[2],[3],[4],[5]],GOLD)]:
        b += text(x+28,110,label,29,color,'middle')
        b += matrix(x,145,values,cell=55,size=31,color=color)
    b += text(240,240,'+',35)+text(510,240,'=',35)+rule(390)
    b += text(400,455,'a₃ = a₁ + a₂',36,GOLD,'middle')
    b += text(400,523,'span(a₁, a₂, a₃) = span(a₁, a₂)',29,GREEN,'middle')
    b += text(400,587,'Two independent directions in R⁴.',27,BLUE,'middle')
    b += text(400,646,'Three columns; four components per column; dimension 2.',20,MUTED,'middle')
    save('08-column-dependence.svg','Dependence among the three columns','The first column (1,2,3,4) plus the second column (1,1,1,1) equals the third (2,3,4,5). Removing the third column preserves the column space. The first two columns are independent and span a two-dimensional subspace of R to the fourth.',b,690)


def input_output_spaces():
    b = heading('NULLSPACE VECTORS ARE INPUTS; COLUMN-SPACE VECTORS ARE OUTPUTS')
    for x,label,space,color in [(225,'Input x','R³',GREEN),(590,'Output Ax','R⁴',BLUE)]:
        b += f'<rect x="{x-145}" y="100" width="290" height="310" rx="5" fill="#eef1e7"/>'
        b += text(x,155,label,29,color,'middle')
        b += text(x,210,space,34,color,'middle')
    b += text(225,282,'N(A): Ax = 0',27,GREEN,'middle')
    b += text(225,343,'A line through zero',23,GREEN,'middle')
    b += text(590,282,'C(A): all Ax',27,BLUE,'middle')
    b += text(590,343,'Dimension 2',25,BLUE,'middle')
    b += line(380,245,430,245,INK,1.8,arrow=True)+text(404,226,'A',23,INK,'middle')
    b += rule(460)
    b += text(400,523,'For m × n A: N(A) ⊆ Rⁿ and C(A) ⊆ Rᵐ',29,GOLD,'middle')
    b += text(400,590,'n columns determine the input size; m rows determine the output size.',18,MUTED,'middle')
    save('09-input-output-spaces.svg','Ambient spaces for the nullspace and column space','For the lecture four-by-three A, the nullspace is a line of three-component inputs in R cubed, while the column space is a two-dimensional space of four-component outputs in R to the fourth. In general N(A) is a subspace of R to the n and C(A) is a subspace of R to the m.',b,640)


def nullspace_line():
    b = heading('ALL ZERO-PRODUCING INPUTS LIE ON ONE LINE')
    b += matrix(50,100,[[1,1,2],[2,1,3],[3,1,4],[4,1,5]],cell=43,size=27,color=GREEN)
    b += matrix(275,120,[[1],[1],['−1']],cell=48,size=29,color=BLUE)
    b += text(390,199,'=',33)+matrix(460,100,[[0],[0],[0],[0]],cell=48,size=29,color=GOLD)
    b += text(640,160,'a₁ + a₂ − a₃',24,GREEN,'middle')+text(640,213,'= 0',27,GREEN,'middle')+rule(325)
    b += line(120,530,415,378,BLUE,2)
    b += line(250,463,355,409,BLUE,3.5,arrow=True)
    b += dot(250,463,INK,5)+text(235,492,'0',22,INK)
    b += text(375,393,'(1, 1, −1)',23,BLUE)
    b += text(565,459,'N(A) is a line',28,GREEN,'middle')
    b += text(400,595,'N(A) = { c(1, 1, −1)ᵀ : c ∈ R }',31,GREEN,'middle')
    b += text(400,651,'The line passes through the origin in R³.',22,MUTED,'middle')
    save('10-nullspace-line.svg','The complete nullspace line','A times (1,1,-1) is the four-component zero vector. The nullspace is every multiple c(1,1,-1), a line through the origin in R cubed. The line is a schematic projection rather than a coordinate-axis drawing.',b,695)


def nullspace_proof():
    b = heading('LINEARITY KEEPS THE RIGHT-HAND SIDE AT ZERO')
    b += text(400,112,'Av = 0     and     Aw = 0',31,GREEN,'middle')
    b += rule(161)
    b += text(400,225,'Addition',21,MUTED,'middle')
    b += text(400,288,'A(v + w) = Av + Aw = 0',33,BLUE,'middle')
    b += text(400,380,'Scalar multiplication',21,MUTED,'middle')
    b += text(400,443,'A(cv) = cAv = 0',33,GREEN,'middle')
    b += rule(495)
    b += text(400,560,'A(cv + dw) = 0 for all real c, d',31,GOLD,'middle')
    b += text(400,621,'Together with A0 = 0, this proves N(A) is a subspace.',21,MUTED,'middle')
    save('11-nullspace-proof.svg','Nullspace closure proof','If Av=0 and Aw=0, then A(v+w)=Av+Aw=0 and A(cv)=cAv=0. More generally every linear combination remains a solution. Zero is a solution too, so N(A) is a subspace.',b,665)


def shifted_solutions():
    b = heading('A NONZERO RIGHT-HAND SIDE SHIFTS THE SOLUTION LINE')
    b += text(400,108,'Ax = (1, 2, 3, 4)ᵀ',32,GREEN,'middle')
    b += text(400,168,'x = (1, 0, 0)ᵀ + c(1, 1, −1)ᵀ',30,GOLD,'middle')
    # The affine projection uses equal direction vectors for both parallel lines.
    def p(x,y,z): return 315+135*x-45*y,440-45*y+55*z
    def pt(origin,c):return p(origin[0]+c,origin[1]+c,origin[2]-c)
    b += line(*pt((0,0,0),-1.3),*pt((0,0,0),1.6),BLUE,2.5)
    b += line(*pt((1,0,0),-1.3),*pt((1,0,0),1.6),GOLD,2.5)
    zero=p(0,0,0);xp=p(1,0,0);second=p(0,-1,1)
    b += dot(*zero,BLUE,5)+text(zero[0]-25,zero[1]+31,'0',23,BLUE)
    b += dot(*xp,GOLD,5)+text(xp[0]+15,xp[1]+30,'(1, 0, 0)',22,GOLD)
    b += dot(*second,GOLD,5)+text(second[0]+18,second[1]+20,'(0, −1, 1)',22,GOLD)
    b += line(*zero,*xp,MUTED,1.5,'5 4',True)
    b += text(166,537,'N(A)',26,BLUE)+text(572,255,'xₚ + N(A)',26,GOLD)
    b += rule(623)
    b += text(400,680,'Parallel lines; only the nullspace line contains zero.',24,GREEN,'middle')
    b += text(400,732,'Schematic affine projection of the two lines in R³.',19,MUTED,'middle')
    save('12-shifted-solutions.svg','Particular solution plus the nullspace','The nullspace line c(1,1,-1) passes through zero. The solution line for b=(1,2,3,4) is (1,0,0)+c(1,1,-1), parallel to it and containing (1,0,0) and (0,-1,1). It does not contain zero. The full parameterization expands the lecture examples.',b,775)


def two_constructions():
    b = heading('TWO WAYS TO DESCRIBE A SUBSPACE')
    for x,label,sub,formula,dim,color in [
        (215,'Column space','Start with columns','C(A) = { Ax : x ∈ R³ }','Dimension 2 inside R⁴',GREEN),
        (595,'Nullspace','Start with equations','N(A) = { x : Ax = 0 }','Dimension 1 inside R³',BLUE),
    ]:
        b += f'<rect x="{x-172}" y="108" width="344" height="350" rx="5" fill="#eef1e7"/>'
        b += text(x,166,label,30,color,'middle')
        b += text(x,228,sub,22,MUTED,'middle')
        b += text(x,300,formula,24,color,'middle')
        b += text(x,386,dim,23,color,'middle')
    b += text(400,531,'Which b are possible?  Look at C(A).',28,GREEN,'middle')
    b += text(400,597,'How can solutions vary?  Add vectors in N(A).',27,BLUE,'middle')
    b += text(400,665,'Next: find nullspace vectors systematically by elimination.',21,MUTED,'middle')
    save('13-two-constructions.svg','Column space and nullspace constructions','Column space starts with columns and takes all their linear combinations; nullspace starts with homogeneous equations and takes all solutions. For this A, C(A) has dimension two inside R to the fourth and N(A) has dimension one inside R cubed.',b,710)


DRAWINGS = [subspace_geometry, union_counterexample, intersection, matrix_columns,
            reachable_outputs, easy_solutions, solvability_criterion, column_dependence,
            input_output_spaces, nullspace_line, nullspace_proof, shifted_solutions,
            two_constructions]


if __name__ == '__main__':
    for draw in DRAWINGS:
        draw()
    print(f'Redrew {len(DRAWINGS)} Lecture 6 figures in', d.OUT)
