import json, random, math
from fractions import Fraction as F
from sympy import symbols, Rational as R, solve, simplify, sqrt, expand, factor, integrate, Poly, log, Interval, S, reduce_inequalities

x,y,k,p,r,t,c,a,b,cc = symbols('x y k p r t c a b cc')
out=[]
def mc(q, res, method):
    good=[l for l,v in res.items() if v]
    ans=good[0] if len(good)==1 else ('none' if not good else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":res,"method":method})
def gi(q, sols, method):
    s=list(dict.fromkeys(str(v) for v in sols))
    out.append({"qid":f"math-m2-{q:02d}","answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
L='ABCD'
def ch(vals, test): return {l:bool(test(v)) for l,v in zip(L,vals)}

mc(1, ch([18,15,14,3], lambda v: F(12+19+11+v,4)==15), "mean of four scores equals 15")
mc(2, ch([9,15,sqrt(353),25], lambda h: h>0 and simplify(h**2+8**2-17**2)==0), "Pythagorean theorem, right angle at wall base")
# SSS: angle at Z corresponds to angle R; build triangle from angles by law of sines
P,Q=math.radians(65),math.radians(85); Rg=math.pi-P-Q
PQ,QR,PR=math.sin(Rg),math.sin(P),math.sin(Q)
XY,YZ,XZ=PQ,QR,PR
Z=math.degrees(math.acos((YZ**2+XZ**2-XY**2)/(2*YZ*XZ)))
mc(3, ch([30,65,85,150], lambda v: abs(Z-v)<1e-9), "SSS congruence from figure; law of cosines at Z")
def vert(e):
    d=e.diff(x); xs=solve(d,x)
    return len(xs)==1 and xs[0]==-11 and e.subs(x,xs[0])==4 and e.diff(x,2)<0
mc(4, ch([-2*(x-11)**2+4,-2*(x-4)**2-11,-2*(x+11)**2+4,-2*(x+11)**2-4], vert), "vertex is a maximum at (-11,4)")
d=lambda h:8+3*h
assert d(4)==20
mc(5, {"A": d(20)==4, "B": d(4)-d(0)==20, "C": d(4)==20, "D": d(4)-d(0)==20},
   "reasoned: point (4,20) means depth 20 cm at 4 h; B and D tested against rate 12 cm per 4 h")
total=lambda n: sum(17*3+24 for _ in range(n))
mc(6, ch([lambda n:75*n,lambda n:51*n+24,lambda n:41*n,lambda n:123*n], lambda f: all(f(n)==total(n) for n in range(1,30))), "each person pays 17*3+24")
ratio=F(21**2,7**2)
mc(7, ch([F(3,2),F(9,4),F(3),F(9)], lambda v:v==ratio), "ratio of squared radii")
s=solve([a*0+b*0+cc-4, a*100+b*10+cc-9, a*400+b*20+cc-4],[a,b,cc])
gi(8, [s[a]*36+s[b]*6+s[cc]], "quadratic fit through figure points, evaluate at 6")
sols=[F(n,100) for n in range(0,10001) if abs(96*0.25**(n/1000)-3)<1e-9]
tv=[v for v in [R(n) for n in range(0,101)] if simplify(96*R(1,4)**(v/10)-3)==0]
assert len(tv)==1
gi(9, tv, "exact search; function strictly decreasing so unique")
xmin=R(91,7)
assert reduce_inequalities([7*x>=91],x).as_set()==Interval(xmin,S.Infinity,False,True)
gi(10, [3*xmin-8], "x>=13, increasing expression minimized at endpoint")
def sample():
    d_=[random.uniform(5,5.5) for _ in range(36)]+[random.uniform(11,14) for _ in range(4)]
    s_=sorted(d_); return d_, sum(d_)/40, (s_[19]+s_[20])/2
random.seed(1)
trials=[sample() for _ in range(5000)]
# extreme cases
for lo,hi in [(5,11),(5,14),(5.5,11),(5.5,14)]:
    d_=[lo]*36+[hi]*4; trials.append((d_,sum(d_)/40,lo))
assert F(36*5+4*11,40)>F(11,2)
mc(11, {"A": all(m>md and sum(v>m for v in d_)>20 for d_,m,md in trials),
        "B": all(m>md for d_,m,md in trials),
        "C": all(md>m for d_,m,md in trials),
        "D": all(abs(md-m)<1e-12 for d_,m,md in trials)},
   "reasoned: min mean 5.6 > max median 5.5; A's reason (most above mean) is false")
mc(12, ch([60,36,30,24], lambda v: 0<=2*v<=100 and (1-F(v,100))*(1-F(2*v,100))==F(28,100)), "(1-p/100)(1-2p/100)=0.28")
mc(13, ch([28,25,14,7], lambda v: 6*v-17==2*v+11), "f(c)=g(c)")
Sf=lambda u:60+480*0.5**(u/4); B=lambda u:480*0.5**(u/4)
ts=[0.01,0.5,1,3,7,20,100]
halves4=all(abs(B(u+4)/B(u)-0.5)<1e-12 for u in ts)
above=all(Sf(u)>60 for u in ts)
mc(14, {"A": all(abs(Sf(u+4)/Sf(u)-0.5)<1e-9 for u in ts) and above,
        "B": all(abs(B(u+1)/B(u)-0.5**4)<1e-9 for u in ts) and above,
        "C": halves4 and not above,
        "D": halves4 and above}, "bonus 480*0.5^(t/4) halves every 4 min and stays positive")
mc(15, ch([x+11,x+19,x+22,x+40], lambda e: expand(e*(x+4)-(x**2+15*x+44))==0), "length times width equals area")
ss=solve([x**2+y**2-97,y-x-5],[x,y],dict=True)
gi(16, [s_[x]*s_[y] for s_ in ss], "solve system; product for every solution")
fl,w,s_=symbols('fl w s_')
m=solve([fl/w-R(4,5), w/s_-60],[fl,w],dict=True)[0]
mc(17, ch([240,75,60,48], lambda v: m[fl]/s_==v), "chain ratios")
frac=(R(60,100)+R(35,100)*r)/(1+r)
d_=R(1,4)
mc(18, ch([R(3,5)-d_/(r+1), R(3,5)-R(35,100)*r/(r+1), R(3,5)-d_*r/(r+1), R(35,100)+d_*r/(r+1)], lambda e: simplify(e-frac)==0), "alpaca mass over total mass")
f1=x**2-4*x+7; f2=-x**2+6*x+7
mc(19, ch([(2,3),(5,12),(5,62),(10,67)], lambda pt: pt!=(0,7) and f1.subs(x,pt[0])==pt[1] and f2.subs(x,pt[0])==pt[1]), "point lies on both graphs")
s=solve([4*x+3*y-10*k-7, 6*x-2*y-15*k+9],[x,y],dict=True)[0]
assert not s[y].has(k)
gi(20, [s[y]], "solve linear system; y independent of k")
# cross-section area (shoelace) times length
pts=[(0,0),(8,0),(8,F(5,2)),(4,4),(0,F(5,2))]
area=abs(sum(pts[i][0]*pts[(i+1)%5][1]-pts[(i+1)%5][0]*pts[i][1] for i in range(5)))/F(2)
mc(21, ch([280,364,448,504], lambda v: area*14==v), "pentagonal cross-section area times 14")
s=solve([a*X*X+b*X+cc-Y for X,Y in [(2,11),(4,5),(6,11)]],[a,b,cc])
gi(22, [s[a]*100+s[b]*10+s[cc]], "fit quadratic to table, evaluate at 10")
print(json.dumps(out,indent=1))
