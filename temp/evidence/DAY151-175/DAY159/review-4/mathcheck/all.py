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
x,y=sp.symbols('x y')
s=sp.solve([sp.Eq(y,-2*x),sp.Eq(y,x+9)],[x,y]);a,b=s[x],s[y]
mcq("math-m1-08",{"A":bool(a<0 and b>0),"B":bool(a>0 and b<0),"C":bool(a>0 and b>0),"D":bool(a<0 and b<0)},"solve system, check signs")
