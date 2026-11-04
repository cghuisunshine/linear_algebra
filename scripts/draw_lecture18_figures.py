#!/usr/bin/env python3
"""Draw the defining determinant rules, elimination examples, and proof diagrams."""
from pathlib import Path
import draw_lecture1_figures as d
from build_lecture18_book import SWAP,SCALE,ADD1,ADD2,ADDSUM,ELIM,ELIM_U,PIVOT,PIVOT_U,SINGULAR,PROD_A,PROD_B,PROD_AB

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-18/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def dm(x,y,rows,cell=65,size=32,color=GREEN):
 width=len(rows[0])*cell+14;height=len(rows)*41+6
 b=line(x,y,x,y+height,color,1.8)+line(x+width,y,x+width,y+height,color,1.8)
 for i,row in enumerate(rows):
  for j,v in enumerate(row):b+=text(x+7+cell*(j+.5),y+32+i*41,str(v),size,color,'middle')
 return b

def finish(name,title,b,height=740,desc=None):save(name,title,desc or title,b,height)

def square():
 b=heading('DETERMINANT · A SCALAR ASSOCIATED WITH A SQUARE MATRIX')
 b+=matrix(100,170,[['a₁₁','a₁₂','a₁₃'],['a₂₁','a₂₂','a₂₃'],['a₃₁','a₃₂','a₃₃']],cell=72,size=31)
 b+=line(375,236,505,236,BLUE,2,arrow=True)+text(440,204,'det',25,BLUE,'middle')
 b+=text(625,248,'one number',32,GOLD,'middle')
 b+=c(438,'det A = 0 ⇔ A is singular',34)
 b+=c(538,'det A ≠ 0 ⇔ A is invertible',34,BLUE)
 b+=rule(590)+c(666,'The lecture derives this test from elimination.',25,MUTED)
 finish('01-square-matrix.svg','The determinant tests invertibility of a square matrix',b)

def identity():
 b=heading('PROPERTIES 1 AND 2 · NORMALIZE, THEN REVERSE SIGN UNDER EXCHANGE')
 b+=dm(125,145,[[1,0],[0,1]])+dm(520,145,SWAP,color=BLUE)
 b+=line(315,188,470,188,GOLD,2,arrow=True)+text(395,125,'exchange rows',23,GOLD,'middle')
 b+=text(200,328,'det I₂ = 1',32,GREEN,'middle')+text(590,328,'det P = −1',32,BLUE,'middle')
 b+=rule(395)+c(495,'s exchanges ⇒ det P = (−1)ˢ',34,GOLD)
 b+=c(586,'Even: +1. Odd: −1.',32)
 b+=c(683,'The parity is independent of the chosen exchange sequence.',24,MUTED)
 finish('02-identity-and-exchange.svg','Identity determinant and row-exchange sign',b)

def scaling():
 b=heading('PROPERTY 3A · SCALE ONE ROW AND KEEP EVERY OTHER ROW FIXED')
 b+=dm(115,150,SCALE)+dm(510,150,[[5,10],[3,4]],color=BLUE)
 b+=line(305,194,460,194,GOLD,2,arrow=True)+text(390,125,'R₁ ← 5R₁',25,GOLD,'middle')
 b+=text(190,338,'det = −2',32,GREEN,'middle')+text(590,338,'det = −10',32,BLUE,'middle')
 b+=rule(400)+c(491,'One scaled row ⇒ one factor of 5.',32,GOLD)
 b+=c(583,'All n rows scaled by t ⇒ factor tⁿ.',31)
 b+=c(684,'Numerical illustration added; the symbolic rule is Property 3A.',23,MUTED)
 finish('03-one-row-scaling.svg','Scaling a single row contributes a single factor',b)

