import json
from fractions import Fraction as F
from sympy import *
x,a,b,k,t,n,c=symbols('x a b k t n c',real=True)
out=[]
def mcq(q,res,method):
    tr=[l for l,v in res.items() if v]
    out.append(dict(qid=f"math-m2-{q:02d}",answer=tr[0] if len(tr)==1 else ("none" if not tr else "multiple"),choice_results={l:bool(v) for l,v in res.items()},method=method))
def grid(q,vals,method):
    s=[str(v) for v in vals]
    out.append(dict(qid=f"math-m2-{q:02d}",answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=method))
def ch(vals,pred): return {l:pred(v) for l,v in zip("ABCD",vals)}
m,q_=symbols('m q')
s=solve([m+q_-6,2*m+q_-10],[m,q_])
mcq(1,ch([14,8,4,2],lambda v:v==s[q_]),"solve linear f from two points, take f(0)")
grid(2,solve(Eq(15,60-9*t),t),"solve linear equation")
N=solve(Rational(20,100)*n-14,n)
grid(3,[Rational(60,100)*v for v in N],"solve 0.2n=14, compute 0.6n")
assert [2**i-1 for i in (1,2,3)]==[1,3,7]
mcq(4,ch([1,F(1,2),0,-1],lambda v:v==2**0-1),"evaluate 2^0-1; other table rows verified")
best=max(14*r+21 for r in range(0,4))
mcq(5,ch([63,42,35,21],lambda v:v==best),"max over r=0..3")
# line read from figure: passes (2,5),(10,17); x=tracks, y=hours
hrs=lambda v:5+F(17-5,10-2)*(v-2)
cost=lambda v:F(1,2)*60*hrs(v)+50
mcq(6,ch([lambda v:F(3,4)*v+51,lambda v:45*v+52,lambda v:45*v+60,lambda v:45*v+110],lambda g:all(g(v)==cost(v) for v in range(0,13))),"best-fit line from figure, convert hours to minutes, add fee")
f=-x**2+8*x+c
xv=solve(diff(f,x),x)[0]; cv=solve(f.subs(x,xv)-21,c)[0]
mcq(7,ch([37,21,16,5],lambda v:v==f.subs({c:cv,x:8})),"vertex gives c, evaluate f(8)")
bs=solve(15*(a-5)+25*b-525,b)[0]
mcq(8,ch([-R*a+K for R,K in [(Rational(3,5),18),(Rational(3,5),24),(-Rational(3,5),24),(Rational(5,3),40)]],lambda e:simplify(e-bs)==0),"solve for b")
p=simplify(6*5**(x+1)/(6*5**x)); grid(9,[p],"ratio g(x+1)/g(x)")
def pos(kv):
    sol=solve(Eq(kv*x+4,3*x-8),x); return len(sol)==1 and sol[0]>0
ks=[Rational(i,4) for i in range(-400,401)]
mcq(10,ch([lambda v:v<3,lambda v:0<v<3,lambda v:v>3,lambda v:v!=3],lambda S:all(S(v)==pos(v) for v in ks)),"test k grid -100..100: positive solution iff set membership")
base=set(solve(x**2+4*x-21,x))
mcq(11,ch([(x-7)*(x+3),(x+7)*(x-3)-21,(x+7)*(x-3),x*(x+4)],lambda e:set(solve(e,x))==base),"compare solution sets")
E=(sqrt(4*x+49)-7)/(6*x); r=sqrt(4*x+49)
mcq(12,ch([1/(3*sqrt(x)),2/(3*r+21),2/(3*r-21),2/(3*r+7)],lambda e:all(abs(N_) < 1e-30 for N_ in [(E-e).subs(x,v).evalf(50) for v in [Rational(1,7),1,6,30,1000]])),"numeric equality at several x>0 (rationalization)")
sols=[R for R in range(1,241) if 240%R==0 and F(240,R)-F(240,R+3)==4]
mcq(13,ch([12,15,16,20],lambda v:v in sols),f"search rows: {sols}")
ratio=F(12-6,4)/F(6-4,4)
mcq(14,ch([3,2,F(3,2),F(4,3)],lambda v:v==ratio),"average rates from figure points (0,12),(4,6),(8,4)")
def complete(e):
    if expand(e-(2*x**3-98*x))!=0: return False
    for fac,_ in factor_list(e)[1]:
        pass
    args=Mul.make_args(e)
    return all(z.is_number or (z.is_Pow and factor(z.base)==z.base) or factor(z)==z for z in args)
mcq(15,ch([2*x*(x-7)**2,2*x*(x-7)*(x+7),2*(x-7)*(x+7),2*x*(x-49)*(x+49)],complete),"expand equals and factors irreducible")
mass=25*12*16*F(2,10)*F(5,2)
mcq(16,ch([12000,2400,960,384],lambda v:v==mass),"volume*density*25")
area=8*F(5,2)+11*F(8,5); pw=8*400+11*250
A,P=area<=40,pw>=6200
mcq(17,ch([(True,True),(False,True),(True,False),(False,False)],lambda v:v==(A,P)),f"area={area}, power={pw}")
grid(18,[F(3,4)*14],"similar triangles: height proportional to length along trunk")
S,B,L=symbols('S B L')
s=solve([3*S+7*B-L,5*S+2*B-L,S-B-18],[S,B,L],dict=True)
grid(19,[d[L] for d in s if d[S]>0 and d[B]>0],"solve 3s+7b=L=5s+2b, s=b+18")
d=Rational(34); AC=16
# C on circle with diameter AB: solve coordinates
u,v=symbols('u v',real=True); Rr=d/2
pts=solve([u**2+v**2-Rr**2,(u+Rr)**2+v**2-AC**2],[u,v],dict=True)
areas={abs(2*Rr*p_[v])/2 for p_ in pts}
assert len(areas)==1
mcq(20,ch([480,272,240,30],lambda z:z in areas),"coordinates of C on circle radius 17, area with diameter base")
mcq(21,ch([F(96,1000),F(625,1000),F(96,100),F(16,10)],lambda z:z==F(96,60)),"96/60")
import itertools
A0=[F(19,2),F(37,2)]  # mean 14, range 9
data=[A0,[F(11),F(11),F(20)]]
def st(D): return (sum(D)/len(D),max(D)-min(D))
assert all(st(D)==(14,9) for D in data)
got={st([50-3*z for z in D]) for D in data}
mcq(22,ch([(8,9),(8,27),(8,23),(36,27)],lambda z:got=={z}),"transform sample sets with mean 14 range 9")
print(json.dumps(out,indent=1))
