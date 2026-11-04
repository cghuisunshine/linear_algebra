#!/usr/bin/env python3
"""Recreate Lecture 17's orthonormal examples and Gram–Schmidt construction."""
from pathlib import Path
import draw_lecture1_figures as d
from build_lecture17_book import PERM,H2,H4,RECT,COMPLETE,EXAMPLE

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-17/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def finish(name,title,b,desc=None,height=740):save(name,title,desc or title,b,height)
def formulas(name,title,label,rows,foot):
 b=heading(label)
 for i,s in enumerate(rows):b+=c(135+i*105,s,32,[GREEN,BLUE,GOLD][i%3])
 b+=rule(610)+c(680,foot,24,MUTED)
 finish(name,title,b)

def definition():
 b=heading('ORTHONORMAL · PERPENDICULAR DIRECTIONS OF LENGTH ONE')
 o=(400,395)
 b+=line(175,395,625,395,MUTED,1)+line(400,570,400,155,MUTED,1)
 b+=line(*o,564,272,GREEN,3,arrow=True)+line(*o,277,231,BLUE,3,arrow=True)
 # Both vectors have length 205; dot product is zero.
 b+=dot(*o,INK,4)+text(580,265,'q₁',29,GREEN)+text(227,218,'q₂',29,BLUE)
 b+=c(110,'qᵢᵀqⱼ = 0 (i ≠ j); qᵢᵀqᵢ = 1',32)
 b+=c(630,'Orthogonal + normalized = orthonormal',30,GOLD)
 b+=c(695,'The zero vector cannot be a unit basis vector.',24,MUTED)
 finish('01-orthonormal-definition.svg','Unit vectors with zero cross-product',b)

def gram():
 b=heading('THE GRAM MATRIX · EVERY ENTRY IS A COLUMN DOT PRODUCT')
 b+=c(125,'Q = [q₁  q₂  ···  qₙ]',36)
 b+=text(125,295,'QᵀQ =',35,GREEN)+matrix(340,225,[['1','0','···','0'],['0','1','···','0'],['⋮','⋮','⋱','⋮'],['0','0','···','1']],cell=65,size=30)
 b+=c(490,'Q: m × n; QᵀQ: n × n',32,BLUE)
 b+=c(581,'Qc = 0 ⇒ c = QᵀQc = 0',31,GOLD)
 b+=c(682,'Independent columns; ‖Qc‖ = ‖c‖.',29)
 finish('02-identity-gram.svg','Orthonormal columns have identity Gram matrix',b)

def shapes():
 b=heading('MATRIX SHAPE · THE TWO PRODUCTS HAVE DIFFERENT SIZES')
 for x,title,color in [(210,'Square Q',GREEN),(590,'Tall Q',BLUE)]:b+=text(x,125,title,33,color,'middle')
 b+=text(210,235,'QᵀQ = Iₙ',31,GREEN,'middle')+text(590,235,'QᵀQ = Iₙ',31,BLUE,'middle')
 b+=text(210,345,'QQᵀ = Iₙ',31,GREEN,'middle')+text(590,345,'QQᵀ = P',31,BLUE,'middle')
 b+=text(210,455,'Q⁻¹ = Qᵀ',31,GREEN,'middle')+text(590,455,'rank P = n < m',29,BLUE,'middle')
 b+=rule(525)+c(607,'P projects onto C(Q) ⊆ Rᵐ.',32,GOLD)+c(684,'Only the square case fills the whole ambient space.',24,MUTED)
 finish('03-square-versus-rectangular.svg','Square inverse versus rectangular projection',b)

def permutation():
 b=heading('PERMUTATION MATRIX · REORDER THE COORDINATE DIRECTIONS')
 b+=text(180,233,'Q =',36,GREEN)+matrix(300,160,PERM,cell=65,size=34)
 b+=c(405,'Qe₁ = e₂; Qe₂ = e₃; Qe₃ = e₁',31,BLUE)
 b+=c(508,'Qᵀ reverses the same permutation.',29)
 b+=rule(565)+c(647,'QᵀQ = QQᵀ = I₃',36,GOLD)
 finish('04-permutation.svg','Coordinate permutations preserve orthonormality',b)

def planar():
 b=heading('TWO PLANAR EXAMPLES · PAY ATTENTION TO SIGNS AND LENGTHS')
 b+=c(105,'Rotation',28,BLUE)
 b+=matrix(170,145,[['cos θ','−sin θ'],['sin θ','cos θ']],cell=220,size=30,color=BLUE)
 b+=c(290,'Unit columns; determinant +1.',27,BLUE)+rule(335)
 b+=text(120,460,'Q = 1/√2',31,GREEN)+matrix(365,395,H2,cell=80,size=34)
 b+=c(567,'H₂ᵀH₂ = 2I₂ ⇒ QᵀQ = I₂',31)
 b+=c(665,'This symmetric sign example is a reflection: det Q = −1.',23,MUTED)
 finish('05-two-dimensional-examples.svg','Rotation and normalized sign reflection',b)

