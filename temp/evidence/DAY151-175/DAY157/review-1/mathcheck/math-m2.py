import json
from fractions import Fraction as F
import sympy as sp
out=[]
def mc(q,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gi(q,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":q,"answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":vals,"method":method})
x,y,a,b,c,k,r=sp.symbols('x y a b c k r',real=True)
# 01
data={1:3,2:12,3:27}
ks={F(v,n*n) for n,v in data.items()}; assert len(ks)==1
gi("math-m2-01",[ks.pop()*16],"V=k r^2, k from table rows")
# 02  h(c)=3c+8 (c = courses)
h=lambda n:3*n+8
step={h(n+1)-h(n) for n in range(50)}
mc("math-m2-02",{"A":h(0)==3,"B":step=={3},"C":False,"D":False},"reasoned: 3 is the per-course increment; footing height is h(0)=8; course count/final height not fixed by h")
# 03
q=sp.symbols('q',positive=True)
gi("math-m2-03",[18+s for s in sp.solve(sp.Eq(18*7,2*q),q)],"solve 18/q=2/7")
# 04
S=sp.pi*8**2
mc("math-m2-04",{n:sp.simplify(v-S)==0 for n,v in zip("ABCD",[8*sp.pi,16*sp.pi,32*sp.pi,64*sp.pi])},"evaluate pi*8^2")
# 05
sol=sp.solve([a*4+b*2-17,b*4+a*2-13],[a,b],dict=True)[0]
ratio=sol[a]/sol[b]
mc("math-m2-05",{n:ratio==v for n,v in zip("ABCD",[sp.Rational(3,7),sp.Rational(17,13),sp.Rational(7,3),sp.Rational(7,2)])},"substitute (4,2), solve a,b")
# 06 line read from figure: (0,6),(12,36)
m=F(36-6,12); f=lambda t:m*t+6
mc("math-m2-06",{"A":all(f(t+1)-f(t)==F(5,2) for t in range(13)),
 "B":(1/m)==F(5,2),"C":f(0)==F(5,2),"D":all(f(t)==F(5,2) for t in range(13))},"reasoned: slope = predicted seconds per added mm; each choice tested against line through (0,6),(12,36)")
# 07
never=lambda kv: sp.solveset(sp.Eq(7*x-6,kv*x+4),x,sp.S.Reals)==sp.S.EmptySet
mc("math-m2-07",{n:never(v) for n,v in zip("ABCD",[-7,7,10,17])},"solveset empty per k")
# 08
xx=sp.symbols('xx',positive=True)
gi("math-m2-08",sp.solve(sp.Eq(xx/24,sp.Rational(5,8)),xx),"tan = x/24")
# 09
gi("math-m2-09",[max(s for s in range(0,1000) if s+40+25<=210)],"max s with s+65<=210")
# 10
t=sp.symbols('t')
e=t-t/4-2*t/5
mc("math-m2-10",{n:sp.simplify(v-e)==0 for n,v in zip("ABCD",[2*t/3,13*t/20,3*t/5,7*t/20])},"symbolic equivalence")
# 11 parallel lines cut transversals proportionally
AC=200+F(200*360,240)
mc("math-m2-11",{n:v==AC for n,v in zip("ABCD",[300,320,500,520])},"intercept theorem AB:BC equal on both roads")
# 12
def above(cv):
    g=2*x**2-12*x+cv
    return sp.minimum(g,x,sp.S.Reals)>0
mc("math-m2-12",{n:above(v) for n,v in zip("ABCD",[10,12,18,23])},"minimum of f > 0")
# 13
sols=sp.solve([y-2*x-15,y-x**2+3*x-1],[x,y],dict=True)
assert len(sols)==2
gi("math-m2-13",[s[y] for s in sols if s[x]<0],"solve system, take x<0")
# 14
d=lambda u:5*u*u
rt=F(d(4)-d(2),d(2)-d(0))
mc("math-m2-14",{n:v==rt for n,v in zip("ABCD",[2,3,4,12])},"distance ratio")
# 15
pairs=[(p,cc) for p in range(1,101) for cc in range(1,101) if 8*p+12*cc==100]
gi("math-m2-15",[len(pairs)],"enumerate 8p+12c=100, p,c>=1")
# 16
M,N=sp.symbols('M N',positive=True)
ex=[sp.sqrt(M)-sp.sqrt(N),sp.sqrt((M-N)/N),(M-N)/(2*N),sp.sqrt(M/N)-1]
tests=[(n0,rv) for n0 in (100,7,2500) for rv in (sp.Rational(1,10),sp.Rational(1,2),2,3)]
mc("math-m2-16",{n:all(sp.simplify(v.subs({N:n0,M:n0*(1+rv)**2})-rv)==0 for n0,rv in tests) for n,v in zip("ABCD",ex)},"M=N(1+r)^2 tested on many N,r")
# 17
ch=F(13,10)*F(9,10)-1
mc("math-m2-17",{n:v==ch for n,v in zip("ABCD",[F(17,100),F(20,100),F(43,100),F(117,100)])},"1.3*0.9-1")
# 18
bal=lambda rv:(1000*(1+rv)-600)*(1+rv)-550
mc("math-m2-18",{n:bal(v)==0 for n,v in zip("ABCD",[F(75,1000),F(1,10),F(15,100),F(21,100)])},"final balance zero for each rate")
# 19
gi("math-m2-19",[15*F(6,10)*20],"arc r*theta times 20 beats")
# 20
R=sp.symbols('R',positive=True)
Rs=sp.solve(sp.Eq(sp.pi*(R+10)**2-sp.pi*R**2,1900*sp.pi),R)
assert len(Rs)==1
mc("math-m2-20",{n:v==2*Rs[0] for n,v in zip("ABCD",[90,100,180,200])},"solve area increase for radius; diameter=2R")
# 21
mc("math-m2-21",{n:(L>30-L and L==2*(30-L)-6) for n,L in zip("ABCD",[18,20,22,24])},"L=2(30-L)-6 and L longer")
# 22 line k through (-3,1),(3,-3)
mk=sp.Rational(-3-1,3-(-3)); kline=mk*(x+3)+1
gs=[-sp.Rational(2,3)*x+4,sp.Rational(3,2)*x+4,-sp.Rational(2,3)*x-1,-sp.Rational(3,2)*x+4]
mc("math-m2-22",{n:g.subs(x,0)==4 and sp.solveset(sp.Eq(g,kline),x,sp.S.Reals)==sp.S.EmptySet for n,g in zip("ABCD",gs)},"g(0)=4 and no intersection with k")
print(json.dumps(out,indent=1,default=str))
