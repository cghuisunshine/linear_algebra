#!/usr/bin/env python3
"""Draw Lecture 27 figures; Matplotlib renders the four scientific plots."""
from pathlib import Path
from html import escape
import json
import xml.etree.ElementTree as ET
import draw_lecture1_figures as base
from draw_lecture26_figures import text,matrix,line,dot,GREEN,GOLD,BLUE,INK,MUTED
from build_lecture27_book import A7,A18,A20,T

OUT=Path(__file__).resolve().parents[1]/'book/lecture-27/figures'
OUT.mkdir(parents=True,exist_ok=True);base.OUT=OUT
def heading(s):return text(35,40,s,13,MUTED,cls='small')
def c(y,s,size=30,color=GREEN):return text(400,y,s,size,color,'middle')
def rule(y):return line(35,y,765,y,MUTED,.7)
def meta(id,data):return '<metadata id="'+id+'">'+escape(json.dumps(data))+'</metadata>'
def finish(name,title,b):base.save(name,title,title,b,760)

def tests():
 b=heading('REAL SYMMETRIC A · FOUR EQUIVALENT VIEWS OF POSITIVITY')
 for y,num,title,formula in [(130,'1','Eigenvalues','All λᵢ > 0'),(280,'2','Leading principal minors','All Δₖ > 0'),(430,'3','Elimination pivots','All dₖ > 0'),(580,'4','Quadratic form','xᵀAx > 0 for every x ≠ 0')]:
  b+=text(65,y,num,35,GOLD)+text(135,y,title,30,GREEN)+text(135,y+48,formula,28,BLUE)
 b+=c(732,'Strict positivity excludes a nonzero flat direction.',25,MUTED)
 finish('01-four-tests.svg','Four tests recognize the same positive definite symmetric matrix',b)

def threshold():
 b=heading('ONE ENTRY CONTROLS THE CLASSIFICATION · A(c) = [2 6; 6 c]')
 b+=text(125,180,'A(c) =',34,GREEN)+matrix(320,113,[[2,6],[6,'c']],cell=95,size=36)
 b+=c(329,'det A(c) = 2c−36',39,BLUE)
 b+=c(430,'d₂ = c−18',40,GOLD)+rule(480)
 for x,t,sub,col in [(150,'c < 18','Indefinite',BLUE),(400,'c = 18','Semidefinite',GOLD),(650,'c > 18','Positive definite',GREEN)]:
  b+=text(x,565,t,31,col,'middle')+text(x,626,sub,25,col,'middle')
 b+=c(732,'The lecture’s first trial c=19 is strictly above the threshold.',24,MUTED)
 finish('02-threshold-eighteen.svg','The determinant and second pivot change sign at eighteen',b)

def borderline():
 b=heading('POSITIVE SEMIDEFINITE · NONNEGATIVE WITH A FLAT DIRECTION')
 b+=text(125,185,'A(18) =',31,GREEN)+matrix(330,117,A18,cell=95,size=36)
 b+=c(333,'Eigenvalues: 0 and 20',36,BLUE)
 b+=c(440,'q(x,y) = 2(x+3y)²',36,GOLD)+rule(494)
 b+=c(590,'v = (−3,1)ᵀ; A(18)v = 0',33)
 b+=c(681,'Zero along the entire line x = −3y.',29)
 b+=c(735,'One nonzero pivot; rank one; no strict minimum.',24,MUTED)
 finish('03-semidefinite-border.svg','A zero eigenvalue leaves a line of minimizers',b)

def expansion():
 b=heading('QUADRATIC FORM · THE CROSS TERM APPEARS TWICE')
 b+=c(126,'v = (x,y)ᵀ; A = [a b; b c]',34)
 b+=c(253,'Av = (ax+by, bx+cy)ᵀ',35,BLUE)
 b+=c(390,'vᵀAv = x(ax+by)+y(bx+cy)',31)
 b+=rule(449)+c(542,'= ax² + 2bxy + cy²',40,GOLD)
 b+=c(657,'For A(18): 2x²+12xy+18y²',33)
 b+=c(734,'Each symmetric off-diagonal entry supplies one bxy.',25,MUTED)
 finish('04-quadratic-expansion.svg','The two off-diagonal entries combine into twice b x y',b)

