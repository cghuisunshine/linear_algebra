#!/usr/bin/env python3
"""Draw the final review's mathematical examples as editable SVG figures."""
from pathlib import Path
from fractions import Fraction as F
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture34_book import CHAPTERS,A_TALL,MARKOV,P_LINE,S,RECONSTRUCTED,FIT_A,FIT_B,FIT_X,FIT_P,FIT_E

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-34/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def heading(s):return text(30,38,s,12,MUTED,cls='small')
def rule(y):return d.line(40,y,760,y,MUTED,.7)
def block(x,y,rows,label,color=GREEN,cell=64,size=29):
    width=len(rows[0])*cell+14
    return text(x+width/2,y-21,label,27,color,'middle')+matrix(x,y,rows,size=size,cell=cell,color=color)
def strings(a):return [[str(v) for v in row] for row in a]
def save(i,b,data=None):
    ch=CHAPTERS[i-1]
    if data is not None:b+=meta('mathematics',data)
    d.save(ch['figure'],ch['title'],ch['caption'],b,650)
def card(x,y,w,title,sub,color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="145" rx="5" fill="{color}" fill-opacity=".04" stroke="{color}"/>'+text(x+w/2,y+53,title,30,color,'middle')+text(x+w/2,y+107,sub,23,color,'middle')
def polygon(points,color=GREEN):
    return '<polygon points="'+' '.join(f'{x},{y}' for x,y in points)+'" fill="'+color+'" fill-opacity=".07" stroke="'+color+'" stroke-width="1.3"/>'

def main():
    b=heading('TWO RIGHT-HAND SIDES · ONE MATRIX')
    b+=card(45,110,330,'Ax=e₁: no solution','r<m=3',GOLD)
    b+=card(425,110,330,'Ax=e₂: unique','r=n',BLUE)
    b+=c(350,'m=3;  n=r∈{1,2}',41)
    b+=c(455,'e₂∈C(A);  e₁∉C(A)',33,BLUE)+rule(510)
    b+=c(588,'Existence: column space.  Uniqueness: nullspace.',27,MUTED)
    save(1,b,dict(m=3,allowedRanks=[1,2]))

    b=heading('CONSTRUCT A COLUMN LINE OR A COLUMN PLANE')
    b+=block(125,145,[[0],[1],[0]],'A₁',GREEN,70,34)
    b+=block(490,145,A_TALL,'A₂',BLUE,70,34)
    b+=text(167,365,'C(A₁)=span{e₂}',26,GREEN,'middle')
    b+=text(567,365,'C(A₂)=span{e₂,e₃}',25,BLUE,'middle')
    b+=c(465,'Both contain e₂ and exclude e₁.',31,GOLD)
    b+=c(595,'The columns are independent in both examples.',28,MUTED)
    save(2,b,dict(A1=[[0],[1],[0]],A2=A_TALL))

    b=heading('AᵀA · THE COLUMN GRAM MATRIX')
    b+=block(110,155,A_TALL,'A₂: 3×2',GREEN,65,32)
    b+=block(500,175,[[1,0],[0,1]],'A₂ᵀA₂: 2×2',BLUE,65,32)
    b+=c(375,'xᵀAᵀAx=‖Ax‖²',36,GOLD)
    b+=c(478,'N(AᵀA)=N(A)={0}',32)
    b+=c(596,'Independent columns ⇒ positive definite.',28,MUTED)
    save(3,b,dict(A=A_TALL,gram=[[1,0],[0,1]]))

    b=heading('AAᵀ · THE ROW GRAM MATRIX')
    b+=block(280,135,[[0,0,0],[0,1,0],[0,0,1]],'A₂A₂ᵀ',GREEN,75,34)
    b+=c(365,'Eigenvalues: 0, 1, 1',34,BLUE)
    b+=c(470,'AAᵀe₁=0;  rank=2<3',32,GOLD)
    b+=c(590,'Positive semidefinite; singular.',30,MUTED)
    save(4,b,dict(gram=[[0,0,0],[0,1,0],[0,0,1]],nullVector=[1,0,0]))

    b=heading('RECTANGULAR FACTORS · DIFFERENT-SIZED GRAM MATRICES')
    b+=card(50,135,320,'det(A₂ᵀA₂)=1','2×2 identity',GREEN)
    b+=card(430,135,320,'det(A₂A₂ᵀ)=0','3×3, rank 2',GOLD)
    b+=c(375,'A₂ is 3×2; det A₂ is undefined.',32,BLUE)
    b+=c(480,'No splitting into det A₂ · det A₂ᵀ.',30)
    b+=c(600,'Square A: both determinants instead equal (det A)².',26,MUTED)
    save(5,b,dict(columnDeterminant=1,rowDeterminant=0))

    b=heading('TRANSPOSE SYSTEM · AN AFFINE FAMILY FOR EVERY RIGHT-HAND SIDE')
    b+=block(90,140,[[0,1,0],[0,0,1]],'A₂ᵀ',GREEN,65,32)
    b+=text(490,205,'y₂=c₁',34,BLUE)+text(490,270,'y₃=c₂',34,BLUE)
    b+=c(390,'y=(t,c₁,c₂)ᵀ;  t∈R',36,GOLD)
    b+=c(495,'dim N(Aᵀ)=3−n>0',32)
    b+=c(600,'Full row rank gives existence; free variables give infinitely many.',23,MUTED)
    save(6,b,dict(transpose=[[0,1,0],[0,0,1]],nullity=1))

    b=heading('COLUMN MULTIPLICATION · READ THE WEIGHTS')
    for x,label,weight,col in [(70,'v₁','+1',GREEN),(310,'v₂','−1',GOLD),(550,'v₃','+1',BLUE)]:
        b+=card(x,130,180,label,weight,col)
    b+=c(375,'A(1,−1,1)ᵀ=v₁−v₂+v₃',36)
    b+=c(490,'A solution follows immediately.',31,BLUE)
    b+=c(600,'Uniqueness needs independent columns.',27,MUTED)
    save(7,b,dict(coefficients=[1,-1,1]))

    b=heading('NONZERO NULL VECTOR · MANY INPUTS HAVE THE SAME OUTPUT')
    b+=c(130,'v₁−v₂+v₃=0',36)
    b+=c(225,'z=(1,−1,1)ᵀ∈N(A)',33,BLUE)
    b+=d.line(80,360,430,360,BLUE,2,arrow=True)
    for x,t in [(150,'xₚ−z'),(255,'xₚ'),(360,'xₚ+z')]:
        b+=d.dot(x,360,BLUE,6)+text(x,405,t,25,BLUE,'middle')
        b+=d.line(x,340,650,295,MUTED,1,arrow=True)
    b+=d.dot(650,295,GOLD,7)+text(670,303,'b',31,GOLD)
    b+=c(515,'A(xₚ+tz)=b',35,GOLD)
    b+=c(610,'For each consistent right-hand side, a whole line of solutions.',24,MUTED)
    save(8,b,dict(nullVector=[1,-1,1]))

    b=heading('ORTHONORMAL VECTORS · THE PERPENDICULAR FOOT IS THE ORIGIN')
    b+=polygon([(170,425),(470,475),(660,340),(360,290)])
    ox,oy=410,385
    b+=d.line(ox,oy,610,418,BLUE,2,arrow=True)+text(625,428,'v₁',27,BLUE)
    b+=d.line(ox,oy,540,293,BLUE,2,arrow=True)+text(553,283,'v₂',27,BLUE)
    b+=d.line(ox,oy,ox,130,GREEN,2.5,arrow=True)+text(427,142,'v₃',31,GREEN)
    b+=d.dot(ox,oy,GOLD,7)+text(370,420,'0',25,GOLD)
    b+=d.line(ox,oy-22,ox+22,oy-18,GOLD,1.5)+d.line(ox+22,oy-18,ox+22,oy+4,GOLD,1.5)
    b+=text(150,482,'span{v₁,v₂}',25,BLUE)
    b+=c(555,'‖v₃−av₁−bv₂‖²=1+a²+b²',32)
    b+=c(615,'Minimum at a=b=0; distance=1.',27,MUTED)
    save(9,b,dict(minimumCoefficients=[0,0],squaredDistance=1))

    b=heading('MARKOV MATRIX · THREE OBSERVATIONS GIVE THREE EIGENVALUES')
    b+=block(60,160,[["0.2","0.4","0.3"],["0.4","0.2","0.3"],["0.4","0.4","0.4"]],'A',GREEN,75,31)
    b+=text(390,158,'c₁+c₂=2c₃ ⇒ λ=0',28,BLUE)
    b+=text(390,245,'1ᵀA=1ᵀ ⇒ λ=1',28,GOLD)
    b+=text(390,332,'trace=0.8 ⇒ λ=−0.2',27,BLUE)
    b+=c(480,'Eigenvalues: 0, 1, −1/5',37)
    b+=c(600,'Column-stochastic: the total population is conserved.',27,MUTED)
    save(10,b,dict(A=strings(MARKOV),eigenvalues=['0','1','-1/5']))

    b=heading('EIGENMODES · SIGN ALTERNATES AS THE ERROR SHRINKS')
    b+=c(104,'uₖ=(3,3,4)ᵀ−5(−1/5)ᵏ(1,−1,0)ᵀ; k≥1',26)
    # Plot the first four post-initial states; exact values are retained below.
    xx=lambda k:130+160*(k-1)
    yy=lambda val:425-95*(float(val)-2)
    b+=d.line(100,450,690,450,MUTED,1,arrow=True)+d.line(100,450,100,175,MUTED,1,arrow=True)
    for val in [2,3,4]:
        b+=d.line(100,yy(val),680,yy(val),MUTED,.5,dash='3 5')+text(75,yy(val)+6,val,18,MUTED,'middle')
    vals=[]
    for state,col in [(0,GREEN),(1,BLUE)]:
        points=[]
        for k in range(1,5):
            delta=-5*F(-1,5)**k;value=3+delta if state==0 else 3-delta
            points.append((xx(k),yy(value)));b+=d.dot(xx(k),yy(value),col,5)
        b+='<polyline points="'+' '.join(f'{x},{y}' for x,y in points)+'" fill="none" stroke="'+col+'" stroke-width="2"/>'
    for k in range(1,5):
        b+=text(xx(k),480,k,20,MUTED,'middle')
        delta=-5*F(-1,5)**k;vals.append([str(3+delta),str(3-delta),'4'])
    b+=text(710,454,'k',23,MUTED)+text(150,535,'State 1',23,GREEN)+text(320,535,'State 2',23,BLUE)
    b+=c(600,'State 3 is 4 after one step; all states approach (3,3,4).',25,MUTED)
    save(11,b,dict(initial=[0,10,0],iterates=vals))

    b=heading('STEADY STATE · A RIGHT EIGENVECTOR NORMALIZED BY THE TOTAL')
    b+=c(115,'(A−I)x=0 ⇒ x∈span{(3,3,4)ᵀ}',32)
    for x,h,label in [(170,180,'3'),(355,180,'3'),(540,240,'4')]:
        b+=f'<rect x="{x}" y="{430-h}" width="90" height="{h}" fill="{GREEN}" fill-opacity=".75"/>'
        b+=text(x+45,415-h,label,29,GREEN,'middle')+text(x+45,470,'State '+str((x-170)//185+1),23,MUTED,'middle')
    b+=c(550,'Total=10 ⇒ u∞=(3,3,4)ᵀ',34,GOLD)
    b+=c(615,'Stationary probabilities: (0.3,0.3,0.4)ᵀ.',27,MUTED)
    save(12,b,dict(steadyState=[3,3,4],probabilities=['3/10','3/10','2/5'],total=10))

    b=heading('LINE PROJECTOR · KEEP THE DIRECTION AND KILL ITS PERPENDICULAR')
    # Isotropic scale makes a=(4,-3) and h=(3,4) visibly perpendicular.
    ox,oy,s=235,260,30
    b+=d.line(65,oy,425,oy,MUTED,.7,arrow=True)+d.line(ox,430,ox,85,MUTED,.7,arrow=True)
    b+=d.line(ox-4*s,oy-3*s,ox+5*s,oy+3.75*s,GREEN,1.2)
    b+=d.line(ox,oy,ox+4*s,oy+3*s,GREEN,2.5,arrow=True)+text(320,393,'a=(4,−3)',24,GREEN)
    b+=d.line(ox,oy,ox+3*s,oy-4*s,BLUE,2.5,arrow=True)+text(335,131,'h=(3,4)',24,BLUE)
    b+=block(480,200,P_LINE,'P',GREEN,100,25)
    b+=c(510,'Pa=a;  Ph=0',34,GOLD)
    b+=c(608,'Pᵀ=P;  P²=P;  eigenvalues 1 and 0.',29,MUTED)
    save(13,b,dict(a=[4,-3],perpendicular=[3,4],projector=strings(P_LINE)))

    b=heading('RECONSTRUCT A · MATCH EIGENVECTORS WITH THEIR EIGENVALUES')
    b+=block(70,170,S,'S',GREEN,65,33)
    b+=block(325,170,[[0,0],[0,3]],'Λ',GOLD,65,33)
    b+=block(570,170,RECONSTRUCTED,'A',BLUE,65,33)
    b+=c(370,'A=SΛS⁻¹',39)
    b+=c(475,'A(1,2)ᵀ=0;  A(2,1)ᵀ=3(2,1)ᵀ',30,GOLD)
    b+=c(600,'The eigenvectors are independent, but not orthogonal.',26,MUTED)
    save(14,b,dict(S=S,diagonal=[[0,0],[0,3]],A=RECONSTRUCTED))

    b=heading('REAL GRAM MATRIX · SYMMETRIC AND POSITIVE SEMIDEFINITE')
    b+=block(105,165,[[0,1],[0,0]],'C',GOLD,80,36)
    b+=text(410,188,'C≠Cᵀ',36,GOLD)+text(410,277,'C cannot equal BᵀB.',28,BLUE)
    b+=c(400,'(BᵀB)ᵀ=BᵀB',35)
    b+=c(500,'xᵀBᵀBx=‖Bx‖²≥0',34,BLUE)
    b+=c(610,'The two properties together are necessary and sufficient.',25,MUTED)
    save(15,b,dict(counterexample=[[0,1],[0,0]],symmetricIndefinite=[[1,0],[0,-1]]))

    b=heading('COMPLEX ORTHOGONALITY · USE THE CONJUGATE TRANSPOSE')
    b+=block(65,155,[[0,-1],[1,0]],'J',GREEN,65,33)
    b+=block(375,155,[[1],['−i']],'z₊',BLUE,70,32)
    b+=block(610,155,[[1],['i']],'z₋',GOLD,70,32)
    b+=c(365,'Jz₊=iz₊;  Jz₋=−iz₋',35)
    b+=c(470,'z₊ᴴz₋=1+i²=0',37,BLUE)
    b+=c(600,'Normalize by √2. Ordinary transpose would give 2.',27,MUTED)
    save(16,b,dict(J=[[0,-1],[1,0]],plus=['1','-i'],minus=['1','i']))

    b=heading('LINE FIT · NORMAL EQUATIONS VERIFY THE GIVEN ANSWER')
    b+=block(80,150,FIT_A,'A',GREEN,65,32)
    b+=block(365,150,FIT_B,'b',GOLD,65,32)
    b+=block(595,170,FIT_X,'x̂',BLUE,80,31)
    b+=c(390,'AᵀA=[3 3; 3 5];  Aᵀb=(8,6)ᵀ',29)
    b+=c(500,'ĉ=11/3;  d̂=−1',38,BLUE)
    b+=c(610,'Columns 1 and t represent the intercept and slope.',27,MUTED)
    save(17,b,dict(A=FIT_A,b=FIT_B,solution=strings(FIT_X),gram=[[3,3],[3,5]],normalRight=[8,6]))

    b=heading('LEAST-SQUARES LINE · MEASURE THE VERTICAL RESIDUALS')
    xx=lambda t:120+260*t
    yy=lambda y:470-80*float(y)
    b+=d.line(85,470,715,470,MUTED,1,arrow=True)+d.line(120,495,120,95,MUTED,1,arrow=True)
    for val in range(1,5):
        b+=d.line(115,yy(val),700,yy(val),MUTED,.4,dash='3 5')+text(95,yy(val)+6,val,18,MUTED,'middle')
    b+=d.line(xx(-.1),yy(F(11,3)+F(1,10)),xx(2.15),yy(F(11,3)-F(43,20)),GREEN,2.4)
    for t,obs,p in zip([0,1,2],[3,4,1],[F(11,3),F(8,3),F(5,3)]):
        b+=d.line(xx(t),yy(obs),xx(t),yy(p),GOLD,2,dash='5 4')
        b+=d.dot(xx(t),yy(p),GREEN,4)+d.dot(xx(t),yy(obs),BLUE,6)
        b+=text(xx(t),505,t,20,MUTED,'middle')
    b+=text(735,480,'t',25,MUTED)+text(135,90,'y',25,MUTED)
    b+=text(405,300,'y=11/3−t',28,GREEN)
    b+=text(160,550,'● observed',21,BLUE)+text(400,550,'● fitted',21,GREEN)
    b+=c(610,'e=(−2/3,4/3,−2/3)ᵀ;  ‖e‖²=8/3.',28,MUTED)
    save(18,b,dict(t=[0,1,2],observed=[3,4,1],fitted=strings(FIT_P),residual=strings(FIT_E),squaredResidual='8/3'))

    b=heading('THE LEFT NULLSPACE · NONZERO DATA WITH ZERO FIT')
    b+=block(80,150,[[1],[-2],[1]],'h',GOLD,70,34)
    b+=text(350,180,'hᵀ(1,1,1)=0',31,BLUE)
    b+=text(350,275,'hᵀ(0,1,2)=0',31,BLUE)
    b+=c(395,'N(Aᵀ)=span{(1,−2,1)ᵀ}',34)
    b+=c(500,'b̃=th ⇒ x̂=0;  p=0',35,GOLD)
    b+=c(610,'Earlier residual: e=−(2/3)h. Its own least-squares fit is zero.',24,MUTED)
    save(19,b,dict(leftNullVector=[1,-2,1],solution=[0,0],residualMultiple='-2/3'))
    print(f'Drew {len(CHAPTERS)} Lecture 34 SVG figures.')

if __name__=='__main__':main()
