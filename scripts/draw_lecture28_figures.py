#!/usr/bin/env python3
"""Draw editable vector reconstructions of Lecture 28's mathematics."""
from pathlib import Path
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture28_book import CHAPTERS,A,M,MI,B,S,J,C,P,J22,J31

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-28/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
def c(y,s,size=31,color=GREEN):return text(400,y,s,size,color,'middle')
def heading(s):return text(32,38,s,12,MUTED,cls='small')
def rule(y):return d.line(40,y,760,y,MUTED,.7)
def block(x,y,rows,label,color=GREEN,cell=64):
    w=len(rows[0])*cell+14
    return text(x+w/2,y-21,label,28,color,'middle')+matrix(x,y,rows,size=29,cell=cell,color=color)
def chain(y,names,color=BLUE,x0=180,step=150):
    result=''
    for i,name in enumerate(names):
        x=x0+i*step
        result+=f'<circle cx="{x}" cy="{y}" r="29" fill="{color}" fill-opacity=".06" stroke="{color}"/>'
        result+=text(x,y+8,name,25,color,'middle')
        if i:result+=d.line(x-step+35,y,x-35,y,color,1.8,arrow=True)
    return result
def save(i,b,extra=None):
    ch=CHAPTERS[i-1]
    if extra:b+=meta('mathematics',extra)
    d.save(ch['figure'],ch['title'],ch['caption'],b,650)

