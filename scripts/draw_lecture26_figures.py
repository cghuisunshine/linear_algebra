#!/usr/bin/env python3
"""Recreate Lecture 26 mathematics as editable, self-contained SVG figures."""
from pathlib import Path
from html import escape
from math import pi,cos,sin
import json
import re
import draw_lecture1_figures as d
from build_lecture26_book import H,F4

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-26/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
line,dot=d.line,d.dot
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED
SUB=dict(zip('₀₁₂₃₄₅₆₇₈₉ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ','0123456789aehijklmnoprstuvx'))
SUPER=dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺⁼⁽⁾ᵃᵇᵉⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘˣʸᶻᴴᵀ','0123456789−+=()abeijklmnoprstuxyzHT'))
def text(x,y,value,size=22,color=INK,anchor='start',cls=''):
 # Use standard characters in positioned spans: small Unicode index letters
 # have incomplete font coverage in standalone SVG viewers.
 value=str(value)
 def run(m):
  part=m.group();sub=part[0] in SUB;lookup=SUB if sub else SUPER
  return '<tspan baseline-shift="'+('sub' if sub else 'super')+'" font-size="70%">'+escape(''.join(lookup[ch] for ch in part))+'</tspan>'
 pattern='['+re.escape(''.join(SUB))+']+|['+re.escape(''.join(SUPER))+']+'
 body=re.sub(pattern,run,escape(value))
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" class="{cls}">{body}</text>'
def matrix(x,y,values,size=27,color=INK,cell=46):
 rows,cols=len(values),len(values[0]);width,height=cols*cell+14,rows*41+6
 result=f'<path d="M{x+9} {y}h-9v{height}h9 M{x+width-9} {y}h9v{height}h-9" fill="none" stroke="{color}" stroke-width="1.8"/>'
 for i,row in enumerate(values):
  for j,value in enumerate(row):result+=text(x+7+cell*(j+.5),y+32+i*41,value,size,color,'middle')
 return result
def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,desc=None):d.save(name,title,desc or title,b,760)
def box(x,y,w,h,title,subtitle,color=GREEN):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}" fill-opacity=".04" stroke="{color}" stroke-width="1"/>'+text(x+w/2,y+43,title,29,color,'middle')+text(x+w/2,y+78,subtitle,18,MUTED,'middle')

def roadmap():
 b=heading('LECTURE 26 · COMPLEX GEOMETRY AND FAST FOURIER MULTIPLICATION')
 b+=c(126,'Conjugate transpose: Aᴴ = Āᵀ',36)
 for x,t,s,col in [(70,'Hermitian','Aᴴ = A',GREEN),(440,'Unitary','QᴴQ = I',BLUE)]:b+=box(x,220,290,113,t,s,col)
 b+=c(419,'Fourier: powers of a root of unity',32,GOLD)+rule(465)
 b+=c(551,'Dense n × n matrix: n² products',32)
 b+=c(645,'Sparse recursive factors: O(n log₂n)',32,BLUE)
 b+=c(732,'Orthogonality explains the inverse; structure explains speed.',23,MUTED)
 finish('01-complex-to-fourier.svg','Complex geometry leads to a special fast transform',b)

def norm():
 b=heading('COMPLEX NORM · A NONZERO VECTOR MUST HAVE POSITIVE LENGTH')
 b+=text(155,189,'z =',37,GREEN)+matrix(330,120,[[1],['i']],cell=95,size=39)
 b+=c(328,'zᵀz = 1+i² = 0',39,GOLD)
 b+=c(435,'zᴴz = 1+(−i)i = 2',39,BLUE)+rule(489)
 b+=c(576,'‖z‖ = √2',43)
 b+=c(677,'In general: ‖z‖² = Σⱼ |zⱼ|²',35)
 b+=c(733,'Conjugate the transposed factor.',25,MUTED)
 finish('02-complex-length.svg','The vector one i has squared norm two',b)

def adjoint():
 b=heading('ADJOINT · TRANSPOSE AND COMPLEX CONJUGATE')
 b+=c(125,'z = (1,i)ᵀ  ⇒  zᴴ = (1,−i)',36)
 b+=c(251,'⟨y,x⟩ = yᴴx = Σⱼ ȳⱼxⱼ',36,BLUE)+rule(312)
 b+=c(399,'x = (1,i)ᵀ;  y = (1,1)ᵀ',32)
 b+=c(492,'yᴴx = 1+i',39,GOLD)+c(585,'xᴴy = 1−i',39,GREEN)
 b+=c(674,'Swapping arguments conjugates the inner product.',25,MUTED)
 b+=c(734,'Aᴴ = Āᵀ = A*;  (AB)ᴴ = BᴴAᴴ',28)
 finish('03-adjoint-inner-product.svg','A complex cross-product need not be real',b)

