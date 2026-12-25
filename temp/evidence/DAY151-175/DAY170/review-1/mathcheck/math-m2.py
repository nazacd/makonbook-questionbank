import json, math
from fractions import Fraction as F
from sympy import symbols, Rational as R, simplify, expand, solve, sqrt, pi, sin, cos, acos, nsimplify, S

x, t, w, m, k, n, c = symbols('x t w m k n c')
out = []

def mcq(q, res, method):
    true = [a for a, v in res.items() if v]
    ans = true[0] if len(true) == 1 else ('none' if not true else 'multiple')
    out.append({"qid": "math-m2-%02d" % q, "answer": ans, "choice_results": res, "method": method})

def grid(q, sols, method):
    sols = [str(s) for s in sols]
    ans = sols[0] if len(sols) == 1 else ('none' if not sols else 'multiple')
    out.append({"qid": "math-m2-%02d" % q, "answer": ans, "choice_results": None, "all_answers": sols, "method": method})

def L(*v):
    return dict(zip("ABCD", v))

# 1: d = vP*t = 3*vP*tQ
v = symbols('v', positive=True)
tq = v * t / (3 * v)
mcq(1, {a: simplify(e - tq) == 0 for a, e in L(t/3, 2*t/3, t-3, 3*t).items()}, "solve v*t = 3v*tQ")

# 2
e2 = R(1, 2)*(6*x-10) - R(1, 3)*(9*x+12)
mcq(2, {a: expand(e - e2) == 0 for a, e in L(S(-1), S(-9), 6*x-9, 6*x-1).items()}, "symbolic identity")

# 3: one wash 3.50, rest buys 6-min units of 0.25
def paid(minutes):
    units = F(minutes, 6)
    return units.denominator == 1 and F(7, 2) + units * F(1, 4) == 5
mcq(3, {a: paid(v_) for a, v_ in L(6, 20, 36, 120).items()}, "wash + 0.25 per 6 min = 5.00")

# 4
mcq(4, {a: p[0]**3 - 2*p[0]**2 == p[1] for a, p in L((2, 8), (3, 9), (4, 48), (5, -5)).items()}, "substitute each point")

# 5: blue = w/4, total = blue + white
tot = w + w * R(1, 4)
mcq(5, {a: expand(e - tot) == 0 for a, e in L(R(5, 4)*w, w/4, 5*w, w+1).items()}, "total = w + w/4")

# 6
T = lambda u: R(3, 2)*u + 58
d = expand(T(m+20) - T(m))
grid(6, [d], "T(m+20)-T(m)")

# 7
mcq(7, {a: expand((x+kv)**2 - 2 - (x**2+10*x+23)) == 0 for a, kv in L(-5, 5, 10, 25).items()}, "identity f(g(x))")

# 8
h = R(1, 2)
ch = L(lambda u: c*h**(R(u, 2)), lambda u: 2*c*h**u, lambda u: c*h**(u+2), lambda u: c*h**(2*u))
mcq(8, {a: all(simplify(f(u) - c*R(1, 4)**u) == 0 for u in range(0, 8)) for a, f in ch.items()}, "compare with c(1/4)^n for n=0..7")

# 9
sols = set(solve(x*x - (x+12), x))
sols = {s for s in sols if s != 0 and s != -12}
assert all(simplify(s/(s+12) - 1/s) == 0 for s in sols)
mcq(9, {a: set(map(S, s)) == sols for a, s in L({4}, {-3}, {-4, 3}, {-3, 4}).items()}, "cross-multiply, exclude 0 and -12")

# 10
grid(10, [a-b for a in range(97) for b in range(97) if a+b == 96 and 3*a == 5*b], "exhaustive search")

# 11
grid(11, [nv for nv in range(0, 10000) if F(17*5+18*9+20*nv, 14+nv) == F(37, 2)], "exhaustive search on weighted mean")

# 12: figure points (0,3),(4,11)
added = 11 - 3
mcq(12, {a: v_ == added for a, v_ in L(2, 3, 8, 11).items()}, "figure read: (0,3) to (4,11), difference")

# 13: profit (x-12)(k-2x) maximised at x=21
prof = (x-12)*(k-2*x)
kv = solve(prof.diff(x).subs(x, 21), k)
assert prof.diff(x, 2) < 0
grid(13, [kk - 42 for kk in kv], "derivative of (x-12)(k-2x) zero at 21")

# 14
r = solve(2*x**2 - 18*x + 7, x)
assert len(r) == 2 and r[0] != r[1]
b = expand(r[0]**2 + r[1]**2)
mcq(14, {a: simplify(b - v_) == 0 for a, v_ in L(74, R(155, 2), 81, 88).items()}, "b = sum of squared roots")

# 15
p = F(250-200, 250)*100
mcq(15, {a: v_ == p for a, v_ in L(80, 50, 25, 20).items()}, "percent decrease")

# 16
p = (1 - F(4, 5)**3)*100
mcq(16, {a: v_ == p for a, v_ in L(F(64), F(60), F(512, 10), F(488, 10)).items()}, "1 - 0.8^3")

# 17
ab = symbols('ab')
grid(17, solve(ab/(ab+6) - R(10, 14), ab), "AB/(AB+6) = 10/14")

# 18
turns = 60*pi/(pi*24)
mcq(18, {a: simplify(v_ - turns) == 0 for a, v_ in L(R(5, 2), S(5), R(5, 2)*pi, 5*pi).items()}, "distance / circumference")

# 19: candidate k from discriminant zero or root 3
def distinct(kk):
    return len(set(solve((x-3)*(x**2+6*x+kk), x)) & set(s for s in solve((x-3)*(x**2+6*x+kk), x) if s.is_real))
cands = set(solve(36-4*k, k)) | set(solve(9+18+k, k))
good = [kk for kk in cands if distinct(kk) == 2]
assert all((distinct(kk) == 2) == (kk in good) for kk in range(-100, 101))
s = sum(good)
mcq(19, {a: v_ == s for a, v_ in L(18, 9, -18, -27).items()}, "k in %s with exactly two distinct real roots" % sorted(map(int, good)))

# 20
a0, rate = symbols('a0 rate')
sol = solve([a0-2*rate-46, a0-5*rate-25], [a0, rate], dict=True)
grid(20, [q[a0] for q in sol], "linear system")

# 21
def ok(kk):
    disc = 196 - 12*kk
    # two distinct real roots, sum 14 > 0, product 3k > 0
    return disc > 0 and 3*kk > 0
cnt = sum(ok(kk) for kk in range(-1000, 1001))
mcq(21, {a: v_ == cnt for a, v_ in L(48, 17, 16, 15).items()}, "integer search: disc>0 and product>0")

# 22: angle ABC from direction vectors
def angle(xv):
    ba = (-math.cos(math.radians(xv)), math.sin(math.radians(xv)))
    bc = (math.cos(math.radians(25)), -math.sin(math.radians(25)))
    return math.degrees(math.acos(ba[0]*bc[0]+ba[1]*bc[1]))
mcq(22, {a: v_ > 25 and abs(angle(v_)-165) < 1e-7 for a, v_ in L(15, 40, 65, 140).items()}, "figure read; vector angle ABC with AB steeper than BC")

print(json.dumps(out, indent=1))
