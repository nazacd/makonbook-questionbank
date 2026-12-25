import json
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
S=lambda a,b: sp.simplify(a-b)==0
x,y,k,p,n,T,m=sp.symbols('x y k p n T m')

tot=4*p+3*(p+2)
mcq(1,{c:S(e,tot) for c,e in zip("ABCD",[7*p+2,7*p+6,7*p+8,7*p+14])},"total=4p+3(p+2), symbolic equality")

# N original coins
N=sp.solve(sp.Eq(F(30,100)*n+36, F(44,100)*(n+50)),n)
assert len(N)==1
nonf=(N[0]+50)-(F(30,100)*N[0]+36)
mcq(2,{c:bool(nonf==v) for c,v in zip("ABCD",[84,100,140,150])},"solve 0.3n+36=0.44(n+50), n=%s, nonforeign=%s"%(N[0],nonf))

K=F(23)/F(37,100); grid(3,[F(74,100)*K],"k=23/0.37, 0.74k")

# Q4: line y=240-15x
f=lambda t:240-15*t
dose=f(0)-f(1); empty=sp.solve(240-15*x,x)[0]
mcq(4,{"A":empty==16 and f(16)==0,"B":dose==16,"C":f(empty)==16,"D":f(0)==16},"reasoned: (16,0) is x=16 days, y=0 mL left; checked dose=15, start=240, x-intercept=16")

W=sp.solve(sp.Eq(6+9*x,78),x)[0]
used=78-6
mcq(5,{"A":9*W==W,"B":9*W==9,"C":9*W==used,"D":9*W==78},"reasoned: 9 L per wheel times w=%s wheels = %s L used for cheese, not the 78 L total"%(W,9*W))

# Q6: line read from figure
pts=[(0,12),(4,6),(8,0)]
res={}
for c,(mm,bb) in zip("ABCD",[(12,F(-3,2)),(F(3,2),12),(F(-2,3),12),(F(-3,2),12)]):
    res[c]=all(mm*a+bb==b for a,b in pts)
mcq(6,res,"each (m,b) tested on figure line points (0,12),(4,6),(8,0)")

d=sp.symbols('d',positive=True)
grid(7,sp.solve(sp.Eq(sp.pi*4**2*15,sp.pi*5**2*d),d),"equate cylinder volumes")

data=sorted([34,51,23,18,29]); grid(8,[max(data)-data[2]],"max minus median")

r=[s for s in sp.solve((x-9)**3-343,x) if s.is_real]
grid(9,[5*s for s in r],"real root of (x-9)^3=343, times 5")

# Q10: coordinates numeric over several B
import math
def bic(A,B):
    C=180-A-B
    return 180-B/2-C/2
vals={bic(74,B) for B in range(1,106)}
assert len(vals)==1
v=vals.pop()
mcq(10,{c:v==t for c,t in zip("ABCD",[106,127,143,148])},"angle sum in BIC for all integer B: %s"%v)

tc=n*(38-sp.Rational(3,100)*n)
r3=sp.Rational(3,100)
mcq(11,{c:all(S(e.subs(n,i),tc.subs(n,i)) for i in range(1,401)) for c,e in zip("ABCD",[38-r3*n,38*n-r3*n,38-r3*n**2,38*n-r3*n**2])},"cost=n*(38-0.03n), checked n=1..400")

grid(12,[108+F(5,12)*36],"108+(5/12)*36")

res={}
for c,e in zip("ABCD",[F(10),F(17,2),F(7),F(4)]):
    res[c]=(e-3>0 and 6*(e-3)**2==294)
mcq(13,res,"6(s-3)^2=294 with s>3")

bal=[10000,9000,7000,4000,0]
dec=[bal[i]-bal[i+1] for i in range(4)]
pct=[F(dec[i],bal[i]) for i in range(4)]
mcq(14,{"A":len(set(dec))==1,"B":len(set(pct))==1,"C":all(dec[i+1]<dec[i] for i in range(3)),"D":all(dec[i+1]>dec[i] for i in range(3))},"yearly decreases from figure %s"%dec)

def line(a,b):
    mm=F(b[1]-a[1],b[0]-a[0]); return mm,a[1]-mm*a[0]
m1,b1=line((-1,0),(2,3)); m2,b2=line((0,7),(2,3))
res={}
for c,(a,b) in zip("ABCD",[(1,5),(2,6),(3,4),(4,5)]):
    res[c]=(b==m1*a+b1 and b==m2*a+b2+3)
mcq(15,res,"lines from figure y=x+1, y=-2x+7; shifted y=-2x+10")

fx=x**2+4*k*x+4*k**2+6*k-5
h=sp.solve(sp.diff(fx,x),x)[0]; vy=sp.expand(fx.subs(x,h))
mcq(16,{c:S(vy,e.subs(x,h)) for c,e in zip("ABCD",[6*x-5,3*x-5,-3*x-5,-6*x-5])},"vertex (%s,%s) substituted identically in k"%(h,vy))

side=11*sp.sin(sp.pi/3)/sp.sin(sp.pi/6)
mcq(17,{c:S(side,e) for c,e in zip("ABCD",[11*sp.sqrt(3)/3,11*sp.sqrt(3),sp.Integer(22),22*sp.sqrt(3)])},"law of sines")

h_=sp.symbols('h'); R=lambda v:sp.Rational(v)
F_=R('1.8')*(T-R('6.5')*k)+32
mcq(18,{c:S(F_,e) for c,e in zip("ABCD",[R('1.8')*T-R('6.5')*k+32,R('1.8')*T+R('11.7')*k+32,R('1.8')*T-R('11.7')*k+32,R('1.8')*T-R('11.7')*k+R('57.6')])},"1.8(T-6.5k)+32 symbolic")

res={}
for c,g in zip("ABCD",[lambda t:9*t-15,lambda t:9*t+2,lambda t:9*t+3,lambda t:9*t+21]):
    res[c]=g(2)==3 and g(3)-g(2)==9
mcq(19,res,"slope 9 and f(2)=3")

eq=2*x**2+2*y**2-20*x+8*y-14
res={}
for c,(a,b) in zip("ABCD",[(-10,4),(-5,2),(10,-4),(5,-2)]):
    e=sp.expand(eq.subs({x:x+a,y:y+b},simultaneous=True))
    res[c]=sp.Poly(e,x,y).coeff_monomial(x)==0 and sp.Poly(e,x,y).coeff_monomial(y)==0
mcq(20,res,"center gives no linear terms after shifting")

ks=sp.solve(sp.Eq(k*(6-2)+7,31),k)
grid(21,[kk*(0-2)+7 for kk in ks],"solve k, evaluate f(0)")

a,b=sp.symbols('a b',positive=True)
sols=sp.solve([2*a+2*b-60,a**2+b**2-576],[a,b],dict=True)
assert sols and all(s[a].is_positive and s[b].is_positive for s in sols)
grid(22,sorted({sp.expand(s[a]*s[b]) for s in sols}),"a+b=30, a^2+b^2=24^2, area ab")
print(json.dumps(out,indent=1))
