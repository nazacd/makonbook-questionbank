import json, math, statistics
from fractions import Fraction as F
import sympy as sp

out = []
def mcq(n, res, method):
    t = [k for k, v in res.items() if v]
    ans = t[0] if len(t) == 1 else ("none" if not t else "multiple")
    out.append({"qid": f"math-m1-{n:02d}", "answer": ans, "choice_results": {k: bool(v) for k, v in res.items()}, "method": method})
def grid(n, vals, method):
    s = [str(v) for v in vals]
    ans = s[0] if len(s) == 1 else ("none" if not s else "multiple")
    out.append({"qid": f"math-m1-{n:02d}", "answer": ans, "choice_results": None, "all_answers": s, "method": method})

x, p, h, e, V, d = sp.symbols("x p h e V d", real=True)

v = F(1250 - 450, 1250) * 100
mcq(1, {k: c == v for k, c in dict(A=36, B=45, C=55, D=64).items()}, "(1250-450)/1250*100 exact")

total = sum((p * sp.Rational(6, 5) - 2) for _ in range(5))
mcq(2, {k: sp.simplify(c - total) == 0 for k, c in dict(A=p - 10, B=6*p - 10, C=6*p - 2, D=6*p - 12).items()}, "symbolic sum of 5 jars at 1.2p-2")

mcq(3, {k: 23 - 7*a == b for k, (a, b) in dict(A=(-5, 4), B=(4, -5), C=(4, 51), D=(4, -51)).items()}, "substitute each point")

fs = dict(A=lambda h: h - 34, B=lambda h: h + 34, C=lambda h: 34 - h, D=lambda h: 34*h)
mcq(4, {k: all(f(i) == 34 - i for i in range(35)) for k, f in fs.items()}, "exhaust h=0..34 with e=34-h")

grid(5, [12 * F(11, 2) * 6], "l*w*h exact")

grid(6, sp.solve(sp.Eq((7*x + 4) + (4*x + 11), 180), x), "linear pair sums to 180")

grid(7, [statistics.median([F(a) for a in [31, 12, 27, 9, 40, 18, 23, 15]])], "exact median")

fs = dict(A=x / sp.Rational(5, 4), B=x - sp.Rational(5, 4), C=x + sp.Rational(5, 4), D=sp.Rational(5, 4) * x)
mcq(8, {k: all(f.subs(x, i) == i * sp.Rational(5, 4) for i in range(0, 20)) for k, f in fs.items()}, "compare with 1.25 km per cm for many x")

base = sp.solveset(sp.Eq(6*x - 14, 22), x, sp.S.Reals)
eqs = dict(A=sp.Eq(3*x - 14, 11), B=sp.Eq(3*x - 7, 11), C=sp.Eq(3*x - 7, 22), D=sp.Eq(3*x + 7, 11))
mcq(9, {k: sp.solveset(q, x, sp.S.Reals) == base for k, q in eqs.items()}, "compare solution sets")

fs = dict(A=lambda V, h: sp.sqrt(V/(sp.pi*h)), B=lambda V, h: sp.sqrt(2*V/(sp.pi*h)), C=lambda V, h: 2*sp.sqrt(V/(sp.pi*h)), D=lambda V, h: 4*V/(sp.pi*h))
def ok10(f):
    return all(sp.simplify(f(sp.pi*sp.Rational(dd, 2)**2*hh, hh) - dd) == 0 for dd in (1, 3, 7, 10) for hh in (1, 2, 5))
mcq(10, {k: ok10(f) for k, f in fs.items()}, "V=pi(d/2)^2 h on several (d,h)")

y = sp.symbols("y")
sol = sp.solve([5*x + 2*y - 47, 3*x - 9 - 2*y], [x, y], dict=True)
grid(11, [s[x] for s in sol if s[x] > 0], "solve system; x-coordinate (positive, right of y-axis)")

k = (-7)**2 - 31
mcq(12, {c: val == k for c, val in dict(A=-45, B=18, C=49, D=80).items()}, "evaluate x=-7")

