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

x=sp.symbols("x")
grid("math-m1-08",sp.solve(sp.Eq((x-17)/4,(x-17)/9),x),"solve equation")
# figure: segment (0,12)-(6,0)
line=lambda a:12-2*a
assert all(8*a+4*line(a)==48 for a in range(7))
def t(k):
    a={"A":12,"B":8,"C":6,"D":4}[k]; return 8*a+4*a==48
mcq("math-m2-01",t,"x=y in 8x+4y=48, consistent with graph")
c=sp.symbols("c")
grid("math-m2-02",sp.solve(sp.Eq(c*2,36*4),c),"2c=144")
grid("math-m2-07",[m*m for m in range(0,73) if m*m+m==72],"search medals m with m^2+m=72")

print(json.dumps(res,indent=1))
