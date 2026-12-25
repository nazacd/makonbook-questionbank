import json, math
from fractions import Fraction as F
import sympy as sp
x,y,n,P,a,b,k=sp.symbols('x y n P a b k')
out=[]
def mcq(q,res,m):
    t=[c for c,v in res.items() if v]
    out.append({"qid":f"math-m2-{q:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":{c:bool(v) for c,v in res.items()},"method":m})
def grid(q,sols,m):
    s=[str(v) for v in sols]
    out.append({"qid":f"math-m2-{q:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":m})
L='ABCD'
def ch(vals,f): return {c:f(v) for c,v in zip(L,vals)}

mcq(1,ch([F(1,3)*x-F(2,3),2*x+1,3*x+2,4*x-1],lambda h:h.subs(x,-1)==-1 and h.subs(x,3)==11),"substitute both points")

votes=range(46); passes={v for v in votes if v>45-v}
mcq(2,ch([lambda v:v>45,lambda v:v>v-45,lambda v:v>45-v,lambda v:45-v>v],lambda f:{v for v in votes if f(v)}==passes),
 "solution set over y=0..45 equals passing set; note B is a tautology (true for every y), so it is trivially also 'necessary' under a literal reading of 'must be true'")

slope=F(-5-7,2-(-2))
mcq(3,ch([-6,-3,F(-1,3),3],lambda m:7+m*4==-5),f"slope={slope}")
mcq(4,ch([30,40,60,120],lambda c:36*c==1440+12*c),"income equals charge")
base=P*sp.Rational(102,100)**n*sp.Rational(102,100)**2
vals={n:5,P:1000}
mcq(5,ch([P*sp.Rational(102,100)**(2*n),P*sp.Rational(102,100)**(n+2),2*P*sp.Rational(102,100)**n,P*sp.Rational(204,100)**n],
 lambda e:all(e.subs({n:i,P:1000})==base.subs({n:i,P:1000}) for i in range(6))),"compare with two more multiplications for several n")

# read from figure
un=[(2,22),(3,28),(4,42),(5,46),(6,58),(7,64),(8,78)]
lab={'A':(6,30),'B':(1,10),'C':(9,88),'D':(10,84)}
def fit(pts):
    N=len(pts);sx=sum(p[0] for p in pts);sy=sum(p[1] for p in pts)
    m=F(N*sum(p*q for p,q in pts)-sx*sy,N*sum(p*p for p,_ in pts)-sx*sx)
    return m,(sy-m*sx)/N
allp=un+list(lab.values())
def resid(p):
    m,c=fit([q for q in allp if q!=p]); return abs(p[1]-m*p[0]-c)
r={c:resid(p) for c,p in lab.items()}
m0,c0=fit(un); r0={c:abs(p[1]-m0*p[0]-c0) for c,p in lab.items()}
mcq(6,{c:r[c]==max(r.values()) and r0[c]==max(r0.values()) for c in L},"largest residual, both leave-one-out fit and fit of unlabeled points (values read from figure): K")

U=lambda d:96-8*d
mcq(7,ch([40,56,88,96],lambda v:v==U(0)-U(5)),"U(0)-U(5)")

# right angle at C: AB=1, BC=sinA
s=F(28,100); A=math.asin(0.28); B=math.pi/2-A
assert abs(math.cos(B)-float(s))<1e-12
grid(8,["0.28"],"cos B = BC/AB = sin A = 7/25 (also 7/25)")

f=lambda t:10*F(4)**t
assert [f(t) for t in (-1,0,1,2)]==[F(5,2),10,40,160]
mcq(9,ch([64,16,6,3],lambda t:f(t)-640==0),"f=10*4^x, g(x)=0")
def after(p):
    q=F(p,2)+6; return q-q/3
mcq(10,ch([48,60,72,108],lambda p:after(p)==20),"simulate two stops")
mcq(11,ch([34,17,13,4],lambda c:2*c==5*(21-c)+14),"cup=21-can")

fx=4*x**2-44*x+150
vx=sp.solve(sp.diff(fx,x),x)[0]
grid(12,[fx.subs(x,vx)],"minimum of quadratic with positive leading coefficient")

def var(d):
    m=F(sum(d),len(d)); return sum((v-m)**2 for v in d)/len(d)
mcq(13,ch([[-6,-1,0,1,6],[2,2,5,8,8],[3,6,9,12,15],[7]*5],lambda d:var(d)==0),"variance zero")
grid(14,sorted({sp.expand((2*r-14)**2) for r in sp.solve(x**2-14*x-5,x)},key=str),"evaluate at both roots")

pr=sp.Poly(sp.expand((x**2+a*x+5)*(x**2-3*x+b)),x)
sol=sp.solve([pr.coeff_monomial(x**3)-3,pr.coeff_monomial(x)-33],[a,b],dict=True)
assert len(sol)==1
c2=pr.coeff_monomial(x**2).subs(sol[0])
mcq(15,ch([-10,-5,13,31],lambda v:v==c2),f"solve a,b={sol[0]}, x^2 coefficient {c2}")

v=sp.symbols('v',positive=True)
sv=sp.solve(sp.Eq(150/v-150/(sp.Rational(5,2)*v),36),v)
grid(16,[str(s_) for s_ in sv],"time difference equation (5/2 = 2.5)")
if out[-1]["answer"]=="5/2": out[-1]["answer"]="2.5"; out[-1]["all_answers"]=["2.5"]

pts=[(F(t),(3*F(t)-10)/4) for t in range(-3,4)]
mcq(17,ch([28,16,4,-8],lambda K:all(3*(px-6)-4*py==K for px,py in pts)),"shift points left 6")

s_=sp.symbols('s')
grid(18,sp.solve(sp.Eq(s_/24+s_/40,1),s_),"corner (s,s) lies on x/24+y/40=1")

c=sp.symbols('c')
eq=sp.expand(2*x**2-5*x+c-(-x**2+7*x-3))
qs=[]
for cv in sp.solve(sp.discriminant(eq,x),c):
    for r in set(sp.solve(eq.subs(c,cv),x)):
        qs.append((-x**2+7*x-3).subs(x,r))
grid(19,qs,"discriminant of difference is zero")

# figure: asymptote 40, points (0,120),(3,60)
a_=120-40; b3=F(60-40,a_); c_=40
M3=a_*b3+c_; M6=a_*b3**2+c_
mcq(20,ch([F(15,4),5,10,15],lambda d:d==M3-M6),f"b^3={b3}, M(3)-M(6)={M3-M6}")
R=8
mcq(21,ch([32,64,128,192],lambda v:v==F(4*R*R,2)),"hemisphere r=8, curved area 2*pi*r^2 (coefficient of pi)")
mcq(22,{'A':True,'B':False,'C':False,'D':False},"reasoned: only waits over 20 min sampled, excluding shorter waits, so mean is biased upward; large n does not fix selection bias")
print(json.dumps(out,indent=1))
