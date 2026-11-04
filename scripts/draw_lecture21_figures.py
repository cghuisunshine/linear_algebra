#!/usr/bin/env python3
"""Draw Lecture 21's eigenvector geometry, determinant equations, and eigenspaces."""
from pathlib import Path
from html import escape
from math import hypot
import json
import draw_lecture1_figures as d
from build_lecture21_book import P,SWAP,A,XPLUS,XMINUS,Q,J,M,SUM,PRODUCT

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-21/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=760,desc=None):save(name,title,desc or title,b,height)
def polygon(points,color,opacity=.08):return '<polygon points="'+' '.join(f'{x},{y}' for x,y in points)+f'" fill="{color}" fill-opacity="{opacity}" stroke="{color}" stroke-width="1.3"/>'

def definition():
 b=heading('EIGENVECTOR · A NONZERO INPUT WHOSE OUTPUT IS A SCALAR MULTIPLE')
 b+=c(115,'Ax = λx; x ≠ 0',39)
 for ox,oy,dx,dy,lam in [(140,385,80,-40,2),(600,385,70,-50,-1)]:
  b+=line(ox-100,oy-100*dy/dx,ox+180,oy+180*dy/dx,MUTED,1)
  b+=line(ox,oy,ox+lam*dx,oy+lam*dy,BLUE,3,arrow=True)
  b+=line(ox,oy,ox+dx,oy+dy,GREEN,3,arrow=True)+dot(ox,oy,INK,4)
  b+=text(ox+dx+10,oy+dy+28,'x',29,GREEN)
 b+=text(325,278,'Ax = 2x',29,BLUE)+text(482,471,'Ax = −x',29,BLUE)
 b+=text(230,531,'λ = 2',31,GREEN,'middle')+text(600,531,'λ = −1',31,BLUE,'middle')
 b+=rule(581)+c(655,'Positive: same direction. Negative: reversed.',28,GOLD)
 b+=c(727,'λ = 0 is allowed; x = 0 is excluded.',26,MUTED)
 finish('01-eigenvector-definition.svg','An eigenvector remains on the same real line',b)

def zero():
 b=heading('ZERO EIGENVALUE · THE OLD NULLSPACE BECOMES AN EIGENSPACE')
 b+=c(123,'Ax = 0x = 0',40)
 b+=c(230,'x ∈ N(A), x ≠ 0',35,BLUE)+rule(287)
 for y,s,col in [(384,'A singular',GREEN),(473,'⇔ N(A) contains a nonzero vector',BLUE),(562,'⇔ 0 is an eigenvalue',GOLD)]:b+=c(y,s,32,col)
 b+=c(704,'The eigenspace includes 0; eigenvectors do not.',27,MUTED)
 finish('02-zero-eigenvalue.svg','Zero eigenvalues are exactly singularity',b)

def projection():
 b=heading('ORTHOGONAL PLANE PROJECTION · KEEP IN-PLANE VECTORS, REMOVE THE NORMAL')
 o=(360,375);point=lambda s,t:(o[0]+180*s-110*t,o[1]+30*s+70*t)
 b+=polygon([point(-.85,-.85),point(.85,-.85),point(.85,.85),point(-.85,.85)],GREEN)
 for end,col in [(point(1,0),GREEN),(point(0,1),BLUE),((360,165),GOLD)]:b+=line(*o,*end,col,3,arrow=True)
 b+=dot(*o,INK,4)+text(560,411,'e₁',29,GREEN)+text(214,473,'e₂',29,BLUE)+text(333,150,'e₃',29,GOLD)
 b+=c(108,'P = diag(1,1,0)',34)
 b+=c(584,'Px = x in the plane: λ = 1.',32)
 b+=c(669,'Px = 0 on the normal: λ = 0.',32,GOLD)
 b+=c(732,'Added coordinate example; the picture is a projected view.',23,MUTED)
 b+=meta('projection-example',dict(matrix=P,origin=o,projectedBasis=[[180,30],[-110,70],[0,-210]],eigenvalues=[1,1,0]))
 finish('03-projection-eigenvectors.svg','A plane projector has eigenvalues one and zero',b)

