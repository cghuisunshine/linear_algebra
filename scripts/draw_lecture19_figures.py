#!/usr/bin/env python3
"""Recreate Lecture 19's permutation patterns, cofactors, and tridiagonal recurrence."""
from pathlib import Path
from html import escape
import json
import draw_lecture1_figures as d
from build_lecture19_book import SPARSE,REVERSE4,SYMBOLIC,SIGNS,TERMS3,tridiagonal

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-19/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,save=d.text,d.matrix,d.line,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=740,desc=None):save(name,title,desc or title,b,height)
def dm(x,y,rows,cell=65,size=32,color=GREEN):
 width=len(rows[0])*cell+14;height=len(rows)*41+6
 b=line(x,y,x,y+height,color,1.8)+line(x+width,y,x+width,y+height,color,1.8)
 for i,row in enumerate(rows):
  for j,v in enumerate(row):b+=text(x+7+cell*(j+.5),y+32+i*41,str(v),size,color,'middle')
 return b

def opening():
 b=heading('THE SAME DETERMINANT · FROM DEFINING PROPERTIES TO EXPLICIT FORMULAS')
 for y,s,col in [(125,'det I = 1',GREEN),(215,'Exchange two rows ⇒ reverse sign.',BLUE),(305,'Linear in one row at a time.',GOLD)]:b+=c(y,s,33,col)
 b+=rule(365)
 for x,label,col in [(145,'Pivots',GREEN),(400,'Permutations',BLUE),(655,'Cofactors',GOLD)]:
  b+=text(x,490,label,31,col,'middle')
 b+=c(603,'Three ways to organize the same calculation.',29)
 b+=c(693,'Today: list the signed products, then group them.',25,MUTED)
 finish('01-properties-to-formulas.svg','The defining determinant rules lead to explicit formulas',b)

def split():
 b=heading('TWO-BY-TWO · SPLIT EACH ROW, HOLD THE OTHER ROW FIXED')
 b+=c(111,'(a, b) = (a, 0) + (0, b)',32)
 for x,rows,color in [(90,[['a',0],['c',0]],MUTED),(490,[['a',0],[0,'d']],GREEN),(90,[[0,'b'],['c',0]],BLUE),(490,[[0,'b'],[0,'d']],MUTED)]:
  y=185 if rows[0][0]=='a' else 375
  b+=dm(x,y,rows,cell=95,size=33,color=color)
 for x,y,label,color in [(190,327,'0 · zero column',MUTED),(590,327,'ad',GREEN),(190,517,'−bc',BLUE),(590,517,'0 · zero column',MUTED)]:b+=text(x,y,label,27,color,'middle')
 b+=c(636,'det A = 0 + ad − bc + 0',35,GOLD)
 b+=c(712,'The negative sign comes from one row exchange.',24,MUTED)
 finish('02-two-by-two-splitting.svg','Four sparse determinants give ad minus bc',b,height=760)

def counts():
 b=heading('EXPAND ALL ROWS · MOST OF THE INITIAL PIECES HAVE ZERO DETERMINANT')
 for x,label in [(100,'1'),(300,'3'),(500,'9'),(700,'27')]:b+=text(x,190,label,43,GREEN,'middle')
 for x in [145,345,545]:b+=line(x,175,x+110,175,BLUE,2,arrow=True)
 b+=c(302,'Three choices per row, three rows: 3³ = 27.',29,BLUE)
 b+=c(410,'Repeated column choice ⇒ unused column.',30)
 b+=c(509,'Unused column ⇒ zero determinant.',31,GOLD)+rule(566)
 b+=c(645,'Only 3! = 6 permutation patterns remain.',32)
 b+=c(714,'General size: nⁿ pieces reduce to n! permitted patterns.',23,MUTED)
 finish('03-expansion-counts.svg','The raw multilinear expansion contains many zero terms',b,height=760)

