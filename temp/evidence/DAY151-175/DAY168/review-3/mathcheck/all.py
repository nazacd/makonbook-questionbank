import json
from fractions import Fraction as F
import sympy as sp
res=[]
def mcq(q,fn,method):
    r={k:bool(fn(k)) for k in "ABCD"}
    t=[k for k in r if r[k]]
    res.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":r,"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    res.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

ages=range(0,131)
want=[a for a in ages if not(a<19) and not(a>=65)]
C={"A":lambda a:19<a<65,"B":lambda a:19<a<=65,"C":lambda a:19<=a<65,"D":lambda a:19<=a<=65}
mcq("math-m1-02",lambda k:[a for a in ages if C[k](a)]==want,"brute force all whole ages 0-130")
P=lambda b:150+F(1,100)*b
diffs={P(b)-P(b-600) for b in range(600,100001,100)}
mcq("math-m1-08",lambda k:diffs=={F({"A":156,"B":150,"C":60,"D":6}[k])},"P(b)-P(b-600) exact for many b")
h=sp.symbols("h")
s=sp.solve(sp.Eq(26-10*h,14-2*h),h); assert len(s)==1 and s[0]>0
mcq("math-m1-15",lambda k:{"A":11,"B":12,"C":16,"D":23}[k]==26-10*s[0],"solve T=dew point")
grid("math-m1-19",[n for n in range(1,10001) if any(k==17 and n-k+1==26 for k in range(1,n+1))],"search n")
d=sp.symbols("d")
def t2(k):
    L={"A":5,"B":8,"C":12,"D":13}[k]; m=L-5
    return m>=0 and 2*m+L==29
mcq("math-m2-02",t2,"mill=L-5, check 2*mill+L=29")
def t12(k):
    x={"A":F(49,10),"B":F(51,10),"C":F(6),"D":F(14)}[k]
    blue=F(20)
    for i in range(2): blue-=x*blue/20
    return 0<=x<=20 and blue==F(98,10)
mcq("math-m2-12",t12,"simulate two replacements exactly")
mcq("math-m2-16",lambda k:{"A":600,"B":500,"C":100,"D":96}[k]==F(5,2)*240,"sample mean times population")

print(json.dumps(res,indent=1))
