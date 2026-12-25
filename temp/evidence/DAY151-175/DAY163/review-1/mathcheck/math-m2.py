import json, math
from fractions import Fraction as F
import sympy as sp

res = []
def mcq(q, checks, method):
    cr = {k: bool(v) for k, v in checks.items()}
    t = [k for k, v in cr.items() if v]
    a = t[0] if len(t) == 1 else ("none" if not t else "multiple")
    res.append({"qid": "math-m2-%02d" % q, "answer": a, "choice_results": cr, "method": method})
def grid(q, vals, method):
    vals = [str(v) for v in vals]
    a = vals[0] if len(vals) == 1 else ("none" if not vals else "multiple")
    res.append({"qid": "math-m2-%02d" % q, "answer": a, "choice_results": None, "all_answers": vals, "method": method})
L = "ABCD"

# 1: C(n)=940+13n at n=80 is the total charge for 80 yearbooks
C = lambda n: 940 + 13*n
v = C(80)
mcq(1, {"A": v == F(C(80), 80), "B": v == 13*80, "C": C(v) == 80, "D": v == C(80)},
    "reasoned: evaluate C(80) and compare with the quantity each choice describes")

# 2
sums = {sum(range(s, s+5)) for s in range(-1000, 1000) if sorted(range(s, s+5))[2] == -23}
mcq(2, {k: sums == {x} for k, x in zip(L, [-23, -92, -105, -115])}, "enumerate 5 consecutive integers with median -23")

# 3: coordinates of regular n-gon, exact condition (n-3)*180/n = 153
def acd(n):
    P = [(math.cos(2*math.pi*i/n), math.sin(2*math.pi*i/n)) for i in range(4)]
    A, _, Cc, D = P
    u = (A[0]-Cc[0], A[1]-Cc[1]); w = (D[0]-Cc[0], D[1]-Cc[1])
    return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
grid(3, [n for n in range(4, 5000) if abs(acd(n)-153) < 1e-7], "numeric search over regular n-gons using vertex coordinates")

# 4
x, k = sp.symbols("x k")
sol = sp.solve(sp.Poly(sp.together(sp.Rational(7)/x + sp.Rational(4, 3)/x - k/(3*x)).as_numer_denom()[0], x).coeffs(), k, dict=True)
grid(4, [s[k] for s in sol], "identity in x: solve numerator coefficients for k")

# 5: graph read: (0,36),(4,24),(8,12)
f = lambda t: 36 - 3*t
assert f(4) == 24 and f(8) == 12
mcq(5, {"A": f(0)-f(1) == 36, "B": f(0) == 36, "C": f(36) == 0, "D": f(8) == 36},
    "reasoned: y-intercept is depth at x=0 (high tide); graph read from figure")

# 6
c = sp.Symbol("c")
mcq(6, {k_: F(18, 10)*x_ + 32 == 95 for k_, x_ in zip(L, [35, 63, 127, 203])}, "substitute each choice into F=1.8C+32")

# 7
grid(7, sp.solve([a_**2 + c - b_ for a_, b_ in [(2, -7), (5, 14), (6, 25)]], [c], dict=True) and
     [d[c] for d in sp.solve([a_**2 + c - b_ for a_, b_ in [(2, -7), (5, 14), (6, 25)]], [c], dict=True)],
     "solve all three table equations for c")

# 8
mcq(8, {k_: sp.pi*r*r*sp.Rational(40, 360) == 36*sp.pi for k_, r in zip(L, [6, 18, 36, 162])}, "sector area with each radius")

# 9
area = 18**2 - sp.pi*sp.Rational(18, 2)**2
mcq(9, {k_: sp.simplify(e - area) == 0 for k_, e in zip(L, [324-81*sp.pi, 324-18*sp.pi, 324-9*sp.pi, 81*sp.pi])},
    "square area minus inscribed circle area")

# 10
mcq(10, {k_: 16 + 8*a + 4*b >= 84 and a + b <= 11 for k_, (a, b) in zip(L, [(4, 9), (5, 6), (7, 3), (8, 4)])},
    "check both inequalities for each purchase")

# 11
grid(11, [int(F(55, 100)*n) for n in range(1, 100000)
          if (F(55, 100)*n).denominator == 1 and (F(30, 100)*n).denominator == 1 and n - F(85, 100)*n == 24],
     "search total membership")

