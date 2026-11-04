#!/usr/bin/env python3
"""Draw Lecture 25's spectral factorizations, projectors, and positivity tests."""
from pathlib import Path
from html import escape
import json
import draw_lecture1_figures as d
from build_lecture25_book import A,C,INDEFINITE,NEG,OFFNEG

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-25/figures';d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=760,desc=None):save(name,title,desc or title,b,height)

def symmetry():
 b=heading('REAL SYMMETRY · A MATCHES ITS TRANSPOSE')
 b+=text(170,235,'A =',39,GREEN)+matrix(330,160,[['a','b'],['b','d']],size=43,cell=95)
 b+=c(389,'aᵢⱼ = aⱼᵢ',39,BLUE)+rule(447)
 b+=c(541,'Real eigenvalues',35,GREEN)
 b+=c(637,'A complete orthonormal eigenbasis',32,GOLD)
 b+=c(731,'Repeated eigenvalues are allowed.',26,MUTED)
 finish('01-symmetric-matrix.svg','Symmetry supplies a real spectrum and an orthonormal eigenbasis',b)

def repeated():
 b=heading('REPEATED EIGENVALUE · CHOOSE PERPENDICULAR DIRECTIONS')
 b+=c(112,'For I, every nonzero vector is an eigenvector.',30)
 for ox,title in [(210,'Possible choices'),(590,'Orthonormal choices')]:
  oy=411
  b+=text(ox,214,title,25,MUTED,'middle')
  b+=line(ox-123,oy,ox+135,oy,MUTED,1)+line(ox,oy+58,ox,oy-134,MUTED,1)
  b+=line(ox,oy,ox+100,oy,GREEN,3,arrow=True)
  b+=line(ox,oy,ox+100 if ox==210 else ox,oy-100,BLUE,3,arrow=True)
  b+=text(ox,503,'Not perpendicular' if ox==210 else 'Perpendicular and unit',24,GOLD,'middle')
 b+=c(627,'For λ ≠ μ: (λ−μ)xᵀy = 0 ⇒ xᵀy = 0',29)
 b+=c(729,'Within one eigenspace, choose an orthonormal basis.',25,MUTED)
 b+=meta('eigenvector-choices',dict(origins=[[210,411],[590,411]],scale=100,first=[1,0],second=[[1,1],[0,1]]))
 finish('02-repeated-eigenvalues.svg','The identity allows both oblique and orthonormal eigenvector choices',b)

def orthogonal():
 b=heading('ORTHOGONAL DIAGONALIZATION · NORMALIZE THE EIGENVECTORS')
 for y,s,col in [(130,'A = SΛS⁻¹',MUTED),(261,'Q = [q₁ ··· qₙ]; QᵀQ = I',GREEN),(395,'Q⁻¹ = Qᵀ',BLUE),(538,'A = QΛQᵀ',GOLD)]:b+=c(y,s,39,col)
 b+=rule(595)+c(695,'QᵀAQ = Λ: use eigenvectors as coordinates.',29,GREEN)
 finish('03-orthogonal-diagonalization.svg','Orthonormal columns replace the inverse by a transpose',b)

def spectral():
 b=heading('SPECTRAL THEOREM · ADDED NUMERICAL EXAMPLE')
 b+=text(140,182,'C =',34,GREEN)+matrix(290,116,C,cell=95,size=37)
 b+=c(305,'Q = (1/√2)[1  1; 1  −1]',32,BLUE)
 b+=c(401,'Λ = diag(4,2)',37,GOLD)
 for x,title,sub in [(180,'Qᵀ','Find coordinates'),(400,'Λ','Scale by 4 and 2'),(620,'Q','Return to the basis')]:
  b+=f'<rect x="{x-96}" y="494" width="192" height="115" rx="5" fill="{GREEN}" fill-opacity=".05" stroke="{MUTED}" stroke-width=".7"/>'
  b+=text(x,542,title,33,GREEN,'middle')+text(x,581,sub,18,MUTED,'middle')
 b+=line(277,550,303,550,GOLD,1.8,arrow=True)+line(497,550,523,550,GOLD,1.8,arrow=True)
 b+=c(711,'C = QΛQᵀ; (QΛQᵀ)ᵀ = QΛQᵀ',31)
 finish('04-spectral-theorem.svg','Orthogonal coordinates expose two independent scalings',b)

