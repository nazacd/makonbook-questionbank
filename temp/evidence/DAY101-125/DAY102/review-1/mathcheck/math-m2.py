import json
from fractions import Fraction as F
import sympy as sp
x,y,k,n,a,b,t,q = sp.symbols('x y k n a b t q', real=True)
R=sp.Rational
out=[]
def mcq(i,res,method):
    s=[c for c,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%i,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(i,sols,method):
    sols=[str(s) for s in sols]
    out.append({"qid":"math-m2-%02d"%i,"answer":sols[0] if len(sols)==1 else ("none" if not sols else "multiple"),"choice_results":None,"all_answers":sols,"method":method})
def same(e,f): return sp.simplify(sp.together(e-f))==0

# 1
ff=sp.Poly(a*(a*x+b)+b-(16*x-30),x)
sols=[s for s in sp.solve(ff.coeffs(),[a,b],dict=True) if s[a]<0]
assert len(sols)==1
f=sols[0][a]*x+sols[0][b]
mcq(1,{c:f.subs(x,v)==-14 for c,v in dict(A=-4,B=-2,C=2,D=6).items()},"solve f(f(x))=16x-30 with a<0, test f(k)=-14")
# 2
f=lambda v:10*R(2,5)**v+3
mcq(2,{c:(px==0 and f(px)==py) for c,(px,py) in dict(A=(0,13),B=(0,10),C=(0,3),D=(13,0)).items()},"point has x=0 and lies on graph")
# 3
mcq(3,{c:(5*u+7*v==-1 and 4*u-7*v==37) for c,(u,v) in dict(A=(-3,2),B=(-3,4),C=(4,3),D=(4,-3)).items()},"substitute into both equations")
# 4
mcq(4,{c:v*v+4==68 for c,v in dict(A=4,B=8,C=32,D=64).items()},"n^2+4=68")
# 5
P=lambda v:F(9,2)*v-60
breakeven=next(v for v in range(1000) if P(v)>0)
mcq(5,{"A":breakeven==60,"B":P(1)-P(0)==60,"C":-P(0)==60,"D":P(0)==60},"reasoned: constant term -60 is the fixed fee; P(0)=-60 is a loss, per-jar profit 4.5")
# 6 (figure: line (0,1) to (60,43))
slope=F(43-1,60-0); assert slope==F(7,10)
mcq(6,{"A":False,"B":True,"C":False,"D":False},"reasoned: slope of fit is change in predicted height per meter of line (figure slope 42/60=0.7); intercept is 1, C inverts variables, D false as line increases")
# 7
grid(7,sp.solve(sp.Eq(8,k/6-11),k),"solve linear equation")
# 8
data={0:4000,3:6000,6:9000}
B=dict(A=lambda v:4000+2000*R(v,3),B=lambda v:4000*R(3,2)**v,C=lambda v:4000*R(3,2)**R(v,3),D=lambda v:4000*R(3,2)**(3*v))
mcq(8,{c:all(g(v)==d for v,d in data.items()) for c,g in B.items()},"evaluate each at table values")
# 9
grid(9,[R(20,2)**2-R(6,2)**2],"annulus area over pi")
# 10
u,v=sp.symbols('u v',nonzero=True)
e=45*u**8*v**6/(9*u**2*v**3)
mcq(10,{c:same(e,g) for c,g in dict(A=5*u**6*v**3,B=5*u**4*v**2,C=5*u**10*v**9,D=36*u**6*v**3).items()},"symbolic simplification")
# 11
A0=F(1); bb=A0*F(125,100); cc=bb*F(88,100); pct=(cc-A0)/A0*100
mcq(11,{c:pct==val for c,val in dict(A=10,B=13,C=37,D=110).items()},"c=1.25*0.88a=1.1a")
# 12
area=sp.expand((12+2*x)*(9+x))  # path on two 9-ft sides and the one 12-ft side away from wall
ch=dict(A=(12+x)*(9+x),B=(12+x)*(9+2*x),C=(12+2*x)*(9+2*x),D=(12+2*x)*(9+x))
mcq(12,{c:sp.expand(g-area)==0 for c,g in ch.items()},"outer width 12+2x, depth 9+x")
# 13
ch=dict(A=R(1,2)*(x+4)*(x-1),B=R(1,2)*(x-4)*(x+1),C=R(1,2)*(x+2)*(x-1),D=R(1,2)*(x+4)*(x+1))
mcq(13,{c:all(g.subs(x,px)==py for px,py in [(-4,0),(1,0),(0,-2)]) for c,g in ch.items()},"points (-4,0),(1,0) and y-intercept (0,-2) read from figure")
# 14
kk=sp.symbols('kk')
sol=sp.solve((2*kk-1)*2-(kk+4)*3,kk)
assert all(25**(2*s-1)==125**(s+4) for s in sol)
grid(14,sol,"base 5 exponents equal")
# 15
grid(15,sp.solve(7*0+4*b-52,b),"set x=0")
# 16
e=1/(2/(x+1)-1/(x+4))
ch=dict(A=(x+7)/(x**2+5*x+4),B=-(x+7)/2,C=(x**2+5*x+4)/(x+7),D=(x**2+5*x+4)/(x+9))
mcq(16,{c:same(e,g) for c,g in ch.items()},"symbolic equivalence")
# 17
grid(17,[R(21,6)*16],"p=(21/6)q")
# 18
s=sp.symbols('s')  # SQ
def ok(sq):
    r=((70-sq)/70)**2
    return r/(1-r)==F(9,16)
mcq(18,{c:ok(F(v)) for c,v in dict(A="25.2",B="28",C="40",D="44.8").items()},"similar triangle PS=70-SQ, area ratio triangle:trapezoid = 9:16")
# 19 (figure: dashed line through (0,3),(3,-3); shaded below-left)
m=F(-3-3,3-0)
region=lambda px,py: py<m*px+3
ch=dict(A=lambda p,q_:q_>=-2*p+3,B=lambda p,q_:q_<-2*p+3,C=lambda p,q_:q_<=-2*p+3,D=lambda p,q_:q_<3*p-2)
pts=[(F(i,2),F(j,2)) for i in range(-12,13) for j in range(-12,13)]
mcq(19,{c:all(g(*p)==region(*p) for p in pts) for c,g in ch.items()},"compare membership on half-integer lattice, including boundary points")
# 20
grid(20,[R(40,50)*80*R(30,50)*80],"scale length and width by height")
# 21
grid(21,sp.solve((3*n-1)/5-(n-4)/2-1,n),"solve linear equation")
# 22
area=sp.expand((72-2*x)*(50-2*x))
ch=dict(A=-4*x**2+244*x,B=x**2-122*x+3600,C=4*x**2-122*x+3600,D=4*x**2-244*x+3600)
mcq(22,{c:sp.expand(g-area)==0 for c,g in ch.items()},"(72-2x)(50-2x)")
print(json.dumps(out,indent=1))
