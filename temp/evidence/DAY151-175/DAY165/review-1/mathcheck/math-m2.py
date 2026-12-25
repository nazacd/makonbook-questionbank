import json, math, random
from fractions import Fraction as F
import sympy as sp
out=[]
def mc(n,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m2-%02d"%n,"answer":a,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gr(n,vals,method):
    vals=[str(v) for v in vals]
    a=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":"math-m2-%02d"%n,"answer":a,"choice_results":None,"all_answers":vals,"method":method})
pts=[F(1,3),F(1),F(7,2),F(440),F(13)]
def eq(a,b): return math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9)

s=2**(1/12)
ch={"A":lambda f:2**(7/12)*f,"B":lambda f:2*f,"C":lambda f:7*s*f,"D":lambda f:f**(7/12)}
mc(1,{k:all(eq(g(float(f)),float(f)*s**3*s**4) for f in pts) for k,g in ch.items()},"apply 3 then 4 semitone factors numerically")

ch={"A":lambda V,P:P/V**2,"B":lambda V,P:V**2-P,"C":lambda V,P:math.sqrt(V/P),"D":lambda V,P:V**2/P}
S=[(V,R) for V in (2.0,3.0,120.0) for R in (1.0,5.0,14.4)]
mc(2,{k:all(eq(g(V,V*V/R),R) for V,R in S) for k,g in ch.items()},"recover R from V and P=V^2/R")

ch={"A":F(45,100),"B":F(9,10),"C":F(245,100),"D":F(90)}
mc(3,{k:all(c*x==F(45,100)*(2*x) for x in pts) for k,c in ch.items()},"45% of 2x")

ch={"A":F(2),"B":F(3),"C":F(10,3),"D":F(4)}
mc(4,{k:2*(3*(x-1)+4)==26 for k,x in ch.items()},"substitute each choice")

x,y,k=sp.symbols('x y k')
s1=sp.solve(sp.expand(k*(3*x-2*y)+5*x+6*y).coeff(y),k)[0]
L=s1*(3*x-2*y)+5*x+6*y; R=s1*7+21
ch={"A":(14*x,28),"B":(14*x,42),"C":(4*x,0),"D":(8*x,28)}
mc(5,{n:sp.expand(L-a)==0 and R==b for n,(a,b) in ch.items()},"k chosen to cancel y, compare both sides")

grid=[F(i,4) for i in range(-200,2401)]
possible={500-l for l in [F(i,4) for i in range(0,2001)] if l>320}
ch={"A":lambda r:180<r<=500,"B":lambda r:320<r<=500,"C":lambda r:0<=r<180,"D":lambda r:0<=r<320}
mc(6,{n:{r for r in grid if g(r)}==possible for n,g in ch.items()},"set of R=500-laid with 320<laid<=500 on a quarter grid")

p,q,r=sp.symbols('p q r')
sol=sp.solve([2*p+5*q-r,6*p-q-r],[p,q],dict=True)[0]
v=sp.simplify((sol[p]+sol[q])/r)
ch={"A":sp.Rational(5,19),"B":sp.Rational(5,16),"C":sp.Rational(5,11),"D":sp.Rational(16,5)}
mc(7,{n:v==c for n,c in ch.items()},"solve p,q in terms of r")

ch={"A":lambda a:-6*a+33,"B":lambda a:-2*a+5,"C":lambda a:6*a+11,"D":lambda a:-6*a+11}
mc(8,{n:all(g(a)==-2*(3*a)+11 for a in pts) for n,g in ch.items()},"b=-2(3a)+11")

# build the half ring from coordinates
n=5; step=math.pi/n
def P(rad,i): return (rad*math.cos(i*step),rad*math.sin(i*step))
def ang(a,b,c):
    u=(a[0]-b[0],a[1]-b[1]); w=(c[0]-b[0],c[1]-b[1])
    return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
i1,i2,o2=P(1,0),P(1,1),P(2,1); v9=ang(i2,i1,P(2,0))
ch={"A":108,"B":72,"C":54,"D":36}
mc(9,{m:eq(v9,c) for m,c in ch.items()},"coordinates of one of 5 trapezoids, angle at inner vertex")

ch={"A":22,"B":11,"C":10,"D":2}
mc(10,{m:8*12+8*c==176 for m,c in ch.items()},"substitute rate")

a=sp.symbols('a')
gr(11,[max(t,180-t) for t in sp.solve(a+(a+52)-180,a) for t in [t+52]],"adjacent angles supplementary")

ch={"A":lambda x:7*math.sqrt(3)**x,"B":lambda x:7*9**x,"C":lambda x:63*3**x,"D":lambda x:7*3**x}
mc(12,{m:all(eq(g(x),v) for x,v in [(0,7),(2,63),(4,567)]) for m,g in ch.items()},"evaluate at table points")

sl=F(85-45,30-10); gr(13,[45-sl*10],"graph points (10,45),(30,85), extrapolate to t=0")

ch={"A":8,"B":12,"C":16,"D":24}
mc(14,{m:F(12,c)-F(15,c+4)==F(1,4) for m,c in ch.items()},"substitute into time difference; positive root unique: %s"%[s for s in sp.solve(sp.Rational(12,1)/x-15/(x+4)-sp.Rational(1,4),x) if s>0])

t=sp.symbols('t'); h=-5*t**2+40*t+45
tv=sp.solve(sp.diff(h,t),t)[0]; tl=[s for s in sp.solve(h,t) if s>0][0]
ch={"A":1,"B":4,"C":5,"D":9}
mc(15,{m:tl-tv==c for m,c in ch.items()},"vertex time vs positive root")

e=sp.symbols('e')
gr(16,[s**3 for s in sp.solve(6*(e+2)**2-6*e**2-168,e) if s>0],"surface area difference")

gr(17,[F(80*48,16)*F(21,10)],"rear turns times 2.1 m")

ch={"A":88,"B":90,"C":110,"D":160}
mc(18,{m:any(F(8,10)*A+F(6,10)*(200-A)==142 and F(8,10)*A==c for A in range(201)) for m,c in ch.items()},"search tray A count; asks sprouted in A")

xp=sp.symbols('xp',positive=True)
gr(19,[sp.simplify(15*xp**3*2*xp**2/(6*xp**4)/xp)],"simplify")

# inscribed angle: B on minor arc AC
def circ(d): return (math.cos(math.radians(d)),math.sin(math.radians(d)))
def check(c):
    if not 0<c<360: return False
    # x is the central angle on the side facing B (the arc containing B)
    A,C,B=circ(90+c/2),circ(90-c/2),circ(90+c/7)
    return eq(ang(A,B,C),104) and c<180
ch={"A":76,"B":104,"C":152,"D":208}
mc(20,{m:check(c) for m,c in ch.items()},"coordinates: central angle of minor arc containing B giving inscribed 104")

ch={"A":lambda p:4*math.pi*p,"B":lambda p:16*math.pi*p,"C":lambda p:16*math.pi*p*p,"D":lambda p:8*math.pi*math.sqrt(p)}
mc(21,{m:all(eq(g(float(p)),math.pi*(4*math.sqrt(p))**2) for p in pts) for m,g in ch.items()},"pi r^2")

X,Y=sp.symbols('X Y',real=True)
sols=sp.solve([X**2+Y**2-34,X**2-Y**2-16],[X,Y],dict=True)
gr(22,[max(s[X]*s[Y] for s in sols)],"solve system, max of product")
print(json.dumps(out))
