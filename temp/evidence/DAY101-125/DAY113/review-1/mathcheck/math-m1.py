import json, math
from fractions import Fraction as F
from itertools import combinations
import sympy as sp

R = []
def mc(q, ch, method):
    true = [k for k, v in ch.items() if v]
    ans = true[0] if len(true) == 1 else ("none" if not true else "multiple")
    R.append({"qid": "math-m1-%02d" % q, "answer": ans, "choice_results": {k: bool(v) for k, v in ch.items()}, "method": method})
def gr(q, sols, method):
    s = [str(x) for x in sols]
    R.append({"qid": "math-m1-%02d" % q, "answer": s[0] if len(s) == 1 else ("none" if not s else "multiple"), "choice_results": None, "all_answers": s, "method": method})

# 1
V = lambda t: 21000 - 1500*t
vals = [V(t) for t in range(3)]
mc(1, {k: v == vals for k, v in dict(A=[19500,18000,16500], B=[21000,19500,18000], C=[21000,19500,18107], D=[21000,22500,24000]).items()}, "evaluate V(0..2)")

# 2: compare each set with the triangle condition on a fine exact grid
a, b = F(17,2), F(15)
tri = lambda k: k > 0 and a+b > k and a+k > b and b+k > a
grid = [F(i,20) for i in range(-100, 1001)]
sets = dict(A=lambda k: k > F(13,2), B=lambda k: k < F(47,2), C=lambda k: a < k < b, D=lambda k: F(13,2) < k < F(47,2))
mc(2, {c: all(f(k) == tri(k) for k in grid) for c, f in sets.items()}, "triangle inequality on exact grid")

# 3
T = [200, 180, 162]
mc(3, {c: all(T[i]*(1-F(p,100)) == T[i+1] for i in range(2)) for c, p in dict(A=9,B=10,C=19,D=90).items()}, "apply each percent decrease to table")

# 4
mc(4, {c: 7*2**n == 448 for c, n in dict(A=64,B=7,C=6,D=5).items()}, "7*2^n = 448")

# 5
x = sp.symbols('x')
fs = dict(A=-sp.Rational(4,7)*x, B=x-22, C=-sp.Rational(7,4)*x, D=-14*x)
mc(5, {c: f.subs(x,0) == 0 and f.subs(x,8) == -14 and sp.degree(f,x) == 1 for c, f in fs.items()}, "check both points")

# 6
s = sp.symbols('s')
gr(6, [v for v in sp.solve(sp.Eq(9*(s+sp.Rational(1,2)), sp.Rational(4725,100)), s)], "9(s+0.5)=47.25 (value 19/4 = 4.75)")

# 7
gr(7, [next(n for n in range(0, 1000) if 7*n-60 > 0)], "search least integer x with 7x-60>0")

# 8
h = sp.symbols('h')
mc(8, {c: v + F(7,2)*16 == 86 for c, v in dict(A=30,B=56,C=70,D=142).items()}, "substitute into h+3.5t=86")

# 9
k = sp.symbols('k', positive=True)
P = 750*2**sp.Rational(60,12)
e = P/6000
assert e > 0
sols = [sp.Rational(60,1)/sp.nsimplify(sp.log(e,2).evalf(50), tolerance=sp.Float('1e-40'))]
assert all(sp.simplify(P - 2*3000*2**(sp.Integer(60)/v)) == 0 for v in sols)
gr(9, sols, "750*2^5 = 2*3000*2^(60/k), monotone in k so unique")

# 10
mc(10, {c: len(list(combinations(range(n),2))) == 66+25 for c, n in dict(A=15,B=14,C=13,D=12).items()}, "count pairs C(n,2)=91")

# 11: point (4, 3.0) read from figure
res = F(3) - (F(3,4)*4 + F(4,5))
mc(11, {c: v == res for c, v in dict(A=F(-4,5),B=F(0),C=F(4,5),D=F(19,5)).items()}, "actual 3 (figure) minus predicted 3.8")

# 12
na = 240 - F(65,100)*240
mc(12, {c: v == na for c, v in dict(A=84,B=156,C=175,D=205).items()}, "240*(1-0.65)")

