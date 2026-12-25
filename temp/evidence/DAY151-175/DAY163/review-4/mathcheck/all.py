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
v=sp.symbols('v')
grid("math-m1-03",sp.solve(sp.Eq(v+3*v+150,1590),v),"1 can concentrate + 3 cans water + 150 = 1590")
