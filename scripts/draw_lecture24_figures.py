#!/usr/bin/env python3
"""Draw Lecture 24's formulas and geometry; plot discrete evolution with Matplotlib."""
from pathlib import Path
from html import escape
import json,os,re
import draw_lecture1_figures as d
from build_lecture24_book import A,B,X,Y,SWAP,Q

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-24/figures';d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=760,desc=None):save(name,title,desc or title,b,height)

def definition():
 b=heading('MARKOV MATRIX · NONNEGATIVE ENTRIES, COLUMN SUMS ONE')
 b+=c(115,'Origin state j selects column j.',28,MUTED)
 values=[['0.1','0.01','0.3'],['0.2','0.99','0.3'],['0.7','0','0.4']]
 b+=matrix(200,230,values,size=38,cell=125)
 for x,j in [(269.5,1),(394.5,2),(519.5,3)]:
  b+=text(x,192,f'j = {j}',25,BLUE,'middle')
  b+=line(x,388,x,465,BLUE,1.7,arrow=True)+text(x,507,'Σ = 1',27,BLUE,'middle')
 b+=c(621,'aᵢⱼ ≥ 0;  Σᵢ aᵢⱼ = 1',36,GOLD)
 b+=c(718,'uₖ₊₁ = Auₖ redistributes a conserved total.',27,MUTED)
 finish('01-markov-definition.svg','The lecture’s column-stochastic three-state matrix',b)

def powers():
 b=heading('POWERS AND EIGENVALUES · CONSERVATION AND THE UNIT DISK')
 b+=c(113,'𝟙ᵀA = 𝟙ᵀ ⇒ 𝟙ᵀAᵏu₀ = 𝟙ᵀu₀',30)
 ox,oy,r=400,367,150
 b+=f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="{GREEN}" fill-opacity=".06" stroke="{GREEN}" stroke-width="2"/>'
 b+=line(185,oy,615,oy,MUTED,1.2,arrow=True)+line(ox,552,ox,173,MUTED,1.2,arrow=True)
 b+=text(628,oy+8,'Re λ',21,MUTED)+text(ox+13,181,'Im λ',21,MUTED)
 b+=dot(550,oy,GOLD,7)+text(570,oy+38,'λ = 1',25,GOLD)
 b+=c(612,'Every eigenvalue satisfies |λ| ≤ 1.',32)
 b+=c(687,'Ax = x ⇒ Aᵏx = x',32,BLUE)
 b+=c(735,'The boundary can contain more than just λ = 1.',23,MUTED)
 finish('02-powers-and-spectrum.svg','Markov eigenvalues lie in the closed unit disk',b)

def steady_transient():
 b=heading('STEADY AND TRANSIENT · STRICT DECAY NEEDS |λ| < 1')
 b+=c(120,'uₖ = c₁x₁ + Σᵢ₌₂ⁿ cᵢλᵢᵏxᵢ',34)
 b+=line(400,157,400,243,GREEN,2,arrow=True)+c(293,'uₖ → c₁x₁',39,GOLD)
 b+=c(358,'For an eigenbasis and every other |λᵢ| < 1.',26,MUTED)+rule(400)
 b+=text(205,468,'Added periodic exception',24,BLUE,'middle')
 b+=matrix(115,507,SWAP,cell=75,size=32,color=BLUE)
 b+=text(520,551,'(1,0)ᵀ ⇄ (0,1)ᵀ',31,BLUE,'middle')
 b+=c(662,'Eigenvalue −1 causes alternation, not decay.',28,GOLD)
 b+=c(735,'Some positive power guarantees unique positive equilibrium.',23,MUTED)
 finish('03-steady-and-transient.svg','A steady limit needs hypotheses beyond being Markov',b)