# 13: solution set of each equation must equal the time of equal widths
t = sp.symbols('t')
true_t = [F(n,1) for n in range(0,100) if 22+4*n == 10+7*n]
tt = sp.solve(22+4*t-(10+7*t), t)
eqs = dict(A=(22+4*t)+(10+7*t), B=22+7*t-(10+4*t), C=22*t+4-(10*t+7), D=22+4*t-(10+7*t))
mc(13, {c: sp.solve(q,t) == tt for c, q in eqs.items()}, "each equation's solution vs equal-width time t=4")

# 14
v = sp.symbols('v', positive=True)
Tf = lambda u: 36/u + sp.Rational(3,2)
ride = lambda u: 36/u
samples = [sp.Rational(i,3) for i in range(1,200)]
mc(14, {"A": Tf(36) == sp.Rational(3,2),
        "B": sp.simplify(ride(2*v)-ride(v)/2) == 0 and sp.simplify((Tf(2*v)-ride(2*v))-(Tf(v)-ride(v))) == 0,
        "C": sp.simplify(Tf(2*v)-Tf(v)/2) == 0,
        "D": all(Tf(u)-Tf(u+1) == sp.Rational(3,2) for u in samples)}, "symbolic check of each claim")

# 15
mc(15, {"A": True, "B": False, "C": False, "D": False}, "reasoned: 18+0.04m is the monthly charge in dollars, so 30 is the upper limit on the charge; 18 is the base charge and m (max 300) is the data")

# 16
kk = sp.symbols('kk')
g = (x-3)*(x-11)+kk
crit = sp.solve(sp.diff(g,x), x)[0]
gr(16, sp.solve(g.subs(x,crit)-5, kk), "vertex value + k = 5")

# 17
side = sp.symbols('side', positive=True)
gr(17, [q**2 for q in sp.solve(4*side-36, side)], "4s=36, area s^2")

# 18
area = 18*x**4-30*x**3+6*x**2
L = dict(A=3*x**2-5*x, B=3*x**2-5*x+6, C=3*x**2-5*x+1, D=3*x**3-5*x**2+x)
mc(18, {c: sp.expand(6*x**2*l-area) == 0 for c, l in L.items()}, "width*length = area")

# 19: points from figure
pts = [(0,10),(400,25),(800,40)]
lines = dict(A=(F(3,80),0), B=(F(3,4),10), C=(F(80,3),10), D=(F(3,80),10))
mc(19, {c: all(m*p+q == y for p,y in pts) for c,(m,q) in lines.items()}, "line through figure points")

# 20: tangent geometry, numeric construction
half = math.radians(48)/2
d = 1/math.sin(half)
# tangent point: (cos th, sin th) with radius perpendicular to tangent, P=(d,0)
th = math.acos(1/d)
A = (math.cos(th), math.sin(th))
assert abs(A[0]*(d-A[0]) - A[1]*A[1]) < 1e-12
ang = math.acos((-A[0]*(d-A[0]) + A[1]*A[1]) / 1)  if False else None
u = (d-A[0], -A[1]); apb = 2*math.degrees(math.atan2(-u[1], u[0]))
assert abs(apb-48) < 1e-9
frac = 2*th/(2*math.pi)
mc(20, {c: abs(float(v_)-frac) < 1e-9 for c, v_ in dict(A=F(2,15),B=F(4,15),C=F(11,30),D=F(19,30)).items()}, "constructed tangents; central angle 132 degrees over 360")

# 21
lo, sh = sp.Integer(5), sp.Integer(2)
hyp = sp.sqrt(lo**2+sh**2)
small = sp.atan(sh/lo)
cs = dict(A=2/sp.sqrt(29), B=sp.Rational(2,5), C=sp.Rational(5,7), D=5/sp.sqrt(29))
mc(21, {c: abs(sp.N(val-sp.cos(small),50)) < sp.Float('1e-40') for c, val in cs.items()}, "smallest angle opposite shorter leg; cos = longer/hyp")

# 22
H = sp.symbols('H', positive=True)
gr(22, sp.solve(H/4+25+H/3-130, H), "H/4+25+H/3=130")

print(json.dumps(R, indent=1))
