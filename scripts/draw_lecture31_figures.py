#!/usr/bin/env python3
"""Draw Lecture 31's basis patterns, compression examples, and similarity algebra."""
from pathlib import Path
from math import sqrt,cos,pi
import draw_lecture1_figures as d
from draw_lecture26_figures import text,matrix,meta
from build_lecture31_book import CHAPTERS,HAAR_COLUMNS,H,NORMS_SQUARED,PIXELS,COEFFICIENTS,RECONSTRUCTED,A,M,B

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-31/figures'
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
def rect(x,y,w,h,color,stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="{stroke}"/>'
def grayscale(v):
    value=max(0,min(255,round(v)));return f'rgb({value},{value},{value})'
def strip(x,y,values,cell=60,height=40,signed=False,labels=True):
    b=''
    for j,v in enumerate(values):
        col=(GREEN if v>0 else BLUE if v<0 else '#f1f0e7') if signed else grayscale(v)
        b+=rect(x+j*cell,y,cell,height,col,'#fffef9')
        if labels:b+=text(x+(j+.5)*cell,y+height/2+7,str(v).replace('-','−'),21,'#ffffff' if (signed and v!=0) or (not signed and v<130) else INK,'middle')
    return b
def grid(x,y,values,cell=20):
    return ''.join(rect(x+j*cell,y+i*cell,cell,cell,grayscale(v),'#fffef9') for i,row in enumerate(values) for j,v in enumerate(row))

def main():
    b=heading('IMAGE DATA · THE PIXEL COORDINATES FORM A LONG VECTOR')
    b+=rect(70,140,300,300,'#dadbd5',GREEN)
    for j in range(1,8):
        b+=d.line(70+j*37.5,140,70+j*37.5,440,'#fffef9',1)+d.line(70,140+j*37.5,370,140+j*37.5,'#fffef9',1)
    b+=text(220,118,'512 × 512 samples',27,GREEN,'middle')
    b+=text(435,190,'262,144 values',31,BLUE)+text(435,275,'8 bits per value',28,GOLD)
    b+=text(435,360,'256 KiB grayscale',28,GREEN)
    b+=text(435,435,'768 KiB: 3 channels',26,MUTED)
    b+=rule(505)+c(585,'x ∈ R²⁶²¹⁴⁴; each entry is one sample.',29)
    b+=c(628,'Grid is schematic; payload counts exclude headers.',22,MUTED)
    save(1,b,dict(side=512,bitsPerSample=8,pixels=262144,grayscaleBytes=262144,threeChannelBytes=786432))

    b=heading('CORRELATED PIXELS · INCLUDE A CONSTANT VECTOR IN THE BASIS')
    b+=text(400,130,'Eight equal sample values',29,BLUE,'middle')
    b+=strip(160,175,[128]*8,cell=60,height=70)
    b+=c(350,'x = 128(1,1,1,1,1,1,1,1)ᵀ',31,GREEN)
    b+=rule(415)+c(500,'One nonzero raw-basis coefficient: 128',30,GOLD)
    b+=c(595,'Same vector, a different coordinate description.',27,MUTED)
    save(2,b,dict(samples=[128]*8,constantVector=[1]*8,rawCoefficient=128))

    b=heading('8 × 8 BLOCKS · LOW AND HIGH COSINE FREQUENCIES')
    C=[[(1/sqrt(8) if k==0 else .5)*cos(pi*k*(2*j+1)/16) for j in range(8)] for k in range(8)]
    frequencies=[(0,0),(0,1),(7,7)];patterns=[]
    for x,(u,v),label in zip([55,325,595],frequencies,['constant','slow variation','rapid variation']):
        values=[[C[u][i]*C[v][j] for j in range(8)] for i in range(8)];patterns.append(values)
        maximum=max(abs(z) for row in values for z in row)
        display=[[128+110*z/maximum for z in row] for row in values]
        b+=text(x+80,160,label,24,GREEN,'middle')+grid(x,205,display)
        b+=text(x+80,415,f'frequency ({u},{v})',22,MUTED,'middle')
    b+=rule(465)+c(545,'64 samples ↔ 64 transform coefficients',31,BLUE)
    b+=c(618,'Brightness is rescaled here to display the basis patterns.',23,MUTED)
    save(3,b,dict(transform='orthonormal DCT-II',frequencies=frequencies,patterns=patterns,matrix=C))

    b=heading('TRANSFORM FIRST · CHANGING A BASIS IS REVERSIBLE')
    b+=text(150,190,'pixels x',34,BLUE,'middle')+text(650,190,'coordinates c',34,GREEN,'middle')
    b+=d.line(250,180,530,180,GOLD,1.8,arrow=True)+text(400,145,'W⁻¹',29,GOLD,'middle')
    b+=d.line(530,300,250,300,GOLD,1.8,arrow=True)+text(400,350,'W',29,GOLD,'middle')
    b+=text(150,310,'x = Wc',28,BLUE,'middle')+text(650,310,'c = W⁻¹x',28,GREEN,'middle')
    b+=rule(425)+c(515,'64 numbers in; 64 numbers out.',33)
    b+=c(610,'No information is discarded by an invertible basis change.',25,MUTED)
    save(4,b)

    b=heading('APPROXIMATE THE COEFFICIENTS · THEN RECONSTRUCT A SIGNAL')
    labels=[('x',BLUE),('c',GREEN),('ĉ',GOLD),('x̂',BLUE)]
    for i,(label,col) in enumerate(labels):
        x=100+200*i;b+=text(x,210,label,43,col,'middle')
        if i:b+=d.line(x-135,195,x-65,195,MUTED,1.8,arrow=True)
    for x,label in [(200,'W⁻¹'),(400,'threshold'),(600,'W')]:b+=text(x,145,label,26,GOLD,'middle')
    b+=c(350,'Set cᵢ to zero when |cᵢ| < τ.',33)
    b+=c(455,'x̂ = Wĉ generally differs from x.',32,BLUE)+rule(510)
    b+=c(590,'64 / 3 ≈ 21.3 compares coefficient counts.',28,MUTED)
    save(5,b)

    previous=[[40]*8 for _ in range(8)];current=[[40]*8 for _ in range(8)]
    for i in range(2,5):
        for j in range(2,4):previous[i][j]=200
        for j in range(3,5):current[i][j]=200
    residual=[[current[i][j]-previous[i][j] for j in range(8)] for i in range(8)]
    b=heading('VIDEO PREDICTION · A SMALL CORRECTION CAN BE SIMPLER TO DESCRIBE')
    for x,values,label in [(55,previous,'prediction'),(325,current,'current frame'),(595,[[128+v*.6 for v in row] for row in residual],'signed residual')]:
        b+=text(x+80,155,label,24,GREEN,'middle')+grid(x,205,values)
    b+=rule(430)+c(515,'current = prediction + residual',34,BLUE)
    b+=c(610,'This illustration predicts the previous frame unchanged.',24,MUTED)
    save(6,b,dict(prediction=previous,current=current,residual=residual,nonzeroResidual=sum(v!=0 for row in residual for v in row)))

    b=heading('EIGHT HAAR VECTORS · CONSTANT LEVEL AND LOCAL DIFFERENCES')
    for i,col in enumerate(HAAR_COLUMNS):
        y=100+i*61
        b+=text(95,y+28,'h'+str(i+1),24,GREEN,'middle')+strip(160,y,col,signed=True,cell=60,height=43)
        b+=text(690,y+29,str(NORMS_SQUARED[i]),23,MUTED,'middle')
    b+=text(690,78,'‖hⱼ‖²',22,MUTED,'middle')
    b+=c(625,'Green +1; blue −1; pale 0.',25,MUTED)
    save(7,b,dict(columns=HAAR_COLUMNS,normsSquared=NORMS_SQUARED))

    b=heading('THE FAST ALTERNATION · FOUR FINE-SCALE WAVELETS ADD TOGETHER')
    alternating=[1,-1]*4
    b+=strip(160,120,alternating,signed=True,cell=60,height=50)
    for i in range(4):
        y=220+i*67;b+=text(100,y+30,'h'+str(i+5),25,BLUE,'middle')+strip(160,y,HAAR_COLUMNS[i+4],signed=True,cell=60,height=44)
    b+=rule(520)+c(595,'alternation = h₅+h₆+h₇+h₈',33)
    save(8,b,dict(alternating=alternating,coefficients=[0,0,0,0,1,1,1,1]))

    b=heading('BASIS VECTORS ARE COLUMNS · SYNTHESIS IS MATRIX MULTIPLICATION')
    b+=block(215,145,H,'H = [h₁ ⋯ h₈]',GREEN,cell=45,size=25)
    b+=c(555,'p = Hc;   c = H⁻¹p',35,BLUE)
    b+=c(623,'Use the structure to avoid a dense inverse calculation.',24,MUTED)
    save(9,b,dict(matrix=H))

    b=heading('RAW AND UNIT HAAR BASES · NORMALIZE BEFORE TRANSPOSING')
    b+=c(135,'HᵀH = diag(8,8,4,4,2,2,2,2) = D',30)
    b+=c(250,'H⁻¹ = D⁻¹Hᵀ',39,GOLD)+rule(315)
    b+=c(405,'qⱼ = hⱼ/‖hⱼ‖',38,BLUE)
    b+=c(505,'QᵀQ = I;   Q⁻¹ = Qᵀ',35)
    b+=c(610,'Raw cⱼ = hⱼᵀp / ‖hⱼ‖²; unit aⱼ = hⱼᵀp / ‖hⱼ‖',25,MUTED)
    save(10,b,dict(normsSquared=NORMS_SQUARED,normalized=False))

    b=heading('A COMPLETED EXAMPLE · RETAIN TWO LARGE-SCALE TERMS')
    b+=text(400,125,'original eight samples',27,BLUE,'middle')+strip(160,155,PIXELS,cell=60,height=60)
    b+=text(400,290,'reconstructed with two unit-basis coefficients',25,GREEN,'middle')+strip(160,320,RECONSTRUCTED,cell=60,height=60)
    b+=c(470,'Threshold τ=3; discarded magnitudes 2√2.',29,GOLD)
    b+=c(550,'Squared error 32; MSE 4; RMSE 2.',30)
    b+=c(620,'2 retained coefficients / 8 samples: a count, not a file size.',23,MUTED)
    save(11,b,dict(pixels=PIXELS,rawCoefficients=COEFFICIENTS,threshold=3,retained=[0,1],reconstruction=RECONSTRUCTED,squaredError=32,mse=4,rmse=2))

    b=heading('COORDINATE DIRECTION · NEW BASIS COLUMNS ARE EXPRESSED IN THE OLD BASIS')
    b+=text(190,190,'c: new coordinates',30,GREEN,'middle')+text(615,190,'x: old coordinates',30,BLUE,'middle')
    b+=d.line(285,270,520,270,GOLD,1.8,arrow=True)+text(400,245,'W',29,GOLD,'middle')
    b+=d.line(520,385,285,385,GOLD,1.8,arrow=True)+text(400,430,'W⁻¹',29,GOLD,'middle')
    b+=rule(490)+c(565,'x = Wc;   c = W⁻¹x',35)
    b+=c(625,'The underlying vector stays fixed.',26,MUTED)
    save(12,b)

    b=heading('ONE MAP, TWO BASES · BOTH ROUTES MUST GIVE THE SAME OUTPUT')
    for x,y,label,col in [(170,180,'c',GREEN),(630,180,'Mc',BLUE),(170,410,'Bc',GREEN),(630,410,'AMc',BLUE)]:b+=text(x,y,label,36,col,'middle')
    b+=d.line(225,169,550,169,GOLD,1.7,arrow=True)+text(400,140,'M',27,GOLD,'middle')
    b+=d.line(630,210,630,355,BLUE,1.7,arrow=True)+text(665,290,'A',27,BLUE)
    b+=d.line(170,210,170,355,GREEN,1.7,arrow=True)+text(130,290,'B',27,GREEN)
    b+=d.line(225,397,550,397,GOLD,1.7,arrow=True)+text(400,445,'M',27,GOLD,'middle')
    b+=rule(495)+c(575,'AM = MB  ⇔  B = M⁻¹AM',35)
    save(13,b)

    b=heading('AVERAGING · KEEP THE CONSTANT, DISCARD THE DIFFERENCE')
    b+=block(80,160,[['1/2','1/2'],['1/2','1/2']],'A',BLUE,size=27)
    b+=block(335,160,M,'M',GOLD)+block(590,160,B,'B',GREEN)
    b+=c(360,'B = M⁻¹AM = diag(1,0)',34)
    b+=c(465,'old x=(4,2)ᵀ; new c=(3,1)ᵀ',30,BLUE)
    b+=c(555,'Bc=(3,0)ᵀ;  MBc=(3,3)ᵀ=Ax',30,GREEN)
    b+=c(625,'A fixed averaging filter is linear.',26,MUTED)
    save(14,b,dict(A=[[float(x) for x in row] for row in A],M=M,B=B,old=[4,2],new=[3,1],outputOld=[3,3],outputNew=[3,0]))

    b=heading('LINEARITY · BASIS OUTPUTS DETERMINE EVERY OTHER OUTPUT')
    for x,label,col in [(190,'input',BLUE),(610,'output',GREEN)]:b+=text(x,135,label,30,col,'middle')
    for y,left,right in [(245,'v₁','T(v₁)'),(345,'v₂','T(v₂)'),(445,'vₙ','T(vₙ)')]:
        b+=text(190,y,left,35,BLUE,'middle')+d.line(270,y-12,520,y-12,GOLD,1.5,arrow=True)+text(610,y,right,35,GREEN,'middle')
    b+=rule(510)+c(595,'T(Σⱼ cⱼvⱼ) = Σⱼ cⱼT(vⱼ)',33)
    save(15,b)

    b=heading('COLUMN j · TRANSFORM vⱼ AND EXPRESS THE RESULT IN THE BASIS')
    b+=c(140,'T(vⱼ) = Σᵢ aᵢⱼvᵢ',38)
    b+=d.line(400,175,400,235,GOLD,1.8,arrow=True)
    b+=block(350,295,[['a₁ⱼ'],['a₂ⱼ'],['⋮'],['aₙⱼ']],'column j',BLUE,cell=85,size=31)
    b+=c(545,'Row i: coefficient of output basis vector vᵢ.',28,GREEN)
    b+=c(620,'Multiply by the input coordinate column to get output coordinates.',23,MUTED)
    save(16,b)

    b=heading('EIGENVECTOR BASIS · EVERY COLUMN HAS ONLY ITS OWN DIAGONAL ENTRY')
    b+=c(140,'T(vⱼ) = λⱼvⱼ',39)
    b+=block(270,260,[['λ₁',0,0],[0,'λ₂',0],[0,0,'λ₃']],'diagonal pattern',BLUE,cell=80)
    b+=c(490,'S⁻¹AS = Λ',38,GOLD)
    b+=c(585,'Requires a full eigenvector basis.',29)
    b+=c(630,'Best for diagonalizing T does not mean best for every compression task.',22,MUTED)
    save(17,b)
    print('Drew 17 Lecture 31 SVG figures with declared compression data.')

if __name__=='__main__':main()