def left_null():
 b=heading('WHY ONE IS AN EIGENVALUE · ADD THE ROWS OF A−I')
 b+=matrix(180,115,[['−0.9','0.01','0.3'],['0.2','−0.01','0.3'],['0.7','0','−0.6']],size=34,cell=145)
 b+=line(180,287,629,287,MUTED,1)
 for x in [259.5,404.5,549.5]:b+=text(x,332,'0',34,GOLD,'middle')
 b+=c(435,'𝟙ᵀ(A−I) = 0',38)
 b+=c(531,'Dependent rows ⇒ A−I is singular',31,BLUE)
 b+=c(628,'Some nonzero x satisfies (A−I)x = 0.',30)
 b+=c(727,'Left null vector 𝟙; right null vector x. They differ.',25,MUTED)
 finish('04-left-nullspace.svg','The row sum of A minus I proves singularity',b)

def transpose():
 b=heading('TRANSPOSE · THE SAME ROOTS, DIFFERENT EIGENVECTORS')
 for y,s,col in [(129,'det(A−λI)',GREEN),(254,'= det((A−λI)ᵀ)',BLUE),(379,'= det(Aᵀ−λI)',GREEN)]:b+=c(y,s,39,col)
 b+=rule(437)
 for x,title,body in [(210,'Conservation','𝟙ᵀA = 𝟙ᵀ'),(590,'Stationarity','Ax = x')]:
  b+=text(x,522,title,27,MUTED,'middle')+text(x,604,body,34,GOLD,'middle')
 b+=c(728,'Equal characteristic polynomials preserve multiplicities.',24,MUTED)
 finish('05-transpose-eigenvalues.svg','Transpose preserves the characteristic polynomial',b)

def normalized():
 b=heading('THREE-STATE STATIONARY VECTOR · SOLVE, THEN NORMALIZE')
 b+=c(115,'0.7x₁ = 0.6x₃',34)
 b+=c(210,'−0.54 + 0.01x₂ + 0.21 = 0',32,BLUE)
 b+=text(180,386,'x =',35,GREEN)+matrix(300,302,[['0.6'],['33'],['0.7']],size=35,cell=95)
 b+=c(510,'x₁+x₂+x₃ = 34.3',31,GOLD)
 b+=c(614,'π = (6,330,7)ᵀ/343',37)
 b+=c(718,'Aπ = π; π ≥ 0; 𝟙ᵀπ = 1',29,BLUE)
 finish('06-three-state-stationary.svg','Normalize the stationary vector to total one',b)

def migration():
 b=heading('MIGRATION MODEL · COLUMN ORIGIN, ROW DESTINATION')
 for x,label,col,stay in [(195,'California',GREEN,'90% stay'),(605,'Massachusetts',BLUE,'80% stay')]:
  b+=f'<circle cx="{x}" cy="270" r="115" fill="{col}" fill-opacity=".06" stroke="{col}" stroke-width="1.7"/>'
  b+=text(x,264,label,28,col,'middle')+text(x,307,stay,24,MUTED,'middle')
 b+=line(313,230,487,230,GREEN,2.5,arrow=True)+text(400,200,'10%',25,GREEN,'middle')
 b+=line(487,330,313,330,BLUE,2.5,arrow=True)+text(400,378,'20%',25,BLUE,'middle')
 b+=text(160,566,'A =',34,GREEN)+matrix(310,497,[['0.9','0.2'],['0.1','0.8']],size=36,cell=100)
 b+=c(673,'Cₖ₊₁ = 0.9Cₖ + 0.2Mₖ',30)
 b+=c(732,'Mₖ₊₁ = 0.1Cₖ + 0.8Mₖ',30,BLUE)
 finish('07-migration-model.svg','Two states exchange population using fixed fractions',b)

def first_steps():
 b=heading('FIRST STEPS · TOTAL POPULATION STAYS 1000')
 b+=text(180,133,'Step k',26,MUTED,'middle')+text(390,133,'California',26,GREEN,'middle')+text(620,133,'Massachusetts',26,BLUE,'middle')
 for y,k,a,z in [(246,0,0,1000),(371,1,200,800),(496,2,340,660)]:
  b+=text(180,y,str(k),34,MUTED,'middle')+text(390,y,str(a),38,GREEN,'middle')+text(620,y,str(z),38,BLUE,'middle')+line(85,y+34,715,y+34,MUTED,.5)
 b+=c(618,'Second step: 20 return; 160 move west.',29,GOLD)
 b+=c(728,'Cₖ + Mₖ = 1000 at every step.',31)
 finish('08-first-steps.svg','The first two migrations preserve the initial total',b)

