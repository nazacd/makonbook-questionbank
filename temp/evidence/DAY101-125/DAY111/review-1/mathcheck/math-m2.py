import json, math
from fractions import Fraction as F
import sympy as sp

out = []
def mcq(n, tests, method):
    true = [k for k, v in tests.items() if v]
    ans = true[0] if len(true) == 1 else ("none" if not true else "multiple")
    out.append({"qid": "math-m2-%02d" % n, "answer": ans,
                "choice_results": {k: bool(v) for k, v in tests.items()}, "method": method})
def grid(n, vals, method):
    vals = [str(v) for v in vals]
    ans = vals[0] if len(vals) == 1 else ("none" if not vals else "multiple")
    out.append({"qid": "math-m2-%02d" % n, "answer": ans, "choice_results": None,
                "all_answers": vals, "method": method})

x, y, d, t, h, b, c = sp.symbols('x y d t h b c', real=True)

mcq(1, {k: F(2)*v/5 + v/10 == 7 for k, v in {"A": F(70), "B": F(35), "C": F(14), "D": F(7, 2)}.items()},
    "substitute each x into 2x/5 + x/10 = 7")

mcq(2, {k: 16 + v == 20 for k, v in {"A": 36, "B": 25, "C": 20, "D": 4}.items()},
    "percentage-point change: 16 + v = 20")

A = lambda d: F(6, 10)*d + 9
B = lambda d: F(9, 10)*d + 9
a0, b0 = A(0), B(0)
ra, rb = A(1)-A(0), B(1)-B(0)
mcq(3, {"A": a0 > b0 and rb > ra, "B": b0 > a0 and ra == rb, "C": a0 == b0 and rb > ra, "D": a0 == b0 and ra > rb},
    "compare values at d=0 and daily rates of both linear models")

mcq(4, {k: v > 0 and F(4500)/v**2 == 20 for k, v in {"A": F(300), "B": F(225), "C": F(225, 2), "D": F(15)}.items()},
    "substitute each d into 4500/d^2 = 20 with d>0")

f5 = lambda v: F(2, 100)*(v-30)**2 + 3
vals = [f5(F(i, 100)) for i in range(0, 6001)]
crit = sp.solve(sp.diff(sp.Rational(2, 100)*(x-30)**2+3, x), x)
m = min(vals + [f5(F(int(crit[0])))])
mcq(5, {k: v == m for k, v in {"A": 30, "B": 21, "C": 3, "D": 0}.items()},
    "exact minimum on [0,60] by grid search and vertex")

# points read from figure: (0,-2), (2,3), (4,8)
pts = [(0, -2), (2, 3), (4, 8)]
slope = F(pts[1][1]-pts[0][1], pts[1][0]-pts[0][0])
assert all(F(py) == slope*px + pts[0][1] for px, py in pts)
grid(6, [slope*8 + pts[0][1]], "line through figure points (0,-2),(2,3),(4,8), evaluated at 8")

# count tiles by placing them on the shelf grid
count = sum(1 for i in range(0, 72, 12) for j in range(0, 48, 12) if i+12 <= 72 and j+12 <= 48)
assert count*144 == 72*48
mcq(7, {k: v == count for k, v in {"A": 24, "B": 20, "C": 10, "D": 6}.items()},
    "count 12x12 tiles tiling a 72x48 rectangle")

g = lambda v: 4*abs(v-7) + 15 - (abs(7-v) + 9)
# LHS-RHS = 3|x-7| + 6; solve on both branches
sols = set()
for s in (1, -1):
    for r in sp.solve(4*s*(x-7)+15 - (s*(x-7)+9), x):
        if g(r) == 0: sols.add(r)
grid_pts = [F(i, 10) for i in range(-2000, 2001)]
zeros = [v for v in grid_pts if g(v) == 0]
allz = len(zeros) == len(grid_pts)
mcq(8, {"A": not sols and not zeros, "B": sols == {5} and zeros == [5], "C": sols == {5, 9} and zeros == [5, 9], "D": allz},
    "piecewise solve plus numeric search: LHS-RHS = 3|x-7|+6 > 0")

up = F(72, 10)/3; down = F(72, 10)/F(45, 10); rest = F(48, 60)
avg = F(144, 10)/(up+down+rest)
mcq(9, {k: v == avg for k, v in {"A": F(9, 2), "B": F(15, 4), "C": F(18, 5), "D": F(3)}.items()},
    "total distance / total time including rest")

height = F(5, 12)*24
mcq(10, {k: F(v, 24) == F(5, 12) for k, v in {"A": 26, "B": 17, "C": 10, "D": 5}.items()},
    "tan = height/24 = 5/12")

