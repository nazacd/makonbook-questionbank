import json, statistics
from fractions import Fraction as F
import sympy as sp

items = json.load(open('/home/user/makonbook-questionbank/work/DAY125/in/mathcheck/math-m2.json'))
ids = [q['qid'] for q in items]
out = []
x, y, a, b, n, h, k, t, w, A, B, c, r, s = sp.symbols('x y a b n h k t w A B c r s')

def mc(q, res, method):
    hits = [l for l, v in res.items() if v]
    ans = hits[0] if len(hits) == 1 else ('none' if not hits else 'multiple')
    out.append(dict(qid=q, answer=ans, choice_results=res, method=method))

def grid(q, vals, method):
    vals = sorted(set(vals), key=float)
    ss = [str(v) for v in vals]
    ans = ss[0] if len(ss) == 1 else ('none' if not ss else 'multiple')
    out.append(dict(qid=q, answer=ans, choice_results=None, all_answers=ss, method=method))

def test(d, pred):
    return {l: bool(pred(v)) for l, v in d.items()}

def vals(**kw):
    return {l: sp.nsimplify(v, rational=True) for l, v in kw.items()}

# 01: f(x)=3.5x+c
d = sp.expand((F(7,2)*11 + c) - (F(7,2)*5 + c))
mc(ids[0], test(vals(A=56, B=21, C=6, D='3.5'), lambda v: v == d), 'f=7x/2+c, difference')
# 02: simulate volunteers one by one
ex = {'A': n*h+2*n+5*h+10, 'B': n*h+5*n+2*h+10, 'C': n*h+2*n+5*h+7, 'D': n*h+10}
mc(ids[1], {l: all(e.subs({n: i, h: j}) == sum(j+2 for _ in range(i+5)) for i in range(1, 15) for j in range(1, 10)) for l, e in ex.items()}, 'sum hours per volunteer over a grid of n,h')
# 03: greatest width with perimeter <=172
mc(ids[2], {l: (2*(34+v) <= 172 and 2*(34+v+F(1, 10**9)) > 172) for l, v in dict(A=138, B=104, C=69, D=52).items()}, 'feasible and maximal width')
# 04
mc(ids[3], test(vals(A=3, B='2.25', C='1.5', D='1.125'), lambda v: sp.pi*(v/2)**2 == sp.Rational(9, 4)*sp.pi), 'pi(d/2)^2 = 9pi/4')
# 05
mc(ids[4], {l: v*v == 196 for l, v in dict(A=98, B=49, C=28, D=14).items()}, 'n^2=196, n>0')
# 06: line read from figure through (0,3),(10,18)
m = F(18-3, 10-0)
grid(ids[5], [(m*8+3) - (m*2+3)], 'figure: best-fit line through (0,3),(10,18)')
# 07
mc(ids[6], test(vals(A='148.6', B=80, C='70.2', D='33.8'), lambda v: v*sp.Rational(65, 100) == 52), '0.65*before=52')
# 08
W = F(646, 34); border = (34+6)*(W+6) - 646
mc(ids[7], {l: v == border for l, v in dict(A=354, B=318, C=168, D=159).items()}, 'film area minus screen area')
# 09
bs = sp.solve(a*(12-5)+b, b)[0]
sols = sp.solve(a*(3*x-1)+2*bs, x)
assert len(sols) == 1
mc(ids[8], test({'A': sp.Rational(8, 3), 'B': 4, 'C': 5, 'D': sp.Rational(25, 3)}, lambda v: v == sols[0]), 'b=-7a, solve for x with a != 0')
# 10: A=(0,0), T=(0,w), B=(120,0), F=(84,0), C=(120,-30)
def collinear(v):
    C, Fp, T = sp.Point(120, -30), sp.Point(84, 0), sp.Point(0, v)
    return sp.Point.is_collinear(C, Fp, T)
