#!/usr/bin/env python3
"""Draw Lecture 16's vector diagrams and Matplotlib least-squares charts."""
from pathlib import Path
from math import cos,sin,pi
from html import escape
import json,os,re
import draw_lecture1_figures as d

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-16/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=29,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)

def extremes():
    b=heading('TWO EXTREME INPUTS · KEEP ONE SPACE AND REMOVE THE OTHER')
    b+=c(117,'P = A(AᵀA)⁻¹Aᵀ',36)
    b+=line(110,400,690,400,GREEN,3,arrow=True)+line(400,520,400,220,BLUE,3,arrow=True)
    b+=dot(400,400,INK,4)+text(650,442,'C(A)',29,GREEN,'middle')+text(425,240,'N(Aᵀ)',29,BLUE)
    b+=c(597,'b ∈ C(A) ⇒ Pb = b',32)
    b+=c(666,'b ∈ N(Aᵀ) ⇒ Pb = 0',32,BLUE)
    b+=c(737,'Schematic directions; the subspaces can have higher dimensions.',22,MUTED)
    save('01-two-extremes.svg','The projector fixes the target and kills its perpendicular','The orthogonal projector P=A(A transpose A) inverse A transpose preserves every column-space vector and maps every left-nullspace vector to zero. The diagram schematically organizes the two complementary spaces.',b,785)

def kernel_action():
    b=heading('PERPENDICULAR INPUT · THE RIGHTMOST FACTOR ALREADY GIVES ZERO')
    b+=c(128,'b ⟂ C(A) ⇔ b ∈ N(Aᵀ)',34)
    b+=c(230,'Aᵀb = 0',40,BLUE)+rule(291)
    b+=c(384,'Pb = A(AᵀA)⁻¹(Aᵀb)',33)
    b+=c(477,'= A(AᵀA)⁻¹0 = 0',34,GOLD)
    b+=c(599,'Projection removes the entire perpendicular part.',27)
    save('02-kernel-action.svg','Projection annihilates the left nullspace','An input perpendicular to the column space satisfies A transpose b=0. In the projection formula the rightmost factor therefore vanishes, so Pb is zero.',b,665)

def range_action():
    b=heading('COLUMN-SPACE INPUT · SUBSTITUTE b = Ax')
    b+=c(125,'b ∈ C(A) ⇒ b = Ax for some x',32)
    b+=c(238,'P(Ax) = A(AᵀA)⁻¹AᵀAx',32,BLUE)
    b+=c(336,'= A(AᵀA)⁻¹(AᵀA)x',32)
    b+=c(434,'= Ax = b',38,GOLD)+rule(490)
    b+=c(575,'PA = A; every modeled vector stays fixed.',29)
    b+=c(648,'Cancel the square Gram matrix, not rectangular A.',24,MUTED)
    save('03-range-action.svg','Projection fixes the entire column space','Any column-space input has the form Ax. Substituting it into P allows A transpose A to cancel with its inverse, leaving Ax unchanged. This proves PA=A.',b,700)

def complement():
    b=heading('TWO COMPLEMENTARY PROJECTORS · TOGETHER THEY RETURN b')
    b+=c(116,'p = Pb; e = (I − P)b',34)
    b+=c(204,'b = p + e; pᵀe = 0',34,BLUE)+rule(258)
    b+=c(338,'Q = I − P',36)
    b+=c(415,'Qᵀ = Q',34,BLUE)
    b+=c(493,'Q² = I − 2P + P² = I − P = Q',30,GOLD)
    b+=c(591,'PQ = QP = 0',34)
    b+=c(676,'Range Q = N(Aᵀ).',29,BLUE)
    save('04-complementary-projections.svg','I minus P is the complementary orthogonal projector','P returns the column-space part p and I-P returns the perpendicular error e. The two parts add to b. Q=I-P is symmetric and idempotent, and PQ=QP=0.',b,730)

