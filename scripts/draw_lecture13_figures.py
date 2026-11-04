#!/usr/bin/env python3
"""Draw Lecture 13's review calculations and explicit counterexamples."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-13/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,save=d.text,d.matrix,d.line,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
U=[[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]]
A=[[1,-1,0],[2,-2,0],[1,-1,0]]
C=[[1,1,0],[0,1,0],[1,0,1]]
D=[[1,0,-1,2],[0,1,1,-1],[0,0,0,0]]
J=[[0,1],[0,0]]

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=29,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)

def span():
    b=heading('THREE NONZERO VECTORS IN R⁷ · HOW MANY INDEPENDENT DIRECTIONS?')
    for y,dimension,example,color in [(140,'1','e₁, 2e₁, 3e₁',GREEN),(300,'2','e₁, e₂, e₁ + e₂',BLUE),(460,'3','e₁, e₂, e₃',GOLD)]:
        b+=text(150,y,dimension,52,color,'middle')+text(450,y-8,example,32,color,'middle')
        b+=text(450,y+39,'All vectors are nonzero.',21,MUTED,'middle')
    b+=rule(555)+c(625,'1 ≤ dim span{u, v, w} ≤ 3',34)
    b+=c(695,'Ambient dimension 7 does not force span dimension 7.',24,MUTED)
    save('01-span-dimensions.svg','Possible span dimensions one two and three','Three nonzero vectors in R7 span dimension one, two, or three. The displayed lists are e1,2e1,3e1; e1,e2,e1+e2; and e1,e2,e3. The examples realize each possible dimension.',b,745)

def stacked():
    b=heading('FULL COLUMN RANK · REPEATING ROW INFORMATION DOES NOT ADD RANK')
    b+=text(135,255,'U =',32,GREEN)+matrix(245,130,U,cell=70,size=30,color=GREEN)
    b+=text(615,184,'5 × 3',31,BLUE,'middle')+text(615,246,'rank 3',31,BLUE,'middle')
    b+=text(615,309,'N(U) = {0}',27,GOLD,'middle')+rule(405)
    b+=text(90,518,'B =',32,GREEN)+matrix(200,460,[['U'],['2U']],cell=115,size=32,color=GREEN)
    b+=line(375,505,450,505,BLUE,2,arrow=True)+matrix(510,460,[['U'],['0']],cell=115,size=32,color=BLUE)
    b+=c(625,'Subtract twice each top-block row from its partner.',25)
    b+=c(696,'10 × 3; rank B = 3; N(B) = {0}',30,GOLD)
    save('02-tall-and-stacked.svg','The tall reduced matrix and a stacked multiple','The five by three reduced U is I3 followed by two zero rows. Stacking U over 2U gives a ten by three matrix. Subtract twice the upper block from the lower block to leave U over zero, so rank remains three and nullspace is zero.',b,750)

def block_reduction():
    b=heading('BLOCK REDUCTION · FIRST CLEAR, THEN ORDER THE ZERO ROWS')
    for y,label,values,color in [(100,'C',[['U','U'],['U','0']],GREEN),(290,'Lower ← lower − upper',[['U','U'],['0','−U']],BLUE),(480,'Clear and reverse signs',[['U','0'],['0','U']],GOLD)]:
        b+=text(75,y+45,label,22,color)+matrix(470,y,values,cell=95,size=31,color=color)
    b+=rule(612)+c(677,'Move all four zero rows to the bottom.',27)
    b+=c(741,'R(C) = [ I₆ ; 0₄×₆ ]; rank C = 6',32,BLUE)
    save('03-block-reduction.svg','The block matrix reduces to six pivots','C=[U,U;U,0] becomes [U,U;0,-U], then [U,0;0,U]. The five by three U has two zero rows, so this diagonal block array still needs a row permutation. Moving the four zero rows to the bottom leaves I6 above zero and rank six.',b,795)

def dimensions():
    b=heading('C IS TEN BY SIX · TRANSPOSE BEFORE COUNTING ITS FREE VARIABLES')
    b+=c(115,'m = 10; n = 6; r = 6',34)
    for x,ambient,entries,color in [(210,'Inside R⁶',[('Row space','dimension 6'),('Nullspace','dimension 0')],GREEN),(590,'Inside R¹⁰',[('Column space','dimension 6'),('Left nullspace','dimension 4')],BLUE)]:
        b+=text(x,215,ambient,32,color,'middle')
        for i,(name,dimension) in enumerate(entries):
            b+=text(x,305+180*i,name,29,color,'middle')+text(x,365+180*i,dimension,28,GOLD,'middle')
    b+=rule(602)+c(677,'dim N(Cᵀ) = 10 − 6 = 4',36)
    b+=c(747,'Cᵀ has ten columns and six pivots.',26,MUTED)
    save('04-four-dimensions.svg','The four dimensions for the ten by six block matrix','The rank is six. In R6 the row space has dimension six and the nullspace zero. In R10 the column space has dimension six and the left nullspace four. The transpose has ten unknowns minus six pivots, leaving four free variables.',b,795)

def solution_data():
    b=heading('WORK BACKWARD · A COMPLETE SOLUTION IS INFORMATION ABOUT A')
    b+=text(185,164,'Ax =',32,GREEN)+matrix(330,105,[[2],[4],[2]],cell=60,size=32,color=GREEN)
    b+=text(60,373,'x =',31,GREEN)
    for x,label,values,color in [(170,'particular',[[2],[0],[0]],GREEN),(390,'c times',[[1],[1],[0]],BLUE),(610,'d times',[[0],[0],[1]],GOLD)]:
        b+=text(x+35,285,label,23,color,'middle')+matrix(x,320,values,cell=60,size=31,color=color)
    b+=text(315,382,'+',32,MUTED)+text(535,382,'+',32,MUTED)
    b+=rule(490)+c(558,'Two independent arbitrary directions ⇒ nullity 2.',27)
    b+=c(626,'Three components in x ⇒ rank A = 3 − 2 = 1.',27,BLUE)
    b+=c(697,'The word complete makes the dimension conclusion possible.',23,MUTED)
    save('05-solution-data.svg','Infer rank from the complete solution','Ax=(2,4,2) has complete solution x=(2,0,0)+c(1,1,0)+d(0,0,1). The two independent arbitrary directions span the nullspace. A is three by three, so nullity two gives rank one.',b,750)

def recover():
    b=heading('COLUMN RECONSTRUCTION · USE THE PARTICULAR AND NULL VECTORS')
    for y,s,color in [(115,'2a₁ = (2, 4, 2)ᵀ ⇒ a₁ = (1, 2, 1)ᵀ',GREEN),(190,'a₁ + a₂ = 0 ⇒ a₂ = −a₁',BLUE),(265,'Ae₃ = 0 ⇒ a₃ = 0',GOLD)]:b+=c(y,s,30,color)
    b+=matrix(250,340,A,cell=90,size=35,color=GREEN)
    b+=c(571,'Ax = (x₁ − x₂)(1, 2, 1)ᵀ',32,BLUE)
    b+=c(646,'Only one column direction survives.',28)
    save('06-recovered-matrix.svg','Recovering the rank-one matrix','A has rows [1,-1,0], [2,-2,0], [1,-1,0]. The particular vector fixes column one; the two null vectors force column two to be its negative and column three to be zero. Ax=(x1-x2)(1,2,1).',b,700)

def solvability():
    b=heading('EXISTENCE AND UNIQUENESS · TWO DIFFERENT RANK CONDITIONS')
    b+=c(115,'This A: b = t(1, 2, 1)ᵀ',32)
    b+=c(182,'Consistent ⇒ two free parameters.',29,BLUE)+rule(230)
    for y,rank,consequence,color in [(315,'r = m','Every b is attainable.',GREEN),(465,'r = n','Each attainable b has one solution.',BLUE),(615,'r = m = n','Every b has exactly one solution.',GOLD)]:
        b+=text(170,y,rank,31,color,'middle')+text(485,y,consequence,25,color,'middle')
    b+=c(720,'Full row rank: existence. Full column rank: uniqueness.',23,MUTED)
    save('07-solvability.svg','Full row rank and full column rank answer different questions','For the reconstructed rank-one A, only multiples of (1,2,1) are in the column space, and consistent systems have two free parameters. Generally r=m means every right-hand side is attainable; r=n means a consistent solution is unique; square full rank has both.',b,770)

def square_nullspaces():
    b=heading('THE SQUARE HYPOTHESIS · EQUAL SHAPES GIVE EQUAL NULLITIES')
    b+=c(120,'A is n × n and N(A) = {0}',34)
    b+=c(202,'n − r = 0 ⇒ r = n',32,BLUE)
    b+=c(284,'dim N(Aᵀ) = n − r = 0',32,GOLD)+rule(337)
    b+=c(419,'Rectangular contrast: U is 5 × 3 of rank 3.',28)
    b+=c(498,'dim N(U) = 0',32,BLUE)
    b+=c(566,'dim N(Uᵀ) = 2',32,GOLD)
    b+=c(655,'Always count columns of the matrix in the equation.',25,MUTED)
    save('08-square-nullspaces.svg','A square matrix has matching left and right nullities','If a square matrix has trivial nullspace, its rank is its full size and the transpose nullspace is also trivial. A five by three full-column-rank U instead has right nullity zero and left nullity two, showing why the shape matters.',b,710)

def subspaces():
    b=heading('MATRIX SUBSPACE TESTS · ZERO IS NECESSARY BUT NOT SUFFICIENT')
    b+=c(120,'Invertible matrices exclude zero.',32)
    b+=c(188,'I₅ + (−I₅) = 0',34,BLUE)+rule(237)
    b+=c(308,'Singular matrices can add to an invertible one.',28)
    for x,values,color in [(110,[[1,0],[0,0]],GREEN),(350,[[0,0],[0,1]],BLUE),(590,[[1,0],[0,1]],GOLD)]:b+=matrix(x,367,values,cell=50,size=32,color=color)
    b+=text(278,422,'+',32,MUTED)+text(518,422,'=',32,MUTED)
    b+=c(542,'5 × 5 version: complementary diagonal supports.',25)
    b+=c(608,'diag(1, 1, 1, 1, 0) + diag(0, 0, 0, 0, 1) = I₅',25,BLUE)
    b+=c(682,'Neither set is a vector subspace.',30,GOLD)
    save('09-subspace-counterexamples.svg','Invertible and singular matrices both fail subspace tests','Invertible matrices exclude the zero matrix and I5 plus minus I5 is zero. Singular matrices include zero but fail addition. The two by two diagonal rank-one matrices sum to I2; the analogous complementary five by five diagonals sum to I5.',b,735)

def nilpotent():
    b=heading('A NONZERO SQUARE-ZERO MATRIX · ONE STEP IS DIFFERENT FROM TWO')
    b+=text(140,180,'J =',34,GREEN)+matrix(270,120,J,cell=80,size=37,color=GREEN)
    b+=c(336,'J ≠ 0, but J² = 0.',38,BLUE)+rule(389)
    for x,label in [(120,'e₂'),(400,'e₁'),(680,'0')]:b+=text(x,497,label,40,GREEN,'middle')
    for x in [180,460]:b+=line(x,483,x+150,483,BLUE,2.2,arrow=True)+text(x+75,451,'J',27,BLUE,'middle')
    b+=c(610,'Every vector reaches zero after two applications.',27)
    b+=c(681,'B² = 0 does not imply B = 0 for matrices.',28,GOLD)
    save('10-square-zero.svg','The nonzero square-zero matrix J','J=[0,1;0,0] is nonzero and J squared is zero. It sends e2 to e1, then e1 to zero. This gives a counterexample to the scalar-like implication B squared zero means B zero.',b,735)

def square_solvability():
    b=heading('SQUARE + INDEPENDENT COLUMNS · A BASIS OF THE ENTIRE OUTPUT SPACE')
    for y,s,color in [(125,'m × m matrix with independent columns',GREEN),(230,'rank = m',BLUE),(335,'Column space = Rᵐ',GREEN),(440,'Exactly one solution for every b',GOLD)]:
        b+=c(y,s,32,color)
        if y<400:b+=line(400,y+20,400,y+62,MUTED,1.5,arrow=True)
    b+=rule(499)+c(569,'A tall matrix may have independent columns',27)
    b+=c(627,'while still missing many right-hand sides.',27,BLUE)
    b+=c(699,'The square condition supplies both full rank conditions.',23,MUTED)
    save('11-square-solvability.svg','Independent square columns ensure existence and uniqueness','An m by m matrix with independent columns has rank m, column space all Rm, and a unique solution for each right-hand side. A tall rectangular matrix with independent columns need not attain every right-hand side.',b,750)

def factored():
    b=heading('A FACTORED THREE-BY-FOUR MATRIX · KEEP THE EASY HOMOGENEOUS SYSTEM')
    b+=text(195,107,'C',32,GREEN,'middle')+matrix(95,150,C,cell=60,size=31,color=GREEN)
    b+=text(570,107,'D',32,BLUE,'middle')+matrix(425,150,D,cell=65,size=31,color=BLUE)
    b+=text(350,223,'×',31,MUTED,'middle')
    b+=c(380,'B = CD; C is invertible.',32)
    b+=c(456,'CDx = 0 ⇔ Dx = 0',34,BLUE)+rule(501)
    b+=c(571,'N(B) = N(D) ⊂ R⁴',34)
    b+=c(639,'rank B = 2; nullity B = 2',31,GOLD)
    b+=c(710,'For Bx = b, transform the right side too: Dx = C⁻¹b.',24,MUTED)
    save('12-factored-matrix.svg','The exact two factors from the board','C=[1,1,0;0,1,0;1,0,1] is invertible and D=[1,0,-1,2;0,1,1,-1;0,0,0,0] has rank two. B=CD has the same nullspace as D, a two-dimensional subspace of R4. The right side must also be transformed for an inhomogeneous equation.',b,765)

def specials():
    b=heading('SPECIAL SOLUTIONS · THE PIVOT COORDINATES ARE MINUS F')
    b+=c(110,'x₁ = x₃ − 2x₄; x₂ = −x₃ + x₄',31)
    for x,label,values,color in [(130,'x₃ = 1; x₄ = 0',[[1],[-1],[1],[0]],GREEN),(560,'x₃ = 0; x₄ = 1',[[-2],[1],[0],[1]],BLUE)]:
        b+=text(x+38,206,label,25,color,'middle')+matrix(x,250,values,cell=65,size=31,color=color)
    b+=rule(475)+text(135,626,'N =',32,GREEN)+matrix(300,525,[[1,-2],[-1,1],[1,0],[0,1]],cell=75,size=31,color=GREEN)
    b+=text(535,580,'−F',30,BLUE)+text(535,663,'I₂',30,GOLD)
    b+=c(764,'BN = DN = 0; the two columns form a basis.',28)
    save('13-special-solutions.svg','The two special nullspace solutions and their basis matrix','The special vectors are s1=(1,-1,1,0) and s2=(-2,1,0,1). Their free coordinates are separate coordinate vectors. The nullspace basis matrix has rows [1,-2], [-1,1], [1,0], [0,1]. Its pivot block is minus F and its free block is I2.',b,815)

def complete():
    b=heading('PARTICULAR PLUS NULLSPACE · ALL SOLUTIONS OF Bx = (1, 0, 1)ᵀ')
    for x,label,values,color in [(100,'x_p',[[1],[0],[0],[0]],GREEN),(345,'c times s₁',[[1],[-1],[1],[0]],BLUE),(590,'d times s₂',[[-2],[1],[0],[1]],GOLD)]:
        b+=text(x+35,115,label,27,color,'middle')+matrix(x,160,values,cell=65,size=31,color=color)
    b+=text(270,250,'+',32,MUTED)+text(515,250,'+',32,MUTED)
    b+=c(445,'x = (1 + c − 2d, −c + d, c, d)ᵀ',31)
    b+=rule(496)+c(565,'Any other solution differs by a null vector.',28,BLUE)
    b+=c(637,'Another particular choice: x_p + s₁',29,GOLD)
    b+=c(708,'A two-dimensional affine plane in R⁴, away from zero.',24,MUTED)
    save('14-complete-solution.svg','Every solution is particular plus a null vector','For Bx=(1,0,1), xp=(1,0,0,0) is a particular solution. The complete set is xp+c(1,-1,1,0)+d(-2,1,0,1)=(1+c-2d,-c+d,c,d). Choosing xp+s1 as the particular solution gives the same affine set.',b,765)

def row_column():
    b=heading('EQUAL RANK DOES NOT MEAN EQUAL SPACES · A TWO-BY-TWO COUNTEREXAMPLE')
    b+=text(130,162,'J =',32,GREEN)+matrix(235,110,J,cell=70,size=34,color=GREEN)
    b+=text(555,155,'rank J = 1',31,GOLD,'middle')
    ox,oy=400,475
    b+=line(130,oy,670,oy,GREEN,3,arrow=True)+line(ox,640,ox,310,BLUE,3,arrow=True)
    b+=text(640,513,'C(J)',28,GREEN,'middle')+text(430,333,'C(Jᵀ)',28,BLUE)
    b+=text(418,502,'0',20,MUTED)
    b+=text(565,452,'(1, 0)ᵀ',23,GREEN,'middle')+text(340,382,'(0, 1)ᵀ',23,BLUE,'end')
    b+=c(709,'Column space: horizontal. Row space: vertical.',26)
    save('15-row-versus-column.svg','Different row and column lines in R2','J=[0,1;0,0] has column space the horizontal line spanned by (1,0) and row space the vertical line spanned by (0,1). Both have dimension one and lie in R2, but they are different sets.',b,765)

def same_spaces():
    b=heading('THE SAME FOUR SPACES · THE MAP ITSELF CAN STILL CHANGE')
    b+=c(115,'A and −A always share all four spaces.',30)
    b+=c(185,'Same four spaces ⇒ scalar multiples?',29,BLUE)+c(246,'False.',35,GOLD)+rule(285)
    b+=c(354,'A = I₆',35)
    b+=c(422,'B = diag(1, 2, 3, 4, 5, 6)',32,BLUE)
    b+=c(503,'Both invertible; not scalar multiples.',28,GOLD)
    b+=c(580,'Row and column spaces: R⁶',29)
    b+=c(643,'Both nullspaces: {0}',29,BLUE)
    b+=c(718,'Same spaces force equal rank, not a unique matrix.',25,MUTED)
    save('16-shared-subspaces.svg','Invertible matrices need not be multiples to share four spaces','A=I6 and B=diag(1,2,3,4,5,6) are invertible, so both row and column spaces are R6 and both nullspaces are zero. Their different diagonal entries prevent a scalar-multiple relation. Nonzero scaling, such as A to minus A, always preserves four spaces.',b,770)

def row_swap():
    b=heading('A ROW EXCHANGE · TWO SPACES STAY FIXED, TWO MAY MOVE')
    b+=matrix(125,110,[[1,0],[0,0]],cell=60,size=34,color=GREEN)
    b+=line(340,155,440,155,MUTED,2,arrow=True)+text(390,117,'swap',23,MUTED,'middle')
    b+=matrix(525,110,[[0,0],[1,0]],cell=60,size=34,color=BLUE)
    b+=c(315,'Row space: span{e₁} → span{e₁}',29)
    b+=c(386,'Nullspace: span{e₂} → span{e₂}',29)
    b+=rule(434)+c(508,'Column space: span{e₁} → span{e₂}',29,BLUE)
    b+=c(579,'Left nullspace: span{e₂} → span{e₁}',29,GOLD)
    b+=c(674,'C(PA) = P C(A); N((PA)ᵀ) = P N(Aᵀ)',27)
    b+=c(739,'Some spaces may be invariant under this permutation.',23,MUTED)
    save('17-row-exchange.svg','A row swap preserves row space and right nullspace','Swapping the rows of [1,0;0,0] gives [0,0;1,0]. Both have row space span e1 and nullspace span e2. The column-space line moves from e1 to e2, and the left-nullspace line moves from e2 to e1. Generally both of the latter spaces are transformed by the same row permutation P.',b,790)

def orthogonality():
    b=heading('THE CLOSING QUESTION · ROW SPACE IS PERPENDICULAR TO NULLSPACE')
    b+=c(115,'v = (1, 2, 3)ᵀ',35)
    b+=c(190,'If vᵀ is a row of A, then that entry of Av is',26,BLUE)
    b+=c(275,'vᵀv = 1² + 2² + 3² = 14 ≠ 0',35,GOLD)+rule(326)
    b+=c(404,'Ax = 0 ⇒ every row is perpendicular to x.',28)
    b+=c(481,'The same holds for every row combination.',28,BLUE)
    b+=c(563,'C(Aᵀ) ∩ N(A) = {0}',36)
    b+=c(637,'A shared vector would satisfy vᵀv = 0.',28,GOLD)
    b+=c(709,'Real Euclidean vectors: only zero is perpendicular to itself.',23,MUTED)
    save('18-orthogonality.svg','The row space intersects the nullspace only at zero','If v=(1,2,3) is a row of A and also in the nullspace, its self-dot-product would be both zero and fourteen, a contradiction. More generally Ax=0 makes every row and every row combination perpendicular to x. A shared real vector must have zero squared norm, so the intersection is only zero.',b,765)

if __name__=='__main__':
    for f in [span,stacked,block_reduction,dimensions,solution_data,recover,solvability,square_nullspaces,subspaces,nilpotent,square_solvability,factored,specials,complete,row_column,same_spaces,row_swap,orthogonality]:f()
    print(f'Redrew 18 Lecture 13 figures in {d.OUT}')
