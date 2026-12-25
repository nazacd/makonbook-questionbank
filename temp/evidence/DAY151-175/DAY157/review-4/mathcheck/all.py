import json
from fractions import Fraction as F
import sympy as sp
def mcq(qid,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    print(json.dumps([{"qid":qid,"answer":a,"choice_results":res,"method":method}]))
def grid(qid,vals,method):
    a=str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple")
    print(json.dumps([{"qid":qid,"answer":a,"choice_results":None,"all_answers":[str(v) for v in vals],"method":method}]))
t=sp.symbols('t',real=True)
h=(12*t-t**2)-2*t
pts=[0,10]+[s for s in sp.solve(sp.diff(h,t),t) if 0<=s<=10]
m=max(abs(h.subs(t,p)) for p in pts)
mcq("math-m2-14",{k:bool(m==v) for k,v in dict(A=24,B=25,C=35,D=36).items()},"max |f-g| over [0,10] via critical points and endpoints")
