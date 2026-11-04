#!/usr/bin/env python3
"""Draw Lecture 23's formulas and geometry, using Matplotlib for the solution chart."""
from pathlib import Path
from html import escape
from math import exp
import json,os,re
import draw_lecture1_figures as d
from build_lecture23_book import A,X0,XM,S,SINUM,LAMBDA,U0,COUNTER,NILPOTENT

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-23/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=760,desc=None):save(name,title,desc or title,b,height)

def initial_system():
 b=heading('CONSTANT-COEFFICIENT SYSTEM · START WITH THE MATRIX AND INITIAL VECTOR')
 for x,label,color in [(210,'u₁(0) = 1',GREEN),(590,'u₂(0) = 0',BLUE)]:
  b+=f'<circle cx="{x}" cy="300" r="85" fill="{color}" fill-opacity=".06" stroke="{color}" stroke-width="1.6"/>'
  b+=text(x,309,label,28,color,'middle')
 b+=line(300,260,500,260,GREEN,2.5,arrow=True)+text(400,222,'rate 1',26,GREEN,'middle')
 b+=line(500,350,300,350,BLUE,2.5,arrow=True)+text(400,405,'rate 2',26,BLUE,'middle')
 b+=text(160,566,'A =',34,GREEN)+matrix(330,500,A,cell=85,size=35)
 b+=c(683,'u′ = Au; u′(0) = (−1,1)ᵀ',32,GOLD)
 b+=c(735,'The components exchange a conserved total.',24,MUTED)
 finish('01-initial-system.svg','The two-component system starts from [1;0]',b)

def eigenvalues():
 b=heading('FIND THE EIGENVALUES · SINGULARITY AND TRACE ALREADY TELL THE ANSWER')
 b+=matrix(170,115,[['−1−λ',2],[1,'−2−λ']],cell=210,size=32)
 b+=c(353,'det(A−λI) = λ² + 3λ',36)
 b+=c(459,'= λ(λ+3)',39,BLUE)
 b+=c(559,'λ₁ = 0; λ₂ = −3',37,GOLD)
 b+=c(660,'det A = 0; tr A = −3',32)
 b+=c(731,'One constant contribution and one decaying exponential.',24,MUTED)
 finish('02-eigenvalues.svg','The worked system has eigenvalues zero and minus three',b)

def eigenvectors():
 b=heading('TWO EIGENDIRECTIONS · A CONSTANT VECTOR AND A DECAYING DIRECTION')
 for x,title,vec,color in [(200,'λ₁ = 0',X0,GREEN),(590,'λ₂ = −3',XM,BLUE)]:
  b+=text(x,120,title,33,color,'middle')+matrix(x-45,170,vec,cell=80,size=35,color=color)
 b+=c(376,'Ax₁ = 0; Ax₂ = −3x₂',35)
 b+=text(105,545,'A+3I =',32,BLUE)+matrix(330,480,[[2,2],[1,1]],cell=85,size=35,color=BLUE)
 b+=c(681,'The shift for λ = −3 is A−(−3)I = A+3I.',28,GOLD)
 b+=c(735,'The displayed signs follow the lecture’s corrections.',24,MUTED)
 finish('03-eigenvectors.svg','The eigenvectors are [2;1] and [1;-1]',b)

def pure_exponentials():
 b=heading('PURE SOLUTION · DIFFERENTIATION AND MATRIX MULTIPLICATION AGREE')
 for y,s,col in [(119,'u(t) = exp(λt)x',GREEN),(228,'u′(t) = λ exp(λt)x',BLUE),(337,'Au(t) = exp(λt)Ax',GREEN),(439,'= λ exp(λt)x',GOLD)]:b+=c(y,s,35,col)
 b+=rule(497)+c(578,'Discrete time: λᵏx',32)
 b+=c(665,'Continuous time: exp(λt)x',32,BLUE)
 b+=c(731,'An eigenpair turns a vector equation into a scalar exponential.',23,MUTED)
 finish('04-pure-exponentials.svg','An eigenpair gives a pure exponential solution',b)

def coefficients():
 b=heading('FIT THE INITIAL CONDITION · BOTH EXPONENTIAL FACTORS EQUAL ONE AT t = 0')
 b+=c(115,'c₁(2,1)ᵀ + c₂(1,−1)ᵀ = (1,0)ᵀ',30)
 b+=c(230,'2c₁+c₂ = 1; c₁−c₂ = 0',34,BLUE)
 b+=c(343,'c₁ = c₂ = 1/3',39,GOLD)+rule(402)
 b+=c(496,'u₁(t) = (2 + e⁻³ᵗ)/3',35)
 b+=c(596,'u₂(t) = (1 − e⁻³ᵗ)/3',35,BLUE)
 b+=c(718,'At t = 0 these give (1,0), exactly as required.',26,MUTED)
 finish('05-initial-coefficients.svg','The initial vector sets both coefficients to one third',b)

