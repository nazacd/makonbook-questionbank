import json, itertools
from fractions import Fraction as F
from sympy import symbols, solve, Eq, Rational as R, Abs, S, expand, linsolve, sqrt
out=[]
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    out.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
def grid(q,vals,m):
    v=sorted(set(vals))
    out.append({"qid":q,"answer":str(v[0]) if len(v)==1 else ("none" if not v else "multiple"),"choice_results":None,"all_answers":[str(x) for x in v],"method":m})
x=symbols("x")
r=[s for s in solve((x**2/1000-R(12,100)*x+R(11,2))-(5-R(6,100)*x),x) if 0<=s<=60]
assert len(r)==2
mcq("math-m2-21",{k:abs(r[0]-r[1])==v for k,v in {"A":10,"B":40,"C":50,"D":60}.items()},f"intersections x={sorted(r)}")
print(json.dumps(out,indent=1))
