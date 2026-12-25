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
x,c=symbols("x c")
# two distinct real roots: quadratic has a repeated root, or has root 3
cands=set(solve((-12)**2-4*c,c))|set(solve(9-36+c,c))
def ok(v):
    r=set(s for s in solve((x-3)*(x**2-12*x+v),x) if s.is_real)
    return len(r)==2
good=[v for v in cands if ok(v)]
assert [n for n in range(-500,501) if ok(n)][-2:]  # spot check
assert all(v in good for v in range(-50,37) if ok(v))
grid("math-m2-19",[sum(good)],f"all c with exactly two distinct real roots: {sorted(good)} (discriminant zero or root 3; c>36 gives one real root)")
print(json.dumps(out,indent=1))
