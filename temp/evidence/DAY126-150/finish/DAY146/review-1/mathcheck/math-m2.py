import json, statistics
from fractions import Fraction as F
import sympy as sp
x,y,h,k,r,s,c,t=sp.symbols('x y h k r s c t', real=True)
out=[]
def mcq(n,res,method):
    good=[a for a in res if res[a]]
    out.append(dict(qid="math-m2-%02d"%n,answer=good[0] if len(good)==1 else ("none" if not good else "multiple"),choice_results={a:bool(v) for a,v in res.items()},method=method))
def grid(n,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid="math-m2-%02d"%n,answer=vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),choice_results=None,all_answers=vals,method=method))
def C(a,b,cc,d): return dict(A=a,B=b,C=cc,D=d)

# 1: angles a,a,o,o around a point
o=sp.solve([2*x-74, 2*x+2*y-360],[x,y])[y]
mcq(1,{a:o==v for a,v in C(37,74,106,143).items()},"2a=74, 2a+2o=360")
w=sp.solve(x+5*x+x-84,x)[0]; grid(2,[5*w],"w+5w+w=84")
d=[v for v in sp.solve(x**2+sp.Rational(12,10)**2-sp.Rational(37,10)**2,x) if v>0]
grid(3,d,"figure: half-width 1.2, side 3.7, Pythagorean theorem")
grid(4,sp.solve(x-sp.Rational(60,100)*x-36,x),"40% of n = 36")
# 5: brute force
req=lambda s_,t_: s_>=8*t_
forms=C(lambda s_,t_:8*s_>=t_,lambda s_,t_:s_<=8*t_,lambda s_,t_:s_>=8*t_,lambda s_,t_:s_>=t_+8)
mcq(5,{a:all(f(i,j)==req(i,j) for i in range(0,200) for j in range(0,30)) for a,f in forms.items()},"exhaustive grid of (s,t)")
lo,hi=F('5.2'),F('6.4'); m,e=sp.symbols('m e')
sol=sp.solve([m-e-sp.Rational(52,10),m+e-sp.Rational(64,10)],[m,e])
mcq(6,{a:sol[e]==sp.Rational(v) for a,v in C('3/5','6/5','16/5','29/5').items()},"mean-e=5.2, mean+e=6.4")
# 7: figure line through (0,60),(5,260)
line=lambda u: 60+F(260-60,5)*u
grid(7,[line(4)-line(1)],"figure: y(4)-y(1)")
pts=[(0,12),(1,32),(2,52)]
sl={F(b[1]-a[1],b[0]-a[0]) for a in pts for b in pts if a[0]<b[0]}
assert len(sl)==1
mcq(8,{a:v in sl for a,v in C(F(1,20),F(12),F(20),F(40)).items()},"slope from table")
root=[v for v in sp.solve(x**2+14*x-95,x) if v>0][0]
side=root+sp.Rational(14,2)
assert sp.expand((x+7)**2-(x**2+14*x+49))==0
mcq(9,{a:side==v for a,v in C(5,12,19,144).items()},"side = positive root + 7")
M=max(F(n,10) for n in range(0,2001) if F(17,20)*F(n,10)<=90 and F(3,20)*F(n,10)<=F('10.2'))
mcq(10,{a:M==F(v) for a,v in C('12','47.6','57.8','68').items()},"max mass with both metal limits (search step 0.1)")
T=C([0,6,5,7,4],[6,6,6,6,6],[3,5,7,5,3],[1,2,1,2,1])
mcq(11,{a:statistics.pvariance([F(v) for v in l])==0 for a,l in T.items()},"variance of each row")
ex=C(4*x*(2*x-5),-4*x*(2*x+5),-4*x*(2*x-5),-4*x*(2*x-5*x))
mcq(12,{a:sp.expand(v-(20*x-8*x**2))==0 for a,v in ex.items()},"expand each product")
f=lambda u:(u+7)*(u-3)
zg=set(sp.solve(f(2*x),x))
Z=C({-14,6},{sp.Rational(-7,2),sp.Rational(3,2)},{-7,3},{-9,1})
mcq(13,{a:set(map(sp.sympify,v))==zg for a,v in Z.items()},"solve f(2x)=0")
a_=sp.symbols('a',positive=True)
ratio=sp.simplify((1/a_**3)/(1/(3*a_)**3))
mcq(14,{a:ratio==v for a,v in C(sp.Rational(1,27),3,9,27).items()},"equal mass, density inverse to volume")
data=[(1,14),(3,2),(4,-4),(6,-16)]
sm=F(2-14,2); Tf=lambda u:14+sm*(u-1)
assert all(Tf(u)==v for u,v in data)
E=C(8-6*h,20-6*h,22-6*h,32-6*h)
target=14+sp.Rational(sm.numerator,sm.denominator)*((2+h)-1)
mcq(15,{a:sp.expand(v-target)==0 for a,v in E.items()},"T(2+h) from linear table")
# 16: figure points (0,1),(2,16)
b=[v for v in (sp.sqrt(16),-sp.sqrt(16)) if v>0]
mcq(16,{a:sp.simplify(b[0]**v-32)==0 for a,v in C(sp.Rational(5,2),sp.Integer(5),sp.Integer(8),sp.Integer(10)).items()},"figure: b^2=16, test b^k=32")
val=sp.expand((15*r-6*s+4).subs(s,(5*r-7)/2))
mcq(17,{a:val==v for a,v in C(11,21,25,33).items()},"substitute s from line")
# 18: parabola y=A(x+6)^2+9
A=sp.symbols('A')
Av=sp.solve(A*(-2+6)**2+9-1,A)[0]
others=[v for v in sp.solve(Av*(x+6)**2+9-1,x) if v!=-2]
mcq(18,{a:others==[v] for a,v in C(-10,-6,-4,2).items()},"solve parabola=1")
sol=sp.solve([9*x+4*y-127,4*x+9*y-107],[x,y]); grid(19,[sol[x]+sol[y]],"linear system")
# 20: count distinct real roots; breakpoints are k=81 (disc 0) and k with root 9
def nroots(kv): return len(set(sp.real_roots(sp.Poly((x-9)*(x**2-18*x+kv),x))))
bps=sorted(set(sp.solve(sp.discriminant(x**2-18*x+k,x),k))|set(sp.solve((x**2-18*x+k).subs(x,9),k)))
assert bps==[81]
assert all(nroots(v)==3 for v in range(-200,81)) and all(nroots(v)==1 for v in range(81,300))
grid(20,[min(v for v in range(-200,300) if nroots(v)==1)],"root count search; only breakpoint k=81, 3 roots below it")
p,q=sp.symbols('p q')
sol=sp.solve([p+2*q-(6*x**2-3*x+4),p-q-(3*x**2+9*x-5)],[p,q])
E=C(x**2-4*x+3,5*x**2+x+1,4*x**2+5*x-2,9*x**2+6*x-1)
mcq(21,{a:sp.expand(sol[p]+sol[q]-v)==0 for a,v in E.items()},"solve for p and q")
F_=lambda u:(u-7)**2-10
grid(22,[v for v in sp.solve(F_(c)-F_(0),c) if v>0],"g(0)=f(c)=f(0), c>0")
print(json.dumps(out,indent=1))
