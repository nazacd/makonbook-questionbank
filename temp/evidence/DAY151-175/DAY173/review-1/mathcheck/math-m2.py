import json
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    ans=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m2-%02d"%n,"answer":ans,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(n,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m2-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
x,y,a,b,r,t,p,q,d,h,n,k=sp.symbols('x y a b r t p q d h n k',real=True)

sol=sp.solve(sp.Eq(2*r+t,63),t)[0]
mcq(1,{c:sp.simplify(e-sol)==0 for c,e in dict(A=(63-r)/2,B=2*r-63,C=63+2*r,D=63-2*r).items()},"solve 2r+t=63 for t")

mcq(2,{c:F(3,2)*v+F(6,5)*5==12 for c,v in dict(A=3,B=4,C=5,D=8).items()},"substitute each choice into 1.5x+1.2*5=12")

rate=F(3,4)/F(1,2); grid(3,[rate*1],"constant rate times 1")

pts=[(F(3),F(7)),(F(50),F(80)),(F(12),F(250))]
ch=dict(A=lambda p,q:p*q/100,B=lambda p,q:100*q/p,C=lambda p,q:p/(100*q),D=lambda p,q:p*q)
mcq(4,{c:all(f(P,Q)==(P/100)*Q for P,Q in pts) for c,f in ch.items()},"compare with (p/100)q at several points")

l1=d;l2=2*d+3;l3=l2-5
mcq(5,{c:sp.expand(e-(l1+l2+l3))==0 for c,e in dict(A=4*d-2,B=4*d+1,C=5*d+1,D=5*d+11).items()},"sum of three legs")

R2=0**2+(-9)**2
true=x**2+y**2-R2
mcq(6,{c:sp.expand(e-true)==0 for c,e in dict(A=x**2+y**2-9,B=x**2+y**2-18,C=x**2+y**2-81,D=x**2+(y+9)**2-81).items()},"center origin, radius^2 from (0,-9)")

# figure: points (0,2),(10,4),(20,8)
P=lambda T: 2*sp.Integer(2)**(sp.Rational(T,10))
assert P(10)==4 and P(20)==8
mcq(7,{c:all(sp.simplify(P(s+T)-2*P(s))==0 for s in (0,3,10)) for c,T in dict(A=2,B=4,C=8,D=10).items()},"figure model 2*2^(t/10); test P(t+T)=2P(t)")

mcq(8,{c:(v<0 and v*(6*v+1)==2) for c,v in dict(A=F(-1,6),B=F(-1,2),C=F(-2,3),D=F(-3,2)).items()},"n<0 and n(6n+1)=2")

V=sp.pi*16*20-sp.pi*16*6/3
grid(9,[sp.nsimplify(V/sp.pi)],"cylinder minus cone, divided by pi")

# waterwheel w in [0,9) turns/min, s=5w: the inequality's set must equal {5w}
S=sp.Interval.Ropen(0,45)
dom=sp.Interval(0,sp.oo)
ch=dict(A=sp.Interval.open(-sp.oo,45),B=sp.Interval.open(-sp.oo,14),C=sp.Interval.open(-sp.oo,4),D=sp.Interval.open(sp.Rational(9,5),sp.oo))
mcq(10,{c:v.intersect(dom)==S for c,v in ch.items()},"set of s=5w with 0<=w<9 equals choice set on s>=0")

s=sp.solve([3*a-5*b-7,a+b-13],[a,b]); tot=2*s[a]+4*s[b]
mcq(11,{c:tot==v for c,v in dict(A=34,B=39,C=44,D=52).items()},"solve linear system, 2a+4b=%s"%tot)

grid(12,[F(4*(3*4+1),2)],"evaluate C(4)")

dd=sp.symbols('dd',positive=True)
grid(13,sp.solve(sp.Rational(1,4)*(dd+2)**2-sp.Rational(1,4)*dd**2-5,dd),"solve area increase = 5")

mcq(14,{c:F(L)/F(14,10)-F(L)/F(21,10)==40 for c,L in dict(A=80,B=112,C=120,D=168).items()},"L/1.4-L/2.1=40")

# x^2-2^x has exactly three real roots: r0<0, 2, 4
import math
g=lambda v:v*v-2.0**v
def holds(lo,hi):
    N=200000
    return all(g(lo+(hi-lo)*i/N)>0 for i in range(1,N))
mcq(15,dict(A=holds(0,2),B=holds(1,3),C=holds(2,4),D=holds(4,60)),"dense sampling of x^2-2^x>0 on each open interval (x>4 sampled to 60)")

hh=sp.symbols('hh',positive=True); c=sp.symbols('c',positive=True)
grid(16,sp.solve(sp.Eq((c*sp.sqrt(8*hh)+c*sp.sqrt(18*hh))**2/(c**2*hh),n),n),"square the sum of distances")

dec=sp.sqrt(60**2+80**2)-sp.sqrt(60**2+25**2)
mcq(17,{c_:dec==v for c_,v in dict(A=20,B=35,C=55,D=65).items()},"distance difference = %s"%dec)

def count(K):
    xs=set()
    for e in (x**2-x+K, x**2+x+K):
        sign=1 if e==x**2-x+K else -1
        for rt in sp.solve(e,x):
            if rt.is_real and (sign*rt>=0): xs.add(sp.nsimplify(rt) if rt.is_rational else rt)
    return len(xs)
ks=[sp.Rational(i,16) for i in range(-48,33)]
four={K:count(K)==4 for K in ks}
q4=sp.Rational(1,4)
ch=dict(A=lambda K:K<q4,B=lambda K:0<=K<q4,C=lambda K:0<K<=q4,D=lambda K:0<K<q4)
mcq(18,{c_:all(bool(f(K))==four[K] for K in ks) for c_,f in ch.items()},"count intersections for k on a grid including 0 and 1/4")

f=lambda v:a*v+6
grid(19,[f(10).subs(a,s_) for s_ in sp.solve(f(5)-4*f(0),a)],"solve f(5)=4f(0)")

sols=[(Q,D,2*D) for D in range(32) for Q in range(32) if Q+3*D==31 and 25*Q+10*D+5*2*D==390]
assert len(sols)==1
val=F(sols[0][0]*25,100)
mcq(20,{c_:val==F(v,100) for c_,v in dict(A=140,B=250,C=320,D=350).items()},"exhaustive coin search %s"%(sols,))

g_={3:-4,4:-5,6:20,8:4}
F_=lambda v:v*v-v
As=[k_ for k_ in g_ if F_(g_[k_])==20]
mcq(21,{c_:[F_(z) for z in As]==[v] for c_,v in dict(A=6,B=12,C=30,D=56).items()},"table search a=%s"%As)

# figure: stakes 20 and 30, strings top-to-opposite-base; test several widths
hs=set()
for w in (1,7,F(50,3)):
    X,Y=sp.symbols('X Y'); W=sp.Rational(str(w))
    s=sp.solve([Y-20*(1-X/W),Y-30*X/W],[X,Y]); hs.add(s[Y])
mcq(22,{c_:hs=={v} for c_,v in dict(A=10,B=12,C=15,D=25).items()},"line intersection, h=%s independent of width"%hs)
print(json.dumps(out,indent=1))