def check13(B_ang):
    # ABC = B_ang, ACB = B_ang-25; build triangle and test AD=DB=BC with D on AC
    C = math.radians(B_ang - 25); A = math.radians(180 - B_ang - (B_ang - 25))
    if C <= 0 or A <= 0: return False
    Bp, Cp = (0.0, 0.0), (1.0, 0.0)
    AB = math.sin(C) / math.sin(A)
    Ap = (AB*math.cos(math.radians(B_ang)), AB*math.sin(math.radians(B_ang)))
    # D on AC equidistant from A and B
    dx, dy = Cp[0]-Ap[0], Cp[1]-Ap[1]
    den = 2*(dx*(Ap[0]-Bp[0]) + dy*(Ap[1]-Bp[1]))
    if abs(den) < 1e-12: return False
    # |D-A|^2 = |D|^2  with D = A + t(C-A)
    t = (Ap[0]**2 + Ap[1]**2) / (-2*(Ap[0]*dx + Ap[1]*dy))
    if not (0 < t < 1): return False
    D = (Ap[0]+t*dx, Ap[1]+t*dy)
    return abs(math.dist(D, Ap) - math.dist(D, Bp)) < 1e-9 and abs(math.dist(D, Bp) - math.dist(Bp, Cp)) < 1e-9
sols = [i/10 for i in range(260, 1025) if check13(i/10)]
mcq(13, {c: check13(val) for c, val in dict(A=31, B=56, C=62, D=87).items()}, "construct triangle and test AD=DB=BC; scan confirms unique")

mcq(14, {c: 90 - 6*n == 48 for c, n in dict(A=7, B=8, C=42, D=138).items()}, "90-6n=48")

true = lambda t: 9 - 6*(t - 4) >= 2*t - 23
rels = dict(A=lambda t: t <= 7, B=lambda t: t >= 7, C=lambda t: t <= 1, D=lambda t: t >= 1)
pts = [F(i, 4) for i in range(-200, 201)]
mcq(15, {c: all(r(t) == true(t) for t in pts) for c, r in rels.items()}, "compare truth sets on fine rational grid")

r = sp.symbols("r", positive=True)
grid(16, [64 * s**3 for s in sp.solve(sp.Eq(64*r**2, 100), r)], "64r^2=100, r>0, fourth=64r^3")

# figure: diagonal 36, 30 deg with bottom side, rectangle
area = sp.simplify(36*sp.cos(sp.pi/6) * 36*sp.sin(sp.pi/6))
mcq(17, {c: sp.simplify(val - area) == 0 for c, val in dict(A=162*sp.sqrt(3), B=sp.Integer(324), C=324*sp.sqrt(3), D=sp.Integer(648)).items()}, "sides 36cos30, 36sin30 (figure)")

slope = F(6 - 3, 16 - 8)
mcq(18, {c: val == slope for c, val in dict(A=F(8), B=F(3), C=F(8, 3), D=F(3, 8)).items()}, "slope from figure points (8,3),(16,6), liters per kg")

a = sp.symbols("a", positive=True)
grid(19, sp.solve(sp.Eq((a + 7)**2, 7**2 + 24**2), a), "right angle at T: (AP+7)^2=7^2+24^2")

E = lambda t: F(-2, 1000)*(t - 33)**2 + F(54, 10)
others = [t for t in sp.solve(-sp.Rational(2, 1000)*(x - 33)**2 + sp.Rational(27, 5) - sp.Rational(E(21).numerator, E(21).denominator), x) if t != 21 and 0 <= t <= 60]
mcq(20, {c: t != 21 and E(t) == E(21) for c, t in dict(A=12, B=27, C=45, D=54).items()}, "E(t)=E(21), t!=21")

# line of best fit from figure: (0,1000) to (10,200)
m, b = F(200 - 1000, 10), 1000
mcq(21, {"A": b == 1000, "B": -m == 1000, "C": False, "D": False}, "reasoned: y-intercept (0,1000) is predicted kiln temperature at time 0; slope is -80/h; room temp and cooling time are not the intercept")

tab = {2: 7, 4: 10, 5: 3, 7: 12, 9: 15}
mcq(22, {c: 3*tab[t] - 6 == 15 for c, t in dict(A=2, B=5, C=7, D=9).items()}, "evaluate g at each x")

print(json.dumps(out, indent=1))
