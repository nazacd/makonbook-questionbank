import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, pi, sqrt, solve, simplify, cos, sin, acos, atan2, Abs, S
x,y,n,e,s,r,h,k,a,b=symbols('x y n e s r h k a b')
out=[]
def mcq(i,res,method):
    t=[c for c,v in res.items() if v]
    out.append(dict(qid="math-m1-%02d"%i,answer=t[0] if len(t)==1 else ("multiple" if t else "none"),
      choice_results={c:bool(v) for c,v in res.items()},method=method))
def grid(i,sols,method):
    sols=[str(v) for v in sols]
    out.append(dict(qid="math-m1-%02d"%i,answer=sols[0] if len(sols)==1 else ("multiple" if sols else "none"),
      choice_results=None,all_answers=sols,method=method))
ch=lambda d,f:{c:f(v) for c,v in d.items()}
eq=lambda u,v:simplify(u-v)==0

# 1: figure r=9, central angle 60 deg, minor arc
arc=9*min(pi/3,2*pi-pi/3)
mcq(1,ch(dict(A=18*pi,B=27*pi/2,C=6*pi,D=3*pi),lambda v:eq(v,arc)),"minor arc 9*(pi/3)")
# 2: point outside region 5x+2y<=20
mcq(2,ch(dict(A=(2,5),B=(4,1),C=(1,7),D=(-2,14)),lambda p:not(5*p[0]+2*p[1]<=20)),"test inequality")
# 3
tot=n*e+n*s+n*s/2
mcq(3,ch(dict(A=n*(e+2*s),B=n*(R(3,2)*e+s),C=n*(e+R(3,2)*s),D=n*(e+s/2)),lambda v:eq(v,tot)),"symbolic equivalence")
# 4: alternate exterior angles congruent
grid(4,solve(4*x-22-74,x),"alternate exterior angles equal: 4x-22=74")
# 5
q=F("0.45")/F("1.2")
mcq(5,ch(dict(A=(3,8),B=(8,3),C=(3,80),D=(15,4)),lambda p:F(*p)==q),"exact ratio")
# 6: build kite with P=96, R=58; diagonal PR is symmetry axis; measure angle Q numerically
import math
P=(0.0,0.0); hp=math.radians(48); hr=math.radians(29)
# Q = intersection of ray from P (angle hp from axis down) and ray from R (angle hr from axis up)
L=1.0; Q=(math.sin(hp)*L,-math.cos(hp)*L); d=-Q[1]+Q[0]/math.tan(hr); Rr=(0.0,-d)
def ang(v,u,w):
    p=(u[0]-v[0],u[1]-v[1]); q_=(w[0]-v[0],w[1]-v[1])
    return math.degrees(math.acos((p[0]*q_[0]+p[1]*q_[1])/math.hypot(*p)/math.hypot(*q_)))
S_=(-Q[0],Q[1])
assert abs(ang(P,Q,S_)-96)<1e-9 and abs(ang(Rr,Q,S_)-58)<1e-9
aq=ang(Q,P,Rr)
mcq(6,ch(dict(A=103,B=122,C=154,D=206),lambda v:abs(v-aq)<1e-9 and 96+58+2*v==360),"coordinate kite; angle Q=(360-96-58)/2")
# 7
rp=symbols('rp',positive=True)
hh=solve(pi*rp**2*h-450,h)[0]; lab=2*pi*rp*hh
mcq(7,ch(dict(A=450/rp,B=900*pi/rp,C=900/rp,D=900/rp**2),lambda v:eq(v,lab)),"2*pi*r*h with h=450/(pi r^2)")
# 8
grid(8,solve(R(45,1000)*k-R(27,10),k),"solve 0.045k=2.7")
# 9: each choice must be exactly the solution set
sols={v for v in range(-1000,1001) if abs(v+6)==13}
assert set(solve((x+6)**2-169,x))==sols
mcq(9,ch(dict(A={7},B={-19,7},C={-7,19},D={-7,7}),lambda v:v==sols),"solve |x+6|=13")
# 10
mcq(10,ch(dict(A=-19,B=4,C=12,D=23),lambda v:4*v+7==-(2*v-31)),"4x+7=-(2x-31)")
# 11
pos=[(u,v) for u,v in solve([b-3*a,a*(b+2)-85],[a,b]) if u>0 and v>0]
grid(11,sorted({min(u,v) for u,v in pos}),"positive solution of system, smaller")
# 12: line x=y+3
def onp(f):
    return all(f(F(t)+3,F(t)) for t in range(-20,21)) and all((f(F(u),F(v)))==(u==v+3) for u in range(-20,21) for v in range(-20,21))
