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
f=lambda n:500+F(100-500,20)*n
assert f(5)==400 and f(15)==200
grid("math-m1-01",[f(5)-f(15)],"read line (0,500)-(20,100) from figure; f(5)-f(15)")
mcq("math-m2-15",{k:100-4*n==28 for k,n in {"A":72,"B":68,"C":25,"D":18}.items()},"100 - 4n = 28 percent uncovered")
print(json.dumps(out,indent=1))