# 12: 80*(1/2)^x = 5*2^x  <=>  4^x = 16
a = sp.Symbol("a", real=True)
xs = sp.solve(sp.Eq(a*sp.log(4), sp.log(16)), a)
xs = [sp.nsimplify(sp.simplify(sp.expand_log(t, force=True))) for t in xs]
assert all(80*sp.Rational(1, 2)**t == 5*2**t for t in xs)
grid(12, [5*2**t for t in xs], "solve intersection (4^x=16) and verify on both curves")

# 13
top = 38 + 4
mcq(13, {k_: v_ == top for k_, v_ in zip(L, [34, 38, 40, 42])}, "upper end of estimate plus margin of error")

# 14
X = sp.Symbol("X")
def nsol(av):
    s = set()
    for sign in (1, -1):
        eq = sp.expand(sign*(X-3) - av*X - 1)
        if eq == 0: return 99
        for r in sp.solve(eq, X):
            if abs(r-3) == av*r+1: s.add(r)
    return len(s)
mcq(14, {k_: nsol(v_) == 0 for k_, v_ in zip(L, [sp.Rational(-1, 2), sp.Rational(-1, 4), 1, 2])},
    "solve both absolute-value branches and verify roots")

# 15: count tiles in the 8-neighbourhood border of a 1xn row
def white(n):
    blue = {(i, 0) for i in range(n)}
    return len({(i+dx, j+dy) for i, j in blue for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - blue)
assert [white(n) for n in (1, 2, 3)] == [8, 10, 12]
mcq(15, {k_: all(g(n) == white(n) for n in range(1, 200)) for k_, g in
         zip(L, [lambda n: n+7, lambda n: 2*n+6, lambda n: 2*n+8, lambda n: 8*n])}, "simulate border tiles for n=1..199")

# 16
s = sp.Symbol("s")
grid(16, [r+20 for r in sp.solve(s*(s+20)/2 - 400, s) if r > 0], "solve s(s+20)/2=400, positive root")

# 17
h = lambda t: -F(1, 2)*abs(t-12) + 10
pts = [F(i, 10) for i in range(241)]
d = max(map(h, pts)) - min(map(h, pts))
mcq(17, {k_: d == v_ for k_, v_ in zip(L, [12, 10, 6, 4])}, "max minus min on [0,24]")

# 18
g = lambda t: 1 + F(3, 6)*(t-4)
assert g(10) == 4
mcq(18, {k_: g(v_) == 0 for k_, v_ in zip(L, [F(2), F(1, 2), F(-1), F(-2)])}, "evaluate linear f at each choice")

# 19
P, R, n = sp.symbols("P R n")
val = P - (P-R)*n/10
ch = [P*n/10 + R*(1-n/10), P*(1-n/10) + R*n/10, P*(1-n/10) - R*n/10, P*(1-n/10) + R]
mcq(19, {k_: sp.expand(e - val) == 0 for k_, e in zip(L, ch)}, "symbolic equivalence")

# 20
roots = {-5+sp.sqrt(13), -5-sp.sqrt(13)}
y = sp.Symbol("y")
mcq(20, {k_: set(sp.solve(y**2+10*y+v_, y)) == roots for k_, v_ in zip(L, [38, 13, 12, -12])}, "solve quadratic with each c")

# 21
X, Y, A = sp.symbols("X Y A")
sols = sp.solve([X+2*Y-5*A, 3*X-Y-A, Y-X-4], [X, Y, A], dict=True)
assert len(sols) == 1
tot = sols[0][X] + sols[0][Y]
mcq(21, {k_: tot == v_ for k_, v_ in zip(L, [4, 8, 12, 20])}, "solve the three equations for x,y,a")

# 22: build triangle with angle BAC, angle C=47, measure angle AMN from coordinates
def amn(Adeg):
    Bdeg = 180 - 47 - Adeg
    if Bdeg <= 0: return None
    c_ = math.sin(math.radians(47)); b_ = math.sin(math.radians(Bdeg))
    Ap = (0, 0); Bp = (c_, 0); Cp = (b_*math.cos(math.radians(Adeg)), b_*math.sin(math.radians(Adeg)))
    M = (Bp[0]/2, 0); N = (Cp[0]/2, Cp[1]/2)
    u = (Ap[0]-M[0], Ap[1]-M[1]); w = (N[0]-M[0], N[1]-M[1])
    return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
def ok(v_):
    m = amn(v_)
    return m is not None and abs(m-58) < 1e-9
mcq(22, {k_: ok(v_) for k_, v_ in zip(L, [17, 37.5, 64, 75])}, "construct triangle for each angle A and measure angle AMN")

print(json.dumps(res, indent=1, default=str))