mcq(12,dict(A=onp(lambda X,Y:Y==X-3),B=onp(lambda X,Y:Y==X+3),C=onp(lambda X,Y:Y==3*X),D=onp(lambda X,Y:Y==-X+3)),"set equality with x=y+3")
# 13
grid(13,[m for m in range(18,1501) if F(18,m)*1500==225],"18/m*1500=225")
# 14
def c14(c):
    a_=solve(-R(2,3)*x+c,x)[0]; return a_+c==15
mcq(14,ch(dict(A=5,B=6,C=9,D=10),c14),"intercepts sum to 15")
# 15: figure diameter 120, square side 30, thickness 20
assert 30*sqrt(2)<120
vol=(pi*R(120,2)**2-30**2)*20
mcq(15,ch(dict(A=72000*pi+18000,B=72000*pi-900,C=67500*pi,D=72000*pi-18000),lambda v:eq(v,vol)),"(pi*60^2-30^2)*20")
# 16
cnt=[(i,o) for i in range(81) for o in range(81) if i+o+12==80 and i==3*o]
assert len(cnt)==1
pr=F(cnt[0][0],80)
mcq(16,ch(dict(A=F(17,20),B=F(3,4),C=F(2,3),D=F(51,80)),lambda v:v==pr),"incoming/80 by search")
# 17
mcq(17,ch(dict(A=pi/6,B=5*pi/12,C=5*pi/6,D=6*pi/5),lambda v:eq(v,150*pi/180)),"degrees to radians")
# 18: points read from figure
def line(p,q_): return (q_[1]-p[1])*(x-p[0])-(q_[0]-p[0])*(y-p[1])
sol=solve([line((0,5),(10,0)),line((0,-4),(4,0))],[x,y],dict=True)
grid(18,[d_[y] for d_ in sol],"intersection of lines read from figure")
# 19
tg={S(-4),R(3,5)}
mcq(19,ch(dict(A=5*x**2+17*x-12,B=5*x**2-17*x-12,C=3*x**2+7*x-20,D=5*x**2+23*x+12),lambda v:set(solve(v,x))==tg),"root sets")
# 20
def total(t): return 9*t+7*(t-2)
mcq(20,ch(dict(A=16*h,B=16*h+14,C=16*h-32,D=16*h-14),lambda v:all(v.subs(h,R(t,2))==total(R(t,2)) for t in range(4,41))),"9h+7(h-2)")
# 21
bases=[z for z in solve(80*x**2-5,x) if z>0]; assert len(bases)==1
f4=80*bases[0]**4
mcq(21,ch(dict(A=R(5,4096),B=R(5,16),C=R(5,4),D=R(5,2)),lambda v:v==f4),"80b^2=5, b>0")
# 22: least squared error among choices
data=[(0,88),(1,43),(2,23),(3,11),(4,5)]
m=dict(A=lambda t:88-45*t,B=lambda t:F(88*2**t),C=lambda t:88*F(1,2)**t,D=lambda t:43*F(1,2)**t)
sse={c:sum((f(t)-v)**2 for t,v in data) for c,f in m.items()}
mcq(22,{c:sse[c]==min(sse.values()) for c in m},"least SSE: "+", ".join("%s=%.1f"%(c,float(v)) for c,v in sse.items()))
print(json.dumps(out,indent=1))
