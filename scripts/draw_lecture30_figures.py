#!/usr/bin/env python3
"""Draw Lecture 30's linear maps, coordinate constructions, and polynomial matrices."""
from pathlib import Path
from math import sqrt
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture30_book import CHAPTERS,P,LAMBDA,Q0,REFLECTION,S,V,W,C,D

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-30/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
HOUSE=[[[.4,.3],[2,.3],[2,1.7],[1.2,2.6],[.4,1.7],[.4,.3]],[[1,.3],[1,1],[1.4,1],[1.4,.3]]]
R=[[1/sqrt(2),-1/sqrt(2)],[1/sqrt(2),1/sqrt(2)]]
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
def axes(x,y,rx,ry):return d.line(x-rx,y,x+rx,y,MUTED,.8,arrow=True)+d.line(x,y+ry,x,y-ry,MUTED,.8,arrow=True)
def path(points,color,width=2):
    return '<path d="'+' '.join(('M' if i==0 else 'L')+f'{x:.5f} {y:.5f}' for i,(x,y) in enumerate(points))+'" fill="none" stroke="'+color+'" stroke-width="'+str(width)+'"/>'
def transform(a,paths):return [[[sum(a[i][j]*v[j] for j in range(2)) for i in range(2)] for v in points] for points in paths]
def draw_paths(paths,ox,oy,scale,color):return ''.join(path([(ox+scale*x,oy-scale*y) for x,y in points],color,2.5) for points in paths)
def arr(ox,oy,v,scale,color):return d.line(ox,oy,ox+scale*v[0],oy-scale*v[1],color,2,arrow=True)

