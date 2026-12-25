import json, random
from fractions import Fraction as F
import sympy as sp
x,y,m,c,k,h,w,g,n,b,t,d=sp.symbols('x y m c k h w g n b t d',real=True)
out=[]
def q(i): return "math-m1-%02d"%i
def mcq(i,res,method):
    true=[a for a,v in res.items() if v]
    out.append({"qid":q(i),"answer":true[0] if len(true)==1 else ("none" if not true else "multiple"),
                "choice_results":{a:bool(v) for a,v in res.items()},"method":method})
def grid(i,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":q(i),"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),
                "choice_results":None,"all_answers":s,"method":method})
eq=lambda a,b_: sp.simplify(a-b_)==0

bs=sp.solve(9*2+b-11,b); grid(1,[9*3+v for v in bs],"solve b from f(2)=11, evaluate f(3)")

# q2: equation equivalent to 2x-7 = x+9
target=sp.solve(sp.Eq(2*x-7,x+9),x)
ch={"A":(7-2*x,x+9),"B":(2*x-7+9,x),"C":(2*x-7,x+9),"D":(2*(x-7),x+9)}
mcq(2,{a:sp.expand((l-r)-(2*x-7-(x+9)))==0 or sp.expand((l-r)+(2*x-7-(x+9)))==0 for a,(l,r) in ch.items()},"compare each equation with 2x-7=x+9")

H=lambda s:240-8*s
zero=sp.solve(H(t),t)
# statements as claims about the model (time measured from parachute opening)
mcq(3,{"A":H(0)==30,"B":zero==[30] and H(30)==0,"C":H(0)-H(1)==30,"D":False},"reasoned: h(30)=0 means height 0 at 30 s after opening; launch time is not the origin of t; other claims checked against h")

e=12+sp.Rational(1,10)*(m-200); T=sp.Rational(1,10)
mcq(4,{a:eq(e,v) for a,v in {"A":T*m-188,"B":T*m+32,"C":T*m-20,"D":T*m-8}.items()},"symbolic equivalence")

M=lambda s:20-F(4,5)*s*s
roots=[r for r in sp.solve(20-sp.Rational(4,5)*t**2,t) if r>0]
mcq(5,{a:M(v)==0 and v>0 and roots==[v] for a,v in {"A":F(25),"B":F(16),"C":F(25,2),"D":F(5)}.items()},"positive root of height=0")

# q6: random congruent triangles with vertex correspondence
def d2(a,b_): return (a[0]-b_[0])**2+(a[1]-b_[1])**2
res={a:True for a in "ABCD"}
random.seed(1)
for _ in range(500):
    P,Q,R=[(random.randint(-50,50),random.randint(-50,50)) for _ in range(3)]
    X,Y,Z=[(-p[1]+7,p[0]-3) for p in (P,Q,R)]
    for a,v in {"A":d2(P,Q)==d2(Y,Z),"B":d2(Q,R)==d2(Y,Z),"C":d2(P,R)==d2(X,Y),"D":d2(Q,R)==d2(X,Z)}.items():
        res[a]&=v
mcq(6,res,"test each equality over random congruent triangle pairs with stated correspondence")

P=lambda s:100*sp.Rational(1,2)**(s/sp.Rational(11,2))
mcq(7,{a:sp.simplify(P(v)-sp.Rational(25,2))==0 for a,v in {"A":sp.Rational(33,2),"B":sp.Integer(11),"C":sp.Rational(77,16),"D":sp.Rational(11,16)}.items()},"substitute each altitude; P(h) is monotonic")

# q8: figure: dashed line y=-3, shaded below
pts=[(F(i,4),F(j,4)) for i in range(-24,25) for j in range(-24,25)]
region=lambda X,Y: Y<-3
mcq(8,{a:all(f(X,Y)==region(X,Y) for X,Y in pts) for a,f in {"A":lambda X,Y:X<-3,"B":lambda X,Y:Y>-3,"C":lambda X,Y:Y<-3,"D":lambda X,Y:Y<=-3}.items()},"figure: dashed line y=-3 (excluded), shaded below; compare on grid points")

