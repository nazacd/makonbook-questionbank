import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, solve, simplify, sqrt, cos, pi, Eq, expand, S, diff, atan, tan, N
out=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m1-{q:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,sols,method):
    a=[str(s) for s in sols]
    out.append({"qid":f"math-m1-{q:02d}","answer":a[0] if len(a)==1 else ("none" if not a else "multiple"),"choice_results":None,"all_answers":a,"method":method})
x,t,k,w,h,e,r=symbols('x t k w h e r')

grid(1,[F(90,100)*40+F(80,100)*60],"percent of each tray summed")

ch={"A":lambda r:F(5,2)*r<64,"B":lambda r:r+F(5,2)>64,"C":lambda r:F(5,2)*r>64,"D":lambda r:64*r>F(5,2)}
mcq(2,{c:all(f(n)==(64<F(5,2)*n) for n in [F(i,10) for i in range(0,2001)]) for c,f in ch.items()},"compare truth sets with 64<2.5r over sampled r")

p=lambda v:7*v-11
mcq(3,{c:p(p(2))==v for c,v in dict(A=10,B=9,C=6,D=3).items()},"evaluate p(p(2))")

xp=symbols('xp',positive=True)
q=(xp**2/14)/(xp/6)
mcq(4,{c:simplify(q-v)==0 for c,v in dict(A=3*xp/7,B=7/(3*xp),C=xp**3/84,D=R(3,7)).items()},"symbolic simplification of M/N")

without=lambda n:4*n; card=lambda n:2*n+18
sol=solve([Eq(S('y'),4*x),Eq(S('y'),2*x+18)],[x,S('y')],dict=True)[0]
assert (sol[x],sol[S('y')])==(9,36)
mcq(5,{"A":without(36)==9 and card(36)==9,"B":without(9)==36 and card(9)==36,"C":without(9)-card(9)==36,"D":card(9)==36 and without(9)==18},"reasoned: each interpretation tested against both cost equations at the solution")

mcq(6,{c:(0<=v<5 and F(6)/(5-v)==F(14)/(5+v)) for c,v in dict(A=F(6,5),B=F(2),C=F(3),D=F(7)).items()},"upstream and downstream times equal")

g=lambda t,k:t*t-k*t
grid(7,solve(Eq(g(k+2,k),18),k),"solve g(k+2)=18")

Rw=lambda w:600-40*w
mcq(8,{"A":Rw(0)-Rw(1)==600,"B":solve(Rw(w),w)[0]==600,"C":all(Rw(0)-Rw(n)==600 for n in range(16)),"D":Rw(0)==600},"reasoned: each meaning tested against R(w)")

v=lambda t:18000-1200*t
grid(9,solve(Eq(v(t),v(0)/R(1) if False else R(v(0),2)),t),"solve v(t)=v(0)/2")

# figure: cosine-shaped curve, min 1 at t=0,8,16 and max 5 at t=4,12
f=lambda u:3-2*cos(pi*u/4)
assert [f(u) for u in (0,4,8,12,16)]==[1,5,1,5,1]
hits=[F(i,4) for i in range(65) if simplify(f(R(i,4))-3)==0]
mcq(10,{c:len(hits)==n for c,n in dict(A=5,B=4,C=3,D=2).items()},f"figure read; brightness 3 at t={[str(u) for u in hits]}")

y=symbols('y')
target=(x+4)**2+(y-3)**2-25
mcq(11,{c:expand(eq-target)==0 for c,eq in dict(A=x*x+y*y+8*x-6*y,B=x*x+y*y-8*x+6*y,C=x*x+y*y+8*x-6*y-25,D=x*x+y*y+4*x-3*y).items()},"compare with standard circle polynomial")

mcq(12,{c:(n>0 and n*(n+11)==26) for c,n in dict(A=15,B=13,C=11,D=2).items()},"positive root of w(w+11)=26")

s,a=symbols('s a')
so=solve([s+2*a-t,s+6*a-2*t],[s,a]); total=so[s]+9*so[a]
mcq(13,{c:simplify(total-v_)==0 for c,v_ in dict(A=9*t/2,B=7*t/2,C=3*t,D=11*t/4).items()},"solve setup and per-stool time")

fx=90/((x-8)**2+6)-4
crit=solve(diff(fx,x),x); assert crit==[8]
mx=fx.subs(x,8)
assert all(fx.subs(x,R(i,10))<=mx for i in range(-500,700))
mcq(14,{c:mx==n for c,n in dict(A=6,B=8,C=11,D=15).items()},"maximize: critical point x=8")

# h: altitude above sea level; station at 0.4 km
hv=solve(Eq(18-R(13,2)*(h-R(2,5)),5),h)[0]; st=R(2,5)
expr=hv-st
mcq(15,{"A":expr==hv-st,"B":expr==hv,"C":expr==st,"D":expr==18-5},"reasoned: numeric value of h-0.4 compared with each described quantity")

pr={"A":F(12,50),"B":F(14,40),"C":F(9,20),"D":F(3,10)}
mcq(16,{c:all(pr[c]>pr[o] for o in pr if o!=c) for c in pr},"cinnamon/total per shelf")

CD,CB=symbols('CD CB',positive=True)
cd=solve(Eq(12**2+CD**2,15**2),CD); cb=solve(Eq(12**2+CB**2,37**2),CB)
grid(17,[b-d for b in cb for d in cd if b-d>0],"figure read; Pythagorean theorem twice, BD=CB-CD")

tt,ww=symbols('tt ww')
ex=tt*(ww+e)-tt*e
mcq(18,{c:expand(ex-v_)==0 for c,v_ in dict(A=ww,B=tt*ww+e-tt*e,C=tt*ww+2*tt*e,D=tt*ww).items()},"symbolic expansion")

grid(19,solve(Eq(11*x-4,2*x+3),x),"solve 11x-4=2x+3")

grid(20,[sum(sw for n,a_,b_ in [(24,5,3),(30,2,3)] for sw in range(n+1) if sw*b_==(n-sw)*a_)],"split each group by ratio")

mcq(21,{c:2**(8-1)==n for c,n in dict(A=14,B=49,C=128,D=256).items()},"evaluate G(8)")

# rhombus: AB=BC, so angle BCA = angle BAC; check with coordinates
import math
th=math.radians(37)
A=(-math.cos(th),0);B=(0,math.sin(th));C=(math.cos(th),0)
u=(A[0]-B[0],A[1]-B[1]);v_=(C[0]-B[0],C[1]-B[1])
ang=math.degrees(math.acos((u[0]*v_[0]+u[1]*v_[1])/(math.hypot(*u)*math.hypot(*v_))))
mcq(22,{c:abs(ang-n)<1e-9 for c,n in dict(A=74,B=106,C=127,D=143).items()},"figure read; rhombus coordinates, angle ABC")
print(json.dumps(out,indent=1))