def patterns():
 b=heading('PERMUTATION PATTERNS · ONE SELECTED ENTRY IN EVERY ROW AND COLUMN')
 for x,order,label,color in [(65,[1,2,3],'(1,2,3): positive',GREEN),(445,[1,3,2],'(1,3,2): negative',BLUE)]:
  for i,j in enumerate(order):b+=f'<rect x="{x+7+(j-1)*90}" y="{185+i*41}" width="90" height="41" fill="{color}" fill-opacity=".13"/>'
  b+=matrix(x,185,SYMBOLIC,cell=90,size=28,color=color)
  b+=text(x+140,406,label,26,color,'middle')
 b+=c(529,'Factor out the selected entries.',31)
 b+=c(621,'What remains is a permutation matrix.',30,GOLD)
 b+=c(710,'Its determinant supplies the permutation sign.',24,MUTED)
 b+=meta('selection-patterns',[[1,2,3],[1,3,2]])
 finish('04-permutation-patterns.svg','The column choices determine the sign of each product',b,height=760)

def sixterms():
 b=heading('THE THREE-BY-THREE FORMULA · SIX COLUMN PERMUTATIONS')
 for i,(order,sign) in enumerate(TERMS3):
  s=('+' if sign>0 else '−')+' '+' '.join('a'+str(r)+str(col) for r,col in enumerate(order,1))
  # Unicode subscripts retain the actual indexed product as selectable SVG text.
  s=s.translate(str.maketrans('123','₁₂₃'))
  b+=c(115+i*69,s,34,GREEN if sign>0 else BLUE)
 b+=rule(526)+c(601,'The size-three diagonal mnemonic stops here.',29,GOLD)
 b+=c(687,'A four-by-four counterdiagonal has positive sign.',26,MUTED)
 b+=meta('signed-permutations',TERMS3)
 finish('05-six-terms.svg','All six signed products in a three-by-three determinant',b)

def general():
 b=heading('THE BIG FORMULA · CHOOSE DISTINCT COLUMNS IN SUCCESSIVE ROWS')
 b+=c(123,'n · (n − 1) ··· 2 · 1 = n!',36)
 b+=f'<text x="400" y="234" text-anchor="middle" font-size="32" fill="{BLUE}">det A = ∑<tspan baseline-shift="sub" font-size="22">σ</tspan><tspan baseline-shift="baseline"> sgn(σ) ∏</tspan><tspan baseline-shift="sub" font-size="22">i</tspan><tspan baseline-shift="baseline"> a</tspan><tspan baseline-shift="sub" font-size="22">i,σ(i)</tspan></text>' 
 b+=c(336,'Every row appears once.',31)
 b+=c(426,'Every column appears once.',31,BLUE)
 b+=c(516,'For n ≥ 2: half + signs, half − signs.',30,GOLD)
 b+=rule(568)+c(646,'For I, only the diagonal product is nonzero.',28)
 b+=c(714,'A permitted pattern may still select a zero entry.',24,MUTED)
 finish('06-general-formula.svg','The permutation formula has n factorial terms',b,height=760)

def sparse():
 b=heading('FOUR-BY-FOUR ZERO-ONE EXAMPLE · ONLY TWO PRODUCTS ARE NONZERO')
 x,y=240,130
 for order,color in [([4,3,2,1],GREEN),([3,2,1,4],BLUE)]:
  for i,j in enumerate(order):b+=f'<rect x="{x+7+(j-1)*75}" y="{y+i*41}" width="75" height="41" fill="{color}" fill-opacity=".13"/>'
 b+=matrix(x,y,SPARSE,cell=75,size=33)
 b+=c(406,'(4,3,2,1) ⇒ +1',32)
 b+=c(491,'(3,2,1,4) ⇒ −1',32,BLUE)
 b+=c(586,'det A = 1 − 1 = 0',38,GOLD)
 b+=c(690,'The other 22 products contain a zero entry.',25,MUTED)
 b+=meta('nonzero-patterns',[[4,3,2,1],[3,2,1,4]])
 finish('07-sparse-example.svg','Two permutation products cancel in the sparse example',b)

def dependence():
 b=heading('SINGULARITY CHECK · THE SAME ZERO DETERMINANT HAS A ROW EXPLANATION')
 b+=c(119,'r₁ + r₃ = (1,1,1,1)',33)
 b+=c(215,'r₂ + r₄ = (1,1,1,1)',33,BLUE)
 b+=c(316,'r₁ − r₂ + r₃ − r₄ = 0',34,GOLD)+rule(370)
 b+=text(185,495,'Ax = 0',33,GREEN,'middle')+text(590,495,'Aᵀy = 0',33,BLUE,'middle')
 b+=c(580,'x = y = (1, −1, 1, −1)ᵀ',32)
 b+=c(665,'rank A = 3; the leading 3 × 3 minor is −1.',28,BLUE)
 b+=c(720,'Nullspace vectors and rank complete the lecture’s suggestion.',22,MUTED)
 finish('08-row-dependence.svg','An explicit row dependence and nullspace check',b,height=770)

