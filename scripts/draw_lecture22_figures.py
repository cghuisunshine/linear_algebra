#!/usr/bin/env python3
"""Draw Lecture 22's diagonalization, powers, and Fibonacci application."""
from pathlib import Path
from html import escape
import json
import draw_lecture1_figures as d
from build_lecture22_book import A,S,LAMBDA,SINV_NUM,DEFECTIVE,FIB,U0,F100

d.OUT=Path(__file__).resolve().parents[1]/'book/lecture-22/figures'
d.OUT.mkdir(parents=True,exist_ok=True)
text,matrix,line,dot,save=d.text,d.matrix,d.line,d.dot,d.save
GREEN,GOLD,BLUE,INK,MUTED=d.GREEN,d.GOLD,d.BLUE,d.INK,d.MUTED

def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b,height=760,desc=None):save(name,title,desc or title,b,height)

def columns():
 b=heading('EIGENVECTOR MATRIX · EACH COLUMN IS ONE VECTOR IN A BASIS')
 b+=c(116,'Axᵢ = λᵢxᵢ',38)
 for x,label,col in [(160,'x₁',GREEN),(355,'x₂',BLUE),(550,'xₙ',GOLD)]:
  b+=f'<rect x="{x}" y="185" width="95" height="190" rx="3" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-width="1.5"/>'
  b+=text(x+47,293,label,38,col,'middle')
 b+=text(475,292,'···',34,MUTED,'middle')
 b+=c(490,'S = [x₁ x₂ ··· xₙ]',37)
 b+=c(591,'n independent columns ⇒ S is invertible.',30,BLUE)
 b+=c(704,'The diagonalization requires a full eigenvector basis.',26,MUTED)
 finish('01-eigenvector-matrix.svg','Put a full basis of eigenvectors in the columns of S',b)

def column_product():
 b=heading('AS = SΛ · RIGHT MULTIPLICATION BY Λ SCALES COLUMNS')
 b+=c(118,'AS = [Ax₁ ··· Axₙ]',36)
 b+=c(215,'= [λ₁x₁ ··· λₙxₙ]',36,BLUE)
 b+=text(135,410,'S ×',34,GREEN)+matrix(310,330,[['λ₁',0,0],[0,'λ₂',0],[0,0,'λ₃']],cell=110,size=33,color=BLUE)
 b+=c(574,'The ith diagonal entry scales column i.',29,GOLD)
 b+=c(678,'Keep eigenvalue and eigenvector order matched.',28)
 b+=c(734,'The identity holds before independence is used.',24,MUTED)
 finish('02-as-equals-s-lambda.svg','Matrix multiplication collects all eigenpair equations at once',b)

def diagonalization():
 b=heading('DIAGONALIZATION · THE SAME IDENTITY IN TWO FORMS')
 b+=c(113,'S⁻¹AS = Λ',39)
 b+=c(210,'A = SΛS⁻¹',39,BLUE)+rule(264)
 b+=text(200,328,'S',30,GREEN,'middle')+matrix(125,365,S,cell=65,size=33)
 b+=text(590,328,'Λ',30,BLUE,'middle')+matrix(515,365,LAMBDA,cell=65,size=33,color=BLUE)
 b+=c(566,'S⁻¹ = ½ [1 1; −1 1]',32,GOLD)
 b+=c(652,'For the added example A = [3 1; 1 3].',28)
 b+=c(729,'S⁻¹ converts to eigenvector coordinates; S converts back.',24,MUTED)
 finish('03-diagonalization.svg','Changing to the eigenvector basis makes A diagonal',b)

def squaring():
 b=heading('SQUARE AN EIGENPAIR · EVERY ORIGINAL EIGENVECTOR STILL WORKS')
 b+=c(111,'A²x = A(λx) = λ²x',37)
 for x,title,rows,col in [(125,'D',[[1,0],[0,-1]],GREEN),(515,'D² = I',[[1,0],[0,1]],BLUE)]:
  b+=text(x+70,205,title,30,col,'middle')+matrix(x,245,rows,cell=65,size=32,color=col)
 b+=line(100,475,300,475,GREEN,2)+line(200,395,200,550,GREEN,2)
 b+=f'<rect x="495" y="405" width="190" height="145" fill="{BLUE}" fill-opacity=".06" stroke="{BLUE}"/>'
 for dx,dy in [(75,0),(0,-65),(-55,50)]:b+=line(590,485,590+dx,485+dy,BLUE,2.5,arrow=True)
 b+=text(200,605,'Two eigendirections',27,GREEN,'middle')+text(590,605,'Every direction',27,BLUE,'middle')
 b+=c(708,'Added qualification: powers can create extra eigendirections.',24,MUTED)
 b+=meta('squaring-example',dict(matrix=[[1,0],[0,-1]],square=[[1,0],[0,1]]))
 finish('04-squaring-eigenpairs.svg','Squaring retains eigenvectors but can enlarge eigenspaces',b)

