#!/usr/bin/env python3
"""Recreate Lecture 1's mathematical board content as precise vector figures."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'book/lecture-1/figures'
OUT.mkdir(parents=True, exist_ok=True)
GREEN, GOLD, BLUE, INK, MUTED = '#315e4d', '#b27b2d', '#476a97', '#252d29', '#68766d'


def text(x, y, value, size=22, color=INK, anchor='start', cls=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" class="{cls}">{escape(value)}</text>'


def line(x1, y1, x2, y2, color=INK, width=2, dash=None, arrow=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(f' marker-end="url(#arrow-{color[1:]})"' if arrow else '')+'/>'


def dot(x, y, color=INK, radius=5):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>'


def matrix(x, y, values, size=27, color=INK, cell=46):
    rows, cols = len(values), len(values[0])
    width, height = cols*cell+14, rows*41+6
    result = f'<path d="M{x+9} {y}h-9v{height}h9 M{x+width-9} {y}h9v{height}h-9" fill="none" stroke="{color}" stroke-width="1.8"/>'
    for i, row in enumerate(values):
        for j, value in enumerate(row):
            result += text(x+7+cell*(j+.5), y+32+i*41, str(value), size, color, 'middle')
    return result


def save(name, title, description, body, height=500):
    defs = ''.join(f'<marker id="arrow-{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 10 5 0 10Z" fill="{c}"/></marker>' for c in [GREEN, GOLD, BLUE, INK, MUTED])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs>{defs}<style>text{{font-family:Georgia,'Times New Roman',serif}}.small{{font-family:Arial,sans-serif;letter-spacing:.4px}}</style></defs>
<rect width="800" height="{height}" fill="#fffef9"/>{body}</svg>'''
    (OUT / name).write_text(svg, encoding='utf-8')


def representations():
    b = text(35, 42, 'ONE SYSTEM, THREE PICTURES', 13, MUTED, cls='small')
    b += text(45, 108, '2x − y = 0', 32, GREEN) + text(45, 155, '−x + 2y = 3', 32, GREEN)
    b += text(45, 205, 'The two equations', 16, MUTED, cls='small')
    b += line(350, 75, 350, 225, '#68766d', 1)
    b += matrix(420, 90, [['2', '−1'], ['−1', '2']]) + matrix(555, 90, [['x'], ['y']], color=GREEN)
    b += text(641, 143, '=', 30) + matrix(680, 90, [['0'], ['3']], color=GOLD)
    b += text(475, 210, 'A', 23, INK, 'middle') + text(585, 210, 'x', 23, GREEN, 'middle') + text(710, 210, 'b', 23, GOLD, 'middle')
    b += line(35, 253, 765, 253, MUTED, .6)
    for x, label, sub in [(45, 'Row picture', 'One equation at a time'), (297, 'Column picture ★', 'One column at a time'), (565, 'Matrix form', 'Ax = b')]:
        b += text(x, 305, label, 24, GREEN) + text(x, 338, sub, 15, MUTED, cls='small')
    save('01-three-pictures.svg', 'The same two equations in matrix form', 'Two x minus y equals zero; minus x plus two y equals three. Matrix A is [2,-1;-1,2], unknown vector is [x;y], and b is [0;3]. The lecture compares the row picture, column picture, and matrix form.', b, 380)


def row_picture():
    x0, y0, scale = 280, 370, 55
    def p(x, y): return x0+scale*x, y0-scale*y
    b = text(35, 40, 'ROW PICTURE · TWO LINES, ONE INTERSECTION', 13, MUTED, cls='small')
    for x in range(-4, 4):
        u, _ = p(x, 0); b += line(u, 70, u, 435, '#e5e8df', .7)
    for y in range(-1, 6):
        _, v = p(0, y); b += line(50, v, 485, v, '#e5e8df', .7)
    b += line(50, y0, 500, y0, MUTED, 1.5, arrow=True) + line(x0, 440, x0, 62, MUTED, 1.5, arrow=True)
    b += text(497, y0+24, 'x', 20, MUTED) + text(x0+13, 67, 'y', 20, MUTED)
    b += line(*p(-.6, -1.2), *p(2.65, 5.3), GREEN, 3)
    b += line(*p(-4, -.5), *p(3.4, 3.2), BLUE, 3)
    for x,y,dx,dy,label in [(0,0,9,22,'(0, 0)'),(-3,0,-17,26,'(−3, 0)'),(-1,1,-66,-10,'(−1, 1)')]:
        b += dot(*p(x,y), MUTED, 3.5) + text(p(x,y)[0]+dx,p(x,y)[1]+dy,label,15,MUTED)
    b += line(*p(1,0),*p(1,2),GOLD,1.2,'4 5') + line(*p(0,2),*p(1,2),GOLD,1.2,'4 5')
    b += dot(*p(1,2),GOLD,7) + text(353,247,'(1, 2)',23,GOLD)
    b += text(536, 130, '2x − y = 0', 25, GREEN) + text(536, 166, 'y = 2x', 19, MUTED)
    b += text(536, 230, '−x + 2y = 3', 25, BLUE) + text(536, 266, 'y = ½x + ³⁄₂', 19, MUTED)
    b += text(536, 350, 'x = 1,  y = 2', 25, GOLD) + text(536, 385, 'satisfies both rows', 15, MUTED, cls='small')
    save('02-row-picture.svg', 'The row picture: two lines meet at (1,2)', 'The line y=2x through the origin intersects y=x/2+3/2 at (1,2). The second line also passes through (-3,0) and (-1,1), the points used in the lecture.', b)


def column_picture():
    def p(x,y): return 205+75*x, 350-75*y
    b=text(35,40,'COLUMN PICTURE · ADD VECTORS HEAD TO TAIL',13,MUTED,cls='small')
    for x in range(-2,4):b+=line(*p(x,-1.35),*p(x,3.5),'#e5e8df',.7)
    for y in range(-1,4):b+=line(*p(-1.6,y),*p(2.8,y),'#e5e8df',.7)
    b+=line(*p(-1.6,0),*p(2.8,0),MUTED,1.3,arrow=True)+line(*p(0,-1.35),*p(0,3.65),MUTED,1.3,arrow=True)
    b+=text(425,373,'x',17,MUTED)+text(219,74,'y',17,MUTED)+text(185,373,'0',15,MUTED)
    b+=line(*p(0,0),*p(2,-1),GREEN,3.2,arrow=True)+line(*p(0,0),*p(-1,2),BLUE,2,'5 4',True)
    b+=line(*p(2,-1),*p(1,1),BLUE,3.2,arrow=True)+line(*p(1,1),*p(0,3),BLUE,3.2,arrow=True)
    b+=line(*p(0,0),*p(0,3),GOLD,4,arrow=True)
    b+=text(307,455,'a₁ = (2, −1)',20,GREEN)+text(48,180,'a₂ = (−1, 2)',18,BLUE)
    b+=text(290,336,'+ a₂',18,BLUE)+text(262,179,'+ a₂',18,BLUE)
    b+=dot(*p(0,3),GOLD,5)+text(226,119,'b = (0, 3)',22,GOLD)
    b+=text(485,125,'x a₁ + y a₂ = b',27)+text(485,175,'Choose x = 1, y = 2',19,MUTED)
    b+=text(485,250,'1(2, −1) + 2(−1, 2)',22,GREEN)+text(485,289,'= (2, −1) + (−2, 4)',22)+text(485,328,'= (0, 3)',25,GOLD)
    b+=text(485,410,'One of column 1.',16,MUTED,cls='small')+text(485,438,'Two of column 2.',16,MUTED,cls='small')
    save('03-column-addition.svg','The column picture: one first column plus two second columns','The vector (2,-1) is followed by two copies of (-1,2). The path passes through (2,-1) and (1,1), ending at b=(0,3). A dashed arrow also shows the second column from the origin.',b,510)


def planes():
    def p(x,y,z): return 360+110*x-110*y,360+55*x+55*y-55*z
    def poly(points,color):return '<polygon points="'+' '.join(f'{a:.2f},{b:.2f}' for a,b in map(lambda q:p(*q),points))+f'" fill="{color}" fill-opacity=".13" stroke="{color}" stroke-width="1.7"/>'
    b=text(35,40,'ROW PICTURE IN THREE DIMENSIONS',13,MUTED,cls='small')
    b+=poly([(x,y,1+.75*y) for x,y in [(-1.2,-.9),(1.2,-.9),(1.2,.9),(-1.2,.9)]],GOLD)
    b+=poly([(x,2*x,z) for x,z in [(-.6,0),(.6,0),(.6,2),(-.6,2)]],GREEN)
    b+=poly([(x,y,1-x+2*y) for x,y in [(-.75,-.55),(.75,-.55),(.75,.55),(-.75,.55)]],BLUE)
    b+=line(*p(0,0,0),*p(1.65,0,0),MUTED,1.5,arrow=True)+line(*p(0,0,0),*p(0,1.8,0),MUTED,1.5,arrow=True)+line(*p(0,0,0),*p(0,0,2.8),MUTED,1.5,arrow=True)
    b+=text(*p(1.78,0,0),'x',20,MUTED)+text(*p(0,1.95,0),'y',20,MUTED)+text(*p(.12,0,2.85),'z',20,MUTED)
    b+=line(*p(-.35,-.7,-.05),*p(.35,.7,2.05),INK,2.3,'5 4')
    b+=dot(*p(0,0,1),INK,6)+text(374,296,'P',24)
    b+=text(45,95,'2x − y = 0',22,GREEN)+text(515,94,'−x + 2y − z = −1',22,BLUE)
    b+=text(515,411,'−3y + 4z = 4',22,GOLD)+text(45,525,'Two planes meet in a line; all three meet at P.',18,MUTED)
    save('04-three-planes.svg','Three row equations represented as planes','Three planes 2x-y=0, -x+2y-z=-1, and -3y+4z=4 share a common point. The dashed line is the intersection of the first two planes. This is a schematic parallel projection of the actual planes.',b,555)


def columns3d():
    def p(x,y,z): return 370+50*x-55*y,310+22*x+25*y-50*z
    b=text(35,40,'COLUMN PICTURE IN THREE DIMENSIONS',13,MUTED,cls='small')
    origin=p(0,0,0)
    for v,label,color,dx,dy in [((2,-1,0),'a₁ = (2, −1, 0)',GREEN,4,25),((-1,2,-3),'a₂ = (−1, 2, −3)',BLUE,-185,10),((0,-1,4),'a₃ = b = (0, −1, 4)',GOLD,10,-7)]:
        end=p(*v);b+=line(*origin,*end,color,3.2,arrow=True)+text(end[0]+dx,end[1]+dy,label,21,color)
    b+=dot(*origin,MUTED,3)+text(343,331,'0',17,MUTED)
    b+=text(65,113,'x = 0',24,GREEN)+text(65,154,'y = 0',24,BLUE)+text(65,195,'z = 1',24,GOLD)
    b+=text(485,420,'0 a₁ + 0 a₂ + 1 a₃ = b',21)+text(485,456,'The right-hand side is',16,MUTED,cls='small')+text(485,482,'already column 3.',16,MUTED,cls='small')
    save('05-three-columns.svg','The third column already equals the right-hand side','Projected vectors a1=(2,-1,0), a2=(-1,2,-3), and a3=(0,-1,4). Since b=a3, the coefficients are x=0, y=0, z=1. Vector lengths are shown in parallel projection.',b,535)


def changed_rhs():
    b=text(35,40,'SAME MATRIX · A NEW RIGHT-HAND SIDE',13,MUTED,cls='small')
    b+=text(43,94,'a₁',25,GREEN)+text(155,94,'a₂',25,BLUE)
    b+=matrix(40,120,[[2],['−1'],[0]],color=GREEN)+text(125,195,'+',30)+matrix(155,120,[['−1'],[2],['−3']],color=BLUE)+text(242,195,'=',30)+matrix(278,120,[[1],[1],['−3']],color=GOLD)
    b+=line(405,90,405,315,MUTED,.7)
    b+=text(450,130,'b changes to (1, 1, −3).',23,GOLD)+text(450,190,'x = 1,   y = 1,   z = 0',25,GREEN)
    b+=text(450,238,'One of column 1, one of column 2,',15,MUTED,cls='small')+text(450,268,'and none of column 3.',15,MUTED,cls='small')
    b+=text(40,340,'A(1, 1, 0)ᵀ = a₁ + a₂ = (1, 1, −3)ᵀ',26)
    save('06-changed-right-hand-side.svg','Changing b changes the combination, not the columns','The first column (2,-1,0) plus the second column (-1,2,-3) equals the new right-hand side (1,1,-3). The solution is (1,1,0).',b,390)


def singular_plane():
    O=(275,305)
    def p(a,b):return O[0]+160*a-95*b,O[1]-30*a-100*b
    corners=[p(a,b) for a,b in [(-.45,-.45),(1.65,-.45),(1.65,1.65),(-.45,1.65)]]
    b=text(35,40,'WHEN THE COLUMNS STAY IN ONE PLANE',13,MUTED,cls='small')
    b+='<polygon points="'+' '.join(f'{x},{y}' for x,y in corners)+f'" fill="{GREEN}" fill-opacity=".08" stroke="{GREEN}" stroke-width="1.5"/>'
    b+=line(*O,*p(1,0),GREEN,3,arrow=True)+line(*O,*p(0,1),BLUE,3,arrow=True)+line(*O,*p(1,1),GOLD,3,arrow=True)
    b+=line(*p(1,0),*p(1,1),MUTED,1.4,'5 5')+line(*p(0,1),*p(1,1),MUTED,1.4,'5 5')
    b+=text(437,291,'a₁',23,GREEN)+text(142,195,'a₂',23,BLUE)+text(345,174,'a₃ = a₁ + a₂',23,GOLD)+text(255,331,'0',18,MUTED)
    b+=line(*O,285,79,INK,3,arrow=True)+text(299,83,'b outside the plane',19)
    b+=text(70,407,'Every combination stays in the plane.',21,GREEN)+text(70,443,'A right-hand side outside it cannot be reached.',19,MUTED)
    save('07-singular-plane.svg','A singular-case thought experiment: the columns lie in a plane','A schematic plane contains a1, a2, and a3=a1+a2. Every linear combination stays in the same plane. A vector b outside the plane cannot equal any combination of the three columns.',b,490)


def multiplication():
    b=text(35,40,'MATRIX × VECTOR = A COMBINATION OF COLUMNS',13,MUTED,cls='small')
    b+=matrix(65,87,[[2,5],[1,3]])+matrix(197,87,[[1],[2]],color=GREEN)+text(288,141,'=',32)+matrix(333,87,[[12],[7]],color=GOLD)
    b+=text(65,237,'BY COLUMNS',13,MUTED,cls='small')
    b+=text(65,301,'1',29,GREEN)+matrix(91,259,[[2],[1]],color=GREEN)+text(174,301,'+',29)+text(210,301,'2',29,BLUE)+matrix(237,259,[[5],[3]],color=BLUE)+text(324,301,'=',29)+matrix(367,259,[[12],[7]],color=GOLD)
    b+=line(490,80,490,365,MUTED,.7)
    b+=text(532,114,'BY ROWS',13,MUTED,cls='small')+text(532,174,'2·1 + 5·2 = 12',25,GREEN)+text(532,226,'1·1 + 3·2 = 7',25,BLUE)
    b+=text(532,302,'Each row gives one entry.',16,MUTED,cls='small')+text(532,334,'Both calculations agree.',16,MUTED,cls='small')
    save('08-matrix-vector.svg','Two ways to multiply the matrix by the vector','The matrix [2,5;1,3] times [1;2] gives [12;7]. By columns, take one [2;1] plus two [5;3]. By rows, compute 2*1+5*2=12 and 1*1+3*2=7.',b,400)


if __name__ == '__main__':
    for draw in [representations,row_picture,column_picture,planes,columns3d,changed_rhs,singular_plane,multiplication]:draw()
    print('Redrew 8 mathematical figures in',OUT)