def hadamard():
 b=heading('FOUR SIGN COLUMNS · TWO MATCHES AND TWO MISMATCHES')
 b+=text(80,240,'H₄ =',34,GREEN)+matrix(230,140,H4,cell=80,size=33)
 b+=c(410,'H₄ = [H₂ H₂; H₂ −H₂]',32,BLUE)
 b+=c(505,'H₄ᵀH₄ = 4I₄',36,GOLD)
 b+=c(596,'Q = H₄/2 ⇒ QᵀQ = I₄',32)
 b+=c(685,'Each column has four entries ±1 and length 2.',25,MUTED)
 finish('06-four-by-four-pattern.svg','A normalized four-by-four Hadamard matrix',b)

def rectangular():
 b=heading('TWO UNIT COLUMNS IN R³ · ADD A THIRD TO COMPLETE THE BASIS')
 b+=text(135,105,'Rectangular Q',28,GREEN)+text(465,105,'Completed Q̃',28,BLUE)
 b+=text(40,238,'1/3',30,GREEN)+matrix(110,160,RECT,cell=65,size=32)
 b+=text(375,238,'1/3',30,BLUE)+matrix(445,160,COMPLETE,cell=65,size=32,color=BLUE)
 b+=c(408,'Each numerator column has squared length 9.',28)
 b+=c(497,'Cross-products: 0, 0, 0.',31,BLUE)
 b+=c(586,'Two columns span a plane; three span R³.',29,GOLD)
 b+=c(681,'The identity QᵀQ has size equal to the number of columns.',23,MUTED)
 finish('07-rectangular-example.svg','A plane basis and its orthonormal completion',b)

def projector():
 b=heading('THE PLANE PROJECTOR · THE REVERSE PRODUCT IS NOT I₃')
 b+=c(120,'P = QQᵀ',38)
 b+=text(130,298,'P = 1/9',32,GREEN)+matrix(340,220,[[5,4,-2],[4,5,2],[-2,2,8]],cell=75,size=32)
 b+=c(458,'Pq₁ = q₁; Pq₂ = q₂',31,BLUE)
 b+=c(550,'Pn = 0 for n = (2, −2, 1)ᵀ',30,GOLD)
 b+=c(651,'Pᵀ = P; P² = P; rank P = 2',31)
 b+=c(706,'Explicit product added for the preceding rectangular example.',22,MUTED)
 finish('08-orthonormal-projector.svg','The explicit rank-two orthogonal projector',b,height=760)

def start():
 b=heading('GRAM–SCHMIDT · KEEP THE FIRST DIRECTION, THEN REMOVE OVERLAP')
 o=(180,440);a=(490,440);tip=(490,180)
 b+=line(*o,*a,GREEN,3,arrow=True)+line(*o,*tip,GOLD,3,arrow=True)
 b+=line(*a,*tip,BLUE,3,arrow=True)
 b+=text(300,482,'a = u₁',30,GREEN)+text(315,270,'b',31,GOLD)+text(515,320,'u₂',31,BLUE)
 b+=c(115,'u₁ = a; q₁ = a/‖a‖',34)
 b+=c(585,'The blue remainder is perpendicular to a.',29,BLUE)
 b+=c(674,'Illustrative geometry; the original inputs are independent.',23,MUTED)
 finish('10-gram-schmidt-start.svg','Subtract the parallel part to create a perpendicular remainder',b)

def numeric():
 b=heading('WORKED EXAMPLE · SUBTRACT ONE COPY OF THE FIRST COLUMN')
 for x,label,values,color in [(100,'a = u₁',[[1],[1],[1]],GREEN),(340,'b',[[1],[0],[2]],GOLD),(570,'u₂ = b − a',[[0],[-1],[1]],BLUE)]:
  b+=text(x+40,120,label,28,color,'middle')+matrix(x,160,values,cell=75,size=33,color=color)
 b+=c(412,'aᵀb = 3; aᵀa = 3',33)
 b+=c(514,'u₂ = b − (3/3)a = b − a',33,BLUE)
 b+=c(621,'u₁ᵀu₂ = 0 − 1 + 1 = 0',32,GOLD)
 b+=c(697,'The perpendicular columns still have lengths √3 and √2.',24,MUTED)
 finish('13-numerical-example.svg','The lecture’s two-column Gram–Schmidt calculation',b)

def normalized():
 b=heading('NORMALIZE EACH OUTPUT · DIVIDE BY LENGTH, NOT SQUARED LENGTH')
 b+=text(110,253,'Q =',36,GREEN)+matrix(240,180,[['1/√3','0'],['1/√3','−1/√2'],['1/√3','1/√2']],cell=180,size=32)
 b+=c(438,'‖q₁‖² = 3/3 = 1',32,BLUE)
 b+=c(524,'‖q₂‖² = 2/2 = 1',32,GOLD)
 b+=c(610,'q₁ᵀq₂ = (0 − 1 + 1)/√6 = 0',30)
 b+=c(700,'Q is three-by-two; QᵀQ = I₂.',28,MUTED)
 finish('14-normalized-example.svg','The normalized numerical orthonormal basis',b,height=755)

