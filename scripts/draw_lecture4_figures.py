#!/usr/bin/env python3
"""Recreate Lecture 4's matrix calculations as accessible vector figures."""
from pathlib import Path
import draw_lecture1_figures as d

d.OUT = Path(__file__).resolve().parents[1] / 'book/lecture-4/figures'
d.OUT.mkdir(parents=True, exist_ok=True)
text, matrix, line, save = d.text, d.matrix, d.line, d.save
GREEN, GOLD, BLUE, INK, MUTED = d.GREEN, d.GOLD, d.BLUE, d.INK, d.MUTED


def heading(s):
    return text(35, 40, s, 13, MUTED, cls='small')


def rule(y):
    return line(35, y, 765, y, MUTED, .7)


def product_inverse():
    b = heading('INVERT EVERY FACTOR AND REVERSE THEIR ORDER')
    b += text(400, 113, '(AB)⁻¹ = B⁻¹A⁻¹', 37, GREEN, 'middle')
    b += text(400, 178, 'AB B⁻¹A⁻¹ = AIA⁻¹ = I', 28, BLUE, 'middle')
    b += text(400, 227, 'B⁻¹A⁻¹ AB = B⁻¹IB = I', 28, BLUE, 'middle') + rule(270)
    for y, labels, operations, color in [
        (335, ['x', 'Bx', 'ABx'], ['B', 'A'], GREEN),
        (470, ['ABx', 'Bx', 'x'], ['A⁻¹', 'B⁻¹'], GOLD),
    ]:
        for x, label in zip([115, 400, 685], labels):
            b += f'<rect x="{x-65}" y="{y-35}" width="130" height="70" rx="4" fill="#eef1e7"/>'
            b += text(x, y+10, label, 29, color, 'middle')
        for x, op in zip([255, 540], operations):
            b += line(x-60, y, x+60, y, color, 2, arrow=True)
            b += text(x, y-16, op, 22, color, 'middle')
    b += text(400, 555, 'The inverse undoes the last action first.', 20, MUTED, 'middle')
    save('01-product-inverse.svg', 'Inverse of a product', 'The inverse of AB is B inverse A inverse. The forward vector sequence is x, Bx, ABx. Undo it by applying A inverse and then B inverse.', b, 595)


def transpose_inverse():
    b = heading('TRANSPOSE THE IDENTITY AA⁻¹ = I')
    for y, s, size, color in [
        (120, 'AA⁻¹ = I', 36, GREEN),
        (200, '(AA⁻¹)ᵀ = Iᵀ', 31, BLUE),
        (280, '(A⁻¹)ᵀ Aᵀ = I', 33, BLUE),
        (395, '(Aᵀ)⁻¹ = (A⁻¹)ᵀ', 36, GOLD),
    ]:
        b += text(400, y, s, size, color, 'middle')
    b += line(400, 140, 400, 165, MUTED, 1.4, arrow=True)
    b += line(400, 218, 400, 244, MUTED, 1.4, arrow=True)
    b += rule(325)
    b += text(400, 460, 'For one invertible matrix, either order gives the same result.', 19, MUTED, 'middle')
    save('02-transpose-inverse.svg', 'Inverse and transpose commute', 'Transposing AA inverse equals I gives (A inverse) transpose times A transpose equals I. Therefore the inverse of A transpose is the transpose of A inverse.', b, 505)


def elimination():
    b = heading('THE TWO-BY-TWO ELIMINATION STEP: E₂₁A = U')
    for x, label, values, color in [
        (75, 'E₂₁', [[1,0],['−4',1]], BLUE),
        (300, 'A', [[2,1],[8,7]], GREEN),
        (585, 'U', [[2,1],[0,3]], GOLD),
    ]:
        b += text(x+50, 105, label, 27, color, 'middle')
        b += matrix(x, 135, values, color=color, cell=50, size=30)
    b += text(510, 188, '=', 33) + rule(267)
    b += text(400, 330, 'Multiplier ℓ₂₁ = 8 / 2 = 4', 31, GREEN, 'middle')
    b += text(400, 394, 'R₂ ← R₂ − 4R₁', 29, BLUE, 'middle')
    b += text(400, 456, '(8, 7) − 4(2, 1) = (0, 3)', 28, GOLD, 'middle')
    b += text(400, 517, 'The two pivots are 2 and 3.', 20, MUTED, 'middle')
    save('03-elimination.svg', 'Elimination of the 8 below the first pivot', 'E21=[1,0;-4,1] times A=[2,1;8,7] equals U=[2,1;0,3]. The multiplier is 4, and the pivots are 2 and 3.', b, 560)