def conjugates():
 b=heading('CONJUGATE EIGENPAIRS · REAL ENTRIES ARE NOT YET SYMMETRY')
 b+=c(125,'Ax = λx',41)
 b+=line(400,166,400,235,BLUE,2,arrow=True)+c(295,'Āx̄ = λ̄x̄',40,BLUE)
 b+=c(392,'If A is real: Ax̄ = λ̄x̄',32)+rule(449)
 b+=text(153,590,'R =',35,GREEN)+matrix(290,520,[[0,-1],[1,0]],cell=95,size=35)
 b+=c(699,'Added rotation: λ = i and −i.',32,GOLD)
 finish('05-conjugate-eigenpairs.svg','Conjugating a real matrix eigenpair conjugates its eigenvalue',b)

def proof():
 b=heading('WHY REAL EIGENVALUES · COMPARE THE SAME SCALAR TWO WAYS')
 for y,s,col in [(126,'x*Ax = λx*x',GREEN),(252,'x*A = λ̄x*  because A* = A',BLUE),(378,'x*Ax = λ̄x*x',BLUE)]:b+=c(y,s,36,col)
 b+=rule(434)+c(521,'(λ−λ̄)x*x = 0',39,GOLD)
 b+=c(614,'x*x > 0 ⇒ λ = λ̄',38)
 b+=c(727,'Here * means conjugate transpose.',27,MUTED)
 finish('06-real-eigenvalue-proof.svg','The positive squared norm forces every eigenvalue to be real',b)

def norm():
 b=heading('COMPLEX LENGTH · CONJUGATE BEFORE TAKING THE DOT PRODUCT')
 b+=c(122,'(a−ib)(a+ib) = a²+b²',37)
 b+=c(250,'x*x = Σⱼ|xⱼ|² > 0 for x ≠ 0',34,BLUE)+rule(310)
 b+=text(155,467,'x =',35,GREEN)+matrix(300,394,[['1'],['i']],size=38,cell=95)
 b+=c(587,'xᵀx = 1+i² = 0',36,GOLD)
 b+=c(699,'x*x = 1+(−i)i = 2',36,GREEN)
 finish('07-complex-norm.svg','A nonzero complex vector can have zero transpose product but positive norm',b)

def hermitian():
 b=heading('COMPLEX ANALOGUE · HERMITIAN MEANS A* = A')
 b+=c(118,'A* = Āᵀ',39)
 b+=text(170,280,'H =',36,GREEN)+matrix(330,211,[['2','i'],['−i','2']],cell=95,size=38)
 b+=c(431,'H* = H, but Hᵀ ≠ H',35,BLUE)
 b+=c(534,'Eigenvalues: 1 and 3',36,GOLD)
 b+=c(640,'A = UΛU*; U*U = I',34)
 b+=c(731,'Conjugate symmetry gives the complex spectral theorem.',24,MUTED)
 finish('08-hermitian-matrices.svg','The added Hermitian example has real eigenvalues one and three',b)

def pieces():
 b=heading('RANK-ONE PIECES · MULTIPLY EACH COLUMN BY ITS ROW')
 b+=c(116,'A = Σᵢλᵢqᵢqᵢᵀ',39)
 for x,title,rows,col in [(205,'2P₁',[[1,1],[1,1]],GREEN),(595,'2P₂',[[1,-1],[-1,1]],BLUE)]:
  b+=text(x,244,title,33,col,'middle')+matrix(x-84,291,rows,cell=77,size=35,color=col)
 b+=rule(445)+c(540,'P₁ + P₂ = I',37)
 b+=c(641,'C = 4P₁ + 2P₂',39,GOLD)
 b+=c(732,'Pᵢ = qᵢqᵢᵀ has rank one.',28,MUTED)
 finish('09-rank-one-decomposition.svg','The added symmetric C is a weighted sum of two rank-one projectors',b)