def addition():
 b=heading('PROPERTY 3B · SPLIT THE CHANGED ROW, COPY THE OTHERS')
 for x,rows,color in [(70,ADDSUM,GREEN),(325,ADD1,BLUE),(580,ADD2,GOLD)]:b+=dm(x,150,rows,cell=55,size=33,color=color)
 b+=text(250,204,'=',34,MUTED)+text(505,204,'+',34,MUTED)
 b+=c(348,'10 = −1 + 11',36)
 b+=c(445,'Every second row is (2, 3).',30,BLUE)+rule(493)
 b+=c(569,'det(I₂ + I₂) = 4',32,GOLD)
 b+=c(635,'det I₂ + det I₂ = 2',32)
 b+=c(711,'Numerical examples added: whole-matrix additivity fails.',23,MUTED)
 finish('04-one-row-addition.svg','One-row additivity and a whole-matrix counterexample',b,height=760)

def equal():
 b=heading('PROPERTY 4 · EXCHANGING EQUAL ROWS LEAVES THE MATRIX UNCHANGED')
 b+=dm(245,135,[['a','b'],['a','b']],cell=135,size=35)
 b+=c(366,'Same matrix ⇒ same determinant D.',30)
 b+=c(468,'One exchange ⇒ determinant −D.',30,BLUE)
 b+=rule(524)+c(607,'D = −D ⇒ D = 0',39,GOLD)
 b+=c(696,'The proof works for two equal rows in any positions.',24,MUTED)
 finish('05-equal-rows.svg','Equal rows force a zero determinant',b)

def replacement():
 b=heading('PROPERTY 5 · ROW REPLACEMENT ADDS A ZERO DETERMINANT TERM')
 b+=c(122,'D(new) = D(old) − ℓ D(repeated rows)',30)
 b+=c(212,'D(repeated rows) = 0',31,BLUE)+rule(267)
 b+=dm(120,330,ELIM)+dm(510,330,ELIM_U,color=BLUE)
 b+=line(310,374,460,374,GOLD,2,arrow=True)+text(390,305,'R₂ ← R₂ − 3R₁',22,GOLD,'middle')
 b+=c(548,'Both determinants are 4.',32)
 b+=c(631,'Keep row i unchanged; replace a different row k.',27,BLUE)
 b+=c(708,'Numerical illustration added; no row scaling or exchange occurs.',22,MUTED)
 finish('06-row-replacement.svg','Elimination by row replacement preserves the determinant',b,height=760)

def zerorow():
 b=heading('PROPERTY 6 · THE SCALING RULE INCLUDES THE FACTOR ZERO')
 b+=dm(250,145,[[0,0],['c','d']],cell=135,size=36)
 b+=c(368,'det(…, 0·r, …) = 0·det(…, r, …)',32)
 b+=c(469,'= 0',44,BLUE)+rule(525)
 b+=c(608,'Alternative: D = 5D ⇒ D = 0.',31,GOLD)
 b+=c(693,'Multiplying an already zero row by 5 leaves it unchanged.',23,MUTED)
 finish('07-zero-row.svg','A zero row gives zero determinant',b)

def triangular():
 b=heading('PROPERTY 7 · ONLY THE DIAGONAL ENTRIES CONTRIBUTE')
 b+=dm(205,130,[['d₁','u₁₂','u₁₃'],[0,'d₂','u₂₃'],[0,0,'d₃']],cell=120,size=33)
 b+=c(387,'det U = d₁d₂d₃',38)
 b+=c(488,'U → diagonal D → factors × det I',30,BLUE)
 b+=c(591,'Row replacements; then one factor from each row.',26,GOLD)
 b+=c(693,'The triangular product remains valid if a diagonal entry is zero.',23,MUTED)
 finish('08-triangular-product.svg','A triangular determinant is the diagonal product',b)

def pivots():
 b=heading('PIVOT PRODUCT · ONE ROW EXCHANGE REVERSES THE FINAL SIGN')
 b+=text(180,112,'A',31,GREEN,'middle')+matrix(70,155,PIVOT,cell=65,size=31)
 b+=text(590,112,'U',31,BLUE,'middle')+matrix(440,155,PIVOT_U,cell=90,size=29,color=BLUE)
 b+=line(305,220,400,220,GOLD,2,arrow=True)
 b+=c(392,'R₁ ↔ R₂; R₃ ← R₃ − 2R₁',29)
 b+=c(475,'R₃ ← R₃ + (5/2)R₂',29,BLUE)
 b+=c(566,'det U = 1·2·(−11/2) = −11',32,GOLD)
 b+=c(644,'det A = −det U = 11',35)
 b+=c(713,'Added example; only row replacements follow the one exchange.',22,MUTED)
 finish('09-pivots-and-sign.svg','Track the sign in an exact elimination example',b,height=760)

