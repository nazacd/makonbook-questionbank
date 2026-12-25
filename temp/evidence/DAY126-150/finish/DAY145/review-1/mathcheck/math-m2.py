import json
from fractions import Fraction as F
import sympy as sp
R=sp.Rational
out=[]
def mc(q,tests,method):
    res={k:bool(v) for k,v in tests.items()}
    t=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m2-{q:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":f"math-m2-{q:02d}","answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":vals,"method":method})
x,y,k,m,p,a,c,f,t=sp.symbols('x y k m p a c f t')

# 1: line read from figure: passes (0,90), (10,30)
s=F(30-90,10); b=90
mc(1,{"A":s==-6,"B":s==6,"C":b==6,"D":s*6+b==0},"reasoned: slope (30-90)/10 from figure; judge each statement")
# 2
mc(2,{k_:n-24*3==18 for k_,n in zip("ABCD",[54,72,90,126])},"n-24*3=18")
# 3
mc(3,{"A":False,"B":False,"C":True,"D":False},"reasoned: margin of error shrinks as sample size grows (same method, same estimate); A reverses it, B contradicts equal 40%, D population size does not explain it")
# 4: y=A(x-8)^2+v through (3,7),(k,7), A>0
A=sp.symbols('A',positive=True)
grid(4,[r for r in sp.solve(sp.expand(A*(k-8)**2-A*(3-8)**2),k) if r!=3],"symmetry about x=8")
# 5: translated line y=10-2x-4
line=10-2*x-4
ch={"A":2*x+y-4,"B":2*x+y-6,"C":2*x+y-14,"D":6*x+y-10}
mc(5,{n:sp.expand(e.subs(y,line))==0 for n,e in ch.items()},"substitute translated line identically")
# 6
ch={"A":p*(18+f),"B":18*p+f,"C":18*f*p,"D":p+18+f}
mc(6,{n:sp.expand(e-(18*p+f*p))==0 for n,e in ch.items()},"symbolic identity")
# 7: region from figure: boundary (0,12)-(6,0), x,y>=0
pts={"A":(1,5),"B":(2,7),"C":(6,4),"D":(5,1)}
mc(7,{n:(X>=0 and Y>=0 and Y<=12-2*X and X>=4) for n,(X,Y) in pts.items()},"region y<=12-2x and x>=4")
# 8
a_,c_=sp.symbols('a c',positive=True)
d=sp.expand(a_*(x-1)+c_-(a_*x+c_))
ch={"A":a_,"B":-a_,"C":-c_,"D":-(c_-a_)}
mc(8,{n:sp.expand(d-e)==0 for n,e in ch.items()},"W(x-1)-W(x)")
# 9
ch={"A":F(25,10000),"B":F(375),"C":F(400),"D":F(625)}
mc(9,{n:v*F(5,4)==500 for n,v in ch.items()},"density*volume=mass")
# 10: AED=180-107, ACB=AED (parallel)
grid(10,[180-40-(180-107)],"corresponding angles and triangle sum; figure confirms angle DEC between ED and EC")
# 11: line from figure (0,20),(5,320)
s=F(300,5); T=lambda h:20+s*h
mc(11,{"A":T(0)==60,"B":T(6)==60,"C":1/s==60,"D":s==60},"reasoned: slope 300/5=60 from figure; judge each statement")
# 12
B,G=sp.symbols('B G'); sol=sp.solve([2*B+5*G-2180,4*B+3*G-2260],[B,G])
mc(12,{n:sol[B]+sol[G]==v for n,v in zip("ABCD",[300,340,640,740])},"linear system")
# 13
ch={"A":R(1,12),"B":R(1,10),"C":R(5,6),"D":R(12)}
mc(13,{n:all(sp.simplify(sp.log(R(6,5))*(v*mm)-sp.log(R(6,5))*R(mm,12))==0 for mm in (1,12,30)) for n,v in ch.items()},"1.2^(km)=1.2^(m/12)")
# 14
mc(14,{n:36*(v+3)-12*(v+3)==384 for n,v in zip("ABCD",[5,8,10,13])},"36(p+3)-12(p+3)=384")
# 15
pct=(1-F(88,100)/F(110,100))*100
mc(15,{n:pct==v for n,v in zip("ABCD",[F(32,10),20,22,80])},"1-0.88/1.10")
# 16
grid(16,[3*r-7 for r in sp.solve(15*x-35-(63-(6*x-14)),x)],"solve linear equation")
# 17
sols=[(ch_,225-ch_) for ch_ in range(226) if F(45,100)*ch_+F(80,100)*(225-ch_)==131]
assert len(sols)==1
ad=F(8,10)*sols[0][1]
mc(17,{n:ad==v for n,v in zip("ABCD",[63,68,85,140])},"exhaustive split of 225")
# 18: roots of x^2-(5+m)x+2-k have sum -6
def t18(v):
    kk=sp.symbols('kk')
    roots_sum=5+v
    disc=(5+v)**2-4*(2-kk)  # positive for large enough kk
    return R(roots_sum,2)==-3 and disc.subs(kk,100)>0
mc(18,{n:t18(v) for n,v in zip("ABCD",[-11,-8,-1,0])},"midpoint x=(5+m)/2=-3, two intersections exist")
# 19
d2=(5+3)**2+(-1-4)**2
grid(19,[next(r for r in range(1,100) if d2<r*r)],"least integer r with r^2>89")
# 20: older T, newer T-7
def t20(T): return T>7 and F(1,T)+F(1,T-7)==F(1,12)
assert [T for T in range(8,1000) if t20(T)]==[28]
mc(20,{n:t20(v) for n,v in zip("ABCD",[21,24,28,31])},"1/T+1/(T-7)=1/12")
# 21: yearly factor g with g^2 = 1.44^3
mc(21,{n:(1+v/100)**2==F(144,100)**3 for n,v in zip("ABCD",[F(20),F(44),F(66),F(728,10)])},"factor 1.44^(12/8)")
# 22: r=1 wlog (pi cancels)
h=sp.symbols('h',real=True)
target=R(4,5)*(R(6,3)+13)
vals=[]
for s_ in sp.solve((h/6)**2*h/3-target,h):
    if 0<=s_<=6: vals.append(s_)
for s_ in sp.solve(2+(h-6)-target,h):
    if 6<s_<=19: vals.append(s_)
grid(22,vals,"piecewise volume in depth h equals 4/5 of total")
print(json.dumps(out,indent=1))
