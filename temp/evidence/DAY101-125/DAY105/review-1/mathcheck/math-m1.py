import json, math
from fractions import Fraction as F
import sympy as sp
import numpy as np
from scipy.optimize import fsolve

out = []
x, y, t = sp.symbols('x y t', real=True)
R = sp.Rational

def mcq(n, res, method):
    good = [k for k, v in res.items() if v]
    ans = good[0] if len(good) == 1 else ('none' if not good else 'multiple')
    out.append({"qid": "math-m1-%02d" % n, "answer": ans, "choice_results": {k: bool(v) for k, v in res.items()}, "method": method})

def grid(n, vals, method):
    s = [str(v) for v in vals]
    out.append({"qid": "math-m1-%02d" % n, "answer": s[0] if len(s) == 1 else ('none' if not s else 'multiple'), "choice_results": None, "all_answers": s, "method": method})

def eq(ch, v):
    return {k: sp.simplify(c - v) == 0 for k, c in ch.items()}

def abcd(*v):
    return dict(zip("ABCD", v))

# 1
tab = {'Wool': 48, 'Cotton': 18, 'Linen': 6, 'Silk': 8}
assert sum(tab.values()) == 80
p = F(sum(v for k, v in tab.items() if k != 'Wool'), 80)
mcq(1, {k: v == p for k, v in abcd(F(2,5), F(3,5), F(2,3), F(3,4)).items()}, "count non-wool over 80")

# 2: lines y=0 and y=h, A=(0,0), B=(d,h); bisectors on side s
def P_of(d, h, s):
    A = np.array([0.0, 0.0]); B = np.array([d, h]); u = np.array([s, 0.0])
    ab = (B - A) / np.linalg.norm(B - A)
    va = ab + u; vb = -ab + u
    a, b = np.linalg.solve(np.column_stack([va, -vb]), B - A)
    P = A + a * va
    return np.linalg.norm(P - A), np.linalg.norm(P - B)
hs = set()
rng = np.random.default_rng(1)
for s in (1, -1):
    for _ in range(300):
        g = [rng.uniform(-30, 30), rng.uniform(1, 30)]
        f = lambda v: [P_of(v[0], v[1], s)[0] - 15, P_of(v[0], v[1], s)[1] - 20]
        try:
            sol, info, ier, msg = fsolve(f, g, full_output=True, xtol=1e-13)
            if ier == 1 and sol[1] > 0 and abs(sol[0]) > 1e-6 and max(map(abs, f(sol))) < 1e-8:
                hs.add(round(float(sol[1]), 6))
        except np.linalg.LinAlgError:
            pass
assert hs
mcq(2, {k: any(abs(h - c) < 1e-5 for h in hs) for k, c in abcd(24, 20, 17.5, 12).items()}, "numeric coordinate model with angle bisectors; distances found: %s" % sorted(hs))

# 3: figure points (0,10),(4,2)
g = lambda z: 10 + R(2 - 10, 4) * z
fx = g(x - 2) - 1
assert sp.expand(fx.subs(x, x + 2) + 1 - g(x)) == 0
mcq(3, {k: fx.subs(x, c) == 0 for k, c in abcd(R(5,2), R(13,2), 7, R(15,2)).items()}, "f(x)=g(x-2)-1 from figure points")

# 4
mcq(4, {k: all(abs(v ** (m / n) - v ** (3 / 7)) < 1e-12 for v in (0.3, 2.0, 5.0, 11.0)) for k, (m, n) in abcd((3,4), (4,7), (7,3), (3,7)).items()}, "test t^(m/n)=t^(3/7) on several t")

# 5
grid(5, sp.solve(R(24,10) * x - 18, x), "solve 2.4h=18")

# 6
net = (5*x**2 + 4*x + 9) - (2*x**2 - 7*x + 3)
mcq(6, eq(abcd(3*x**2-3*x+6, 3*x**2-3*x+12, 3*x**2+11*x+6, 7*x**2-3*x+12), net), "inflow minus outflow")