def singular():
 b=heading('PROPERTY 8 · ELIMINATION HAS TWO POSSIBLE OUTCOMES')
 b+=c(115,'Square A',35)
 b+=line(365,155,215,225,GREEN,2,arrow=True)+line(435,155,585,225,BLUE,2,arrow=True)
 for x,rows,color in [(210,['n nonzero pivots','det A ≠ 0','A is invertible'],GREEN),(590,['Fewer than n pivots','det A = 0','A is singular'],BLUE)]:
  for y,s in zip([280,370,460],rows):b+=text(x,y,s,29,color,'middle')
 b+=rule(520)+c(602,'A zero row appears in the singular case.',29,GOLD)
 b+=c(692,'Row exchanges affect signs, never whether a determinant is zero.',23,MUTED)
 finish('10-singular-or-invertible.svg','Determinant zero is exactly the singular case',b)

def twobytwo():
 b=heading('DERIVE ad − bc · FIRST ASSUME a ≠ 0')
 b+=matrix(90,155,[['a','b'],['c','d']],cell=80,size=34)
 b+=matrix(430,155,[['a','b'],[0,'d−cb/a']],cell=135,size=31,color=BLUE)
 b+=line(310,200,390,200,GOLD,2,arrow=True)
 b+=c(368,'R₂ ← R₂ − (c/a)R₁',32)
 b+=c(470,'det A = a(d − cb/a)',35,BLUE)
 b+=c(562,'= ad − bc',40,GOLD)
 b+=rule(615)+c(688,'If a = 0, exchange rows or use the singular case.',25,MUTED)
 finish('11-two-by-two-formula.svg','The two-by-two formula follows from elimination',b)

def product():
 b=heading('PROPERTY 9 · THE DETERMINANT IS MULTIPLICATIVE')
 b+=c(115,'det(AB) = det A · det B',36)
 for x,label,rows,color in [(55,'A',PROD_A,GREEN),(315,'B',PROD_B,BLUE),(575,'AB',PROD_AB,GOLD)]:
  b+=text(x+70,215,label,30,color,'middle')+matrix(x,255,rows,cell=65,size=32,color=color)
 b+=text(245,310,'×',34,MUTED)+text(505,310,'=',34,MUTED)
 b+=c(482,'det A = 3; det B = 8',32)
 b+=c(577,'det(AB) = 48 − 24 = 24',33,GOLD)
 b+=c(688,'Numerical illustration added; A and B have the same square size.',23,MUTED)
 finish('12-product-rule.svg','A concrete check of multiplicativity',b)

def inverse():
 b=heading('INVERSE CONSEQUENCE · THE PRODUCT WITH A HAS DETERMINANT ONE')
 b+=c(115,'det(A⁻¹) det A = det I = 1',34)
 b+=c(213,'det(A⁻¹) = 1/det A',37,BLUE)+rule(266)
 b+=text(200,330,'A',29,GREEN,'middle')+matrix(125,370,[[2,0],[0,3]],cell=65,size=33)
 b+=text(590,330,'A⁻¹',29,BLUE,'middle')+matrix(510,370,[['1/2',0],[0,'1/3']],cell=75,size=32,color=BLUE)
 b+=text(200,554,'det = 6',32,GREEN,'middle')+text(590,554,'det = 1/6',32,BLUE,'middle')
 b+=c(680,'Invertibility is required: no reciprocal when det A = 0.',25,MUTED)
 finish('13-inverse-rule.svg','The determinant of the inverse is the reciprocal',b)