def grouping():
 b=heading('COFACTORS · COLLECT THE PRODUCTS USING THE SAME FIRST-ROW ENTRY')
 b+=c(123,'a₁₁a₂₂a₃₃ − a₁₁a₂₃a₃₂',34)
 b+=c(224,'= a₁₁(a₂₂a₃₃ − a₂₃a₃₂)',34,BLUE)
 b+=c(320,'= a₁₁ C₁₁',37,GOLD)+rule(370)
 b+=text(155,492,'C₁₁ =',34,GREEN)+dm(335,430,[['a₂₂','a₂₃'],['a₃₂','a₃₃']],cell=125,size=33)
 b+=c(629,'Row 1 and column 1 have already been used.',28)
 b+=c(709,'The remaining choices form a determinant one size smaller.',23,MUTED)
 finish('09-grouping-cofactors.svg','Grouping the a11 terms produces the first cofactor',b,height=760)

def signed():
 b=heading('THE a₁₂ COFACTOR · THE SIGN IS PART OF THE COFACTOR')
 b+=text(105,233,'C₁₂ = −',35,BLUE)+dm(330,170,[['a₂₁','a₂₃'],['a₃₁','a₃₃']],cell=130,size=33,color=BLUE)
 b+=c(405,'a₁₂ C₁₂ = −a₁₂a₂₁a₃₃ + a₁₂a₂₃a₃₁',28)
 b+=c(515,'The (2,1,3) permutation has negative sign.',28,BLUE)
 b+=rule(570)+c(645,'Write +a₁₂C₁₂ in the expansion.',31,GOLD)
 b+=c(717,'Do not apply the checkerboard minus a second time.',24,MUTED)
 finish('10-signed-cofactor.svg','The cofactor includes the negative minor sign',b,height=760)

def checkerboard():
 b=heading('GENERAL COFACTOR · DELETE A ROW AND COLUMN, THEN INCLUDE THE SIGN')
 b+=c(116,'Cᵢⱼ = (−1)ⁱ⁺ʲ det Bᵢⱼ',35)
 b+=matrix(230,175,[['+','−','+'],['−','+','−'],['+','−','+']],cell=110,size=40)
 b+=c(433,'i + j even: +.  i + j odd: −.',30,BLUE)
 b+=c(532,'Minor: det Bᵢⱼ.  Cofactor: signed minor.',29,GOLD)
 b+=c(626,'Bᵢⱼ deletes row i and column j.',29)
 b+=c(714,'The minor itself may be negative, positive, or zero.',24,MUTED)
 b+=meta('checkerboard-signs',SIGNS)
 finish('11-cofactor-checkerboard.svg','Cofactors use the checkerboard multiplier',b,height=760)

def expansion():
 b=heading('EXPAND ONCE · CHOOSE ONE ROW OR ONE COLUMN')
 b+=c(120,'Fixed row i: det A = Σⱼ aᵢⱼ Cᵢⱼ',32)
 b+=c(223,'Fixed column j: det A = Σᵢ aᵢⱼ Cᵢⱼ',32,BLUE)+rule(280)
 b+=dm(140,340,[['a','b'],['c','d']],cell=80,size=35)
 b+=text(387,395,'=',35,MUTED)+text(590,395,'a·d + b·(−c)',33,GOLD,'middle')
 b+=c(551,'C₁₁ = d; C₁₂ = −c',34)
 b+=c(641,'Zero entries contribute zero: skip their cofactors.',27,BLUE)
 b+=c(714,'Choose a row or column with many zeros when possible.',24,MUTED)
 finish('12-cofactor-expansion.svg','The expansion formula works along any row or column',b,height=760)

