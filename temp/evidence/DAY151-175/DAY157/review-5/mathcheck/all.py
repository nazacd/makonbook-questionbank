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
eqs={"A":Eq(5-x,2),"B":Eq(4*x+9,5),"C":Eq(3*x-8,-2),"D":Eq(-2*x,-14)}
mcq("math-m2-07",{k:any(r<0 for r in solve(e,x)) for k,e in eqs.items()},"solve each equation, test sign")
print(json.dumps(out,indent=1))
