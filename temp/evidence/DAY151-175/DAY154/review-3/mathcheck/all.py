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
x,y=sp.symbols('x y',positive=True)
r=sp.solve(sp.Eq(5*x,2*y),y)[0]/x
mcq("math-m2-13",{k:bool(r==sp.Rational(v)) for k,v in dict(A="0.4",B="1.5",C="2.5",D="3").items()},"solve 5x=2y for y, ratio y/x")