# reflect B over line PQ (P origin, PB along +x, PQ at -64 degrees)
th = math.radians(-64)
u = (math.cos(th), math.sin(th))
Bv = (1.0, 0.0)
dot = Bv[0]*u[0] + Bv[1]*u[1]
Bp = (2*dot*u[0]-Bv[0], 2*dot*u[1]-Bv[1])
ang = math.degrees(math.acos(-Bp[0]/math.hypot(*Bp)))  # angle with PA = (-1,0)
assert Bp[1] < 0
mcq(11, {k: abs(v-ang) < 1e-9 for k, v in {"A": 52, "B": 64, "C": 116, "D": 128}.items()},
    "reflect ray PB over crease at 64 degrees, measure angle with PA (figure labels checked)")

hs = {"A": 26 - sp.Rational(2, 3)*t, "B": 26 - sp.Rational(3, 2)*t, "C": 26 - 3*t, "D": 26 - 6*t}
mcq(12, {k: e.subs(t, 0) == 26 and all(e.subs(t, s+2)-e.subs(t, s) == -3 for s in range(0, 15)) for k, e in hs.items()},
    "h(0)=26 and drop of 3 cm per 2 h")

a, bb, cc = sp.symbols('a bb cc')
P = lambda v: a*v**2 + bb*v + cc
s = sp.solve([P(9)-392, P(13)-488, P(21)-392], [a, bb, cc], dict=True)[0]
p24 = P(24).subs(s)
mcq(13, {k: v == p24 for k, v in {"A": 149, "B": 257, "C": 272, "D": 356}.items()},
    "fit quadratic to the three table points, evaluate at 24")

N = lambda m: 350*sp.Integer(2)**(sp.Rational(m, 48) if isinstance(m, int) else m/48)
four = sp.Integer(2)**sp.Rational(240, 48)
forms = {"A": (32, h/4), "B": (2, 5*h/4), "C": (10, h/4), "D": (32, 4*h)}
res = {}
for k, (base, ex) in forms.items():
    equiv = all(abs(float(350*base**ex.subs(h, v) - 350*sp.Integer(2)**sp.Rational(60*v, 48))) < 1e-6*float(350*2**(1.25*v)) for v in [0, sp.Rational(1, 2), 1, 2, 4, 8])
    res[k] = equiv and base == four
mcq(14, res, "expression must equal N(60h) and have base equal to 4-hour growth factor 2^5=32")

slope = sp.Rational(2-17, 6+4)
cs = sp.solve(sp.Eq(c-17, slope*(c+4)), c)
grid(15, cs, "collinearity: (c,c) on line through the two points")

mcq(16, {"A": False, "B": True, "C": False, "D": False},
    "reasoned: only a simple random sample from the whole day's production gives every flashlight an equal chance; A, C, D restrict or self-select the sample")

k = (sp.pi*sp.Rational(14, 2)**2 - sp.pi*sp.Rational(12, 2)**2)*20/sp.pi
grid(17, [sp.simplify(k)], "annulus area (radii 7, 6 from figure) times length 20, divided by pi")

orig = (6*x**3-21*x**2+10*x-35)/(4*x**2-49)
ch = {"A": (3*x**2+5)/(2*x-7), "B": (3*x**2-5)/(2*x+7), "C": (3*x**2+7)/(2*x+5), "D": (3*x**2+5)/(2*x+7)}
mcq(18, {k: sp.cancel(orig-e) == 0 for k, e in ch.items()}, "symbolic difference cancels to zero")

mcq(19, {k: 2500*(1+v/100)**2 == 2916 for k, v in {"A": F(108, 100), "B": F(8), "C": F(832, 100), "D": F(1664, 100)}.items()},
    "substitute each r into 2500(1+r/100)^2 = 2916 exactly")

sol = sp.solve([8*x+3*y-47, 3*x-2*y-12], [x, y], dict=True)
grid(20, [(s_[x]+s_[y])/2 for s_ in sol], "solve linear system, average p and q")

# min of 3x^2+bx+c is c - b^2/12 = -75
xv = -b/6
cval = sp.solve(sp.Eq((3*x**2+b*x+c).subs(x, xv), -75), c)[0]
dists = set()
for bv in [-50, -7, 0, 1, 12, 33]:
    r = sp.solve(3*x**2+bv*x+cval.subs(b, bv), x)
    dists.add(sp.nsimplify(sp.simplify(abs(r[0]-r[1]))))
grid(21, sorted(dists), "c from minimum -75, root distance for several b")

sides = [n for n in range(3, 100001) if F(180*(n-2), n) - F(360, n) == 144]
grid(22, sides, "exhaustive search over n for interior - exterior = 144")

print(json.dumps(out, indent=1))
