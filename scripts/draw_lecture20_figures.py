#!/usr/bin/env python3
"""Draw Lecture 20's cofactor formulas and coordinate geometry as editable SVG."""
from pathlib import Path
from html import escape
from itertools import product
import json
import draw_lecture1_figures as d
from build_lecture20_book import A,COFACTORS,ADJUGATE,RHS,B1,B2,BOX,U,V,TRIANGLE,AUGMENTED

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-20/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=760,desc=None):save(name,title,desc or title,b,height)
def polygon(points,color,opacity=.09):
 return '<polygon points="'+' '.join(f'{x},{y}' for x,y in points)+f'" fill="{color}" fill-opacity="{opacity}" stroke="{color}" stroke-width="1.5"/>'
def dm(x,y,rows,cell=65,size=32,color=GREEN):
 width=len(rows[0])*cell+14;height=len(rows)*41+6
 b=line(x,y,x,y+height,color,1.8)+line(x+width,y,x+width,y+height,color,1.8)
 for i,row in enumerate(rows):
  for j,v in enumerate(row):b+=text(x+7+cell*(j+.5),y+32+i*41,str(v),size,color,'middle')
 return b

def wire_box(origin,edges,labels=None):
 point=lambda bits:tuple(origin[k]+sum(bits[i]*edges[i][k] for i in range(3)) for k in range(2))
 b=polygon([point((0,0,0)),point((1,0,0)),point((1,1,0)),point((0,1,0))],GREEN,.04)
 for bits in product([0,1],repeat=3):
  for i in range(3):
   if bits[i]:continue
   other=list(bits);other[i]=1;b+=line(*point(bits),*point(other),MUTED,1.4)
 for i,color in enumerate([GREEN,BLUE,GOLD]):
  bits=[0,0,0];bits[i]=1;b+=line(*origin,*point(bits),color,3,arrow=True)
 b+=dot(*origin,INK,4)
 return b

def inverse_formula():
 b=heading('TWO-BY-TWO INVERSE · COFACTORS APPEAR IN TRANSPOSED POSITIONS')
 b+=c(118,'A = [a b; c d]',34)
 b+=text(105,276,'A⁻¹ =',35,GREEN)+text(285,276,'1/(ad − bc)',31,GREEN)+matrix(510,210,[['d','−b'],['−c','a']],cell=95,size=34)
 b+=c(430,'d = C₁₁; −b = C₂₁',33,BLUE)
 b+=c(527,'−c = C₁₂; a = C₂₂',33,GOLD)
 b+=rule(590)+c(672,'The denominator must be nonzero.',29)
 b+=c(726,'The (i,j) inverse entry uses the (j,i) cofactor.',24,MUTED)
 finish('01-two-by-two-inverse.svg','Recognize the cofactor transpose in the two-by-two inverse',b)

def transpose():
 b=heading('THE GENERAL INVERSE · TRANSPOSE THE COFACTOR MATRIX BEFORE DIVIDING')
 b+=text(200,116,'C',32,GREEN,'middle')+matrix(90,165,[['d','−c'],['−b','a']],cell=100,size=34)
 b+=text(605,116,'Cᵀ = adj A',32,BLUE,'middle')+matrix(495,165,[['d','−b'],['−c','a']],cell=100,size=34,color=BLUE)
 b+=line(345,209,450,209,GOLD,2,arrow=True)
 b+=c(418,'A⁻¹ = Cᵀ/det A',39)
 b+=c(527,'(A⁻¹)ᵢⱼ = Cⱼᵢ/det A',35,BLUE)
 b+=rule(589)+c(674,'C contains signed minors in their original positions.',27,GOLD)
 b+=c(731,'The adjugate is Cᵀ, not C.',25,MUTED)
 finish('02-cofactor-transpose.svg','The inverse uses the adjugate, or transposed cofactor matrix',b)

def degrees():
 b=heading('ALGEBRA OF THE INVERSE · ONE FEWER FACTOR IN THE NUMERATOR')
 b+=matrix(240,115,[['a','b','c'],['d','e','f'],['g','h','i']],cell=100,size=34)
 b+=c(354,'C₁₁ = ei − fh',36)
 b+=c(455,'(A⁻¹)₁₁ = (ei − fh)/det A',34,BLUE)
 b+=c(554,'Degree n − 1 over degree n.',32,GOLD)
 b+=c(645,'Scaling A by t scales A⁻¹ by 1/t.',30)
 b+=c(728,'For invertible A and t ≠ 0; scaling consequence added.',24,MUTED)
 finish('03-degrees-and-cofactors.svg','Cofactors and determinants have different degrees',b)