def lu_ldu():
    b = heading('RESTORE THE ROW WITH L; SEPARATE THE PIVOTS WITH D')
    for x, label, values, color in [
        (60, 'A', [[2,1],[8,7]], INK),
        (325, 'L', [[1,0],[4,1]], GREEN),
        (575, 'U', [[2,1],[0,3]], GOLD),
    ]:
        b += text(x+50, 100, label, 25, color, 'middle')
        b += matrix(x, 127, values, cell=50, color=color)
    b += text(235, 180, '=', 32) + rule(266)
    for x, label, values, color in [
        (85, 'L', [[1,0],[4,1]], GREEN),
        (345, 'D', [[2,0],[0,3]], GOLD),
        (595, 'U₀', [[1,'½'],[0,1]], BLUE),
    ]:
        b += text(x+50, 330, label, 25, color, 'middle')
        b += matrix(x, 360, values, cell=50, color=color)
    b += text(400, 502, 'A = LU = LDU₀', 31, GREEN, 'middle')
    b += text(400, 555, 'L and U₀ have unit diagonals; D contains the pivots.', 20, MUTED, 'middle')
    save('04-lu-ldu.svg', 'LU and LDU factorizations', 'A=[2,1;8,7] equals L=[1,0;4,1] times U=[2,1;0,3]. U can be split into D=diag(2,3) times U0=[1,1/2;0,1].', b, 595)


def factor_order():
    b = heading('FIRST ACTING FACTOR AT THE RIGHT; REVERSE TO INVERT')
    b += text(400, 122, 'E₃₂ E₃₁ E₂₁ A = U', 36, BLUE, 'middle')
    b += text(400, 187, 'First: (2, 1) → then (3, 1) → finally (3, 2)', 23, MUTED, 'middle')
    b += rule(234)
    b += text(400, 308, 'A = E₂₁⁻¹ E₃₁⁻¹ E₃₂⁻¹ U', 35, GREEN, 'middle')
    b += line(180, 344, 565, 344, GREEN, 2)
    b += text(375, 385, 'L', 31, GREEN, 'middle')
    b += text(400, 453, 'A = LU', 37, GOLD, 'middle')
    b += text(400, 515, 'This factorization assumes no row exchanges.', 20, MUTED, 'middle')
    save('05-factor-order.svg', 'Order of elimination matrices and their inverses', 'E32 E31 E21 A equals U. Inverting the elimination product gives A=E21 inverse E31 inverse E32 inverse U. The three inverse factors form L.', b, 555)


def extra_ten():
    b = heading('TWO LINKED ROW OPERATIONS CREATE THE ENTRY 10')
    for x, values, color in [
        (45, [[1,0,0],[0,1,0],[0,'−5',1]], BLUE),
        (280, [[1,0,0],['−2',1,0],[0,0,1]], GREEN),
        (590, [[1,0,0],['−2',1,0],[10,'−5',1]], GOLD),
    ]:
        b += matrix(x, 95, values, cell=43, size=27, color=color)
    b += text(515, 166, '=', 32) + rule(273)
    b += text(400, 335, 'R₂ becomes R₂ − 2R₁', 29, GREEN, 'middle')
    b += text(400, 403, 'R₃ becomes R₃ − 5(R₂ − 2R₁)', 28, BLUE, 'middle')
    b += text(400, 470, '= R₃ − 5R₂ + 10R₁', 30, GOLD, 'middle')
    b += text(400, 529, 'The second step uses the updated row 2.', 21, MUTED, 'middle')
    save('06-extra-ten.svg', 'The extra 10 in the combined elimination matrix', 'E32 E21 equals [1,0,0;-2,1,0;10,-5,1]. The last row operation is original row 3 minus 5 times original row 2 plus 10 times original row 1.', b, 570)


