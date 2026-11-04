#!/usr/bin/env python3
"""Precise vector reconstructions of Lecture 3's board mathematics."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-3/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,save=d.text,d.matrix,d.line,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED


def heading(s):return text(35,40,s,13,MUTED,cls='small')


def entry_rule():
    b=heading('ROW TIMES COLUMN: ONE ENTRY OF THE PRODUCT')
    b+=text(400,115,'c₃₄ = a₃₁ b₁₄ + a₃₂ b₂₄ + ··· + a₃ₙ bₙ₄',30,GREEN,'middle')
    b+=text(400,172,'cᵢⱼ = Σₖ₌₁ⁿ aᵢₖ bₖⱼ',31,GREEN,'middle')
    b+=text(400,220,'Match the inner index k, multiply, then add.',18,MUTED,'middle')
    b+=line(35,260,765,260,MUTED,.7)
    for x,label,shape in [(135,'A','m × n'),(400,'B','n × p'),(665,'C = AB','m × p')]:
        b+=f'<rect x="{x-90}" y="302" width="180" height="110" rx="4" fill="#eef1e7" stroke="#daddd0"/>'
        b+=text(x,341,label,26,GREEN,'middle')+text(x,386,shape,27,GOLD,'middle')
    b+=text(267,369,'×',28)+text(532,369,'=',28)
    b+=text(400,467,'The inner dimensions agree; the outer dimensions give the result.',18,MUTED,'middle')
    save('01-entry-rule.svg','Entry formula and matrix dimensions','For A of size m by n and B of size n by p, C=AB has size m by p. The entry cij is the sum over k of aik bkj. In particular c34=a31 b14+a32 b24+...+a3n bn4.',b,510)


def columns():
    b=heading('MULTIPLY ONE WHOLE COLUMN AT A TIME')
    b+=text(400,118,'B = [ b₁  b₂  ···  bₚ ]',31,BLUE,'middle')
    b+=text(400,192,'AB = [ Ab₁  Ab₂  ···  Abₚ ]',32,GREEN,'middle')
    b+=line(35,243,765,243,MUTED,.7)
    b+=text(65,301,'Column j of C = A × column j of B',29,GREEN)
    b+=text(65,363,'Each output column is a combination of columns of A.',19,MUTED)
    b+=text(65,407,'Column j of B supplies the coefficients.',19,MUTED)
    save('02-columns.svg','The columns of a product','If B consists of columns b1 through bp, then AB consists of columns A b1 through A bp. Each column of the product is a combination of columns of A.',b,460)


def rows():
    b=heading('MULTIPLY ONE WHOLE ROW AT A TIME')
    b+=text(400,119,'row i of C = (row i of A) B',32,GREEN,'middle')
    b+=text(400,189,'= aᵢ₁ row 1 of B + ··· + aᵢₙ row n of B',27,BLUE,'middle')
    b+=line(35,239,765,239,MUTED,.7)
    b+=text(65,302,'Rows of C are combinations of rows of B.',27,GREEN)
    b+=text(65,363,'The entries of row i of A supply the coefficients.',19,MUTED)
    b+=text(65,409,'Columns come from A; rows come from B.',23,GOLD)
    save('03-rows.svg','The rows of a product','The ith row of C=AB is row i of A times B, a linear combination of rows of B with coefficients ai1 through ain.',b,460)


def outer_product():
    b=heading('A COLUMN TIMES A ROW PRODUCES A WHOLE MATRIX')
    b+=matrix(65,100,[[2],[3],[4]],color=GREEN)+matrix(215,140,[[1,6]],color=BLUE)+text(367,181,'=',32)+matrix(425,100,[[2,12],[3,18],[4,24]],color=GOLD)
    b+=text(90,280,'3 × 1',20,GREEN,'middle')+text(265,280,'1 × 2',20,BLUE,'middle')+text(476,280,'3 × 2',20,GOLD,'middle')
    b+=line(35,323,765,323,MUTED,.7)
    b+=text(65,383,'Columns: 1(2, 3, 4)ᵀ and 6(2, 3, 4)ᵀ',24,GREEN)
    b+=text(65,435,'Rows: 2(1, 6), 3(1, 6), and 4(1, 6)',24,BLUE)
    b+=text(65,486,'Every column is a multiple of one column; every row of one row.',17,MUTED)
    save('04-outer-product.svg','Column times row: the 2,3,4 and 1,6 example','The column [2;3;4] times the row [1,6] equals [2,12;3,18;4,24]. All columns are multiples of [2;3;4] and all rows are multiples of [1,6].',b,530)


def sums():
    b=heading('AB IS A SUM OF COLUMN–ROW PRODUCTS')
    b+=matrix(65,85,[[2,7],[3,8],[4,9]],color=GREEN)+matrix(245,105,[[1,6],[0,0]],color=BLUE)+text(400,166,'=',30)+matrix(455,85,[[2,12],[3,18],[4,24]],color=GOLD)
    b+=line(35,269,765,269,MUTED,.7)
    b+=matrix(65,320,[[2],[3],[4]],color=GREEN)+matrix(190,360,[[1,6]],color=BLUE)+text(355,400,'+',32)+matrix(425,320,[[7],[8],[9]],color=GREEN)+matrix(555,360,[[0,0]],color=BLUE)
    b+=text(65,508,'First column × first row',19,GREEN)+text(425,508,'Second column × second row',19,MUTED)
    b+=text(425,549,'This second term is zero.',18,MUTED)
    save('05-sum-of-products.svg','Sum of column-row products','[2,7;3,8;4,9] times [1,6;0,0] is [2;3;4][1,6]+[7;8;9][0,0]. The second term vanishes, leaving [2,12;3,18;4,24].',b,590)


def blocks():
    b=heading('BLOCK MULTIPLICATION USES THE SAME RULE')
    b+=matrix(65,95,[['A₁','A₂'],['A₃','A₄']],cell=72,size=28,color=GREEN)+matrix(295,95,[['B₁','B₂'],['B₃','B₄']],cell=72,size=28,color=BLUE)
    b+=text(510,146,'C₁ = A₁B₁ + A₂B₃',25,GOLD)+text(510,192,'top-left block',16,MUTED,cls='small')
    b+=line(35,257,765,257,MUTED,.7)
    b+=text(60,319,'C₁ = A₁B₁ + A₂B₃',24,GOLD)+text(430,319,'C₂ = A₁B₂ + A₂B₄',24,GREEN)
    b+=text(60,377,'C₃ = A₃B₁ + A₄B₃',24,GREEN)+text(430,377,'C₄ = A₃B₂ + A₄B₄',24,GREEN)
    b+=text(60,449,'Each block product must have compatible dimensions.',19,MUTED)
    b+=text(60,486,'Preserve factor order inside every block product.',19,MUTED)
    save('06-blocks.svg','Matrix multiplication by compatible blocks','Partition A into A1,A2;A3,A4 and B into B1,B2;B3,B4. The top-left output block is A1 B1+A2 B3, as on the lecture board. The other three block formulas complete the same rule.',b,530)


def inverse_definition():
    b=heading('AN INVERSE UNDOES A SQUARE MATRIX')
    b+=text(400,128,'A⁻¹A = I     and     AA⁻¹ = I',36,GREEN,'middle')
    b+=text(400,190,'For square matrices, a left inverse is also a right inverse.',19,MUTED,'middle')
    b+=line(35,239,765,239,MUTED,.7)
    for x,label in [(110,'x'),(400,'Ax'),(690,'x')]:
        b+=f'<rect x="{x-65}" y="312" width="130" height="95" rx="4" fill="#eef1e7" stroke="#daddd0"/>'+text(x,371,label,34,GREEN,'middle')
    b+=line(190,359,315,359,GREEN,2,arrow=True)+text(252,324,'apply A',20,GREEN,'middle')
    b+=line(485,359,610,359,GOLD,2,arrow=True)+text(547,324,'apply A⁻¹',20,GOLD,'middle')
    save('07-inverse-definition.svg','An inverse returns the original vector','For an invertible square matrix A, A inverse A and A A inverse both equal I. Applying A to x and then A inverse returns x.',b,465)


def singular_columns():
    def p(x,y):return 140+45*x,390-45*y
    b=heading('SINGULAR EXAMPLE: THE COLUMNS ONLY REACH A LINE')
    b+=line(*p(-1,0),*p(4,0),MUTED,1.3,arrow=True)+line(*p(0,-1),*p(0,7),MUTED,1.3,arrow=True)
    b+=text(332,411,'x',18,MUTED)+text(152,75,'y',18,MUTED)
    b+=line(*p(-.5,-1),*p(3.4,6.8),MUTED,1.2,'5 5')
    b+=line(*p(0,0),*p(3,6),BLUE,3,arrow=True)+line(*p(0,0),*p(1,2),GREEN,4,arrow=True)
    b+=text(291,119,'a₂ = (3, 6)',20,BLUE)+text(201,309,'a₁ = (1, 2)',20,GREEN)
    b+=line(*p(0,0),*p(1,0),GOLD,4,arrow=True)+text(201,415,'e₁ = (1, 0)',20,GOLD)
    b+=matrix(495,110,[[1,3],[2,6]])+text(495,264,'a₂ = 3a₁',27,BLUE)
    b+=text(465,324,'Every column of AB',19,MUTED,cls='small')+text(465,357,'stays on the same line.',19,MUTED,cls='small')
    b+=text(465,414,'The identity needs e₁.',22,GOLD)+text(465,450,'No B can make AB = I.',22,GOLD)
    save('08-singular-columns.svg','Why the singular matrix cannot produce the identity','The columns of [1,3;2,6] are (1,2) and (3,6), both on y=2x. All columns of AB stay on this line, but the first column of I, (1,0), lies outside it.',b,500)


def zero_vector():
    b=heading('A NONZERO VECTOR SENT TO ZERO RULES OUT AN INVERSE')
    b+=matrix(95,90,[[1,3],[2,6]])+matrix(255,90,[[3],['−1']],color=GOLD)+text(360,145,'=',32)+matrix(410,90,[[0],[0]],color=GREEN)
    b+=text(570,132,'x ≠ 0',27,GOLD)+text(570,177,'Ax = 0',27,GREEN)
    b+=line(35,237,765,237,MUTED,.7)
    b+=text(65,300,'If A⁻¹ existed:',24,MUTED)
    b+=text(400,369,'x = A⁻¹Ax = A⁻¹0 = 0',34,GREEN,'middle')
    b+=text(400,427,'But x = (3, −1)ᵀ is not zero.',24,GOLD,'middle')
    b+=text(65,489,'The zero vector alone would prove nothing: A0 = 0 always.',18,MUTED)
    save('09-nonzero-null-vector.svg','A nonzero null vector proves singularity','[1,3;2,6] times [3;-1] equals [0;0]. If an inverse existed, multiplying Ax=0 by it would give x=0, contradicting x=(3,-1) nonzero.',b,530)


def inverse_columns():
    b=heading('FIND THE INVERSE BY SOLVING FOR ITS COLUMNS')
    b+=matrix(65,90,[[1,3],[2,7]])+matrix(235,90,[['a','c'],['b','d']],color=GREEN)+text(397,145,'=',32)+matrix(455,90,[[1,0],[0,1]],color=GOLD)
    b+=line(35,244,765,244,MUTED,.7)
    b+=text(55,299,'Column 1',22,GREEN)+matrix(55,326,[[1,3],[2,7]])+matrix(200,326,[['a'],['b']],color=GREEN)+text(292,378,'=',27)+matrix(333,326,[[1],[0]],color=GOLD)
    b+=text(445,299,'Column 2',22,BLUE)+matrix(445,326,[[1,3],[2,7]])+matrix(590,326,[['c'],['d']],color=BLUE)+text(680,378,'=',27)+matrix(718,326,[[0],[1]],color=GOLD,cell=36)
    b+=text(55,485,'Same coefficient matrix. Two right-hand sides.',23,MUTED)
    save('10-inverse-columns.svg','Each inverse column solves one system','For A=[1,3;2,7], write the inverse as [a,c;b,d]. Its first column satisfies A[a;b]=[1;0], and the second satisfies A[c;d]=[0;1].',b,525)


def augmented(x,y,rows):
    b=matrix(x,y,rows,size=25,cell=38)
    return b+line(x+83,y+6,x+83,y+83,MUTED,1.2)


def gauss_jordan():
    b=heading('GAUSS–JORDAN: [ A | I ] BECOMES [ I | A⁻¹ ]')
    b+=text(55,95,'[ A | I ]',24,GREEN)+text(316,95,'Forward step',21,GREEN)+text(578,95,'Upward step',21,GREEN)
    b+=augmented(55,125,[[1,3,1,0],[2,7,0,1]])+augmented(316,125,[[1,3,1,0],[0,1,'−2',1]])+augmented(578,125,[[1,0,7,'−3'],[0,1,'−2',1]])
    b+=line(235,170,298,170,GREEN,1.5,arrow=True)+line(497,170,560,170,GREEN,1.5,arrow=True)
    b+=text(55,264,'R₂ ← R₂ − 2R₁',21,BLUE)+text(397,264,'R₁ ← R₁ − 3R₂',21,BLUE)
    b+=line(35,311,765,311,MUTED,.7)
    b+=text(173,402,'A⁻¹ =',32,GREEN)+matrix(337,354,[[7,'−3'],['−2',1]],size=32,color=GOLD,cell=57)
    b+=text(65,505,'Carry both identity columns through every row operation.',19,MUTED)
    save('11-gauss-jordan.svg','The complete Gauss-Jordan inverse calculation','[1,3|1,0;2,7|0,1] becomes [1,3|1,0;0,1|-2,1] after row 2 minus twice row 1, then [1,0|7,-3;0,1|-2,1] after row 1 minus three times row 2. The inverse is [7,-3;-2,1].',b,545)


def why_it_works():
    b=heading('WHY THE RIGHT-HAND BLOCK BECOMES THE INVERSE')
    b+=text(400,117,'E [ A | I ] = [ EA | EI ]',34,GREEN,'middle')
    b+=text(400,181,'EA = I    ⇒    E = A⁻¹    ⇒    EI = A⁻¹',29,GOLD,'middle')
    b+=line(35,231,765,231,MUTED,.7)
    b+=text(65,291,'In this example, E is the product of two row operations:',19,MUTED)
    b+=matrix(65,329,[[1,'−3'],[0,1]],color=BLUE)+matrix(245,329,[[1,0],['−2',1]],color=GREEN)+text(397,385,'=',32)+matrix(455,329,[[7,'−3'],['−2',1]],color=GOLD)
    b+=text(65,485,'The same E acts on both halves of the augmented matrix.',19,MUTED)
    save('12-why-it-works.svg','The elimination matrix is the inverse','The row operations combine into E. Since E[A|I]=[EA|EI] and EA=I, E is A inverse and EI=A inverse. The two actual row-operation matrices multiply to [7,-3;-2,1].',b,530)


if __name__=='__main__':
    for draw in [entry_rule,columns,rows,outer_product,sums,blocks,inverse_definition,singular_columns,zero_vector,inverse_columns,gauss_jordan,why_it_works]:draw()
    print('Redrew 12 Lecture 3 figures in',d.OUT)