def diagonal():
 b=heading('PROVE ACᵀ = (det A)I · MATCH EACH ROW WITH ITS OWN COFACTORS')
 b+=c(125,'(ACᵀ)ᵢᵢ = Σₖ aᵢₖ Cᵢₖ = det A',33)
 b+=text(105,333,'ACᵀ =',34,GREEN)+matrix(330,255,[['D','0','0'],['0','D','0'],['0','0','D']],cell=100,size=34)
 b+=c(501,'D = det A',35,BLUE)
 b+=c(603,'The diagonal entries are cofactor expansions.',29,GOLD)
 b+=c(714,'The next step proves every off-diagonal entry is zero.',24,MUTED)
 finish('04-diagonal-identity.svg','Diagonal products recover the determinant',b)

def off_diagonal():
 b=heading('OFF-DIAGONAL ENTRIES · REPLACE ROW j BY ROW i, WITH i ≠ j')
 b+=c(119,'Σₖ aᵢₖ Cⱼₖ = det(repeated-row matrix)',29)
 b+=c(218,'= 0',42,BLUE)+rule(277)
 b+=dm(110,345,[['a','b'],['a','b']],cell=100,size=35)
 b+=text(390,400,'=',35,MUTED)+text(580,400,'a(−b) + ba = 0',31,GOLD,'middle')
 b+=c(562,'Deleting row j removes the changed entries.',28)
 b+=c(649,'The cofactors in that row stay the same.',29,BLUE)
 b+=c(728,'This pins down the lecture’s repeated-row proof.',24,MUTED)
 finish('05-off-diagonal-identity.svg','Mixed rows and cofactors give zero by repeated-row expansion',b)

def perturbation():
 b=heading('CHANGE ONE ENTRY · AN ADDED NUMERICAL FAMILY')
 b+=text(125,228,'A(t) =',34,GREEN)+matrix(330,160,[['2+t',1],[3,4]],cell=135,size=34)
 b+=c(365,'det A(t) = 5 + 4t',36)
 b+=text(65,500,'A(t)⁻¹ =',32,BLUE)+text(260,500,'1/(5+4t)',30,BLUE)+matrix(490,435,[[4,-1],[-3,'2+t']],cell=115,size=31,color=BLUE)
 b+=c(637,'t = 0: denominator 5. t = 1: denominator 9.',28,GOLD)
 b+=c(718,'At t = −5/4, A(t) is singular.',28,MUTED)
 finish('06-entry-perturbation.svg','A one-entry perturbation changes multiple inverse entries',b)

def solution():
 b=heading('Ax = b · AN ADDED WORKED EXAMPLE')
 b+=text(150,105,'A',30,GREEN,'middle')+matrix(75,145,A,cell=65,size=33)
 b+=text(430,105,'b',30,BLUE,'middle')+matrix(390,145,RHS,cell=65,size=33,color=BLUE)
 b+=text(650,190,'det A = 5',30,GOLD,'middle')
 b+=c(350,'Cᵀ = [4 −1; −3 2]',34)
 b+=text(90,488,'Cᵀb =',33,GREEN)+matrix(295,425,[[2],[1]],cell=70,size=34)
 b+=text(460,488,'x =',33,BLUE)+matrix(555,425,[['2/5'],['1/5']],cell=90,size=34,color=BLUE)
 b+=c(645,'2(2/5) + 1/5 = 1',31)
 b+=c(720,'3(2/5) + 4(1/5) = 2',31,BLUE)
 finish('07-solution-vector.svg','The inverse formula solves a concrete two-by-two system',b)

def cramer():
 b=heading('CRAMER’S RULE · REPLACE A COLUMN, THEN TAKE A DETERMINANT RATIO')
 for x,title,rows,color in [(125,'B₁',B1,GREEN),(520,'B₂',B2,BLUE)]:
  b+=text(x+70,118,title,32,color,'middle')+matrix(x,165,rows,cell=65,size=34,color=color)
 b+=text(200,342,'det B₁ = 2',31,GREEN,'middle')+text(590,342,'det B₂ = 1',31,BLUE,'middle')
 b+=c(451,'xⱼ = det Bⱼ/det A',38,GOLD)
 b+=c(549,'x₁ = 2/5; x₂ = 1/5',35)
 b+=rule(607)+c(679,'Column j is replaced by b; all other columns stay fixed.',26,BLUE)
 b+=c(732,'Numerical matrices illustrate the lecture’s symbolic formula.',23,MUTED)
 finish('08-cramers-rule.svg','Replacing the jth column gives the numerator for xj',b)

def computation():
 b=heading('FORMULAS AND COMPUTATION · THE ALGEBRA CAN BE USEFUL WITHOUT BEING EFFICIENT')
 b+=c(127,'xⱼ = det Bⱼ/det A',38)
 b+=c(234,'Explicit dependence on the matrix entries.',29,BLUE)
 b+=rule(291)+c(391,'Separate evaluation: n + 1 determinants.',32,GOLD)
 b+=c(491,'Elimination solves Ax = b directly.',34)
 b+=c(596,'The formula and the algorithm serve different purposes.',27,BLUE)
 b+=c(712,'The lecture recommends elimination for numerical work.',25,MUTED)
 finish('09-formula-and-computation.svg','Cramer’s rule is an algebraic expression for the solution',b)

