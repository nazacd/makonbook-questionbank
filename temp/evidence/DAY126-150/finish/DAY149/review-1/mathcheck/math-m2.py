import json, itertools
from fractions import Fraction as F
from sympy import *
x,y,t,m,k,w,s,h,a,b=symbols('x y t m k w s h a b')
out=[]
def mcq(n,res,method):
    ok=[c for c,v in res.items() if v]
    out.append({"qid":f"math-m2-{n:02d}","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(n,sols,method):
    sols=[str(v) for v in sols]
    out.append({"qid":f"math-m2-{n:02d}","answer":sols[0] if len(sols)==1 else ("none" if not sols else "multiple"),"choice_results":None,"all_answers":sols,"method":method})
def same(e1,e2): return simplify(e1-e2)==0

L=lambda v:v/4+12
mcq(1,{c:simplify(L(x+v)-L(x))==1 for c,v in dict(A=S(4),B=S(13),C=S(16),D=S(48)).items()},"L(x+d)-L(x)=1")
grid(2,solve(Eq(3*5+4,2*5+k),k),"solve f(5)=g(5)")
# bronze height = wax*(1-2/100)
truth=solve(x*(1-Rational(2,100))-147,x)
eqs=dict(A=Rational(98,100)*x-147,B=Rational(102,100)*x-147,C=Rational(2,100)*x-147,D=x-Rational(98,100)*147)
mcq(3,{c:solve(e,x)==truth for c,e in eqs.items()},"equation solution set equals wax height")
# museum: random distinct datasets with the maximum raised
import random, statistics as st
random.seed(1)
inv=dict(A=True,B=True,C=True,D=True)
for _ in range(5000):
    d=sorted(random.sample(range(1,1000),9)); e=d[:-1]+[d[-1]+random.randint(1,500)]
    f=dict(A=lambda z:F(sum(z),9),B=lambda z:max(z)-min(z),C=st.median,D=sum)
    for c in inv: inv[c]&=f[c](d)==f[c](e)
mcq(4,inv,"random trials: statistic invariant when max raised")
ex=dict(A=lambda p:1-p,B=lambda p:p-1,C=lambda p:1/p if p else None,D=lambda p:-p)
mcq(5,{c:all(f(F(d,N))==F(N-d,N) for N in range(1,30) for d in range(0,N+1)) for c,f in ex.items()},"exhaustive box counts")
totals={2*i+3*j for i in range(28) for j in range(19) if 2*i+3*j==54}
grid(6,[b_ for b_ in range(100) if 2*b_ in totals],"2b=54 wheels")
mcq(7,{c:3*v-12==v+48 for c,v in dict(A=15,B=18,C=20,D=30).items()},"substitute choices")
edge=cbrt(2)
mcq(8,{c:simplify((3*edge)**3-v)==0 for c,v in dict(A=18,B=54,C=162,D=216).items()},"(3e)^3 with e^3=2")
sm=symbols('sm',positive=True)
grid(9,[v+4 for v in solve(sm**2+(sm+4)**2-170,sm)],"s^2+(s+4)^2=170, larger side")
# figure: AD=20, DB=30, DE=24
AD,DB,DE=20,30,24
BC=F(DE*(AD+DB),AD)
mcq(10,{c:v==BC for c,v in dict(A=F(48,5),B=F(36),C=F(54),D=F(60)).items()},"similar triangles, figure AD=20 DB=30 DE=24")
r=Rational(10,2); circ=(x-0)**2+(y-4)**2-r**2
eq=dict(A=x**2+(y+4)**2-25,B=x**2+(y-4)**2-25,C=(x-4)**2+y**2-25,D=x**2+(y-4)**2-100)
mcq(11,{c:expand(e-circ)==0 for c,e in eq.items()},"center (0,4), radius 5")
P=9*x**4+5*x**2-4
fs=dict(A=(3*x-2)*(3*x+2)*(x-1)*(x+1),B=(9*x**2+4)*(x-1)*(x+1),C=(3*x-2)*(3*x+2)*(x**2+1),D=(3*x-2)*(3*x+2)*(x+1)**2)
def complete(e):
    facs=Mul.make_args(e)
    return all(len(factor_list(f)[1])==1 and factor_list(f)[1][0][1]==1 for f in facs if not f.is_Pow)
mcq(12,{c:expand(e-P)==0 and complete(e) for c,e in fs.items()},"expand equals P and factors irreducible")
xv=solve(6*x-26-(4*x+6),x)[0]; ang=6*xv-26
mcq(13,{c:v==180-ang for c,v in dict(A=16,B=70,C=94,D=110).items()},"vertical angles equal; supplement")
mcq(14,{c:(v not in (4,-4)) and F(1,v-4)+F(3,v+4)==F(20,v*v-16) for c,v in dict(A=3,B=5,C=7,D=9).items()},"substitute choices")
ch=dict(A=50*Rational(3,4)**t,B=50*3**(t/4),C=50*3**t,D=50*3**(4*t))
mcq(15,{c:e.subs(t,0)==50 and e.subs(t,4)==150 for c,e in ch.items()},"f(0)=50, f(4)=150")
R=lambda tt:5000*Rational(11,10)**tt
ch=dict(A=lambda mm:R(Rational(mm,12)),B=lambda mm:R(Rational(mm+2,12)),C=lambda mm:R(2+12*mm),D=lambda mm:R(2+Rational(mm,12)))
mcq(16,{c:all(simplify(f(mm)-R((2017-2015)+Rational(mm,12)))==0 for mm in range(0,30)) for c,f in ch.items()},"S(m)=R(2+m/12)")
pts=[(-3,1),(3,5),(9,9)]
A_,B_,C_=Matrix([[px,py,1] for px,py in pts]).nullspace()[0]
def nosol(kv):
    M=Matrix([[A_,B_],[6,kv]]); Aug=Matrix([[A_,B_,-C_],[6,kv,7]])
    return M.rank()<Aug.rank()
mcq(17,{c:nosol(v) for c,v in dict(A=-9,B=-4,C=4,D=9).items()},"rank test of system")
ra=diff(12*t+30,t); wt=solve(Eq(0.25*w-5 if False else w/4-5,t),w)[0]; rb=diff(wt,t)
mcq(18,{c:ra/rb==v for c,v in dict(A=Rational(1,48),B=Rational(1,3),C=S(3),D=S(48)).items()},"rate A / rate B (invert g)")
sols=[v for v in (F(i,10) for i in range(0,2000)) if abs(v-64)==3]
j=dict(A=False,B=all(v==3*64 for v in sols),C=all(v==64+3 for v in sols),D=set(sols)=={64+3,64-3})
mcq(19,j,"reasoned: D(c)=3 means |c-64|=3; A swaps roles; B,C,D tested against solution set")
hh=symbols('hh',positive=True)
grid(20,solve(Abs(hh/Rational(3,4)-hh/Rational(6,5))-15,hh) if False else solve(hh/Rational(3,4)-hh/Rational(6,5)-15,hh),"h/(3/4)-h/(6/5)=15")
rs=set(r_ for r_ in solve((x**2-6*x)**2+2*(x**2-6*x)-63,x) if r_.is_real); tot=sum(rs)
mcq(21,{c:tot==v for c,v in dict(A=6,B=9,C=10,D=12).items()},f"distinct real roots {sorted(rs)}")
wd=symbols('wd',positive=True)
v2=15*(1+Rational(1,2)); rate=v2*wd*(1-Rational(1,5))*3600/10**6
grid(22,solve(rate-Rational(972,100),wd),"1.5*15 * 0.8w * 3600 / 1e6 = 9.72")
print(json.dumps(out,indent=1))
