import json, math, re, statistics
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, solve, simplify, expand, Eq, solveset, S, Interval, pi, cos, sin
out=[]
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m1-{n:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(n,vals,method):
    a=[str(v) for v in vals]
    out.append({"qid":f"math-m1-{n:02d}","answer":a[0] if len(a)==1 else ("none" if not a else "multiple"),"choice_results":None,"all_answers":a,"method":method})
x,y,c,d,h,t,n,b=symbols('x y c d h t n b',real=True)

mcq(1,{k:(75+v)==4*(75-v) and 75-v>=0 for k,v in zip("ABCD",[F(75,4),F(30),F(45),F(225,4)])},"test 75+b=4(75-b)")
# figure: angle APT=55, TPB=x, T inside angle APB=172
mcq(2,{k:55+v==172 for k,v in zip("ABCD",[117,125,133,172])},"APT+TPB=APB=172")
# figure: line through (0,-2),(3,4)
f=lambda v:F(4-(-2),3)*v-2
mcq(3,{k:f(f(v))==f(v)+1 for k,v in zip("ABCD",[F(3,2),F(5,2),F(3),F(4)])},"f(x)=2x-2 from graph; substitute")
s=solveset(Eq(4*(R(5,2)*x-3)+5,10*x-7),x,S.Reals)
cnt="inf" if s==S.Reals else len(s)
mcq(4,{"A":cnt==0,"B":cnt=="inf","C":cnt==1,"D":cnt==2},"solveset over reals")
k_=F(14,4)
mcq(5,{k:F(q)==k_*p for k,(p,q) in zip("ABCD",[(10,35),(14,4),(8,18),(2,12)])},"y=(14/4)x")
d_=lambda v:F(6,5)*F(9,10)**v
mcq(6,{k:d_(5)==v*d_(4) for k,v in zip("ABCD",[F(5,4),F(6,5),F(27,25),F(9,10)])},"d(5)=k d(4)")
pts=[(0,60),(2,50),(4,40),(6,30),(8,20),(10,10),(12,0)]
mcq(7,{k:all(g(a)==v for a,v in pts) for k,g in zip("ABCD",[lambda t:60-5*t,lambda t:60+5*t,lambda t:60-12*t,lambda t:12-5*t])},"match graph points")
sol=solve([y-(x/2+3),y-(-R(3,4)*x+8)],[x,y],dict=True)[0]
mcq(8,{k:sol[y]==v for k,v in zip("ABCD",[8,R(11,2),5,4])},"intersection of roof lines")
L=[19,28,14,23,19,11,19]; m=statistics.median(L); g=sum(v>m for v in L)
mcq(9,{k:g==v for k,v in zip("ABCD",[5,4,3,2])},f"median {m}, count greater")
data=[(8,4.4),(12,10.2),(16,17.8),(24,40.5)]
models={"A":lambda d:.55*d,"B":lambda d:1.45*d-7.2,"C":lambda d:.07*d*d,"D":lambda d:.82*1.23**d}
sse={k:sum((g(a)-v)**2 for a,v in data) for k,g in models.items()}
mx={k:max(abs(g(a)-v) for a,v in data) for k,g in models.items()}
mcq(10,{k:sse[k]==min(sse.values()) and mx[k]==min(mx.values()) for k in models},"least SSE and max error: "+", ".join(f"{k}:{sse[k]:.3g}" for k in sse))
ok=lambda g:all(simplify(t*g(t)-60*12)==0 for _ in [0]) 
mcq(11,{k:ok(g) for k,g in zip("ABCD",[lambda t:t/5,lambda t:5*t,lambda t:60/t,lambda t:720/t])},"t*n(t)=60*12")
e=(n+2)**2-3*n
mcq(12,{k:expand(e-v)==0 for k,v in zip("ABCD",[n**2+n+4,n**2+7*n+4,n**2-3*n+4,n**2-n+4])},"expand identity")
s=solve([10*x+20*y-300,x-y-6],[x,y],dict=True)
grid(13,[r[x] for r in s],"solve system")
grid(14,solve(Eq(sqrt(2*x),14),x),"solve sqrt(2x)=14")
true=solveset(2*(x-7)<x+5,x,S.Reals)
mcq(15,{k:true==v for k,v in zip("ABCD",[Interval.open(-S.Infinity,-9),Interval.open(-S.Infinity,9),Interval.open(-S.Infinity,19),Interval.open(12,S.Infinity)])},"solution set equality")
mcq(16,{k:F(v,240)==F(1,5) and 54+66+v<=240 for k,v in zip("ABCD",[24,48,60,72])},"Syrah/240=1/5")
area=5*4*F(3)*F(5,2)
mcq(17,{k:area==v for k,v in zip("ABCD",[F(135,2),150,220,300])},"20 stamps x 7.5")
leg=symbols('leg',positive=True)
grid(18,[r**2/2 for r in solve(2*leg**2-18**2,leg)],"legs from hypotenuse; area")
A=lambda v:200*R(2)**R(v,3)
grid(19,[A(9)-A(3)],"A(9)-A(3)")
w=symbols('w',positive=True)
grid(20,[6*r for r in solve(6*w*w*4-2400,w)],"6w*w*4=2400")
fx=lambda v:v*3**v
grid(21,[fx(1)+fx(4)],"f(1)+f(4)")
# complete the square: r^2 = 25+9-c
grid(22,solve(Eq(25+9-c,16),c),"(x+5)^2+(y-3)^2=34-c=16")
print(json.dumps(out,indent=1))
