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
x,y,k=symbols("x y k")
s=solve([2*k*x-5*y-14*k-30 for k in (0,1,5)],[x,y],dict=True)[0]
assert expand(2*k*s[x]-5*s[y]-14*k-30)==0
mcq("math-m2-07",{c:s[x]+s[y]==v for c,v in {"A":-13,"B":1,"C":8,"D":13}.items()},"point satisfying equation for all k")
print(json.dumps(out,indent=1))