def swap():
 b=heading('SWAP THE COORDINATES · TWO PERPENDICULAR EIGENVECTOR LINES')
 b+=matrix(325,80,SWAP,cell=65,size=31)
 o=(400,395)
 b+=line(190,605,610,185,MUTED,1)+line(190,185,610,605,MUTED,1)
 for end,col in [((520,275),GREEN),((280,275),BLUE),((520,515),GOLD)]:b+=line(*o,*end,col,3,arrow=True)
 b+=dot(*o,INK,4)
 b+=text(547,254,'x₁=(1,1)',26,GREEN)+text(248,253,'x₂=(−1,1)',26,BLUE,'end')
 b+=text(548,542,'Sx₂=−x₂',26,GOLD)
 b+=c(665,'Sx₁ = x₁; Sx₂ = −x₂',33)
 b+=c(730,'Eigenvalues +1 and −1; eigenvectors are nonzero.',24,MUTED)
 b+=meta('swap-directions',dict(origin=o,vectors=[[120,-120],[-120,-120]],outputSecond=[120,120]))
 finish('04-swap-eigenvectors.svg','The swap matrix fixes one line and reverses another',b)

def trace():
 b=heading('TRACE · THE DIAGONAL SUM EQUALS THE EIGENVALUE SUM')
 b+=c(124,'tr A = a₁₁ + a₂₂ + ··· + aₙₙ',35)
 b+=c(235,'= λ₁ + λ₂ + ··· + λₙ',35,BLUE)+rule(291)
 b+=text(140,433,'S =',34,GREEN)+matrix(270,365,SWAP,cell=80,size=34)
 b+=c(567,'0 + 0 = 1 + (−1)',38,GOLD)
 b+=c(672,'Count repeated eigenvalues with multiplicity.',28)
 b+=c(733,'This does not count independent eigenvectors.',24,MUTED)
 finish('05-trace.svg','The trace adds the eigenvalues with algebraic multiplicity',b)

def characteristic():
 b=heading('FIND THE EIGENVALUES · NONZERO NULLSPACE MEANS SINGULAR MATRIX')
 for y,s,col in [(115,'Ax = λx, x ≠ 0',GREEN),(215,'(A − λI)x = 0',BLUE),(315,'det(A − λI) = 0',GOLD)]:b+=c(y,s,36,col)
 b+=rule(368)
 b+=matrix(200,425,[['a−λ','b'],['c','d−λ']],cell=190,size=34)
 b+=c(629,'Subtract λ from the diagonal entries only.',29)
 b+=c(720,'Solve this polynomial for λ before finding x.',26,MUTED)
 finish('06-characteristic-equation.svg','The eigenvalue condition is det A minus lambda I equals zero',b)

def nullspace():
 b=heading('TWO STEPS · A POLYNOMIAL FIRST, THEN A NULLSPACE FOR EACH ROOT')
 for x,title,formula,col in [(210,'1 · Find λ','det(A−λI) = 0',GREEN),(590,'2 · Find x','(A−λI)x = 0',BLUE)]:
  b+=text(x,170,title,31,col,'middle')+text(x,285,formula,30,col,'middle')
 b+=line(325,348,475,348,GOLD,2,arrow=True)
 b+=c(460,'Eλ = N(A − λI)',38)
 b+=c(559,'A basis of Eλ gives independent eigenvectors.',28,BLUE)
 b+=rule(614)+c(695,'Keep the whole eigenspace; exclude 0 as an eigenvector.',24,MUTED)
 finish('07-eigenspace-nullspace.svg','Once lambda is known, eigenvectors come from row reduction',b)

def symmetric():
 b=heading('REAL SYMMETRIC EXAMPLE · REAL EIGENVALUES, PERPENDICULAR DIRECTIONS')
 b+=matrix(95,165,A,cell=75,size=35)
 o=(560,355)
 b+=line(*o,660,255,GREEN,3,arrow=True)+line(*o,460,255,BLUE,3,arrow=True)+dot(*o,INK,4)
 b+=text(210,338,'Aᵀ = A',33,GREEN,'middle')
 b+=text(680,240,'(1,1)',25,GREEN,'middle')+text(445,238,'(−1,1)',25,BLUE,'middle')
 b+=c(492,'The eigenvalues will be 4 and 2.',33,GOLD)
 b+=c(590,'Distinct eigenvalues ⇒ perpendicular eigenvectors.',27)
 b+=c(709,'Symmetry guarantees real eigenvalues.',28,MUTED)
 finish('08-symmetric-example.svg','The symmetric two-by-two example has orthogonal eigendirections',b)

def quadratic():
 b=heading('CHARACTERISTIC QUADRATIC · THE TRACE AND DETERMINANT REAPPEAR')
 b+=matrix(190,105,[['3−λ',1],[1,'3−λ']],cell=190,size=32)
 for y,s,col in [(337,'(3−λ)² − 1 = λ² − 6λ + 8',GREEN),(441,'= (λ−4)(λ−2)',BLUE),(543,'λ₁ = 4; λ₂ = 2',GOLD)]:b+=c(y,s,34,col)
 b+=c(648,'Sum = 6 = tr A; product = 8 = det A.',29)
 b+=c(727,'In size two: λ² − (tr A)λ + det A.',26,MUTED)
 finish('09-characteristic-quadratic.svg','The characteristic equation has roots four and two',b)