def eigenpairs():
 b=heading('MIGRATION EIGENPAIRS · TRACE GIVES THE SECOND EIGENVALUE')
 b+=c(113,'tr A = 1.7 ⇒ λ₁ = 1, λ₂ = 0.7',33)
 for x,label,vec,col in [(200,'λ₁ = 1',X,GREEN),(590,'λ₂ = 0.7',Y,BLUE)]:
  b+=text(x,221,label,33,col,'middle')+matrix(x-47,274,vec,size=37,cell=80,color=col)
 b+=rule(425)+c(512,'Ax₁ = x₁; Ax₂ = 0.7x₂',33)
 b+=c(608,'Steady population: (2000/3,1000/3)ᵀ',30,GOLD)
 b+=c(721,'x₂ has zero total: it only redistributes people.',26,MUTED)
 finish('09-migration-eigenpairs.svg','Stationary and transient directions of the migration matrix',b)

def migration_chart():
 os.environ.setdefault('MPLCONFIGDIR','/private/tmp/strang-matplotlib-cache')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'font.family':'DejaVu Serif','font.size':19,'svg.fonttype':'none','svg.hashsalt':'strang-lecture24','path.simplify':False})
 fig,ax=plt.subplots(figsize=(800/72,760/72),dpi=72,facecolor='#fffef9')
 fig.subplots_adjust(left=.16,right=.95,bottom=.25,top=.84);ax.set_facecolor('#fffef9')
 for side in ['top','right']:ax.spines[side].set_visible(False)
 for side in ['left','bottom']:ax.spines[side].set_color(MUTED)
 ax.tick_params(colors=MUTED,labelsize=18);ax.grid(color='#e4e7dd',linewidth=.7)
 ks=list(range(21));cal=[2000/3*(1-.7**k) for k in ks];mass=[1000/3+2000/3*.7**k for k in ks]
 ax.axhline(2000/3,color=GREEN,lw=1.2,ls='--',alpha=.55,gid='steady-first')
 ax.axhline(1000/3,color=BLUE,lw=1.2,ls='--',alpha=.55,gid='steady-second')
 ax.plot(ks,cal,'o-',color=GREEN,lw=2.1,ms=5,label='California',gid='component-first')
 ax.plot(ks,mass,'o-',color=BLUE,lw=2.1,ms=5,label='Massachusetts',gid='component-second')
 ax.set_xlim(0,20);ax.set_ylim(0,1050);ax.set_xticks([0,5,10,15,20]);ax.set_yticks([0,1000/3,2000/3,1000],['0','1000/3','2000/3','1000'])
 ax.set_xlabel('Integer step k',fontsize=21,color=INK);ax.set_ylabel('Population',fontsize=21,color=INK)
 ax.legend(loc='upper right',fontsize=18,frameon=False)
 title='DISCRETE MIGRATION APPROACHES THE STEADY POPULATION'
 desc='Integer steps 0 to 20 of the lecture solution: California is (2000/3)(1-(7/10)^k), Massachusetts is 1000/3+(2000/3)(7/10)^k. Dots are discrete states and connecting segments are visual guides. Dashed lines show the limiting populations. Plotting is editorial.'
 fig.text(.045,.952,title,fontsize=12,fontfamily='DejaVu Sans',color=MUTED)
 fig.text(.5,.115,'Cₖ + Mₖ = 1000; transient factor = (0.7)ᵏ.',ha='center',fontsize=21,color=GREEN)
 fig.text(.5,.06,'Dots are integer steps; segments guide the eye.',ha='center',fontsize=17,color=MUTED)
 path=d.OUT/'10-migration-solution.svg';fig.savefig(path,format='svg',metadata={'Date':None});plt.close(fig)
 s=path.read_text().replace('<svg ','<svg role="img" aria-labelledby="title desc" ',1)
 s=re.sub(r'(<svg\b.*?>)',lambda m:m.group(1)+f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',s,count=1,flags=re.S)
 data=dict(initial=[0,1000],steady=['2000/3','1000/3'],transient=['-2000/3','2000/3'],ratio='7/10',kRange=[0,20],yRange=[0,1050],samples=21)
 path.write_text(s.replace('</svg>',meta('migration-data',data)+'</svg>'))

def conventions():
 b=heading('TWO CONVENTIONS · TRANSPOSE THE WHOLE EVOLUTION EQUATION')
 b+=c(118,'Column vectors: uₖ₊₁ = Auₖ',34)
 b+=matrix(300,173,[['0.9','0.2'],['0.1','0.8']],cell=90,size=34)
 b+=c(339,'Columns of A sum to one.',27,MUTED)+rule(389)
 b+=c(476,'Row vectors: pₖ₊₁ = pₖP',34,BLUE)
 b+=matrix(300,526,[['0.9','0.1'],['0.2','0.8']],cell=90,size=34,color=BLUE)
 b+=c(699,'P = Aᵀ; rows of P sum to one.',29,GOLD)
 finish('11-row-column-conventions.svg','Transpose converts column evolution to row evolution',b)

def coefficients():
 b=heading('ORTHONORMAL COORDINATES · ONE INNER PRODUCT SELECTS ONE TERM')
 b+=c(126,'v = x₁q₁ + x₂q₂ + ··· + xₙqₙ',34)
 b+=c(247,'qⱼᵀv = Σᵢxᵢ(qⱼᵀqᵢ)',35,BLUE)
 for x,label,value,col in [(210,'i ≠ j','qⱼᵀqᵢ = 0',MUTED),(590,'i = j','qⱼᵀqⱼ = 1',GOLD)]:
  b+=text(x,387,label,31,col,'middle')+text(x,460,value,32,col,'middle')
 b+=rule(512)+c(603,'xⱼ = qⱼᵀv',42)
 b+=c(714,'For orthogonal bⱼ: divide by bⱼᵀbⱼ.',28,BLUE)
 finish('12-orthonormal-coefficients.svg','Orthogonality removes cross terms and unit norm removes the denominator',b)

def rotation():
 b=heading('Qᵀ GIVES COORDINATES · ADDED TWO-DIMENSIONAL EXAMPLE')
 ox,oy,scale=180,405,70
 def p(a,z):return ox+scale*a,oy-scale*z
 b+=line(*p(-1.4,0),*p(6,0),MUTED,1.1,arrow=True)+line(*p(0,-2),*p(0,3.6),MUTED,1.1,arrow=True)
 for end,col,label,dx,dy in [((1.8,2.4),GREEN,'3q₁',-67,-5),((5,0),GOLD,'v = (5,0)ᵀ',10,-15)]:
  b+=line(*p(0,0),*p(*end),col,3,arrow=True)+text(p(*end)[0]+dx,p(*end)[1]+dy,label,27,col)
 b+=line(*p(1.8,2.4),*p(5,0),BLUE,3,arrow=True)+text(470,259,'−4q₂',27,BLUE)
 b+=line(*p(0,0),*p(-1.6,1.2),BLUE,1.4,'5 4',True)+text(42,298,'q₂ direction',22,BLUE)
 b+=meta('coordinate-geometry',dict(origin=[ox,oy],scale=scale,projection=['9/5','12/5'],endpoint=[5,0],q1=['3/5','4/5'],q2=['-4/5','3/5'],coordinates=[3,-4]))
 b+=c(623,'q₁=(3/5,4/5)ᵀ; q₂=(−4/5,3/5)ᵀ',29)
 b+=c(724,'Qᵀv = (3,−4)ᵀ; v = 3q₁−4q₂',31,GOLD)
 finish('13-q-transpose-coordinates.svg','Orthogonal coordinates reconstruct v from a rotated basis',b)

def function_space():
 b=heading('FOURIER SERIES · THE DIRECTIONS ARE NOW FUNCTIONS')
 for x,title,rows,col in [(210,'Vector space',['q₁','q₂','q₃','…'],GREEN),(590,'Function space',['1','cos x, sin x','cos 2x, sin 2x','…'],BLUE)]:
  b+=text(x,128,title,31,col,'middle')
  for i,s in enumerate(rows):b+=text(x,235+i*84,s,31,col,'middle')
 b+=line(365,315,435,315,GOLD,2.5,arrow=True)+rule(565)
 b+=c(640,'f ~ a₀ + Σₙ₌₁∞(aₙ cos nx + bₙ sin nx)',29)
 b+=c(728,'Finite sums are projections; the full expansion uses infinitely many.',22,MUTED)
 finish('14-functions-as-vectors.svg','Fourier series replace finite basis vectors by harmonic functions',b)

def inner_product():
 b=heading('INNER PRODUCTS · MULTIPLY CORRESPONDING VALUES, THEN ACCUMULATE')
 for y,label,formula,col in [(130,'Vectors','vᵀw = Σᵢvᵢwᵢ',GREEN),(375,'Real functions','⟨f,g⟩ = ∫₀²π f(x)g(x) dx',BLUE)]:
  b+=c(y,label,28,MUTED)+c(y+92,formula,36,col)
 b+=rule(540)+c(625,'‖f‖² = ∫₀²π f(x)² dx',36,GOLD)
 b+=c(729,'Integrate over one full period of the Fourier functions.',25,MUTED)
 finish('15-function-inner-product.svg','A function inner product replaces a finite sum with an integral',b)

def gram():
 b=heading('ORTHOGONAL, THEN NORMALIZE · GRAM MATRIX OF FIVE HARMONICS')
 b+=c(111,'Basis order: 1, cos x, sin x, cos 2x, sin 2x',26,BLUE)
 rows=[['2π' if i==j==0 else 'π' if i==j else '0' for j in range(5)] for i in range(5)]
 b+=matrix(162,184,rows,cell=92,size=34)
 b+=c(509,'Off-diagonal entries: zero inner products.',28)
 b+=c(604,'Unit functions: 1/√(2π), cos nx/√π, sin nx/√π',27,GOLD)
 b+=c(719,'Raw harmonics are orthogonal, but not unit length.',27,MUTED)
 finish('16-fourier-gram-matrix.svg','Fourier harmonic squared norms are 2 pi and pi',b)

def fourier_coefficients():
 b=heading('FOURIER COEFFICIENTS · INNER PRODUCT DIVIDED BY SQUARED LENGTH')
 for y,s,col in [(122,'aₙ = (1/π) ∫₀²π f(x) cos nx dx',GREEN),(231,'bₙ = (1/π) ∫₀²π f(x) sin nx dx',BLUE),(340,'a₀ = (1/2π) ∫₀²π f(x) dx',GOLD)]:b+=c(y,s,31,col)
 b+=rule(401)+c(487,'Added check: f(x) = 2 + 3cos x − 2sin 2x',28)
 b+=c(587,'a₀ = 2; a₁ = 3; b₂ = −2',35,BLUE)
 b+=c(663,'All other coefficients vanish.',28,MUTED)
 b+=c(735,'Convention: the constant term in the series is a₀.',25,GOLD)
 finish('17-fourier-coefficients.svg','Fourier coefficients follow the orthogonal projection rule',b)

def main():
 for f in [definition,powers,steady_transient,left_null,transpose,normalized,migration,first_steps,eigenpairs,migration_chart,conventions,coefficients,rotation,function_space,inner_product,gram,fourier_coefficients]:f()
 print('Drew 17 Lecture 24 SVGs, including the Matplotlib discrete migration chart.')
if __name__=='__main__':main()
