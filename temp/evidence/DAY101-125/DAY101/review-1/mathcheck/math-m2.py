import json
from fractions import Fraction as F
import sympy as sp
x,a,b,c,t,s,n=sp.symbols('x a b c t s n',real=True)
R=sp.Rational
out=[]
def mcq(i,test,vals,method):
    res={k:bool(test(v)) for k,v in vals.items()}
    ok=[k for k,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%i,"answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":method})
def grid(i,sols,method):
    sols=[str(v) for v in sols]
    out.append({"qid":"math-m2-%02d"%i,"answer":sols[0] if len(sols)==1 else ("none" if not sols else "multiple"),"choice_results":None,"all_answers":sols,"method":method})
def ch(*v): return dict(zip("ABCD",v))
def eq(p,q): return sp.simplify(p-q)==0

# 1: place J,L on the x-axis, K at height 9 (shoelace)
area=sp.Polygon(sp.Point(0,0),sp.Point(12,0),sp.Point(5,9)).area
mcq(1,lambda v:abs(area)==v,ch(21,27,54,108),"shoelace area with base 12, height 9")
# 2
sol=sp.solve([a-b+c,81*a+9*b+c,c-b**2/(4*a)-50],[a,b,c],dict=True)
sums=[S[a]+S[b]+S[c] for S in sol if S[a]<0]
assert len(sums)==1
mcq(2,lambda v:v==sums[0],ch(-2,18,32,50),"solve roots at -1,9 and vertex value 50")
# 3
grid(3,[40*(1-F(15,100))],"40*0.85")
# 4
ys=sp.solve(sp.Eq(sp.Symbol('y'),abs(3*4-14)+2),sp.Symbol('y'))
mcq(4,lambda v:v in ys,ch(4,2,0,-2),"evaluate at x=4")
# 5
S5=sum(sp.solve(3*x**2+7-15*x,x))
mcq(5,lambda v:eq(S5,v),ch(5,R(7,3),R(-7,3),-5),"sum of exact roots")
# 6: line read from figure through (0,2),(4,8),(12,20)
m=F(8-2,4); assert 2+m*12==20
mcq(6,lambda v:v==2+m*8,ch(4,10,12,14),"line of best fit read from figure, evaluated at 8")
# 7
tot=lambda k:sum(k+4 for _ in range(k))+3*k
exprs=ch(lambda k:k*k+3*k+4,lambda k:k*k+7*k,lambda k:4*k*k+4*k,lambda k:8*k*k)
mcq(7,lambda f:all(f(k)==tot(k) for k in range(1,50)),exprs,"count learners for k=1..49")
# 8
grid(8,[10*v for v in sp.solve(5*x+19-56,x)],"solve 5x+19=56, times 10")
# 9
grid(9,[v for v in sp.solve((x/2)**2-36,x) if v>0],"positive root of (0.5s)^2=36")
# 10
base=sp.solveset(5*x+14<49,x,sp.S.Reals)
mcq(10,lambda v:sp.solveset(x<v,x,sp.S.Reals)==base,ch(35,30,R(63,5),7),"compare solution sets")
# 11: coordinates, DE parallel BC, AD=8, DB=6, DE=12
A=sp.Point(0,0); B=sp.Point(14,0); D=sp.Point(8,0); E=D+sp.Point(0,12); C=A+(E-A)*R(14,8)
diff=B.distance(C)-D.distance(E)
mcq(11,lambda v:eq(diff,v),ch(4,6,9,16),"similar triangles by coordinates (AD=8, DB=6, DE=12 from figure)")
# 12
i0,r=sp.symbols('i0 r')
S12=sp.solve([i0+3*r-64,i0+7*r-108,i0+11*r-152],[i0,r],dict=True)[0]
mcq(12,lambda v:v==S12[i0],ch(11,31,53,64),"linear fit to table")
# 13: figure points (0,36),(10,30), thousands
rate=F((30-36)*1000,10)
stm=ch((600,1),(6000,1),(600,10),(6,10))
mcq(13,lambda p:F(-p[0],p[1])==rate,stm,"reasoned: slope from figure is -600 residents per year; each statement's rate compared")
# 14
grid(14,[(260-k)-k for k in range(261) if 35*k+8*(260-k)==3808],"exhaustive search over color page count")
# 15
h=-16*t**2+16*t+320
t1=[v for v in sp.solve(h-320,t) if v>0 and sp.diff(h,t).subs(t,v)<0]
t2=[v for v in sp.solve(h,t) if v>0]
grid(15,[q-p for p in t1 for q in t2],"time at h=0 minus descending time at h=320")
# 16
est=F(12,150)*4000
mcq(16,lambda v:v==est,ch(3680,500,480,320),"sample proportion times 4000")
# 17
depth=76*sp.sin(sp.pi/6)
mcq(17,lambda v:eq(depth,v),ch(152,38*sp.sqrt(3),38,R(76,3)),"76 sin 30")
# 18
T=lambda k:F(4,100)*2**k
mcq(18,lambda p:all((T(k+p[1])-T(k))/T(k)*100==p[0] for k in range(0,9-p[1])),ch((700,3),(400,2),(800,3),(400,4)),"percent increase for each step over n=0..8")
# 19
g=max(sp.solve((x+17)**2-36,x))
mcq(19,lambda v:v==g,ch(-23,-11,6,23),"greater root")
# 20
means={F(2*k*k+11*k+38,k+3) for k in range(1,100000) if (2*k*k+11*k+38)%(k+3)==0}
assert len(means)==1
mcq(20,lambda v:v in means,ch(45,46,51,52),"search n for integer mean")
# 21
mcq(21,lambda v:v*(1-F(3,10)-F(1,4))-v*F(1,4)==72,ch(160,162,240,360),"test total in orchard-minus-squash condition")
# 22
L=F(96)
for _ in range(8): L-=F(29,4)+F(1,8)
grid(22,[L],"subtract 8 pieces plus kerf")
for o in out:
    if o["choice_results"] is None:
        def fm(v):
            q=F(v); return str(q.numerator) if q.denominator==1 else str(float(q))
        o["all_answers"]=[fm(v) for v in o["all_answers"]]; o["answer"]=o["all_answers"][0] if len(o["all_answers"])==1 else o["answer"]
print(json.dumps(out,indent=1))
