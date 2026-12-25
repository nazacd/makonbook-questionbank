import json, math
from fractions import Fraction as F
import sympy as sp
x,y,t,c,w=sp.symbols('x y t c w',real=True)
out=[]
def mcq(n,res,method):
    ok=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m1-{n:02d}","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(n,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m1-{n:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

mcq(1,{k:f.subs(x,-2)==-40 for k,f in dict(A=-5*x**3,B=5*x**3,C=3*x**5,D=5*x**2).items()},"evaluate each at x=-2")

# real cube root: sign-preserving
cr=lambda v: math.copysign(abs(v)**(1/3),v)
pts=[-3,-2,-1.5,-0.5,0,0.5,1.5,2,3]
def rpow(v,p,q):  # real x^(p/q), q odd
    return cr(v)**p if q==3 else v**p
ex={"A":(5,3),"B":(3,1),"C":(14,3),"D":(9,1)}
mcq(2,{k:all(math.isclose(rpow(v,p,q),cr(v*v)*cr(v**7),rel_tol=1e-9,abs_tol=1e-12) for v in pts) for k,(p,q) in ex.items()},"compare with real cube roots at positive, negative, zero x")

m=F(12*30+30,13)
mcq(3,{"A":m==30,"B":m>30,"C":m<30,"D":False},"mean of 13 squares = (12*30+30)/13, determined")
grid(4,[F(51,3)],"51/3")
slope=F(45-20,10-0)
mcq(5,{k:slope==F(v) for k,v in dict(A="0.4",B="2.5",C="4.5",D="25").items()},"slope from figure points (0,20),(10,45)")
mcq(6,{k:72+18*F(3,5)*n==F(4,5)*18*n for k,n in dict(A=20,B=10,C=5,D=4).items()},"72+10.8n = 0.8*18n")
grid(7,[250-F(2,5)*300],"250-0.4*300")
mcq(8,{k:g+3*g==48 for k,g in dict(A=9,B=12,C=16,D=36).items()},"g+3g=48")
sols=sp.solve(sp.Eq(23-x,x-9),x)
mcq(9,{k:any(2*s==v for s in sols) for k,v in dict(A=32,B=16,C=14,D=7).items()},"solve 23-n=n-9, then 2n")
e=sp.expand(3*x**2+3*y**2-24*x+6*y-57)/3
h=-e.coeff(x,1)/2; k_=-e.coeff(y,1)/2
r2=h**2+k_**2-e.subs({x:0,y:0})
assert sp.expand((x-h)**2+(y-k_)**2-r2-e)==0
grid(10,[sp.sqrt(r2)],"complete the square")
P=14200-1300*t; Q=11800-900*t
a=sp.solve(P-Q,t)[0]; b=P.subs(t,a)
assert a==6 and b==6400
mcq(11,{"A":False,"B":P.subs(t,a)==0 and Q.subs(t,a)==0,"C":P.subs(t,a)==Q.subs(t,a),"D":False},"reasoned: a is the t-coordinate (years) where values are equal; intersection a=6, b=6400 (A describes b)")
m_=[400,240,144,86,52]; d=[m_[i]-m_[i+1] for i in range(4)]
dec=all(v>0 for v in d)
mcq(12,{"A":dec and all(d[i+1]<d[i] for i in range(3)),"B":dec and all(d[i+1]>d[i] for i in range(3)),"C":dec and len(set(d))==1,"D":all(v<0 for v in d) and all(abs(d[i+1])<abs(d[i]) for i in range(3))},"daily differences")
V=F(12*8*25,1000)
mcq(13,{k:V==F(v) for k,v in dict(A="2400",B="240",C="24",D="2.4").items()},"12*8*0.025")
f=sp.Rational(1,4)*(x+6)*(x-2)  # from figure: roots -6,2, vertex (-2,-4)
assert f.subs(x,-2)==-4 and f.subs(x,0)==-3 and f.subs(x,4)==5
g=-f
lead=sp.Poly(g,x).LC(); vx=sp.solve(sp.diff(g,x),x)[0]; V_=(vx,g.subs(x,vx)); rts=set(sp.solve(g,x))
mcq(14,{"A":lead>0 and V_==(2,-4) and rts=={-2,6},"B":lead<0 and V_==(2,4) and rts=={-2,6},"C":lead<0 and V_==(-2,-4) and not rts,"D":lead<0 and V_==(-2,4) and rts=={-6,2}},"negate parabola read from figure")
grid_pts=[(i,j) for i in range(61) for j in range(61)]
ineq={"A":lambda c,w:5*c+2*w>=60,"B":lambda c,w:2*c-5*w>=60,"C":lambda c,w:5*c-2*w>=60,"D":lambda c,w:5*c-2*w<=60}
mcq(15,{k:all(fn(i,j)==(0+5*i-2*j>=60) for i,j in grid_pts) for k,fn in ineq.items()},"exhaustive check against score rule")
s=F(30-42,10-2); days=sp.solve(42+sp.Rational(s.numerator,s.denominator)*(t-2)-6,t)
grid(16,days,"line through (2,42),(10,30), solve =6")
Qa=2*sp.pi/5; Pa=sp.pi-sp.pi/2-Qa
mcq(17,{k:sp.simplify(Qa-Pa-v)==0 for k,v in dict(A=sp.pi/10,B=sp.pi/5,C=3*sp.pi/10,D=3*sp.pi/5).items()},"P = pi/2 - Q")
# boom direction toward base and vertical-down direction, at two points on the boom
def ang(u,v): return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v))))
th=90-63; toward=(-math.cos(math.radians(th)),-math.sin(math.radians(th)))
assert math.isclose(ang((0,-1),toward),63)
second=ang((0,-1),toward)
mcq(18,{k:math.isclose(second,v) for k,v in dict(A=153,B=126,C=117,D=63).items()},"corresponding angles on parallel vertical cables (coordinate model)")
sol=sp.solve([y+4*x-90,y-34],[x,y])
grid(19,[abs(sol[x])],"intersection x-coordinate distance")
rs=sp.solveset(x**2+40-15,x,sp.S.Reals)
mcq(20,{"A":rs==sp.FiniteSet(-5),"B":rs==sp.FiniteSet(-5,5),"C":rs==sp.S.EmptySet,"D":rs==sp.FiniteSet(5)},"solve x^2+40=15 over reals")
fx=5*9**x
mcq(21,{k:all(sp.simplify((fx-g).subs(x,v))==0 for v in [-2,-1,0,sp.Rational(1,2),1,2,3]) for k,g in dict(A=15*3**x,B=5*3**(x+2),C=15**(2*x),D=5*3**(2*x)).items()},"evaluate at several x")
L=sp.symbols('L',positive=True)
ss=sp.solve(L*(22-L)-117,L)
grid(22,[max(ss)],"L(22-L)=117, longer root")
print(json.dumps(out,indent=1,default=str))
