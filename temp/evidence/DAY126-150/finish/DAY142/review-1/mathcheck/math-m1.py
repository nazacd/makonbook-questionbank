import json, math, itertools
from fractions import Fraction as F
from statistics import median, multimode
import sympy as sp
x,a,b=sp.symbols('x a b')
out=[]
def mc(i,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m1-{i:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def gi(i,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m1-{i:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def ch(d,f): return {k:bool(f(v)) for k,v in d.items()}

# 1: line through table points; x-intercept
pts=[(0,240),(5,90),(8,0)]
m=F(90-240,5); assert all(y==240+m*X for X,y in pts)
mc(1,ch({"A":(8,0),"B":(5,90),"C":(0,8),"D":(0,240)},lambda p:p[1]==0 and 240+m*p[0]==0),"fit line, point with y=0 on line")
# 2: perfect square of integer binomial
def sq(c):
    A,B,C=c
    return any(p*p==A and q*q==C and 2*p*q==B for p in range(-60,61) for q in range(-60,61))
mc(2,ch({"A":(9,15,25),"B":(4,28,49),"C":(16,24,-9),"D":(25,20,8)},sq),"search integer a,b with (ax+b)^2 matching")
# 3: 30-60-90 perimeter from coordinates
P=[(0,0),(14,0),(0,14*sp.sqrt(3))]
sides=[sp.sqrt(sp.expand((p[0]-q[0])**2+(p[1]-q[1])**2)) for p,q in itertools.combinations(P,2)]
assert min(sides,key=float)==14
per=sum(sides); s3=sp.sqrt(3)
mc(3,ch({"A":98*s3,"B":14+14*s3,"C":28+14*sp.sqrt(2),"D":42+14*s3},lambda v:sp.simplify(v-per)==0),"perimeter of constructed right triangle, short leg 14")
# 4: angles at parallel lines; direction of t taken from figure (not perpendicular)
def ang(u,v): return math.acos((u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v)))
def congr(n):
    ok=True
    for th in [20,40,56.3,75,110,150]:
        u=(math.cos(math.radians(th)),math.sin(math.radians(th))); d=(-u[0],-u[1]); R=(1,0); L=(-1,0)
        V={1:(u,L),2:(u,R),3:(d,L),4:(d,R),5:(u,L),6:(u,R),7:(d,L),8:(d,R)}
        ok&=abs(ang(*V[n])-ang(*V[1]))<1e-9
    return ok
mc(4,ch({"A":3,"B":5,"C":6,"D":7},congr),"coordinate model of angles over several transversal slopes (labels read from figure)")
# 5: line read from figure (0,10),(8,50)
slope=F(50-10,8)
mc(5,ch({"A":5,"B":8,"C":10,"D":15},lambda v:v==3*slope),"slope from graph points (0,10),(8,50) times 3")
h=-16*1+30*1+3
mc(6,ch({"A":3,"B":11,"C":14,"D":17},lambda v:v==h),"evaluate h(1)")
mc(7,ch({"A":F("0.465"),"B":465,"C":4650,"D":46500},lambda v:v==F("46.5")*100),"unit conversion")
dry=[30-w for w in range(31) if 30-w==2*w]
mc(8,ch({"A":10,"B":15,"C":20,"D":28},lambda v:v in dry),"search wet+dry=30, dry=2 wet")
L=F(90)/F(3,2)**2
mc(9,ch({"A":30,"B":40,"C":60,"D":135},lambda v:v==L),"evaluate L(1.5)")
data=[v for v,c in {2:2,3:4,4:4,5:2,7:1,8:1,9:5}.items() for _ in range(c)]
assert len(data)==19 and len(multimode(data))==1
gi(10,[multimode(data)[0]-median(data)],"mode minus median from dot plot counts")
mc(11,ch({"A":100,"B":240,"C":300,"D":480},lambda N:F(60,N)==F(8,40)),"capture-recapture proportion 60/N=8/40")
# 12: line through (-4,0),(0,6)
sl=F(6,4); assert sl==F(3,2)
B=[F(c,4) for c in range(-80,81) if all(F(3,2)*X+F(c,4)==sl*X+6 for X in (-4,0,1))]
gi(12,B,"coincident lines; graph passes (-4,0),(0,6)")
N=lambda t:-2*(t-15)**2+1250
best=max((F(k,100) for k in range(0,4001)),key=N)
mc(13,ch({"A":15,"B":30,"C":40,"D":1250},lambda v:v==best),"grid search maximum on [0,40]")
h_=sp.symbols('h')
gi(14,sp.solve(360-40*h_-F(360,2),h_),"solve D(h)=D(0)/2")
# 15: topsoil thickness is D(0)
n,c=sp.symbols('n c',positive=True); aa=sp.symbols('a',positive=True)
D0=(aa*n+c).subs(n,0)
mc(15,ch({"A":aa,"B":n,"C":c,"D":aa*n},lambda v:sp.simplify(v-D0)==0),"topsoil depth equals D(0)")
gi(16,[13*d for d in range(1,1000) if 24+9*d==13*d],"search day count with equal cost")
mc(17,{"A":True,"B":False,"C":False,"D":False},"reasoned: sample drawn only from pedestrians on one downtown street is not representative of all residents (B 640 is adequate; C population size and D undecided share do not bias)")
def irr(c):
    r=sp.solve(c[0]*x**2+c[1]*x+c[2],x)
    return len(set(r))==2 and all(s.is_real and s.is_rational is False for s in r)
mc(18,ch({"A":(3,-5,4),"B":(4,-12,9),"C":(2,-7,3),"D":(3,-8,2)},irr),"solve each, test two distinct real irrational roots")
mc(19,ch({"A":5,"B":14,"C":32,"D":42},lambda m:86-m==2*(22+m)),"test 86-m=2(22+m)")
mc(20,ch({"A":F(1,9),"B":2,"C":6,"D":9},lambda k:all(F(3)**(X+2)==k*F(3)**X for X in range(-5,6))),"test g(x)=f(x+2)=k f(x)")
r=sp.symbols('r',positive=True)
# plate side 20 (area 400), four circles of total area 49*pi
rs=sp.solve(400-4*sp.pi*r**2-(400-49*sp.pi),r)
assert all(4*v<=20 for v in rs)
gi(21,rs,"400-4*pi*r^2=400-49*pi; 2x2 packing fits in side 20")
def half(db):
    ratio=sp.Integer(14)/(14+db)
    return float(db)>0 and sp.simplify(ratio**2-sp.Rational(1,2))==0
s2=sp.sqrt(2)
mc(22,ch({"A":14*s2-14,"B":7*s2,"C":sp.Integer(14),"D":14*s2},half),"similar triangles: (AD/AB)^2=1/2")
print(json.dumps(out,indent=1))