def powers():
 b=heading('MATRIX POWERS · THE INNER S⁻¹S PAIRS CANCEL')
 b+=c(115,'A² = SΛ(S⁻¹S)ΛS⁻¹',35)
 b+=c(208,'= SΛ²S⁻¹',39,BLUE)
 b+=c(309,'Aᵏ = SΛᵏS⁻¹',41,GOLD)+rule(366)
 b+=text(135,499,'A² =',34,GREEN)+matrix(325,430,[[10,6],[6,10]],cell=90,size=35)
 b+=c(617,'Only the diagonal powers change.',32,BLUE)
 b+=c(711,'Added numerical check for A = [3 1; 1 3].',25,MUTED)
 finish('05-powers-of-a.svg','Diagonalization reduces matrix powers to scalar powers',b)

def decay():
 b=heading('DECAY OF POWERS · THE EIGENVALUES MUST LIE INSIDE THE UNIT CIRCLE')
 b+=c(111,'Aᵏ → 0 ⇔ all |λᵢ| < 1',35)
 b+=f'<circle cx="400" cy="345" r="145" fill="{GREEN}" fill-opacity=".05" stroke="{GREEN}" stroke-width="1.6"/>'
 b+=line(80,345,630,345,MUTED,1,arrow=True)+line(400,520,400,155,MUTED,1,arrow=True)
 for value,label,y,col in [(.5,'1/2',305,GREEN),(.25,'1/4',403,BLUE),(-2,'−2',403,GOLD)]:
  x=400+145*value;b+=dot(x,345,col,5)+text(x,y,label,27,col,'middle')
 b+=text(548,379,'1',22,MUTED)+text(645,354,'Re λ',23,MUTED)+text(415,175,'Im λ',23,MUTED)
 b+=c(593,'Absolute value includes negative and complex λ.',27)
 b+=c(671,'B = A/8 has eigenvalues 1/2 and 1/4.',28,BLUE)
 b+=c(734,'The lecture’s proof here assumes a full eigenvector basis.',23,MUTED)
 b+=meta('eigenvalue-disk',dict(origin=[400,345],radius=145,realValues=['1/2','1/4','-2']))
 finish('06-decay-condition.svg','Eigenvalue magnitudes determine whether the powers decay',b)

def distinct():
 b=heading('SUFFICIENT CONDITION · DISTINCT EIGENVALUES GIVE INDEPENDENT EIGENVECTORS')
 for x,label,col in [(160,'λ₁',GREEN),(400,'λ₂',BLUE),(640,'λₙ',GOLD)]:
  b+=text(x,166,label,41,col,'middle')+text(x,285,'x'+{'λ₁':'₁','λ₂':'₂','λₙ':'ₙ'}[label],39,col,'middle')
 b+=c(396,'All λᵢ distinct ⇒ all chosen xᵢ independent.',30)
 b+=c(504,'⇒ S invertible ⇒ A diagonalizable',34,BLUE)
 b+=rule(565)+c(647,'Sufficient, not necessary.',34,GOLD)
 b+=c(724,'Repeated eigenvalues require counting eigenspace dimensions.',24,MUTED)
 finish('07-distinct-eigenvalues.svg','Distinct eigenvalues guarantee a full eigenvector basis',b)

def identity_repeats():
 b=heading('REPEATED ROOTS CAN WORK · THE IDENTITY HAS EVERY DIRECTION AVAILABLE')
 b+=text(135,255,'I₃ =',35,GREEN)+matrix(300,180,[[1,0,0],[0,1,0],[0,0,1]],cell=90,size=35)
 b+=c(422,'Eigenvalues: 1, 1, 1',37)
 b+=c(526,'Three independent coordinate eigenvectors.',29,BLUE)
 b+=c(625,'S⁻¹IS = I for every invertible S.',32,GOLD)
 b+=c(724,'Every nonzero vector is an eigenvector of I.',26,MUTED)
 finish('08-identity-with-repeats.svg','Repeated eigenvalues do not prevent diagonalization',b)

