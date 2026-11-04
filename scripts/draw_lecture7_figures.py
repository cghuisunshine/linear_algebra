#!/usr/bin/env python3
"""Recreate Lecture 7's elimination steps and special-solution calculations."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1]/'book/lecture-7/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,save = d.text,d.matrix,d.line,d.save
GREEN,GOLD,BLUE,INK,MUTED = d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED


def heading(s):
    return text(35,40,s,13,MUTED,cls='small')


def rule(y):
    return line(35,y,765,y,MUTED,.7)


def original_matrix():
    b=heading('A RECTANGULAR SYSTEM WITH COLUMN AND ROW DEPENDENCIES')
    b+=text(400,108,'A: 3 rows, 4 columns',29,GREEN,'middle')
    b+=matrix(282,145,[[1,2,2,2],[2,4,6,8],[3,6,8,10]],cell=55,size=31,color=GREEN)
    b+=rule(325)
    b+=text(400,390,'Column 2 = 2 × column 1',29,BLUE,'middle')
    b+=text(400,455,'Row 3 = row 1 + row 2',29,GOLD,'middle')
    b+=text(400,523,'Elimination preserves the solutions of Ax = 0.',25,GREEN,'middle')
    b+=text(400,579,'The nullspace stays the same; the column space may change.',20,MUTED,'middle')
    save('01-original-matrix.svg','The first lecture matrix','A=[1,2,2,2;2,4,6,8;3,6,8,10]. Column 2 is twice column 1; row 3 is row 1 plus row 2. Row operations preserve the nullspace but may change the column space.',b,625)


def echelon_steps():
    b=heading('CLEAR COLUMN 1; SKIP COLUMN 2; USE THE PIVOT IN COLUMN 3')
    b+=text(185,106,'After clearing column 1',23,GREEN,'middle')
    b+=matrix(75,145,[[1,2,2,2],[0,0,2,4],[0,0,2,4]],cell=48,size=28,color=GREEN)
    b+=line(340,208,440,208,MUTED,1.8,arrow=True)
    b+=text(390,178,'R₃ − R₂',19,MUTED,'middle')
    b+=text(610,106,'Echelon form U',25,BLUE,'middle')
    b+=matrix(505,145,[[1,2,2,2],[0,0,2,4],[0,0,0,0]],cell=48,size=28,color=BLUE)
    b+=rule(340)
    b+=text(400,407,'R₂ ← R₂ − 2R₁;   R₃ ← R₃ − 3R₁',27,GREEN,'middle')
    b+=text(400,472,'Column 2 has no available nonzero pivot.',25,GOLD,'middle')
    b+=text(400,537,'The pivots form a staircase in columns 1 and 3.',24,BLUE,'middle')
    save('02-echelon-steps.svg','Elimination to echelon form','After clearing column 1, the lower rows are both (0,0,2,4). Column 2 cannot provide a pivot. Subtracting row 2 from row 3 produces U=[1,2,2,2;0,0,2,4;0,0,0,0].',b,585)


def pivot_free_variables():
    b=heading('RANK = NUMBER OF PIVOTS = 2')
    for j,(label,color) in enumerate([('x₁',GREEN),('x₂',GOLD),('x₃',GREEN),('x₄',GOLD)]):
        b+=text(267+58*j,110,label,28,color,'middle')
    b+=matrix(231,148,[[1,2,2,2],[0,0,2,4],[0,0,0,0]],cell=58,size=30)
    for x,y in [(267,169),(383,210)]:
        b+=f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{GREEN}" stroke-width="2"/>'
    b+=rule(332)
    b+=text(400,397,'Pivot variables: x₁ and x₃',30,GREEN,'middle')
    b+=text(400,463,'Free variables: x₂ and x₄',30,GOLD,'middle')
    b+=text(400,531,'x₂ and x₄ can be chosen arbitrarily.',25,BLUE,'middle')
    b+=text(400,587,'Back substitution then determines x₃ and x₁.',23,MUTED,'middle')
    save('03-pivot-free-variables.svg','Pivot and free variables','In U, pivots are in columns 1 and 3. Variables x1 and x3 are pivot variables; x2 and x4 are free. The rank is 2. The free values determine the pivot values by back substitution.',b,630)


def first_special_solution():
    b=heading('FIRST FREE CHOICE: x₂ = 1 AND x₄ = 0')
    b+=text(220,126,'2x₃ + 4(0) = 0',28,GREEN,'middle')
    b+=text(220,192,'x₃ = 0',32,GREEN,'middle')
    b+=text(220,288,'x₁ + 2(1) = 0',28,BLUE,'middle')
    b+=text(220,354,'x₁ = −2',32,BLUE,'middle')
    b+=text(585,105,'s₁',31,GOLD,'middle')
    b+=matrix(545,143,[['−2'],[1],[0],[0]],cell=62,size=33,color=GOLD)
    b+=rule(423)
    b+=text(400,488,'s₁ = (−2, 1, 0, 0)ᵀ',32,GREEN,'middle')
    b+=text(400,553,'−2a₁ + a₂ = 0',31,BLUE,'middle')
    b+=text(400,613,'The free-variable pair (x₂, x₄) is (1, 0).',22,MUTED,'middle')
    save('04-first-special-solution.svg','First special solution','Set x2=1 and x4=0. Back substitution gives x3=0 and x1=-2. Thus s1=(-2,1,0,0), which expresses the column relation -2a1+a2=0.',b,655)


def second_special_solution():
    b=heading('SECOND FREE CHOICE: x₂ = 0 AND x₄ = 1')
    b+=text(220,126,'2x₃ + 4(1) = 0',28,GREEN,'middle')
    b+=text(220,192,'x₃ = −2',32,GREEN,'middle')
    b+=text(220,288,'x₁ + 2(−2) + 2 = 0',26,BLUE,'middle')
    b+=text(220,354,'x₁ = 2',32,BLUE,'middle')
    b+=text(585,105,'s₂',31,GOLD,'middle')
    b+=matrix(545,143,[[2],[0],['−2'],[1]],cell=62,size=33,color=GOLD)
    b+=rule(423)
    b+=text(400,488,'s₂ = (2, 0, −2, 1)ᵀ',32,GREEN,'middle')
    b+=text(400,553,'2a₁ − 2a₃ + a₄ = 0',31,BLUE,'middle')
    b+=text(400,613,'The free-variable pair (x₂, x₄) is (0, 1).',22,MUTED,'middle')
    save('05-second-special-solution.svg','Second special solution','Set x2=0 and x4=1. Back substitution gives x3=-2 and x1=2. Thus s2=(2,0,-2,1), which expresses 2a1-2a3+a4=0.',b,655)


def whole_nullspace():
    b=heading('EVERY SOLUTION IS A COMBINATION OF THE SPECIAL SOLUTIONS')
    b+=text(170,193,'x = c',32,GREEN)+matrix(270,108,[['−2'],[1],[0],[0]],cell=52,size=30,color=GREEN)
    b+=text(405,193,'+ d',32,BLUE)+matrix(515,108,[[2],[0],['−2'],[1]],cell=52,size=30,color=BLUE)
    b+=rule(335)
    b+=text(400,401,'x = (−2c + 2d, c, −2d, d)ᵀ',31,GOLD,'middle')
    b+=text(400,465,'c = x₂ and d = x₄',29,GREEN,'middle')
    b+=text(400,531,'r pivot variables; n − r free variables',28,BLUE,'middle')
    b+=text(400,594,'Here: n − r = 4 − 2 = 2 special solutions.',25,GREEN,'middle')
    b+=text(400,648,'The nullspace is two-dimensional inside R⁴.',22,MUTED,'middle')
    save('06-whole-nullspace.svg','The full two-parameter nullspace','All solutions are c(-2,1,0,0)+d(2,0,-2,1)=(-2c+2d,c,-2d,d). The free values are exactly c=x2 and d=x4. The nullspace has n-r=4-2=2 independent special solutions.',b,695)


def rref_calculation():
    b=heading('CLEAR ABOVE THE PIVOT, THEN SCALE THE PIVOT TO ONE')
    for x,label,values,color in [
        (65,'U',[[1,2,2,2],[0,0,2,4],[0,0,0,0]],GREEN),
        (500,'R',[[1,2,0,'−2'],[0,0,1,2],[0,0,0,0]],BLUE),
    ]:
        b+=text(x+100,105,label,31,color,'middle')
        b+=matrix(x,142,values,cell=48,size=29,color=color)
    b+=line(330,205,442,205,MUTED,1.8,arrow=True)+rule(335)
    b+=text(400,403,'R₁ ← R₁ − R₂',30,GREEN,'middle')
    b+=text(400,468,'Then R₂ ← ½R₂',30,BLUE,'middle')
    b+=text(400,537,'Each pivot is 1; every other entry in its column is 0.',23,GOLD,'middle')
    b+=text(400,599,'N(A) = N(U) = N(R)',29,GREEN,'middle')
    save('07-rref-calculation.svg','Reduction from U to R','Subtract row 2 of U from row 1 and divide row 2 by 2. The result is R=[1,2,0,-2;0,0,1,2;0,0,0,0]. These row operations preserve the nullspace.',b,645)


def identity_and_free():
    b=heading('EXTRACT PIVOT COLUMNS 1, 3 AND FREE COLUMNS 2, 4')
    for x,label,values,color in [(105,'I',[[1,0],[0,1]],GREEN),(505,'F',[[2,'−2'],[0,2]],BLUE)]:
        b+=text(x+62,105,label,31,color,'middle')
        b+=matrix(x,145,values,cell=55,size=31,color=color)
    b+=text(170,289,'Pivot coordinates (x₁, x₃)',22,GREEN,'middle')
    b+=text(570,289,'Free coordinates (x₂, x₄)',22,BLUE,'middle')+rule(338)
    b+=text(400,402,'x₁ = −2x₂ + 2x₄',32,GREEN,'middle')
    b+=text(400,465,'x₃ = −2x₄',32,GREEN,'middle')
    b+=text(400,538,'Pivot pairs: (−2, 0) and (2, −2)',28,GOLD,'middle')
    b+=text(400,603,'These are the two columns of −F.',24,MUTED,'middle')
    save('08-identity-and-free.svg','Identity and free blocks in the reduced matrix','Rows 1 and 2 of the pivot columns 1 and 3 form I. Rows 1 and 2 of free columns 2 and 4 form F=[2,-2;0,2]. Moving free terms right gives pivot pairs equal to the columns of -F.',b,650)


def nullspace_block_form():
    b=heading('GROUP PIVOT VARIABLES FIRST, THEN RESTORE THE ORIGINAL ORDER')
    b+=text(400,112,'R = [ I  F ; 0  0 ];   N = [ −F ; I ]',30,GREEN,'middle')
    b+=text(400,171,'RN = −F + F = 0',31,BLUE,'middle')+rule(215)
    b+=text(200,273,'Grouped order',25,GREEN,'middle')
    b+=text(200,314,'(x₁, x₃, x₂, x₄)',22,MUTED,'middle')
    b+=matrix(140,349,[['−2',2],[0,'−2'],[1,0],[0,1]],cell=53,size=28,color=GREEN)
    b+=line(345,427,443,427,MUTED,1.7,arrow=True)
    b+=text(595,273,'Original order',25,GOLD,'middle')
    b+=text(595,314,'(x₁, x₂, x₃, x₄)',22,MUTED,'middle')
    b+=matrix(535,349,[['−2',2],[1,0],[0,'−2'],[0,1]],cell=53,size=28,color=GOLD)
    b+=rule(572)
    b+=text(400,634,'N has n rows and n − r independent columns.',25,BLUE,'middle')
    b+=text(400,693,'Each column is one special solution.',24,MUTED,'middle')
    save('09-nullspace-block-form.svg','Nullspace matrix with correct variable ordering','When pivot coordinates come first, R has blocks [I,F;0,0] and N has blocks [-F;I]. For this example reorder grouped rows (x1,x3,x2,x4) back to (x1,x2,x3,x4). The original-order N is [-2,2;1,0;0,-2;0,1].',b,740)


def transpose_example():
    b=heading('THE SECOND EXAMPLE IS B = Aᵀ')
    b+=text(400,104,'B: 4 rows, 3 columns',29,GREEN,'middle')
    b+=matrix(308,143,[[1,2,3],[2,4,6],[2,6,8],[2,8,10]],cell=55,size=30,color=GREEN)+rule(375)
    b+=text(400,442,'Column 3 = column 1 + column 2',29,BLUE,'middle')
    b+=text(400,505,'rank(B) = rank(A) = 2',30,GOLD,'middle')
    b+=text(400,569,'3 variables − 2 pivots = 1 free variable',26,GREEN,'middle')
    b+=text(400,628,'The transpose has a different input size and nullspace.',21,MUTED,'middle')
    save('10-transpose-example.svg','The transposed second example','B=A transpose=[1,2,3;2,4,6;2,6,8;2,8,10]. The third column is the sum of the first two. Its rank is 2, leaving one free variable among three input coordinates.',b,675)


def transpose_elimination():
    b=heading('A NONZERO ENTRY BELOW ZERO ALLOWS A ROW EXCHANGE')
    b+=text(180,106,'After clearing column 1',23,GREEN,'middle')
    b+=matrix(95,144,[[1,2,3],[0,0,0],[0,2,2],[0,4,4]],cell=48,size=29,color=GREEN)
    b+=text(603,106,'Echelon form Uᴮ',25,BLUE,'middle')
    b+=matrix(525,144,[[1,2,3],[0,2,2],[0,0,0],[0,0,0]],cell=48,size=29,color=BLUE)
    b+=line(320,232,449,232,MUTED,1.8,arrow=True)+rule(375)
    b+=text(400,438,'Exchange rows 2 and 3.',29,GOLD,'middle')
    b+=text(400,500,'Then R₄ ← R₄ − 2R₂.',29,BLUE,'middle')
    b+=text(400,565,'Pivot columns: 1 and 2. Free column: 3.',27,GREEN,'middle')
    b+=text(400,628,'Check the final column before stopping.',23,MUTED,'middle')
    save('11-transpose-elimination.svg','Elimination with a row exchange','After first-column elimination B becomes [1,2,3;0,0,0;0,2,2;0,4,4]. Swap rows 2 and 3, then subtract twice the new row 2 from row 4. The result has pivots in columns 1 and 2 and a free third column.',b,675)


def transpose_nullspace():
    b=heading('ONE FREE VARIABLE GIVES ONE SPECIAL SOLUTION')
    b+=text(230,119,'Set x₃ = 1.',29,GREEN,'middle')
    b+=text(230,190,'2x₂ + 2 = 0',29,BLUE,'middle')
    b+=text(230,249,'x₂ = −1',31,BLUE,'middle')
    b+=text(230,329,'x₁ + 2(−1) + 3 = 0',26,GREEN,'middle')
    b+=text(230,388,'x₁ = −1',31,GREEN,'middle')
    b+=matrix(565,170,[['−1'],['−1'],[1]],cell=57,size=32,color=GOLD)+rule(449)
    b+=text(400,513,'−b₁ − b₂ + b₃ = 0',31,GOLD,'middle')
    b+=text(400,578,'N(B) = { c(−1, −1, 1)ᵀ : c ∈ R }',30,GREEN,'middle')
    b+=text(400,640,'A line in R³; include every scalar multiple.',23,MUTED,'middle')
    save('12-transpose-nullspace.svg','The second nullspace is a line','Set the free variable x3 to 1. Back substitution gives x2=-1 and x1=-1. This expresses minus the first column minus the second plus the third equals zero. N(B) consists of all multiples of (-1,-1,1).',b,685)


def transpose_rref():
    b=heading('THE REDUCED MATRIX SHOWS −F ONE MORE TIME')
    b+=text(160,108,'Rᴮ',30,GREEN,'middle')
    b+=matrix(85,150,[[1,0,1],[0,1,1],[0,0,0],[0,0,0]],cell=48,size=29,color=GREEN)
    b+=text(420,108,'F',30,BLUE,'middle')+matrix(390,170,[[1],[1]],cell=48,size=30,color=BLUE)
    b+=text(655,108,'Nᴮ',30,GOLD,'middle')+matrix(625,150,[['−1'],['−1'],[1]],cell=48,size=30,color=GOLD)
    b+=rule(379)
    b+=text(400,441,'Nᴮ = [ −F ; I ]',32,GOLD,'middle')
    b+=text(400,507,'The pivot columns already come first.',25,GREEN,'middle')
    b+=text(400,574,'RᴮNᴮ = 0 and BNᴮ = 0',29,BLUE,'middle')
    b+=text(400,637,'Eliminate → choose free values → solve → take all combinations.',19,MUTED,'middle')
    save('13-transpose-rref.svg','Reduced transpose and its nullspace matrix','The reduced B is [1,0,1;0,1,1;0,0,0;0,0,0]. Its free block F=(1,1) gives the nullspace matrix (-1,-1,1) by stacking -F above the one-entry identity. Both the reduced and original B annihilate that vector.',b,685)


DRAWINGS=[original_matrix,echelon_steps,pivot_free_variables,first_special_solution,
          second_special_solution,whole_nullspace,rref_calculation,identity_and_free,
          nullspace_block_form,transpose_example,transpose_elimination,
          transpose_nullspace,transpose_rref]


if __name__=='__main__':
    for draw in DRAWINGS:draw()
    print(f'Redrew {len(DRAWINGS)} Lecture 7 figures in',d.OUT)
