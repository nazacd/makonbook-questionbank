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
n,m,e=symbols("n m e")
s=solve([n-R(3,4)*m,n-R(3,10)*e,e-m-36],[n,m,e],dict=True)
grid("math-m1-16",[d[n] for d in s],"linear system n=.75m=.3e, e-m=36")
print(json.dumps(out,indent=1))
