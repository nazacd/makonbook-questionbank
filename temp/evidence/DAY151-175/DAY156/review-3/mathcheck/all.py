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
tubes=[("blue",i<4) for i in range(9)]+[("other",False)]*15
rem=[t for t in tubes if not (t[0]=="blue" and t[1])]
p=F(sum(t[0]=="blue" for t in rem),len(rem))
mcq("math-m1-16",{k:p==v for k,v in {"A":F(1,4),"B":F(1,3),"C":F(3,8),"D":F(9,20)}.items()},"enumerate remaining tubes")
x=symbols("x",real=True)
sols=set(solve(x**2-4*x-21,x))&set(r for r in solve(x**2-4*x-21,x) if r>=0)
sols|={r for r in solve(x**2+4*x-21,x) if r<0}
assert all(r*r-4*abs(r)==21 for r in sols)
assert sorted(sols)==[n for n in range(-1000,1001) if n*n-4*abs(n)==21]
d=max(sols)-min(sols)
mcq("math-m2-13",{k:d==v for k,v in {"A":4,"B":10,"C":14,"D":20}.items()},"split on sign of x; greatest minus least")
print(json.dumps(out,indent=1))