def multipliers():
    b = heading('REVERSE THE PRODUCT: THE MULTIPLIERS SIT DIRECTLY IN L')
    for x, values, color in [
        (45, [[1,0,0],[2,1,0],[0,0,1]], GREEN),
        (280, [[1,0,0],[0,1,0],[0,5,1]], BLUE),
        (590, [[1,0,0],[2,1,0],[0,5,1]], GOLD),
    ]:
        b += matrix(x, 95, values, cell=43, size=27, color=color)
    b += text(515, 166, '=', 32)
    b += text(110, 266, 'E₂₁⁻¹', 23, GREEN, 'middle')
    b += text(345, 266, 'E₃₂⁻¹', 23, BLUE, 'middle')
    b += text(655, 266, 'L', 27, GOLD, 'middle') + rule(307)
    b += text(400, 372, 'ℓ₂₁ = 2   ·   ℓ₃₁ = 0   ·   ℓ₃₂ = 5', 30, GREEN, 'middle')
    b += text(400, 434, 'L stores multipliers; U stores the resulting rows.', 24, INK, 'middle')
    b += text(400, 493, 'No extra 10 appears in L.', 24, GOLD, 'middle')
    save('07-multipliers.svg', 'Multipliers in L', 'E21 inverse times E32 inverse equals L=[1,0,0;2,1,0;0,5,1]. The 2, zero, and 5 are the elimination multipliers. Unlike E32 E21, this product has no extra 10.', b, 540)


def trailing_square():
    b = heading('ONE PIVOT STAGE UPDATES A SMALLER TRAILING SQUARE')
    x, y, cell, n, k = 80, 105, 42, 7, 2
    for i in range(n):
        for j in range(n):
            active = i > k and j > k
            b += f'<rect x="{x+j*cell}" y="{y+i*cell}" width="{cell}" height="{cell}" fill="{"#e1eadb" if active else "#f4f4ec"}" stroke="#d4dccd"/>'
            s = '0' if i > j and j <= k else ('p' if i == k and j == k else '·')
            b += text(x+(j+.5)*cell, y+i*cell+28, s, 23, GREEN if active else MUTED, 'middle')
    b += text(433, 155, 'At pivot k:', 25, GREEN)
    b += text(433, 209, '(n − k)² entries', 29, GOLD)
    b += text(433, 250, 'in the trailing block', 20, MUTED)
    b += text(433, 330, 'Each update:', 21, MUTED)
    b += text(433, 375, 'aᵢⱼ ← aᵢⱼ − ℓᵢₖaₖⱼ', 25, GREEN)
    b += rule(445)
    b += text(400, 502, 'One multiplication + one subtraction = one pair.', 23, BLUE, 'middle')
    b += text(400, 549, 'The shaded block shrinks at every stage.', 20, MUTED, 'middle')
    save('08-trailing-square.svg', 'The trailing square updated at one pivot', 'A schematic seven by seven matrix at pivot k. The remaining n-k by n-k block is updated. Each update multiplies a pivot-row entry by a multiplier and subtracts it from an entry.', b, 590)


def cubic_cost():
    b = heading('ADD SHRINKING SQUARES: CUBIC WORK WITH COEFFICIENT ⅓')
    b += text(400, 105, 'n² + (n − 1)² + ··· + 1² ≈ n³/3', 31, GREEN, 'middle')
    x0, y0, width, height = 95, 389, 600, 210
    n = 12
    for k in range(1, n+1):
        h = height*(k/n)**2
        b += f'<rect x="{x0+(k-1)*width/n}" y="{y0-h}" width="{width/n}" height="{h}" fill="#e1eadb" stroke="#fffef9"/>'
    points = ' '.join(f'{x0+width*t/100:.1f},{y0-height*(t/100)**2:.1f}' for t in range(101))
    b += f'<polyline points="{points}" fill="none" stroke="{GREEN}" stroke-width="2.5"/>'
    b += line(x0, y0, 725, y0, MUTED, 1.2, arrow=True)
    b += line(x0, y0, x0, 160, MUTED, 1.2, arrow=True)
    b += text(106, 167, 'x²', 24, GREEN) + text(700, 419, 'n', 22, MUTED)
    b += text(335, 285, '∫₀ⁿ x² dx = n³/3', 27, GREEN, 'middle')
    b += text(400, 469, 'n³/3 pairs ≈ 2n³/3 separate operations', 27, BLUE, 'middle')
    b += text(400, 527, 'Double n → about 8 times the factorization work.', 22, GOLD, 'middle')
    save('09-cubic-cost.svg', 'Why elimination has a cubic leading cost', 'The lecture estimates the sum n squared down to 1 squared by n cubed over 3. A bar diagram and the curve x squared illustrate its integral. Counting multiply and subtract separately gives twice as many operations.', b, 570)


