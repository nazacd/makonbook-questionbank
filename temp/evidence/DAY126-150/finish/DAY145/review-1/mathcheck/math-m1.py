import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, expand, solve, Poly, div, simplify, sqrt, pi
x,h,y,k=symbols('x h y k')
res=[]
def q(n): return "math-m1-%02d"%n
def mcq(n,cr,method):
    t=[c for c in cr if cr[c]]
    res.append(dict(qid=q(n),answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results={c:bool(v) for c,v in cr.items()},method=method))
def grid(n,vals,method):
    a=[str(v) for v in vals]
    res.append(dict(qid=q(n),answer=a[0] if len(a)==1 else ("none" if not a else "multiple"),choice_results=None,all_answers=a,method=method))

sols={v for v in range(-1000,1001) if abs(8*v)==56}
mcq(1,{c:s==sols for c,s in dict(A={-7},B={-7,7},C={7},D={-48,48}).items()},"search all solutions, compare sets")
mcq(2,{c:5*v==450 for c,v in dict(A=18,B=45,C=85,D=90).items()},"5*length = 450 sq ft")
p=F(40-28,40)
mcq(3,{c:v==p for c,v in dict(A=F(1,12),B=F(3,10),C=F(3,7),D=F(7,10)).items()},"(40-28)/40")
def expo(f):
    r=F(f(1),f(0))
    return f(0)==40 and f(1)==120 and all(F(f(i+1),f(i))==r for i in range(6))
mcq(4,{c:expo(f) for c,f in dict(A=lambda t:3*40**t,B=lambda t:40*80**t,C=lambda t:40*3**t,D=lambda t:80*t+40).items()},"f(0)=40, f(1)=120, constant ratio")
grid(5,solve(R(230,100)*x-345,x),"2.30*a=345")
m=F(5-3,24-0)
mcq(6,{c:v==m for c,v in dict(A=F(1,12),B=F(1,8),C=F(5,24),D=F(12)).items()},"rise over run")
grid(7,[7*s-9 for s in solve(4*x-44,x)],"x=11")
grid(8,solve(y+113-180,y),"figure: parallel rods, co-interior angles sum to 180 (113 and y)")
pts=[(0,18),(120,0)]
mcq(9,{c:all(f(a)==b for a,b in pts) for c,f in dict(A=lambda t:F(-20,3)*t+18,B=lambda t:F(-3,20)*t+120,C=lambda t:F(-3,20)*t+18,D=lambda t:F(3,20)*t+18).items()},"line must pass through labelled (0,18),(120,0)")
mcq(10,{c:3*v+6==90 for c,v in dict(A=10,B=14,C=24,D=28).items()},"3a+6=90")
# Q11: point (5,300) lies on both y=f(x) and y=g(x), with f(0)=800, g(0)=600
drop1,drop2=800-300,600-300
mcq(11,dict(A=True,B=(drop1==300 and drop2==300),C=False,D=False),"reasoned: intersection means equal temperature 300 at x=5; drops are 500 and 300 (not both 300); no info on stopping or on rate")
def prodform(rate,hrs): return expand(rate*hrs-(18*h+54))==0
mcq(12,dict(A=prodform(18,h+3),B=prodform(18,h+36),C=prodform(18,h+54),D=expand(72*h-(18*h+54))==0),"equivalence with 18h+54 in rate*hours form")
e=Poly(3*(2*x**2+5*x-4)-2*(x**2-7*x+3),x)
grid(13,[sum(e.all_coeffs())],"expand 3p-2q, sum coefficients")
d=28; L=F(336,d); assert 7*4==d
mcq(14,{c:v==L for c,v in dict(A=F(28*336),B=F(336,4),C=F(336,7),D=F(336,28)).items()},"28c=336")
T=list(range(10,23)); M=[F(s) for s in "2 3.6 5 6.2 7.4 7.8 8 7.6 7.2 6.4 4.8 3.4 2.2".split()]
assert len(T)==len(M)==13
up=all(M[i+1]>M[i] for i in range(6)); down=all(M[i+1]<M[i] for i in range(6,12))
mcq(15,dict(A=False,B=False,C=up and down,D=False),"reasoned: values read from figure rise to 16 C then fall; A and B describe only part, D wrong since clear curved pattern")
short=[s for s in range(0,47) if s+(s+8)==46]
mcq(16,{c:v in short for c,v in dict(A=15,B=19,C=23,D=27).items()},"s+(s+8)=46")
# Q17: test each choice on a family of polynomials with p(-3)=5
a,b=symbols('a b')
base=[5+(x+3)*g for g in (0,1,x,x**2-4*x+7,2*x**3+1,-3*x+11)]
forms=dict(A=lambda P:P+5,B=lambda P:P-5,C=lambda P:P.subs(x,x+5),D=lambda P:P.subs(x,x-5))
mcq(17,{c:all(expand(f(P)).subs(x,-3)==0 for P in base) for c,f in forms.items()},"factor theorem, value at x=-3 over several p with p(-3)=5")
r=solve(R(-1,10)*x**2+2*x-(R(1,2)*x+R(36,10)),x); assert len(r)==2
dist=abs(r[0]-r[1])
mcq(18,{c:v==dist for c,v in dict(A=R(3),B=R(9,2),C=R(9),D=R(12)).items()},"difference of intersection x-values")
grid(19,[(20**2-18**2)*250],"pi*(20^2-18^2)*250, length unchanged")
def circ(expr):
    X,Y=symbols('X Y')
    # center (-3,5), radius 6
    return expand(expr(X,Y)-((X+3)**2+(Y-5)**2-36))==0
mcq(20,{c:circ(f) for c,f in dict(A=lambda X,Y:X**2+Y**2-6*X+10*Y-2,B=lambda X,Y:X**2+Y**2+3*X-5*Y-2,C=lambda X,Y:X**2+Y**2+6*X-10*Y+28,D=lambda X,Y:X**2+Y**2+6*X-10*Y-2).items()},"center (-3,5), r=6")
ok={c:True for c in "ABCD"}
for AB,BC,t in [(3,4,R(1,3)),(5,12,R(1,5)),(9,16,R(2,5))]:
    A=(0,AB); B=(0,0); C=(BC,0)
    AC=sqrt(AB**2+BC**2); u=(R(BC)/AC,-R(AB)/AC)
    AD=t*AB*R(AB)/AC
    D=(AD*u[0],AB+AD*u[1])
    # E on AB with DE perpendicular to AC
    ey=symbols('ey'); ey0=solve((0-D[0])*u[0]+(ey-D[1])*u[1],ey)[0]
    assert 0<ey0<AB
    AE=AB-ey0; DE=sqrt(D[0]**2+(D[1]-ey0)**2)
    sinC=R(AB)/AC
    for c,v in dict(A=AD/AE,B=DE/AE,C=DE/AD,D=AD/DE).items():
        ok[c]=ok[c] and abs((v-sinC).evalf(50))<1e-30
mcq(21,ok,"coordinates for several right triangles; sin C = AB/AC")
grid(22,solve(R(25,100)*(60-k)+k-R(40,100)*60,k),"0.25(60-k)+k=24")
res.sort(key=lambda r:r['qid'])
print(json.dumps(res,indent=1))