total=3*c+5*k+4*c+2*k-k
mcq(9,{a:eq(total,v) for a,v in {"A":7*c+6*k,"B":7*c+8*k,"C":6*c+7*k,"D":13*c*k}.items()},"symbolic total")

counts=set()
for _ in range(300):
    L=sorted(random.sample(range(1,1000),41)); med=L[20]; counts.add(sum(v>med for v in L))
mcq(10,{a:counts=={v} for a,v in {"A":40,"B":28,"C":21,"D":20}.items()},"simulate 41 distinct lengths, count above median")

sols=sp.solve(sp.sqrt(3*x+14)-sp.sqrt(3*x-4)-2,x)
assert len(sols)==1
val=sp.nsimplify(sp.simplify((sp.sqrt(3*x+14)+sp.sqrt(3*x-4)).subs(x,sols[0])))
mcq(11,{a:val==v for a,v in {"A":5,"B":9,"C":18,"D":36}.items()},"solve radical equation (x=%s), sum=%s"%(sols[0],val))

mcq(12,{a:all(f(G)==G*(9+2)+4 for G in range(1,50)) for a,f in {"A":lambda G:9*G+4,"B":lambda G:9*G+6,"C":lambda G:11*G+4,"D":lambda G:11*G+44}.items()},"count people for many g")

area=sp.pi*8*10
mcq(13,{a:eq(area,v*sp.pi) for a,v in {"A":80,"B":112,"C":160,"D":640}.items()},"figure: d=8, h=10; lateral area pi*d*h")

A=lambda s:sp.pi*s**2/4
mcq(14,{a:sp.simplify(A(16)/A(8)-v)==0 for a,v in {"A":sp.Rational(1,4),"B":sp.Rational(1,2),"C":2,"D":4}.items()},"ratio of areas")

s=sp.solve(sp.Eq((60+12*x)/(3+x),14),x); grid(15,[3+v for v in s if v>0],"solve average=14, mass=3+x")

sw=sp.solve(3*h+2*w-240,w)[0]
mcq(16,{a:eq(sw,v) for a,v in {"A":80-sp.Rational(2,3)*h,"B":120-sp.Rational(3,2)*h,"C":240-sp.Rational(3,2)*h,"D":120+sp.Rational(3,2)*h}.items()},"solve 3h+2w=240 for w")

def on(P1,P2,p): return (P2[0]-P1[0])*(p[1]-P1[1])==(P2[1]-P1[1])*(p[0]-P1[0])
mcq(17,{a:on((0,-4),(3,2),p) and on((0,16),(3,10),p) for a,p in {"A":(5,6),"B":(5,14),"C":(6,5),"D":(-5,6)}.items()},"collinearity of each point with both lines")

H_=sp.symbols('H',positive=True)
off=sp.Rational(20-6,2)
grid(18,sp.solve(off**2+H_**2-25**2,H_),"figure: isosceles trapezoid 6,20,25,25; Pythagorean theorem")

D=sp.symbols('D',positive=True)
grid(19,sp.solve(sp.pi*D/4-6*sp.pi,D),"arc is one quarter of circumference")

mcq(20,{a:F(12+v,8+6)==F(12,8) for a,v in {"A":4,"B":6,"C":9,"D":21}.items()},"ratio check")

qa,qb,qc,p=sp.symbols('qa qb qc p')
f=lambda s:qa*s*s+qb*s+qc
so=sp.solve([f(1)-11,f(3)-p,f(5)-11,f(7)-35],[qa,qb,qc,p],dict=True)
assert all(s_[qa]!=0 for s_ in so)
grid(21,[s_[p] for s_ in so],"fit quadratic through the table")

N=sp.symbols('N',positive=True)
grid(22,sp.solve(sp.Rational(6,5)*N-sp.Rational(9,10)*N-54,N),"solve 1.2n = 0.9n + 54")

print(json.dumps(out,indent=1))
