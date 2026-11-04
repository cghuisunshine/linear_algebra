#!/usr/bin/env python3
"""Draw Lecture 32's review examples with verifiable mathematical data."""
from pathlib import Path
from math import sqrt,cos,sin,pi
from fractions import Fraction as F
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture32_book import CHAPTERS,K,S,X0,XC,X2,A_BASE,A_COEFF,A29,V29_NUM,U29,RANK_ONE,REFLECTION

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-32/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
def c(y,s,size=31,color=GREEN):return text(400,y,s,size,color,'middle')
def heading(s):return text(30,38,s,12,MUTED,cls='small')
def rule(y):return d.line(40,y,760,y,MUTED,.7)
def block(x,y,rows,label,color=GREEN,cell=64,size=29):
    width=len(rows[0])*cell+14
    return text(x+width/2,y-21,label,28,color,'middle')+matrix(x,y,rows,size=size,cell=cell,color=color)
def save(i,b,extra=None):
    ch=CHAPTERS[i-1]
    if extra:b+=meta('mathematics',extra)
    d.save(ch['figure'],ch['title'],ch['caption'],b,650)
def rationals(a):return [[str(v) for v in row] for row in a]
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def path(points,color,width=2):return '<path d="'+' '.join(('M' if i==0 else 'L')+f'{x:.5f} {y:.5f}' for i,(x,y) in enumerate(points))+'" fill="none" stroke="'+color+'" stroke-width="'+str(width)+'"/>'

