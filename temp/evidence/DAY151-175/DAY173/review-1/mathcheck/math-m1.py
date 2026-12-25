import json, math
from fractions import Fraction as F
import sympy as sp
x,y,t,n,d,c,p=sp.symbols('x y t n d c p',real=True)
R=sp.Rational
out=[]
def mc(i,res,method):
    t_=[k for k,v in res.items() if v]
    a=t_[0] if len(t_)==1 else ('none' if not t_ else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":a,"choice_results":res,"method":method})
def gr(i,vals,method):
    vals=[str(v) for v in vals]
    a=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":a,"choice_results":None,"all_answers":vals,"method":method})

# 1 minimum of 14+3sqrt(x), x>=0
m=sp.minimum(14+3*sp.sqrt(x),x,sp.Interval(0,sp.oo))
mc(1,{k:v==m for k,v in zip("ABCD",[14,11,3,0])},"minimum of 14+3sqrt(x) on x>=0")
# 2 dose model
D=sp.symbols('D')
amt=0; before=None
for k in range(3):
    if k: amt=amt*R(1,4)
    if k==2: before=amt
    amt=amt+D
gr(2,[before.subs(D,s) for s in sp.solve(sp.Eq(amt,210),D)],"simulate three doses, solve for dose")
# 3
v=F('57.15')/F('2.54')
mc(3,{k:v==F(s) for k,s in zip("ABCD",["225","145.161","54.61","22.5"])},"57.15/2.54")
# 4 figure: recorded masses
mass=[3,4,5,6,7,9,10,11]
mc(4,{k:not(min(mass)<=m_<=max(mass)) for k,m_ in zip("ABCD",[3,8,10,13])},"extrapolation = outside [3,11] read from figure")
# 5
B=lambda t:650*F('1.04')**t
mc(5,{k:B(1)-B(0)==v for k,v in zip("ABCD",[26,52,104,676])},"B(1)-B(0)")
# 6 exterior turns total one full revolution
last=360-118-97
gr(6,[a for a in range(1,180) if 118+97+a==360],"exterior angles of triangle sum to 360")
# 7
pts=[(3,78),(4,96),(7,150)]
s={F(b[1]-a[1],b[0]-a[0]) for a in pts for b in pts if a!=b}
gr(7,sorted(s),"slope from all pairs")
# 8
f=lambda u:u**2-14*u+58
g=sp.expand(f(x-5))
gr(8,sp.solve(sp.diff(g,x),x),"vertex of g(x)=f(x-5)")
# 9
area=R(1,2)*(20+44)*30-sp.pi*36
mc(9,{k:sp.simplify(e-area)==0 for k,e in zip("ABCD",[960-36*sp.pi,960-12*sp.pi,1320-36*sp.pi,1920-36*sp.pi])},"trapezoid minus circle")
# 10
A=(2*x+6)*(3*x-4)/2
mc(10,{k:sp.expand(e-A)==0 for k,e in zip("ABCD",[R(3,2)*x**2+R(5,2)*x-6,6*x**2+10*x-24,3*x**2-5*x-12,3*x**2+5*x-12])},"half product of diagonals")
# 11
q=F('0.97')
fs=[lambda n:q*n,lambda n:1-F('0.03')*n,lambda n:q**n,lambda n:F('0.03')**n]
mc(11,{k:all(fn(i)==math.prod([q]*i) for i in range(1,40)) for k,fn in zip("ABCD",fs)},"product of independent probabilities")
# 12
es=[lambda d:10+4*d,lambda d:10*d-4,lambda d:10-4*d,lambda d:4-10*d]
def sim(d):
    s=10
    for _ in range(d): s-=4
    return s
mc(12,{k:all(e(i)==sim(i) for i in range(0,30)) for k,e in zip("ABCD",es)},"simulate losing 4 s per day from +10")
# 13
mc(13,{"A":False,"B":True,"C":False,"D":False},"reasoned: margin of error gives plausible interval 71+-3 for the population mean only; not individual scores or an exact value")
# 14 sample many positive p,q and points on line
hit={1:False,2:False,3:False,4:False}
for P in [F(1,7),F(1),F(5),F(40)]:
    for Q in [F(1,9),F(1),F(3),F(50)]:
        for i in range(-4000,4001):
            X=F(i,4); Y=(-12-P*X)/Q
            if X and Y: hit[{(True,True):1,(False,True):2,(False,False):3,(True,False):4}[(X>0,Y>0)]]=True
mc(14,{k:not hit[q_] for k,q_ in zip("ABCD",[4,3,2,1])},"search points on px+qy=-12 for positive p,q")
# 15
sols=set(sp.solve((3*x-4)**2-(x+10)**2,x))
assert all(abs(3*s_-4)==abs(s_+10) for s_ in sols)
mc(15,{k:set(v_)==sols for k,v_ in zip("ABCD",[[7],[R(-3,2),7],[R(7,2),7],[-7,R(3,2)]])},"solve |3x-4|=|x+10|")
# 16
x0=sp.solve(2*x+11-5,x)[0]
mc(16,{k:v_*(x0+9)==42 for k,v_ in zip("ABCD",[7,R(7,2),-11,-14])},"substitute x from first equation")
# 17
cos=sp.sqrt(1-R(12,13)**2)
gr(17,[sp.simplify(26-26*cos)],"page width minus horizontal projection 26cos x")
# 18 figure lines
def line(a,b): return F(b[1]-a[1],b[0]-a[0]), a[1]-F(b[1]-a[1],b[0]-a[0])*a[0]
m1,b1=line((-3,1),(3,5)); m2,b2=line((-3,-3),(3,1))
num='inf' if (m1,b1)==(m2,b2) else (0 if m1==m2 else 1)
mc(18,{"A":num=='inf' and m1==m2,"B":num==0 and m1==m2 and b1!=b2,"C":num==1,"D":num==2},"slopes/intercepts read from figure")
# 19
line_=lambda X:F(3,5)*X-4
grid=[(F(i,2),F(j,5)) for i in range(-20,21) for j in range(-100,101)]
regs=[lambda X,Y:Y>=line_(X),lambda X,Y:Y>line_(X),lambda X,Y:Y<line_(X),lambda X,Y:Y<=line_(X)]
mc(19,{k:all(r(X,Y)==(Y<line_(X)) for X,Y in grid) for k,r in zip("ABCD",regs)},"compare region membership on grid")
# 20
s20=sp.solve(2*(x+4)**2-3*(x+4)-9,x)
mc(20,{k:v_==max(s20) for k,v_ in zip("ABCD",[3,-1,R(-3,2),R(-11,2)])},"greater root")
# 21 test each statement on the system's solution
g_,m_=sp.symbols('g m')
so=sp.solve([g_+m_-150,g_-4*m_],[g_,m_]); G,M=so[g_],so[m_]
mc(21,{"A":M==4*G,"B":G==M+4,"C":G==4*M,"D":M==G+4},"evaluate statements at system solution")
# 22
gr(22,sp.solve(R(8,5)*(p-R(3,2))-24,p),"solve 1.6(p-1.5)=24")
print(json.dumps(out,indent=1))
