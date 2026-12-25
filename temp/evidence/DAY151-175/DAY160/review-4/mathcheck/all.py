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
d=sp.symbols('d',real=True)
r=sp.solve(sp.Eq(100-sp.Rational(3,2)*sp.Abs(d),64),d)
grid("math-m1-22",sorted({abs(a-b) for a in r for b in r if a!=b}),"solve for g-k, difference of the two distinct guesses")