def hermitian():
 b=heading('HERMITIAN · CONJUGATE SYMMETRY IS THE COMPLEX ANALOGUE')
 b+=text(120,212,'A =',36,GREEN)+matrix(280,145,H,cell=140,size=36)
 b+=c(359,'Aᴴ = A; opposite entries are conjugates.',30,BLUE)+rule(420)
 b+=c(511,'Real diagonal: 2 and 5',34)
 b+=c(607,'det A = 10−(3+i)(3−i) = 0',32,GOLD)
 b+=c(698,'Added eigenvalue check: 0 and 7',31)
 b+=meta('hermitian-example',dict(matrix=H,eigenvalues=[0,7]))
 finish('04-hermitian-example.svg','The lecture Hermitian matrix has a real diagonal and conjugate off-diagonal entries',b)

def unitary():
 b=heading('REAL-TO-COMPLEX DICTIONARY · KEEP THE CONJUGATES')
 for x,t,col in [(220,'Real',GREEN),(590,'Complex',BLUE)]:b+=text(x,128,t,35,col,'middle')
 for y,left,right in [(248,'xᵀx','xᴴx'),(365,'Aᵀ = A','Aᴴ = A'),(482,'QᵀQ = I','QᴴQ = I')]:
  b+=text(220,y,left,37,GREEN,'middle')+text(590,y,right,37,BLUE,'middle')+line(345,y-14,430,y-14,GOLD,1.7,arrow=True)
 b+=text(220,552,'Orthogonal',28,MUTED,'middle')+text(590,552,'Unitary',28,MUTED,'middle')
 b+=rule(597)+c(670,'Square Q: Q⁻¹ = Qᴴ; ‖Qx‖ = ‖x‖',31)
 b+=c(732,'Orthonormality means qᵢᴴqⱼ = δᵢⱼ.',26,MUTED)
 finish('05-unitary-dictionary.svg','Conjugate transpose extends lengths symmetry and orthogonality',b)

def entries():
 b=heading('FOURIER MATRIX · ZERO-BASED ROW AND COLUMN INDICES')
 b+=c(127,'w = e^(2πi/n);  (Fₙ)ⱼₖ = wʲᵏ',34)
 vals=[[1,1,1,1],[1,'w','w²','w³'],[1,'w²','w⁴','w⁶'],[1,'w³','w⁶','w⁹']]
 b+=text(140,309,'F₄ =',32,GREEN)+matrix(275,239,vals,cell=78,size=30)
 b+=c(492,'Pattern shown before substituting w₄ = i.',26,MUTED)+rule(535)
 b+=c(620,'General last exponent: (n−1)²',32,GOLD)
 b+=c(718,'Fₙᵀ = Fₙ; generally Fₙᴴ ≠ Fₙ.',31,BLUE)
 finish('06-fourier-entries.svg','Row index times column index determines each Fourier exponent',b)

def roots():
 ox,oy,radius=390,355,175
 b=heading('SIXTH ROOTS OF ONE · MULTIPLICATION ADVANCES THE ANGLE')
 b+=line(100,oy,680,oy,MUTED,1,arrow=True)+line(ox,580,ox,110,MUTED,1,arrow=True)
 b+=f'<circle cx="{ox}" cy="{oy}" r="{radius}" stroke="{GREEN}" fill="none" stroke-width="1.4"/>'
 points=[]
 for k in range(6):
  a=2*pi*k/6;x=ox+radius*cos(a);y=oy-radius*sin(a);points.append([round(x,6),round(y,6)])
  b+=line(ox,oy,x,y,GREEN,.9)+dot(x,y,GOLD,6)
  label=['1 = w⁶','w','w²','w³ = −1','w⁴','w⁵'][k]
  lx=ox+(radius+45)*cos(a);ly=oy-(radius+35)*sin(a)+(32 if k in [0,3] else 8)
  b+=text(round(lx,2),round(ly,2),label,27,BLUE,'middle')
 b+=text(700,oy+25,'Re',20,MUTED)+text(ox+13,111,'Im',20,MUTED)
 b+=c(639,'w = e^(2πi/6); one step = 60°',34)
 b+=c(732,'|wᵏ| = 1; powers return after six steps.',27,MUTED)
 b+=meta('root-geometry',dict(n=6,origin=[ox,oy],radius=radius,points=points))
 finish('07-roots-of-unity.svg','Six equally spaced powers lie on the unit circle',b)

def four():
 b=heading('THE FOUR-POINT FOURIER MATRIX · w₄ = i')
 b+=c(127,'1, i, −1, −i, 1, …',37,BLUE)
 b+=text(108,305,'F₄ =',36,GREEN)+matrix(250,234,F4,cell=99,size=34)
 b+=rule(483)+c(567,'Entry (2,3): i⁶ = −1',34,GOLD)
 b+=c(656,'Entry (3,3): i⁹ = i',34)
 b+=c(733,'All row and column labels start at zero.',26,MUTED)
 b+=meta('fourier-four',dict(matrix=F4,sign='positive',normalized=False))
 finish('08-fourier-four.svg','The explicit positive-exponent four-point Fourier matrix',b)