def negative():
 b=heading('INDEFINITE · ONE NEGATIVE WITNESS DISPROVES THE ALL-VECTORS TEST')
 b+=text(125,183,'A(7) =',33,GREEN)+matrix(330,116,A7,cell=95,size=36)
 b+=c(326,'det A(7)=−22; pivots 2 and −11',32,BLUE)
 b+=c(435,'q(1,−1) = 2−12+7 = −3',36,GOLD)
 b+=c(540,'q(1,0) = 2 > 0',36,GREEN)+rule(592)
 b+=c(676,'Added eigenvalues: 11 and −2',32)
 b+=c(734,'The quadratic takes both positive and negative values.',24,MUTED)
 finish('05-negative-direction.svg','The vector one minus one finds a descending direction',b)

def positive_tests():
 b=heading('POSITIVE DEFINITE · SUM AND PRODUCT CHECK THE TWO REAL ROOTS')
 b+=text(125,185,'A(20) =',31,GREEN)+matrix(330,117,A20,cell=95,size=36)
 for y,s,col in [(322,'Leading minors: 2, 4',GREEN),(421,'Pivots: 2, 2',BLUE),(520,'Eigenvalue sum: 22; product: 4',GOLD)]:b+=c(y,s,34,col)
 b+=rule(574)+c(659,'Added roots: 11 ± 3√13',36)
 b+=c(734,'Pivots and eigenvalues share signs, not numerical values.',24,MUTED)
 finish('07-positive-tests.svg','The c equals twenty example passes all positivity tests',b)

def calculus():
 b=heading('SECOND-DERIVATIVE TEST · AT AN INTERIOR STATIONARY POINT')
 b+=c(126,'One variable',33,MUTED)
 b+=c(220,'f′(t₀)=0; f″(t₀)>0',36,GREEN)
 b+=line(400,267,400,330,BLUE,2,arrow=True)
 b+=c(393,'Several variables',33,MUTED)
 b+=c(487,'∇f(v₀)=0; H(v₀) positive definite',31,GREEN)
 b+=c(587,'⇒ strict local minimum',37,GOLD)
 b+=rule(635)+c(695,'Sufficient, not necessary: x⁴+y⁴ has H(0)=0.',27,BLUE)
 b+=c(739,'Assume f is twice continuously differentiable nearby.',23,MUTED)
 finish('09-calculus-translation.svg','Positive definite Hessians provide a sufficient local minimum test',b)

def squares():
 b=heading('COMPLETE THE SQUARE · THE SAME IDENTITY HANDLES ALL THREE CASES')
 b+=c(125,'q_c(x,y)=2(x+3y)²+(c−18)y²',31)
 for y,label,formula,col in [(289,'c=20','2(x+3y)² + 2y²',GREEN),(438,'c=18','2(x+3y)²',GOLD),(587,'c=7','2(x+3y)² − 11y²',BLUE)]:
  b+=text(75,y,label,31,col)+text(265,y,formula,33,col)
 b+=c(730,'At c=20, both squares vanish together only at the origin.',24,MUTED)
 finish('10-completing-the-square.svg','The remaining square coefficient determines bowl valley or saddle',b)

def elimination():
 b=heading('ELIMINATION IS SQUARE COMPLETION · A = LDLᵀ')
 b+=c(124,'A(20)=[2 6;6 20]; multiplier=3',33)
 b+=text(65,274,'L =',30,GREEN)+matrix(150,210,[[1,0],[3,1]],cell=75,size=32)
 b+=text(427,274,'D =',30,BLUE)+matrix(515,210,[[2,0],[0,2]],cell=75,size=32,color=BLUE)
 b+=c(421,'Lᵀv = (x+3y,y)ᵀ',36,GOLD)
 b+=c(535,'vᵀAv = 2(x+3y)²+2y²',35)
 b+=c(636,'Pivots outside; multiplier inside.',31,BLUE)
 b+=c(734,'Lᵀ changes coordinates by a shear, not a rotation.',24,MUTED)
 finish('12-elimination-and-squares.svg','The elimination multiplier enters the square and the pivots weight it',b)