def main():
    b=heading('QUIZ 3 REVIEW · IDENTIFY THE STRUCTURE BEFORE COMPUTING')
    for y,label,formula,col in [(145,'Real symmetric','A = QΛQᵀ',GREEN),(270,'Similar','B = M⁻¹AM',BLUE),(395,'Differential equation','u(t) = e^(At)u(0)',GOLD),(520,'Every real matrix','A = UΣVᵀ',GREEN)]:
        b+=text(65,y,label,25,col)+text(590,y,formula,30,col,'middle')
    b+=c(625,'Eigenvalues, eigenvectors, rank, and nullspaces connect the topics.',23,MUTED)
    save(1,b)

    b=heading('SKEW-SYMMETRIC SYSTEM · SPOT THE DEPENDENT ROWS FIRST')
    b+=block(295,145,K,'K',GREEN,cell=65)
    b+=c(370,'Kᵀ = −K',38,BLUE)
    b+=c(465,'K(1,0,1)ᵀ = 0',35,GOLD)
    b+=c(590,'u′ = Ku; one eigenvalue is already known.',28,MUTED)
    save(2,b,dict(K=K,nullVector=[1,0,1]))

    b=heading('CHARACTERISTIC POLYNOMIAL · ALL THREE ROOTS LIE ON THE IMAGINARY AXIS')
    b+=c(125,'det(tI−K) = t(t²+2)',36)
    ox,oy,r=400,345,110
    b+=d.line(200,oy,600,oy,MUTED,1,arrow=True)+d.line(ox,500,ox,190,MUTED,1,arrow=True)
    for y,label,col in [(oy-r,'i√2',BLUE),(oy,'0',GREEN),(oy+r,'−i√2',GOLD)]:
        b+=d.dot(ox,y,col,6)+text(ox+25,y+8,label,28,col)
    b+=text(610,oy+8,'Re',22,MUTED)+text(ox+15,190,'Im',22,MUTED)
    b+=rule(535)+c(610,'x₊ = (1,−i√2,−1)ᵀ; x₋ = conjugate of x₊',29)
    save(3,b,dict(characteristicCoefficients=[1,0,2,0],field='r = i sqrt(2)',eigenvaluePairs=[[0,0],[0,1],[0,-1]],positiveEigenvectorPairs=[[1,0],[0,-1],[-1,0]]))

    b=heading('ORTHONORMAL ROTATING-PLANE COORDINATES · THE AXIS COMPONENT STAYS FIXED')
    ox,oy,r=400,310,135
    b+=d.line(210,oy,590,oy,MUTED,1,arrow=True)+d.line(ox,490,ox,120,MUTED,1,arrow=True)
    points=[(ox+r*cos(2*pi*j/96),oy-r*sin(2*pi*j/96)) for j in range(97)]
    b+=path(points,GREEN,2.2)
    angle=pi/3;b+=d.line(ox,oy,ox+r*cos(angle),oy-r*sin(angle),BLUE,2,arrow=True)
    b+=path([(ox+50*cos(pi*j/60),oy-50*sin(pi*j/60)) for j in range(21)],GOLD,2)
    b+=text(600,oy+8,'a',27,MUTED)+text(ox+15,120,'b',27,MUTED)
    b+=text(470,207,'rotating part',24,BLUE)+c(535,'ω = √2;  T = 2π/√2 = π√2',32)
    b+=c(612,'‖u(t)‖ is constant; null-axis solutions are stationary.',25,MUTED)
    period=pi*sqrt(2);samples=[]
    for j in range(65):
        t=period*j/64;theta=sqrt(2)*t
        samples.append(dict(t=t,u=[(.5+cos(theta))/sqrt(2),sin(theta),(.5-cos(theta))/sqrt(2)]))
    save(4,b,dict(period=period,axisCoefficient=.5,initialPlaneCoordinates=[1,0],samples=samples))

    b=heading('NORMAL MATRICES · USE CONJUGATE TRANSPOSE OVER COMPLEX SCALARS')
    b+=c(130,'AA* = A*A',40)
    for y,left,right,col in [(265,'Symmetric','AAᵀ = A²',GREEN),(370,'Skew-symmetric','AAᵀ = −A²',BLUE),(475,'Orthogonal','QQᵀ = QᵀQ = I',GOLD)]:
        b+=text(60,y,left,28,col)+text(555,y,right,31,col,'middle')
    b+=rule(530)+c(605,'An orthonormal eigenbasis exists over C.',30)
    save(5,b)

    b=heading('MATRIX EXPONENTIAL · COMPLETE THE REVIEW’S FUNDAMENTAL SOLUTION')
    b+=c(135,'u(t) = e^(Kt)u(0)',38)
    b+=c(245,'K³ = −2K',38,BLUE)+rule(300)
    b+=c(395,'e^(Kt) = I + sin(√2t)K/√2',32)
    b+=c(460,'+ (1−cos(√2t))K²/2',32,GOLD)
    b+=c(585,'e^(K·0)=I; e^(Kπ√2)=I; e^(Kt) is orthogonal.',27,MUTED)
    k2=mm(K,K);period=pi*sqrt(2);samples=[]
    for t in [0,.25,period/4,period/2,period]:
        e=[[int(i==j)+sin(sqrt(2)*t)*K[i][j]/sqrt(2)+(1-cos(sqrt(2)*t))*k2[i][j]/2 for j in range(3)] for i in range(3)]
        samples.append(dict(t=t,E=e))
    save(6,b,dict(K=K,Ksquared=k2,samples=samples))

    b=heading('PARAMETERIZED QUESTION · THREE ORTHOGONAL EIGENVECTORS ARE GIVEN')
    for x,rows,label,lam,norm,col in [(100,X0,'x₁','0',3,GREEN),(335,XC,'x₂','c',2,BLUE),(570,X2,'x₃','2',6,GOLD)]:
        b+=block(x,180,rows,label,col,cell=90)
        b+=text(x+52,405,'λ = '+lam,31,col,'middle')+text(x+52,480,'‖x‖² = '+str(norm),27,MUTED,'middle')
    b+=rule(535)+c(610,'Diagonalizable for every c, including c=0 and c=2.',27)
    save(7,b,dict(vectors=[[v[0] for v in col] for col in [X0,XC,X2]],eigenvalues=['0','c','2'],normsSquared=[3,2,6]))

    b=heading('REAL c · THE QUADRATIC FORM SEPARATES THE CASES')
    b+=c(135,'zᵀA(c)z = cβ²+2γ²',37)
    for x,title,subtitle,col in [(155,'c < 0','indefinite',GOLD),(400,'c = 0','PSD, rank 1',BLUE),(645,'c > 0','PSD, rank 2',GREEN)]:
        b+=text(x,295,title,34,col,'middle')+text(x,365,subtitle,26,col,'middle')
    b+=rule(435)+c(520,'The q₁ direction is always flat.',32)
    b+=c(610,'Never positive definite: A(c)x₁=0 with x₁≠0.',27,MUTED)
    save(8,b,dict(constantMatrix=rationals(A_BASE),coefficientMatrix=rationals(A_COEFF)))

    b=heading('MARKOV TEST · AN EIGENVALUE OF TWO CANNOT OCCUR')
    ox,oy,r=325,320,130
    b+=d.line(125,oy,670,oy,MUTED,1,arrow=True)+d.line(ox,510,ox,130,MUTED,1,arrow=True)
    b+=f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="{GREEN}" fill-opacity=".04" stroke="{GREEN}" stroke-width="1.5"/>'
    for x,label,col in [(ox-r,'−1',GREEN),(ox+r,'1',GREEN),(ox+2*r,'2',GOLD)]:
        b+=d.dot(x,oy,col,5)+text(x,oy+38,label,27,col,'middle')
    b+=text(595,245,'outside',26,GOLD)+c(570,'Markov eigenvalues satisfy |λ|≤1.',32)
    b+=c(625,'The fixed eigenvalue 2 rules out every c.',26,MUTED)
    save(9,b,dict(unitDiskRadius=1,excludedEigenvalue=2))

    v=[1,1,-2];p0=[[F(x*y,6) for y in v] for x in v]
    p2=[[F(int(i==j))-F(1,3) for j in range(3)] for i in range(3)]
    b=heading('P=A(c)/2 · ONLY c=0 AND c=2 GIVE PROJECTIONS')
    b+=block(75,190,p0,'c=0: rank 1',GREEN,cell=72,size=25)
    b+=block(495,190,p2,'c=2: rank 2',BLUE,cell=72,size=25)
    b+=c(440,'Eigenvalues: 0, c/2, 1',34,GOLD)
    b+=c(535,'P²=P ⇔ c/2 ∈ {0,1}',34)
    b+=c(625,'Symmetry makes these orthogonal projections.',26,MUTED)
    save(10,b,dict(atZero=rationals(p0),atTwo=rationals(p2)))

    b=heading('SVD REVIEW · TWO GRAM MATRICES REVEAL THE SINGULAR DIRECTIONS')
    b+=c(130,'A = UΣVᵀ',43)
    b+=c(260,'AᵀA = VΣᵀΣVᵀ',37,BLUE)
    b+=c(385,'AAᵀ = UΣΣᵀUᵀ',37,GREEN)+rule(445)
    b+=c(535,'Positive eigenvalues: σ₁²,…,σᵣ²',32,GOLD)
    b+=c(620,'Full sizes: U m×m, Σ m×n, V n×n.',26,MUTED)
    save(11,b)

    b=heading('SIGNS MUST MATCH · THE REVIEW RESOLVES THE EARLIER SVD MISMATCH')
    b+=c(135,'Choose vᵢ, then set uᵢ=Avᵢ/σᵢ.',33)
    b+=c(250,'v₂=(1,−1)ᵀ/√2',34,BLUE)
    b+=c(355,'Av₂=(0,−3√2)ᵀ ⇒ u₂=−e₂',31,GOLD)
    b+=block(90,470,A29,'A from Lecture 29',GREEN)+block(525,470,U29,'matching U',BLUE)
    b+=c(625,'Independent eigenvector signs can give the wrong product.',24,MUTED)
    save(12,b,dict(A=A29,Vnumerator=V29_NUM,VdenominatorSquared=2,U=U29,singularValuesSquared=[32,18]))

    b=heading('Σ=diag(3,2) · POSITIVE SINGULAR VALUES GUARANTEE INVERTIBILITY HERE')
    b+=block(325,145,[[3,0],[0,2]],'Σ',GREEN)
    b+=c(350,'rank A=2;  |det A|=6',35,BLUE)
    b+=c(455,'A⁻¹ = V diag(1/3,1/2)Uᵀ',32,GOLD)+rule(510)
    b+=c(595,'A singular-value diagonal has no negative entries.',27,MUTED)
    save(13,b,dict(singularValues=[3,2],rank=2,absoluteDeterminant=6))

    b=heading('Σ=diag(3,0) · THE FOUR SUBSPACES ARE VISIBLE IN THE FACTORS')
    b+=c(130,'A = 3u₁v₁ᵀ',40)
    for x,y,title,sub,col in [(210,270,'Row space','span{v₁}',BLUE),(590,270,'Column space','span{u₁}',GREEN),(210,450,'Nullspace','span{v₂}',GOLD),(590,450,'Left nullspace','span{u₂}',GOLD)]:
        b+=text(x,y,title,28,col,'middle')+text(x,y+55,sub,29,col,'middle')
    b+=c(615,'Av₂=0;  Aᵀu₂=0;  rank=1;  nullity=1.',27,MUTED)
    save(14,b,dict(example=rationals(RANK_ONE),rightNumerators=[[3,4],[-4,3]],rightDenominator=5,U=eye(2),singularValues=[3,0]))

    b=heading('SYMMETRIC AND ORTHOGONAL · INTERSECT TWO SPECTRAL RESTRICTIONS')
    b+=c(140,'Symmetric ⇒ λ real',36,GREEN)
    b+=c(265,'Orthogonal ⇒ |λ|=1',36,BLUE)+rule(325)
    b+=c(435,'λ ∈ {−1,1}',45,GOLD)
    b+=c(555,'Rᵀ=R; RᵀR=I ⇒ R²=I',33)
    b+=c(625,'A unit-modulus eigenvalue need not equal +1.',25,MUTED)
    save(15,b)

    b=heading('TRUE OR FALSE · REAL SYMMETRIC ORTHOGONAL MATRICES')
    for y,label,answer,col in [(145,'Always positive definite?','No',GOLD),(270,'Always distinct eigenvalues?','No',GOLD),(395,'Always diagonalizable?','Yes',GREEN),(520,'Always invertible?','Yes',GREEN)]:
        b+=text(65,y,label,28,INK)+text(665,y,answer,35,col,'middle')
    b+=c(625,'Positive definite within this class ⇔ R=I.',28,BLUE)
    save(16,b,dict(counterexample=REFLECTION))

    b=heading('FROM AN INVOLUTION TO A PROJECTION · KEEP THE +1 EIGENSPACE')
    b+=c(135,'P₊ = (I+R)/2',41)
    b+=c(250,'P₊² = (I+2R+R²)/4 = P₊',32,BLUE)
    b+=c(355,'λ=+1 ↦ 1;   λ=−1 ↦ 0',33,GOLD)+rule(415)
    b+=c(510,'P₋ = (I−R)/2;  P₊+P₋=I',32)
    b+=c(610,'P₊P₋=0;   R=P₊−P₋=2P₊−I.',28,MUTED)
    save(17,b,dict(reflection=REFLECTION,plusProjector=[[1,0],[0,0]],minusProjector=[[0,0],[0,1]]))
    print('Drew 17 Lecture 32 SVG figures with verified review data.')

if __name__=='__main__':main()
