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
import random
random.seed(1)
exprs={"A":lambda p,q,r,s,t,u:F(r+s,2),"B":lambda p,q,r,s,t,u:F(p+u,2),"C":lambda p,q,r,s,t,u:F(q+t,2),"D":lambda p,q,r,s,t,u:F(p+q+r+s+t+u,6)}
import statistics
data=[sorted(random.sample(range(-1000,1000),6)) for _ in range(5000)]
mcq("math-m1-09",{k:all(f(*d)==statistics.median([F(x) for x in d]) for d in data) for k,f in exprs.items()},"median tested on 5000 random strictly increasing sets")
b=symbols("b",positive=True); x=symbols("x")
xi=solve(-R(3,4)*x+b,x)[0]
grid("math-m2-21",solve(Eq(R(1,2)*xi*b,54),b),"area = half * x-intercept * y-intercept = 54, b>0")
print(json.dumps(out,indent=1))