def reuse():
    b = heading('FACTOR A ONCE; SOLVE FOR MANY RIGHT-HAND SIDES')
    b += text(400, 115, 'A = LU', 39, GREEN, 'middle')
    b += text(400, 175, 'Factorization: about n³/3 pairs', 27, GOLD, 'middle') + rule(220)
    for i, label in enumerate(['b₁', 'b₂', 'b₃']):
        y = 285+i*95
        b += text(80, y+9, label, 29, BLUE)
        b += line(135, y, 205, y, BLUE, 1.7, arrow=True)
        b += text(330, y+9, 'Lcⱼ = bⱼ', 27, GREEN, 'middle')
        b += line(440, y, 505, y, GREEN, 1.7, arrow=True)
        b += text(640, y+9, 'Uxⱼ = cⱼ', 27, GREEN, 'middle')
    b += rule(525)
    b += text(400, 580, 'Each new b: about n² pairs for the two solves.', 24, GOLD, 'middle')
    save('10-reuse-factors.svg', 'Reuse LU for several right-hand sides', 'Factorization costs about n cubed over 3 multiply-subtract pairs. With the same L and U, solve L c_j=b_j and U x_j=c_j for each right-hand side, costing about n squared pairs per right-hand side.', b, 625)


PERMUTATIONS = [
    ('I', [[1,0,0],[0,1,0],[0,0,1]], '(R₁, R₂, R₃)'),
    ('P₁₂', [[0,1,0],[1,0,0],[0,0,1]], '(R₂, R₁, R₃)'),
    ('P₁₃', [[0,0,1],[0,1,0],[1,0,0]], '(R₃, R₂, R₁)'),
    ('P₂₃', [[1,0,0],[0,0,1],[0,1,0]], '(R₁, R₃, R₂)'),
    ('C', [[0,1,0],[0,0,1],[1,0,0]], '(R₂, R₃, R₁)'),
    ('C⁻¹', [[0,0,1],[1,0,0],[0,1,0]], '(R₃, R₁, R₂)'),
]


def permutations():
    b = heading('ALL SIX PERMUTATIONS OF THREE ROWS')
    for i, (label, values, rows) in enumerate(PERMUTATIONS):
        x, y = 80+(i%3)*250, 108+(i//3)*265
        color = GREEN if i < 4 else BLUE
        b += text(x+68, y-20, label, 26, color, 'middle')
        b += matrix(x, y, values, cell=43, size=27, color=color)
        b += text(x+68, y+170, rows, 20, MUTED, 'middle')
    b += rule(588)
    b += text(400, 637, 'Left multiplication PA puts the rows in the indicated order.', 21, GREEN, 'middle')
    save('11-six-permutations.svg', 'The six three-by-three permutation matrices', 'The identity; swaps of rows 1 and 2, 1 and 3, and 2 and 3; and the two three-cycles. Each matrix has one 1 in every row and column. The output row order is shown beneath each matrix.', b, 680)


def permutation_inverses():
    b = heading('UNDO A ROW REORDERING: P⁻¹ = Pᵀ')
    b += text(400, 110, 'A single swap: P₁₂² = I', 31, GREEN, 'middle')
    b += text(400, 171, 'The two cycles: C⁻¹ = Cᵀ', 30, BLUE, 'middle')
    b += matrix(80, 220, PERMUTATIONS[4][1], cell=43, color=BLUE)
    b += matrix(315, 220, PERMUTATIONS[5][1], cell=43, color=GREEN)
    b += text(535, 289, '=', 32)
    b += matrix(600, 220, PERMUTATIONS[0][1], cell=43, color=GOLD)
    b += rule(405)
    b += text(400, 467, '3! = 6   ·   4! = 24   ·   n! permutations', 29, GOLD, 'middle')
    b += text(400, 528, 'Products compose reorderings; inverses undo them.', 22, MUTED, 'middle')
    save('12-permutation-inverses.svg', 'Permutation inverses and counts', 'Every permutation matrix satisfies P inverse equals P transpose. A swap squares to the identity; the two three-cycles are inverses. Three rows have 6 permutations, four rows have 24, and n rows have n factorial.', b, 575)


if __name__ == '__main__':
    for draw in [product_inverse, transpose_inverse, elimination, lu_ldu, factor_order,
                 extra_ten, multipliers, trailing_square, cubic_cost, reuse,
                 permutations, permutation_inverses]:
        draw()
    print('Redrew 12 Lecture 4 figures in', d.OUT)
