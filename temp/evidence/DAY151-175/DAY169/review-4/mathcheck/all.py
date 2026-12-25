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
L=2*8*sp.tan(sp.pi/4)
mcq("math-m1-17",{k:bool(sp.simplify(L-v)==0) for k,v in dict(A=8,B=8*sp.sqrt(2),C=16,D=16*sp.sqrt(2)).items()},"half length = 8 tan45, doubled")
