import json, itertools, re
from fractions import Fraction as F
from sympy import symbols, Rational as R, solve, expand, simplify, sqrt, Eq, Poly

Q = json.load(open('/home/user/makonbook-questionbank/work/DAY104/in/mathcheck/math-m1.json'))
C = {q['qid']: q['choices'] for q in Q}
out = []
x, y, m, a, b, c, t = symbols('x y m a b c t')
def n(i): return f'math-m1-{i:02d}'
def mcq(i, pred, method):
    qid = n(i)
    res = {k: bool(pred(k)) for k in C[qid]}
    tr = [k for k in res if res[k]]
    ans = tr[0] if len(tr) == 1 else ('none' if not tr else 'multiple')
    out.append({"qid": qid, "answer": ans, "choice_results": res, "method": method})
def grid(i, sols, method):
    vals = [str(s) for s in sols]
    out.append({"qid": n(i), "answer": vals[0] if len(vals) == 1 else ('none' if not vals else 'multiple'),
                "choice_results": None, "all_answers": vals, "method": method})
def num(i, k): return F(C[n(i)][k].replace('$', '').replace(',', '').replace('\\(', '').replace('\\)', ''))

# 1: count unit cells
cells = sum(1 for _ in itertools.product(range(18), range(25)))
mcq(1, lambda k: num(1, k) == cells, "count 18x25 unit squares")
# 2: angle sum 180
mcq(2, lambda k: 47 + 71 + num(2, k) == 180 and num(2, k) > 0, "triangle angle sum 180")
# 3: histogram heights read from figure; bins [i,i+1)
h = [2, 8, 2, 6, 7]
assert sum(h) == 25
data = [i for i, f in enumerate(h) for _ in range(f)]
med = sorted(data)[12]
lo = {'A': 0, 'B': 1, 'C': 2, 'D': 3}
mcq(3, lambda k: int(re.findall(r'\d+', C[n(3)][k])[0]) == med, "13th of 25 values from figure bar heights 2,8,2,6,7")
# 4
mcq(4, lambda k: num(4, k) == F(35, 100) * 260, "35% of 260; other addend is 260 minus it")
# 5
mcq(5, lambda k: num(5, k) / 36 == F(5, 2), "inches/36 = 2.5 yd")
# 6: constant factor
vals = [24000, 18000, 13500]
r = {F(vals[1], vals[0]), F(vals[2], vals[1])}
assert len(r) == 1
r = r.pop()
mcq(6, lambda k: num(6, k) == vals[2] * r, "geometric sequence, year 3")
# 7: conceptual; evaluate each described quantity against 12
B = lambda s: 96 - 8 * s
quantity = {'A': B(0), 'B': B(0) - B(1), 'C': B(1), 'D': solve(96 - 8 * t, t)[0]}
assert 'empty' in C[n(7)]['D'] and 'switched on' in C[n(7)]['A']
mcq(7, lambda k: quantity[k] == 12, "reasoned: compute each described quantity; only time when B(t)=0 equals 12")
# 8
sols = solve([Eq(x, 7), Eq(y, 3 * x - 8)], [x, y], dict=True)
mcq(8, lambda k: num(8, k) == F(int(sols[0][y])), "solve x=7, y=3x-8")
# 9
e9 = {'A': 12*(7*c+3), 'B': 12*(7*c+24), 'C': 12*(7*c+36), 'D': 12*(72*c+3)}
mcq(9, lambda k: expand(e9[k] - (84*c+36)) == 0, "expand each choice")
# 10
g = {'A': -R(1, 7)*x+5, 'B': 7*x+5, 'C': 7*x-2, 'D': 5*x+7}
mcq(10, lambda k: g[k].coeff(x) == 7 and g[k].subs(x, 0) == 5, "slope 7 and y-intercept 5")
# 11
f = 3*x**2 - 24*x + 21
vx = solve(f.diff(x), x)[0]; mn = f.subs(x, vx)
forms = {'A': (3*x*(x-8)+21, [3, -8, 21]), 'B': (3*(x-1)*(x-7), [3, -1, -7]),
         'C': (3*(x-3)**2-6*x-6, [3, -3, -6, -6]), 'D': (3*(x-4)**2-27, [3, -4, -27])}
