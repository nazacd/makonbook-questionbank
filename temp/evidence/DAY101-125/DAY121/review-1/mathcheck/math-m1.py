import json
from fractions import Fraction as F
import sympy as sp
out=[]
x,t,m,n,h,y,w,d,a,b,k=sp.symbols('x t m n h y w d a b k')
def mcq(q,res,method):
    ok=[c for c,v in res.items() if v]
    out.append(dict(qid=f"math-m1-{q:02d}",answer=ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),choice_results={c:bool(v) for c,v in res.items()},method=method))
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid=f"math-m1-{q:02d}",answer=vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),choice_results=None,all_answers=vals,method=method))
eq=lambda u,v: sp.simplify(u-v)==0

ch={'A':3*t,'B':12*t,'C':12*t+3,'D':3*t+12}
mcq(1,{c:all(e.subs(t,i)==12+sum([3]*i) for i in range(50)) for c,e in ch.items()},"simulate trays and compare each equation")
# corresponding angles congruent iff lines parallel
mcq(2,{c:(3*v==78) for c,v in dict(A=4,B=26,C=34,D=78).items()},"corresponding angles must be equal")
p=sp.Poly(sp.expand((4*x**2+11*x)+3*(2*x**2-5*x)),x)
grid(3,[p.coeff_monomial(x**2)+p.coeff_monomial(x)],"expand and read coefficients")
mcq(4,{c:(-3)**2+v*(-3)==51 for c,v in dict(A=-20,B=-17,C=-14,D=14).items()},"substitute x=-3")
def r5(v):
    s=sp.Symbol('s',positive=True); sol=sp.solve(9*s-3*s-42,s); return any(5*q==v for q in sol)
mcq(5,{c:r5(v) for c,v in dict(A=7,B=14,C=21,D=35).items()},"solve 9s-3s=42, middle 5s")
# figure: (0,9),(1,6),(2,4) read from graph
A0=9; B0=F(6,9); assert A0*B0**2==4
f=A0*sp.Rational(2,3)**x
lim=sp.limit(f,x,sp.oo); zeros=sp.solveset(f,x,sp.S.Reals); der=sp.diff(f,x)
dec=all(der.subs(x,i)<0 for i in range(0,200))
mcq(6,dict(A=lim==0 and zeros==sp.S.EmptySet and dec,B=zeros!=sp.S.EmptySet,C=any(f.subs(x,i)<0 for i in range(200)),D=lim>0 or not dec),"f=9(2/3)^x from figure; limit, zeros, monotonicity")
mcq(7,{c:all(F(13,80)*N==v/100*N for N in (1,7,80)) for c,v in dict(A=F('0.1625'),B=F(13),C=F('16.25'),D=F(80)).items()},"test p% of n = 13n/80")
# figure: p through (0,-3),(5,2); q through (0,6),(5,2)
lp=sp.Eq(y,-3+sp.Rational(2-(-3),5)*x); lq=sp.Eq(y,6+sp.Rational(2-6,5)*x)
s=sp.solve([lp,lq],[x,y])
mcq(8,{c:s[x]+s[y]==v for c,v in dict(A=7,B=5,C=3,D=2).items()},"intersect lines read from figure")
grid(9,[sp.Rational(1200,36+12)],"evaluate S(36)")
grid(10,[N for N in range(0,1000) if 9*320+410*N==5340],"search integer count")
r=lambda u:5+sp.Rational(1,2)*u
inc=sp.pi*r(t+4)**2-sp.pi*r(t)**2
mcq(11,{c:eq(inc,e) for c,e in dict(A=4*sp.pi,B=sp.pi*(2*t+20),C=sp.pi*(2*t+24),D=sp.pi*(2*t+28)).items()},"difference of areas, symbolic")
H=lambda u:12*u+28
mcq(12,{c:H(1)==v for c,v in dict(A=52,B=40,C=28,D=12).items()},"H(1)")
R=sp.Symbol('R',positive=True); R0=sp.solve(2*sp.pi*R-18*sp.pi,R)[0]
mcq(13,{c:sp.pi*R0**2==v*sp.pi for c,v in dict(A=18,B=81,C=162,D=324).items()},"radius from circumference")
S=20+sp.Rational(40-20,10)*x; T=10+sp.Rational(50-10,10)*x
X=sp.solve(S-T,x); assert len(X)==1
mcq(14,{c:S.subs(x,X[0])==v for c,v in dict(A=30,B=20,C=10,D=5).items()},"intersect lines read from figure")
def circ(lhs,rhs):
    poly=sp.expand(lhs-rhs); cx=-poly.coeff(x,1)/2; cy=-poly.coeff(y,1)/2
    r2=cx**2+cy**2-poly.subs({x:0,y:0}); return (cx,cy,r2)
ca=circ((x+5)**2+y**2,12)
def test15(c): cb=circ(*c); return cb[:2]==ca[:2] and 2*sp.pi*sp.sqrt(cb[2])==2*(2*sp.pi*sp.sqrt(ca[2]))
mcq(15,{c:test15(v) for c,v in dict(A=((x+5)**2+y**2,24),B=((x-5)**2+y**2,48),C=((x+5)**2+y**2,48),D=((x+5)**2+y**2,144)).items()},"compare center and circumference")
grid(16,[N for N in range(1,1000) if F(5,2)*N+F(3,2)*(N-1)==F(221,2)],"search tooth count")
route=5+12+11; dist=sp.sqrt(12**2+(5+11)**2)
mcq(17,{c:route-dist==v for c,v in dict(A=28,B=20,C=15,D=8).items()},"Pythagorean distance vs route")
X1=sp.Symbol('X',positive=True); diag=sp.sqrt((6*X1)**2+(18*X1)**2)
mcq(18,{c:eq(diag,e) for c,e in dict(A=6*X1*sp.sqrt(10),B=12*X1*sp.sqrt(2),C=24*X1,D=36*X1*sp.sqrt(10)).items()},"diagonal length")
sol=sp.solveset(sp.Eq(7*x+12,12-5*x),x,sp.S.Reals)
mcq(19,dict(A=sol==sp.S.EmptySet,B=sol==sp.FiniteSet(0),C=sol==sp.FiniteSet(2),D=sol==sp.S.Reals),"solve equation")
# new distance d, old d-6>0; intensity k/d^2
grid(20,[v for v in sp.solve((1/d**2)/(1/(d-6)**2)-sp.Rational(4,9),d) if v>0 and v-6>0],"inverse square, require old distance positive")
C=lambda u:u*(70-5*u)
mcq(21,{c:C(6)-C(4)==v for c,v in dict(A=120,B=100,C=80,D=40).items()},"C(6)-C(4)")
P,M,B1=sp.symbols('P M B1')
s=sp.solve([M*a+B1-10,M*(a+3)+B1-25,M*(a+8)+B1-P],[M,B1,P],dict=True)
grid(22,[s[0][P]],"linear function constraints")
print(json.dumps(out,indent=1))
