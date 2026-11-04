#!/usr/bin/env python3
"""Draw Lecture 29's SVD mathematics and computed geometry as editable SVGs."""
from pathlib import Path
from math import sin,cos,pi,sqrt
from html import escape
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture29_book import CHAPTERS,A,G,H,B,GB,HB,V0,U,UB0,VB

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-29/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
def c(y,s,size=31,color=GREEN):return text(400,y,s,size,color,'middle')
def heading(s):return text(30,38,s,12,MUTED,cls='small')
def rule(y):return d.line(40,y,760,y,MUTED,.7)
def block(x,y,rows,label,color=GREEN,cell=64,size=29):
    w=len(rows[0])*cell+14
    return text(x+w/2,y-21,label,28,color,'middle')+matrix(x,y,rows,size=size,cell=cell,color=color)
def save(i,b,extra=None):
    ch=CHAPTERS[i-1]
    if extra:b+=meta('mathematics',extra)
    d.save(ch['figure'],ch['title'],ch['caption'],b,650)
def axes(x,y,rx,ry):return d.line(x-rx,y,x+rx,y,MUTED,.8,arrow=True)+d.line(x,y+ry,x,y-ry,MUTED,.8,arrow=True)
def path(points,color,width=2):
    return '<path d="'+' '.join(('M' if i==0 else 'L')+f'{x:.4f} {y:.4f}' for i,(x,y) in enumerate(points))+'" fill="none" stroke="'+color+'" stroke-width="'+str(width)+'"/>'
def vector(ox,oy,v,scale,color):return d.line(ox,oy,ox+v[0]*scale,oy-v[1]*scale,color,2.4,arrow=True)

