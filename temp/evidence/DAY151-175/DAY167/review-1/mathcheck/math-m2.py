import json, itertools
from fractions import Fraction as F
from sympy import symbols, Rational as R, sqrt, expand, solve, simplify, solveset, S, Poly, N
x,y,a,b,t,d,k=symbols('x y a b t d k')
out=[]
def mcq(i,res,method):
    ok=[c for c,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%i,"answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(i,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%i,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# 1
e=expand((-4*x)*(2*x-7)+9*x)
mcq(1,{c:expand(v-e)==0 for c,v in {"A":-8*x**2-19*x,"B":-8*x**2+37*x,"C":-8*x**2+9*x-7,"D":29*x**3}.items()},"expand and compare symbolically")
# 2
m,c0=symbols('m c0')
sol=solve([m*a+c0-b,m*b+c0-a],[m,c0],dict=True)[0]
v=simplify(sol[m]*(3*a+b)+sol[c0])
mcq(2,{c:simplify(v-w)==0 for c,w in {"A":a+3*b,"B":2*a,"C":-2*a,"D":2*a+2*b}.items()},"solve linear f from two points, evaluate f(3a+b)")
# 3
n=F(92)/F(115,100); inc=92-n
mcq(3,{c:w==inc for c,w in {"A":F(80),"B":F(782,10),"C":F(138,10),"D":F(12)}.items()},"original = 92/1.15, increase = 92 - original")
# 4
pts={"A":(7,6),"B":(6,7),"C":(36,6),"D":(252,6)}
mcq(4,{c:(q==6 and R(42,p)==q) for c,(p,q) in pts.items()},"point must satisfy y=42/x and y=6")
# 5
sys={"A":((4,-1,7),(-4,-1,7)),"B":((4,-1,7),(4,-1,-9)),"C":((4,-1,7),(8,-2,14)),"D":((4,-1,7),(7,-1,4))}
def nosol(p,q):
    return len(solveset if False else [1])>0
from sympy import linsolve
res={}
for c,(p,q) in sys.items():
    res[c]=linsolve([p[0]*x+p[1]*y-p[2],q[0]*x+q[1]*y-q[2]],x,y)==S.EmptySet
mcq(5,res,"linsolve each system, test for empty solution set")
# 6 (points read from figure)
P={1970:1400,1980:1800,1990:2600,2000:1400,2010:1200,2020:2200}
ys=sorted(P); mx=max(P[q]-P[p] for p,q in zip(ys,ys[1:]))
mcq(6,{c:P[q]-P[p]==mx for c,(p,q) in {"A":(1970,1980),"B":(1980,1990),"C":(1990,2000),"D":(2010,2020)}.items()},"consecutive differences of points read from figure")
# 7
grid(7,[len(set(solve(4*x**2-28*x+49,x)))],"count distinct real roots")
# 8
r,h=symbols('r h',positive=True)
grid(8,[simplify(R(1,3)*(3*r)**2*(4*h)/(r**2*h))],"simplify coefficient")
# 9 shoelace
pl=[(5,0),(25,0),(30,5),(30,25),(25,30),(5,30),(0,25),(0,5)]
ar=F(abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(pl,pl[1:]+pl[:1]))),2)
grid(9,[ar],"shoelace on octagon from figure dimensions")
# 10: exhaustive over reachable counts
reach={26}
for s in range(6):
    reach={p-off+on for p in reach for off in range(3,p+1) for on in range(0,12)}
mx=max(reach)
mcq(10,{c:w==mx for c,w in {"A":26+11-3,"B":26-3+6*11,"C":26+6*(11-3),"D":26+6*11}.items()},"exhaustive simulation of 6 stops; max n=%d"%mx)
# 11
ap=symbols('ap')
grid(11,[s for s in solve((5*ap-3)**2+1-145,ap) if s>0],"solve g(f(a))=145, positive root")
# 12
L,Rr=7*x-19,44
ops={"A":(L+19,Rr+19),"B":(L-19,Rr-19),"C":(L/7,R(Rr,7)),"D":(L+19,Rr)}
mcq(12,{c:(expand(l-7*x)==0 and rr==63) for c,(l,rr) in ops.items()},"apply each operation and compare with 7x=63")
# 13 coordinate check
from math import tan,radians,atan2,degrees,hypot
def ang(A,B,C):
    u=(A[0]-B[0],A[1]-B[1]);w=(C[0]-B[0],C[1]-B[1])
    return degrees(abs(atan2(u[0]*w[1]-u[1]*w[0],u[0]*w[0]+u[1]*w[1])))
