#!/usr/bin/env python3
"""Redraw the verified Lecture 2 board calculations as standalone SVG figures."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1] / 'book/lecture-2/figures'
d.OUT.mkdir(parents=True, exist_ok=True)
text, matrix, line, save = d.text, d.matrix, d.line, d.save
GREEN, GOLD, BLUE, INK, MUTED = d.GREEN, d.GOLD, d.BLUE, d.INK, d.MUTED
A = [[1,2,1],[3,8,1],[0,4,1]]
A1 = [[1,2,1],[0,2,'−2'],[0,4,1]]
U = [[1,2,1],[0,2,'−2'],[0,0,5]]
E21 = [[1,0,0],['−3',1,0],[0,0,1]]
E32 = [[1,0,0],[0,1,0],[0,'−2',1]]


def heading(value):return text(35,40,value,13,MUTED,cls='small')


def transition(left,right,label):
    return matrix(65,100,left)+matrix(505,100,right)+text(315,133,label,22,GREEN,'middle')+line(250,182,450,182,GREEN,1.8,arrow=True)


def original_system():
    b=heading('ELIMINATION STARTS WITH A SYSTEM Ax = b')
    for y,s in [(116,'x + 2y + z = 2'),(163,'3x + 8y + z = 12'),(210,'4y + z = 2')]:b+=text(40,y,s,27,GREEN)
    b+=line(333,82,333,264,MUTED,.7)+matrix(372,95,A,cell=42)+matrix(545,95,[['x'],['y'],['z']],color=GREEN,cell=38)+text(618,170,'=',30)+matrix(658,95,[[2],[12],[2]],color=GOLD,cell=42)
    b+=text(40,317,'Forward elimination',23,GREEN)+text(40,351,'Create zeros below the pivots.',16,MUTED,cls='small')
    b+=text(430,317,'Back substitution',23,GREEN)+text(430,351,'Solve the triangular equations upward.',16,MUTED,cls='small')
    save('01-system.svg','The system used throughout Lecture 2','x+2y+z=2, 3x+8y+z=12, and 4y+z=2. A=[1,2,1;3,8,1;0,4,1], b=[2;12;2].',b,400)


def first_pivot():
    b=heading('FIRST PIVOT: 1 · FIRST MULTIPLIER: 3')+transition(A,A1,'R₂ ← R₂ − 3R₁')
    b+=text(65,273,'A',23,MUTED)+text(505,273,'After the first step',20,MUTED)
    b+=text(65,338,'(3, 8, 1) − 3(1, 2, 1) = (0, 2, −2)',27,GREEN)
    b+=text(65,391,'The first row stays fixed. The x-entry in row 2 becomes zero.',17,MUTED,cls='small')
    b+=text(65,423,'Row 3 already has a zero in column 1.',17,MUTED,cls='small')
    save('02-first-pivot.svg','The first elimination step','Subtract three times row 1 from row 2. The new second row is [0,2,-2]. Row 3 already has zero in column 1.',b,470)


def second_pivot():
    b=heading('SECOND PIVOT: 2 · SECOND MULTIPLIER: 2')+transition(A1,U,'R₃ ← R₃ − 2R₂')
    b+=text(505,273,'U: upper triangular',22,GREEN)
    b+=text(65,337,'(0, 4, 1) − 2(0, 2, −2) = (0, 0, 5)',27,GREEN)
    b+=text(65,398,'Pivots: 1, 2, 5',28,GOLD)+text(65,438,'The entries below the diagonal are now zero.',17,MUTED,cls='small')
    save('03-upper-triangular.svg','The second elimination step produces U','Use the second pivot 2 to eliminate the 4 below it. The last entry becomes 1-2(-2)=5. The pivots of U are 1,2,5.',b,480)


def failure():
    b=heading('A ZERO IN A PIVOT POSITION: CAN A ROW EXCHANGE FIX IT?')
    b+=text(45,88,'Temporary difficulty: change the original 8 to 6',21,GREEN)
    b+=matrix(60,115,[[1,2,1],[0,0,'−2'],[0,4,1]])+matrix(505,115,[[1,2,1],[0,4,1],[0,0,'−2']])
    b+=text(315,155,'Exchange R₂ and R₃',20,GREEN,'middle')+line(255,200,450,200,GREEN,1.7,arrow=True)
    b+=text(60,292,'The 4 below the zero can become the second pivot.',17,MUTED,cls='small')
    b+=line(35,325,765,325,MUTED,.7)
    b+=text(45,370,'Singular case: change the original bottom-right 1 to −4',21,GOLD)
    b+=matrix(60,397,[[1,2,1],[0,2,'−2'],[0,0,0]])+text(300,446,'No third pivot is available.',25,GOLD)
    b+=text(300,486,'There is no lower row to exchange.',17,MUTED,cls='small')+text(300,520,'This square matrix is not invertible.',17,MUTED,cls='small')
    save('04-zero-pivot.svg','Temporary difficulty versus singularity','Changing 8 to 6 leads to zero in the second pivot position, but exchanging rows 2 and 3 fixes it. Changing the original bottom-right 1 to -4 makes the last row zero after elimination, so no third pivot exists.',b,565)


def augmented():
    b=heading('THE RIGHT-HAND SIDE TAKES THE SAME STEPS')
    b+=text(65,96,'b',25,GOLD)+text(342,96,'After R₂ − 3R₁',20,GREEN)+text(600,96,'c',25,GOLD)
    b+=matrix(60,115,[[2],[12],[2]],color=GOLD)+matrix(345,115,[[2],[6],[2]],color=GREEN)+matrix(605,115,[[2],[6],['−10']],color=GOLD)
    b+=line(155,180,300,180,GREEN,1.5,arrow=True)+line(440,180,565,180,GREEN,1.5,arrow=True)
    b+=text(462,280,'R₃ − 2R₂',18,GREEN)
    b+=line(35,312,765,312,MUTED,.7)
    b+=text(50,358,'5z = −10',28,GREEN)+text(455,358,'z = −2',28,GOLD)
    b+=text(50,407,'2y − 2z = 6',28,GREEN)+text(455,407,'y = 1',28,GOLD)
    b+=text(50,456,'x + 2y + z = 2',28,GREEN)+text(455,456,'x = 2',28,GOLD)
    b+=text(50,516,'Back substitution: start at the bottom and work upward.',17,MUTED,cls='small')
    save('05-back-substitution.svg','Transform b and solve the triangular system','The right-hand side changes from [2;12;2] to [2;6;2] to c=[2;6;-10]. Back substitution gives z=-2, y=1, x=2.',b,560)


def rows_columns():
    b=heading('MATRIX MULTIPLICATION COMBINES WHOLE VECTORS')
    b+=text(45,107,'Multiply a column on the right',23,GREEN)
    b+=text(45,173,'A (3, 4, 5)ᵀ',29,GREEN)+text(45,222,'= 3 column 1 + 4 column 2 + 5 column 3',23)
    b+=text(45,268,'The output is a column vector.',16,MUTED,cls='small')
    b+=line(35,307,765,307,MUTED,.7)
    b+=text(45,357,'Multiply a row on the left',23,BLUE)
    b+=text(45,420,'(1, 2, 7) A',29,BLUE)+text(45,469,'= 1 row 1 + 2 row 2 + 7 row 3',23)
    b+=text(45,515,'The output is a row vector.',16,MUTED,cls='small')
    save('06-rows-and-columns.svg','Right multiplication combines columns; left multiplication combines rows','A times column [3;4;5] combines columns with weights 3,4,5. Row [1,2,7] times A combines rows with weights 1,2,7.',b,560)


def elementary():
    b=heading('ENCODE A ROW OPERATION IN AN ELIMINATION MATRIX')
    b+=text(60,98,'E₂₁',25,GREEN)+matrix(60,120,E21,color=GREEN)+text(280,157,'R₂ ← R₂ − 3R₁',27,GREEN)
    b+=text(280,202,'Keep rows 1 and 3 unchanged.',17,MUTED,cls='small')+text(280,238,'The multiplier appears with a minus sign.',17,MUTED,cls='small')
    b+=line(35,294,765,294,MUTED,.7)
    b+=text(60,347,'E₃₂',25,BLUE)+matrix(60,369,E32,color=BLUE)+text(280,407,'R₃ ← R₃ − 2R₂',27,BLUE)
    b+=text(280,452,'Keep rows 1 and 2 unchanged.',17,MUTED,cls='small')+text(280,488,'Apply this matrix after E₂₁.',17,MUTED,cls='small')
    save('07-elimination-matrices.svg','The elementary matrices E21 and E32','E21=[1,0,0;-3,1,0;0,0,1] subtracts 3 row 1 from row 2. E32=[1,0,0;0,1,0;0,-2,1] subtracts 2 row 2 from row 3.',b,550)


def associativity():
    b=heading('ASSOCIATIVITY CHANGES GROUPING, NOT ORDER')
    b+=text(400,122,'E₃₂ (E₂₁ A) = (E₃₂ E₂₁) A = U',34,GREEN,'middle')
    b+=text(70,185,'First E₂₁ acts on A. Then E₃₂ acts on that result.',19,MUTED)
    b+=text(70,230,'Or multiply the two elimination matrices first.',19,MUTED)
    b+=line(35,272,765,272,MUTED,.7)
    b+=text(70,330,'E₃₂ E₂₁ =',27,GREEN)+matrix(295,287,[[1,0,0],['−3',1,0],[6,'−2',1]],color=GREEN)
    b+=text(515,323,'One matrix performs',18,MUTED,cls='small')+text(515,356,'the two operations.',18,MUTED,cls='small')
    b+=text(70,476,'The factor on the right acts first.',23,GOLD)
    save('08-associativity.svg','Associative grouping of elimination steps','E32(E21 A)=(E32 E21)A=U. Multiplying the two matrices displayed in the lecture gives E32 E21=[1,0,0;-3,1,0;6,-2,1]. That product is worked out editorially.',b,525)


def permutations():
    P=[[0,1],[1,0]];B=[['a','b'],['c','d']]
    b=heading('PERMUTATIONS: THE SIDE OF MULTIPLICATION MATTERS')
    b+=text(45,96,'Exchange rows: PA',24,GREEN)
    b+=matrix(65,120,P,color=GREEN)+matrix(220,120,B)+text(372,175,'=',30)+matrix(425,120,[['c','d'],['a','b']],color=GOLD)
    b+=text(605,163,'row 2 → row 1',16,MUTED,cls='small')+text(605,197,'row 1 → row 2',16,MUTED,cls='small')
    b+=line(35,265,765,265,MUTED,.7)
    b+=text(45,318,'Exchange columns: AP',24,BLUE)
    b+=matrix(65,342,B)+matrix(220,342,P,color=BLUE)+text(372,397,'=',30)+matrix(425,342,[['b','a'],['d','c']],color=GOLD)
    b+=text(605,383,'column 2 → 1',16,MUTED,cls='small')+text(605,417,'column 1 → 2',16,MUTED,cls='small')
    b+=text(45,508,'In general, PA and AP are different.',23,GOLD)
    save('09-permutations.svg','A permutation matrix exchanges rows on the left and columns on the right','P=[0,1;1,0]. For A=[a,b;c,d], PA=[c,d;a,b], while AP=[b,a;d,c].',b,550)


def inverse():
    b=heading('UNDOING ELIMINATION: ADD BACK WHAT WAS SUBTRACTED')
    b+=text(65,99,'E₂₁',25,GREEN)+matrix(65,120,E21,color=GREEN)
    b+=text(510,99,'E₂₁⁻¹',25,GOLD)+matrix(510,120,[[1,0,0],[3,1,0],[0,0,1]],color=GOLD)
    b+=text(313,168,'−3 becomes +3',22,MUTED,'middle')+line(255,215,455,215,MUTED,1.5,arrow=True)
    b+=text(65,302,'R₂ ← R₂ − 3R₁',24,GREEN)+text(510,302,'R₂ ← R₂ + 3R₁',24,GOLD)
    b+=text(400,389,'E₂₁⁻¹ E₂₁ = I',34,GREEN,'middle')
    b+=text(65,459,'An inverse reverses the operation.',21,MUTED)
    save('10-inverse.svg','The inverse of the first elimination matrix','E21 subtracts 3 row 1 from row 2. Its inverse adds 3 row 1 to row 2: replace -3 by +3. The product E21 inverse times E21 equals the identity.',b,505)


if __name__=='__main__':
    for draw in [original_system,first_pivot,second_pivot,failure,augmented,rows_columns,elementary,associativity,permutations,inverse]:draw()
    print('Redrew 10 verified matrix figures in',d.OUT)
