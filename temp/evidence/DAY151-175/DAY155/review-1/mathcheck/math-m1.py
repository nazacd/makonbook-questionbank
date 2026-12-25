import json, math
from fractions import Fraction as F
import sympy as sp

x, y = sp.symbols('x y', real=True)
out = []
def mcq(n, choices, test, method):
    res = {k: bool(test(v)) for k, v in choices.items()}
    t = [k for k, v in res.items() if v]
    ans = t[0] if len(t) == 1 else ('none' if not t else 'multiple')
    out.append(dict(qid="math-m1-%02d" % n, answer=ans, choice_results=res, method=method))
def grid(n, sols, method):
    s = [str(v) for v in sols]
    ans = s[0] if len(s) == 1 else ('none' if not s else 'multiple')
    out.append(dict(qid="math-m1-%02d" % n, answer=ans, choice_results=None, all_answers=s, method=method))
ABCD = lambda a, b, c, d: dict(A=a, B=b, C=c, D=d)

# 1: points read from figure (-4,6), (0,1)
m = F(1 - 6, 0 - (-4)); b0 = F(1)
mcq(1, ABCD((F(-4,5),F(-3)), (F(-5,4),F(-3)), (F(4,5),F(1)), (F(5,4),F(1))),
    lambda c: c[0] == m and c[1] != b0, "slope from figure points; same slope, different intercept")
# 2
ang = sp.solve(x + (x+17) + (x+34) - 180, x)[0]
mcq(2, ABCD(43, 60, 77, 137), lambda v: v == max(ang, ang+17, ang+34) and ang > 0 and ang == min(ang, ang+17, ang+34), "angle sum 180")
# 3
c = sp.Symbol('c'); grid(3, sp.solve(sp.Eq(c - 7*4, -9), c), "solve f(4)=-9")
# 4
mcq(4, ABCD(F(4,10), F(78,100), F(5,2), F(40)), lambda p: p/100*F(13,10) == F(52,100), "p% of 1.3 = 0.52")
# 5
f = {2: -4, 5: 3, 8: 0}
mcq(5, ABCD(-21, -1, 11, 81), lambda v: v == f[2]**2 - 5, "table evaluation")
# 6: substitute u=2^x>0
u = sp.Symbol('u', positive=True)
roots = sp.solve(u**2 + 128 - 36*u, u)
xs = [sp.simplify(sp.log(r, 2)) for r in roots]
xs = [sp.nsimplify(round(float(v), 12)) for v in xs]
assert all(4**v + 128 == 9*2**(v+2) for v in xs) and len(xs) == 2
mcq(6, ABCD(5, 7, 10, 36), lambda v: v == sum(xs), "u=2^x, solutions x=%s" % xs)
# 7: slabs under each step
vol = sum(F(15*k, 100) * F(30, 100) * F(120, 100) for k in range(1, 5))
mcq(7, ABCD(F('0.216'), F('0.324'), F('0.432'), F('0.540')), lambda v: v == vol, "sum of four column volumes")
# 8
s = sp.solve(2*(x+6) + 5*(x+6) - 70, x)[0]
mcq(8, ABCD(10, 7, 5, 4), lambda v: v == s + 6, "solve for x")
# 9
mcq(9, ABCD(lambda n: 240*n+7, lambda n: 7*n+240, lambda n: 247*n, lambda n: 7*n-240),
    lambda g: all(g(n) == 240 + sum([7]*n) for n in range(0, 20)), "test against mass model n=0..19")
# 10
mcq(10, ABCD((2,3), (1,1), (3,2), (14,9)), lambda r: F(36*r[0] + 56*r[1], sum(r)) == 44, "weighted mean")
# 11
mcq(11, ABCD(37, 48, 59, 70), lambda a: a - 22 == 96 - a and 0 <= a <= 96, "a-22 = 96-a")
# 12
grid(12, [14*F(55,100) + F(13,10)], "14*0.55+1.3")
# 13
n = dict(W=(200, .31), X=(50, .32), Y=(100, .33), Z=(150, .30))
moe = {k: math.sqrt(p*(1-p)/N) for k, (N, p) in n.items()}
mcq(13, ABCD('W', 'X', 'Y', 'Z'), lambda k: moe[k] == min(moe.values()), "reasoned: largest random sample gives smallest margin of error (standard error computed)")
# 14: figure points (2,4),(4,16)
mcq(14, ABCD(12, 8, 4, 2), lambda v: v == 16 - 4, "difference of labeled points")
# 15
def nosol(a):
    return len(sp.solveset(sp.Eq((3*x + a)/(x - 2), 5), x, sp.S.Reals - sp.FiniteSet(2))) == 0
mcq(15, ABCD(14, 6, 2, -6), nosol, "solveset excluding x=2")
# 16
N = sp.Symbol('N'); grid(16, sp.solve(sp.Eq(sp.Rational(18,1)/N, sp.Rational(4,100)), N), "18/N=0.04")
# 17
k = sp.Symbol('k', positive=True)
grid(17, [4*v for v in sp.solve((4*k)**2 + (3*k)**2 - 225, k)], "4k,3k, diagonal 15")
# 18
grid(18, [sp.Rational(6**2 - 1, 6 + 4)], "substitute x=6 (=3.5)")
# 19
a = sp.Symbol('a', nonzero=True)
ratio = sp.simplify(sp.solve(3*(x - a) - x - 5*a, x)[0] / a)
mcq(19, ABCD(sp.Rational(1,4), 1, 3, 4), lambda v: v == ratio, "solve for x")
# 20
ys = sp.solve((0-8)**2 + (y-5)**2 - 100, y)
grid(20, [abs(ys[0]-ys[1])], "intersections at x=0")
# 21
w = sp.Symbol('w')
mcq(21, ABCD((w+1)*(w+6), (w+2)*(w+7), w*(w+5)+2, (w+2)*(w+5)),
    lambda e: sp.expand(e - (w+2*1)*(w+5+2*1)) == 0, "add 2 ft to each dimension")
# 22: build triangle with S at origin, check PQ=PS
def ang_at(V, A, B):
    u1 = (A[0]-V[0], A[1]-V[1]); u2 = (B[0]-V[0], B[1]-V[1])
    return math.degrees(math.acos((u1[0]*u2[0]+u1[1]*u2[1]) / math.hypot(*u1) / math.hypot(*u2)))
t = math.radians(112); P = (math.cos(t), math.sin(t)); S = (0.0, 0.0)
R = (P[0] + P[1]/math.tan(math.radians(30)), 0.0); Q = (2*P[0], 0.0)
assert abs(ang_at(R, P, S) - 30) < 1e-9 and abs(ang_at(S, P, R) - 112) < 1e-9 and Q[0] < 0 < R[0]
qpr = ang_at(P, Q, R)
mcq(22, ABCD(82, 68, 44, 38), lambda v: abs(v - qpr) < 1e-7, "coordinate construction with PQ=PS")
print(json.dumps(out, indent=1))