def compare():
 b=heading('THREE FORMULAS · DIFFERENT WAYS TO ORGANIZE THE SAME ALGEBRA')
 for y,title,formula,col in [(120,'Pivots','det A = (−1)ˢ d₁d₂···dₙ',GREEN),(315,'Permutations','n! signed products, all written out',BLUE),(510,'Cofactors','Entries × determinants one size smaller',GOLD)]:
  b+=c(y,title,26,MUTED)+c(y+75,formula,31,col)
 b+=c(714,'Sparse structure can make cofactor expansion especially useful.',23,MUTED)
 finish('13-three-formulas.svg','Elimination, permutation expansion, and cofactors agree',b,height=760)

def tridiagonals():
 b=heading('TRIDIAGONAL FAMILY · ONES ON THE MAIN AND TWO NEIGHBORING DIAGONALS')
 b+=text(135,250,'A₄ =',35,GREEN)+matrix(270,150,tridiagonal(4),cell=65,size=33)
 b+=c(431,'Dₙ = det Aₙ',36,BLUE)
 b+=c(533,'D₁ = 1; D₂ = 0; D₃ = −1',34,GOLD)
 b+=c(628,'Aₙ is a matrix; Dₙ is its determinant.',28)
 b+=c(714,'Each larger size extends the same three-diagonal pattern.',24,MUTED)
 finish('14-tridiagonal-family.svg','The tridiagonal family begins with determinants 1, 0, -1',b,height=760)

def sparserow():
 b=heading('MAKE A SPARSE ROW · R₂ ← R₂ − R₃ PRESERVES THE DETERMINANT')
 b+=matrix(70,145,tridiagonal(3),cell=65,size=31)
 b+=line(315,215,400,215,GOLD,2,arrow=True)+matrix(445,145,[[1,1,0],[1,0,0],[0,1,1]],cell=65,size=31,color=BLUE)
 b+=c(410,'Expand along row 2: only a₂₁ = 1 remains.',29)
 b+=text(105,552,'D₃ = −',34,BLUE)+dm(295,490,[[1,0],[1,1]],cell=80,size=34,color=BLUE)+text(540,552,'= −1',36,GOLD)
 b+=c(704,'Minor = +1; cofactor C₂₁ = −1.',30)
 finish('15-sparse-row-expansion.svg','A determinant-preserving row replacement simplifies A3',b,height=760)

def recurrence():
 b=heading('FIRST-ROW EXPANSION · TWO NONZERO ENTRIES, TWO SMALLER DETERMINANTS')
 b+=c(115,'D₄ = det A₃ − det B₁₂',35)
 b+=text(110,279,'B₁₂ =',31,BLUE)+matrix(285,205,[[1,1,0],[0,1,1],[0,1,1]],cell=70,size=32,color=BLUE)
 b+=c(430,'Expand its first column: det B₁₂ = det A₂.',28,BLUE)
 b+=c(522,'D₄ = D₃ − D₂ = −1',35,GOLD)
 b+=c(621,'Dₙ = Dₙ₋₁ − Dₙ₋₂  (n ≥ 3)',35)
 b+=c(713,'Outer (1,2) sign: −. Inner local (1,1) sign: +.',25,MUTED)
 finish('16-tridiagonal-recurrence.svg','Nested cofactor expansion gives the tridiagonal recurrence',b,height=760)

def period():
 b=heading('PERIOD SIX · THE RECURRENCE RETURNS TO THE SAME INITIAL PAIR')
 values=[1,0,-1,-1,0,1,1,0,-1,-1,0,1]
 for i,value in enumerate(values):
  x=90+(i%6)*124;y=155+(i//6)*150
  b+=text(x,y,'D'+str(i+1),22,MUTED,'middle')+text(x,y+58,str(value).replace('-','−'),38,GREEN if i<6 else BLUE,'middle')
 b+=rule(420)+c(502,'Dₙ₊₃ = −Dₙ ⇒ Dₙ₊₆ = Dₙ',34,GOLD)
 b+=c(596,'D₆₁ = D₁ = 1',37)
 b+=c(704,'The recurrence gives the period; the short proof is added.',24,MUTED)
 b+=meta('determinant-sequence',values)
 finish('17-period-six.svg','The determinants of the tridiagonal family repeat every six sizes',b,height=760)

def main():
 for f in [opening,split,counts,patterns,sixterms,general,sparse,dependence,grouping,signed,checkerboard,expansion,compare,tridiagonals,sparserow,recurrence,period]:f()
 print(f'Redrew 17 Lecture 19 figures in {d.OUT}')

if __name__=='__main__':main()