def eigenlines():
 b=heading('TWO ROOTS · COMPUTE A SEPARATE NULLSPACE FOR EACH')
 for x,title,rows,vector,col in [(105,'λ = 4',[[-1,1],[1,-1]],XPLUS,GREEN),(510,'λ = 2',[[1,1],[1,1]],XMINUS,BLUE)]:
  b+=text(x+80,115,title,33,col,'middle')+matrix(x,160,rows,cell=70,size=34,color=col)
  b+=text(x+80,370,'Basis vector',25,col,'middle')+matrix(x+40,410,vector,cell=70,size=34,color=col)
 b+=c(602,'E₄ = span{(1,1)ᵀ}',32)
 b+=c(675,'E₂ = span{(−1,1)ᵀ}',32,BLUE)
 b+=c(734,'Every nonzero multiple stays in the same eigenspace.',23,MUTED)
 finish('10-eigenvector-lines.svg','The roots four and two have different eigenvector lines',b)

def shift():
 b=heading('ADD A SCALAR IDENTITY · THE DIRECTIONS STAY FIXED')
 b+=matrix(105,150,SWAP,cell=70,size=34)+matrix(510,150,A,cell=70,size=34,color=BLUE)
 b+=line(315,195,460,195,GOLD,2,arrow=True)+text(390,127,'+3I',30,GOLD,'middle')
 b+=text(185,355,'1, −1',34,GREEN,'middle')+text(590,355,'4, 2',34,BLUE,'middle')
 b+=c(475,'(A+cI)x = Ax + cx = (λ+c)x',32)
 b+=c(579,'Eigenvalue: λ → λ+c',34,BLUE)
 b+=c(677,'Eigenvector: the same x.',33,GOLD)
 b+=c(734,'Subtract cI to reverse the correspondence.',24,MUTED)
 finish('11-scalar-shift.svg','Adding cI shifts eigenvalues by c and preserves eigenspaces',b)

def general_sum():
 b=heading('GENERAL SUMS AND PRODUCTS · SHARING AN EIGENVECTOR IS AN EXTRA CONDITION')
 b+=text(200,105,'M: eigenvalues 1,2',27,GREEN,'middle')+matrix(125,150,M,cell=65,size=33)
 b+=text(590,105,'N: eigenvalues 1,−1',27,BLUE,'middle')+matrix(515,150,SWAP,cell=65,size=33,color=BLUE)
 b+=c(367,'M+N: λ² − 3λ + 1 = 0',33)
 b+=c(462,'MN: λ² − 2 = 0',33,BLUE)
 b+=c(563,'Knowing the eigenvalues alone is not enough.',28,GOLD)
 b+=c(661,'Ax = λx and Bx = αx must use the same x.',27)
 b+=c(732,'Numerical counterexample added to the lecture’s caution.',23,MUTED)
 finish('12-general-sum-caution.svg','Different eigenvectors prevent simple eigenvalue addition',b)

def quarterturn():
 b=heading('A REAL QUARTER-TURN · NO NONZERO REAL VECTOR REMAINS ON ITS LINE')
 b+=matrix(85,125,Q,cell=70,size=33)
 o=(430,445);u=(170,-60);v=(-60,-170)
 b+=line(265,445,665,445,MUTED,1)+line(430,590,430,230,MUTED,1)
 b+=line(*o,o[0]+u[0],o[1]+u[1],GREEN,3,arrow=True)+line(*o,o[0]+v[0],o[1]+v[1],BLUE,3,arrow=True)
 n=hypot(*u);start=(o[0]+95*u[0]/n,o[1]+95*u[1]/n);end=(o[0]+95*v[0]/n,o[1]+95*v[1]/n)
 b+=f'<path d="M{start[0]} {start[1]} A95 95 0 0 0 {end[0]} {end[1]}" stroke="{GOLD}" stroke-width="2" fill="none"/>'
 b+=dot(*o,INK,4)+text(620,380,'x',31,GREEN)+text(340,242,'Qx',31,BLUE)+text(480,317,'90°',25,GOLD)
 b+=c(648,'λ₁ + λ₂ = 0; λ₁λ₂ = 1',33)
 b+=c(730,'No pair of real numbers satisfies both conditions.',25,MUTED)
 b+=meta('quarter-turn-geometry',dict(origin=o,input=u,output=v))
 finish('13-quarter-turn.svg','The quarter-turn requires complex eigenvalues',b)