mc(ids[9], {l: collinear(v) for l, v in dict(A=100, B=84, C=78, D=70).items()}, 'C,F,T collinear in coordinates')
# 11
sol = sp.solve([sp.Eq(B+30, 2*(A-30)), sp.Eq(A+15, 3*(B-15))], [A, B], dict=True)
assert len(sol) == 1 and sol[0][A] > 30 and sol[0][B] > 15
mc(ids[10], {l: v == sol[0][A]-sol[0][B] for l, v in dict(A=9, B=15, C=24, D=42).items()}, 'solve two transfer equations')
# 12
mc(ids[11], {l: (5*v-45 == 0) for l, v in dict(A=-9, B=-4, C=9, D=45).items()}, 'x excluded where denominator is zero')
# 13
ts = [v for v in sp.solve(5*t - (150 - t**2), t) if 0 <= v <= 12]
grid(ids[12], [5*v for v in ts], 'solve 5t=150-t^2 on [0,12]')
# 14
kv = sp.solve((3*x**2+k*x-40).subs(x, 5), k)
grid(ids[13], [sp.limit((3*x**2+v*x-40)/(x-5), x, 5) for v in kv], 'numerator vanishes at 5; limit')
# 15
slope = F(-2-8, 9+6)
line = y - 8 - sp.Rational(slope.numerator, slope.denominator)*(x+6)
rv = sp.solve(line.subs(y, 0), x)[0]; sv = sp.solve(line.subs(x, 0), y)[0]
mc(ids[14], {l: v == rv+sv for l, v in dict(A=2, B=4, C=6, D=10).items()}, 'intercepts of line through the two points')
# 16
hf = lambda u: 5*2**u
nv = sp.simplify((hf(c+3)-hf(c))/hf(c-1))
assert not nv.free_symbols
grid(ids[15], [nv], '(h(c+3)-h(c))/h(c-1)')
# 17: corners of the roof
u = sp.Matrix([sp.Rational(12, 5), 0, sp.Rational(21, 10)-sp.Rational(31, 10)]); v_ = sp.Matrix([0, 5, 0])
area = u.cross(v_).norm()
mc(ids[16], test(vals(A=12, B=13, C='15.5', D=17), lambda v: v == area), 'cross product of roof edge vectors')
# 18
ss = [v for v in sp.solve(sp.Eq(5/(x-3), (x+6)/14), x) if v != 3]
assert len(ss) == 2
grid(ids[17], [max(ss)-min(ss)], 'solve rational equation, difference of roots')
# 19: lines read from figure
def through(p, q):
    return lambda X: p[1] + F(q[1]-p[1], q[0]-p[0])*(X-p[0])
f, g = through((-4, 5), (1, 0)), through((-3, 0), (0, 3))
pts = [F(i, 8) for i in range(-400, 401)]
conds = {'A': lambda X: X > 2, 'B': lambda X: X > -1, 'C': lambda X: X < -1, 'D': lambda X: X < 2}
mc(ids[18], {l: all((f(X) > g(X)) == p(X) for X in pts) for l, p in conds.items()}, 'figure lines; compare solution set on fine grid')
# 20
expr = sp.expand(2*x**2+2*y**2-12*x+32*y-96)/2
cx = -expr.coeff(x, 1)/2; cy = -expr.coeff(y, 1)/2
R = sp.sqrt(cx**2+cy**2-expr.subs({x: 0, y: 0}))
assert sp.expand((x-cx)**2+(y-cy)**2-R**2-expr) == 0
dist = sp.sqrt((18-cx)**2+cy**2)
grid(ids[19], [abs(dist-R)], 'distance to center minus radius')
# 21
net = 30*12 - 120
mc(ids[20], {l: v*net == 7200 for l, v in dict(A=30, B=20, C=15, D=10).items()}, 'net removal 240 per day')
# 22
vs = [4, 7, 10, 13, 16]
DA = sum([[v]*f_ for v, f_ in zip(vs, [2, 3, 8, 3, 2])], [])
DB = sum([[v]*f_ for v, f_ in zip(vs, [5, 3, 2, 3, 5])], [])
assert len(DA) == len(DB) == 18
ma, mb = F(sum(DA), 18), F(sum(DB), 18)
va, vb = statistics.pvariance(list(map(F, DA))), statistics.pvariance(list(map(F, DB)))
mc(ids[21], {'A': ma == mb and va == vb, 'B': ma == mb and vb > va, 'C': ma == mb and va > vb, 'D': mb > ma and vb > va}, 'exact mean and variance')
print(json.dumps(out, indent=1))
