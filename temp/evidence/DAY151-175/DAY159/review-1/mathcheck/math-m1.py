import json
from fractions import Fraction as F
import sympy as sp
x,y,t,m,d,L,g,T=sp.symbols('x y t m d L g T')
out=[]
def mc(n,res,method):
    ok=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m1-{n:02d}","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gi(n,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":f"math-m1-{n:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# 01: meaning of slope in t=8m+10
tf=lambda mi:8*mi+10
per_mile=tf(1)-tf(0); stretch=tf(0)
mc(1,{"A":F(1,per_mile)==8,"B":stretch==8,"C":per_mile==8,"D":False},"reasoned: slope = minutes per mile (8), intercept = stretch time (10); m is variable so D is not fixed")
q=sp.symbols('q'); Q=sp.solve(4*q+q-90,q)[0]; P=4*Q
mc(2,{k:sp.nsimplify(v)==P for k,v in {"A":72,"B":36,"C":22.5,"D":18}.items()},"solve P+Q=90, P=4Q")
def c3(p): return all(abs(sp.N((1-sp.Rational(p,100))**(sp.Rational(h+4,2))/(1-sp.Rational(p,100))**sp.Rational(h,2)-sp.Rational(64,100),50))<1e-40 for h in (0,1,5))
mc(3,{k:c3(v) for k,v in {"A":6,"B":18,"C":20,"D":60}.items()},"ratio over 4 hours equals 0.64")
def c4(eq):
    s=eq.subs({x:-3,y:5})
    return bool(s) and x not in eq.free_symbols
mc(4,{"A":c4(sp.Eq(y,-3,evaluate=False)),"B":c4(sp.Eq(y,5,evaluate=False)),"C":c4(sp.Eq(x,-3,evaluate=False)),"D":c4(sp.Eq(x,5,evaluate=False))},"horizontal line through (-3,5)")
pts=[(1,6),(2,10),(3,10),(4,12),(5,16),(7,10),(8,22),(9,20),(10,26),(11,24)]
line=lambda a:4+F(28-4,12)*a
res=[abs(b-line(a)) for a,b in pts]
gi(5,[a for (a,b),r in zip(pts,res) if r==max(res)],"max vertical residual from y=2x+4, points read from figure")
grid=[F(i,2) for i in range(0,301)]
cond=lambda v:30<v<85
ch={"A":lambda v:v<30 or v>85,"B":lambda v:30<=v<=85,"C":lambda v:30<v<85,"D":lambda v:85<v<30}
mc(6,{k:all(f(v)==cond(v) for v in grid) for k,f in ch.items()},"compare solution sets on half-integer grid including endpoints")
data=[(0,12),(4,18),(8,24)]
ch={"A":lambda d:12*d+F(3,2),"B":lambda d:F(3,2)*d+12,"C":lambda d:6*d+12,"D":lambda d:F(3,2)*d}
mc(7,{k:all(f(a)==b for a,b in data) for k,f in ch.items()},"check table rows")
ch={"A":(7,4),"B":(4,7),"C":(F(5,3),4),"D":(4,F(5,3))}
mc(8,{k:b==4 and 3*a-2*b==13 for k,(a,b) in ch.items()},"substitute into both lines")
ch={"A":x+3,"B":3-x,"C":x-3*x,"D":x-3}
mc(9,{k:sp.expand(-6*x*e-(18*x-6*x**2))==0 for k,e in ch.items()},"expand and compare")
def c10(r):
    R=r+10; return R+r==90 and 0<F(r,90)<1
mc(10,{k:c10(v) for k,v in {"A":50,"B":45,"C":40,"D":35}.items()},"externally tangent circles: r+(r+10)=90")
gi(11,[(2*4+1)+(5*4-3)],"f(4)+g(4)")
V=sp.pi*9*30+sp.Rational(1,3)*sp.pi*9*(40-30)
mc(12,{k:sp.simplify(v*sp.pi-V)==0 for k,v in {"A":1200,"B":390,"C":360,"D":300}.items()},"cylinder r=3 h=30 plus cone h=10")
Lp,Tp,gp=sp.symbols('Lp Tp gp',positive=True)
ch={"A":2*sp.pi*Lp/Tp**2,"B":4*sp.pi**2*Lp/Tp**2,"C":Tp**2/(4*sp.pi**2*Lp),"D":Tp**2*Lp/(4*sp.pi**2)}
mc(13,{k:sp.simplify(2*sp.pi*sp.sqrt(Lp/e)-Tp)==0 for k,e in ch.items()},"substitute g back into formula")
gi(14,[s for s in sp.solve(sp.sqrt(2*x-1)-5,x) if s>=sp.Rational(1,2)],"solve sqrt(2x-1)=5")
ch={"A":(-3,2),"B":(2,5),"C":(5,0),"D":(5,2)}
mc(15,{k:sp.solveset(sp.Eq(a*x+b,5*x+2),x,sp.S.Reals)==sp.FiniteSet(0) for k,(a,b) in ch.items()},"solution set must be {0}")
a,b,c=sp.symbols('a b c')
f=sp.solve([a+b+c,9*a+3*b+c,4*a+2*b+c+1],[a,b,c]); fx=f[a]*x**2+f[b]*x+f[c]
gx=-2*fx+5
gi(16,[sp.maximum(gx,x,sp.S.Reals)],"fit f through figure points, maximize -2f+5")
length=6/sp.sin(sp.pi/6)
gi(17,[sp.nsimplify(length/sp.Rational(1,2))],"path length 6/sin30, divide by 0.5")
ch={"A":2*x+7,"B":2*x-7,"C":4*x+7,"D":4*x-7}
mc(18,{k:sp.expand(e*(2*x-7)-(4*x**2-49))==0 for k,e in ch.items()},"expand product")
mean=F(6*9+4*7,10)
mc(19,{k:F(v)==mean for k,v in {"A":"1.6","B":"7.8","C":"8.0","D":"8.2"}.items()},"weighted mean")
ch={"A":sp.Integer(9),"B":sp.Integer(6),"C":sp.sqrt(15),"D":sp.Integer(3)}
mc(20,{k:v>0 and 2*v>0 and sp.simplify(v**2+(2*v)**2-45)==0 for k,v in ch.items()},"substitute y=2x into circle")
arc=F(2*36,360)*10
mc(21,{k:v==arc for k,v in {"A":1,"B":2,"C":4,"D":8}.items()},"inscribed angle 36 gives arc 72 deg of 10 km")
rate=36*1-36*0
mc(22,{"A":rate==36,"B":F(1,rate)==36,"C":False,"D":False},"reasoned: coefficient of t is loaves per hour; C would give total 36 regardless of t, D would fix t")
print(json.dumps(out,indent=1))
