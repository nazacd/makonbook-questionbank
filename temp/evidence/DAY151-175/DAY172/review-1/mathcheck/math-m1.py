import json, math, random, itertools
from fractions import Fraction as F
import sympy as sp
x,y,p,r,k,b,c=sp.symbols('x y p r k b c',real=True)
out=[]
def mc(q,res,method):
    t=[a for a,v in res.items() if v]
    out.append({"qid":"math-m1-%02d"%q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":{a:bool(v) for a,v in res.items()},"method":method})
def gr(q,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m1-%02d"%q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
eq=lambda a,b_: sp.simplify(a-b_)==0
ch=lambda d,f:{a:f(v) for a,v in d.items()}

# 1 figure points (0,50),(10,30)
m=F(30-50,10); gr(1,sp.solve(50+sp.Rational(m.numerator,m.denominator)*x,x),"line through (0,50),(10,30) set to zero")
# 2
mc(2,ch(dict(A=lambda n:3*n+2,B=lambda n:F(3,2)*n,C=lambda n:6*n,D=lambda n:5*n),lambda f:all(f(n)==(n*3)*2 for n in range(0,50))),"test p=0..49 against 3 wheel turns x 2 m")
# 3
s,mi=sp.symbols('s mi'); so=sp.solve([2*s-5*mi,s+mi-14],[s,mi],dict=True)[0]
mc(3,ch(dict(A=2,B=3,C=4,D=6),lambda v:so[s]-so[mi]==v),"solve ratio and total")
# 4
def vert(e):
    xv=sp.solve(sp.diff(e,x),x)[0]; return (xv,e.subs(x,xv))
mc(4,ch(dict(A=x**2+7,B=(x-7)**2,C=x**2-7*x,D=7*x**2),lambda e:vert(e)==(0,0)),"compute each vertex")
# 5
T=(2*x+3)*(5*x)+x*x
mc(5,ch(dict(A=10*x**2+15*x,B=11*x**2+15*x,C=11*x**2+3,D=11*x**4+15*x),lambda e:eq(e,T)),"rectangle plus square")
# 6
mc(6,ch(dict(A=8,B=17,C=20,D=80),lambda v:4*v+6*15==170),"substitute into total cost")
# 7 figure points (0,1),(4,3)
mf=sp.Rational(3-1,4-0)
mc(7,ch(dict(A=(-2,1),B=(-sp.Rational(1,2),1),C=(sp.Rational(1,2),1),D=(2,1)),lambda l:l[0]*mf==-1 and l[1]==1),"perpendicular slope and same y-intercept as f")
# 8 exhaustive over min/max/sum extremes of integer data plus random rationals
def stats(d): return F(sum(d))/len(d), max(d)-min(d)
data=[list(t) for t in itertools.combinations_with_replacement(range(40,47),9)]
random.seed(1); data+=[[F(random.randint(4000,4600),100) for _ in range(9)] for _ in range(2000)]
pairs=[(stats(d),stats(d+[0])) for d in data]
mc(8,{"A":all(n[0]>o[0] and n[1]>o[1] for n,o in pairs),"B":all(n[0]>o[0] and n[1]<o[1] for n,o in pairs),"C":all(n[0]<o[0] and n[1]==o[1] for n,o in pairs),"D":all(n[0]<o[0] and n[1]<o[1] for n,o in pairs)},"exhaustive integer datasets 40..46 plus random samples")
# 9
est=F(94-64,12-2); d9=dict(A=F(3,10),B=F(3),C=F(53,10),D=F(30))
mc(9,ch(d9,lambda v:v==est),"slope between first and last rows = %s"%est)
# 10
j,B=sp.symbols('j B'); gr(10,[sp.solve([B-7*j-250,8*j-B-150],[j,B],dict=True)[0][j]],"solve jar system")
# 11
sols=sp.solve([x-y**2,x+y-30],[x,y],dict=True); gr(11,[d[x] for d in sols if d[y]>0],"intersection with y>0")
# 12
g=lambda t:5*t**2+9
mc(12,ch(dict(A=80*x**2+9,B=80*x**2+36,C=20*x**2+9,D=20*x**2+36),lambda e:eq(e,g(4*x))),"compose g(4x)")
# 13
f=lambda C:F(18,10)*C+32
iv=(f(F(235,10)),f(F(265,10)))
d13=dict(A=("42.3","47.7"),B=("42.3","111.7"),C=("75.5","78.5"),D=("74.3","79.7"))
mc(13,ch(d13,lambda t:(F(t[0]),F(t[1]))==iv),"convert 25 +/- 1.5 C endpoints to F")
# 14
L,S=sp.symbols('L S'); gr(14,[sp.solve([4*L+3*S-2580,4*L+7*S-3620],[L,S])[S]],"linear system")
# 15
ok=[n for n in range(-1000,1000) if 5*n-8<31]; gr(15,[max(ok)],"search integers")
# 16
cv=25; bs=[v for v in sp.solve(cv-b**2/4+11,b) if v<0]
ks=[v for bv in bs for v in sp.solve(x**2+bv*x+cv-25,x) if v!=0]
mc(16,ch(dict(A=6,B=10,C=12,D=36),lambda v:v in ks),"c=25, min c-b^2/4=-11, b<0, k=%s"%ks)
# 17 coordinates
A=sp.Point(0,0);Bp=sp.Point(17,0);E=sp.Point(7,24)
gr(17,[sp.simplify(A.distance(Bp)+Bp.distance(E)+E.distance(A))],"coordinates A(0,0), B(17,0), E(7,24)")
# 18
e1=sp.Eq(4*x-3*y,22)
def only(e):
    s_=sp.solve([e1,e],[x,y],dict=True)
    return len(s_)==1 and s_[0]=={x:4,y:-2}
mc(18,ch(dict(A=sp.Eq(3*x+5*y,2),B=sp.Eq(5*x+3*y,26),C=sp.Eq(3*x+5*y,14),D=sp.Eq(8*x-6*y,44)),only),"system must have unique solution (4,-2)")
# 19
h=sp.Rational(3,2)*2*r; area=2*sp.pi*r**2+2*sp.pi*r*h
mc(19,ch(dict(A=3*sp.pi*r**3,B=8*sp.pi*r**2,C=7*sp.pi*r**2,D=6*sp.pi*r**2),lambda e:eq(e,area)),"two bases plus lateral area")
# 20
t=(sp.pi*36/2)/(3*sp.pi)
mc(20,ch(dict(A=54,B=24,C=12,D=6),lambda v:t==v),"semicircle length / speed")
# 21
mc(21,ch(dict(A=3*x**2-7*x,B=3*x**2+7*x+1,C=3*x**2-7*x+1,D=3*x**2-7*x+x),lambda e:sp.expand(5*x*e-(15*x**3-35*x**2+5*x))==0),"expand 5x*Q")
# 22
gr(22,sp.solve(4*x-3-sp.Rational(50,2),x),"midsegment is half of PR")
print(json.dumps(out,indent=1))