mcq(11, lambda k: expand(forms[k][0] - f) == 0 and mn in forms[k][1], f"minimum {mn}; equivalent form showing it literally")
# 12
p = Poly(expand(a*(3*x+2) - 4*x - b*(x+5) - 9*x), x)
s = solve(p.coeffs(), [a, b], dict=True)
assert len(s) == 1
mcq(12, lambda k: num(12, k) == F(str(s[0][a] + s[0][b])), "match coefficients of identity")
# 13
grid(13, [3*6**2 + 10], "S(6)")
# 14: direction vectors perpendicular
mv = {'A': R(-11, 4), 'B': R(-4, 11), 'C': R(4, 11), 'D': R(11, 4)}
mcq(14, lambda k: 4*1 + (-11)*mv[k] == 0, "direction (4,-11) dot (1,m) = 0")
# 15: all totals with each hour in 0..14
totals = {0}
for _ in range(4):
    totals = {s_ + h_ for s_ in totals for h_ in range(15)}
pr = {'A': lambda T: T < 15, 'B': lambda T: T < 19, 'C': lambda T: T < 60, 'D': lambda T: T > 56}
mcq(15, lambda k: all(pr[k](T) for T in totals), "exhaustive totals of four counts each 0..14")
# 16
ys = solve(((x-2)**2 + (y+7)**2 - 49).subs(x, 2), y)
grid(16, [max(ys) - min(ys)], "chord through center")
# 17: C right angle; A,B coords
AC, BC = 9, 40
AB = sqrt(AC**2 + BC**2)
DE, DF, EF = 3*AB, 3*AC, 3*BC
assert DF**2 + EF**2 == DE**2
tv = {'A': R(9, 40), 'B': R(40, 41), 'C': R(40, 27), 'D': R(40, 9)}
mcq(17, lambda k: tv[k] == R(EF, DF), "tan D = EF/DF with scale 3")
# 18
sb = solve(Poly(expand((x+6)*(2*x+3) - (2*x**2 + b*x + 18)), x).coeffs(), b, dict=True)
grid(18, [d[b] for d in sb], "expand and match")
# 19: f from figure: vertex (2,-3), passes (0,1)
A = solve(a*(0-2)**2 - 3 - 1, a)[0]
assert A*(4-2)**2 - 3 == 1 and A*(5-2)**2 - 3 == 6
gg = expand(A*(x-4-2)**2 - 3 + 5)
xv = solve(gg.diff(x), x)[0]; V = (xv, gg.subs(x, xv))
pts = {'A': (-2, 2), 'B': (6, 2), 'C': (6, -8), 'D': (7, 1)}
mcq(19, lambda k: pts[k] == V, "shift graph read from figure")
# 20
sc = solve(Eq(R(8, 10)*R(15, 10)*c - c, 7), c)
grid(20, [v for v in sc if v > 0], "0.8*1.5c - c = 7")
# 21
side = [s_ for s_ in solve(t**2 - 40000, t) if s_ > 0]
grid(21, [s_/50 for s_ in side], "side sqrt(40000) m / 50")
# 22: line through (0,1),(3,3) from figure, shifted down 3
sl = R(3-1, 3-0)
P = [(0, 1-3), (3, 3-3)]
L = {'A': (2, 3, -6), 'B': (2, -3, -12), 'C': (2, -3, 6), 'D': (2, -3, 3)}
mcq(22, lambda k: all(L[k][0]*px + L[k][1]*py == L[k][2] for px, py in P), "shifted points (0,-2),(3,0) satisfy equation")
print(json.dumps(out, indent=1))
