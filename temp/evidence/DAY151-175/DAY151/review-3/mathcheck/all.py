import json
from fractions import Fraction as F
import sympy as sp
res=[]
def mcq(qid,flags,method):
    t=[k for k,v in flags.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    res.append({"qid":qid,"answer":a,"choice_results":{k:bool(v) for k,v in flags.items()},"method":method})
def grid(qid,vals,method):
    v=[str(x) for x in vals]
    res.append({"qid":qid,"answer":v[0] if len(v)==1 else ("none" if not v else "multiple"),"choice_results":None,"all_answers":v,"method":method})
# m1-13: mile marker = distance from western border
M=lambda t:212-60*t
ts=[F(i,100) for i in range(301)]
dec=all(M(b)<M(a) for a,b in zip(ts,ts[1:]))
const_speed=len({(M(b)-M(a))/(b-a) for a,b in zip(ts,ts[1:])})==1
mcq("math-m1-13",{"A":not const_speed,"B":dec,"C":M(0)==0,"D":all(M(b)>M(a) for a,b in zip(ts,ts[1:]))},
 "reasoned: distance from western border M(t) strictly decreases at constant rate, M(0)=212")
orders={"A":(-2,1,5),"B":(5,1,-2),"C":(1,-2,5),"D":(5,-2,1)}
def incr(o,c):
    v=[-3*x+c for x in o]; return v[0]<v[1]<v[2]
mcq("math-m2-02",{k:all(incr(o,c) for c in range(-100,101)) for k,o in orders.items()},"evaluate f for many c and check strict increase")
eqs={"A":lambda n:(38+n,2*(14+n)),"B":lambda n:(38+n,28+n),"C":lambda n:(38,2*(14+n)),"D":lambda n:(2*(38+n),14+n)}
def same(f):
    sol={n for n in range(-200,201) if 38+n==2*(14+n)}
    return {n for n in range(-200,201) if f(n)[0]==f(n)[1]}==sol
mcq("math-m2-04",{k:same(f) for k,f in eqs.items()},"solution set equals that of green=2*blue after adding n")
w=sp.symbols('w'); ws=sp.solve(10*w+2*w-72,w)[0]
left=72-10*ws
mcq("math-m2-08",{k:left==v for k,v in zip("ABCD",[2,6,12,60])},"solve w, leftover = 72-10w")
print(json.dumps(res,indent=1))
