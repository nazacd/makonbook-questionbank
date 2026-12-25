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
a,b=sp.symbols('a b')  # years made: older a, newer b
s=sp.solve([sp.Eq(1990-a,4*(1990-b)),sp.Eq(2020-a,3*(2020-b))],[a,b],dict=True)
grid("math-m2-10",[d[a] for d in s],"two age equations in the years made")
