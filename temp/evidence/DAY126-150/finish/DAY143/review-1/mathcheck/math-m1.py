import json, math
from fractions import Fraction as F
import sympy as sp
x,y,c,a,t,r=sp.symbols('x y c a t r',real=True)
out=[]
def mcq(n,res,m):
    s=[k for k,v in res.items() if v]
    out.append({"qid":"math-m1-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":{k:bool(v) for k,v in res.items()},"method":m})
def grid(n,sols,m):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m1-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":m})
ch=lambda **k:k

e=(x*(x-7)+5*(x-7))/(x-7)
mcq(1,{k:sp.simplify(e-v)==0 for k,v in ch(A=5*x,B=x+5,C=x-7,D=6*x-35).items()},"sympy identity for x != 7")
# figure: line through (20,100),(36,420); point P=(30,400)
line=lambda u:100+F(420-100,36-20)*(u-20)
mcq(2,{k:v==400-line(30) for k,v in ch(A=2,B=50,C=100,D=400).items()},"figure: P(30,400) minus line value at 30")
best=max(n for n in range(100) if 90-8*n>=20)
mcq(3,{k:v==best for k,v in ch(A=8,B=9,C=11,D=13).items()},"search largest n with 90-8n>=20")
mcq(4,{k:9*6*F(v)==81 for k,v in ch(A="0.75",B="1.5",C="5.4",D="9").items()},"9*6*h=81")
vx=sp.solve(sp.diff(a*(x-3)*(x-11),x),x)
mcq(5,{k:vx==[v] for k,v in ch(A=7,B=8,C=11,D=14).items()},"derivative zero with a nonzero")
def vieta(p):
    s=sp.solve(p,sp.Symbol('x',real=False) if False else x)
    z=sp.roots(sp.Poly(p,x))
    l=[k for k,m in z.items() for _ in range(m)]
    return len(set(l))==2 and sp.simplify(sum(l)-9)==0 and sp.simplify(l[0]*l[1]-14)==0
mcq(6,{k:vieta(v) for k,v in ch(A=x**2-9*x+14,B=x**2+9*x+14,C=x**2-14*x+9,D=x**2-9*x-14).items()},"roots' sum and product")
d2=(-6)**2+9**2
mcq(7,{k:(d2<100)==ins and d2==v for k,(ins,v) in ch(A=(True,9),B=(True,45),C=(False,225),D=(False,117)).items()},"squared distance vs 100")
mcq(8,{k:v==60*5 for k,v in ch(A=F(1,12),B=12,C=65,D=300).items()},"rate times time")
tab={3:F(9,2),5:F(15,2),7:F(21,2),9:F(27,2)}
m=(tab[5]-tab[3])/2; b=tab[3]-3*m
assert all(m*k+b==v for k,v in tab.items())
mcq(9,{k:m*v+b==F(33,2) for k,v in ch(A=10,B=11,C=12,D=14).items()},"linear fit of table")
P=(20,40,70,100,120); Q=(20,60,70,80,120)
rp,rq=P[4]-P[0],Q[4]-Q[0]; ip,iq=P[3]-P[1],Q[3]-Q[1]
mcq(10,dict(A=rp==rq and ip>iq,B=rp==rq and iq>ip,C=rp>rq and ip==iq,D=rp==rq and ip==iq),"box plot values read from figure")
mcq(11,{k:90+90+115+135+v==540 for k,v in ch(A=20,B=70,C=108,D=110).items()},"pentagon angle sum 540")
diff=sp.expand(2*(3*x+5)-4-(6*x+6))
allr=diff==0
mcq(12,dict(A=(not allr) and sp.solve(diff,x)==[0],B=(not allr) and sp.solve(diff,x)==[6],C=allr,D=(not allr) and sp.solve(diff,x)==[]),"difference of sides is identically zero")
up=18+5*x; lo=42+2*x
def sysok(e1,e2): return sp.expand(e1-up)==0 and sp.expand(e2-lo)==0
mcq(13,{k:sysok(*v) or sysok(v[1],v[0]) for k,v in ch(A=(18*x+5,42*x+2),B=(5*x+42,2*x+18),C=(5*x+18,2*x+42),D=(-5*x+18,-2*x+42)).items()},"match pool depth models")
v=lambda u:7*u+5
assert v(2)==19 and v(3)==26
mcq(14,{k:w==v(6) for k,w in ch(A=33,B=40,C=42,D=47).items()},"v(6)")
bases=[60,20,10,10,10,5,12]
p=F(sum(q>10 for q in bases),len(bases))
mcq(15,{k:w==p for k,w in ch(A=F(2,7),B=F(2,5),C=F(3,7),D=F(6,7)).items()},"count bases >10")
f=3*x**2-30*x+c
xv=sp.solve(sp.diff(f,x),x)[0]
grid(16,sp.solve(f.subs(x,xv)-8,c),"min at vertex equals 8")
eq=8*(x-7)+4*(7-x)+24
mcq(17,{k:eq.subs(x,w)==0 for k,w in ch(A=-6,B=1,C=5,D=13).items()},"substitute")
s=14
u=sp.Matrix([s,0]); w=sp.Matrix([s*sp.cos(sp.pi/3),s*sp.sin(sp.pi/3)])
long=max([(u+w).norm(),(u-w).norm()],key=lambda z:float(z))
mcq(18,{k:sp.simplify(long-z)==0 for k,z in ch(A=7*sp.sqrt(3),B=sp.Integer(14),C=14*sp.sqrt(2),D=14*sp.sqrt(3)).items()},"vector diagonals of 60 degree rhombus")
# figure points (2,6),(6,16)
ms=sp.Rational(16-6,6-2); fx=ms*x+(6-2*ms)
grid(19,[sp.diff(fx.subs(x,2*x),x)],"figure line through (2,6),(6,16); g(x)=f(2x)")
grid(20,[z for z in sp.solve(sp.Eq(sp.Integer(3600)/r-sp.Integer(3600)/(r+15),20),r) if z>0],"time difference equation, positive root")
ms=F(85-105,14-6); b=105-6*ms
assert ms*30+b==45
grid(21,[-b/ms],"linear depth model zero")
pt=t**2-16*t+75
tv=sp.solve(sp.diff(pt,t),t)[0]
grid(22,sp.solve(pt.subs(t,a+2)-pt.subs(t,tv),a),"p(a+2) equals minimum")
print(json.dumps(out,indent=1))