def hessian():
 b=heading('HESSIAN · CONTROL THE MIXED DERIVATIVE AS WELL')
 b+=text(140,190,'H =',35,GREEN)+matrix(300,126,[['fₓₓ','fₓᵧ'],['fᵧₓ','fᵧᵧ']],cell=120,size=34)
 b+=c(330,'C² ⇒ fₓᵧ = fᵧₓ',34,BLUE)
 b+=c(438,'fₓₓ>0; fₓₓfᵧᵧ−fₓᵧ²>0',33,GOLD)+rule(494)
 b+=c(586,'q(v)=vᵀAv ⇒ H=2A',35)
 b+=c(678,'Saddle: det H=−88; bowl: det H=16',30)
 b+=c(734,'Evaluate at a stationary point; singular H is inconclusive.',23,MUTED)
 finish('13-hessian-test.svg','The mixed derivative can defeat positive pure second derivatives',b)

def tridiagonal():
 b=heading('THREE-BY-THREE EXAMPLE · LEADING MINORS AND PIVOTS')
 b+=text(125,216,'T =',36,GREEN)+matrix(280,145,T,cell=95,size=35)
 b+=c(396,'Δ₁=2; Δ₂=3; Δ₃=4',37,BLUE)
 b+=c(505,'d₁=2; d₂=3/2; d₃=4/3',35,GOLD)
 b+=rule(564)+c(650,'dₖ = Δₖ/Δₖ₋₁',39)
 b+=c(734,'All positive: T is positive definite.',26,MUTED)
 finish('14-tridiagonal-tests.svg','Positive leading determinants give positive pivot ratios',b)

def eigenpairs():
 b=heading('TRIDIAGONAL EIGENPAIRS · DIRECTIONS ADDED TO VERIFY THE ROOTS')
 for y,lam,vec,col in [(165,'2−√2','(1,√2,1)ᵀ',GREEN),(325,'2','(1,0,−1)ᵀ',BLUE),(485,'2+√2','(1,−√2,1)ᵀ',GOLD)]:
  b+=text(175,y,lam,36,col,'middle')+text(530,y,vec,34,col,'middle')
 b+=text(175,93,'Eigenvalue',23,MUTED,'middle')+text(530,93,'Eigenvector',23,MUTED,'middle')
 b+=rule(562)+c(642,'Sum=6; product=4; Tvᵢ=λᵢvᵢ',32)
 b+=c(734,'Divide the three vectors by 2, √2, and 2 to normalize.',24,MUTED)
 b+=meta('tridiagonal-eigenvectors',dict(vectors=[['1','√2','1'],['1','0','−1'],['1','−√2','1']],eigenvalues=['2−√2','2','2+√2']))
 finish('15-tridiagonal-eigenpairs.svg','Exact eigenvectors confirm three positive eigenvalues',b)

def three_squares():
 b=heading('THREE-VARIABLE QUADRATIC · EACH PIVOT WEIGHTS A SQUARE')
 b+=c(128,'q(v)=2x₁²+2x₂²+2x₃²−2x₁x₂−2x₂x₃',29)
 b+=c(263,'= 2(x₁−x₂/2)²',39,GREEN)
 b+=c(376,'+ (3/2)(x₂−2x₃/3)²',36,BLUE)
 b+=c(489,'+ (4/3)x₃²',39,GOLD)+rule(550)
 b+=c(640,'All three square coordinates zero ⇒ v=0.',28)
 b+=c(734,'The level set q(v)=1 is a three-dimensional ellipsoid.',24,MUTED)
 finish('16-three-variable-squares.svg','Three positive pivots prove the quadratic is a strict bowl',b)

def plotting():
 import os
 os.environ.setdefault('MPLCONFIGDIR','/private/tmp/strang-mpl-cache')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 import numpy as np
 plt.rcParams.update({'font.family':'DejaVu Serif','font.size':11,'text.color':INK,'axes.labelcolor':INK,'axes.edgecolor':MUTED,'xtick.color':MUTED,'ytick.color':MUTED,'svg.fonttype':'path','svg.hashsalt':'lecture-27','figure.facecolor':'#fffef9','axes.facecolor':'#fffef9'})
 return plt,np

