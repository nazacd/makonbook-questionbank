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
ch={"A":F(126,5),"B":F(30),"C":F(35),"D":F(40)}
mcq("math-m1-11",{k:0<d<70 and F(900)/d**2==F(1600)/(70-d)**2 for k,d in ch.items()},"equal signal strengths at distance d and 70-d")
print(json.dumps(out,indent=1))
