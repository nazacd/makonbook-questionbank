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
Ls=[F(n,7) for n in range(1,200)]
mcq("math-m2-09",{k:all(8*(L+5)-8*L==v for L in Ls) for k,v in {"A":5,"B":10,"C":13,"D":40}.items()},"area increase 8(L+5)-8L for many L")
print(json.dumps(out,indent=1))
