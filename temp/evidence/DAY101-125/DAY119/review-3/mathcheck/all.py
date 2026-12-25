import json
from fractions import Fraction as F
import sympy as sp
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    return dict(qid=q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=m)
def grid(q,sols,m):
    return dict(qid=q,answer=str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),choice_results=None,all_answers=[str(s) for s in sols],method=m)
out=[]
f=lambda n:2*F(5)**n
out.append(grid("math-m1-11",[n for n in range(-100,101) if f(n)>1000 and not f(n-1)>1000],"exhaustive search of integers (f increasing)"))
h=sp.symbols('h')
fs={"A":96-4*h,"B":75-7*h,"C":40-8*h,"D":52-9*h}
rate={k:-sp.diff(v,h) for k,v in fs.items()}
out.append(mcq("math-m2-01",{k:all(rate[k]>rate[j] for j in rate if j!=k) for k in fs},"compare tons sorted per hour (negative slope)"))
C=sp.symbols('C',positive=True)
out.append(grid("math-m2-03",sp.solve(sp.Rational(55-30,100)*C-80,C),"solve 25% of capacity = 80"))
p=sp.symbols('p')
sols=[s for s in sp.solve(8*p*p+(p-5)*(8*p+40)-3400,p) if s>5]
second={(s-5)*(8*s+40) for s in sols}
out.append(mcq("math-m2-13",{k:second=={v} for k,v in dict(A=1600,B=1700,C=1800,D=2000).items()},"solve total receipts for price, evaluate night two"))
print(json.dumps(out,indent=1))
