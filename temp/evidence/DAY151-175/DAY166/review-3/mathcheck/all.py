import json
from fractions import Fraction as F
import sympy as sp
R=[]
def grid(q,vals,m):
    R.append({"qid":q,"answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":m})
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
n=sp.symbols('n')
e=lambda v:4**v*4
ch={"A":lambda v:F(4)**(v+1),"B":lambda v:F(4)**(4*v),"C":lambda v:F(16)**v,"D":lambda v:F(16)**(4*v)}
mcq("math-m1-09",{k:all(f(v)==4*F(4)**v for v in range(-3,6)) for k,f in ch.items()},"evaluate at several integers n")
rad,h=6,5
area=lambda H:2*sp.pi*rad**2+2*sp.pi*rad*H
diff=4*area(h)-area(4*h)
mcq("math-m1-13",{k:sp.simplify(diff-v*sp.pi)==0 for k,v in {"A":108,"B":144,"C":216,"D":288}.items()},"4 closed cylinders minus stacked cylinder surface")
x,y=sp.symbols('x y',real=True)
s=sp.solve([x-y-3,x**3-y**3-180],[x,y],dict=True)
vals=sorted({sp.nsimplify(sp.expand(d[x]*d[y])) for d in s if d[x].is_real and d[y].is_real})
grid("math-m1-17",vals,"solve system over reals, compute xy")
def ok(f):
    return F(5,4)*f-9==f+9
mcq("math-m1-21",{k:ok(v) for k,v in {"A":36,"B":72,"C":81,"D":90}.items()},"1.25F - 9 = F + 9")
print(json.dumps(R,indent=1))