def sameplane():
 b=heading('THE SAME PLANE · CHANGING THE BASIS DOES NOT CHANGE THE PROJECTOR')
 b+=c(115,'a = u₁; b = u₁ + u₂',33)
 b+=c(205,'C(A) = C(Q)',38,BLUE)
 b+=c(300,'P = A(AᵀA)⁻¹Aᵀ = QQᵀ',32,GOLD)
 b+=text(125,455,'P = 1/6',32,GREEN)+matrix(340,380,[[2,2,2],[2,5,-1],[2,-1,5]],cell=75,size=32)
 b+=c(601,'n = (−2, 1, 1)ᵀ; P = I − nnᵀ/6',29)
 b+=c(693,'Explicit common projector added for the worked example.',23,MUTED)
 finish('15-same-plane.svg','The original and orthonormal bases give the same projector',b)

def qr():
 b=heading('A = QR · EACH COLUMN OF R RECONSTRUCTS ONE ORIGINAL COLUMN')
 b+=text(160,100,'A',30,GOLD,'middle')+matrix(85,140,EXAMPLE,cell=65,size=31,color=GOLD)
 b+=text(290,220,'=',35,MUTED)
 b+=text(455,100,'Q',30,GREEN,'middle')+matrix(340,140,[['1/√3','0'],['1/√3','−1/√2'],['1/√3','1/√2']],cell=115,size=26)
 b+=text(695,100,'R',30,BLUE,'middle')+matrix(615,160,[['√3','√3'],['0','√2']],cell=65,size=29,color=BLUE)
 b+=c(404,'a = √3 q₁',33)
 b+=c(496,'b = √3 q₁ + √2 q₂',33,BLUE)
 b+=c(588,'R = QᵀA',36,GOLD)
 b+=c(688,'Numerical R completes the lecture’s symbolic factorization.',23,MUTED)
 finish('16-numerical-qr.svg','The exact thin QR factorization of the example',b)

def triangular():
 b=heading('UPPER TRIANGULAR R · THE jTH COLUMN USES ONLY THE FIRST j DIRECTIONS')
 b+=text(105,237,'R =',35,GREEN)+matrix(230,145,[['r₁₁','r₁₂','r₁₃','···'],['0','r₂₂','r₂₃','···'],['0','0','r₃₃','···'],['⋮','⋮','⋮','⋱']],cell=105,size=31)
 b+=c(438,'rᵢⱼ = qᵢᵀaⱼ; rᵢⱼ = 0 if i > j',31,BLUE)
 b+=c(536,'rⱼⱼ = ‖uⱼ‖ > 0',34,GOLD)
 b+=c(623,'A: m × n; Q: m × n; R: n × n',29)
 b+=c(701,'Independent inputs give nonzero residuals and an invertible R.',23,MUTED)
 finish('17-triangular-factor.svg','Why Gram–Schmidt gives an upper triangular factor',b,height=755)

def main():
 for f in [definition,gram,shapes,permutation,planar,hadamard,rectangular,projector,start,numeric,normalized,sameplane,qr,triangular]:f()
 formulas('09-coordinates-and-projection.svg','Dot products give coordinates and projected components','ORTHONORMAL COORDINATES · NO COUPLED SYSTEM TO SOLVE',['x̂ = Qᵀb','x̂ᵢ = qᵢᵀb','p = Σᵢ qᵢ(qᵢᵀb)','Qᵀ(b − p) = 0'],'A scalar coordinate times a unit vector gives a vector component.')
 formulas('11-remove-projection.svg','The second Gram–Schmidt direction is a projection error','SECOND DIRECTION · REMOVE THE COMPONENT ALONG u₁',['u₂ = b − u₁(u₁ᵀb)/(u₁ᵀu₁)','u₁ᵀu₂ = u₁ᵀb − u₁ᵀb = 0','q₂ = u₂/‖u₂‖','span{a,b} = span{q₁,q₂}'],'Independence ensures u₂ ≠ 0, so normalization is possible.')
 formulas('12-third-direction.svg','Remove projections onto the two orthogonal outputs','THIRD DIRECTION · SUBTRACT ALONG PERPENDICULAR AXES',['u₃ = c − q₁(q₁ᵀc) − q₂(q₂ᵀc)','q₁ᵀu₃ = 0; q₂ᵀu₃ = 0','q₃ = u₃/‖u₃‖','Continue through all independent columns.'],'Use the orthogonal outputs, not the original overlapping directions.')
 print(f'Redrew 17 Lecture 17 figures in {d.OUT}')

if __name__=='__main__':main()
