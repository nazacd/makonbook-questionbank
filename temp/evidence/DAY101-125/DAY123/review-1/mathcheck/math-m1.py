import json, math
from fractions import Fraction as F
import sympy as sp
out=[]
def mc(n,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m1-%02d"%n,"answer":a,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gr(n,sols,method):
    s=[str(x) for x in sols]
    out.append({"qid":"math-m1-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# 1: test each statement over many fleet sizes
fl=[(F(L),F(14,10)*L) for L in range(5,1000,5)]
mc(1,{"A":all(T==L*F(14,10) and (T-L)/L==F(40,100) for L,T in fl),
      "B":all((T-L)/L==F(140,100) for L,T in fl),
      "C":all((T-L)/T==F(60,100) for L,T in fl),
      "D":all(T-L==40 for L,T in fl)},"T=1.4L tested for many L")
# 2: region under segment (0,12)-(8,0) read from figure
ok=lambda x,y: x>=0 and y>=0 and y<=12-F(12,8)*x
onl=lambda x,y: y==12-F(12,8)*x
mc(2,{"A":not ok(2,5),"B":ok(2,5),"C":not ok(5,2),"D":onl(5,2)},"shaded region y<=12-1.5x from figure; point (x,y)=(P,Q)")
# 3
t=sp.symbols('t')
gr(3,[(14*t+25).subs(t,0)],"A(0)")
# 4
need=F(990,110)*50
mc(4,{k:v==need for k,v in dict(A=2178,B=990,C=450,D=9).items()},"990/110 balls * 50 g")
# 5
x=sp.symbols('x')
mc(5,{k:sp.expand(e-3*(11-7*x))==0 for k,e in dict(A=14-4*x,B=33-7*x,C=11-21*x,D=33-21*x).items()},"g=3f symbolic")
# 6: coordinates: top at origin, ladder goes 68 deg below the deck horizontal (+x)
th=math.radians(68)
top=(0,0); foot=(math.cos(th),-math.sin(th))
v=(top[0]-foot[0],top[1]-foot[1])
angs=[math.degrees(math.acos((v[0]*d)/math.hypot(*v))) for d in (1,-1)]
ac=min(angs)
mc(6,{k:abs(val-ac)<1e-9 for k,val in dict(A=22,B=68,C=112,D=136).items()},"vector model; parallel surfaces, alternate interior angle")
# 7
T=sp.symbols('t')
mc(7,{k:sp.expand(e-((F(5,2)*T+40)-40))==0 for k,e in dict(A=sp.Rational(5,2)*T+80,B=sp.Rational(5,2)*T+40,C=sp.Rational(5,2)*T,D=sp.Rational(85,2)*T).items()},"h(t)-40")
# 8
y=sp.symbols('y')
e1,e2=5*x-3*y-14,10*x-6*y-28
sol=sp.linsolve([e1,e2],[x,y])
free=bool(sol) and len(list(sol)[0].free_symbols)>0
only=lambda p: not free and list(sol)==[p]
mc(8,{"A":sol==sp.EmptySet,"B":free,"C":only((4,2)),"D":only((0,0))},"linsolve")
# 9
gr(9,[F(105)/(3*F(20,100)*F(25,100))],"mass/volume")
# 10
n=1
while not F(32)*F(3,2)**n>44+18*n: n+=1
d=F(32)*F(3,2)**n-(44+18*n)
mc(10,{k:v==d for k,v in dict(A=10,B=12,C=14,D=46).items()},"iterate terms, first n=%d"%n)
# 11
k=sp.symbols('k',positive=True)
ys=set()
for kv in sp.solve(sp.discriminant(5*x**2-k*x+45,x),k):
    for r in set(sp.solve(5*x**2-kv*x+45,x)): ys.add(kv*r)
gr(11,sorted(ys),"discriminant zero with k>0")
# 12
p,z=sp.symbols('p z',positive=True)
w=(16*p+z)/16
mc(12,{k_:sp.simplify(e-w)==0 for k_,e in dict(A=p+z,B=16*p+z/16,C=256*p+16*z,D=p+z/16).items()},"divide ounces by 16")
# 13: parabola vertex (6,1000) through (0,280), read from figure
a=F(280-1000,36); f=lambda X:a*(X-6)**2+1000
assert f(1)==500 and f(12)==280
others=[r for r in sp.solve(sp.Rational(a.numerator,a.denominator)*(x-6)**2+1000-500,x) if r>1]
assert len(others)==1
mc(13,{k_:v==others[0]-1 for k_,v in dict(A=1,B=5,C=10,D=11).items()},"parabola from figure; next x with elevation 500, minus 1")
# 14: falls (slope<0) and y-intercept>0
res={}
for k_,(A,B,C) in dict(A=(4,-9,31),B=(4,-9,-31),C=(4,9,31),D=(4,9,-31)).items():
    res[k_]=F(-A,B)<0 and F(C,B)>0
mc(14,res,"slope<0 and y-intercept>0")
# 15
gr(15,sp.solve(x/2+17-x,x),"solve x/2+17=x")
# 16
r={F(147,21),F(1029,147)}
assert len(r)==1
gr(16,[F(21)/r.pop()],"common ratio 7, k=21/7")
# 17
QR=math.dist((14,0),(14*math.cos(math.radians(36)),14*math.sin(math.radians(36))))
d_=math.radians(18)
mc(17,{k_:abs(v-QR)<1e-9 for k_,v in dict(A=14*math.cos(d_),B=14*math.sin(d_),C=14*math.sin(2*d_),D=28*math.sin(d_)).items()},"coordinate distance numeric")
# 18
gr(18,[F(42,6)+6],"g(6)=42/6+6")
# 19
least=next(v for v in range(0,100000) if F(6*420+v,7)>=450)
mc(19,{k_:v==least for k_,v in dict(A=630,B=480,C=450,D=180).items()},"smallest integer v with mean>=450")
# 20: inscribed angles on same arc are equal (figure)
xv=sp.solve((3*x+5)-(5*x-17),x); assert len(xv)==1
arc=2*(3*xv[0]+5)
mc(20,{k_:v==arc for k_,v in dict(A=154,B=76,C=38,D=11).items()},"equal inscribed angles on arc AB; arc=2*angle")
# 21
h,m,nn=sp.symbols('h m n',positive=True)
res={}
ch=dict(A=h-m,B=h*m/(h+m),C=h*m/(h-m),D=h*m/(m-h))
samples=[(F(a_),F(b_)) for a_ in range(1,8) for b_ in range(a_+1,15)]  # h<m
for k_,e in ch.items():
    res[k_]=all(sp.simplify(1/sp.Rational(mm.numerator,mm.denominator)+1/v-1/sp.Rational(hh.numerator))==0 and v>0
        for hh,mm in samples for v in [e.subs({h:hh.numerator,m:mm.numerator})] if v!=0) and all(e.subs({h:hh.numerator,m:mm.numerator})!=0 for hh,mm in samples)
mc(21,res,"check 1/m+1/n=1/h with n>0 on samples h<m")
# 22: piecewise simulation
def hA(t):
    if t<=10: return 10+2*t
    if t<=15: return F(30)
    return 30+2*(t-15)
def hB(t): return 90-3*max(t-10,0)
meet=[F(i,10) for i in range(0,401) if hA(F(i,10))==hB(F(i,10))]
assert len(meet)==1
mc(22,{k_:v==hA(meet[0]) for k_,v in dict(A=48,B=54,C=58,D=60).items()},"piecewise heights, meet at t=%s s"%meet[0])
print(json.dumps(out,indent=1))
