import json, math
from fractions import Fraction as F
import sympy as sp
R=[]
def q(n): return "math-m2-%02d"%n
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    R.append({"qid":q(n),"answer":a,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(n,sols,method):
    s=[str(x) for x in sols]
    R.append({"qid":q(n),"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def ch(vals,pred): return {k:pred(v) for k,v in zip("ABCD",vals)}
x,y,w,n,t,b,k=sp.symbols('x y w n t b k')
# 1
v=240*F(3,2)**(14//7); assert 14%7==0
mcq(1,ch([240,360,480,540],lambda c:c==v),"w=14/7=2 weeks, exact power")
# 2: linear with h(1)=46, h(4)=70
step=F(70-46,3)
mcq(2,ch([lambda n:8*n+38,lambda n:8*n+46,lambda n:6*n+40,lambda n:46*n],lambda f:all(f(i)==46+(i-1)*step for i in range(1,20))),"compare with linear model from h(1)=46,h(4)=70")
# 3
D=5**2-4*9; cnt=len(sp.real_roots(x**2+5*x+9))
mcq(3,ch([(-11,1),(-11,0),(61,2),(61,0)],lambda c:c==(D,cnt)),"discriminant and real root count")
# 4
v=503**2-497**2
mcq(4,ch([36,6000,2000,503*497],lambda c:c==v),"exact integer arithmetic")
# 5
mcq(5,ch([12*x+42,12*x+7,12*x+13,2*x+42],lambda e:sp.expand(6*(2*x+7)-e)==0),"identity test")
# 6
v=6*15**2
mcq(6,ch([180,225,900,1350],lambda c:c==v),"six faces")
# 7
g=max(i for i in range(-1000,1001) if -5*i>-45)
mcq(7,ch([-10,-9,8,9],lambda c:c==g),"exhaustive integer search")
# 8
v=2**F(6*60,90); assert F(360,90).denominator==1
v=2**(360//90)
mcq(8,ch([4,8,12,16],lambda c:c==v),"4 doubling periods")
# 9
grid(9,sp.solve(3*x+2*x-3450,x),"3p+2p=3450")
# 10
s=sp.solve([x+y-900,sp.Rational(12,10)*x+sp.Rational(4,10)*y-680],[x,y],dict=True)[0]
pt=sp.Rational(4,10)*s[y]
mcq(10,ch([200,300,480,500],lambda c:c==pt),"solve system; this year's perch = 0.4*last")
# 11
f=lambda k:F(86,10)*k+12
grid(11,[float(f(31)-f(30))],"exact difference")
# 12: g(2)=84 and ratio 0.97 per year
ex=lambda tt:84*F(97,100)**(tt-2)
mcq(12,ch([lambda t:84*F(97,100)**(t-2),lambda t:84*F(97,100)**t,lambda t:84*F(97,100)**(t+2),lambda t:84*F(3,100)**(t-2)],lambda h:all(h(i)==ex(i) for i in range(2,15))),"compare with 84*0.97^(t-2) exactly")
# 13
s=sp.solve([(x+y)/4-5,(x-y)/6-2],[x,y],dict=True)
grid(13,[d[x]*d[y] for d in s],"solve linear system")
# 14
d=sp.solve(10*(x+n)+15*(y+6)-(10*x+15*y),n)[0]
mcq(14,ch([-4,-6,-9,9],lambda c:c==d),"solve for change in x")
# 15
m=sp.symbols('m',positive=True)
grid(15,sp.solve(1/m**2-sp.Rational(4,25),m),"inverse square, positive root")
# 16
X,Y=sp.symbols('X Y')
e=sp.expand((x**2+y**2-24*x+10*y+48).subs({x:X+12,y:Y-5})); r2=-(e-X**2-Y**2); assert r2.is_number
mcq(16,ch([22,96,121,169],lambda c:c==r2),"complete the square; area = pi r^2")
# 17: construct triangles with A=64 (figure), compute orthocenter
def ang(p,q_,r):
    u=(p[0]-q_[0],p[1]-q_[1]);v=(r[0]-q_[0],r[1]-q_[1])
    return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
out=set()
for c in (0.8,1.0,1.3):
    A=(0.0,0.0);B=(1.0,0.0);a=math.radians(64);C=(c*math.cos(a),c*math.sin(a))
    def foot(P,U,Vv):
        d=(Vv[0]-U[0],Vv[1]-U[1]);s=((P[0]-U[0])*d[0]+(P[1]-U[1])*d[1])/(d[0]**2+d[1]**2);return (U[0]+s*d[0],U[1]+s*d[1])
    Dp=foot(B,A,C);Ep=foot(C,A,B)
    d1=(Dp[0]-B[0],Dp[1]-B[1]);d2=(Ep[0]-C[0],Ep[1]-C[1])
    det=d1[0]*(-d2[1])+d2[0]*d1[1]
    s=((C[0]-B[0])*(-d2[1])+d2[0]*(C[1]-B[1]))/det
    H=(B[0]+s*d1[0],B[1]+s*d1[1])
    out.add(round(ang(B,H,C),8))
grid(17,[int(v) if v==int(v) else v for v in out],"coordinate orthocenter with A=64 from figure")
# 18
r=sp.symbols('r');fee=sp.solve(r+sp.Rational(18,100)*r-295,r)[0]
grid(18,[sp.Rational(18,100)*fee],"r+0.18r=295")
# 19
T=1/(sp.Rational(1,8)+1/b)
mcq(19,ch([8-8/(b+8),8-64/(b+8),8-8*b/(b+8),8-(b+8)/(8*b)],lambda e:sp.simplify(e-T)==0),"combined rate equivalence")
# 20
kk=sp.symbols('kk',positive=True)
def ok20(e):
    for kv in [F(1,3),1,2,7,F(13,5)]:
        K=sp.Rational(kv.numerator,kv.denominator) if isinstance(kv,F) else sp.Integer(kv)
        roots=sp.solve(K*x**2+(4*K-5)*x-20,x)
        others=[rr for rr in roots if rr!=-4]
        assert -4 in roots
        other=others[0] if others else -4
        if e.subs(k,K)!=other: return False
    return True
mcq(20,ch([-20/k,5/k,-5/k,k/5],ok20),"common root -4; other root tested at several k")
# 21: excess 45*r^(t/T): r^3 = 30/45
ratio=F(45-15,60-15); v=15+45*ratio**2
mcq(21,ch([20,30,F(3375,100),35],lambda c:c==v),"excess over 15 multiplies by 2/3 per 3 days")
# 22
a,bb=sp.symbols('a bb')
s=sp.solve([sp.expand(a*(x+6)+bb-(a*x+bb)+15), sp.expand(a*3*x+bb-3*(a*x+bb)-18)],[a,bb],dict=True)
grid(22,[d[a]*-8+d[bb] for d in s],"solve for a,b then evaluate")
def norm(o):
    if o["choice_results"] is None:
        o["all_answers"]=[s[:-2] if s.endswith('.0') else s for s in o["all_answers"]]
        if len(o["all_answers"])==1:o["answer"]=o["all_answers"][0]
    return o
print(json.dumps([norm(o) for o in R],indent=1))