def save_plot(fig,name,title,desc,data):
 path=OUT/name
 fig.savefig(path,format='svg',facecolor='#fffef9',metadata={'Date':None,'Creator':'Lecture 27 illustrated reading edition'})
 ns='http://www.w3.org/2000/svg';ET.register_namespace('',ns);ET.register_namespace('xlink','http://www.w3.org/1999/xlink')
 root=ET.parse(path).getroot();root.set('role','img');root.set('aria-labelledby','title desc')
 ET.SubElement(root,f'{{{ns}}}title',id='title').text=title
 ET.SubElement(root,f'{{{ns}}}desc',id='desc').text=desc
 ET.SubElement(root,f'{{{ns}}}metadata',id='plot-data').text=json.dumps(data)
 ET.ElementTree(root).write(path,encoding='unicode',xml_declaration=False)

def surfaces():
 plt,np=plotting()
 for a,name,title,formula,caption in [
  (A7,'06-saddle-surface.svg','A saddle rises along axes but falls diagonally',r'$q_7(x,y)=2x^2+12xy+7y^2$',r'$q_7(t,-t)=-3t^2$; the origin is a saddle.'),
  (A20,'08-bowl-surface.svg','The positive definite quadratic rises in every direction',r'$q_{20}(x,y)=2x^2+12xy+20y^2$',r'$q_{20}=2(x+3y)^2+2y^2$; the origin is the unique minimum.')]:
  fig=plt.figure(figsize=(8,7.6));ax=fig.add_subplot(111,projection='3d')
  g=np.linspace(-1.1,1.1,39);X,Y=np.meshgrid(g,g);Z=a[0][0]*X*X+2*a[0][1]*X*Y+a[1][1]*Y*Y
  ax.plot_surface(X,Y,Z,cmap='BrBG',alpha=.83,linewidth=.15,edgecolor='#fffef9',rstride=1,cstride=1,antialiased=True)
  t=np.linspace(-1.05,1.05,81)
  for x,y,col in [(t,np.zeros_like(t),GREEN),(np.zeros_like(t),t,BLUE),(t,-t,GOLD)]:
   z=a[0][0]*x*x+2*a[0][1]*x*y+a[1][1]*y*y
   ax.plot(x,y,z,color=col,lw=3,zorder=10)
  if a==A7:
   ax.scatter([1],[-1],[-3],color=GOLD,s=38,depthshade=False)
  ax.scatter([0],[0],[0],color=INK,s=25,depthshade=False)
  ax.set(xlabel='$x$',ylabel='$y$',zlabel='$q(x,y)$',xlim=(-1.15,1.15),ylim=(-1.15,1.15))
  ax.view_init(elev=24,azim=-55);ax.set_box_aspect((1,1,.83))
  fig.suptitle(formula,fontsize=20,color=GREEN,y=.93)
  fig.text(.5,.872,'Computed in the original x,y coordinates',ha='center',color=MUTED,fontsize=11)
  fig.text(.5,.085,caption,ha='center',color=INK,fontsize=11)
  fig.text(.5,.04,'Green: y=0     Blue: x=0     Gold: x=−y',ha='center',color=MUTED,fontsize=10)
  fig.subplots_adjust(left=.035,right=.92,bottom=.14,top=.84)
  samples=[[float(X[i,j]),float(Y[i,j]),float(Z[i,j])] for i in range(0,39,6) for j in range(0,39,6)]
  save_plot(fig,name,title,caption,dict(kind='surface',matrix=a,samples=samples,axes=['x','y','q(x,y)']))
  plt.close(fig)