vals=[]
for Pp in [(0,5),(2,3),(-1,4)]:
    pass
# build P so that angle PST = 71 with S on PQ, ST parallel to QR (the x-axis)
res13=[]
for frac in (0.3,0.6):
    for Pp in ((1.0,3.0),(4.0,7.0)):
        th=radians(71)
        Q=(Pp[0]-Pp[1]/tan(th),0.0); Rp=(Q[0]+20,0.0)
        Sp=tuple(Pp[i]+frac*(Q[i]-Pp[i]) for i in range(2)); T=tuple(Pp[i]+frac*(Rp[i]-Pp[i]) for i in range(2))
        assert abs(ang(Pp,Sp,T)-71)<1e-9
        res13.append(ang(Pp,Q,Rp))
mcq(13,{c:all(abs(v-w)<1e-9 for v in res13) for c,w in {"A":19,"B":35.5,"C":71,"D":109}.items()},"coordinate construction with ST parallel to QR")
# 14
rs=set(solveset(7*(x+4)**2,x,S.Reals))
mcq(14,{"A":rs==set(),"B":rs=={-4,4},"C":rs=={-4,0},"D":rs=={-4}},"solve over reals")
# 15
f=-R(1,2)*x**2+4*x
g=f.subs(x,x-3)+2
mcq(15,{c:expand(w-g)==0 for c,w in {"A":-R(1,2)*(x-1)**2+10,"B":-R(1,2)*(x-7)**2+10,"C":-R(1,2)*(x-7)**2+6,"D":-R(1,2)*(x-3)**2+2}.items()},"translate f right 3 up 2 and compare")
# 16
sa=2*F(5*12,2)+7*(5+13+12)
mcq(16,{c:w==sa for c,w in {"A":179,"B":210,"C":240,"D":270}.items()},"two 5-12 triangles plus three 7-tall rectangles (figure)")
# 17
tot=[p+q for p in range(1,30) for q in range(1,30) if 11*p+6*q==150]
grid(17,[min(tot)],"exhaustive search of 11a+6b=150, a,b>=1")
# 18
import random
random.seed(1)
res={c:True for c in "ABCD"}
for _ in range(200):
    p=R(random.randint(1,30),random.randint(1,7)); q=R(random.randint(-20,20),3); rr=R(random.randint(-20,20),3); V=rr+R(random.randint(1,50),4)
    big=max(solve(p*(t-q)**2+rr-V,t),key=lambda z:N(z))
    for c,w in {"A":q+sqrt((V-rr)/p),"B":-q+sqrt((V-rr)/p),"C":q+sqrt(V-rr)/p,"D":q+(sqrt(V/p) if V/p>=0 else sqrt(V/p))-rr}.items():
        if abs(N(w-big,30))>1e-20: res[c]=False
mcq(18,res,"solve for t on 200 random parameter sets, take the greater root")
# 19
dd=symbols('dd',positive=True)
grid(19,solve(2*sqrt((dd/2)**2+25)-(dd+2),dd),"Pythagorean: 2*sqrt((d/2)^2+25)=d+2")
# 20
half=solve(4*x-9-23,x)[0]/2
mcq(20,{c:solve(w*x+6-50,x)[0]==half for c,w in {"A":R(11),"B":R(11,2),"C":R(4),"D":R(11,4)}.items()},"substitute each k")
# 21
data=[(2,60),(5,96),(9,144)]
sl=F(96-60,3); ic=60-2*sl
assert all(sl*h_+ic==w for h_,w in data)
first=(180-ic)/sl
mcq(21,{c:w==first for c,w in {"A":3,"B":6,"C":12,"D":15}.items()},"fit line, solve for 180 liters")
# 22
grid(22,[F(42)/(F(6,10)+F(9,10))],"length / combined speed")
print(json.dumps(out,indent=1))