def orthogonality():
 b=heading('ORTHOGONAL COLUMNS · ORDINARY TRANSPOSE GIVES THE WRONG TEST')
 b+=c(130,'f₁ = (1,i,−1,−i)ᵀ',34)+c(222,'f₃ = (1,−i,−1,i)ᵀ',34,BLUE)
 b+=rule(280)+c(375,'f₁ᵀf₃ = 1+1+1+1 = 4',35,GOLD)
 b+=c(486,'f₁ᴴf₃ = 1−1+1−1 = 0',35,GREEN)
 b+=rule(546)+c(634,'General cross-product: Σⱼ w^(j(b−a)) = 0',28)
 b+=c(730,'The geometric sum vanishes for distinct columns.',25,MUTED)
 finish('09-column-orthogonality.svg','Conjugation makes distinct Fourier columns perpendicular',b)

def inverse():
 b=heading('NORMALIZATION · RAW Fₙ AND UNITARY Uₙ HAVE DIFFERENT SCALES')
 for y,s,col in [(132,'FₙᴴFₙ = nI',GREEN),(255,'Uₙ = Fₙ/√n',BLUE),(380,'Uₙ⁻¹ = Uₙᴴ',BLUE),(508,'Fₙ⁻¹ = Fₙᴴ/n',GOLD)]:b+=c(y,s,40,col)
 b+=rule(568)+c(650,'For n=4: U₄=F₄/2; F₄⁻¹=F₄ᴴ/4',31)
 b+=c(733,'Raw column length √n; normalized column length 1.',25,MUTED)
 finish('10-normalization-and-inverse.svg','The raw Fourier inverse includes the factor one over n',b)

def half():
 b=heading('HALF-SIZE ROOTS · SQUARING DOUBLES THE ANGLE')
 for y,s,col in [(132,'n = 2m',GREEN),(257,'wₙ² = e^(4πi/n) = wₘ',BLUE),(389,'wₙᵐ = −1',GOLD)]:b+=c(y,s,39,col)
 b+=rule(448)+c(538,'w₆₄² = w₃₂',40)
 b+=c(645,'Even input powers: wₙʲ⁽²ʳ⁾ = wₘʲʳ',32)
 b+=c(732,'These are scalar identities, not squares of matrices.',25,MUTED)
 finish('11-half-size-roots.svg','A doubled angle supplies the primitive root for a half-size transform',b)

def factorization():
 b=heading('SPARSE FACTORIZATION · READ RIGHT TO LEFT WHEN APPLYING')
 b+=c(125,'F₂ₘ = B · diag(Fₘ,Fₘ) · P',35)
 b+=text(63,300,'B =',31,GREEN)+matrix(153,234,[['I','D'],['I','−D']],cell=72,size=31)
 b+=text(388,300,'Middle =',26,BLUE)+matrix(515,234,[['Fₘ',0],[0,'Fₘ']],cell=78,size=30,color=BLUE)
 b+=c(433,'D = diag(1,w,…,wᵐ⁻¹); w=w₂ₘ',29,GOLD)
 b+=rule(486)
 for x,t,s,col in [(50,'P','Even/odd inputs',GREEN),(295,'diag(Fₘ,Fₘ)','Two transforms',BLUE),(540,'B','Add and subtract',GOLD)]:b+=box(x,546,210,111,t,s,col)
 b+=line(275,600,285,600,GOLD,1.6,arrow=True)+line(520,600,530,600,GOLD,1.6,arrow=True)
 b+=c(731,'Every full factor is 2m × 2m; every block is m × m.',25,MUTED)
 finish('12-sparse-factorization.svg','Permutation then half-size transforms then butterfly combination',b)

def permutation():
 b=heading('INPUT PERMUTATION · ZERO-BASED EVENS BEFORE ODDS')
 order=[0,2,4,6,1,3,5,7]
 b+=text(72,134,'Input',26,MUTED)+text(620,134,'After P',26,MUTED)
 for k in range(8):
  y=199+51*k;j=order.index(k);yy=199+51*j;col=GREEN if k%2==0 else BLUE
  b+=text(125,y+7,f'x{k}',29,col,'middle')+line(170,y,595,yy,col,1.5,arrow=True)+text(652,yy+7,f'x{k}',29,col,'middle')
 b+=c(668,'Px = (x₀,x₂,x₄,x₆, x₁,x₃,x₅,x₇)ᵀ',30,GOLD)
 b+=c(733,'This step rearranges entries without scaling or adding.',24,MUTED)
 b+=meta('even-odd-order',dict(n=8,order=order))
 finish('13-even-odd-permutation.svg','Eight inputs separate into two groups of four',b)

