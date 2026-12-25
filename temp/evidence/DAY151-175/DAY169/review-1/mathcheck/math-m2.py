import json, math, statistics
from fractions import Fraction as F
from sympy import symbols, solve, Rational as R, expand, factor_list, simplify, pi, sqrt, diff, S, Interval, asin, tan, nsimplify
x,a,b,k,n,h=symbols('x a b k n h', real=True)
out=[]
def mcq(q,res,method):
    t=[c for c,v in res.items() if v]
    out.append({"qid":f"math-m2-{q:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":f"math-m2-{q:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
C='ABCD'
def each(vals,pred): return {c:bool(pred(v)) for c,v in zip(C,vals)}
# 1: figure read: falling line, positive y-intercept, positive x-intercept
mcq(1,each([(R(8,9),5),(R(8,9),-5),(R(-8,9),-5),(R(-8,9),5)],lambda p:p[0]<0 and p[1]>0 and -R(p[1])/p[0]>0),"figure: slope<0, y-int>0, x-int>0")
m,c=symbols('m c')
grid(2,solve((m*9+c)-(m*3+c)-21,m),"solve f(9)-f(3)=21 for slope")
def complete(e):
    cont,fs=factor_list(e)
    return fs
E=2*x**2+14*x+24
ch=[(1,[x+3,x+4]),(2,[x+2,x+6]),(2,[x+3,x+4]),(2,[x+2,x+12])]
mcq(3,each(ch,lambda p:expand(p[0]*p[1][0]*p[1][1]-E)==0 and p[0]==factor_list(E)[0]),"expand and check content fully factored")
sols=set(solve(x**2*(x**2-5)-36,x))
mcq(4,each([{-4,9},{-6,6},{-3,-2,2,3},{-3,3}],lambda s:set(map(S,s))==sols),"solve quartic over reals")
f=3*x-8
mcq(5,each([R(3,2)*x-8,R(3,2)*x-4,3*x-4,6*x-8],lambda g:g.subs(x,0)==f.subs(x,0) and diff(g,x)==diff(f,x)/2),"intercept and half slope")
tbl={2:17,4:36,6:51,8:69,10:88}
mcq(6,each([2,4,6,8],lambda d:F(17,2)*d+1==tbl[d]),"model vs table")
grid(7,[v for v in range(1,100) if 2*v*v==98],"search 2n^2=98")
ap,bp=symbols('ap bp',positive=True)
t=(ap**-3*bp**2)**2
mcq(8,each([bp**4/ap,ap**6*bp**4,1/(ap**6*bp**4),bp**4/ap**6],lambda e:simplify(t-e)==0),"symbolic simplify")
mcq(9,each([R(5,2)*pi,R(25,2)*pi,50*pi,100*pi],lambda v:v==pi*100/8),"circle area / 8")
e,w=symbols('e w')
s=solve([e+w-4500,R(11,10)*e+R(95,100)*w-4500],[e,w])
mcq(10,each([3000,2850,1650,1350],lambda v:v==R(95,100)*s[w]),"solve system; west at second census")
hs=[F(i,100) for i in range(0,301)]
ineq=[lambda h:F(9,5)<h<=3,lambda h:F(9,5)<=h<=3,lambda h:0<=h<F(9,5),lambda h:0<=h<=F(9,5)]
mcq(11,each(ineq,lambda q:all(q(v)==(not v>F(9,5)) for v in hs)),"grid test over [0,3]")
fp=diff(3*(x-5)**2-17,x)
mcq(12,each([-17,-5,5,17],lambda c_:all(fp.subs(x,c_-d)<0 and fp.subs(x,c_+d)>0 for d in [R(1,1000),1,50])),"derivative sign change")
B,H=symbols('B H',positive=True)
sl=solve([B**2+H**2-R(17,2)**2,B*H-30],[B,H],dict=True)
grid(13,sorted({2*d[B] for d in sl if d[H]<d[B]}),"half-span B, height H: B^2+H^2=72.25, BH=30, H<B")
sat=100-36; sun=sat-16
grid(14,[F(sun*100,sat)],"48/64")
def var(l):
    l=[F(v) for v in l]; mu=sum(l)/len(l); return sum((v-mu)**2 for v in l)/len(l)
mcq(15,each([[2,6,9,13],[5,6,9,10],[6,11,16,17],[16,18,28,38]],lambda l:var(l)==var([3,4,9,14])),"exact variances")
mcq(16,each([-8,-3,5,9],lambda v:v*(v+5)*(4-v)>0),"evaluate")
vol=(3*4)*(2*4)*7-6*pi*2**2*7
mcq(17,each([112-28*pi,672-168*pi,2688-672*pi,672-28*pi],lambda v:simplify(v-vol)==0),"box 12x8x7 minus six cylinders")
# 18: coordinates from figure: R=(0,0), P=(0,L), Q left, |PQ|=|RQ|, angle PQR=136
half=math.radians(68); L=2.0
Q=(-(L/2)/math.tan(half),L/2)
u=(-Q[0],L-Q[1]); v=(-Q[0],-Q[1])
ang=lambda p,q:math.degrees(math.acos((p[0]*q[0]+p[1]*q[1])/math.hypot(*p)/math.hypot(*q)))
assert abs(ang(u,v)-136)<1e-9
xv=ang(Q,(1,0))
mcq(18,each([112,68,44,22],lambda c_:abs(c_-xv)<1e-6),"coordinate model: angle QRS")
d=symbols('d')
ds=solve(26400-2150*6-(21900-6*d),d)[0]
mcq(19,each([750,1400,2250,2900],lambda v:v==ds),"equal values after 6 years")
def g3(kv):
    f=lambda t:5*t*t+kv*t-4
    return f(3)-f(-3)
mcq(20,each([14,28,42,84],lambda v:g3(v)==84),"evaluate g(3)")
# 21: hose through origin with direction (cos,sin); rows y=9i
co,si=F(4,5),F(3,5)
assert co**2+si**2==1
walk=(10*9/si)*co
mcq(21,each([F(135,2),90,120,132],lambda v:v==walk),"11 rows -> 90 ft across; along-row distance 90*cos/sin")
A_,B_=symbols('A_ B_')
s=solve([A_-5*B_,A_-14-3*(B_+14)],[A_,B_])
grid(22,[s[A_]+s[B_]],"linear system")
print(json.dumps(out,indent=1))
