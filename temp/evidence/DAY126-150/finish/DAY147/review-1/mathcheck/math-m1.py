import json, re
from fractions import Fraction as F
import sympy as sp

items = {q['qid']: q for q in json.load(open('/home/user/makonbook-questionbank/work/DAY147/in/mathcheck/math-m1.json'))}
out = []

def ch(n):
    return items['math-m1-%02d' % n]['choices']

def num(s):
    s = s.replace('\\(', '').replace('\\)', '').replace('^\\circ', '').replace('%', '').strip()
    m = re.fullmatch(r'(-?)\\frac\{(\d+)\}\{(\d+)\}', s)
    if m:
        return F(int(m[2]), int(m[3])) * (-1 if m[1] else 1)
    return F(s)

def mcq(n, pred, method):
    r = {k: bool(pred(k, v)) for k, v in ch(n).items()}
    t = [k for k in r if r[k]]
    a = t[0] if len(t) == 1 else ('none' if not t else 'multiple')
    out.append({'qid': 'math-m1-%02d' % n, 'answer': a, 'choice_results': r, 'method': method})

def grid(n, vals, method):
    vals = [str(v) for v in vals]
    a = vals[0] if len(vals) == 1 else ('none' if not vals else 'multiple')
    out.append({'qid': 'math-m1-%02d' % n, 'answer': a, 'choice_results': None, 'all_answers': vals, 'method': method})

x, y, k, m, c, s, f, n_ = sp.symbols('x y k m c s f n')

def tvals(v):
    return [int(a) for a in re.findall(r'\|\s*(-?\d+)\s*\|', v)]
mcq(1, lambda K, v: len(tvals(v)) == 3 and all(5*a - 8 >= 22 for a in tvals(v)), 'substitute every table value into 5x-8>=22')
mcq(2, lambda K, v: sp.simplify(sp.Integer(7)**sp.Rational(str(num(v))) * 7**3 - sp.Integer(7)**15) == 0, 'exact substitution into the equation')
N = 10
ext = F(360, N)
assert ext == 180 - F((N-2)*180, N)
mcq(3, lambda K, v: num(v) == ext, 'exterior angle = 180 - interior angle of regular 10-gon')
q1, q3 = 8, 26  # read from box plot figure
mcq(4, lambda K, v: num(v) == q3 - q1, 'box plot read from figure: Q1=8, Q3=26')
mass = F(4*5*8) * F('2.75')
mcq(5, lambda K, v: num(v) == mass, 'volume times density')

tab = [(0, F('1.5')), (1, F('2.3')), (2, F('3.1')), (3, F('3.9'))]
a = tab[1][1] - tab[0][1]; b = tab[0][1]
assert all(a*t + b == d for t, d in tab)
def p6(K, v):
    av = num(re.search(r'a=([\d.]+)', v)[1])
    meaning = {'A': all(tab[i+1][1]-tab[i][1] == F('0.8') for i in range(3)),
               'B': False,  # describes b, not the slope a
               'C': False,  # 2.4 is the 3-year total change, not slope
               'D': False}  # f(3), not the slope
    return av == a and meaning[K]
mcq(6, p6, 'reasoned: slope from table (checked all rows) and its meaning as yearly increase')

B = lambda t: 1200 * sp.Rational(103, 100)**t
fns = {'A': lambda X: 1200*sp.Rational(103,100)**sp.Rational(X,10), 'B': lambda X: 1200*sp.Rational(13,10)**X,
       'C': lambda X: 12000*sp.Rational(103,100)**X, 'D': lambda X: 1200*sp.Rational(103,100)**(10*X)}
mcq(7, lambda K, v: all(sp.simplify(fns[K](X) - B(10*X)) == 0 for X in range(0, 6)), 'D(x)=B(10x) tested at x=0..5')

cv, kv = 500, 7
S = lambda t: cv - kv*t
dec = S(0) - S(1)
mcq(8, lambda K, v: {'A': S(0) == kv, 'B': all(S(t)-S(t+1) == kv for t in range(10)),
                     'C': all(S(t+1)-S(t) == kv for t in range(10)), 'D': False}[K],
    'reasoned: with sample c,k, k equals the yearly decrease; no plan end is defined for D')

