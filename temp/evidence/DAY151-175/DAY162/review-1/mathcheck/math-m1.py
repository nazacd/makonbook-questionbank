import json, math
from fractions import Fraction as F
from sympy import *
x,y,r,k,w,h,p_,t,q_=symbols('x y r k w h p t q')
out=[]
def mcq(n,res,method):
    good=[c for c,v in res.items() if v]
    a=good[0] if len(good)==1 else ('none' if not good else 'multiple')
    out.append(dict(qid=f"math-m1-{n:02d}",answer=a,choice_results={c:bool(v) for c,v in res.items()},method=method))
def grid(n,sols,method):
    s=[str(v) for v in sols]
    out.append(dict(qid=f"math-m1-{n:02d}",answer=s[0] if len(s)==1 else ('none' if not s else 'multiple'),choice_results=None,all_answers=s,method=method))
eq=lambda a,b: simplify(a-b)==0

p=F(4,10)/100*650
mcq(1,{c:p==v for c,v in dict(A=F(260),B=F(325,2),C=F(26),D=F(26,10)).items()},"p = 0.4/100*650")
mcq(2,{c:v+10-4*F(9,4)==F(37,2) for c,v in dict(A=F(75,2),B=F(55,2),C=F(39,2),D=F(35,2)).items()},"b+10-4*2.25 = 18.50")
e=(2*x+7)*(2*x-7)+49
mcq(3,{c:eq(e,v) for c,v in dict(A=4*x**2,B=4*x**2-98,C=4*x**2+98,D=4*x**2+28*x).items()},"symbolic expansion")
A=pi*15**2-pi*r**2
mcq(4,{c:eq(A,v) for c,v in dict(A=pi*(15-r**2),B=pi*(225-r**2),C=2*pi*(15-r),D=pi*(225+r**2)).items()},"outer area minus inner area")
grid(5,solve(Rational(35,100)*x-14,x),"0.35*L = 14")
def allx(kv): return Poly(expand(2*(5*x+3)-kv-10*x),x).is_zero
mcq(6,{c:allx(v) for c,v in dict(A=-6,B=3,C=6,D=10).items()},"identity in x")
V0=solve(x-4*250-4100,x)[0]
grid(7,[V0-10*250],"linear decrease of 250 per year")
rose,tul=symbols('rose tul')
s=solve([5*rose+4*tul-2*k,3*rose+8*tul-(3*k-14)],[rose,tul],dict=True)[0]
mcq(8,{c:eq(s[tul],v) for c,v in dict(A=(9*k+70)/28,B=(9*k-14)/28,C=(9*k-70)/28,D=(13*k-70)/28).items()},"solve 2x2 system")
f=(x-10)/4
mcq(9,{c:f.subs(x,0)==v for c,v in dict(A=-10,B=Rational(-5,2),C=Rational(5,2),D=10).items()},"f(0)")
T={2:-3,4:5,6:14,8:9,10:1}
# IVT forces a root only where the endpoint values have opposite signs (or one is zero)
mcq(10,{c:T[a]*T[b]<=0 for c,(a,b) in dict(A=(2,4),B=(4,6),C=(6,8),D=(8,10)).items()},"intermediate value theorem sign change")
grid(11,[(50*24-10*4)*Rational(5,100)],"(lot - bed) * 0.05 m")
grid(12,solve(15*h-Rational(105,2),h),"15h = 52.5")
g=(x-2)**3+1
mcq(13,{c:g.subs(x,5)==v for c,v in dict(A=28,B=124,C=126,D=344).items()},"g(x)=(x-2)^3+1 at 5")
cs=set(solve(x**2-2*x-8,x))&set(solve(x**2+x-20,x))
assert len(cs)==1
c0=cs.pop()
mcq(14,{c:c0**2+2*c0==v for c,v in dict(A=0,B=12,C=15,D=24).items()},f"common root c={c0}")
req=lambda n:1265+15*n>=1400
ch=dict(A=lambda n:1265+15*n<=1400,B=lambda n:1265+15*n>=1400,C=lambda n:1265*n+15>=1400,D=lambda n:1265+15+n>=1400)
mcq(15,{c:all(fn(n)==req(n) for n in range(0,2001)) for c,fn in ch.items()},"compare solution sets over w=0..2000")
mcq(16,dict(A=False,B=False,C=True,D=False),"reasoned: (0,95) is time 0, temperature 95 C of the jam (graph read)")
BE=Rational(40,2);AE,EC=15,48
per=2*(sqrt(AE**2+BE**2)+sqrt(EC**2+BE**2))
grid(17,[per],"AB=AD, CB=CD by Pythagoras with BE=20")
K=(2-7)**2+(-1+4)**2
mcq(18,{c:(a-7)**2+(b+4)**2==K for c,(a,b) in dict(A=(7,4),B=(10,1),C=(11,0),D=(12,1)).items()},f"k={K}; substitute points")
# coordinates: M origin, A along angle 180 deg, angle AMC = 96, angle MAC = 47
al,am=math.radians(47),math.radians(96)
MA=1.0; MC=MA*math.sin(al)/math.sin(math.pi-al-am)
A_=(-MA,0); C_=(MC*math.cos(math.pi-am),MC*math.sin(math.pi-am))
B_=(-A_[0],-A_[1]); D_=(-C_[0],-C_[1])
def ang(v,a,b):
    u=(a[0]-v[0],a[1]-v[1]); z=(b[0]-v[0],b[1]-v[1])
    return math.degrees(math.acos((u[0]*z[0]+u[1]*z[1])/math.hypot(*u)/math.hypot(*z)))
assert abs(ang(A_,C_,(0,0))-47)<1e-9
dD=ang(D_,B_,(0,0))
mcq(19,{c:abs(dD-v)<1e-6 for c,v in dict(A=37,B=47,C=84,D=96).items()},"coordinate model with M midpoint of both; angle MDB")
grid(20,[(4*Rational(1,2)+1)+(4*Rational(3,2)+1)],"f(0.5)+f(1.5)")
L1,L2=2*x+5,3*x+5
sols=solve([y-L1,y-L2],[x,y],dict=True); n1=len(sols)
m1,m2=2,3; b1=b2=5
# each statement needs both its count claim and its stated reason to imply that count
mcq(21,dict(A=n1==0 and m1!=m2, B=n1==0 and b1==b2, C=False if n1==1 else b1==b2, D=n1==1 and m1!=m2),f"solve system: {n1} solution; slopes differ")
expo=expand(3*2*x+2*(x+3))
assert eq(powsimp(27**(2*x)*9**(x+3)), powsimp(3**expo)) or all(27**(2*v)*F(9)**(v+3)==F(3)**int(expo.subs(x,v)) for v in range(0,4))
for v in range(-2,4): assert F(27)**(2*v)*F(9)**(v+3)==F(3)**int(expo.subs(x,v))
grid(22,[expo.coeff(x)*expo.subs(x,0)],f"exponent {expo}")
print(json.dumps(out,indent=1,default=str))