def projectors():
 b=heading('ORTHOGONAL PROJECTORS · SPLIT THE VECTOR BEFORE SCALING')
 ox,oy,scale=185,363,105
 def p(x,y):return ox+scale*x,oy-scale*y
 for end,col in [((2,2),GREEN),((1,-1),BLUE),((3,1),GOLD)]:b+=line(*p(0,0),*p(*end),col,3,arrow=True)
 b+=line(*p(2,2),*p(3,1),BLUE,1.5,'5 4')+line(*p(1,-1),*p(3,1),GREEN,1.5,'5 4')
 b+=text(322,126,'P₁v = (2,2)ᵀ',28,GREEN)+text(289,508,'P₂v = (1,−1)ᵀ',28,BLUE)+text(513,252,'v = (3,1)ᵀ',28,GOLD)
 b+=c(614,'Pᵢ²=Pᵢ; PᵢPⱼ=0 for i≠j; ΣᵢPᵢ=I',28)
 b+=c(725,'Cv = 4P₁v + 2P₂v = (10,6)ᵀ',31)
 b+=meta('projection-geometry',dict(origin=[ox,oy],scale=scale,vector=[3,1],pieces=[[2,2],[1,-1]],image=[10,6]))
 finish('10-eigenprojectors.svg','Perpendicular eigenprojections sum to the original vector',b)

def signs():
 b=heading('SIGN QUESTIONS · DO NOT CONFUSE PIVOTS WITH EIGENVALUES')
 for x,title,sub,col in [(210,'Eigenvalue values','Where exactly are the roots?',BLUE),(590,'Eigenvalue signs','How many lie on each side of 0?',GREEN)]:
  b+=text(x,151,title,28,col,'middle')+text(x,211,sub,21,MUTED,'middle')
 b+=c(359,'Large characteristic polynomial',31,BLUE)
 b+=c(424,'can be numerically troublesome.',29,MUTED)+rule(482)
 b+=c(574,'Symmetric elimination counts signs.',34,GOLD)
 b+=c(709,'The lecture connects elimination to the spectrum.',27,MUTED)
 finish('11-signs-before-values.svg','Sign counts can be easier to obtain than individual eigenvalues',b)

def inertia():
 b=heading('INERTIA · CONGRUENCE PRESERVES POSITIVE AND NEGATIVE COUNTS')
 b+=c(115,'A = LDLᵀ ⇒ xᵀAx = (Lᵀx)ᵀD(Lᵀx)',30)
 b+=text(135,279,'B =',34,GREEN)+matrix(290,207,INDEFINITE,cell=95,size=36)
 b+=c(418,'Pivots: 1, −3',36,BLUE)
 b+=c(515,'Eigenvalues: 3, −1',36,GOLD)
 b+=c(621,'One positive; one negative in each list.',30)
 b+=c(728,'Scalar pivots here; use block LDLᵀ if needed.',26,MUTED)
 finish('12-inertia-and-pivots.svg','The same sign counts do not imply the same values',b)

def shifted():
 b=heading('SHIFTED INERTIA · POSITIVE λ−t MEANS ORIGINAL λ > t')
 b+=c(118,'Eigenvalues of A−tI: λᵢ−t',35)
 b+=text(150,244,'t',30,MUTED,'middle')+text(370,244,'Pivots',30,BLUE,'middle')+text(625,244,'# λᵢ > t',30,GREEN,'middle')
 for y,t,piv,count in [(351,'1','4, 1','2'),(463,'4','1, −5','1'),(575,'7','−2, −2','0')]:
  b+=text(150,y,t,36,MUTED,'middle')+text(370,y,piv,36,BLUE,'middle')+text(625,y,count,36,GREEN,'middle')+line(80,y+30,720,y+30,MUTED,.6)
 b+=c(720,'Added checks for A = [5 2; 2 3].',29,GOLD)
 b+=meta('shifted-inertia',dict(matrix=A,shifts=[1,4,7],pivots=[[4,1],[1,-5],[-2,-2]],positiveCounts=[2,1,0]))
 finish('13-shift-and-count.svg','Three shifted pivot tests bracket the two eigenvalues',b)

