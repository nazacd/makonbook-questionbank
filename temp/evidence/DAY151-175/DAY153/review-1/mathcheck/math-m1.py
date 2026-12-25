import json, math
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append({"qid":f"math-m1-{n:02d}","answer":a,"choice_results":res,"method":method})
def grid(n,sols,method):
    s=[str(int(v)) if v.denominator==1 else str(float(v)) for v in map(F,sols)]
    out.append({"qid":f"math-m1-{n:02d}","answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
x,n=sp.symbols('x n')

grid(1,[F(36,48)*100],"36/48*100")

# 2: parallel slats along x-axis; brace direction theta found from the 72-degree angle
def ang(u,v): return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
thetas=[t for t in range(1,180) if abs(ang((-1,0),(-math.cos(math.radians(t)),-math.sin(math.radians(t))))-72)<1e-6]
assert len(thetas)==1
t=math.radians(thetas[0]); val=ang((-1,0),(math.cos(t),math.sin(t)))
mcq(2,{k:abs(val-v)<1e-6 for k,v in dict(A=108,B=72,C=36,D=18).items()},"vector model of transversal across parallel lines; above-bottom-left angle computed")

mcq(3,{k:3*18-v==45 and v>=0 for k,v in dict(A=3,B=9,C=27,D=54).items()},"3*18 - w = 45")

# 4: line in figure through (0,0),(4,6)
fs=dict(A=lambda h:F(3,2)*h,B=lambda h:F(2,3)*h,C=lambda h:6*h,D=lambda h:h+2)
mcq(4,{k:f(0)==0 and f(4)==6 and f(6)==9 for k,f in fs.items()},"line through (0,0) and (4,6) read from figure")

owe=lambda m:540-45*m
m0=[m for m in range(0,100) if owe(m)==0]; assert m0==[12]
pay=owe(0)-owe(1)
mcq(5,{"A":m0[0]==12,"B":pay==12,"C":owe(1)==12,"D":next(m for m in range(1,100) if owe(m)<owe(m-1))==12},"solve 540-45m=0 and test each interpretation")

D=abs(-2-7)+abs(-2+5)
mcq(6,{k:D==v for k,v in dict(A=-6,B=6,C=8,D=12).items()},"evaluate D(-2)")

def shoe(p): return abs(sum(F(a*d-c*b) for (a,b),(c,d) in zip(p,p[1:]+p[:1])))/2
grid(7,[shoe([(0,0),(20,0),(12,9),(0,9)])],"shoelace on rectangle 12x9 plus triangle legs 8 and 9 (figure)")

tab={1:3,2:6,3:12,4:24}
fs=dict(A=lambda h:3*h,B=lambda h:2*F(3)**(h-1),C=lambda h:3*F(2)**(h-1),D=lambda h:3*F(2)**h)
mcq(8,{k:all(f(h)==v for h,v in tab.items()) for k,f in fs.items()},"test all table rows")

fs=dict(A=F(2,3)*x-4,B=3*x-4,C=F(3,2)*x+4,D=F(3,2)*x-4)
fs={k:sp.sympify(v) if not isinstance(v,sp.Basic) else v for k,v in dict(A=sp.Rational(2,3)*x-4,B=3*x-4,C=sp.Rational(3,2)*x+4,D=sp.Rational(3,2)*x-4).items()}
mcq(9,{k:f.subs(x,0)==-4 and sp.expand(f.subs(x,x+2)-f-3)==0 for k,f in fs.items()},"g(0)=-4 and g(x+2)-g(x)=3")

mcq(10,{k:F(3,2)*a+2*b==18 for k,(a,b) in dict(A=(2,8),B=(4,6),C=(5,5),D=(6,4)).items()},"1.5x+2y=18")

t=sp.symbols('t')
vR=sp.Rational(200,4); vK=sp.Rational(200-80,4)
sol=[s for s in sp.solve(vR*t-(80+vK*t)-60,t) if s>4]
grid(11,[F(int(s.p),int(s.q)) for s in sol],"Rosa 50t, Kenji 80+30t (figure); Rosa-Kenji=60")

k=sp.symbols('k',real=True)
def noreal(kv): # min of LHS is 11 at x=-2
    return len(sp.solveset(3*(x+2)**2+11-(kv-6),x,sp.S.Reals))==0 if True else None
samples=[F(i,2) for i in range(-20,80)]
truth={s:noreal(sp.Rational(s.numerator,s.denominator)) for s in samples}
preds=dict(A=lambda v:v<5,B=lambda v:v<11,C=lambda v:v<=17,D=lambda v:v<17)
mcq(12,{c:all(p(s)==truth[s] for s in samples) for c,p in preds.items()},"real-solution count over sampled k, compared to each inequality")

true_d=lambda p:40+p*3*F(21,10)
fs=dict(A=lambda p:F(63,10)*p+40,B=lambda p:F(21,10)*p+40,C=lambda p:F(63,10)*p+120,D=lambda p:F(7,10)*p+40)
mcq(13,{c:all(f(p)==true_d(p) for p in range(0,10)) for c,f in fs.items()},"d=40+3*2.1p")

f=(x-3)*(x+5)*(x-k)
ks=sp.solve(f.subs(x,0)-60,k); assert len(ks)==1
zs=sp.solve(f.subs(k,ks[0]),x); s=sum(zs); assert len(zs)==3
mcq(14,{c:s==v for c,v in dict(A=-6,B=-2,C=2,D=58).items()},"f(0)=60 gives k; sum zeros")

sol=[s for s in sp.solve(n/4-9/n,n) if s>0]
grid(15,[int(s) for s in sol],"n/4=9/n, n>0")

r=sp.symbols('r'); d=sp.expand(sp.Rational(12,10)*(r+sp.Rational(3,2))-sp.Rational(12,10)*r)
grid(16,[F(int(d.p),int(d.q))],"arc length difference 1.2*1.5")

# 17: axle at origin, bucket above axle with |x|=12
ys=[y for y in sp.solve(144+x**2-169,x) if y>0]; assert len(ys)==1
h=ys[0]+13
mcq(17,{c:h==v for c,v in dict(A=5,B=8,C=18,D=25).items()},"circle radius 13, y>0 at x=12, plus 13")

e=(x**2-16)/(x**2+2*x)*x/(x-4)
ch=dict(A=(x-4)/(x+2),B=(x+4)/(x+2),C=(x+4)/(x*(x+2)),D=-8/(x-4))
mcq(18,{c:sp.simplify(e-v)==0 for c,v in ch.items()},"symbolic difference")

m7=F(8*56-42,7)
mcq(19,{c:m7==F(v) for c,v in dict(A="64",B="58",C="56",D="50.75").items()},"(8*56-42)/7")

pts=[F(i,4) for i in range(-200,200)]
dom={c:(12-c)>=0 for c in pts}
preds=dict(A=lambda c:c>=0,B=lambda c:c>=12,C=lambda c:c<=12,D=lambda c:c<12)
mcq(20,{k_:all(p(c)==dom[c] for c in pts) for k_,p in preds.items()},"real sqrt domain over sampled c")

grid(21,[F(20,12)*9],"20/12*9")

mcq(22,{"A":False,"B":False,"C":False,"D":True},"reasoned: random sample of this farm's sorters allows generalizing to the farm only; method self-chosen so no causation (A wrong causal, B too narrow, C generalizes beyond farm)")
print(json.dumps(out,indent=1))