def scaling_volume():
 b=heading('TWO DIFFERENT OPERATIONS · MATRIX PRODUCT VERSUS ROW SCALING')
 b+=c(113,'det(A²) = (det A)²',35)
 b+=c(211,'det(2A) = 2ⁿ det A',35,BLUE)+rule(258)
 def box(x,y,s,color):
  dx,dy=s*5/14,-s*9/35
  pts=[(x,y),(x+s,y),(x+s,y-s),(x,y-s)]
  b=''
  for p,q in zip(pts,pts[1:]+pts[:1]):b+=line(*p,*q,color,2)
  for p in pts:b+=line(*p,p[0]+dx,p[1]+dy,color,2)
  for i,j in [(1,2),(2,3)]:b+=line(pts[i][0]+dx,pts[i][1]+dy,pts[j][0]+dx,pts[j][1]+dy,color,2)
  return b
 b+=box(145,490,70,GREEN)+box(480,490,140,BLUE)
 b+=text(195,566,'Volume 1',29,GREEN,'middle')+text(565,566,'Volume 8',29,BLUE,'middle')
 b+=c(641,'Double each side ⇒ 2·2·2 = 8.',30,GOLD)
 b+=c(711,'Illustrative boxes; the volume-scaling analogy follows the lecture.',23,MUTED)
 finish('14-scaling-and-powers.svg','Whole-matrix doubling contributes one factor per row',b,height=760)

def columns():
 b=heading('PROPERTY 10 · TRANSPOSE, APPLY A ROW RULE, TRANSPOSE BACK')
 b+=c(115,'det(Aᵀ) = det A',38)
 b+=matrix(100,175,[['a','b'],['c','d']],cell=80,size=34)+matrix(520,175,[['a','c'],['b','d']],cell=80,size=34,color=BLUE)
 b+=line(320,221,465,221,GOLD,2,arrow=True)+text(392,191,'transpose',25,GOLD,'middle')
 b+=c(396,'Row exchanges ↔ column exchanges',30)
 b+=c(486,'Row scaling ↔ column scaling',30,BLUE)
 b+=c(576,'Row replacement ↔ column replacement',30,GOLD)
 b+=c(685,'A zero column, like a zero row, forces determinant zero.',24,MUTED)
 finish('15-transpose-and-columns.svg','The transpose identity transfers every row rule to columns',b)

def transposeproof():
 b=heading('TRANSPOSE PROOF · TRIANGULAR FACTORS RETAIN THE SAME DIAGONALS')
 b+=c(123,'A = LU',38)
 b+=c(218,'Aᵀ = UᵀLᵀ',38,BLUE)+rule(274)
 b+=c(358,'det L = det Lᵀ = 1',33)
 b+=c(448,'det U = det Uᵀ = ∏ᵢdᵢ',33,BLUE)
 b+=c(546,'⇒ det A = det Aᵀ',38,GOLD)
 b+=c(644,'With exchanges: A = PᵀLU; Aᵀ = UᵀLᵀP.',27)
 b+=c(711,'The text completes the pivoted and singular cases.',23,MUTED)
 finish('16-transpose-proof.svg','LU explains the transpose determinant identity',b,height=760)

def parity():
 b=heading('PERMUTATION PARITY · EVERY EXCHANGE REVERSES THE SIGN')
 for x,order,label,color in [(145,'(1, 2, 3)','0 inversions',GREEN),(400,'(2, 1, 3)','1 inversion',BLUE),(655,'(3, 1, 2)','2 inversions',GOLD)]:
  b+=text(x,164,order,32,color,'middle')+text(x,241,label,25,color,'middle')
 b+=line(245,156,300,156,MUTED,2,arrow=True)+line(500,156,555,156,MUTED,2,arrow=True)
 b+=c(360,'Adjacent exchange ⇒ inversion parity flips.',29)
 b+=c(465,'Any exchange = an odd number of adjacent ones.',27,BLUE)
 b+=c(570,'det P = (−1)ˢ',39,GOLD)
 b+=c(645,'All exchange sequences give the same sign.',28)
 b+=c(715,'Inversion-count explanation added to the closing discussion.',23,MUTED)
 finish('17-permutation-parity.svg','Inversion parity makes the permutation sign well-defined',b,height=760)

def main():
 for f in [square,identity,scaling,addition,equal,replacement,zerorow,triangular,pivots,singular,twobytwo,product,inverse,scaling_volume,columns,transposeproof,parity]:f()
 print(f'Redrew 17 Lecture 18 figures in {d.OUT}')

if __name__=='__main__':main()