E = lambda t: 20 * F(5, 4)**t
pct = (E(1) - E(0)) / E(0) * 100
mcq(9, lambda K, v: num(v) == pct and E(5)/E(4) == 1 + num(v)/100, 'percent change per season')

pts = [(10,162),(20,54),(30,18),(40,6)]
ratios = {F(pts[i+1][1], pts[i][1]) for i in range(3)}
diffs = {pts[i+1][1]-pts[i][1] for i in range(3)}
decr = all(pts[i+1][1] < pts[i][1] for i in range(3))
expo = len(ratios) == 1
lin = len(diffs) == 1
mcq(10, lambda K, v: {'A': decr and expo, 'B': decr and lin, 'C': (not decr) and expo, 'D': (not decr) and lin}[K],
    'reasoned: counts have constant ratio 1/3 and decrease; differences not constant')

L = sp.symbols('L', positive=True)
grid(11, sp.solve(sp.Eq(L*L/2, 98), L), 'isosceles right triangle area L^2/2=98')

xv = sp.solve(sp.Eq(x-17, 26), x)[0]
ex = {'A': 2*x-17, 'B': x-34, 'C': 2*x-34, 'D': 2*x}
mcq(12, lambda K, v: ex[K].subs(x, xv) == 52, 'solve x and evaluate each expression')

F0, P = sp.symbols('F0 P')
sol = sp.solve([F0 + P*a_ - t for a_, t in [(1,41),(2,47),(3,53)]], [F0, P], dict=True)[0]
mcq(13, lambda K, v: num(v) == sol[F0], 'fit fee+price*x to all rows')

rate = F(270, 6*9)
mcq(14, lambda K, v: 9*rate*num(v) == 360, 'rate per clerk-hour')

# figure: y-intercept (0,48), vertex (3,156)
aa = sp.symbols('aa')
av = sp.solve(sp.Eq(aa*(0-3)**2+156, 48), aa)[0]
grid(15, [av*(sp.Rational(3,2)-3)**2+156], 'vertex form from labeled points in figure')

grid(16, [d for d in range(1, 2000) if (lambda rem: rem - (F(rem,2)+7) == 19)(d - F(d,3))], 'exhaustive search over deck size')

sol = sp.solve([2*x+y-13*k, x-y-2*k], [x, y], dict=True)[0]
bs = {'A': 3*k, 'B': 5*k, 'C': 7*k, 'D': sp.Integer(3)}
mcq(17, lambda K, v: sp.simplify(sol[y] - bs[K]) == 0, 'solve system for y as an identity in k')

disc = sp.discriminant(sp.expand((c+8)**2 + (y-15)**2 - 289), y)
grid(18, [r for r in sp.solve(disc, c) if r > 0], 'tangent means zero discriminant; positive c')

V = x*(x+6)*(3*x-4)
vs = {'A': 3*x**3-24*x, 'B': 3*x**3+14*x-24, 'C': 3*x**3+14*x**2-24*x, 'D': 3*x**3+14*x**2+24*x}
mcq(19, lambda K, v: sp.expand(V - vs[K]) == 0, 'expand product')

fs = sp.solve(sp.Eq(45*f, 30*(45-f)), f)
grid(20, [24*fv/(24-fv) for fv in fs if 0 < fv < 24], 'solve f from D(45)=30, then D(24)')

Pf = lambda d: 1 + F(d, 10)
mcq(21, lambda K, v: {'A': Pf(1)-Pf(0) == 10, 'B': Pf(0) == 10,
                      'C': all(Pf(d+10)-Pf(d) == 1 for d in range(50)), 'D': Pf(10) == 1}[K],
    'reasoned: each statement tested against P(d)')

ms = sp.solve(sp.discriminant(x**2 - (m*(x-4)+7), x), m)
# every finite slope with a double root meets y=x^2 exactly once
grid(22, [max(ms)], 'discriminant zero gives slopes %s; take greatest' % ms)

print(json.dumps(out, indent=1))
