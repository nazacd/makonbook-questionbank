import json, math
from fractions import Fraction as F
import sympy as sp
x,y,k,c,t,a,b,n=sp.symbols('x y k c t a b n')
R=[]
def mc(q,res,m):
    s=[l for l,v in res.items() if v]
    R.append({"qid":f"math-m1-{q:02d}","answer":s[0] if len(s)==1 else("none" if not s else "multiple"),"choice_results":res,"method":m})
def gi(q,sols,m):
    sols=[str(s) for s in sols]
    R.append({"qid":f"math-m1-{q:02d}","answer":sols[0] if len(sols)==1 else("none" if not sols else "multiple"),"choice_results":None,"all_answers":sols,"method":m})
def ch(d,f): return {l:bool(f(v)) for l,v in d.items()}
abcd=lambda *v:dict(zip("ABCD",v))

gi(1,sp.solve(sp.Eq(x-sp.Rational(3,4),sp.Rational(7,10)),x),"solve linear equation")

# Q2: coordinates; P at (0,0), floor y=-1, rays at 52 deg from left, 70 deg from right (figure)
def ang(u,v):
    return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
r=math.radians
P=(0,0);A=(-1/math.tan(r(52)),-1);B=(1/math.tan(r(70)),-1)
pab=ang((-A[0],-A[1]),(B[0]-A[0],0))
mc(2,ch(abcd(38,52,58,70),lambda v:abs(v-pab)<1e-9),f"coordinates from figure angles; PAB={pab:.6f}")

p=sp.Poly(sp.expand((-5*a**2*b)*(3*a*b**4)),a,b)
(m_,n_),kk=p.terms()[0]
mc(3,ch(abcd(-9,-7,4,6),lambda v:v==kk+m_+n_),"expand monomial product")

# Q4: line read from figure through (-2,7),(0,4),(2,1),(4,-2)
m=F(1-4,2); f=lambda X:m*X+4
assert f(-2)==7 and f(4)==-2
mc(4,ch(abcd([(-2,4),(4,0),(7,-2)],[(-2,1),(0,4),(2,7)],[(-2,7),(0,4),(4,-2)],[(-2,6),(0,4),(4,0)]),lambda T:all(f(X)==Y for X,Y in T)),"test table rows against line read from figure")

mc(5,ch(abcd(500,3375,5000,6000),lambda v:v==F(4500,9)*12),"rate per month times 12")

fx=13-(x+3)**2
xs=sp.solve(sp.diff(fx,x),x); M=fx.subs(x,xs[0])
def q6(v):
    s=sp.solveset(sp.Eq(fx,v),x,sp.S.Reals)
    bounded=sp.solveset(fx>v,x,sp.S.Reals)==sp.S.EmptySet
    return bounded and isinstance(s,sp.FiniteSet) and len(s)==1
mc(6,ch(abcd(-3,4,13,22),q6),"upper bound attained exactly once")

L=lambda K:F(24)-K*F(9,12)
mc(7,ch(abcd(lambda K:24-9*K,lambda K:24+F(3,4)*K,lambda K:F(93,4)*K,lambda K:24-F(3,4)*K),lambda g:all(g(K)==L(K) for K in range(0,20))),"compare with 24-9k/12 for k=0..19")

true={(Y,N) for Y in range(53) for N in range(53) if Y+N+4==52 and Y==3*N}
sysf=abcd((52,lambda Y,N:Y==3*N),(48,lambda Y,N:Y==3*N),(48,lambda Y,N:N==3*Y),(52,lambda Y,N:N==3*Y))
mc(8,ch(sysf,lambda s:{(Y,N) for Y in range(53) for N in range(53) if Y+N==s[0] and s[1](Y,N)}==true),"enumerate solution sets")

mc(9,ch(abcd((3,-7,21),(3,7,21),(7,-3,21),(7,3,21)),lambda e:all(e[0]*X+e[1]*Y==e[2] for X,Y in [(7,0),(0,-3)])),"substitute intercepts")

gi(10,[5**3-6*3],"evaluate at x=3")

sl=F(-4,7)
mc(11,ch(abcd((F(7,4),0),(F(4,7),0),(F(-4,7),0),(F(-4,7),3)),lambda g:g[0]==sl and g[1]==0),"slope equals p and zero intercept (distinct from p)")

sols=sp.solve([3*2-k-c,3*k-10-c],[k,c],dict=True)
assert len(sols)==1
mc(12,ch(abcd(-2,2,4,8),lambda v:bool(sp.solve([3*2-k-v,3*k-10-v],[k],dict=True))),"both points satisfy 3x-y=c")

top,depth,inset,length=12,2,2,500
pts=[(0,0),(top,0),(top-inset,-depth),(inset,-depth)]
area=F(abs(sum(pts[i][0]*pts[(i+1)%4][1]-pts[(i+1)%4][0]*pts[i][1] for i in range(4))),2)
mc(13,ch(abcd(20000,12000,11000,10000),lambda v:v==area*length),"shoelace trapezoid area times length")

diff=(5*x+8)-(5*x+20)
S=sp.solveset(sp.Eq(diff,0),x,sp.Interval.open(0,sp.oo))
mc(14,ch(abcd(sp.FiniteSet(sp.Rational(12,5)),sp.FiniteSet(12),sp.Interval.open(0,sp.oo),sp.S.EmptySet),lambda v:v==S),"solution set of equal levels for x>0")

pl=[64]
while len(pl)<5: pl.append(F(pl[-1],2))
assert pl[:3]==[64,32,16]
gi(15,[pl[4]],"halve each round")

pr=F(sum(1 for i in range(1,31) if i%7==0),30)
mc(16,ch(abcd(F(2,15),F(1,7),F(1,6),F(7,30)),lambda v:v==pr),"count multiples of 7")

# Q17: figure: zeros -2,1,3; y-intercept 6; rising at both ends
def q17(e):
    P=sp.Poly(e,x)
    return set(sp.solve(e,x))=={-2,1,3} and e.subs(x,0)==6 and P.LC()>0 and e.subs(x,-1)==8 and e.subs(x,2)==-4
mc(17,ch(abcd(-(x+2)*(x-1)*(x-3),-(x-2)*(x+1)*(x+3),(x+2)*(x-1)*(x-3),(x-2)*(x+1)*(x+3)),q17),"zeros, intercept, end behaviour and grid points from figure")

mc(18,ch(abcd(9,6,4,3),lambda v:F(1,v)+F(1,2*v)==F(1,6)),"substitute each choice")

# Q19: cut corner of 40x30, both leg orientations
res=set()
for p_,q_ in [(9,12),(12,9)]:
    V=[(0,0),(40,0),(40,30-q_),(40-p_,30),(0,30)]
    res.add(sp.nsimplify(sum(sp.sqrt((V[i][0]-V[(i+1)%5][0])**2+(V[i][1]-V[(i+1)%5][1])**2) for i in range(5))))
gi(19,sorted(res),"pentagon perimeter, both leg orientations")

h,rr=sp.symbols('h rr',real=True)
s=sp.solve([(0-4)**2+h**2-rr**2,rr**2-(h+2)**2],[h,rr],dict=True)
gi(20,sorted({d[rr] for d in s if d[rr]>0}),"center (4,h), distance to y=-2 equals radius")

tt=sp.symbols('tt',real=True)
gi(21,sp.solve(sp.Eq(50*2**(tt/4),1600),tt),"solve exponential")

mc(22,ch(abcd(48,32,24,16),lambda L_:L_-F(L_,3)-8==F(L_,2)),"substitute each length")
print(json.dumps(R,indent=1))
