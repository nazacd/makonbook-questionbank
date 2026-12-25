import json
from fractions import Fraction as F
import sympy as sp

out = []
def mcq(i, res, method):
    t = [k for k, v in res.items() if v]
    ans = t[0] if len(t) == 1 else ("none" if not t else "multiple")
    out.append({"qid": f"math-m2-{i:02d}", "answer": ans, "choice_results": res, "method": method})
def grid(i, vals, method):
    a = [str(v) for v in vals]
    out.append({"qid": f"math-m2-{i:02d}", "answer": a[0] if len(a) == 1 else ("none" if not a else "multiple"), "choice_results": None, "all_answers": a, "method": method})
def val(i, choices, ok, method):
    mcq(i, {k: bool(ok(v)) for k, v in choices.items()}, method)
def abcd(*v):
    return dict(zip("ABCD", v))

# 01: figure points read from graph; all satisfy n*cost=24
pts = [(2,12),(4,6),(6,4),(8,3),(12,2),(24,1)]
assert {n*c for n, c in pts} == {24}
n = sp.symbols('n', positive=True)
grid(1, sp.solve(sp.Eq(24/n, 3), n), "graph read: cost=24/n; solve cost=3")

a, b, c, x = sp.symbols('a b c x')
val(2, abcd(5*a*c+3*b*c, 5*a*c+3*b, 8*a*b*c, 15*a*b*c), lambda e: sp.expand(e - c*(5*a+3*b)) == 0, "symbolic equivalence")

def linp(p):
    pts = [(0,20),(10,35),(20,p),(30,65)]
    return len({F(y2-y1)/(x2-x1) for (x1,y1),(x2,y2) in zip(pts, pts[1:])}) == 1
val(3, abcd(F(15), F(85,2), F(45), F(50)), linp, "constant slope across table")

val(4, abcd(16,14,12,8), lambda d: 3*d+6 == 42, "substitute into 3d+6=42")

G = lambda t: 80*(1-F(1,2)**t)
t = sp.symbols('t')
lim = sp.limit(80*(1-sp.Rational(1,2)**t), t, sp.oo)
news = [G(k+1)-G(k) for k in range(10)]
mcq(5, abcd(lim == 80 and all(G(k) < G(k+1) < 80 for k in range(30)),
            G(1) == 80,
            all(d == 80 for d in news),
            all(news[k+1]/news[k] == F(80,100) for k in range(9))), "limit and daily differences of G")

sols = {v for v in range(-1000, 1001) if abs(-4*v) == 52}
val(6, abcd({-208,208},{-48,48},{-13,13},{-13}), lambda s: s == sols, "exhaustive integer search; linear abs value")

val(7, abcd(-7*x+28, -7*x+4, -7*x-28, 7*x-28), lambda f: sp.diff(f, x) == -7 and f.subs(x, 4) == 0, "check slope and x-intercept")

def shifted(f):
    return all(f(F(u,2)-9) == abs(F(u,2))-5 for u in range(-60, 61))
val(8, abcd(lambda v: abs(v-9)-5, lambda v: abs(v+5)-9, lambda v: abs(v+9)+5, lambda v: abs(v+9)-5), shifted, "map points (u,|u|) to (u-9,|u|-5)")

val(9, abcd((1200,200),(1600,400),(800,600),(200,1200)), lambda p: p[0] >= 0 and p[1] >= 0 and F(p[0],2000)+F(p[1],800) <= 1, "graph read: region under (0,800)-(2000,0)")

xv = sp.solve(sp.Eq(5*x+14, 7*x-26), x)[0]
ang = 5*xv+14
val(10, abcd(20,66,94,114), lambda v: v == 180-ang, "corresponding angles equal; supplement")

ks = [k for k in range(1, 100001) if k != 4 and F(48, k-4).denominator == 1]
grid(11, [len(ks)], "search k: (k-4)x=48 with x integer; k=4 has no solution")

times = [78,61,73,44,66,52,41,59,48]
from statistics import median
dec = median(times) - median(sorted(times)[:-2])
val(12, abcd(5,7,11,14), lambda v: v == dec, "compute medians")

L, W = sp.symbols('L W')
S = [s for s in sp.solve([2*L+3*W-72, L*W-210], [L, W], dict=True) if s[L] > 0 and s[W] > 0 and s[L] > 2*s[W]]
val(13, abcd(10,14,15,21), lambda v: any(s[L] == v for s in S), "solve 2L+3W=72, LW=210, L>2W")

cost = lambda h: 3 + 4*(h-1)
val(14, abcd(*[lambda h, k=k: 12*h+k for k in (10,6,3,2)]), lambda f: all(f(h) == cost(h)+cost(2*h+1) for h in range(1,50)), "test expression for h=1..49")

use = F(44-34, 8-3)
val(15, abcd(F(1,2),F(5,4),F(2),F(10)), lambda v: 44-v*(8-3) == 34, "linear rate")

area = 2*(3+2)*F(5,2) - 4*F(3,2)
val(16, abcd(F(19,2),F(19),F(47,2),F(31)), lambda v: v == area, "four walls minus four windows")

per = 5+6+sp.sqrt(25+36)
val(17, abcd(sp.sqrt(11), sp.sqrt(61), sp.Integer(11), sp.Integer(61)), lambda k: sp.simplify(11+k-per) == 0, "Pythagorean hypotenuse")

speed = F(48*25, 18*60)
val(18, abcd(F(45,2),F(45),F(90),F(180)), lambda s: speed*s == 100, "constant speed")

B, r = sp.symbols('B r', real=True)
bs = []
for s in sp.solve([3*r**2-B*r+20, 3*(r+sp.Rational(7,3))**2-B*(r+sp.Rational(7,3))+20], [r, B], dict=True):
    if s[B].is_positive: bs.append(s[B])
bs = sorted(set(bs))
for v in bs:
    rr = sorted(sp.solve(3*x**2-v*x+20, x)); assert rr[1]-rr[0] == sp.Rational(7,3)
grid(19, bs, "solve both roots r, r+7/3 with b>0")

rim = sp.solve(2*sp.pi*x - sp.Rational(150,360)*2*sp.pi*12, x)[0]
val(20, abcd(12,10,7,5), lambda v: v == rim, "arc length equals rim circumference")

s, h = sp.symbols('s h')
grid(21, [sp.solve([s-16-(h-8), s+h-50], [s, h])[s]], "masses equal after 8 hours")

sol = sp.solve(sp.Rational(45,100)*(a+b)-sp.Rational(120,100)*b, a)[0]
grid(22, [sp.simplify(100*(sol-b)/(sol+b))], "solve a in terms of b")

print(json.dumps(out, indent=1))