def main():
    b=heading('PROJECTION BEFORE COORDINATES · A MAP CAN BE DEFINED GEOMETRICALLY')
    ox,oy,s=210,490,78
    b+=d.line(ox-85,oy+85,ox+280,oy-280,GREEN,2)
    b+=d.dot(ox,oy,INK,4)+text(ox-22,oy+23,'0',22,MUTED)
    v=[.5,3.5];w=[2.5,-.5];pv=[2,2];pw=[1,1]
    for z,t,col,dx,dy in [(v,'v',BLUE,-22,-12),(w,'w',GOLD,8,18),(pv,'T(v)',GREEN,10,-8),(pw,'T(w)',GREEN,-62,-4)]:
        b+=arr(ox,oy,z,s,col)+text(ox+s*z[0]+dx,oy-s*z[1]+dy,t,26,col)
    for a,p in [(v,pv),(w,pw)]:b+=d.line(ox+s*a[0],oy-s*a[1],ox+s*p[0],oy-s*p[1],MUTED,1.2,dash='5 5')
    b+=text(525,210,'fixed line',26,GREEN)+text(525,255,'through zero',24,GREEN)
    b+=c(610,'The output is the perpendicular foot on the line.',27,MUTED)
    save(1,b,dict(v=v,w=w,projected=[pv,pw],line=[1,1]))

    b=heading('LINEARITY · THE SAME COEFFICIENTS BEFORE AND AFTER THE MAP')
    b+=c(140,'T(v+w) = T(v)+T(w)',37)
    b+=c(265,'T(cv) = cT(v)',39,BLUE)+rule(325)
    b+=c(425,'T(av+bw) = aT(v)+bT(w)',34,GOLD)
    b+=c(535,'Every v,w and every real a,b.',29)
    b+=c(615,'In particular: T(0)=0.',28,MUTED)
    save(2,b)

    b=heading('TRANSLATION · ADDING A FIXED NONZERO VECTOR BREAKS LINEARITY')
    b+=c(135,'T(v) = v+v₀;   v₀ ≠ 0',36)
    b+=c(250,'T(0) = v₀ ≠ 0',39,GOLD)+rule(310)
    b+=c(405,'T(2v) = 2v+v₀',35,BLUE)
    b+=c(505,'2T(v) = 2v+2v₀',35,GOLD)
    b+=c(613,'The fixed shift occurs once on the first line, twice on the second.',23,MUTED)
    save(3,b)

    b=heading('LENGTH · PRESERVING ZERO IS NOT SUFFICIENT FOR LINEARITY')
    b+=c(135,'L(v) = ‖v‖',41)
    b+=c(255,'L(−v) = ‖v‖ > 0',37,BLUE)
    b+=c(365,'−L(v) = −‖v‖ < 0',37,GOLD)+rule(420)
    b+=c(515,'L(cv) = |c| L(v)',34)
    b+=c(615,'For nonzero v, negative scaling fails.',27,MUTED)
    save(4,b)

    b=heading('ROTATION · THE PARALLELOGRAM ADDITION RULE IS PRESERVED')
    v=[1.8,.2];w=[.2,1.2];z=[2,1.4];paths=[[[0,0],v,z,w,[0,0]]]
    for ox,points,col,label in [(140,paths,BLUE,'before'),(545,transform(R,paths),GREEN,'after 45°')]:
        b+=text(ox+35,125,label,28,col,'middle')+d.line(ox-70,365,ox+185,365,MUTED,.8,arrow=True)+d.line(ox,410,ox,170,MUTED,.8,arrow=True)
        b+=draw_paths(points,ox,365,75,col)
        diag=z if col==BLUE else transform(R,[[z]])[0][0]
        b+=arr(ox,365,diag,75,GOLD)
    b+=d.line(350,285,400,285,MUTED,1.5,arrow=True)
    b+=rule(460)+c(540,'R(v+w) = Rv+Rw',35)
    b+=c(615,'R₄₅ = (1/√2)[1 −1;1 1]',29,BLUE)
    save(5,b,dict(matrix=R,input=paths,output=transform(R,paths)))

    output=transform(R,HOUSE)
    b=heading('A WHOLE FIGURE · TRANSFORM EVERY VERTEX AND EVERY EDGE')
    for ox,paths,col,label in [(165,HOUSE,BLUE,'input house'),(580,output,GREEN,'rotated house')]:
        b+=text(ox+35,125,label,27,col,'middle')+d.line(ox-100,460,ox+155,460,MUTED,.8,arrow=True)+d.line(ox,490,ox,170,MUTED,.8,arrow=True)
        b+=draw_paths(paths,ox,460,83,col)+text(ox-20,485,'0',21,MUTED)
    b+=d.line(355,320,410,320,GOLD,1.8,arrow=True)+text(382,294,'R₄₅',24,GOLD,'middle')
    b+=rule(525)+c(595,'Same 45° rotation for the walls, roof, and door.',27,MUTED)
    save(6,b,dict(kind='house',matrix=R,input=HOUSE,output=output,angleDegrees=45))

    output=transform(REFLECTION,HOUSE)
    b=heading('MATRIX ACTION · REFLECTION ACROSS THE HORIZONTAL AXIS')
    for ox,paths,col,label in [(150,HOUSE,BLUE,'input'),(560,output,GREEN,'reflected output')]:
        b+=text(ox+55,110,label,27,col,'middle')+axes(ox,325,155,195)
        b+=draw_paths(paths,ox,325,65,col)+text(ox-20,350,'0',21,MUTED)
    b+=d.line(350,325,410,325,GOLD,1.8,arrow=True)+text(380,295,'F',25,GOLD,'middle')
    b+=rule(545)+c(610,'F = diag(1,−1);  (x,y) ↦ (x,−y)',31)
    save(7,b,dict(kind='house',matrix=REFLECTION,input=HOUSE,output=output))

    b=heading('DOMAIN AND CODOMAIN · INPUT COUNTS COLUMNS, OUTPUT COUNTS ROWS')
    b+=c(135,'T: R³ → R²',39)
    b+=block(110,270,[['a₁₁','a₁₂','a₁₃'],['a₂₁','a₂₂','a₂₃']],'A: 2 × 3',GREEN,cell=75,size=27)
    b+=block(405,250,[['x₁'],['x₂'],['x₃']],'input: 3 × 1',BLUE)
    b+=text(525,335,'=',31,MUTED)+block(615,270,[['y₁'],['y₂']],'output',GOLD)
    b+=rule(455)+c(545,'General rule: m × n matrix for Rⁿ → Rᵐ',30)
    b+=c(618,'Every input basis vector contributes one column.',26,MUTED)
    save(8,b)

    b=heading('BASIS DATA · N OUTPUT VECTORS DETERMINE THE ENTIRE LINEAR MAP')
    for x,t,col in [(210,'input basis',BLUE),(590,'chosen images',GREEN)]:b+=text(x,125,t,29,col,'middle')
    for y,left,right in [(225,'v₁','T(v₁)'),(315,'v₂','T(v₂)'),(405,'vₙ','T(vₙ)')]:
        b+=text(210,y,left,34,BLUE,'middle')+d.line(285,y-10,500,y-10,GOLD,1.5,arrow=True)+text(590,y,right,34,GREEN,'middle')
    b+=rule(465)+c(545,'T(Σⱼ cⱼvⱼ) = Σⱼ cⱼT(vⱼ)',33)
    b+=c(618,'Unique basis expansion makes the rule well-defined.',25,MUTED)
    save(9,b)

    b=heading('SAME VECTOR · TWO COORDINATE COLUMNS')
    b+=block(50,180,S,'basis columns S',GREEN,cell=56,size=28)
    b+=block(360,180,[[1],[2],[4]],'new coordinates',BLUE)
    b+=text(500,247,'=',32,MUTED)+block(615,180,[[3],[2],[4]],'standard',GOLD)
    b+=rule(390)+c(480,'(3,2,4)ᵀ = 1s₁+2s₂+4s₃',32)
    b+=c(575,'v = S[v]ₛ',36,BLUE)
    save(10,b,dict(S=S,coordinates=[1,2,4],standard=[3,2,4]))

    b=heading('TWO BASES · THE SAME TRANSFORMATION IN COORDINATES')
    for x,y,label,col in [(175,180,'c',BLUE),(625,180,'Vc',BLUE),(175,410,'Ac',GREEN),(625,410,'BVc',GREEN)]:b+=text(x,y,label,36,col,'middle')
    b+=d.line(235,169,550,169,GOLD,1.7,arrow=True)+text(400,140,'V',27,GOLD,'middle')
    b+=d.line(625,215,625,355,GREEN,1.7,arrow=True)+text(660,290,'B',27,GREEN)
    b+=d.line(175,215,175,355,BLUE,1.7,arrow=True)+text(135,290,'A',27,BLUE)
    b+=d.line(550,397,235,397,GOLD,1.7,arrow=True)+text(400,445,'W⁻¹',27,GOLD,'middle')
    b+=rule(495)+c(575,'A = W⁻¹BV  ⇔  BV = WA',35)
    save(11,b)

    b=heading('ADAPTED PROJECTION BASIS · KEEP THE LINE, KILL THE PERPENDICULAR')
    b+=text(220,140,'q₁ along the line',28,GREEN,'middle')+text(590,140,'q₂ perpendicular',28,BLUE,'middle')
    b+=text(220,245,'T(q₁)=q₁',34,GREEN,'middle')+text(590,245,'T(q₂)=0',34,BLUE,'middle')
    b+=block(330,350,LAMBDA,'Λ',GREEN)
    b+=c(535,'(c₁,c₂)ᵀ ↦ (c₁,0)ᵀ',34,GOLD)
    b+=c(620,'Eigenvalues 1 and 0; Λ²=Λ.',28,MUTED)
    save(12,b,dict(matrix=LAMBDA))

    b=heading('STANDARD COORDINATES · THE SAME PROJECTION ONTO THE 45° LINE')
    b+=block(80,170,[['1/2','1/2'],['1/2','1/2']],'P',GREEN,size=27)
    b+=block(340,170,Q0,'√2 Q',BLUE)+block(590,170,LAMBDA,'Λ',GOLD)
    b+=c(365,'P = QΛQᵀ;  QᵀPQ = Λ',34)
    b+=c(465,'P(x,y)ᵀ = ((x+y)/2,(x+y)/2)ᵀ',29,BLUE)+rule(515)
    b+=c(600,'P²=P;  Pᵀ=P;  rank P=1',31)
    save(13,b,dict(P=[[float(x) for x in row] for row in P],Qnumerator=Q0,QdenominatorSquared=2,Lambda=LAMBDA))

    b=heading('COLUMN CONSTRUCTION · TRANSFORM, THEN EXPRESS IN THE OUTPUT BASIS')
    b+=c(135,'Input basis vector vⱼ',35,BLUE)
    b+=d.line(400,165,400,215,GOLD,1.6,arrow=True)+c(265,'Apply T: T(vⱼ)',35,GREEN)
    b+=d.line(400,295,400,345,GOLD,1.6,arrow=True)+c(400,'T(vⱼ) = Σᵢ aᵢⱼwᵢ',34)
    b+=d.line(400,430,400,477,GOLD,1.6,arrow=True)+c(535,'Column j = (a₁ⱼ,…,aₘⱼ)ᵀ',33,BLUE)
    b+=c(620,'Use output coordinates, not an unconverted output vector.',24,MUTED)
    save(14,b)

    b=heading('WORKED COORDINATE MATRIX · DIFFERENT INPUT AND OUTPUT BASES')
    b+=block(85,145,V,'V',BLUE)+block(335,145,W,'W',GREEN)+block(585,145,[[1,'1/2'],[0,0]],'C',GOLD,size=27)
    b+=c(335,'PV = WC;  C = W⁻¹PV',33)
    b+=c(435,'c=(2,3)ᵀ  ⇒  v=Vc=(5,2)ᵀ',31,BLUE)
    b+=c(535,'Cc=(7/2,0)ᵀ;  WCc=(7/2,7/2)ᵀ',29,GREEN)
    b+=c(620,'The last vector equals Pv.',27,MUTED)
    save(15,b,dict(P=[[float(x) for x in row] for row in P],V=V,W=W,C=[[float(x) for x in row] for row in C],inputCoordinates=[2,3],input=[5,2],outputCoordinates=[3.5,0],output=[3.5,3.5]))

    b=heading('FUNCTIONS AS VECTORS · DIFFERENTIATE AN ENTIRE POLYNOMIAL SPACE')
    b+=text(220,135,'Input basis of P₂',29,BLUE,'middle')+text(605,135,'Output in P₁',29,GREEN,'middle')
    for y,left,right in [(245,'1','0'),(350,'x','1'),(455,'x²','2x')]:
        b+=text(220,y,left,37,BLUE,'middle')+d.line(300,y-10,520,y-10,GOLD,1.5,arrow=True)+text(605,y,right,37,GREEN,'middle')
    b+=rule(515)+c(600,'c₁+c₂x+c₃x²  ↦  c₂+2c₃x',33)
    save(16,b)

    b=heading('DERIVATIVE MATRIX · A THREE-DIMENSIONAL SPACE MAPS TO TWO')
    b+=block(280,145,D,'D: P₂ → P₁',GREEN,cell=75)
    b+=c(355,'(c₁,c₂,c₃)ᵀ ↦ (c₂,2c₃)ᵀ',33,BLUE)
    b+=c(455,'D(3+2x+4x²)=2+8x',32,GOLD)+rule(505)
    b+=c(575,'Second derivative: [0 1]D=[0 0 2]',28)
    b+=c(625,'Constants are lost; there is no two-sided inverse.',25,MUTED)
    save(17,b,dict(matrix=D,exampleInput=[3,2,4],exampleOutput=[2,8],secondDerivative=[0,0,2]))
    print('Drew 17 Lecture 30 SVG figures with computed house geometry.')

if __name__=='__main__':main()
