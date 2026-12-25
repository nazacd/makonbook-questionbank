import json
from fractions import Fraction as F
import sympy as sp

res=[]
def mcq(n,cr,method):
    t=[k for k,v in cr.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    res.append({"qid":f"math-m1-{n:02d}","answer":a,"choice_results":{k:bool(v) for k,v in cr.items()},"method":method})
def grid(n,vals,method):
    vals=[str(v) for v in vals]
    a=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    res.append({"qid":f"math-m1-{n:02d}","answer":a,"choice_results":None,"all_answers":vals,"method":method})
def test(d,f): return {k:f(v) for k,v in d.items()}
x,y,t,n_,q,a,c,k,s=sp.symbols('x y t n q a c k s')

brass=F(45,100)*80
mcq(1,test(dict(A=22,B=36,C=48,D=60),lambda N:F(60,100)*N==brass),"60% of N equals 45% of 80")

# angle opposite side: compare exact cosines (larger angle <=> smaller cosine)
KL,LM,KM=300,400,450
cos={'K':F(KL**2+KM**2-LM**2,2*KL*KM),'L':F(KL**2+LM**2-KM**2,2*KL*LM),'M':F(LM**2+KM**2-KL**2,2*LM*KM)}
mcq(2,test(dict(A="LKM",B="KLM",C="LMK",D="MKL"),lambda o:cos[o[0]]>cos[o[1]]>cos[o[2]]),"exact law of cosines ordering")

pts=[(0,315),(4,245),(8,175),(12,105),(16,35)]
d=[pts[i+1][1]-pts[i][1] for i in range(4)]
r=[F(pts[i+1][1],pts[i][1]) for i in range(4)]
lin=len(set(d))==1; ex=len(set(r))==1
inc=all(v>0 for v in d); dec=all(v<0 for v in d)
mcq(3,dict(A=inc and ex,B=inc and lin,C=dec and lin,D=dec and ex),"constant differences vs ratios")

cost=4+F(1,4)*t/5
mcq(4,test(dict(A=4+F(5,100)*t,B=4+F(25,100)*t,C=4+F(125,100)*t,D=4*t+F(5,100)),lambda e:sp.expand(e-cost)==0),"4 + 0.25*(t/5)")

# figure: solid lines x=1, y=3; shaded right of x=1 and below y=3
grid_pts=[(F(i,2),F(j,2)) for i in range(-12,13) for j in range(-12,13)]
reg=lambda X,Y: X>=1 and Y<=3
sysd=dict(A=lambda X,Y:X>=3 and Y<=1,B=lambda X,Y:X<=1 and Y<=3,C=lambda X,Y:X>=1 and Y<=3,D=lambda X,Y:X>=1 and Y>=3)
mcq(5,{k_:all(f(*p)==reg(*p) for p in grid_pts) for k_,f in sysd.items()},"membership on half-integer grid vs figure region")

av=sp.solve(a*36+11-83,a)[0]
mcq(6,test(dict(A=(-6,94),B=(-6,83),C=(-6,-61),D=(-6,-83)),lambda p:av*p[0]**2+11==p[1]),"solve a, substitute each point")

line=lambda h:18-6*h  # figure: (0,18) to (5,-12)
mcq(7,dict(A=line(0)==3,B=(line(0)-line(1))==3,C=max([0,5])==3,D=line(3)==0),"reasoned: point (altitude 3 km, temperature 0 C), checked against graph line")

def isexpinc(e):
    ratios={sp.nsimplify(e.subs(x,i+1))/sp.nsimplify(e.subs(x,i)) for i in range(1,6)}
    return len(ratios)==1 and ratios.pop()>1
R=sp.Rational
mcq(8,test(dict(A=6*R(14,10)**x,B=6*R(4,10)**x,C=6+R(14,10)*x,D=6*x**4),isexpinc),"constant ratio >1")

area=(x**3+5)**2
mcq(9,test(dict(A=x**6+10*x**3+25,B=x**6+5*x**3+25,C=x**6+25,D=x**9+10*x**3+25),lambda e:sp.expand(e-area)==0),"expand (x^3+5)^2")

diff=(F('13.0')-F('5.9'))-(F('11.4')-F('7.4'))
mcq(10,test(dict(A='1.6',B='3.1',C='7.1',D='11.1'),lambda v:F(v)==diff),"difference of ranges")

xs=sp.solve(x**2+20**2-841,x); L=max(xs)-min(xs)
mcq(11,test(dict(A=21,B=42,C=49,D=58),lambda v:v==L),"chord of circle at y=20")

base=sp.solve(R(5,100)*n_+R(25,100)*q-6,n_)[0]
def same(e):
    s_=sp.solve(e,n_); return len(s_)==1 and sp.expand(s_[0]-base)==0
mcq(12,test(dict(A=n_+5*q-6,B=5*n_+25*q-6,C=n_+5*q-120,D=5*n_+25*q-120),same),"equivalent solution sets")

vol=sp.pi*15**2*10*R(300,360)
mcq(13,test(dict(A=375,B=900,C=1875,D=7500),lambda v:sp.simplify(v*sp.pi-vol)==0),"cylinder volume times 300/360")

sol=sp.solve([y-2*x,y-R(3,2)*x-10],[x,y],dict=True)[0]
mcq(14,test(dict(A=5,B=10,C=20,D=40),lambda v:v==sol[y]),"solve system, y value")

A,B,C=(sp.Point(-2,1),sp.Point(10,1),sp.Point(10,6))
AB,AC=B-A,C-A
sinA=sp.nsimplify(abs(AB.x*AC.y-AB.y*AC.x))/(sp.sqrt(AB.x**2+AB.y**2)*sp.sqrt(AC.x**2+AC.y**2))
grid(15,[sp.simplify(sinA)],"cross product over side lengths")

grid(16,sp.solve(12*s+11*R(1,2)-R(1255,10),s),"12s + 11*0.5 = 125.5")

sols=sp.solve([x**2+x*y-40,y**2+x*y-24],[x,y],dict=True)
grid(17,sorted({d_[x] for d_ in sols if d_[x].is_positive and d_[y].is_positive}),"solve system, positive solutions")

kk=sp.solve(4*k-10,k)[0]
grid(18,[kk*14],"y=kx, 4k=10, 14k")

m=F(12-3,10); b=3  # points read from figure
grid(19,sp.solve(R(m.numerator,m.denominator)*x+b-x,x),"line through (0,3),(10,12) meets y=x")

extra=sp.pi*200/2-200
mcq(20,test(dict(A=100*sp.pi-200,B=100*sp.pi-100,C=200*sp.pi-200,D=200*sp.pi-100),lambda e:sp.simplify(e-extra)==0),"semicircle minus diameter")

def inf(v): return sp.expand(3*(x-2)+v-(3*x+4*v))==0
mcq(21,test(dict(A=-6,B=-2,C=R(-2,3),D=2),inf),"identity in x for each c")

av=sp.solve(8+2*a-18,a)[0]
grid(22,[27+3*av],"solve a from (2,18), evaluate at 3")
print(json.dumps(res,indent=1))
