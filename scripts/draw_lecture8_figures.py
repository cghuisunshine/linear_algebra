#!/usr/bin/env python3
"""Recreate Lecture 8's augmented systems, solution families, and rank cases."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-8/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED


def heading(s):return text(35,40,s,13,MUTED,cls='small')


def rule(y):return line(35,y,765,y,MUTED,.7)


def augmented(x,y,coefficients,rhs,cell=48,rhs_width=280):
    h=len(coefficients)*41+6
    sep=x+len(coefficients[0])*cell+17
    end=sep+rhs_width
    b=f'<path d="M{x+9} {y}h-9v{h}h9 M{end-9} {y}h9v{h}h-9" fill="none" stroke="{GREEN}" stroke-width="1.8"/>'
    b+=line(sep,y+4,sep,y+h-4,MUTED,1.2)
    for i,row in enumerate(coefficients):
        for j,value in enumerate(row):b+=text(x+7+cell*(j+.5),y+32+i*41,str(value),28,GREEN,'middle')
        b+=text(sep+rhs_width/2,y+32+i*41,str(rhs[i]),26,BLUE,'middle')
    return b


def consistency():
    b=heading('ROW 3 = ROW 1 + ROW 2 REQUIRES b₃ = b₁ + b₂')
    b+=matrix(85,105,[[1,2,2,2],[2,4,6,8],[3,6,8,10]],cell=48,size=29,color=GREEN)
    b+=text(515,135,'Same relation on both sides',24,BLUE,'middle')
    b+=text(515,205,'b₃ − b₂ − b₁ = 0',30,GOLD,'middle')+rule(306)
    b+=text(205,371,'Consistent',27,GREEN,'middle')+text(600,371,'Inconsistent',27,GOLD,'middle')
    b+=matrix(170,402,[[1],[5],[6]],cell=55,size=30,color=GREEN)
    b+=matrix(565,402,[[1],[5],[17]],cell=55,size=30,color=GOLD)
    b+=text(205,589,'6 = 1 + 5',28,GREEN,'middle')+text(600,589,'17 ≠ 1 + 5',28,GOLD,'middle')
    save('01-consistency.svg','Consistency from a row dependence','The third row of A is row 1 plus row 2. Thus the right-hand side must satisfy b3=b1+b2. The vector (1,5,6) passes this condition; (1,5,17) fails.',b,640)


def augmented_elimination():
    b=heading('APPLY EVERY ROW OPERATION TO THE RIGHT-HAND SIDE')
    b+=text(400,105,'After clearing column 1',25,GREEN,'middle')
    b+=augmented(125,140,[[1,2,2,2],[0,0,2,4],[0,0,2,4]],['b₁','b₂ − 2b₁','b₃ − 3b₁'])
    b+=text(400,343,'R₃ ← R₃ − R₂',28,GOLD,'middle')
    b+=augmented(125,390,[[1,2,2,2],[0,0,2,4],[0,0,0,0]],['b₁','b₂ − 2b₁','b₃ − b₂ − b₁'])
    b+=text(400,606,'The last equation is 0 = b₃ − b₂ − b₁.',28,BLUE,'middle')
    save('02-augmented-elimination.svg','Augmented elimination and its zero row','After subtracting 2 row 1 from row 2 and 3 row 1 from row 3, the right-hand sides are b1,b2-2b1,b3-3b1. Subtracting the new row 2 from row 3 gives the zero coefficient row and right side b3-b2-b1.',b,655)


def consistency_criteria():
    b=heading('COLUMN SPACE AND ROW DEPENDENCIES TEST THE SAME CONDITION')
    b+=text(400,111,'Ax = b is solvable ⇔ b ∈ C(A)',33,GREEN,'middle')
    b+=text(400,184,'Every zero row combination must match on b.',25,BLUE,'middle')
    b+=text(400,247,'For this A: b₃ = b₁ + b₂',30,GOLD,'middle')+rule(289)
    b+=text(400,349,'For b = (1, 5, 6)ᵀ:',28,GREEN,'middle')
    b+=augmented(255,390,[[1,2,2,2],[0,0,2,4],[0,0,0,0]],[1,3,0],rhs_width=65)
    b+=text(400,598,'The last row says 0 = 0, so proceed.',26,BLUE,'middle')
    save('03-consistency-criteria.svg','Equivalent consistency tests','Solvability is equivalent to b belonging to C(A), and to every row dependence being obeyed by b. In this example b=(1,5,6) transforms to (1,3,0), so the last equation is 0=0.',b,645)


def particular_solution():
    b=heading('SET THE FREE VARIABLES x₂ AND x₄ TO ZERO')
    b+=text(245,119,'2x₃ = 3',32,GREEN,'middle')
    b+=text(245,184,'x₃ = 3/2',32,GREEN,'middle')
    b+=text(245,279,'x₁ + 2(3/2) = 1',28,BLUE,'middle')
    b+=text(245,344,'x₁ = −2',32,BLUE,'middle')
    b+=text(605,100,'xₚ',31,GOLD,'middle')+matrix(565,145,[['−2'],[0],['3/2'],[0]],cell=65,size=31,color=GOLD)
    b+=rule(405)
    b+=text(400,466,'xₚ = (−2, 0, 3/2, 0)ᵀ',32,GREEN,'middle')
    b+=text(400,535,'Axₚ = (1, 5, 6)ᵀ',31,BLUE,'middle')
    b+=text(400,597,'One particular solution; the remaining solutions come next.',21,MUTED,'middle')
    save('04-particular-solution.svg','Particular solution with zero free coordinates','With x2=x4=0, solve 2x3=3 and x1+2x3=1. This gives xp=(-2,0,3/2,0). Multiplying by A returns (1,5,6).',b,645)


def complete_solution_proof():
    b=heading('PARTICULAR SOLUTION + NULLSPACE = COMPLETE SOLUTION')
    b+=text(400,110,'Axₚ = b;    Axₙ = 0',31,GREEN,'middle')
    b+=text(400,196,'A(xₚ + xₙ) = b + 0 = b',33,BLUE,'middle')+rule(253)
    b+=text(400,317,'Conversely, if Ax = b:',26,MUTED,'middle')
    b+=text(400,389,'A(x − xₚ) = b − b = 0',33,GREEN,'middle')
    b+=text(400,465,'So x − xₚ ∈ N(A).',30,BLUE,'middle')+rule(517)
    b+=text(400,580,'Every solution is x = xₚ + xₙ.',33,GOLD,'middle')
    b+=text(400,641,'The converse makes completeness explicit.',21,MUTED,'middle')
    save('05-complete-solution-proof.svg','Proof of the complete solution formula','If Axp=b and Axn=0, their sum is a solution. Conversely, any solution x has A(x-xp)=0, so its difference from xp lies in the nullspace. Thus every solution is xp+xn.',b,685)


def complete_example():
    b=heading('KEEP xₚ FIXED AND VARY THE TWO NULLSPACE COEFFICIENTS')
    b+=text(60,203,'x =',32,GREEN)
    b+=matrix(155,105,[['−2'],[0],['3/2'],[0]],cell=55,size=29,color=GREEN)
    b+=text(285,203,'+ c',31,BLUE)+matrix(375,105,[['−2'],[1],[0],[0]],cell=55,size=29,color=BLUE)
    b+=text(505,203,'+ d',31,GOLD)+matrix(595,105,[[2],[0],['−2'],[1]],cell=55,size=29,color=GOLD)
    b+=rule(338)
    b+=text(400,405,'x = (−2 − 2c + 2d, c, 3/2 − 2d, d)ᵀ',28,GREEN,'middle')
    b+=text(400,475,'c = x₂ and d = x₄',29,BLUE,'middle')
    b+=text(400,544,'Every real c and d produces Ax = (1, 5, 6)ᵀ.',24,GOLD,'middle')
    b+=text(400,608,'The coefficient of xₚ is 1; it is not a free parameter.',22,MUTED,'middle')
    save('06-complete-example.svg','The complete solution for b equals 1,5,6','Every solution is (-2,0,3/2,0)+c(-2,1,0,0)+d(2,0,-2,1). In coordinates it is (-2-2c+2d,c,3/2-2d,d). Only the nullspace coefficients c and d vary freely.',b,655)


def shifted_plane():
    b=heading('A TRANSLATED NULLSPACE: AN AFFINE PLANE INSIDE R⁴')
    def p(u,v,w):return 310+88*u+49*v,465-19*u-52*v-196*w
    def patch(w,color):
        corners=[p(u,v,w) for u,v in [(-1.15,-1.15),(1.15,-1.15),(1.15,1.15),(-1.15,1.15)]]
        pts=' '.join(f'{x},{y}' for x,y in corners)
        out=f'<polygon points="{pts}" fill="{"#e1eadb" if w==0 else "#f2ead6"}" stroke="{color}" stroke-width="1.2"/>'
        for u in [-.5,0,.5]:out+=line(*p(u,-1.15,w),*p(u,1.15,w),color,.5)
        for v in [-.5,0,.5]:out+=line(*p(-1.15,v,w),*p(1.15,v,w),color,.5)
        return out
    b+=patch(0,GREEN)+patch(1,GOLD)
    b+=dot(*p(0,0,0),GREEN,5)+text(322,490,'0',23,GREEN)
    b+=dot(*p(0,0,1),GOLD,5)+text(322,294,'xₚ',24,GOLD)
    b+=line(*p(0,0,0),*p(0,0,1),BLUE,1.8,'5 4',True)
    b+=text(560,453,'N(A)',30,GREEN)
    b+=text(530,255,'xₚ + N(A)',29,GOLD)
    b+=rule(591)
    b+=text(400,651,'Two parameters; four components per vector.',25,BLUE,'middle')
    b+=text(400,713,'Finite patches symbolize infinite parallel planes.',22,MUTED,'middle')
    b+=text(400,761,'Schematic projection; the actual solution vectors are in R⁴.',19,MUTED,'middle')
    save('07-shifted-plane.svg','A shifted nullspace plane','The two-dimensional nullspace through zero is translated by xp to the affine solution plane xp+N(A). The actual vectors have four components. Finite patches schematically project infinite planes, rather than drawing four perpendicular axes.',b,805)


def rank_and_shape():
    b=heading('ONE PIVOT USES ONE ROW AND ONE COLUMN')
    b+=text(400,112,'A has m rows, n columns, and rank r.',30,GREEN,'middle')
    b+=text(400,186,'r ≤ m    and    r ≤ n',35,BLUE,'middle')
    b+=text(400,255,'r ≤ min(m, n)',35,GOLD,'middle')+rule(310)
    for x,label,count,color in [(205,'Free variables','n − r',BLUE),(590,'Zero coefficient rows','m − r',GREEN)]:
        b+=f'<rect x="{x-155}" y="354" width="310" height="160" rx="4" fill="#eef1e7"/>'
        b+=text(x,410,label,22,color,'middle')+text(x,476,count,37,color,'middle')
    b+=text(400,582,'Every row has a pivot → existence for every b.',25,GREEN,'middle')
    b+=text(400,646,'Every column has a pivot → at most one solution.',25,BLUE,'middle')
    save('08-rank-and-shape.svg','Rank and matrix shape','The number of pivots r is at most m and at most n. There are n-r free variables and m-r zero coefficient rows in echelon form. A pivot in every row guarantees existence for every b; a pivot in every column guarantees at most one solution.',b,695)


def full_column_rank():
    b=heading('FULL COLUMN RANK: r = n')
    b+=text(190,112,'R = [ I ; 0 ]',30,GREEN,'middle')
    b+=matrix(127,155,[[1,0],[0,1],[0,0],[0,0]],cell=55,size=29,color=GREEN)
    b+=text(560,175,'No free variables',29,BLUE,'middle')
    b+=text(560,249,'N(A) = {0}',33,GOLD,'middle')
    b+=text(560,323,'x = xₚ, if it exists',28,GREEN,'middle')+rule(407)
    b+=text(400,471,'A consistent system has a unique solution.',29,GREEN,'middle')
    b+=text(400,541,'If m > n, some b are inconsistent.',27,BLUE,'middle')
    b+=text(400,607,'Strictly tall full column rank: zero or one solution.',23,GOLD,'middle')
    save('09-full-column-rank.svg','Full column rank and conditional uniqueness','When r=n, the reduced matrix consists of an identity over zero rows, and the nullspace contains only zero. The complete solution, if it exists, is xp alone. For a strictly tall matrix some right-hand sides are inconsistent, giving zero or one solution.',b,655)


def tall_example():
    b=heading('A TALL MATRIX: TWO INDEPENDENT COLUMNS IN R⁴')
    b+=text(180,108,'T',31,GREEN,'middle')+matrix(120,145,[[1,3],[2,1],[6,1],[5,1]],cell=55,size=30,color=GREEN)
    b+=text(580,108,'R for T',27,BLUE,'middle')
    b+=matrix(525,145,[[1,0],[0,1],[0,0],[0,0]],cell=55,size=30,color=BLUE)+rule(372)
    b+=text(400,433,'T(1, 1)ᵀ = (4, 3, 7, 6)ᵀ',31,GREEN,'middle')
    b+=text(400,497,'This right-hand side has exactly one solution.',25,BLUE,'middle')
    b+=text(400,562,'Other right-hand sides lie outside C(T).',25,GOLD,'middle')
    b+=text(400,625,'rank(T) = 2 = number of columns',27,GREEN,'middle')
    save('10-tall-example.svg','The full-column-rank example','T=[1,3;2,1;6,1;5,1] has reduced form [1,0;0,1;0,0;0,0]. Its two columns add to (4,3,7,6), whose unique input is (1,1). Other outputs in R to the fourth can be unattainable.',b,675)


def full_row_rank():
    b=heading('FULL ROW RANK: r = m < n')
    b+=text(175,107,'W = Tᵀ',30,GREEN,'middle')
    b+=matrix(60,148,[[1,2,6,5],[3,1,1,1]],cell=53,size=29,color=GREEN)
    b+=text(590,107,'R for W',27,BLUE,'middle')
    b+=matrix(445,148,[[1,0,'−4/5','−3/5'],[0,1,'17/5','14/5']],cell=72,size=25,color=BLUE)
    b+=rule(309)
    b+=text(400,373,'No zero rows → every b is attainable.',29,GREEN,'middle')
    b+=text(400,440,'n − m = 4 − 2 = 2 free variables',29,BLUE,'middle')
    b+=text(400,508,'Infinitely many solutions for every b.',29,GOLD,'middle')
    b+=text(400,579,'The fractions complete the lecture’s unspecified block F.',20,MUTED,'middle')
    b+=text(400,632,'For general matrices, pivot and free columns can be interspersed.',19,MUTED,'middle')
    save('11-full-row-rank.svg','The full-row-rank transpose example','W=[1,2,6,5;3,1,1,1] has rank two, equal to its row count. Its reduced form is [1,0,-4/5,-3/5;0,1,17/5,14/5]. With no zero rows every b is attainable, and two free variables give infinitely many solutions. The fractions expand the board’s block F.',b,680)


def square_invertible():
    b=heading('SQUARE FULL RANK: r = m = n')
    b+=text(190,107,'S',31,GREEN,'middle')+matrix(125,150,[[1,2],[3,1]],cell=60,size=32,color=GREEN)
    b+=text(595,107,'S⁻¹',31,BLUE,'middle')+matrix(490,150,[['−1/5','2/5'],['3/5','−1/5']],cell=95,size=28,color=BLUE)
    b+=rule(311)
    b+=text(400,375,'S reduces to I.',32,GREEN,'middle')
    b+=text(400,444,'SS⁻¹ = S⁻¹S = I',33,BLUE,'middle')
    b+=text(400,513,'Every b has exactly one solution: x = S⁻¹b.',27,GOLD,'middle')
    b+=text(400,578,'N(S) = {0}',30,GREEN,'middle')
    b+=text(400,634,'The explicit inverse is an editorial verification.',20,MUTED,'middle')
    save('12-square-invertible.svg','The square full-rank example','S=[1,2;3,1] reduces to I. Its inverse is [-1/5,2/5;3/5,-1/5], verified by both products giving identity. There is exactly one solution x=S inverse b for every b, and the nullspace is zero.',b,680)


def four_rank_cases():
    b=heading('THE CORRECTED FOUR-CASE CLASSIFICATION')
    cases=[
        (215,110,'r = m = n','Square, invertible','Every b','Exactly one solution',GREEN),
        (595,110,'r = n < m','Strictly tall, full column rank','Only b in C(A)','Zero or one solution',BLUE),
        (215,390,'r = m < n','Strictly wide, full row rank','Every b','Infinitely many solutions',GOLD),
        (595,390,'r < m and r < n','Rank deficient','Only b in C(A)','Zero or infinitely many',GREEN),
    ]
    for x,y,condition,label,exist,count,color in cases:
        b+=f'<rect x="{x-171}" y="{y}" width="342" height="238" rx="5" fill="#eef1e7"/>'
        b+=text(x,y+46,condition,29,color,'middle')
        b+=text(x,y+91,label,18,MUTED,'middle')
        b+=text(x,y+147,exist,23,color,'middle')
        b+=text(x,y+201,count,24,color,'middle')
    b+=text(400,698,'Existence: pivot rows. Uniqueness: pivot columns.',25,GREEN,'middle')
    b+=text(400,754,'A consistent system has n − r free parameters.',25,BLUE,'middle')
    save('13-four-rank-cases.svg','The four rank cases and solution counts','If r=m=n, every b has one solution. If r=n<m, a given b has zero or one solution. If r=m<n, every b has infinitely many solutions. If r<m and r<n, a given b has zero or infinitely many solutions. The cases use the corrected final-board labels.',b,800)


DRAWINGS=[consistency,augmented_elimination,consistency_criteria,particular_solution,
          complete_solution_proof,complete_example,shifted_plane,rank_and_shape,
          full_column_rank,tall_example,full_row_rank,square_invertible,four_rank_cases]


if __name__=='__main__':
    for draw in DRAWINGS:draw()
    print(f'Redrew {len(DRAWINGS)} Lecture 8 figures in',d.OUT)