def main():
    b=heading('POSITIVE DEFINITE INVERSE · RECIPROCAL EIGENVALUES')
    b+=c(135,'A = QΛQᵀ',39)+c(235,'A⁻¹ = QΛ⁻¹Qᵀ',39,BLUE)+rule(290)
    b+=c(370,'λᵢ > 0  ⇒  1/λᵢ > 0',37,GOLD)
    b+=c(470,'(A⁻¹)ᵀ = (Aᵀ)⁻¹ = A⁻¹',31)
    b+=c(585,'Symmetry and strict positivity are both preserved.',24,MUTED)
    save(1,b)

    b=heading('POSITIVE SUM · USE THE QUADRATIC-FORM DEFINITION')
    b+=c(150,'xᵀ(A+B)x',44)+c(265,'= xᵀAx + xᵀBx',40,BLUE)
    for x in [248,550]:b+=text(x,333,'positive',24,GOLD,'middle')
    b+=rule(390)+c(480,'> 0  for every x ≠ 0',38)
    b+=c(590,'A and B symmetric ⇒ A+B symmetric',27,MUTED)
    save(2,b)

    b=heading('GRAM MATRIX · REASSOCIATE THE PRODUCT')
    b+=c(135,'A: m × n       AᵀA: n × n',32)
    b+=c(250,'xᵀ(AᵀA)x = (Ax)ᵀ(Ax)',35,BLUE)
    b+=c(365,'= ‖Ax‖² ≥ 0',45,GOLD)+rule(420)
    b+=c(505,'Zero occurs exactly when Ax = 0.',29)
    b+=c(598,'Always symmetric positive semidefinite.',27,MUTED)
    save(3,b)

    b=heading('FULL COLUMN RANK · THE CONDITION FOR STRICT POSITIVITY')
    for y,s,col in [(135,'Independent columns',GREEN),(245,'N(A) = {0}',BLUE),(355,'‖Ax‖² > 0 for x ≠ 0',GOLD),(465,'AᵀA positive definite',GREEN)]:
        b+=c(y,s,35,col)
        if y<465:b+=d.line(400,y+16,400,y+58,MUTED,1.4,arrow=True)
    b+=rule(520)+c(590,'11 × 5 example: rank A = 5',29,MUTED)
    save(4,b)

    b=heading('SIMILARITY · ONE LINEAR MAP IN TWO BASES')
    for x,y,label in [(150,180,'y'),(650,180,'My'),(150,405,'By'),(650,405,'AMy')]:
        b+=text(x,y,label,37,GREEN if x==150 else BLUE,'middle')
    b+=d.line(205,168,580,168,GOLD,1.8,arrow=True)+text(400,140,'M',27,GOLD,'middle')
    b+=d.line(650,209,650,350,BLUE,1.8,arrow=True)+text(686,290,'A',27,BLUE)
    b+=d.line(150,209,150,350,GREEN,1.8,arrow=True)+text(110,290,'B',27,GREEN)
    b+=d.line(580,393,205,393,GOLD,1.8,arrow=True)+text(400,440,'M⁻¹',27,GOLD,'middle')
    b+=rule(493)+c(576,'B = M⁻¹AM  ⇔  AM = MB',35)
    save(5,b)

    b=heading('WORKED SHEAR · FOLLOW THE ORDER OF MULTIPLICATION')
    b+=block(65,145,A,'A')+block(330,145,M,'M',BLUE)+block(590,145,[[2,9],[1,6]],'AM',GOLD)
    b+=text(270,200,'×',33)+text(535,200,'=',33)
    b+=block(120,365,MI,'M⁻¹',BLUE)+block(480,365,B,'B = M⁻¹AM',GREEN)
    b+=d.line(305,410,440,410,GOLD,1.7,arrow=True)
    b+=c(578,'Top row: (2,9) − 4(1,6) = (−2,−15)',28,MUTED)
    save(6,b,dict(A=A,M=M,inverse=MI,B=B))

    b=heading('DISTINCT ROOTS · ONE TWO-BY-TWO SIMILARITY FAMILY')
    b+=block(95,140,A,'A')+block(545,140,B,'B',BLUE)
    b+=c(310,'Trace 4; determinant 3',34,GOLD)
    b+=c(410,'p(t) = t²−4t+3 = (t−3)(t−1)',32)
    b+=block(330,505,[[3,0],[0,1]],'Diagonal representative',BLUE)
    save(7,b)

    b=heading('EIGENVECTOR TRANSPORT · THE EIGENVALUE STAYS FIXED')
    b+=c(130,'Ax = λx',40)+c(245,'M⁻¹AM(M⁻¹x) = λM⁻¹x',33,BLUE)
    b+=c(355,'By = λy;   y = M⁻¹x ≠ 0',35,GOLD)+rule(405)
    b+=c(493,'tI−B = M⁻¹(tI−A)M',31)
    b+=c(592,'det(tI−B) = det(tI−A)',32,BLUE)
    save(8,b)

    b=heading('THREE BASES · THE SAME TWO EIGENDIRECTIONS')
    for x,label,col in [(140,'A coordinates',GREEN),(400,'B coordinates',BLUE),(660,'Λ coordinates',GOLD)]:
        b+=text(x,145,label,24,col,'middle')
    for y,vals in [(270,['(1,1)','(−3,1)','e₁']),(390,['(1,−1)','(5,−1)','e₂'])]:
        for x,s,col in zip([140,400,660],vals,[GREEN,BLUE,GOLD]):b+=text(x,y,s,31,col,'middle')
    b+=text(32,275,'λ=3',19,MUTED)+text(32,395,'λ=1',19,MUTED)
    b+=rule(455)+c(540,'S = [ (1,1)ᵀ  (1,−1)ᵀ ]',30)
    b+=c(607,'S⁻¹AS = diag(3,1)',30,BLUE)
    save(9,b,dict(S=S,B_eigenvectors=[[-3,1],[5,-1]],eigenvalues=[3,1]))

    b=heading('REPEATED ROOT 4 · EIGENVALUES ALONE DO NOT CLASSIFY')
    b+=block(120,170,[[4,0],[0,4]],'4I')+block(520,170,J,'J₂(4)',BLUE)
    b+=text(191,355,'2 independent eigenvectors',23,GREEN,'middle')
    b+=text(591,355,'1 independent eigenvector',23,BLUE,'middle')
    b+=rule(410)+c(497,'M⁻¹(4I)M = 4I',37,GOLD)
    b+=c(590,'A scalar matrix is alone in its similarity family.',26,MUTED)
    save(10,b)

    b=heading('JORDAN CHAIN · APPLY N = J−4I ALONG EACH ARROW')
    b+=block(330,125,J,'J₂(4)',BLUE)
    b+=chain(330,['e₂','e₁','0'],BLUE,x0=240,step=160)
    b+=c(445,'Ne₂ = e₁;   Ne₁ = 0',32,GOLD)
    b+=rule(490)+c(565,'General basis: u=Nv ≠ 0;   P=[u v]',28)
    b+=c(617,'AP = PJ',28,BLUE)
    save(11,b,dict(J=J,chain=['e2','e1','0']))

    b=heading('COMPLETE A BASIS · AN EXPLICIT MEMBER OF THE JORDAN FAMILY')
    b+=block(100,150,C,'C')+block(525,150,P,'P',BLUE)
    b+=c(335,'CP = PJ;   det P = 1',34,GOLD)
    b+=chain(440,['v','u','0'],BLUE,x0=240,step=160)
    b+=c(545,'u = (1,−1)ᵀ;   v = (1,0)ᵀ',30)
    b+=c(611,'(C−4I)v = u;   (C−4I)u = 0',27,MUTED)
    save(12,b,dict(C=C,P=P,J=J))

    b=heading('BLOCK SIZES 3 + 1 · TWO CHAINS OF DIFFERENT LENGTHS')
    b+=block(260,105,J31,'J₃(0) ⊕ J₁(0)',BLUE)
    b+=chain(370,['e₃','e₂','e₁','0'],BLUE,x0=150,step=160)
    b+=chain(465,['e₄','0'],GREEN,x0=310,step=160)
    b+=c(560,'Rank 2; nullity 2; square nonzero',30,GOLD)
    b+=c(615,'Nullities of powers: 2, 3, 4',27,MUTED)
    save(13,b,dict(matrix=J31,blockSizes=[3,1],nullities=[2,3,4]))

    b=heading('BLOCK SIZES 2 + 2 · SAME EIGENVALUES, DIFFERENT CHAIN LENGTHS')
    b+=block(260,105,J22,'J₂(0) ⊕ J₂(0)',GREEN)
    b+=chain(370,['e₂','e₁','0'],GREEN,x0=240,step=160)
    b+=chain(460,['e₄','e₃','0'],BLUE,x0=240,step=160)
    b+=c(560,'Rank 2; nullity 2; square zero',30,GOLD)
    b+=c(615,'Nullities of powers: 2, 4, 4',27,MUTED)
    save(14,b,dict(matrix=J22,blockSizes=[2,2],nullities=[2,4,4]))

    b=heading('A JORDAN BLOCK · EVERY SUPERDIAGONAL 1 LINKS TWO VECTORS')
    rows=[['λ',1,0,0],[0,'λ',1,0],[0,0,'λ',1],[0,0,0,'λ']]
    b+=block(260,120,rows,'J₄(λ)',BLUE)
    b+=chain(405,['e₄','e₃','e₂','e₁','0'],BLUE,x0=100,step=150)
    b+=c(520,'One independent eigenvector: e₁',32,GOLD)
    b+=c(606,'dim ker (Jₖ(λ)−λI)ʳ = min(r,k)',29,MUTED)
    save(15,b,dict(blockSize=4,matrix=rows))

    b=heading('JORDAN’S THEOREM · OVER C, OR A FIELD WHERE p(t) SPLITS')
    b+=c(130,'P⁻¹AP = J',40)
    for x,y,w,h,label,col in [(155,210,150,100,'Jₖ₁(λ₁)',GREEN),(305,310,130,85,'Jₖ₂(λ₂)',BLUE),(495,445,150,100,'Jₖd(λd)',GOLD)]:
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" fill-opacity=".06" stroke="{col}"/>'
        b+=text(x+w/2,y+h/2+8,label,27,col,'middle')
    b+=text(460,432,'⋱',40,MUTED,'middle')+text(600,295,'0',35,MUTED,'middle')+text(200,470,'0',35,MUTED,'middle')
    b+=c(615,'One independent eigenvector per Jordan block.',27)
    save(16,b)

    b=heading('EXACT CLASSIFICATION · SMALL CHANGES CAN ALTER THE BLOCKS')
    b+=block(325,125,[[4,1],['ε',4]],'Aε',BLUE)
    b+=c(305,'p(t) = (t−4)²−ε',35)
    b+=rule(350)+text(210,425,'ε = 0',32,GOLD,'middle')+text(590,425,'ε > 0',32,GREEN,'middle')
    b+=text(210,492,'One size-2 block',27,GOLD,'middle')+text(590,492,'Two size-1 blocks',27,GREEN,'middle')
    b+=text(210,550,'Eigenvalue 4,4',25,MUTED,'middle')+text(590,550,'Eigenvalues 4±√ε',25,MUTED,'middle')
    b+=c(620,'Distinct roots ⇒ diagonalizable.',28,BLUE)
    save(17,b,dict(matrix=[[4,1],['epsilon',4]],polynomial='(t-4)^2-epsilon'))
    print('Drew 17 Lecture 28 SVG figures.')

if __name__=='__main__':main()