def defective():
 b=heading('DEFECTIVE EXAMPLE · TWO REPEATED ROOTS, ONLY ONE EIGENVECTOR LINE')
 b+=text(200,110,'J',31,GREEN,'middle')+matrix(125,150,DEFECTIVE,cell=65,size=33)
 b+=text(590,110,'J−2I',31,BLUE,'middle')+matrix(515,150,[[0,1],[0,0]],cell=65,size=33,color=BLUE)
 b+=c(355,'E₂ = span{(1,0)ᵀ}',34)
 b+=text(120,498,'Repeating the column:',27,GOLD)+matrix(485,430,[[1,1],[0,0]],cell=65,size=32,color=GOLD)
 b+=c(608,'That S is singular: no S⁻¹.',34,BLUE)
 b+=c(705,'Algebraic multiplicity 2; geometric multiplicity 1.',27,MUTED)
 finish('09-defective-example.svg','A shortage of independent eigenvectors blocks diagonalization',b)

def evolution():
 b=heading('FIRST-ORDER DIFFERENCE SYSTEM · MULTIPLY ONCE AT EACH STEP')
 b+=c(121,'uₖ₊₁ = Auₖ',40)
 for x,label in [(95,'u₀'),(285,'u₁'),(475,'u₂'),(705,'uₖ')]:b+=text(x,330,label,37,GREEN,'middle')
 for x1,x2 in [(135,235),(325,425)]:
  b+=line(x1,316,x2,316,BLUE,2,arrow=True)+text((x1+x2)/2,280,'A',29,BLUE,'middle')
 b+=line(515,316,655,316,BLUE,2,'5 5',arrow=True)+text(590,280,'···',31,BLUE,'middle')
 b+=text(590,380,'repeat',23,MUTED,'middle')
 b+=c(506,'uₖ = Aᵏu₀',41,GOLD)
 b+=c(620,'u₁₀₀ = A¹⁰⁰u₀',37)
 b+=c(720,'The initial vector and the matrix determine the whole evolution.',24,MUTED)
 finish('10-difference-system.svg','A difference system evolves by repeated matrix multiplication',b)

def coordinates():
 b=heading('EVOLVE IN EIGENVECTOR COORDINATES · EXPAND, SCALE, RECONSTRUCT')
 b+=c(115,'u₀ = Σᵢ cᵢxᵢ = Sc',35)
 labels=[('u₀',90),('c',295),('Λᵏc',505),('uₖ',710)]
 for label,x in labels:b+=text(x,338,label,37,GREEN,'middle')
 for x1,x2,label in [(135,245,'S⁻¹'),(345,445,'Λᵏ'),(570,660,'S')]:
  b+=line(x1,325,x2,325,BLUE,2,arrow=True)+text((x1+x2)/2,277,label,29,BLUE,'middle')
 b+=c(495,'c = S⁻¹u₀',37,GOLD)
 b+=c(590,'uₖ = Σᵢ cᵢλᵢᵏxᵢ',38)
 b+=c(715,'Each initial coefficient follows its own eigenvalue power.',25,MUTED)
 finish('11-eigenvector-coordinates.svg','Initial eigenvector coordinates determine every later state',b)

def sequence():
 b=heading('FIBONACCI INITIAL VALUES · F₀ = 0, F₁ = 1')
 values=[0,1,1,2,3,5,8,13]
 for i,v in enumerate(values):
  x=75+93*i;b+=text(x,155,'F'+str(i),23,MUTED,'middle')+text(x,222,str(v),36,GREEN,'middle')
 b+=c(361,'Fₖ₊₂ = Fₖ₊₁ + Fₖ',38)
 b+=c(466,'5 + 8 = 13',39,BLUE)
 b+=rule(526)+c(610,'How fast do the numbers grow?',31,GOLD)
 b+=c(704,'What is F₁₀₀?',35)
 b+=meta('fibonacci-prefix',values)
 finish('12-fibonacci-sequence.svg','The Fibonacci rule asks for a sum of the two preceding values',b)

def state():
 b=heading('TWO-CONSECUTIVE-VALUE STATE · A SECOND-ORDER SCALAR RULE BECOMES FIRST ORDER')
 b+=matrix(55,170,[['Fₖ₊₂'],['Fₖ₊₁']],cell=150,size=31)
 b+=text(280,226,'=',35,MUTED)+matrix(340,170,FIB,cell=65,size=33,color=BLUE)
 b+=matrix(550,170,[['Fₖ₊₁'],['Fₖ']],cell=150,size=31)
 b+=c(390,'First row: add. Second row: carry forward.',29)
 b+=text(180,536,'u₀ =',34,GREEN)+matrix(330,470,U0,cell=85,size=35)
 b+=c(654,'uₖ = (Fₖ₊₁,Fₖ)ᵀ',36,BLUE)
 b+=c(729,'Fₖ is the second component, not the first.',25,MUTED)
 finish('13-fibonacci-state.svg','The Fibonacci state is advanced by [1,1;1,0]',b)