def main():
    b=heading('SINGULAR VALUE DECOMPOSITION · EVERY REAL MATRIX')
    b+=c(135,'A = UΣVᵀ',46)
    for x,t,s,col in [(160,'U','orthogonal',GREEN),(400,'Σ','diagonal ≥ 0',GOLD),(640,'V','orthogonal',BLUE)]:
        b+=text(x,265,t,43,col,'middle')+text(x,315,s,26,col,'middle')
    b+=rule(370)+c(460,'Symmetric positive definite: A = QΛQᵀ',30)
    b+=c(555,'Choose U = V = Q and Σ = Λ.',31,BLUE)
    b+=c(618,'General matrices need separate input and output bases.',24,MUTED)
    save(1,b)

    b=heading('COMPUTED GEOMETRY · THE FIRST MATRIX MAPS THE UNIT CIRCLE')
    b+=text(195,130,'Input: ‖x‖=1',27,GREEN,'middle')+text(585,130,'Output: Ax',27,BLUE,'middle')
    b+=axes(195,300,115,115)+axes(585,300,180,145)
    points=[];mapped=[]
    for j in range(181):
        t=2*pi*j/180;x,y=cos(t),sin(t);z=[4*x+4*y,-3*x+3*y]
        points.append([x,y]);mapped.append(z)
    b+=path([(195+85*x,300-85*y) for x,y in points],GREEN)
    b+=path([(585+26*x,300-26*y) for x,y in mapped],BLUE)
    v1=[1/sqrt(2),1/sqrt(2)];v2=[1/sqrt(2),-1/sqrt(2)]
    b+=vector(195,300,v1,85,GOLD)+vector(195,300,v2,85,BLUE)
    b+=text(268,232,'v₁',25,GOLD)+text(268,380,'v₂',25,BLUE)
    b+=vector(585,300,[4*sqrt(2),0],26,GOLD)+vector(585,300,[0,-3*sqrt(2)],26,GREEN)
    b+=text(671,282,'σ₁u₁',24,GOLD)+text(599,425,'σ₂u₂',24,GREEN)
    b+=d.line(333,300,380,300,GOLD,1.8,arrow=True)+text(357,275,'A',25,GOLD,'middle')
    b+=rule(485)+c(555,'A = [4 4; −3 3]',31)
    b+=c(618,'Semiaxis lengths: 4√2 and 3√2',28,MUTED)
    save(2,b,dict(matrix=A,input=points,output=mapped,vectors=[v1,v2],singularValues=[4*sqrt(2),3*sqrt(2)]))

    b=heading('MATCHED DIRECTIONS · UNIT VECTORS AND POSITIVE STRETCHES')
    b+=c(135,'Avᵢ = σᵢuᵢ',44)
    for y,s,col in [(265,'Vᵣ = [v₁ ⋯ vᵣ]',BLUE),(370,'Uᵣ = [u₁ ⋯ uᵣ]',GREEN),(485,'AVᵣ = UᵣΣᵣ',GOLD)]:b+=c(y,s,35,col)
    b+=rule(535)+c(608,'‖vᵢ‖ = ‖uᵢ‖ = 1;  σᵢ = ‖Avᵢ‖ > 0',28,MUTED)
    save(3,b)

    b=heading('FULL SVD DIMENSIONS · COMPLETE BOTH ORTHONORMAL BASES')
    for x,y,w,h,label,sub,col in [(70,135,160,230,'U','m × m',GREEN),(315,170,170,160,'Σ','m × n',GOLD),(570,135,160,230,'Vᵀ','n × n',BLUE)]:
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" fill-opacity=".05" stroke="{col}"/>'
        b+=text(x+w/2,y+h/2,label,40,col,'middle')+text(x+w/2,y+h/2+40,sub,24,col,'middle')
    b+=text(270,265,'×',32,MUTED,'middle')+text(530,265,'×',32,MUTED,'middle')
    b+=c(440,'V: row space r  +  nullspace n−r',28,BLUE)
    b+=c(520,'U: column space r  +  left nullspace m−r',28,GREEN)
    b+=c(613,'Σ has r positive diagonal entries; all other entries are zero.',23,MUTED)
    save(4,b)

    b=heading('SINGULAR COORDINATES · READ THE PRODUCT FROM RIGHT TO LEFT')
    labels=[('x',BLUE),('Vᵀx',BLUE),('ΣVᵀx',GOLD),('UΣVᵀx',GREEN)]
    for i,(s,col) in enumerate(labels):
        x=100+200*i;b+=text(x,245,s,29,col,'middle')
        if i:b+=d.line(x-130,234,x-70,234,MUTED,1.5,arrow=True)
    b+=text(300,325,'input coordinates',21,BLUE,'middle')
    b+=text(500,325,'stretch / kill',21,GOLD,'middle')
    b+=text(700,325,'output',21,GREEN,'middle')
    b+=rule(405)+c(500,'AV = UΣ',38)+c(590,'A = UΣVᵀ',38,BLUE)
    save(5,b)

    b=heading('REMOVE U · SYMMETRY REVEALS THE RIGHT SINGULAR VECTORS')
    b+=c(140,'AᵀA = VΣᵀ(UᵀU)ΣVᵀ',34)
    b+=c(250,'UᵀU = Iₘ',33,GOLD)+c(355,'AᵀA = V(ΣᵀΣ)Vᵀ',37,BLUE)
    b+=rule(410)+c(495,'AᵀAvᵢ = σᵢ²vᵢ',36)
    b+=c(596,'Eigenvalues are σ₁²,…,σᵣ², then n−r zeros.',26,MUTED)
    save(6,b)

    b=heading('TWO GRAM MATRICES · THEIR POSITIVE EIGENVALUES AGREE')
    b+=text(210,150,'AᵀA',39,BLUE,'middle')+text(590,150,'AAᵀ',39,GREEN,'middle')
    b+=text(210,240,'vᵢ',38,BLUE,'middle')+text(590,240,'uᵢ',38,GREEN,'middle')
    b+=d.line(265,230,530,230,GOLD,1.7,arrow=True)+text(400,202,'apply A / σᵢ',24,GOLD,'middle')
    b+=c(350,'Aᵀuᵢ = σᵢvᵢ;  Avᵢ = σᵢuᵢ',32)
    b+=rule(405)+c(490,'Positive spectrum on both sides: σ₁²,…,σᵣ²',28)
    b+=text(210,585,'n−r zero eigenvalues',24,BLUE,'middle')+text(590,585,'m−r zero eigenvalues',24,GREEN,'middle')
    save(7,b)

    b=heading('FIRST EXAMPLE · RIGHT EIGENVECTORS MUST BE NORMALIZED')
    b+=block(125,155,A,'A')+block(525,155,G,'AᵀA',BLUE)
    b+=c(345,'v₁ = (1,1)ᵀ/√2;  λ₁ = 32',31,GOLD)
    b+=c(455,'v₂ = (1,−1)ᵀ/√2;  λ₂ = 18',31,BLUE)
    b+=rule(510)+c(595,'σ₁ = √32;   σ₂ = √18',34)
    save(8,b,dict(A=A,gram=G,eigenvalues=[32,18],unnormalizedVectors=[[1,1],[1,-1]]))

    b=heading('TWO FACTORS KNOWN · THE LEFT VECTORS STILL NEED MATCHING')
    b+=block(325,145,V0,'√2 V',BLUE)
    b+=c(335,'Σ = diag(4√2,3√2)',37,GOLD)
    b+=c(440,'Vᵀ = V;  VᵀV = I₂',33,BLUE)+rule(490)
    b+=c(585,'A = UΣVᵀ;  find compatible U.',31)
    save(9,b,dict(Vnumerator=V0,VdenominatorSquared=2,singularValuesSquared=[32,18]))

    b=heading('FIRST EXAMPLE · LEFT EIGENVECTORS LIE ON THE COORDINATE AXES')
    b+=block(310,145,H,'AAᵀ',GREEN,cell=85)
    b+=c(360,'Eigenline 1: span{e₁}, eigenvalue 32',29,GOLD)
    b+=c(450,'Eigenline 2: span{e₂}, eigenvalue 18',29,BLUE)
    b+=rule(505)+c(592,'Each eigenline allows both signs.',31,MUTED)
    save(10,b,dict(leftGram=H))

    b=heading('SIGN CORRECTION · PAIR LEFT AND RIGHT VECTORS THROUGH A')
    b+=c(145,'v₂ = (1,−1)ᵀ/√2',34,BLUE)
    b+=c(250,'Av₂ = (0,−3√2)ᵀ',35,GOLD)
    b+=c(350,'u₂ = Av₂/σ₂ = −e₂',35,GREEN)+rule(395)
    b+=block(125,475,U,'U',GREEN)+text(400,530,'ΣVᵀ',32,GOLD,'middle')+block(550,475,A,'UΣVᵀ = A',BLUE)
    b+=text(305,532,'×',29,MUTED)+text(475,532,'=',29,MUTED)
    b+=c(625,'Keep σ₂ positive. Match the vector signs.',27,MUTED)
    save(11,b,dict(U=U,A=A,chosenVnumerator=V0,incorrectProduct=[[4,4],[3,-3]]))

    b=heading('RANK-ONE EXAMPLE · ORTHOGONAL LINES IN INPUT AND OUTPUT')
    b+=text(205,130,'Input space',27,BLUE,'middle')+text(595,130,'Output space',27,GREEN,'middle')
    b+=axes(205,310,145,145)+axes(595,310,145,145)
    vectors=[([.8,.6],BLUE),([.6,-.8],GOLD)]
    for v,col in vectors:b+=d.line(205-v[0]*125,310+v[1]*125,205+v[0]*125,310-v[1]*125,col,2)
    for v,col in [([1/sqrt(5),2/sqrt(5)],GREEN),([2/sqrt(5),-1/sqrt(5)],GOLD)]:
        b+=d.line(595-v[0]*125,310+v[1]*125,595+v[0]*125,310-v[1]*125,col,2)
    b+=text(280,215,'row',24,BLUE)+text(270,432,'null',24,GOLD)
    b+=text(625,190,'column',24,GREEN)+text(665,395,'left null',22,GOLD)
    b+=d.line(370,300,425,300,MUTED,1.7,arrow=True)+text(398,275,'B',26,MUTED,'middle')
    b+=rule(485)+c(555,'B = [4 3; 8 6] = (1,2)ᵀ(4,3)',31)
    b+=c(620,'The input null line maps to zero.',27,MUTED)
    save(12,b,dict(matrix=B,row=[4,3],null=[3,-4],column=[1,2],leftNull=[2,-1]))

    b=heading('NORMALIZE EACH SIDE · A RANK-ONE OUTER PRODUCT')
    b+=c(145,'v₁ = (4/5,3/5)ᵀ',37,BLUE)
    b+=c(255,'u₁ = (1,2)ᵀ/√5',37,GREEN)
    b+=c(365,'Bv₁ = (5,10)ᵀ = 5√5 u₁',32,GOLD)
    b+=rule(420)+c(505,'σ₁ = 5√5 = √125',36)
    b+=c(605,'B = σ₁u₁v₁ᵀ',38,BLUE)
    save(13,b)

    b=heading('RANK-ONE GRAM MATRIX · ONE POSITIVE EIGENVALUE AND ONE ZERO')
    b+=block(310,145,GB,'BᵀB',BLUE,cell=85)
    b+=c(350,'Trace 125; determinant 0',34,GOLD)
    b+=c(455,'Eigenvalues 125 and 0',34)
    b+=rule(510)+c(595,'Singular values 5√5 and 0',33,BLUE)
    save(14,b,dict(gram=GB,eigenvalues=[125,0]))

    b=heading('COMPLETE RANK-ONE SVD · THE NULL DIRECTIONS MULTIPLY ZERO')
    b+=block(90,155,UB0,'√5 U',GREEN)+block(525,155,[['4/5','3/5'],['3/5','−4/5']],'V',BLUE,size=27)
    b+=c(350,'Σ = diag(5√5,0)',37,GOLD)
    b+=c(450,'UΣ = [5 0; 10 0]',33)
    b+=c(550,'UΣVᵀ = [4 3; 8 6]',35,BLUE)
    b+=c(625,'One nonzero rank-one term reconstructs B.',25,MUTED)
    save(15,b,dict(Unumerator=UB0,UdenominatorSquared=5,V=[[float(v) for v in row] for row in VB],B=B,singularValuesSquared=[125,0]))

    b=heading('FOUR FUNDAMENTAL SUBSPACES · THE SVD CHOOSES ALL FOUR BASES')
    boxes=[(50,135,'Row space','v₁,…,vᵣ','dimension r',BLUE),(430,135,'Column space','u₁,…,uᵣ','dimension r',GREEN),(50,375,'Nullspace','vᵣ₊₁,…,vₙ','dimension n−r',GOLD),(430,375,'Left nullspace','uᵣ₊₁,…,uₘ','dimension m−r',GOLD)]
    for x,y,title,sub,last,col in boxes:
        b+=f'<rect x="{x}" y="{y}" width="320" height="190" rx="4" fill="{col}" fill-opacity=".04" stroke="{col}"/>'
        b+=text(x+160,y+48,title,29,col,'middle')+text(x+160,y+105,sub,29,col,'middle')+text(x+160,y+155,last,23,MUTED,'middle')
    b+=d.line(375,225,425,225,MUTED,1.8,arrow=True)
    b+=c(625,'Input space Rⁿ                     Output space Rᵐ',25,MUTED)
    save(16,b)

    b=heading('INDEPENDENT STRETCHES · SUM THE MATCHED RANK-ONE PIECES')
    b+=c(140,'A = Σᵢ₌₁ʳ σᵢuᵢvᵢᵀ',39)
    b+=c(260,'Ax = Σᵢ₌₁ʳ σᵢ(vᵢᵀx)uᵢ',35,BLUE)
    b+=rule(325)+c(420,'‖Ax‖² = Σᵢ₌₁ʳ σᵢ²(vᵢᵀx)²',32,GOLD)
    b+=c(525,'Largest unit-vector stretch: σ₁',31)
    b+=c(615,'A null direction has stretch zero.',27,MUTED)
    save(17,b)
    print('Drew 17 Lecture 29 SVG figures, including computed geometry.')

if __name__=='__main__':main()