def positive():
 b=heading('POSITIVE DEFINITENESS · EVERY NONZERO DIRECTION IS POSITIVE')
 b+=c(130,'A = Aᵀ and all λᵢ > 0',37)
 b+=c(251,'⇕',49,GOLD)
 b+=c(359,'xᵀAx > 0 for every x ≠ 0',36,BLUE)+rule(427)
 b+=c(529,'y = Qᵀx',38)
 b+=c(635,'xᵀAx = Σᵢλᵢyᵢ²',39,GOLD)
 b+=c(732,'Strict positivity excludes zero eigenvalues.',26,MUTED)
 finish('14-positive-definiteness.svg','Positive eigenvalues are equivalent to a positive quadratic form',b)

def pivots():
 b=heading('LECTURE EXAMPLE · POSITIVE PIVOTS CERTIFY POSITIVE DEFINITENESS')
 b+=text(135,181,'A =',35,GREEN)+matrix(290,108,A,cell=95,size=37)
 b+=c(320,'d₁ = 5',39)
 b+=c(419,'d₂ = 3 − (2/5)2 = 11/5',36,BLUE)
 b+=c(519,'det A = 5(11/5) = 11',34,GOLD)+rule(569)
 b+=c(647,'xᵀAx = 5(x₁+(2/5)x₂)² + (11/5)x₂²',28)
 b+=c(731,'Both squared terms have strictly positive weights.',25,MUTED)
 finish('15-positive-pivots.svg','The lecture matrix has positive pivots five and eleven fifths',b)

def eigenvalues():
 b=heading('SAME SIGN COUNTS AND PRODUCT · DIFFERENT NUMERICAL VALUES')
 b+=c(121,'det(A−λI) = λ²−8λ+11',36)
 b+=c(248,'λ = 4 ± √5',43,GOLD)
 for x,title,val,col in [(210,'Pivots','5, 11/5',BLUE),(590,'Eigenvalues','4+√5, 4−√5',GREEN)]:
  b+=text(x,402,title,30,col,'middle')+text(x,481,val,33,col,'middle')
 b+=rule(539)+c(620,'Both products = 11; both lists are positive.',29)
 b+=c(729,'Decay uses u′ = −Au; u′ = Au has positive rates.',26,MUTED)
 finish('16-eigenvalues-and-pivots.svg','The eigenvalues four plus or minus square root five confirm positivity',b)

def minors():
 b=heading('LEADING PRINCIPAL MINORS · THE DETERMINANT ALONE IS NOT ENOUGH')
 for x,title,rows,col,a,z in [(205,'Pass',A,GREEN,'Δ₁ = 5','Δ₂ = 11'),(595,'Fail',NEG,BLUE,'Δ₁ = −1','Δ₂ = 3')]:
  b+=text(x,124,title,33,col,'middle')+matrix(x-90,172,rows,cell=83,size=35,color=col)
  b+=text(x,349,a,31,col,'middle')+text(x,422,z,31,col,'middle')
 b+=rule(480)+c(560,'All leading Δₖ > 0 ⇔ all pivots dₖ > 0',30)
 b+=c(647,'dₖ = Δₖ/Δₖ₋₁; Δ₀ = 1',35,GOLD)
 b+=c(731,'These are upper-left principal blocks, not arbitrary minors.',24,MUTED)
 finish('17-leading-principal-minors.svg','The first leading minor catches the negative definite counterexample',b)

def main():
 for f in [symmetry,repeated,orthogonal,spectral,conjugates,proof,norm,hermitian,pieces,projectors,signs,inertia,shifted,positive,pivots,eigenvalues,minors]:f()
 print('Drew 17 Lecture 25 SVG figures.')
if __name__=='__main__':main()
