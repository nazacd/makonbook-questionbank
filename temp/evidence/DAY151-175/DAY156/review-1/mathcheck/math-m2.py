import json, itertools
from fractions import Fraction as F
import sympy as sp
x,y,n,k,a,c,b,d = sp.symbols('x y n k a c b d', real=True)
out=[]
def num(v):
    v=F(v)
    return str(v.numerator) if v.denominator==1 else f"{v.numerator}/{v.denominator}"
def grid(i,vals,method):
    vals=sorted(set(vals))
    out.append(dict(qid=f"math-m2-{i:02d}",answer=num(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),choice_results=None,method=method,all_answers=[num(v) for v in vals]))
def mcq(i,res,method):
    t=[k_ for k_,v in res.items() if v]
    out.append(dict(qid=f"math-m2-{i:02d}",answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results={k_:bool(v) for k_,v in res.items()},method=method))
def eq(u,v): return sp.simplify(u-v)==0

# 01
grid(1,[F(str(s)) for s in sp.solve(sp.Eq(y,sp.Rational(90)/(4**2-1)),y)],"substitute x=4")
# 02 : simulate portions
mcq(2,{K:(F(3,4)*v).denominator==1 and v-F(3,4)*v-5==4 for K,v in dict(A=12,B=27,C=32,D=36).items()},"N - 3N/4 - 5 = 4 with whole portions")
# 03
m=F(132)*F(88,10)
mcq(3,{K:F(v)==m for K,v in dict(A="3484.8",B="1161.6",C="387.2",D="15").items()},"mass = density*volume")
# 04: factor over integers
facs=[f for f,_ in sp.factor_list(5*x**4+320)[1]]
assert len(facs)==2 and all(sp.degree(f,x)==2 for f in facs)
mcq(4,{K:any(eq(v,f) for f in facs) for K,v in dict(A=x**2-8,B=x**2+8,C=x**2+8*x+8,D=x**2+4*x+8).items()},"sympy integer factorization")
# 05
cl=F(45,100)*160; ar=F(30,100)*160
mcq(5,{K:v==cl+ar for K,v in dict(A=40,B=75,C=120,D=135).items()},"(45%+30%) of 160")
# 06
L2=sp.symbols('L2')
sols=sp.solve([a*4+c-5,c-3,a*16+c-11,a*4+c-L2],[a,c,L2],dict=True)
grid(6,[F(str(s[L2])) for s in sols],"fit a,c to all given rows, evaluate h=2")
# 07
T=lambda s:F(5,2)*s+9
mcq(7,{K:all(T(s+4)-T(s)==F(v) for s in range(20)) for K,v in dict(A="2.5",B="4",C="6.5",D="10").items()},"T(s+4)-T(s)")
# 08
h=20*F(1,10)
mcq(8,{K:v==h for K,v in dict(A=2,B=10,C=18,D=200).items()},"rise = 20*sin")
# 09 coordinates: O origin, B=(1,0), C on upper circle with angle OBC = 34 deg
import math
def angle(p,q,r):
    u=(p[0]-q[0],p[1]-q[1]); w=(r[0]-q[0],r[1]-q[1])
    return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
cands=[]
for deg10 in range(1,1800):
    t=math.radians(deg10/10); C=(math.cos(t),math.sin(t))
    if abs(angle((0,0),(1,0),C)-34)<1e-6: cands.append(F(deg10,10))
grid(9,cands,"numeric search for C on upper semicircle with angle ABC=34; angle BOC")
# 10
def breakeven(P): 
    s=sp.solve(sp.Eq(2*n,P+sp.Rational(1,2)*n),n); assert len(s)==1; return s[0]
diff=breakeven(36)-breakeven(30)
mcq(10,{K:diff==v for K,v in dict(A=4,B=12,C=20,D=24).items()},"difference of break-even ride counts")
# 11
mcq(11,{K:F(v,125)-F(v,150)==4 for K,v in dict(A=600,B=2500,C=3000,D=3600).items()},"L/125 - L/150 = 4")
# 12 count tiles on grid
def frac(m_):
    s=m_+2
    blue=sum(1 for i in range(s) for j in range(s) if 0<i<s-1 and 0<j<s-1)
    return F(blue,s*s)