def solution_chart():
 os.environ.setdefault('MPLCONFIGDIR','/private/tmp/strang-matplotlib-cache')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'font.family':'DejaVu Serif','font.size':19,'svg.fonttype':'none','svg.hashsalt':'strang-lecture23','path.simplify':False})
 fig,ax=plt.subplots(figsize=(800/72,760/72),dpi=72,facecolor='#fffef9')
 fig.subplots_adjust(left=.15,right=.95,bottom=.24,top=.84)
 ax.set_facecolor('#fffef9')
 for side in ['top','right']:ax.spines[side].set_visible(False)
 for side in ['left','bottom']:ax.spines[side].set_color(MUTED)
 ax.tick_params(colors=MUTED,labelsize=18);ax.grid(color='#e4e7dd',linewidth=.7)
 times=[i/200 for i in range(401)]
 ax.axhline(2/3,color=GREEN,lw=1.2,ls='--',alpha=.55,gid='steady-first')
 ax.axhline(1/3,color=BLUE,lw=1.2,ls='--',alpha=.55,gid='steady-second')
 ax.plot(times,[(2+exp(-3*t))/3 for t in times],color=GREEN,lw=2.7,label='u₁(t)',gid='component-first')
 ax.plot(times,[(1-exp(-3*t))/3 for t in times],color=BLUE,lw=2.7,label='u₂(t)',gid='component-second')
 ax.scatter([0,0],[1,0],color=[GREEN,BLUE],s=60,zorder=4,gid='initial-values')
 ax.text(1.73,.70,'2/3',color=GREEN,fontsize=20)
 ax.text(1.73,.37,'1/3',color=BLUE,fontsize=20)
 ax.set_xlim(0,2);ax.set_ylim(0,1.05);ax.set_xticks([0,.5,1,1.5,2])
 ax.set_yticks([0,1/3,2/3,1],['0','1/3','2/3','1'])
 ax.set_xlabel('Time t',fontsize=21,color=INK);ax.set_ylabel('Component value',fontsize=21,color=INK)
 ax.legend(loc='upper right',fontsize=20,frameon=False)
 title='SOLUTION COMPONENTS APPROACH THE STEADY STATE'
 desc='For u prime=[-1,2;1,-2]u and u(0)=(1,0), u1=(2+exp(-3t))/3 decreases from one to two thirds, while u2=(1-exp(-3t))/3 increases from zero to one third. Dashed lines mark the limiting values. The time range is editorial.'
 fig.text(.045,.952,title,fontsize=12,fontfamily='DejaVu Sans',color=MUTED)
 fig.text(.5,.105,'u₁(t) + u₂(t) = 1 for every t.',ha='center',fontsize=22,color=GREEN)
 fig.text(.5,.055,'Time range chosen to illustrate the lecture’s exact solution.',ha='center',fontsize=16,color=MUTED)
 path=d.OUT/'06-solution-flow.svg';fig.savefig(path,format='svg',metadata={'Date':None});plt.close(fig)
 s=path.read_text().replace('<svg ','<svg role="img" aria-labelledby="title desc" ',1)
 s=re.sub(r'(<svg\b.*?>)',lambda m:m.group(1)+f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',s,count=1,flags=re.S)
 data=dict(initial=[1,0],steady=['2/3','1/3'],transient=['1/3','-1/3'],rate=-3,tRange=[0,2],yRange=[0,1.05],samples=401)
 path.write_text(s.replace('</svg>',meta('solution-data',data)+'</svg>'))

def continuous_decay():
 b=heading('COMPLEX EIGENVALUE · THE REAL PART CONTROLS THE MAGNITUDE')
 b+=c(118,'λ = α+iβ',39)
 b+=c(229,'exp(λt) = exp(αt) exp(iβt)',33,BLUE)
 b+=c(338,'|exp(λt)| = exp(αt)',37,GOLD)+rule(396)
 b+=c(490,'Example: λ = −3+6i',35)
 b+=c(590,'|exp((−3+6i)t)| = e⁻³ᵗ',34,BLUE)
 b+=c(714,'Every solution decays exactly when all Re λ < 0.',26,MUTED)
 finish('07-continuous-time-decay.svg','Negative real parts give asymptotic decay',b)

def qualitative_cases():
 b=heading('STEADY PARTS AND GROWTH · THE INITIAL COEFFICIENTS MATTER')
 for y,s,col in [(118,'Re λ < 0: the contribution decays.',GREEN),(216,'λ = 0: a pure eigenvector stays fixed.',BLUE),(314,'Re λ > 0: a present contribution grows.',GOLD)]:b+=c(y,s,30,col)
 b+=rule(372)+c(448,'Added zero-root counterexample:',26,MUTED)
 b+=matrix(115,500,NILPOTENT,cell=70,size=33)
 b+=text(500,558,'u(t) = (t,1)ᵀ',34,BLUE,'middle')
 b+=c(694,'Both roots are zero, but this defective example grows.',26,GOLD)
 b+=c(743,'A zero eigenvalue alone does not guarantee convergence.',23,MUTED)
 finish('08-steady-or-growing.svg','Eigenvector structure matters at zero real part',b,height=780)

def stability_test():
 b=heading('REAL TWO-BY-TWO STABILITY · BOTH CONDITIONS ARE NEEDED')
 b+=c(116,'tr A < 0 and det A > 0',38)
 b+=c(222,'⇔ both eigenvalues have negative real part',29,BLUE)+rule(279)
 b+=text(125,439,'B =',34,GREEN)+matrix(310,365,COUNTER,cell=95,size=35)
 b+=c(562,'tr B = −1, but det B = −2.',32,GOLD)
 b+=c(653,'The +1 eigenvalue gives a growing component.',28)
 b+=c(731,'The opening example has det A = 0, so it retains a steady part.',23,MUTED)
 finish('09-trace-determinant-test.svg','Negative trace alone is insufficient for decay',b)

def initial_coordinates():
 b=heading('INITIAL COORDINATES · THE SAME EIGENVECTOR MATRIX AS DIAGONALIZATION')
 b+=c(118,'Sc = u(0); c = S⁻¹u(0)',35)
 b+=text(200,246,'S',31,GREEN,'middle')+matrix(125,285,S,cell=65,size=33)
 b+=text(590,246,'3S⁻¹',31,BLUE,'middle')+matrix(515,285,SINUM,cell=65,size=33,color=BLUE)
 b+=c(489,'u(0) = (1,0)ᵀ',35)
 b+=c(590,'c = (1/3,1/3)ᵀ',37,GOLD)
 b+=c(716,'The initial coordinates stay fixed as exponentials evolve.',25,MUTED)
 finish('10-initial-coordinates.svg','The initial coefficients are S inverse times u0',b)

def decouple():
 b=heading('CHANGE VARIABLES · THE EIGENVECTOR BASIS UNCOUPLES THE EQUATIONS')
 for y,s,col in [(115,'u = Sv',GREEN),(210,'Sv′ = ASv',BLUE),(305,'v′ = S⁻¹ASv = Λv',GOLD)]:b+=c(y,s,36,col)
 b+=rule(362)+c(448,'vᵢ(t) = exp(λᵢt)vᵢ(0)',34)
 b+=c(551,'u(t) = S exp(Λt) S⁻¹u(0)',34,BLUE)
 b+=c(653,'= exp(At)u(0)',38,GOLD)
 b+=c(730,'This coordinate derivation assumes S is invertible.',25,MUTED)
 finish('11-decoupled-system.svg','The diagonal coordinates solve independent scalar equations',b)

def exponential_series():
 b=heading('MATRIX EXPONENTIAL · A POWER SERIES, NOT ENTRYWISE EXPONENTIATION')
 b+=c(119,'exp(At) = I + At + (At)²/2!',32)
 b+=c(209,'+ (At)³/3! + ···',35,BLUE)
 b+=c(318,'General term: (At)ᵏ/k!',35,GOLD)+rule(375)
 b+=c(466,'Converges for every finite A and t.',31)
 b+=c(563,'E′(t) = AE(t); E(0) = I',35,BLUE)
 b+=c(663,'u(t) = E(t)u(0)',38)
 b+=c(736,'The definition remains valid without diagonalization.',24,MUTED)
 finish('12-exponential-series.svg','Factorial denominators define the matrix exponential for all matrices',b)

def geometric():
 b=heading('TWO MATRIX SERIES · FACTORIALS CHANGE THE CONVERGENCE REGION')
 for y,label,formula,col in [(115,'Exponential','Σ (At)ᵏ/k! = exp(At)',GREEN),(343,'Geometric','Σ (At)ᵏ = (I−At)⁻¹',BLUE)]:
  b+=c(y,label,26,MUTED)+c(y+78,formula,34,col)
 b+=c(268,'Every finite t.',29,GREEN)
 b+=c(495,'Requires all eigenvalue magnitudes |μ| < 1.',28,BLUE)+rule(548)
 b+=c(628,'At = 2I: the inverse exists; the series diverges.',27,GOLD)
 b+=c(725,'For the opening A, the geometric series requires 3|t| < 1.',24,MUTED)
 finish('13-geometric-versus-exponential.svg','The geometric series has a spectral restriction',b)

def series_factorization():
 b=heading('FACTOR THE CONVERGENT SERIES · USE Aᵏ = SΛᵏS⁻¹')
 b+=c(118,'I = SIS⁻¹',36)
 b+=c(222,'At = S(Λt)S⁻¹',36,BLUE)
 b+=c(326,'A²t²/2! = S(Λ²t²/2!)S⁻¹',32,GOLD)+rule(382)
 b+=c(476,'exp(At) = S[I+Λt+Λ²t²/2!+···]S⁻¹',28)
 b+=c(580,'= S exp(Λt) S⁻¹',38,BLUE)
 b+=c(716,'This factorization uses diagonalizability; the series does not.',24,MUTED)
 finish('14-series-diagonalization.svg','The matrix-power cancellation also factors the exponential series',b)

def explicit_exponential():
 b=heading('EXPLICIT EXPONENTIAL · EVALUATE THE OPENING EXAMPLE’S FACTORIZATION')
 b+=c(111,'z = e⁻³ᵗ',37)
 b+=text(70,275,'exp(At) = 1/3',29,GREEN)+matrix(355,205,[['2+z','2−2z'],['1−z','1+2z']],cell=165,size=30)
 b+=c(405,'At t = 0: z = 1. At infinity: z → 0.',28)
 b+=text(195,493,'E(0) = I',29,BLUE,'middle')+matrix(125,535,[[1,0],[0,1]],cell=65,size=31,color=BLUE)
 b+=text(590,493,'E(∞) = 1/3 times',27,GOLD,'middle')+matrix(520,535,[[2,2],[1,1]],cell=65,size=31,color=GOLD)
 b+=c(724,'Full product added; the first column is the worked solution.',24,MUTED)
 finish('15-explicit-exponential.svg','The explicit two-by-two exponential gives every initial-value solution',b)

def regions():
 b=heading('TWO STABILITY REGIONS · CONTINUOUS TIME AND DISCRETE TIME DIFFER')
 for ox,title,condition,kind in [(220,'exp(At) → 0','Re λ < 0','half-plane'),(590,'Aᵏ → 0','|λ| < 1','disk')]:
  b+=text(ox,118,title,34,GREEN,'middle')
  if kind=='half-plane':b+=f'<rect x="55" y="185" width="165" height="310" fill="{GREEN}" fill-opacity=".07"/>'
  else:b+=f'<circle cx="{ox}" cy="340" r="65" fill="{GREEN}" fill-opacity=".07" stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="4 3"/>'
  b+=line(ox-155,340,ox+155,340,MUTED,1,arrow=True)+line(ox,495,ox,185,MUTED,1,'4 3',arrow=True)
  for value,label,y in [(-2,'−2',388),(.5,'1/2',307)]:
   inside=value<0 if kind=='half-plane' else abs(value)<1;color=GREEN if inside else GOLD
   b+=dot(ox+65*value,340,color,5)+text(ox+65*value,y,label,24,color,'middle')
  b+=text(ox+150,372,'Re λ',19,MUTED,'end')+text(ox+10,201,'Im λ',19,MUTED)
  b+=text(ox,567,condition,33,BLUE,'middle')
 b+=c(662,'The boundary is excluded in each strict decay condition.',27,GOLD)
 b+=c(729,'−2 works only for continuous time; 1/2 only for powers.',24,MUTED)
 b+=meta('stability-regions',dict(origins=[[220,340],[590,340]],scale=65,realSamples=['-2','1/2'],inside=[[True,False],[False,True]]))
 finish('16-stability-regions.svg','The left half-plane and open unit disk describe different kinds of decay',b)

def second_order():
 b=heading('SECOND ORDER TO FIRST ORDER · STORE y′ AND y IN THAT ORDER')
 b+=c(114,'y″ + by′ + ky = 0',37)
 b+=matrix(55,210,[['y″'],['y′']],cell=110,size=35)+text(235,269,'=',35,MUTED)
 b+=matrix(315,210,[['−b','−k'],[1,0]],cell=110,size=33,color=BLUE)+matrix(605,210,[['y′'],['y']],cell=100,size=35)
 b+=c(438,'u = (y′,y)ᵀ; u′ = Au',35)
 b+=c(539,'det(A−λI) = λ²+bλ+k',34,BLUE)
 b+=c(636,'For real b,k: decay ⇔ b > 0 and k > 0.',29,GOLD)
 b+=c(731,'The first row carries the equation; the second carries y′ = y′.',23,MUTED)
 finish('17-second-order-system.svg','A scalar second-order equation becomes a two-dimensional system',b)

def main():
 for f in [initial_system,eigenvalues,eigenvectors,pure_exponentials,coefficients,solution_chart,continuous_decay,qualitative_cases,stability_test,initial_coordinates,decouple,exponential_series,geometric,series_factorization,explicit_exponential,regions,second_order]:f()
 print(f'Redrew 17 Lecture 23 figures in {d.OUT}')

if __name__=='__main__':main()