# 7
mcq(7, {k: c - 3*1800 == 18600 for k, c in abcd(24000, 20400, 16800, 13200).items()}, "value after 3 years must be 18600")

# 8
par = (x + 6)**2 + 5
I = set(sp.solveset(par, x, sp.S.Reals))
mcq(8, abcd(I == {-6}, I == set(), I == {5}, I == {-6, 5}), "real roots of (x+6)^2+5")

# 9
grid(9, sp.solve(7*x - 3*12 - 20, x), "substitute y=12")

# 10
mcq(10, {k: (c - 9)*(c + 4) == 0 for k, c in abcd(-9, 4, 9, 36).items()}, "substitute each choice")

# 11: D origin, A=(-8,0), C=(18,0), B=(0,b)
b = sp.symbols('b', positive=True)
bs = sp.solve((-8)*18 + b*b, b)  # BA.BC = 0
areas = {R(1,2) * 26 * v for v in bs}
mcq(11, {k: areas == {c} for k, c in abcd(156, 169, 312, 338).items()}, "BA.BC=0 gives BD, area = AC*BD/2")

# 12
grid(12, [F(10 - 4, 9 - (-6))], "slope formula")

# 13: square (0,0),(15,0),(15,15); half across diagonal
area = abs(sp.Matrix([[15, 15], [0, 15]]).det()) / 2
mcq(13, {k: c == area for k, c in abcd(R(225,4), 60, R(225,2), 225).items()}, "half the square by shoelace")

# 14
mcq(14, {k: F(600, c) == 15 for k, c in abcd(9000, 585, 400, 40).items()}, "600/r=15")

# 15
m = next(n for n in range(0, 1000) if F(3,2)*n > 8 + F(9,10)*n)
grid(15, [m], "exhaustive search of whole minutes")

# 16
grid(16, [r for r in sp.solve((x - 9)*(x + 2), x) if r > 0], "positive root")

# 17: M = 7a+5ab
a, bb = sp.symbols('a bb', positive=True)
M = 7*a + 5*a*bb
Ms = sp.Symbol('M')
ch = abcd(Ms/(12*bb), (Ms - 5*bb)/7, Ms - 7 - 5*bb, Ms/(7 + 5*bb))
mcq(17, {k: sp.simplify(c.subs(Ms, M) - a) == 0 for k, c in ch.items()}, "substitute M=7a+5ab into each choice")

# 18
sl = R(5 - 1, 3 - (-3))
mcq(18, eq(abcd(R(-2,3), R(2,3), R(3,2), R(3)), sl), "slope from figure points")

# 19
Pf = lambda z: -5*(z - 4)*(z - 20)
grd = [F(i, 10) for i in range(0, 301)]
A = min(grd, key=Pf) == 4 and max(grd, key=Pf) == 20
B = False  # x is ticket price, not number of tickets
C = all(Pf(z) < 0 for z in grd if 4 < z < 20)
D = [z for z in grd if Pf(z) == 0] == [4, 20]
mcq(19, abcd(A, B, C, D), "reasoned: zeros of P are ticket prices giving zero profit; A and C tested numerically, B wrong variable")

# 20
ar = R(135, 360) * sp.pi * R(24, 2)**2
mcq(20, eq(abcd(9*sp.pi, 54*sp.pi, 90*sp.pi, 216*sp.pi), ar), "sector area, radius 12")

# 21
s = sp.solve([9*x + 4*y - 47, 2*x + 7*y - 19], [x, y])
grid(21, [(s[x] + s[y]) / 2], "solve system, average")

# 22
Z = set(sp.solveset(3*x**3 - 48*x, x, sp.S.Reals))
mcq(22, {k: Z == c for k, c in abcd({4}, {-4, 4}, {-4, 0, 4}, {-16, 0, 16}).items()}, "all real zeros")

print(json.dumps(out, indent=1))