fs=dict(A=lambda m_:F(m_**2,(m_+2)**2),B=lambda m_:F(m_**2,(m_+1)**2),C=lambda m_:F(m_**2,4*m_+4),D=lambda m_:F(4*m_+4,(m_+2)**2))
mcq(12,{K:all(f(m_)==frac(m_) for m_ in range(1,30)) for K,f in fs.items()},"tile count on grid for n=1..29")
# 13
def ok13(v):
    r=sp.roots(sp.Poly(9*x**2-v*x+49,x))
    real=[s for s in r if s.is_real]
    return len(real)==1 and real[0]<0
mcq(13,{K:ok13(v) for K,v in dict(A=-1764,B=-84,C=-42,D=42).items()},"single real intersection with negative x")
# 14
mcq(14,{"A":False,"B":False,"C":True,"D":False},"reasoned: only random assignment of lots to both rates with a comparison group supports causation (A has no comparison, B self-selected, D confounded by location)")
# 15
grid(15,[F(str(s)) for s in sp.solve(sp.Eq(k*12-5*0,42),k)],"point (12,0) on line")
# 16
r=sp.cbrt(27); ratio=(4*sp.pi*r**2)/(4*sp.pi)
mcq(16,{K:eq(ratio,v) for K,v in dict(A=3,B=9,C=18,D=27).items()},"radius scale cube root of 27, area scale squared")
# 17
f=lambda t:6*t+11
mcq(17,{K:eq(f(x-4),v) for K,v in dict(A=6*x-35,B=6*x-13,C=6*x+7,D=6*x+35).items()},"symbolic substitution")
# 18 coordinates; seabed y=0, surface y=35; test several horizontal offsets
depths=[]
for px,rx in [(0,-6),(0,-9),(5,0),(0,0)]:
    P=sp.Point(px,35);Q=sp.Point(px+12,35);R=sp.Point(rx,0);S=sp.Point(rx+30,0)
    X=sp.Segment(P,S).intersection(sp.Segment(Q,R)); assert len(X)==1
    depths.append(F(str(35-X[0].y)))
grid(18,depths,"coordinate intersection of PS and QR for several offsets")
# 19
def truth(yy,xx): share=F(yy)/(F(xx)+F(yy)); return F(2,5)<=share<=F(7,10)
ch={"A":(F(2,5),F(7,10)),"B":(F(3,7),F(3,2)),"C":(F(2,5),F(7,3)),"D":(F(2,3),F(7,3))}
mcq(19,{K:all(truth(F(j,210),1)==(lo<=F(j,210)<=hi) for j in range(1,1000)) for K,(lo,hi) in ch.items()},"compare with mass-share condition on exact grid of y/x incl. endpoints")
# 20
tri=sp.Polygon(sp.Point(0,0),sp.Point(80,0),sp.Point(0,45))
grid(20,[F(str(abs(tri.area)))],"right triangle area")
# 21 exponential models read from figure
B=lambda t:400*1.5**(t-2); P=lambda t:400*(1.5)**(2-t)
assert abs(B(4)-900)<1e-9 and abs(P(0)-900)<1e-9
total=B(2)+P(2); later=[2+i/100 for i in range(1,201)]
bm=all(B(t)>P(t) for t in later); pm=all(P(t)>B(t) for t in later)
mcq(21,{"A":total==800 and bm,"B":total==800 and pm,"C":total==400 and bm,"D":total==400 and pm},"read figure: crossing (2,400), exponential curves; test total and ordering")
# 22
rs=sp.solve(3*x**2-14*x+6,x); assert len(rs)==2
val=sp.simplify((rs[0]+2)*(rs[1]+2))
mcq(22,{K:eq(val,v) for K,v in dict(A=sp.Rational(32,3),B=sp.Rational(46,3),C=sp.Integer(38),D=sp.Integer(46)).items()},"roots by sympy")
print(json.dumps(out,indent=1))