def row_box():
 b=heading('ROW-EDGE BOX · THE THREE ROW VECTORS START FROM A COMMON ORIGIN')
 b+=c(110,'V = |det A|',40)
 # Parallel projection p(x,y,z)=(90x+35y, -40y-70z), with added row coordinates.
 edges=[(180,0),(160,-80),(35,-250)];origin=(145,560)
 b+=wire_box(origin,edges)
 b+=text(335,594,'r₁',30,GREEN)+text(312,469,'r₂',30,BLUE)+text(152,295,'r₃',30,GOLD)
 b+=c(647,'r₁=(2,0,0); r₂=(1,2,0); r₃=(0,1,3)',25)
 b+=c(711,'Added coordinates: det A = V = 12.',29,BLUE)
 b+=meta('box-geometry',dict(rows=BOX,origin=origin,projectedEdges=edges,projection=[[90,35,0],[0,-40,-70]],volume=12))
 finish('10-row-edge-box.svg','The three row vectors determine a skew parallelepiped',b,desc='The row vectors (2,0,0), (1,2,0), and (0,1,3) determine the added skew box. All twelve edges use one parallel projection. Its determinant and ordinary volume are both twelve; displayed angles are schematic.')

def unitcube():
 b=heading('FIRST CHECK · THE IDENTITY MATRIX GIVES THE UNIT CUBE')
 b+=c(118,'A = I₃',38)
 b+=wire_box((285,535),[(170,0),(85,-70),(0,-180)])
 b+=text(452,573,'e₁',29,GREEN)+text(361,448,'e₂',29,BLUE)+text(248,345,'e₃',29,GOLD)
 b+=c(654,'V = 1 = det I₃',38)
 b+=c(722,'Three perpendicular edges, each of length one.',25,MUTED)
 finish('11-unit-cube.svg','The determinant normalization agrees with unit-cube volume',b)

def orthogonal():
 b=heading('ORTHOGONAL Q · PERPENDICULAR UNIT EDGES GIVE UNIT VOLUME')
 b+=c(118,'QᵀQ = I',38)
 b+=c(222,'det(Qᵀ) det Q = (det Q)² = 1',32,BLUE)
 for x,label,color in [(115,'det Q = +1',GREEN),(470,'det Q = −1',BLUE)]:
  edges=[(105,0),(48,-38),(0,-112)]
  if color==BLUE:edges[0],edges[1]=edges[1],edges[0]
  b+=wire_box((x,490),edges)
  b+=text(x+78,575,label,30,color,'middle')
 b+=c(660,'Both cubes have ordinary volume 1.',31,GOLD)
 b+=c(724,'An exchange reverses orientation while preserving volume.',24,MUTED)
 b+=meta('orthogonal-examples',[[[1,0,0],[0,1,0],[0,0,1]],[[0,1,0],[1,0,0],[0,0,1]]])
 finish('12-orthogonal-volume.svg','Orthogonal matrices have determinant plus or minus one',b)

def stretch():
 b=heading('STRETCH ONE EDGE · ONE ROW FACTOR SCALES THE DETERMINANT ONCE')
 b+=c(118,'Double one edge; keep the other two fixed.',30)
 b+=wire_box((105,450),[(70,0),(35,-25),(0,-90)])+wire_box((455,450),[(140,0),(35,-25),(0,-90)])
 b+=text(160,535,'V = 1',33,GREEN,'middle')+text(550,535,'V = 2',33,BLUE,'middle')
 b+=c(638,'Signed factor t; ordinary-volume factor |t|.',29,GOLD)
 b+=c(721,'A negative scale also reverses the edge direction.',25,MUTED)
 b+=meta('edge-scales',[1,2])
 finish('13-edge-scaling.svg','Doubling just one edge doubles the box volume',b)

def signed_linearity():
 b=heading('SIGNED ADDITIVITY · KEEP THE SECOND EDGE v = (0,2) FIXED')
 b+=c(115,'u = (2,1); u′ = (−1,1); u + u′ = (1,2)',28)
 for x,u,label,color in [(80,(2,1),'D = 4',GREEN),(400,(-1,1),'D = −2',BLUE),(650,(1,2),'D = 2',GOLD)]:
  p=lambda a,b:(x+50*a,410-50*b)
  b+=polygon([p(0,0),p(*u),p(u[0],u[1]+2),p(0,2)],color)
  b+=line(*p(0,0),*p(*u),color,2.5,arrow=True)+line(*p(0,0),*p(0,2),MUTED,2,arrow=True)
  b+=dot(*p(0,0),INK,3)+text(x+25,482,label,29,color,'middle')
 b+=c(583,'2 = 4 + (−2)',36)
 b+=c(666,'Unsigned areas: 2 ≠ 4 + 2.',32,BLUE)
 b+=c(731,'Added example clarifies the unfinished geometric linearity proof.',22,MUTED)
 b+=meta('signed-area-example',dict(v=[0,2],u=[2,1],uPrime=[-1,1],sum=[1,2],determinants=[4,-2,2]))
 finish('14-signed-linearity.svg','Signed area is linear in one edge; unsigned area is not',b)