def plot_fit(outlier=False):
    """Use a plotting library for the data charts, keeping standalone SVG output."""
    os.environ.setdefault('MPLCONFIGDIR','/private/tmp/strang-matplotlib-cache')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Serif','font.size':19,'svg.fonttype':'none','svg.hashsalt':'strang-lecture16'})
    fig,ax=plt.subplots(figsize=(800/72,740/72),dpi=72,facecolor='#fffef9')
    fig.subplots_adjust(left=.14,right=.95,bottom=.23,top=.84)
    ax.set_facecolor('#fffef9')
    for side in ('top','right'):ax.spines[side].set_visible(False)
    for side in ('left','bottom'):ax.spines[side].set_color(MUTED)
    ax.tick_params(colors=MUTED,labelsize=18);ax.grid(color='#e4e7dd',linewidth=.7)
    ax.set_xlabel('Time t',fontsize=21,color=INK);ax.set_ylabel('Observed height',fontsize=21,color=INK)
    ts=[1,2,3];ys=[1,2,2];curve=[i/100 for i in range(-10,341)]
    ax.plot(curve,[2/3+t/2 for t in curve],color=GREEN,lw=2.6,label='Three-point fit: 2/3 + t/2',gid='fit-original')
    ax.scatter(ts,ys,color=GOLD,s=75,zorder=4,gid='observations')
    if outlier:
        ax.plot(curve,[29/5-17*t/10 for t in curve],color=BLUE,lw=2.6,label='With added point: 29/5 − 17t/10',gid='fit-with-outlier')
        ax.scatter([0],[8],color=BLUE,s=100,marker='D',zorder=4,gid='illustrative-outlier')
        ax.annotate('(0, 8)',(0,8),xytext=(15,5),textcoords='offset points',fontsize=19,color=BLUE)
        ax.set_ylim(0,9);ax.set_yticks([0,2,4,6,8]);ax.legend(loc='upper right',fontsize=15,frameon=False)
        title='AN EXTRA OUTLIER CAN MOVE THE LEAST-SQUARES LINE'
        footer='Extra point (0, 8) and recomputed fit are editorial.'
        subtitle='Squaring gives large residuals more influence.'
        name='07-outlier-comparison.svg'
        description='The original data (1,1),(2,2),(3,2) fit y=2/3+t/2. Adding the illustrative point (0,8) changes the least-squares line to y=29/5-17t/10. The additional point and numerical comparison are editorial illustrations of the lecture discussion.'
    else:
        for t,y in zip(ts,ys):
            ax.plot([t,t],[y,2/3+t/2],color=BLUE,lw=2,ls='--',gid=f'residual-{t}')
            ax.annotate(f'({t}, {y})',(t,y),xytext=(8,12 if t==2 else -24),textcoords='offset points',fontsize=19,color=GOLD)
        ax.set_ylim(0,3);ax.set_yticks([0,1,2,3]);ax.legend(loc='upper left',fontsize=17,frameon=False)
        title='THE THREE OBSERVATIONS AND THEIR BEST-FIT LINE'
        footer='Vertical discrepancies are the residual components.'
        subtitle='The coefficients are calculated later in this lecture.'
        name='05-data-and-fit.svg'
        description='The observations are (1,1),(2,2),(3,2). Their least-squares line is y=2/3+t/2. Dashed vertical segments show the residuals at the three observation times. The chart uses the coefficients derived later in the lecture.'
    ax.set_xlim(-.15,3.5);ax.set_xticks([0,1,2,3])
    fig.text(.045,.952,title,fontsize=12,fontfamily='DejaVu Sans',color=MUTED)
    fig.text(.5,.105,footer,ha='center',fontsize=20,color=GREEN)
    fig.text(.5,.055,subtitle,ha='center',fontsize=17,color=MUTED)
    path=d.OUT/name;fig.savefig(path,format='svg',metadata={'Date':None});plt.close(fig)
    svg=path.read_text();svg=svg.replace('<svg ','<svg role="img" aria-labelledby="title desc" ',1)
    svg=re.sub(r'(<svg\b.*?>)',lambda m:m.group(1)+f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',svg,count=1,flags=re.S)
    # Preserve exact plotted data as provenance in the standalone SVG as well.
    payload={'observations':[[1,1],[2,2],[3,2]],'originalFit':['2/3','1/2']}
    if outlier:payload.update(addedPoint=[0,8],newFit=['29/5','-17/10'])
    svg=svg.replace('</svg>',f'<metadata id="fit-data">{escape(json.dumps(payload))}</metadata></svg>')
    path.write_text(svg)

def objective():
    b=heading('LEAST SQUARES · DEFINE THE ERROR MEASURE BEFORE FINDING THE BEST LINE')
    b+=c(121,'E(C,D) = ‖Ax − b‖²',35)
    b+=c(225,'= (C + D − 1)²',32,BLUE)
    b+=c(304,'+ (C + 2D − 2)²',32,BLUE)
    b+=c(383,'+ (C + 3D − 2)²',32,BLUE)+rule(437)
    b+=c(522,'Vertical errors in the time-height plot.',29,GOLD)
    b+=c(605,'The residual norm is a distance in R³.',29)
    b+=c(684,'Either residual sign gives the same squared objective.',24,MUTED)
    save('06-least-squares-objective.svg','The squared-error objective for the line fit','The sum of three squared discrepancies is (C+D-1)^2+(C+2D-2)^2+(C+3D-2)^2. These are vertical errors in the time-height plot, whose three components form a residual vector in R3.',b,735)

def two_pictures():
    b=heading('TWO PICTURES · A LINE OF HEIGHTS VERSUS A PLANE OF HEIGHT VECTORS')
    b+=c(122,'Data plot: y = C + Dt',33)
    b+=c(207,'At t = 1, 2, 3: p = (C + D, C + 2D, C + 3D)ᵀ',26,BLUE)+rule(261)
    b+=text(75,428,'p = C',30,GREEN)+matrix(200,355,[[1],[1],[1]],cell=55,size=30,color=GREEN)
    b+=text(350,428,'+ D',30,BLUE)+matrix(450,355,[[1],[2],[3]],cell=55,size=30,color=BLUE)
    b+=text(625,427,'∈ C(A)',30,GOLD,'middle')
    b+=c(575,'C(A) is a plane in R³.',32)
    b+=c(651,'Its points are complete triples of model heights.',26,BLUE)
    b+=c(720,'The line in the data plot is not this column-space plane.',24,MUTED)
    save('08-two-pictures.svg','Two spaces encode the same regression coefficients','The line y=C+Dt lies in a two-dimensional time-height plot. Its heights at the three sample times form p=C(1,1,1)+D(1,2,3), a vector in a two-dimensional column-space plane inside R3. The three vertical errors are the components of b-p.',b,770)

def normal_system():
    b=heading('THE NORMAL SYSTEM · TWO COLUMN DOT PRODUCTS AND TWO DATA DOT PRODUCTS')
    b+=text(240,118,'AᵀA',32,GREEN,'middle')+matrix(150,162,[[3,6],[6,14]],cell=75,size=34,color=GREEN)
    b+=text(570,118,'Aᵀb',32,BLUE,'middle')+matrix(535,162,[[5],[11]],cell=65,size=34,color=BLUE)
    b+=c(372,'3C + 6D = 5',34)
    b+=c(454,'6C + 14D = 11',34,BLUE)+rule(506)
    b+=c(592,'det(AᵀA) = 42 − 36 = 6',32,GOLD)
    b+=c(673,'Independent columns guarantee invertibility.',27)
    save('09-normal-system.svg','The exact normal system','For A=[1,1;1,2;1,3] and b=(1,2,2), the Gram matrix is [3,6;6,14] and A transpose b=(5,11). Its determinant is six. The resulting two normal equations determine the intercept and slope.',b,725)

def calculus():
    b=heading('CALCULUS REACHES THE SAME SYSTEM · DIFFERENTIATE EACH SQUARED ERROR')
    b+=c(125,'∂E/∂C = 2(3C + 6D − 5)',34)
    b+=c(225,'∂E/∂D = 2(6C + 14D − 11)',34,BLUE)+rule(282)
    b+=c(370,'Set both derivatives to zero.',32)
    b+=c(451,'AᵀA x̂ = Aᵀb',38,GOLD)
    b+=c(554,'Hessian = 2AᵀA',33,BLUE)
    b+=c(632,'hᵀ(2AᵀA)h = 2‖Ah‖² > 0 for nonzero h.',25)
    b+=c(707,'The stationary point is the unique global minimum.',25,MUTED)
    save('10-calculus.svg','The two expanded partial derivatives','Differentiating the squared-error objective gives dE/dC=2(3C+6D-5) and dE/dD=2(6C+14D-11). Setting both to zero gives the normal equations. The Hessian is positive definite because A has independent columns.',b,755)

def coefficients():
    b=heading('ELIMINATION AND BACK SUBSTITUTION · THE BEST-FIT COEFFICIENTS')
    b+=c(120,'3C + 6D = 5; 6C + 14D = 11',30)
    b+=c(215,'Second − 2 × first: 2D = 1',32,BLUE)
    b+=c(309,'D = 1/2',40,GOLD)
    b+=c(405,'3C + 3 = 5 ⇒ C = 2/3',34)+rule(463)
    b+=c(555,'y = 2/3 + t/2',41,BLUE)
    b+=c(654,'C and D are coefficients, not the three fitted heights.',24,MUTED)
    save('11-fit-coefficients.svg','Solve the two normal equations','Subtract twice the first equation from the second to get 2D=1. Back substitution then gives C=2/3. The fitted line is y=2/3+t/2.',b,710)

def fitted_error():
    b=heading('THE THREE FITTED HEIGHTS AND THE CORRECTED SIGNED RESIDUAL')
    for x,label,values,color in [(90,'b',[[1],[2],[2]],GOLD),(345,'p',[['7/6'],['5/3'],['13/6']],GREEN),(600,'e',[['−1/6'],['1/3'],['−1/6']],BLUE)]:
        b+=text(x+35,116,label,32,color,'middle')+matrix(x,165,values,cell=75,size=29,color=color)
    b+=c(407,'b = p + e',40)
    b+=c(501,'e = b − p',34,BLUE)+rule(552)
    b+=c(628,'‖e‖² = 1/36 + 1/9 + 1/36 = 1/6',30,GOLD)
    b+=c(709,'Use the final sign convention after the lecturer’s correction.',23,MUTED)
    save('12-fitted-and-error.svg','The fitted heights and signed residual','The observation vector is (1,2,2), fitted vector (7/6,5/3,13/6), and residual (-1/6,1/3,-1/6). The convention e=b-p makes their sum b. The squared residual norm is one sixth.',b,760)

def explicit_projectors():
    b=heading('THE WHOLE COLUMN SPACE · Aᵀe = 0, NOT JUST pᵀe = 0')
    b+=c(120,'(1, 1, 1)ᵀ · e = 0; (1, 2, 3)ᵀ · e = 0',28)
    for x,label,values,color in [(75,'P = 1/6',[[5,2,-1],[2,2,2],[-1,2,5]],GREEN),(470,'I − P = 1/6',[[1,-2,1],[-2,4,-2],[1,-2,1]],BLUE)]:
        b+=text(x+100,231,label,30,color,'middle')+matrix(x,280,values,cell=65,size=30,color=color)
    b+=c(512,'Pb = p; (I − P)b = e',33,GOLD)
    b+=c(593,'rank P = 2; rank(I − P) = 1',30)
    b+=c(682,'The full projector matrices are computed editorial additions.',23,MUTED)
    save('13-explicit-projectors.svg','The full projectors for the three-point fit','P is one sixth of [5,2,-1;2,2,2;-1,2,5]. Its complement is one sixth of [1,-2,1;-2,4,-2;1,-2,1]. They produce p and e. These explicit matrices expand the lecture dot-product checks.',b,735)

def invertibility():
    b=heading('THE THEOREM · INDEPENDENT COLUMNS MAKE AᵀA INVERTIBLE')
    b+=c(124,'Assume the columns of A are independent.',30)
    b+=c(230,'Suppose AᵀAx = 0.',36,BLUE)
    b+=c(337,'Goal: prove x = 0.',37,GOLD)+rule(394)
    b+=c(484,'AᵀA is square.',33)
    b+=c(568,'A square matrix is invertible exactly',27,BLUE)
    b+=c(621,'when its nullspace contains only zero.',27,BLUE)
    b+=c(708,'The next step turns the equation into a squared norm.',24,MUTED)
    save('14-invertibility-goal.svg','The nullspace goal for Gram invertibility','To prove the square matrix A transpose A invertible, start from A transpose A x=0 and prove x=0. Independence of the columns will enter only after the squared-norm argument shows Ax=0.',b,760)

def squared_norm():
    b=heading('THE CENTRAL PROOF · REGROUP THE SAME SCALAR IN A USEFUL WAY')
    for y,s,color in [(118,'AᵀAx = 0',GREEN),(211,'xᵀAᵀAx = 0',BLUE),(304,'(Ax)ᵀ(Ax) = ‖Ax‖² = 0',GOLD),(397,'Ax = 0',GREEN),(490,'Independent columns ⇒ x = 0',BLUE)]:b+=c(y,s,34,color)
    b+=rule(543)+c(623,'N(AᵀA) = N(A)',35)
    b+=c(700,'The squared-norm step does not require independence.',24,MUTED)
    save('15-squared-norm-proof.svg','The squared-norm proof of Gram invertibility','Multiplying A transpose A x=0 by x transpose gives norm Ax squared zero. Thus Ax=0. Independent columns then force x=0. The first implication holds without independence, proving the general equality of nullspaces.',b,750)

def orthonormal():
    b=heading('ORTHONORMAL COLUMNS · ZERO CROSS-PRODUCTS AND UNIT SELF-PRODUCTS')
    b+=c(121,'qᵢᵀqⱼ = 0 when i ≠ j',33)
    b+=c(208,'qᵢᵀqᵢ = 1',37,BLUE)
    b+=c(304,'QᵀQ = Iₙ',41,GOLD)+rule(360)
    b+=c(452,'x̂ = Qᵀb; P = QQᵀ',34)
    b+=c(539,'Orthonormal columns are independent.',29,BLUE)
    b+=c(619,'A rectangular Q need not satisfy QQᵀ = Iₘ.',28)
    b+=c(699,'The unit-length condition excludes zero columns.',24,MUTED)
    save('16-orthonormal-columns.svg','The orthonormal-column preview','Mutually perpendicular unit columns satisfy Q transpose Q=In and are independent. The projection formula simplifies to QQ transpose and the coefficient formula to Q transpose b. For a rectangular matrix QQ transpose need not be the whole identity.',b,750)

def rotation():
    b=heading('A ROTATED ORTHONORMAL PAIR · SAME GEOMETRY, NEW COORDINATES')
    ox,oy,scale,theta=400,390,205,pi/6
    b+=line(110,oy,690,oy,MUTED,1.3,arrow=True)+line(ox,620,ox,155,MUTED,1.3,arrow=True)
    for i,(x,y),color in [(1,(cos(theta),sin(theta)),GREEN),(2,(-sin(theta),cos(theta)),BLUE)]:
        end=(ox+scale*x,oy-scale*y)
        b+=line(ox,oy,*end,color,3.3,arrow=True)+text(end[0]+(12 if i==1 else -12),end[1]-15,f'q{i}',29,color,'start' if i==1 else 'end')
    b+=dot(ox,oy,INK,4)
    b+=c(116,'q₁ = (cos θ, sin θ)ᵀ; q₂ = (−sin θ, cos θ)ᵀ',28)
    b+=c(666,'QᵀQ = QQᵀ = I₂',35,GOLD)
    b+=c(731,'Illustrative angle 30°; the formulas hold for every θ.',24,MUTED)
    save('17-rotation-basis.svg','The rotated orthonormal coordinate pair','q1=(cos theta,sin theta), q2=(-sin theta,cos theta) are unit perpendicular vectors. The illustration uses theta thirty degrees at one equal coordinate scale. The square matrix formed by these columns satisfies Q transpose Q=QQ transpose=I2.',b,780)

if __name__=='__main__':
    for f in [extremes,kernel_action,range_action,complement,lambda:plot_fit(False),objective,lambda:plot_fit(True),two_pictures,normal_system,calculus,coefficients,fitted_error,explicit_projectors,invertibility,squared_norm,orthonormal,rotation]:f()
    print(f'Redrew 17 Lecture 16 figures in {d.OUT}')