def conics():
 plt,np=plotting();fig,axes=plt.subplots(2,1,figsize=(8,7.6));records=[]
 for ax,a,label in zip(axes,[A20,A7],['Positive definite: closed ellipse','Indefinite: two hyperbola branches']):
  vals,Q=np.linalg.eigh(np.array(a,dtype=float))
  if min(vals)>0:
   t=np.linspace(0,2*np.pi,361);points=(Q@np.vstack((np.cos(t)/np.sqrt(vals[0]),np.sin(t)/np.sqrt(vals[1])))).T
   curves=[points]
  else:
   t=np.linspace(-1.65,1.65,181)
   curves=[(Q@np.vstack((np.sinh(t)/np.sqrt(-vals[0]),s*np.cosh(t)/np.sqrt(vals[1])))).T for s in [-1,1]]
  for points in curves:ax.plot(points[:,0],points[:,1],color=GREEN if min(vals)>0 else BLUE,lw=2.4)
  ax.axhline(0,color='#c8cfc0',lw=.7);ax.axvline(0,color='#c8cfc0',lw=.7)
  ax.set(xlim=(-2.6,2.6),ylim=(-1.5,1.5),xlabel='$x$',ylabel='$y$');ax.set_aspect('equal')
  ax.set_title(label,fontsize=13,color=GREEN if min(vals)>0 else BLUE,pad=10)
  ax.grid(color='#e4e7dd',lw=.5)
  records.append(dict(matrix=a,curves=[p.tolist() for p in curves]))
 fig.suptitle(r'Level-one sets: $[x\ y]A[x\ y]^T=1$',fontsize=19,color=GREEN,y=.96)
 fig.text(.5,.035,'At c=18 the level-one set is the pair of lines x+3y=±1/√2.',ha='center',color=MUTED,fontsize=11)
 fig.subplots_adjust(left=.13,right=.94,bottom=.12,top=.86,hspace=.5)
 save_plot(fig,'11-level-set-comparison.svg','The bowl cuts an ellipse and the saddle cuts a hyperbola','Calculated level-one curves in the original x,y coordinates.',dict(kind='conics',records=records))
 plt.close(fig)

def ellipsoid():
 plt,np=plotting();vals=np.array([2-np.sqrt(2),2,2+np.sqrt(2)]);lengths=1/np.sqrt(vals)
 u=np.linspace(0,2*np.pi,49);v=np.linspace(0,np.pi,33)
 Y1=lengths[0]*np.outer(np.cos(u),np.sin(v));Y2=lengths[1]*np.outer(np.sin(u),np.sin(v));Y3=lengths[2]*np.outer(np.ones_like(u),np.cos(v))
 fig=plt.figure(figsize=(8,7.6));ax=fig.add_subplot(111,projection='3d')
 ax.plot_surface(Y1,Y2,Y3,color=GREEN,alpha=.22,edgecolor=GREEN,linewidth=.22,rstride=2,cstride=2)
 for i,col in enumerate([GOLD,BLUE,GREEN]):
  ends=np.zeros((2,3));ends[:,i]=[-lengths[i],lengths[i]]
  ax.plot(ends[:,0],ends[:,1],ends[:,2],color=col,lw=2.4)
  pos=ends[1]*1.09;ax.text(*pos,f'$a_{i+1}$',color=col,fontsize=13)
 ax.set(xlabel='$y_1$',ylabel='$y_2$',zlabel='$y_3$',xlim=(-1.45,1.45),ylim=(-.85,.85),zlim=(-.68,.68))
 ax.set_box_aspect((2.9,1.7,1.36));ax.view_init(elev=23,azim=-52)
 fig.suptitle('Principal axes of the tridiagonal ellipsoid',fontsize=18,color=GREEN,y=.95)
 fig.text(.5,.885,r'$(2-\sqrt{2})y_1^2+2y_2^2+(2+\sqrt{2})y_3^2=1$',ha='center',fontsize=16,color=BLUE)
 fig.text(.5,.085,r'$a_i=1/\sqrt{\lambda_i}$:  1.3066, 0.7071, 0.5412',ha='center',fontsize=14,color=GOLD)
 fig.text(.5,.04,r'Shown in principal coordinates $y=Q^Tv$; longest axis = smallest eigenvalue.',ha='center',fontsize=10,color=MUTED)
 fig.subplots_adjust(left=.04,right=.91,bottom=.15,top=.84)
 samples=[[float(Y1[i,j]),float(Y2[i,j]),float(Y3[i,j])] for i in range(0,49,6) for j in range(0,33,4)]
 save_plot(fig,'17-principal-axis-ellipsoid.svg','Eigenvalues determine reciprocal square-root semiaxis lengths','The tridiagonal level-one ellipsoid is shown in orthonormal principal coordinates.',dict(kind='ellipsoid',matrix=T,eigenvalues=vals.tolist(),semiaxes=lengths.tolist(),samples=samples,coordinates='principal'))
 plt.close(fig)

def main():
 for f in [tests,threshold,borderline,expansion,negative,positive_tests,calculus,squares,elimination,hessian,tridiagonal,eigenpairs,three_squares,surfaces,conics,ellipsoid]:f()
 print('Drew 17 Lecture 27 SVG figures, including four computed plots.')
if __name__=='__main__':main()