def plane_diagram(triangle=False):
 # Equal scale on both coordinate directions. All vertices follow the supplied vectors.
 p=lambda x,y:(160+100*x,555-100*y)
 b=line(*p(-.3,0),*p(4.8,0),MUTED,1,arrow=True)+line(*p(0,-.25),*p(0,3.8),MUTED,1,arrow=True)
 b+=polygon([p(0,0),p(*U),p(U[0]+V[0],U[1]+V[1]),p(*V)],MUTED,.04)
 if triangle:b+=polygon([p(0,0),p(*U),p(*V)],GOLD,.12)
 else:b+=polygon([p(0,0),p(*U),p(U[0]+V[0],U[1]+V[1]),p(*V)],GREEN,.09)
 b+=line(*p(0,0),*p(*U),GREEN,3,arrow=True)+line(*p(0,0),*p(*V),BLUE,3,arrow=True)
 b+=text(135,587,'(0,0)',23,MUTED,'end')
 b+=text(475,478,'u=(3,1)',26,GREEN)+text(238,334,'v=(1,2)',26,BLUE,'end')
 if not triangle:b+=text(574,233,'u+v=(4,3)',24,GREEN)
 b+=meta('plane-geometry',dict(u=U,v=V,origin=[160,555],scale=100,triangle=triangle,vertices=[[0,0],U,V]))
 return b

def parallelogram():
 b=heading('PARALLELOGRAM AREA · USE COORDINATES DIRECTLY')+c(112,'Area = |ad − bc|',38)
 b+=plane_diagram()
 b+=c(660,'Added example: |3·2 − 1·1| = 5.',32,GOLD)
 b+=c(727,'The fourth vertex is the sum of the two edge vectors.',24,MUTED)
 finish('15-parallelogram-area.svg','Coordinates give the area of the parallelogram directly',b)

def origin_triangle():
 b=heading('TRIANGLE AT THE ORIGIN · HALF THE SAME PARALLELOGRAM')+c(111,'Area = ½ |ad − bc|',38)
 b+=plane_diagram(True)
 b+=c(660,'Added example: Area = 5/2.',35,GOLD)
 b+=c(727,'The diagonal from u to v divides the parallelogram in half.',24,MUTED)
 finish('16-origin-triangle.svg','The origin triangle has half the parallelogram area',b)

def translated_triangle():
 b=heading('ARBITRARY TRIANGLE · SUBTRACT ONE VERTEX TO FORM THE TWO EDGES')
 p=lambda x,y:(90+85*x,460-85*y)
 pts=[p(*a) for a in TRIANGLE]
 b+=polygon(pts,GREEN,.10)
 b+=line(*pts[0],*pts[1],GREEN,3,arrow=True)+line(*pts[0],*pts[2],BLUE,3,arrow=True)
 for (x,y),label,dx,dy,color in zip(pts,['p₁=(2,1)','p₂=(5,2)','p₃=(3,3)'],[-15,20,-20],[32,6,-20],[GREEN,GREEN,BLUE]):
  b+=dot(x,y,color,4)+text(x+dx,y+dy,label,26,color,'end' if dx<0 else 'start')
 b+=c(493,'p₂−p₁=(3,1); p₃−p₁=(1,2)',29)
 b+=text(105,613,'M =',33,GREEN)+matrix(220,545,AUGMENTED,cell=65,size=30)
 b+=text(590,601,'det M = 5',30,BLUE,'middle')+text(590,663,'Area = 5/2',32,GOLD,'middle')
 b+=c(733,'Added coordinates; the determinant formula follows the board.',23,MUTED)
 b+=meta('triangle-geometry',dict(vertices=TRIANGLE,augmented=AUGMENTED,projection=[[85,0],[0,-85]],origin=[90,460],area='5/2'))
 finish('17-translated-triangle.svg','Translation reduces the arbitrary triangle to two edge differences',b,height=780)

def main():
 for f in [inverse_formula,transpose,degrees,diagonal,off_diagonal,perturbation,solution,cramer,computation,row_box,unitcube,orthogonal,stretch,signed_linearity,parallelogram,origin_triangle,translated_triangle]:f()
 print(f'Redrew 17 Lecture 20 figures in {d.OUT}')

if __name__=='__main__':main()