def fibonacci_roots():
 b=heading('FIBONACCI EIGENVALUES · THE SAME QUADRATIC AS THE SCALAR RECURRENCE')
 b+=c(113,'λ² − λ − 1 = 0',39)
 b+=matrix(235,180,[['1−λ',1],[1,'−λ']],cell=145,size=32)
 b+=c(402,'φ = (1+√5)/2',38)
 b+=c(502,'ψ = (1−√5)/2',38,BLUE)
 b+=c(609,'φ + ψ = 1; φψ = −1',34,GOLD)
 b+=c(724,'The roots are real and distinct, so diagonalization works.',25,MUTED)
 finish('14-fibonacci-eigenvalues.svg','The Fibonacci matrix has two distinct real eigenvalues',b)

def growth():
 b=heading('TWO EIGENVECTOR CONTRIBUTIONS · ONE GROWS, THE OTHER DECAYS')
 b+=c(113,'u₀ = c₁x₁ + c₂x₂',36)
 for x,title,formula,conclusion,col in [(205,'φ ≈ 1.618','c₁φᵏx₁','Growing if c₁ ≠ 0',GREEN),(590,'ψ ≈ −0.618','c₂ψᵏx₂','Alternates and decays',BLUE)]:
  b+=text(x,258,title,32,col,'middle')+text(x,380,formula,37,col,'middle')+text(x,503,conclusion,27,col,'middle')
 b+=rule(563)+c(640,'For Fibonacci, the growing coefficient is nonzero.',28,GOLD)
 b+=c(725,'The initial vector determines which directions contribute.',24,MUTED)
 finish('15-fibonacci-growth.svg','The large eigenvalue controls Fibonacci growth',b)

def fibonacci_vectors():
 b=heading('FIBONACCI EIGENVECTORS · USE λ² = λ + 1')
 b+=c(116,'A(λ,1)ᵀ = (λ+1,λ)ᵀ = λ(λ,1)ᵀ',30)
 for x,label,vec,col in [(200,'x₁', [['φ'],[1]],GREEN),(590,'x₂',[['ψ'],[1]],BLUE)]:
  b+=text(x,245,label,31,col,'middle')+matrix(x-43,290,vec,cell=75,size=35,color=col)
 b+=c(478,'S = [φ ψ; 1 1]',36)
 b+=c(578,'det S = φ−ψ = √5 ≠ 0',33,BLUE)
 b+=c(675,'x₁ᵀx₂ = φψ + 1 = 0',32,GOLD)
 b+=c(735,'These perpendicular columns have not been normalized.',23,MUTED)
 finish('16-fibonacci-eigenvectors.svg','The Fibonacci eigenvectors are [phi;1] and [psi;1]',b,height=780)

def completion():
 b=heading('EDITORIAL COMPLETION · SOLVE THE INITIAL COEFFICIENTS AND READ Fₖ')
 b+=c(115,'c₁+c₂ = 0; c₁(φ−ψ) = 1',33)
 b+=text(170,287,'c =',35,GREEN)+matrix(300,220,[['1/√5'],['−1/√5']],cell=165,size=35)
 b+=c(448,'Fₖ = (φᵏ − ψᵏ)/√5',40,BLUE)
 b+=c(548,'F₁₀₀ =',33,GOLD)
 b+=c(619,str(F100),34,GOLD)
 b+=c(718,'The recording sets up c₁ and c₂; this finishes the arithmetic.',23,MUTED)
 b+=meta('fibonacci-completion',dict(F100=str(F100),coefficients=['1/sqrt5','-1/sqrt5'],initial=[1,0]))
 finish('17-fibonacci-completion.svg','The initial values give an exact formula and the hundredth Fibonacci number',b)

def main():
 for f in [columns,column_product,diagonalization,squaring,powers,decay,distinct,identity_repeats,defective,evolution,coordinates,sequence,state,fibonacci_roots,growth,fibonacci_vectors,completion]:f()
 print(f'Redrew 17 Lecture 22 figures in {d.OUT}')

if __name__=='__main__':main()