def butterfly():
 b=heading('BUTTERFLY · REUSE THE SAME TWIDDLE PRODUCT IN BOTH OUTPUTS')
 b+=text(110,190,'Eⱼ',35,GREEN,'middle')+text(110,380,'Oⱼ',35,BLUE,'middle')
 b+=box(210,329,151,84,'× wₙʲ','',BLUE)
 b+=line(150,177,490,177,GREEN,2,arrow=True)+line(150,367,200,367,BLUE,2,arrow=True)
 b+=line(365,367,490,367,BLUE,2,arrow=True)+line(385,367,490,177,BLUE,1.5,arrow=True)+line(180,177,490,367,GREEN,1.5,arrow=True)
 b+=text(518,187,'+',34,GREEN,'middle')+text(518,377,'−',34,GOLD,'middle')
 b+=text(560,189,'yⱼ = Eⱼ+wₙʲOⱼ',22,GREEN)+text(560,379,'yⱼ₊ₘ = Eⱼ−wₙʲOⱼ',21,GOLD)
 b+=rule(456)+c(533,'Added n=4 input: x=(1,2,3,4)ᵀ',30)
 b+=c(616,'E=(4,−2)ᵀ; O=(6,−2)ᵀ; D=diag(1,i)',27,BLUE)
 b+=c(701,'y=(10,−2−2i,−2,−2+2i)ᵀ',31,GOLD)
 b+=meta('worked-transform',dict(input=[1,2,3,4],even=[4,-2],odd=[6,-2],output=['10','−2−2i','−2','−2+2i']))
 finish('14-twiddle-butterfly.svg','One twiddle product serves a sum and a difference',b)

def recursion():
 b=heading('RECURSION · THE SAME SPLIT APPLIES TO EVERY SMALLER TRANSFORM')
 for y,t,sub in [(142,'1 × F₆₄','One dense transform'),(270,'2 × F₃₂','Even and odd'),(398,'4 × F₁₆','Four residue classes'),(526,'64 × F₁','Continue to size one')]:
  b+=text(236,y,t,36,GREEN,'middle')+text(570,y,sub,24,MUTED,'middle')
 for y in [170,298,426]:b+=line(236,y,236,y+46,BLUE,2,arrow=True)
 b+=rule(582)+c(650,'n=8 leaf order: 0,4,2,6,1,5,3,7',32,GOLD)
 b+=c(733,'Reverse binary index digits: 001 → 100.',27,MUTED)
 b+=meta('bit-reversal',dict(n=8,order=[0,4,2,6,1,5,3,7]))
 finish('15-recursion-and-bit-reversal.svg','Repeated even odd separation leads to bit reversal at the leaves',b)

def cost():
 b=heading('OPERATION COUNT · n = 2ᵖ AND M(1) = 0')
 b+=c(127,'M(n) = 2M(n/2) + n/2',36)
 b+=c(250,'Each stage: n/2 twiddle products',32,BLUE)
 b+=c(363,'Number of stages: log₂n',35,BLUE)+rule(420)
 b+=c(513,'M(n) = ½n log₂n',42,GOLD)
 b+=c(626,'Additions/subtractions: n log₂n',32)
 b+=c(730,'Nominal complex multiplications include trivial twiddles.',24,MUTED)
 finish('16-operation-count.svg','The number of twiddle products is n over two times log base two n',b)

def savings():
 b=heading('n = 1024 · EXACT NOMINAL COUNTS COMPLETE THE LECTURE COMPARISON')
 for x,t,num,col in [(210,'Dense products','1,048,576',BLUE),(590,'FFT twiddle products','5,120',GREEN)]:
  b+=text(x,174,t,26,col,'middle')+text(x,271,num,41,col,'middle')
 b+=rule(335)+c(428,'Count ratio: 204.8 ≈ 200',38,GOLD)
 b+=c(550,'Easy inverse: conjugate orthogonality',31)
 b+=c(645,'Fast multiplication: special recursive factors',29,BLUE)
 b+=c(733,'Arithmetic-count ratio does not guarantee elapsed-time ratio.',23,MUTED)
 b+=meta('operation-counts',dict(n=1024,dense=1048576,twiddle=5120,additions=10240,ratio='204.8'))
 finish('17-fft-savings.svg','Factoring the matrix reduces the nominal product count by about two hundred',b)

def main():
 for f in [roadmap,norm,adjoint,hermitian,unitary,entries,roots,four,orthogonality,inverse,half,factorization,permutation,butterfly,recursion,cost,savings]:f()
 print('Drew 17 Lecture 26 SVG figures.')
if __name__=='__main__':main()