def complex_pairs():
 b=heading('COMPLEX ROOTS · THE SAME EQUATION WORKS OVER C')
 b+=c(117,'det(Q−λI) = λ² + 1 = 0',35)
 for x,title,vec,col in [(205,'λ = i',[[1],['−i']],GREEN),(590,'λ = −i',[[1],['i']],BLUE)]:
  b+=text(x,258,title,35,col,'middle')+matrix(x-45,310,vec,cell=75,size=35,color=col)
 b+=c(516,'Q(1,−i)ᵀ = i(1,−i)ᵀ',32)
 b+=c(604,'Q(1,i)ᵀ = −i(1,i)ᵀ',32,BLUE)
 b+=c(681,'Conjugate eigenvalues; conjugate eigenvectors.',27,GOLD)
 b+=c(737,'Eigenvectors are editorial completions of the lecture’s ±i roots.',22,MUTED)
 finish('14-complex-eigenpairs.svg','Complex eigenvectors accompany the roots plus and minus i',b,height=785)

def symmetry_types():
 b=heading('SYMMETRY TYPES · EXACT STRUCTURE GIVES THE GUARANTEE')
 for x,label,rows,col in [(125,'Aᵀ = A',A,GREEN),(510,'Qᵀ = −Q',Q,BLUE)]:
  b+=text(x+80,111,label,32,col,'middle')+matrix(x,155,rows,cell=70,size=33,color=col)
 b+=text(205,350,'Real eigenvalues',27,GREEN,'middle')+text(590,350,'Purely imaginary',27,BLUE,'middle')
 b+=rule(413)+c(503,'3I + εQ has eigenvalues 3 ± iε.',32,GOLD)
 b+=c(606,'It can be arbitrarily close to 3I.',30)
 b+=c(709,'Added qualification: approximate symmetry alone is insufficient.',23,MUTED)
 finish('15-symmetry-types.svg','Symmetry and skew-symmetry lead to different eigenvalue types',b)

def repeated():
 b=heading('TRIANGULAR MATRIX · READ THE EIGENVALUES FROM THE DIAGONAL')
 b+=text(135,242,'J =',35,GREEN)+matrix(290,175,J,cell=100,size=35)
 b+=c(428,'det(J−λI) = (3−λ)²',37)
 b+=c(538,'λ₁ = 3; λ₂ = 3',37,BLUE)
 b+=c(638,'Algebraic multiplicity: 2.',31,GOLD)
 b+=c(731,'Now find N(J−3I) to count independent eigenvectors.',24,MUTED)
 finish('16-repeated-root.svg','The triangular example has a repeated root at three',b)

def defective():
 b=heading('SAME REPEATED ROOT · DIFFERENT EIGENSPACE DIMENSIONS')
 b+=text(205,115,'J',33,GREEN,'middle')+matrix(125,160,J,cell=70,size=33)
 b+=text(590,115,'3I',33,BLUE,'middle')+matrix(510,160,[[3,0],[0,3]],cell=70,size=33,color=BLUE)
 b+=line(85,430,325,430,GREEN,2)+line(205,430,305,430,GREEN,3,arrow=True)+dot(205,430,INK,4)
 b+=polygon([(490,370),(690,370),(690,490),(490,490)],BLUE,.07)
 b+=line(590,440,670,440,BLUE,3,arrow=True)+line(590,440,590,360,BLUE,3,arrow=True)+dot(590,440,INK,4)
 b+=text(205,535,'E₃: one line',29,GREEN,'middle')+text(590,535,'E₃: all of R²',29,BLUE,'middle')
 b+=c(633,'Both roots have algebraic multiplicity 2.',28,GOLD)
 b+=c(715,'Only J lacks two independent eigenvectors.',29)
 b+=meta('eigenspace-comparison',dict(matrices=[J,[[3,0],[0,3]]],eigenvalue=3,dimensions=[1,2]))
 finish('17-defective-eigenspace.svg','A repeated eigenvalue can have one or two independent eigenvectors',b)

def main():
 for f in [definition,zero,projection,swap,trace,characteristic,nullspace,symmetric,quadratic,eigenlines,shift,general_sum,quarterturn,complex_pairs,symmetry_types,repeated,defective]:f()
 print(f'Redrew 17 Lecture 21 figures in {d.OUT}')

if __name__=='__main__':main()
