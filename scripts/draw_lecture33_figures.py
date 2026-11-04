#!/usr/bin/env python3
"""Draw Lecture 33's inverse and pseudoinverse mathematics as editable SVGs."""
from pathlib import Path
from fractions import Fraction as F
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture33_book import CHAPTERS,TALL,LEFT,WIDE,RIGHT,PROJECTOR,RANK_ONE,PINV,SIGMA,SIGMA_PLUS

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-33/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
def c(y,s,size=31,color=GREEN):return text(400,y,s,size,color,'middle')
def heading(s):return text(30,38,s,12,MUTED,cls='small')
def rule(y):return d.line(40,y,760,y,MUTED,.7)
def block(x,y,rows,label,color=GREEN,cell=64,size=29):
    width=len(rows[0])*cell+14
    return text(x+width/2,y-21,label,28,color,'middle')+matrix(x,y,rows,size=size,cell=cell,color=color)
def rationals(a):return [[str(v) for v in row] for row in a]
def save(i,b,extra=None):
    ch=CHAPTERS[i-1]
    if extra:b+=meta('mathematics',extra)
    d.save(ch['figure'],ch['title'],ch['caption'],b,650)
def box(x,y,w,h,title,subtitle,color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{color}" fill-opacity=".04" stroke="{color}"/>'+text(x+w/2,y+48,title,28,color,'middle')+text(x+w/2,y+100,subtitle,24,color,'middle')

def main():
    b=heading('RANK CASES · AN m × n MATRIX OF RANK r')
    for x,y,title,sub,col in [(50,125,'Two-sided inverse','r=m=n',GREEN),(430,125,'Left inverse','r=n≤m',BLUE),(50,355,'Right inverse','r=m≤n',GOLD),(430,355,'Pseudoinverse','every rank r',GREEN)]:
        b+=box(x,y,320,155,title,sub,col)
    b+=c(610,'Strict rank deficiency r<min(m,n): neither one-sided inverse.',25,MUTED)
    save(1,b)

    b=heading('FULL COLUMN RANK · UNIQUENESS WITHOUT GUARANTEED CONSISTENCY')
    b+=c(135,'rank A=n;  m≥n',38)
    b+=c(265,'N(A)={0};  row space=Rⁿ',34,BLUE)
    b+=c(395,'Ax₁=Ax₂ ⇒ x₁=x₂',35,GOLD)+rule(455)
    b+=c(545,'A tall matrix reaches only its column space.',29)
    b+=c(620,'If a solution exists, it is unique.',27,MUTED)
    save(2,b)

    b=heading('CANONICAL LEFT INVERSE · A COMPLETE TALL EXAMPLE')
    b+=block(100,155,TALL,'T: 3×2',GREEN)
    b+=block(465,155,LEFT,'L: 2×3',BLUE,size=27)
    b+=c(380,'L=(TᵀT)⁻¹Tᵀ',36,GOLD)
    b+=c(480,'LT=I₂',42)
    b+=c(600,'The reverse product TL is a 3×3 projector.',28,MUTED)
    save(3,b,dict(T=TALL,L=rationals(LEFT),gram=[[2,1],[1,2]]))

    b=heading('STRICT RECTANGLE · TWO IDENTITIES HAVE DIFFERENT SIZES')
    b+=c(135,'A: m×n;  L: n×m;  m>n',34)
    b+=c(265,'LA=Iₙ',43,BLUE)
    b+=c(395,'rank(AL)≤n<m',36,GOLD)+rule(455)
    b+=c(545,'AL cannot equal Iₘ.',36)
    b+=c(620,'A missing output direction cannot be manufactured by inversion.',24,MUTED)
    save(4,b)

    b=heading('FULL ROW RANK · EVERY OUTPUT HAS A PREIMAGE')
    b+=c(135,'rank A=m;  n≥m',38)
    b+=c(265,'column space=Rᵐ;  N(Aᵀ)={0}',33,BLUE)
    b+=c(395,'dim N(A)=n−m',36,GOLD)+rule(455)
    b+=c(545,'n>m: every b has infinitely many solutions.',29)
    b+=c(620,'The square full-rank case has a unique solution instead.',24,MUTED)
    save(5,b)

    b=heading('CANONICAL RIGHT INVERSE · TRANSPOSE THE TALL EXAMPLE')
    b+=block(65,175,WIDE,'W: 2×3',GREEN)
    b+=block(525,155,RIGHT,'R: 3×2',BLUE,size=27)
    b+=c(380,'R=Wᵀ(WWᵀ)⁻¹',36,GOLD)
    b+=c(480,'WR=I₂',42)
    b+=c(600,'The reverse product RW is a 3×3 projector.',28,MUTED)
    save(6,b,dict(W=WIDE,R=rationals(RIGHT)))

    b=heading('FOUR SUBSPACES · THE DIMENSIONS ACCOUNT FOR EVERY DIRECTION')
    for x,y,title,sub,col in [(50,130,'Row space','r dimensions in Rⁿ',BLUE),(430,130,'Column space','r dimensions in Rᵐ',GREEN),(50,355,'Nullspace N(A)','n−r dimensions',GOLD),(430,355,'Left nullspace','m−r dimensions',GOLD)]:
        b+=box(x,y,320,155,title,sub,col)
    b+=d.line(375,205,425,205,MUTED,1.7,arrow=True)
    b+=c(610,'Each vertical pair is an orthogonal direct sum.',27,MUTED)
    save(7,b)

    b=heading('REVERSE THE CANONICAL LEFT INVERSE · KEEP THE COLUMN SPACE')
    b+=block(280,145,PROJECTOR,'Pcol=TL',GREEN,cell=78,size=28)
    b+=c(385,'Pcol²=Pcol;  Pcolᵀ=Pcol',33,BLUE)
    b+=c(485,'Pcol=I−hhᵀ/3;  h=(−1,−1,1)ᵀ',29,GOLD)
    b+=c(600,'Image plane z=x+y; perpendicular line is killed.',27,MUTED)
    save(8,b,dict(projector=rationals(PROJECTOR),leftNull=[-1,-1,1]))

    b=heading('REVERSE THE CANONICAL RIGHT INVERSE · KEEP THE ROW SPACE')
    b+=c(135,'Prow=RW=Wᵀ(WWᵀ)⁻¹W',31)
    b+=block(280,245,PROJECTOR,'Same numerical matrix',BLUE,cell=78,size=28)
    b+=c(490,'Prow²=Prow;  Prowᵀ=Prow',32,GOLD)
    b+=c(600,'It acts on inputs; its nullspace is N(W).',28,MUTED)
    save(9,b,dict(projector=rationals(PROJECTOR),nullVector=[-1,-1,1]))

    b=heading('RESTRICT A · IT IS A BIJECTION BETWEEN THE TWO USEFUL SPACES')
    b+=box(45,170,285,160,'Row space C(Aᵀ)','dimension r',BLUE)
    b+=box(470,170,285,160,'Column space C(A)','dimension r',GREEN)
    b+=d.line(335,220,465,220,GOLD,1.8,arrow=True)+text(400,193,'A',29,GOLD,'middle')
    b+=d.line(465,290,335,290,GOLD,1.8,arrow=True)+text(400,335,'A⁺',29,GOLD,'middle')
    b+=c(455,'x=xrow+xnull ⇒ Ax=Axrow',31)
    b+=c(565,'Every column-space vector has one row-space preimage.',26,MUTED)
    save(10,b)

    b=heading('ILLUSTRATIVE SINGULAR COORDINATES · REVERSE ONE STRETCH, DISCARD THE REST')
    for ox,label in [(190,'Output space'),(590,'Input space')]:
        b+=text(ox,135,label,28,GREEN if ox==190 else BLUE,'middle')
        b+=d.line(ox-65,390,ox+150,390,MUTED,.8,arrow=True)+d.line(ox,440,ox,205,MUTED,.8,arrow=True)
    b+=d.line(190,390,300,280,GREEN,2,arrow=True)+text(315,280,'b',27,GREEN)
    b+=d.line(300,280,300,390,MUTED,1.2,dash='5 5')+d.line(190,390,300,390,GOLD,2.3,arrow=True)
    b+=text(270,425,'bcol',24,GOLD)+d.line(590,390,645,390,BLUE,2.5,arrow=True)+text(650,365,'A⁺b',25,BLUE)
    b+=d.line(365,310,420,310,GOLD,1.8,arrow=True)+text(393,280,'A⁺',27,GOLD,'middle')
    b+=c(515,'A=diag(2,0);  A⁺=diag(1/2,0)',31)
    b+=c(610,'The vertical left-null component contributes nothing.',26,MUTED)
    save(11,b,dict(A=[[2,0],[0,0]],pseudoinverse=[['1/2','0'],['0','0']],b=[2,2],bColumn=[2,0],result=[1,0]))

    b=heading('INJECTIVITY PROOF · ORTHOGONAL COMPLEMENTS MEET ONLY AT ZERO')
    for y,s,col in [(130,'x,y in the row space; Ax=Ay',GREEN),(240,'A(x−y)=0',BLUE),(350,'x−y in the row space and N(A)',GOLD),(470,'x−y=0 ⇒ x=y',GREEN)]:
        b+=c(y,s,32,col)
        if y<470:b+=d.line(400,y+22,400,y+65,MUTED,1.3,arrow=True)
    b+=c(600,'The restricted inverse is therefore well-defined.',27,MUTED)
    save(12,b)

    b=heading('RANK-DEFICIENT LEAST SQUARES · THE SHORTEST MINIMIZER IS UNIQUE')
    b+=block(70,145,RANK_ONE,'A',GREEN,cell=70,size=28)
    b+=block(495,145,PINV,'A⁺',BLUE,cell=70,size=26)
    b+=c(365,'b=(3,1,4)ᵀ; x⁺=(1/2,1/2,0)ᵀ',29)
    b+=c(460,'Ax⁺=(1,2,0)ᵀ; residual=(2,−1,4)ᵀ',28,GOLD)
    b+=c(555,'‖residual‖²=21',34)
    b+=c(625,'All minimizers: (1/2+t,1/2−t,s)ᵀ.',27,MUTED)
    save(13,b,dict(A=RANK_ONE,pseudoinverse=rationals(PINV),b=[3,1,4],solution=['1/2','1/2','0'],fitted=[1,2,0],residual=[2,-1,4],squaredResidual=21))

    b=heading('SVD · THE r REVERSIBLE DIRECTIONS SIT IN A DIAGONAL BLOCK')
    b+=c(125,'A=UΣVᵀ',42)
    b+=block(255,235,SIGMA,'Σ: 3×4 example',GREEN,cell=68)
    b+=c(470,'rank 2; right nullity 2; left nullity 1',29,BLUE)
    b+=c(585,'Only the positive diagonal stretches are inverted.',27,MUTED)
    save(14,b,dict(sigma=SIGMA,shape=[3,4],rank=2))

    b=heading('RECTANGULAR DIAGONAL PSEUDOINVERSE · REVERSE THE SHAPE')
    b+=block(285,140,SIGMA_PLUS,'Σ⁺: 4×3',BLUE,cell=75,size=30)
    b+=c(420,'4 ↦ 1/4;   2 ↦ 1/2',36,GOLD)
    b+=c(515,'Zero directions remain zero.',33)
    b+=c(610,'Rank stays 2; the domain and codomain exchange roles.',25,MUTED)
    save(15,b,dict(sigmaPlus=rationals(SIGMA_PLUS),shape=[4,3],rank=2))

    pc=[[1,0,0],[0,1,0],[0,0,0]]
    pr=[[1,0,0,0],[0,1,0,0],[0,0,0,0],[0,0,0,0]]
    b=heading('TWO PRODUCTS · SAME r ONES, DIFFERENT AMBIENT DIMENSIONS')
    b+=block(85,190,pc,'ΣΣ⁺: 3×3',GREEN,cell=55)
    b+=block(470,190,pr,'Σ⁺Σ: 4×4',BLUE,cell=55)
    b+=text(175,445,'Column-space side',27,GREEN,'middle')+text(590,445,'Row-space side',27,BLUE,'middle')
    b+=c(545,'AA⁺=UᵣUᵣᵀ;  A⁺A=VᵣVᵣᵀ',31)
    b+=c(620,'Both products are orthogonal projectors.',27,MUTED)
    save(16,b,dict(columnProjector=pc,rowProjector=pr))

    b=heading('MOORE–PENROSE PSEUDOINVERSE · A CANONICAL INVERSE ON THE USEFUL SUBSPACES')
    b+=c(130,'A⁺=VΣ⁺Uᵀ',43)
    b+=c(265,'AA⁺A=A;   A⁺AA⁺=A⁺',34,BLUE)
    b+=c(380,'(AA⁺)ᵀ=AA⁺;   (A⁺A)ᵀ=A⁺A',31,GOLD)+rule(445)
    b+=c(535,'x⁺=A⁺b is the minimum-norm',30)
    b+=c(585,'least-squares solution.',30)
    b+=c(635,'Every real matrix, every rank.',25,MUTED)
    save(17,b)
    print('Drew 17 Lecture 33 SVG figures with exact inverse examples.')

if __name__=='__main__':main()
