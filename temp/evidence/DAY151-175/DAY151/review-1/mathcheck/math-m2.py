import json
from fractions import Fraction as F
from sympy import symbols, sqrt, pi, Rational as R, simplify, expand, solve, Abs, tan, sin, cos
out=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m2-%02d"%q,"answer":a,"choice_results":res,"method":method})
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%q,"answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":vals,"method":method})
def eq(a,b): return simplify(a-b)==0
x,k,n,m,d,t,p=symbols('x k n m d t p',real=True)

area=(7*x)*(3*x**2-8*x+4)
mcq(1,{c:expand(area-e)==0 for c,e in dict(A=21*x**3-8*x+4,B=21*x**2-56*x+28,C=21*x**3+56*x**2+28*x,D=21*x**3-56*x**2+28*x).items()},"expand width*length")
mcq(2,{c:(-12*v-30)==0 for c,v in dict(A=R(-30),B=R(-5,2),C=R(-2,5),D=R(5,2)).items()},"h(x)=0 at choice")
# vertical angles: pair measures a,a ; other pair b,b ; a+b=180
a=R(146,2)
mcq(3,{c:(2*a==146 and a+v==180) for c,v in dict(A=17,B=34,C=73,D=107).items()},"vertical angles equal, adjacent supplementary")
nv=solve(4*n+19-43,n)[0]
mcq(4,{c:4*nv-19==v for c,v in dict(A=5,B=6,C=24,D=62).items()},"solve n, evaluate 4n-19")
mcq(5,{c:eq(pi*(7*k)**2,e) for c,e in dict(A=14*pi*k,B=49*pi*k**2,C=14*pi*k**2,D=7*pi*k**2).items()},"pi r^2")
# figure: line through (0,40),(4,80),(10,140),(14,180)
pts=[(0,40),(4,80),(10,140),(14,180)]
sl=F(180-40,14); assert all(40+sl*X==Y for X,Y in pts)
mcq(6,{c:40+sl*v==120 for c,v in dict(A=8,B=9,C=12,D=40).items()},"line from figure, cost at choice equals 120")
grid(7,[9*sqrt(49)-49],"evaluate g(49)")
# 460 letters, 14/min, 96 remaining
m0=F(460-96,14)
exprs=dict(A=(lambda m:14*m,96),B=(lambda m:460+14*m,96),C=(lambda m:460-14*m,96),D=(lambda m:14-460*m,96))
mcq(8,{c:all((f(v)==r)==(460-14*v==96) for v in [m0,F(96,14),F(0),F(1),F(-182,7),F(-82,460)]) for c,(f,r) in exprs.items()},"equation solution set equals that of remaining=96")
# coordinates: C=(0,0), A=(0,h), D=(7,0), angle CAD=30, B=(h*tan60,0)
h=7/tan(pi/6); BC=h*tan(pi/3)
mcq(9,{c:eq(BC,v) for c,v in dict(A=7*sqrt(3),B=14,C=21,D=14*sqrt(3)).items()},"tan 30 gives AC, tan 60 gives BC")
tests=[F(i,2) for i in range(0,600)]
ineq=dict(A=lambda d:78+d>=165,B=lambda d:78-d<=165,C=lambda d:78+d<165,D=lambda d:78+d<=165)
mcq(10,{c:all(f(v)==(78+v<=165) for v in tests) for c,f in ineq.items()},"compare truth sets for d>=0")
grid(11,[F(315)/F(9,2)*3600/1000],"m/s to km/h")
V=lambda s,hh:F(s*s*hh,3); assert F(6,12)==F(12,24)
grid(12,[V(12,24)-V(6,12)],"pyramid minus top pyramid")
mcq(13,dict(A=True,B=False,C=False,D=False),"reasoned: random sample drawn from May bouquets of this shop generalizes to all of those; not the year, not the town; 60 sampled is not the largest")
a2,b2,c2=symbols('a2 b2 c2')
f=lambda v:a2*v**2+b2*v+c2
s=solve([f(0),f(30)-1800,f(60)],[a2,b2,c2])
grid(14,[f(12).subs(s)/12],"quadratic fit from figure points; revenue/fare")
ts=sorted(set(F(i,60) for i in range(0,721) if abs((50-3*F(i,60))-(20+2*F(i,60)))==5))
assert len(ts)==2
grid(15,[ts[-1]],"search t in [0,12] for difference 5")
K={6*60,9*40,12*30}; assert len(K)==1; K=K.pop()
mcq(16,{c:15*v==K for c,v in dict(A=F(75,2),B=27,C=25,D=24).items()},"constant product")
mcq(17,{c:v*F(108,100)==1350 for c,v in dict(A=750,B=1242,C=1250,D=1458).items()},"1.08n=1350")
grid(18,[v for v in range(0,30) if sqrt(29**2-v**2)==21],"solve sqrt(841-d^2)=21, d>=0")
mcq(19,{c:(v**2>25 and simplify(R(25-9)/(v**2-9)-R(1,7))==0) for c,v in dict(A=11,B=sqrt(137),C=14,D=17).items()},"conditional area ratio, uniform point")
def rad(r):
    # center (0,6-r), ends (+-12,0), top (0,6)
    return 12**2+(0-(6-r))**2==r**2
mcq(20,{c:bool(simplify(12**2+(6-v)**2-v**2)==0) for c,v in dict(A=12,B=6*sqrt(5),C=15,D=51).items()},"144+(r-6)^2=r^2")
def ok21(j):
    tu=F(671-4*j,7)
    return tu>=0 and tu.denominator==1 and 3*j+8*tu==671-22
mcq(21,{c:ok21(v) for c,v in dict(A=97,B=75,C=53,D=47).items()},"4J+7T=671, 3J+8T=649")
def ok22(v):
    return all(1400+12*(w+v)-9*(l+12)==1400+12*w-9*l for w in range(20) for l in range(20))
mcq(22,{c:ok22(v) for c,v in dict(A=3,B=9,C=12,D=16).items()},"equal ratings with 12 extra losses")
print(json.dumps(out,indent=1))
